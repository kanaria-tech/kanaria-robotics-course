// Lecture C2, part 1: What is inside a simulator?
// Main part for newcomers, "Go deeper" (C2.G1 to C2.G10) at the end.
// Numbers: C2/C2_part1_numbers.py (main part), C2/C2_part1_deeper_numbers.py (Go deeper). Version numbers of programs stand only in C2.G10.
const fs = require('fs'),
  path = require('path');
const NAME = 'What is inside a simulator?';
const H = require('../lib/head.js')('C2', NAME, 1, 'C2_part1_title_picture.jpg');
const { D, pres, X, A, G, md, tb, src, cap, opener, fig, formula, cites, box, big, rows, HX } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'C2_part1_chart_data.json'), 'utf8'));
const WHERE = 'Measured on one core of an Apple M5 Pro with MuJoCo 4.2, December 2026.';

(async () => {
  let s;
  // picture over the right column (1240 x 640), below it a card with a formula and a short text
  const figeq = async (s, file, alt, eq, text, o = {}) => {
    await D.fit(s, file, 5.7, 1.35, 7.03, 3.63, alt);
    formula(s, eq, text, 5.7, 5.15, 7.03, o.src ? 1.3 : 1.45, { fs: 22, split: 3.4, size: 15.5, ...o });
    if (o.src) src(s, o.src, 5.7, 6.55, 7.03);
  };

  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    [
      'Introduction to Robotics, lecture C2, part 1',
      'Physics in small steps, choosing a program, building a robot',
      'Adana Alparslan Türkeş Science and Technology University',
    ],
    `WELCOME (2 min)
The same robot dog twice. On the left as we see it, with 398,432 small triangles (196,748 are stored in the files; the four legs use the same shapes). On the right as the simulator calculates it, with 23 boxes, cylinders and balls. The orange arrows show the forces with which the floor pushes against the feet.

Ask: "Which half is the simulation?" Both. The left half is drawn for our eyes. The right half decides whether the robot falls.

HOW C2 IS DIVIDED
Part 1, this deck: what happens inside (C2.1), which program to choose (C2.2), how to build a world and a robot (C2.4). It comes early in the course, because all exercises run in a simulator. Nothing about joints, motors or sensors has to be known.
Part 2: can you trust the result, and how does a program get from the simulator to the real robot? (C2.3, C2.5, C2.6)

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (C2.G1 to C2.G10) are for readers who want the formulas, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 160 minutes. The three topics need 58 + 24 + 42 = 124 minutes. The start needs 11, the exercise, the take-home sentences and the quiz 22 minutes. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the start and C2.1 (about 70 minutes; this is what the exercise needs), then C2.2, C2.4, exercise and quiz (about 90 minutes).

SHORT VERSION (about 75 minutes): the first four slides; from C2.1 the loop, the falling ball, the three step sizes, the three floors, friction, the wall, what is left out and the other floor; from C2.2 the four programs and the five questions; from C2.4 the six steps, the three accidents and the five tests; then the exercise.

WHAT THEY NEED: adding and multiplying, metres per second, and what a force is. Everything else is explained when it comes.

If students ask why C2.3 is missing: it is in part 2, together with C2.5 and C2.6.`,
  );
  H.roadmap(s, [
    ['C2.1', 'What does a simulator do all day?', 'Small steps, contact, friction, sensors, and what it leaves out', '58 min', X.A],
    ['C2.2', 'Which one should I take?', 'Four well-known programs, their needs, and five questions for choosing', '24 min', X.S],
    ['C2.4', 'How do I build a world and a robot?', 'Six steps from a box to a robot that drives, common mistakes, five tests', '42 min', X.T],
  ]);
  [0, 1, 2].forEach((i) =>
    D.img(s, A + D.fullName(`c2_road${i + 1}.jpg`), 0.6 + i * 4.12, 4.62, 3.89, 1.55, [
      'A bowl full of simulated objects',
      'Many copies of a simulated cart with a pole',
      'A small robot, put together from simple parts',
    ][i]),
  );
  D.txt(s, '**This week in simulation:** you repair a very short simulator until its ball bounces like the ball of Webots.', { x: 0.6, y: 6.3, w: 12.1, h: 0.42, fontSize: 17 });

  s = D.slide(
    'Text top',
    'What is a simulator?',
    ['A **simulator** is a program that calculates how a robot and its surroundings move: the next moment, then the next, and so on.'],
    `WHAT IS A SIMULATOR (3 min)
The ball in this example is the ball of the whole lecture and of the exercise: 1 kg, radius 0.10 m, its lowest point 1 m above the floor.

CHECK THE RESULT BY HAND: a fall of 1 m takes sqrt(2 x 1 / 9.81) = 0.452 s, and the speed at the floor is sqrt(2 x 9.81 x 1) = 4.43 m/s.

LEFT: the description. In a real program it is a file, often a text file. We read one in C2.4.
MIDDLE: the calculation. It is the subject of C2.1.
RIGHT: the result, here as a curve of the height over time. A simulator also draws moving pictures, but for an engineer the numbers are more important. In this example the ball leaves the floor with 60 percent of its speed, so it comes back to 36 percent of the height.

Students know simulators from games, driving schools and pilot training. Ask: "What does a flight simulator calculate, and what does it leave out?"

MODEL is the other word on this slide. A model is the description with which we calculate: a ball with a mass and a radius. The real ball also has a colour, a smell and a small dent. We left them out on purpose.`,
  );
  [
    ['The description', X.T, ['a flat, hard floor', 'a ball: 1 kg, radius 0.10 m', 'it starts 1 m above the floor', 'gravity pulls it down']],
    ['The calculation', X.DK, ['Where is the ball now?', 'Does it touch the floor?', 'Which forces act on it?', 'Where is it 0.004 s later?', '**Again, from the start.**']],
    ['The result', X.A, ['0.45 s: at the floor, 4.4 m/s']],
  ].forEach((c, i) => {
    const x = 0.6 + i * 4.18;
    D.card(s, x, 2.4, 3.77, 3.35);
    box(s, c[0], '', x, 2.4, 3.77, 0.62, c[1], { fs: 19 });
    D.txt(s, c[2], { x: x + 0.3, y: 3.2, w: 3.3, h: 2.45, fontSize: 17, paraSpaceAfter: 7 });
    if (i < 2) D.line(s, x + 3.8, 4.05, x + 4.15, 4.05, { arrow: true, w: 3, color: X.INK });
  });
  D.img(s, A + 'C2_part1_opening_result.png', 9.1, 3.75, 3.55, (3.55 * 330) / 760, 'Curve of the height: the ball falls from 1 metre, bounces to 0.36 metres, then lower and lower');
  D.txt(s, 'The description is called a **model**. It contains what we think is important, and leaves out the rest.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Text top',
    'Why start with a simulator?',
    ['Many robot programs run in a simulator before they run on a robot. There are four good reasons.'],
    `WHY WE SIMULATE (3 min)
Collect reasons from the class first. Then show the four cards.

FASTER: measured with the robot dog of the title page, standing on its four feet, time step 2 milliseconds. One core of an Apple M5 Pro calculates about 200,000 steps per second. That is 400 times faster than real time, so one hour takes 9 seconds. Without pictures. On an older laptop it is slower, and with many contacts too: the bowl with 70 objects on the next slide but one reaches 9,000 steps of 4 ms per second, 36 times real time.

NO DAMAGE: a robot that learns to walk falls again and again.

REPEATABLE: same computer, same version of the program, same settings, same random numbers, one thread. Then the numbers agree to the last digit. We tried it with the bowl. If one of these conditions changes, the results can differ. C2.G10 shows how much.

VISIBLE: in reality you need a sensor for each number, and every sensor has an error (A3).

THE LIMIT at the bottom is the subject of the last slides of C2.1 and of part 2. A good result in a simulator is no proof for the real robot.`,
  );
  {
    const c = [
      ['Fast', '**400 times faster** than real time: one robot dog on one processor core', X.A, md.MdSpeed],
      ['No damage', 'A robot that learns to walk falls again and again', X.S, md.MdHealing],
      ['Repeatable', 'Same computer, program, settings and random numbers, one thread: the same result', X.T, md.MdReplay],
      ['Visible', 'Every force and every speed can be read, without a sensor', X.OK, md.MdVisibility],
    ];
    for (let i = 0; i < 4; i++) {
      const x = 0.6 + i * 3.09;
      D.card(s, x, 2.2, 2.86, 3.2);
      D.dot(s, x + 0.22, 2.42, 0.75, c[i][2], '');
      await D.icon(s, c[i][3], x + 0.345, 2.545, 0.5, 'FFFFFF', c[i][0]);
      D.txt(s, c[i][0], { x: x + 0.22, y: 3.3, w: 2.5, h: 0.5, fontSize: 24, bold: true, color: c[i][2] });
      D.txt(s, c[i][1], { x: x + 0.22, y: 3.85, w: 2.5, h: 1.45, fontSize: 17 });
    }
  }
  D.txt(s, '**The limit:** a simulator contains only what somebody has put into it. A good result there is no proof for the real robot.', { x: 0.6, y: 5.75, w: 12.1, h: 0.5, fontSize: 18 });
  src(s, WHERE);

  D.courseMap(
    'C2',
    `COURSE MAP (1 min)
Simulation is a tool for almost every other lecture. The exercises of the whole course run in Webots, and most animations on the slides were calculated with MuJoCo.

The lecture itself is part of module C. It is read early, after A1 and A0, because the first exercise already needs a simulator.

Later lectures come back to single questions: sensors with errors in A3, motors in A4, learning in thousands of simulated copies in D2 and D3. Part 2 of C2 asks how much of a simulated result is true for the real robot.`,
  );

  // ════════════════ C2.1
  D.section('C2.1 Inside a simulator', 'C2.1');

  s = opener(
    'C2.1',
    'What does a simulator do all day?',
    ['Seventy objects fall into a bowl. The program asks a few simple questions, takes a very small step in time, and asks them again.'],
    'About 58 minutes',
    `Transition slide (2 min).
This movement was not drawn. MuJoCo calculated it, step by step, from masses, shapes and gravity. At the end the objects touch each other and the bowl at 198 points at the same moment.

Ask: "How would you program this?" Let the students think for one minute. Many start with a formula for the flight of one object. That is the easy part. Then ask: "And when they touch?"`,
  );
  await D.fit(s, G + 'C2_part1_slide04_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: seventy boxes, balls and cylinders fall into a glass bowl');

  s = D.slide(
    'Text top',
    'One loop, five questions',
    ['A robot simulator repeats one loop. One turn of the loop is called a **time step**. It moves the simulated world forward by a short time, for example 4 thousandths of a second.'],
    `THE LOOP (3 min)
This is the map of the topic. Come back to it on the next slides.

1. WHERE ARE ALL PARTS? The places of all parts of the robot and of all objects.
2. WHO TOUCHES WHOM? The program looks for contacts.
3. WHICH FORCES ACT? Gravity, motors, springs, friction, contacts.
4. TAKE A SMALL STEP: a new speed and a new place for each object.
5. WHAT DO THE SENSORS MEASURE? And what is drawn on the screen?

The order can differ a little between programs. The questions are the same.

TIME STEP: if you set nothing, Webots takes 32 ms and MuJoCo 2 ms. Our exercises use between 4 and 32 ms.

YOUR PROGRAM is the violet box. It is called after each step or less often. Sensor values come in, motor commands go out, as on a real robot. This is why the same program can later run on the real robot.

THE FIRST TEST ON A REAL ROBOT: nobody within reach, low speed, and a separate protective stop that works without your program. An emergency stop is an additional measure and replaces no other protection. A good result in the simulator is no proof. Part 2 (C2.3) shows the way in small steps.

Ask: "Which of the five questions needs the most computing time?" Write the guesses on the board. The answer comes at the end of C2.1.`,
  );
  {
    const b = [
      ['Where are all parts?', 'places and angles', X.S],
      ['Who touches whom?', 'find the contacts', X.A],
      ['Which forces act?', 'gravity, motors, contact', X.A],
      ['Take a small step', 'new speed, new place', X.DK],
      ['What is measured?', 'values of the sensors', X.S],
    ];
    b.forEach((q, i) => {
      const x = 0.6 + i * 2.49;
      box(s, q[0], q[1], x, 2.65, 2.17, 1.05, q[2], { fs: 15.5, fs2: 14 });
      D.txt(s, String(i + 1), { x, y: 2.2, w: 2.17, h: 0.4, fontSize: 20, bold: true, color: q[2], align: 'center' });
      if (i < 4) D.line(s, x + 2.2, 3.17, x + 2.46, 3.17, { arrow: true, w: 2.5, color: X.INK });
    });
    box(s, 'Your program', 'reads the sensors and commands the motors', 4.4, 4.8, 4.55, 1.1, X.T, { fs: 18, fs2: 15 });
    D.line(s, 11.6, 3.73, 11.6, 5.35, { w: 2.5, color: X.T });
    D.line(s, 11.6, 5.35, 9.0, 5.35, { w: 2.5, color: X.T, arrow: true });
    D.line(s, 4.36, 5.35, 1.7, 5.35, { w: 2.5, color: X.T });
    D.line(s, 1.7, 5.35, 1.7, 3.75, { w: 2.5, color: X.T, arrow: true });
    D.txt(s, 'sensor values', { x: 9.4, y: 5.4, w: 2.1, h: 0.35, fontSize: 14, bold: true, color: X.T, align: 'center' });
    D.txt(s, 'motor commands', { x: 1.9, y: 5.4, w: 2.3, h: 0.35, fontSize: 14, bold: true, color: X.T, align: 'center' });
  }
  D.txt(s, 'The same program can run on a real robot. **First test there:** nobody within reach, low speed, a separate protective stop.', { x: 0.6, y: 6.2, w: 12.1, h: 0.4, fontSize: 17 });
  src(s, `Time step if nothing else is set: Webots 32 ms, MuJoCo 2 ms (${cites('webots_worldinfo', 'mujoco_doc')}).`);

  s = D.slide(
    'Text left',
    'A falling ball, step by step',
    [
      'A ball falls from 1 metre. We take large steps of 0.1 seconds, so that we can calculate them by hand.',
      'Gravity changes the speed by about 10 metres per second in each second. In one step of 0.1 s this is **1 metre per second**. Minus means downwards.',
      '**First line:** the new speed. **Second line:** the new height, with the new speed.',
      'Two lines, repeated. The curve of the fall comes out by itself.',
    ],
    `BY HAND (4 min)
Let the students calculate the row for 0.3 s before the animation shows it:
speed: −2 − 10 x 0.1 = −3 m/s
height: 0.7 − 3 x 0.1 = 0.4 m

The symbol Δt ("delta t") is the length of one step. The acceleration of gravity is 9.81 m/s². We take 10, because then the table can be done without a calculator. In the exercise the program uses 9.81.

The height in the table is the height of the lowest point of the ball above the floor.

THE SIGN: −3 m/s means that the ball falls with 3 m/s. In physics a speed with a direction is called a velocity. In this lecture we say speed and use the sign.

WHAT IS AN ACCELERATION? How much the speed changes in one second. A force divided by the mass gives the acceleration. For gravity the mass cancels, so a heavy and a light ball fall alike (without air).

After 0.4 s the table says 0.0 m. The exact answer is 1 − 10 x 0.4² / 2 = 0.2 m. Do not tell it yet. The next slide shows it.`,
  );
  await figeq(s, G + 'C2_part1_topic1_by_hand.gif', 'Animation: a ball falls in four steps of 0.1 seconds; a table shows time, speed and height after each step', 'C2_part1_eq_words', 'Δt is the length of one step, here 0.1 s. The acceleration is −10 m/s².', { fs: 17, split: 4.75, size: 14.5 });

  s = D.slide(
    'Text left',
    'Small steps come closer to the exact fall',
    [
      'The grey ball follows the exact formula, the orange one is calculated step by step. Both are shown after 0.4 seconds.',
      'With 4 large steps the simulated ball is **20 cm** too low, with 20 steps 4 cm, with 100 steps less than 1 cm.',
      'A step of one fifth has one fifth of the error, but needs **five times the computing time**.',
      'Every simulation has such an error. How large may it be?',
    ],
    `STEP SIZE (3 min)
Same ball, same gravity (10 m/s²), same program. Only the length of the step is different.

NUMBERS after 0.4 s: exact 0.200 m. Step 0.1 s: 0.000 m. Step 0.02 s: 0.160 m. Step 0.004 s: 0.192 m.

WHY TOO LOW? In each step the ball moves with the speed that it has only at the end of the step. That is a little too fast. The next slides show why simulators still like this order.

The error of this method grows in proportion to the step. Better methods exist (C2.G1).

WHY NOT ALWAYS VERY SMALL STEPS? 0.0004 s would need 1,000 steps for these 0.4 seconds. For one ball this is nothing. For a robot with many contacts, or for a training of many hours, it decides whether you wait minutes or days.

Ask: "Which step would you take for a cup that falls from a table? And for a planet?"`,
  );
  await fig(s, G + 'C2_part1_topic1_three_steps.gif', 'Animation: three pairs of falling balls; with a step of 0.1 seconds the simulated ball ends 20 centimetres too low, with 0.02 seconds 4 centimetres, with 0.004 seconds 0.8 centimetres', {
    cap: 'In slow motion. All balls start 1 m above the floor.',
    key: '**The step size is a choice:** more accurate or faster.',
  });
  D.deeper(s, 'C2.G1', 'better methods');

  s = D.slide(
    'Text left',
    'What the simulator remembers: the state',
    [
      'After each step the program keeps only a few numbers. For our ball two were enough: height and speed.',
      'A stiff object that flies and turns needs **13 numbers**: 3 for the place, 4 for the direction, 3 for the speed and 3 for the turning.',
      'Together they are called the **state**. From the state and the forces the program calculates the next moment.',
      'Save the state, and you can go on tomorrow from the same point.',
    ],
    `STATE (3 min)
Count together: 3 + 4 + 3 + 3 = 13.

WHY 4 NUMBERS FOR THE DIRECTION? Three angles would be enough, but they have a weak spot. Four numbers (a quaternion) do not. A2.7 explains it. Here it is enough that they say which way the cup is turned. The four numbers have one rule (the sum of their squares is 1), so only three of them are free: 13 numbers are stored, 12 are independent.

THE ROBOT DOG has a flying body and 12 joints: 19 numbers for the position and 18 for the speed, together 37. The bowl has 70 x 13 = 910.

"STIFF" is an assumption. For metal parts of a robot it is a good one. For cloth, cables and tomatoes it is not. MuJoCo and Newton can also calculate soft objects, with many more numbers.

Ask: "The motor of the robot becomes hot and weaker. Is the state still complete?" No. If the temperature matters, it belongs to the state. Whoever builds the model decides what matters.

LINK TO MACHINE LEARNING: the same word returns in D2, when a robot learns by trial and error.`,
  );
  await D.fit(s, G + 'C2_part1_slide06_topic1_state.gif', 5.7, 1.35, 7.03, 3.63, 'Animation: a cup tumbles through the air while its position, direction, speed and turning speed are displayed');
  big(s, 5.7, 5.2, 2.25, '13', 'numbers for one flying cup', X.INK, 1.4);
  big(s, 8.09, 5.2, 2.25, '37', 'numbers for a robot dog with 12 joints', X.S, 1.4);
  big(s, 10.48, 5.2, 2.25, '910', 'numbers for the 70 objects in the bowl', X.A, 1.4);

  s = D.slide(
    'Text left',
    'Two pendulums, one small difference',
    [
      'Both pendulums start at the same angle. There is no friction, and nothing pushes them. Both programs use the same step of 0.01 s.',
      'The left one swings higher and higher. After 20 seconds it has **more than three times the energy** it started with.',
      'The middle one keeps its swing. Its energy stays within 1.5 percent, also after one hour.',
      'The two programs differ in the speed that moves the pendulum: the **old** one or the **new** one. Which is better, and why?',
    ],
    `WATCH FIRST (3 min)
Let the animation run once without words. Then ask: "Where does the energy come from?" Take some guesses. The answer is on the next slide.

NUMBERS: pendulum of 1 m, start at 57 degrees (1 radian), step 10 ms. After 20 s the left one has 366 percent of its energy. With a step of 1 ms it is still 118 percent. So a smaller step makes the error smaller but does not remove it. The middle one stays between 98.5 and 101.5 percent, for 20 seconds and for one hour. We calculated both.

ENERGY here means the energy of the height plus the energy of the movement. Without friction the sum should stay the same.`,
  );
  await fig(s, G + 'C2_part1_slide07_topic1_pend.gif', 'Animation: two pendulums; the left one swings higher and higher, the middle one stays the same; a chart shows the energy, 366 percent against about 100 percent after 20 seconds', {
    cap: 'Step 0.01 s. Energy in percent of the start.',
    key: 'A result can look smooth and natural and still be wrong. **Watch a number that should stay the same.**',
  });

  s = D.slide(
    'Text left',
    'First the speed, then the place',
    [
      'The left pendulum was moved with its **old** speed.',
      'On the way up it becomes slower. The old speed is a little too large, so it goes a little too high, in every swing.',
      'With the **new** speed the error changes its sign during a swing, and almost cancels.',
      'This is the **semi-implicit Euler method**. Webots and MuJoCo use it, if you choose nothing else.',
    ],
    `OLD SPEED OR NEW SPEED (3 min)
Both versions do the same number of calculations. In both the force is calculated before the two lines, at the old place.

WHAT COUNTS is the speed in the line for the place, not the order of the lines. If only the two lines of the first program change places and it keeps the old speed, its result stays the same.

NAMES: moving with the old speed is the explicit Euler method. Moving with the new speed is the semi-implicit (or symplectic) Euler method. Leonhard Euler described the simple step in the 18th century.

THE FALLING BALL used the new speed, too. It fell a little too fast. When it bounces, its height stays nearly the same as long as the step is short enough for the floor: with K = 2,000 it comes back to between 1.000 and 1.003 m. A contact disturbs the balance, so with K = 20,000 and 4 ms later jumps reach up to 1.07 m.

In the exercise the students see the same effect with a ball: with METHOD = "explicit" it jumps to 1.81 m, higher than it started.

FOR THE CURIOUS: for a mass on a spring this method keeps a slightly different quantity exactly, very close to the energy. For the pendulum it does so approximately. C2.G1 shows it.`,
  );
  D.code(
    s,
    `# explicit: move first, with the old speed
new_place = place + dt * speed
new_speed = speed + dt * acceleration`,
    5.7,
    1.35,
    7.03,
    1.35,
    15,
  );
  D.txt(s, 'The energy grows: swings and jumps become higher.', { x: 5.8, y: 2.8, w: 6.9, h: 0.4, fontSize: 16.5, color: X.A, bold: true });
  D.code(
    s,
    `# semi-implicit: change the speed first
new_speed = speed + dt * acceleration
new_place = place + dt * new_speed`,
    5.7,
    3.65,
    7.03,
    1.35,
    15,
  );
  D.txt(s, 'With a short step the energy stays close to its start value.', { x: 5.8, y: 5.1, w: 6.9, h: 0.4, fontSize: 16.5, color: X.OK, bold: true });
  D.card(s, 5.7, 5.65, 7.03, 0.8);
  D.txt(s, 'What differs is the speed in the line for the place: old or new.', { x: 5.95, y: 5.65, w: 6.55, h: 0.8, fontSize: 17, valign: 'middle' });
  src(s, `${cites('mujoco_computation', 'hairer2003')}.`, 5.7, 6.58, 7.03);
  D.deeper(s, 'C2.G1', 'energy and accuracy');

  s = D.slide(
    'Text left',
    'Two shapes: one to look at, one to touch',
    [
      'When the ball meets the floor, the program has to know the shapes of things.',
      'This dog is drawn with 398,432 small triangles. It takes long to test them in every step.',
      'So a robot model has two shapes. The **visual shape** is drawn. The **collision shape** is made of simple boxes, cylinders and balls. Only this one can touch something.',
          ],
    `VISUAL AND COLLISION SHAPE (3 min)
Model: Unitree Go2 from the MuJoCo Menagerie: 196,748 triangles are stored in its files, 23 collision shapes. The four legs use the same shapes, so 398,432 triangles are drawn.

MEASURED: 200,000 steps per second with the simple shapes, 21,000 if the fine shapes of the parts are used for contact. MuJoCo even simplifies each part to its convex hull first (a shape without hollows, as if shrink-wrapped). The dog then touches the floor at about 26 points instead of 4, and some of its own parts touch each other.

SIMPLE IS ALSO CALMER: a ball on a floor touches at one clear point. A foot made of triangles can touch with a different corner in each step, and the robot trembles.

NAMES IN THE PROGRAMS: Webots "boundingObject", URDF "collision", games "hitbox".

TYPICAL MISTAKES
1. The collision shape was forgotten. The object looks perfect and falls through the floor.
2. The collision shape is larger than the picture. The gripper seems to hold the cup without touching it.
TIP: simulators can show the collision shapes. In Webots: View, Optional Rendering, Show All Bounding Objects.`,
  );
  D.card(s, 5.7, 1.35, 3.4, 3.4);
  D.card(s, 9.33, 1.35, 3.4, 3.4);
  await D.fit(s, A + 'C2_part1_slide09_topic1_go2_visc.png', 5.8, 1.85, 3.2, 2.8, 'Robot dog as it is drawn');
  await D.fit(s, A + 'C2_part1_slide09_topic1_go2_colc.png', 9.43, 1.85, 3.2, 2.8, 'The same robot dog made of boxes, cylinders and balls');
  D.txt(s, 'To look at', { x: 5.9, y: 1.45, w: 3, h: 0.4, fontSize: 17, bold: true, color: X.S });
  D.txt(s, 'To touch', { x: 9.53, y: 1.45, w: 3, h: 0.4, fontSize: 17, bold: true, color: X.A });
  big(s, 5.7, 4.95, 3.4, '21,000', 'steps per second, if it touches with its fine shapes', X.S, 1.5);
  big(s, 9.33, 4.95, 3.4, '200,000', 'steps per second with 23 simple shapes', X.A, 1.5);
  src(s, `Robot model: ${cites('menagerie')}. ${WHERE}`, 0.6, 6.66);
  D.deeper(s, 'C2.G4', 'hollow shapes, fast objects');

  s = D.slide(
    'Text left',
    'Who touches whom?',
    [
      'With 14 objects there are 91 pairs that could touch. With 100 objects there are 4,950. It takes too long to compare all shapes exactly in each step.',
      'So the program first puts a **frame** around each object, parallel to the picture. Two frames are quickly compared, and most pairs drop out.',
      'Only where frames overlap are the exact shapes compared.',
      'The result is a list of contacts: who, where, in which direction, and how deep.',
    ],
    `COLLISION DETECTION (3 min)
The animation shows only the search. The objects do not push each other, so they pass through each other. Grey frame: no other frame is near. Amber frame: two frames overlap, look closer. Orange object: it is really touching another one.

THE NUMBER OF PAIRS: each of n objects can meet n − 1 others, and each pair is counted twice. For 14: 14 x 13 / 2 = 91. For 100: 4,950. For 1,000: 499,500.

NAMES: the quick comparison is called the broad phase, the exact one the narrow phase.

THE SAME IDEA ELSEWHERE: a search engine first finds a thousand candidates quickly and then ranks them carefully.

Ask: "When does the quick test help least?" When all objects lie in one heap. But even in the full bowl only 139 of the 2,415 pairs of frames overlap.

HOW DEEP? In a simulator objects may overlap by a very small amount. The next slide uses this depth.`,
  );
  await figeq(
    s,
    G + 'C2_part1_slide10_topic1_coll.gif',
    'Animation: moving shapes with frames; frames that overlap turn amber, shapes that really touch turn orange, counters show the number of pairs',
    'C2_part1_eq_pairs',
    ['pairs of **n** objects', '14 objects: 91.  100 objects: 4,950.'],
    { split: 2.4, size: 16 },
  );
  D.deeper(s, 'C2.G4', 'how pairs are found');

  s = D.slide(
    'Text left',
    'The same ball on three floors',
    [
      'The ball has reached the floor and overlaps it a little. Which force pushes it back?',
      'The simplest answer is a **spring**: the deeper the ball sinks in, the harder it is pushed. The number **K** is the stiffness of the floor, in newtons per metre.',
      'With a small K the ball sinks in deeply. With ten times as much it looks right.',
      'With a very large K the first jump reaches 3.9 metres. The ball started at 1 metre. Why?',
    ],
    `CONTACT AS A SPRING (4 min)
Same ball, same start, same step of 4 ms. Only the stiffness of the floor is different. These are the settings of experiments 2 and 3 of the exercise.

NUMBERS
K = 2,000 N/m: the ball sinks in by 104 mm, more than its radius of 100 mm. It comes back to 1.00 m.
K = 20,000: 32 mm at the first bounce, back to 0.95 m.
K = 300,000: 11 mm at the first bounce, then it leaves the floor much too fast and rises to 3.87 m. The next jump, which the animation does not show, reaches 30.6 m.

WHY DO THE BALLS BOUNCE SO WELL? A pure spring gives back all the energy. A real floor does not. In the exercise a second number, D, takes energy out: the program subtracts D times the speed. With D = 48 the ball bounces to 0.36 m, as in Webots (0.35 m).

Ask before the third picture runs: "What do you expect from an even harder floor?" Most people expect less sinking and a normal bounce.

UNITS: K = 20,000 N/m means: 1 mm deeper, 20 N more force. The ball weighs 9.8 N, so at rest it sinks in by half a millimetre.`,
  );
  await figeq(s, G + 'C2_part1_topic1_three_floors.gif', 'Animation: the same ball falls on three floors; on the soft one it sinks in 10 centimetres, on the hard one 3 centimetres, on the very hard one its first jump reaches 3.9 metres', 'C2_part1_eq_spring', '**F** is the force that pushes the ball back, **depth** says how far it has sunk in.', { split: 3.2 });
  D.deeper(s, 'C2.G2', 'better contact models');

  s = D.slide(
    'Text left',
    'The harder the floor, the smaller the step',
    [
      'The program looks only every 4 milliseconds. It sees the ball in the hard floor, calculates a very large force, and keeps it for the whole step.',
      'That is too long. The ball leaves the floor with far too much speed.',
      'With steps of half a millisecond the same ball bounces normally.',
      'The formula is the limit for a ball that **stays** on its spring. It is no guarantee: for a ball that bounces the result is poor already below it.',
    ],
    `THE LIMIT (3 min)
CALCULATE TOGETHER: K = 300,000 N/m, m = 1 kg. The root of 300,000 is 548. 2 / 548 = 0.00365 s = 3.65 ms. The step of 4 ms is just above it. For K = 20,000 the limit is 14 ms.

WHERE THE FORMULA COMES FROM: a mass on a spring swings by itself. A step longer than about one third of one such swing cannot follow it, and each step makes the error larger. The derivation is in C2.G1. It holds for the method "first the speed, then the place", without damping, and for a ball that stays in contact. For a bouncing ball the numbers are already wrong before the limit: with 2 ms the first jump is 0.82 m high and the fourth 1.53 m.

THE SAME LIMIT FOR A PENDULUM holds only for small swings. From a large angle a smaller step is already too long (A2, part 2). So the limit is no guarantee.

WHAT TO TAKE: a tenth of the limit is a good start. 0.5 ms is one seventh of 3.65 ms. The first jump is then 2 percent too low, and the worst of the six complete jumps in 6 seconds 3.2 percent.

LINK TO MACHINE LEARNING: the learning rate has the same kind of limit. On a steep curve a step that is too large jumps to the other side and further away each time.

IF YOUR SIMULATION EXPLODES: make the time step smaller first. If the problem disappears, it was the step.`,
  );
  H.lines(
    s,
    J.hard.t,
    [
      ['step 4 ms', J.hard['4'], 'a'],
      ['step 0.5 ms', J.hard['0.5'], 's'],
    ],
    5.7,
    1.3,
    7.03,
    3.75,
    { title: 'Height of the ball (m), floor with K = 300,000 N/m', alt: 'Chart: with a step of 4 milliseconds the ball jumps to 3.87 metres, with 0.5 milliseconds it keeps bouncing to about 1 metre', lo: 0, hi: 4, unit: 1, x1: 2.2, xu: 0.5, xf: '0.0' },
  );
  formula(s, 'C2_part1_eq_stab', ['**K** is the stiffness, **m** the mass.', 'K = 300,000 N/m and 1 kg: the step must be shorter than **3.65 ms**.'], 5.7, 5.15, 7.03, 1.45, { fs: 21, split: 2.8, size: 15.5 });
  D.deeper(s, 'C2.G1', 'where the limit comes from');

  s = D.slide(
    'Text left',
    'The same effect in a tower of boxes',
    [
      'Seven boxes stand on each other. Only the time step is different in the three pictures.',
      'With **1 millisecond** the tower stands. With 4 it flies apart after 0.9 seconds, with 8 almost at once.',
      'Each box touches its neighbours, so one wrong force disturbs all of them.',
      'People who work with simulators say: the simulation **explodes**.',
    ],
    `TOWER (2 min)
Calculated with MuJoCo. The contacts were made very hard on purpose. With the normal contacts of MuJoCo the tower also stands with 4 ms.

Ask: "What do these pictures have in common with the ball?" A hard contact and a step that is too long.

EXPLODE means that speeds grow in each step until the numbers become useless. We say "flies apart" when a box is 12 cm to the side or above 1.2 m: after 0.92 s and 0.06 s. The two right pictures stop a little later, while the boxes are still in the air.

A second reason for an explosion comes in C2.4: parts that overlap at the start.`,
  );
  await fig(s, G + 'C2_part1_slide08_topic1_tower.gif', 'Animation: three towers of boxes with time steps of 1, 4 and 8 milliseconds; only the first one stands, the others fly apart after 0.9 and 0.1 seconds', {
    cap: 'MuJoCo, with very hard contacts. Only the time step is different.',
    key: '**First test:** halve the time step. If the problem disappears, the step was too long.',
  });

  s = D.slide(
    'Text top',
    'How robot simulators calculate a contact',
    ['A spring needs very small steps. Webots, Gazebo and MuJoCo calculate a contact in another way.'],
    `TWO WAYS (3 min)
LEFT: the spring looks at the present moment. It answers "how deep is the ball now?" and pushes. If the step is long, the answer is old before the step is over.

RIGHT: the program looks at the end of the step. It searches for the force that is just large enough. With several contacts all these forces depend on each other: the box on top presses on the box below. So the program solves for all contact forces together. The word for it is constraint: a rule that the movement must obey, here "do not go deeper into the floor".

THE COMPARISON at the bottom comes from the exercise. Both balls fall on a hard floor with the same step of 4 ms. In the world file of Webots stands one number for the bounce, 0.6: the ball leaves the floor with 60 percent of its speed. That gives 0.6 x 0.6 = 36 percent of the height. Webots reached 0.35 m.

BOTH ARE MODELS. Nobody has measured the bounce of a real ball for this world. A real contact is a small dent in two materials that lasts milliseconds. The simulator replaces it by a rule.

THE RULE on the right holds while the objects touch. MuJoCo softens it and allows a little sinking in. C2.G2 explains the difference.`,
  );
  [
    ['The spring looks back', X.A, '“How deep is the ball in the floor?”', 'The deeper, the harder it pushes, for the whole step.', 'Hard floor, step 4 ms:', 'first jump **3.87 m**'],
    ['The robot simulator looks ahead', X.S, '“Which force is needed so that the ball is not deeper after this step?”', 'The forces of all contacts are calculated together.', 'Webots, step 4 ms:', '**0.35 m**, as its settings say'],
  ].forEach((c, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 2.2, 5.95, 3.75);
    D.txt(s, c[0], { x: x + 0.3, y: 2.32, w: 5.4, h: 0.45, fontSize: 21, bold: true, color: c[1] });
    // the ball in the floor
    s.addShape(pres.ShapeType.rect, { x: x + 0.3, y: 4.35, w: 1.7, h: 0.4, fill: { color: 'B4BFC8' }, objectName: 'floor' });
    D.dot(s, x + 0.7, 3.62, 0.9, X.A, '');
    D.line(s, x + 1.15, 4.68, x + 1.15, 3.1, { arrow: true, w: 4, color: c[1] });
    D.txt(s, c[2], { x: x + 2.25, y: 2.95, w: 3.5, h: 0.95, fontSize: 17, bold: true, valign: 'middle' });
    D.txt(s, c[3], { x: x + 2.25, y: 3.95, w: 3.5, h: 1.0, fontSize: 15.5 });
    D.txt(s, [`${c[4]}  ${c[5]}`], { x: x + 0.3, y: 5.2, w: 5.45, h: 0.5, fontSize: 17, valign: 'middle' });
  });
  D.txt(s, '**Both are models.** Neither was measured on a real floor. Contact is a weak point of every simulator.', { x: 0.6, y: 6.12, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `${cites('webots_contact', 'gazebo_physics', 'mujoco_computation', 'lelidec2024')}. Balls: our exercise, Webots R2027a.`);
  D.deeper(s, 'C2.G2', 'three contact models');

  s = D.slide(
    'Text left',
    'Friction: when does a box start to slide?',
    [
      'Friction holds a box until the pull becomes too large. The limit is the pressing force times one number, the **friction coefficient μ** (say “mu”).',
      'A box on a ramp slides when the slope, the tangent of the angle, is larger than μ. The simulation agrees with this rule within about one degree.',
      'But the real μ is hard to know. On one plastic plate the friction of a sliding object fell from **0.16 to 0.12** while a robot rubbed over it 100 times.',
    ],
    `FRICTION (3 min)
By hand: arctan 0.25 = 14.0 degrees, arctan 0.5 = 26.6, arctan 0.75 = 36.9.
Simulation (MuJoCo): 14.7, 27.2 and 37.5 degrees, shown rounded. The ramp turns by 2 degrees per second, and a box is counted as sliding when it moves faster than 2 cm/s. So the simulated angles are a little larger.

DEMONSTRATION: put an eraser, a coin and a pencil case on a book and lift one side. Which one slides first? Breathe on the book and try again.

WHY IT MATTERS: without friction no wheel drives and no gripper holds. With the wrong number a simulated robot climbs a slope that the real one cannot climb.

THE MEASUREMENT: Yu and others (2016) pushed objects over four plates with a robot. For the plastic Delrin the friction fell by about a fifth during 100 passes, because the surface was polished by the rubbing. It also changed with the place and the speed. They measured the friction of sliding. How much force is needed to start is a second question.

HOW THE NUMBER IS STORED: in Webots μ belongs to a pair of materials (ContactProperties), in MuJoCo each object has its own value and the larger one counts, if nothing else is set.

SIMPLIFICATION: we use one μ for holding and for sliding. Real things often need more force to start than to keep moving.`,
  );
  await figeq(s, G + 'C2_part1_slide12_topic1_slope.gif', 'Animation: three boxes with friction 0.25, 0.50 and 0.75 on a ramp that becomes steeper; they start to slide at 15, 27 and 38 degrees', 'C2_part1_eq_mu', ['**α** is the angle at which the box starts to slide.', 'μ = 0.5 gives 27 degrees.'], { split: 2.7, src: `${cites('yu2016')}: friction of a plate of Delrin.` });
  D.deeper(s, 'C2.G3', 'friction in all directions');

  s = D.slide(
    'Text left',
    'The ball that passed through the wall',
    [
      'The program looks at the world only once per step.',
      'A ball flies at 40 metres per second towards a wall 2 centimetres thick. With a step of 16 milliseconds it moves **64 centimetres per step**. First it is in front of the wall, then behind it. No contact is found.',
      'With 4 milliseconds it is a matter of chance.',
      'This is called **tunnelling**. Smaller steps and thicker walls help.',
    ],
    `TUNNELLING (3 min)
CALCULATE TOGETHER: 40 m/s x 0.016 s = 0.64 m. x 0.004 = 0.16 m. x 0.0005 = 0.02 m.

THE CHANCE: the ball in the animation is 10 cm wide and the wall 2 cm, together 12 cm. With 16 cm per step the program sees the contact in 12 of 16 cases, so with a chance of 75 percent. In the animation it was seen.

WHERE ROBOTS MEET IT: a small screw that falls on a thin table, a gripper that closes quickly on a sheet of metal.

EASY PROTECTION: make floors and walls 10 or 20 cm thick instead of using thin sheets. It costs no computing time.

LOOKING AHEAD has two names: continuous collision detection and speculative contacts. C2.G4 compares them with numbers.

In the exercise the students throw a ball at 40 m/s on a floor of 2 cm, first with 4 ms, then with 0.5 ms.`,
  );
  await figeq(s, G + 'C2_part1_slide13_topic1_tunnel.gif', 'Animation: a fast ball flies towards a thin wall with three time steps; with 16 milliseconds no contact is found and the ball passes the wall', 'C2_part1_eq_tun', 'Δt is the time step: 40 m/s × 0.016 s = **0.64 m**', { fs: 19, split: 4.3, size: 17 });
  D.deeper(s, 'C2.G4', 'looking ahead');

  s = D.slide(
    'Title only',
    'Simulated sensors are too good',
    null,
    `SENSOR MODELS (3 min)
A DEPTH CAMERA measures for each point of the picture how far away it is. Here red is near, yellow and green follow, and blue is far. Dark points have no value (A3 explains the camera).

Left: the depth picture as the simulator calculates it. The program knows the exact distance of every point.
Right: the same picture after we added the typical errors of a depth camera: noise that grows with the distance, black shadows at the edges, single missing points, no values beyond 4.6 metres. These are chosen values, not the measurement of a certain camera.

THE NOISE OF A REAL CAMERA: Khoshelham and Elberink (2012) measured a Kinect. The random error grew from a few millimetres near the camera to about 4 cm at the largest distance.

THE DANGER: a program that was developed with the left picture can fail with the right one.

NOISE IN THE SIMULATORS: in Webots and Gazebo the noise is a setting of the sensor. MuJoCo adds none; you add it in your own program. Start with the value from the data sheet. Switch it on from the first day.

GLASS: a simulated laser sees a pane of glass as a wall, unless somebody tells it that light passes through.

Ask: "Which errors of a real camera are missing even in the right picture?" Motion blur, wrong calibration, a dirty lens, the delay.`,
  );
  D.img(s, A + 'C2_part1_slide14_topic1_depth_ideal.jpg', 0.6, 1.35, 5.95, (5.95 * 520) / 900, 'Perfect depth picture of a room');
  D.img(s, A + 'C2_part1_slide14_topic1_depth_real.jpg', 6.78, 1.35, 5.95, (5.95 * 520) / 900, 'The same picture with noise, holes and limited range');
  D.txt(s, 'Simulated depth camera: exact. Red is near, blue is far', { x: 0.6, y: 4.86, w: 5.95, h: 0.35, fontSize: 16, bold: true, color: X.S });
  D.txt(s, 'With typical errors, added by us. Dark: no value', { x: 6.78, y: 4.86, w: 5.95, h: 0.35, fontSize: 16, bold: true, color: X.A });
  [
    ['Noise', 'small random errors, larger far away'],
    ['Holes', 'at edges, on glass, on black things'],
    ['Range', 'no value beyond a few metres'],
    ['Delay', 'the picture arrives late'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 5.35, 2.86, 1.15);
    D.txt(s, r[0], { x: x + 0.2, y: 5.42, w: 2.5, h: 0.4, fontSize: 18, bold: true });
    D.txt(s, r[1], { x: x + 0.2, y: 5.82, w: 2.55, h: 0.6, fontSize: 14.5, color: X.G });
  });
  src(s, `Growing noise of a real depth camera: ${cites('khoshelham2012')}.`);
  D.deeper(s, 'C2.G7', 'models of sensors');

  s = D.slide(
    'Text top',
    'What a simulator leaves out',
    ['In each of the five questions of the loop something is missing or simplified.'],
    `THE GAP (4 min)
Let the class fill the three columns first. Take one robot, for example the coffee robot of A1, and ask: "What can happen in this building that is not in our file?"

LEFT OUT: these things do not exist in the simulator, unless somebody adds them.
APPROXIMATED: the simulator has them, but in a simpler form.
WRONG NUMBERS: the form is right, but the value was guessed or has changed.

The difference matters for the repair. Wrong numbers can be measured. Approximations can be made finer, for example with a smaller step. What was left out has to be noticed first, and for this you need the real robot.

EXAMPLES FROM THE LITERATURE
- Hwangbo and others (2019) taught the robot dog ANYmal to walk in simulation. An ideal motor was too far from the real one, so they measured the real motors and put a learned motor model into the simulator.
- Acosta and others (2022) threw a real cube on a table and compared with three simulators. Hits without a rebound were reproduced well, rebounds mostly not.

THE NAME: the difference between simulation and reality is called the reality gap, or sim-to-real gap. Part 2 is about closing it.`,
  );
  [
    ['Left out', X.A, 'not in the program at all', ['a loose screw', 'dust, water, wear', 'a motor that gets hot', 'a cable that pulls']],
    ['Approximated', X.T, 'there, but simpler than reality', ['time moves in steps', 'contact is a rule', 'parts are perfectly stiff', 'motors obey at once']],
    ['Wrong numbers', X.S, 'right in form, wrong in value', ['friction of the floor', 'mass and its centre', 'strength of the motors', 'noise of the sensors']],
  ].forEach((c, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 2.2, 3.89, 3.2);
    D.txt(s, c[0], { x: x + 0.28, y: 2.38, w: 3.4, h: 0.45, fontSize: 22, bold: true, color: c[1] });
    D.txt(s, c[2], { x: x + 0.28, y: 2.83, w: 3.4, h: 0.35, fontSize: 15, color: X.G });
    D.txt(s, c[3].map((t) => '- ' + t), { x: x + 0.28, y: 3.35, w: 3.4, h: 1.95, fontSize: 18, paraSpaceAfter: 7 });
  });
  D.txt(s, 'The difference between simulation and reality is called the **reality gap**. Each entry can make a robot fail outside.', { x: 0.6, y: 5.75, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `${cites('hwangbo2019', 'acosta2022')}.`);
  D.deeper(s, 'C2.G9', 'how large is the gap?');

  s = D.slide(
    'Text left',
    'Same robot, same program, another floor',
    [
      'A cart drives at 1 metre per second. Its program is short: when the wall is 40 cm away, block the wheels.',
      'It was tested in simulation with a friction of 0.8. It stops **33 cm** before the wall. Everything looks fine.',
      'Then the floor changes. With 0.2 it still stops, 14 cm before the wall. With 0.05, as on wet ice, it **hits the wall**.',
      'The program has no mistake. It was right for one number, and the real floor has another one.',
    ],
    `WHY A ROBOT THAT WORKS IN SIMULATION CAN FAIL OUTSIDE (4 min)
Show the first floor alone and ask: "Would you put this program on the real robot?" Then show the other two.

BY HAND: braking distance = v² / (2 μ g), without the small way that the cart needs to start braking.
μ = 0.8: 1 / (2 x 0.8 x 9.81) = 0.064 m, so 34 cm remain. Simulation 33 cm.
μ = 0.2: 0.255 m, 14.5 cm remain. Simulation 14 cm.
μ = 0.05: 1.02 m would be needed. The cart arrives at the wall with sqrt(1 − 2 x 0.05 x 9.81 x 0.40) = 0.78 m/s.

The simulator is not to blame either. It calculated the right movement for the number that we gave it.

WHAT TO DO: test with several values for everything that you do not know exactly, before the robot leaves the simulator. If the program works for all of them, the chance outside is much better, but it is no proof. The first test on the real robot still follows the rule of slide 7: nobody within reach, low speed, and a separate protective stop. This idea of many values is called domain randomisation and has its own topic in part 2 (C2.3).

"Friction 0.05, as on wet ice" is an order of magnitude, not a measured value.

THE CART: 4 blocked wheels on the floor, simulated with MuJoCo.`,
  );
  await figeq(s, G + 'C2_part1_topic1_other_floor.gif', 'Animation: three equal carts brake 40 centimetres before a wall on floors with friction 0.8, 0.2 and 0.05; the first stops 33 centimetres before the wall, the second 14, the third hits the wall', 'C2_part1_eq_brake', ['**v** speed, **g** = 9.81 m/s²', 'μ = 0.05 needs 1.02 m. Only 0.40\u00a0m are left.'], { fs: 19, split: 3.75, size: 15 });

  s = D.slide(
    'Text left',
    'Where the computing time goes',
    [
      'We measured two scenes: the robot dog standing on four feet, and the bowl with 70 objects.',
      'For the dog **half of the time** is spent on contact, for the bowl **nine tenths**.',
      'So a simulation becomes faster with fewer contacts and simpler shapes.',
      'Pictures take long, too. One camera picture took as long as 2,000 steps of the dog.',
    ],
    `TIME BUDGET (2 min)
Here is the answer to the question from the beginning of C2.1. Who guessed right?

MEASURED with the built-in timers of MuJoCo 4.2, one core of an Apple M5 Pro.
Dog (4 contacts, 2 ms step, about 200,000 steps per second): finding contacts 15 percent, contact forces 35, everything else 50 (places and masses 18, speeds and motors 9, the step itself 5, other work 18).
Bowl (198 contacts, 4 ms step, about 9,000 steps per second): 31, 59 and 10 percent.

PICTURES: one picture of 640 x 480 points took 10 milliseconds on this computer, without special settings. In 10 ms the dog makes 2,000 steps. Programs that draw on a strong graphics card are much faster.

REAL-TIME FACTOR: simulated time divided by real time. Webots shows it at the top of the window. Above 1 the simulation is faster than reality. Below 1, a program that uses the clock of the computer behaves differently. Use the clock of the simulator (in ROS 2 the setting is called use_sim_time).`,
  );
  s.addChart(
    pres.charts.BAR,
    [
      { name: 'finding contacts', labels: ['Robot dog, 4 contacts', 'Bowl, 198 contacts'], values: [15, 31] },
      { name: 'contact forces', labels: ['Robot dog, 4 contacts', 'Bowl, 198 contacts'], values: [35, 59] },
      { name: 'everything else', labels: ['Robot dog, 4 contacts', 'Bowl, 198 contacts'], values: [50, 10] },
    ],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 4.1, barDir: 'bar', barGrouping: 'stacked', chartColors: [HX.p, HX.a, 'B4BFC8'], barGapWidthPct: 55, ...D.chartFonts,
      catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, catAxisOrientation: 'maxMin', valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 100, valGridLine: { style: 'none' },
      showValue: true, dataLabelFormatCode: '0"%"', dataLabelFontSize: 17, dataLabelFontBold: true, dataLabelColor: X.INK, showLegend: true, legendPos: 'b', legendFontSize: 15, legendColor: X.INK,
      showTitle: true, title: 'Share of the computing time of one step', titleFontSize: 16, titleColor: X.INK,
      altText: 'Bar chart: robot dog 15 percent finding contacts, 35 percent contact forces, 50 percent everything else; bowl 31, 59 and 10 percent', objectName: 'Computing time',
    },
  );
  D.card(s, 5.7, 5.6, 7.03, 0.95);
  D.txt(s, 'Half of the time or more: **questions 2 and 3 of the loop.**', { x: 5.95, y: 5.6, w: 6.55, h: 0.95, fontSize: 17, valign: 'middle' });
  src(s, WHERE, 0.6, 6.66);
  D.deeper(s, 'C2.G3', 'how the forces are found');

  // ════════════════ C2.2
  D.section('C2.2 Choosing a simulator', 'C2.2');

  s = opener(
    'C2.2',
    'Which one should I take?',
    ['There is no best simulator. There is one that fits your question, your robot and your computer. Many people use more than one.'],
    'About 24 minutes',
    `Transition slide (2 min).
49 carts try to balance a pole. All of them run at the same time in one simulation, and each has slightly different settings. Those that failed turn dark. So one experiment becomes 49 experiments.

Programs for graphics cards do this with thousands of robots. It is one of the reasons why there are different simulators today.

Ask: "Which simulators do you know, besides Webots?" Somebody will mention games. That is right: a flight simulator, a racing game, a program for road traffic. Each was made for one purpose.`,
  );
  await D.fit(s, G + 'C2_part1_slide16_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: 49 small carts balance poles at the same time, some of them fail');

  s = D.slide(
    'Title only',
    'Four programs that you will meet',
    null,
    `THE FOUR (4 min)
All four contain the loop of C2.1. They differ in what is built around it.

GAZEBO was started in 2002 at the University of Southern California by Andrew Howard and his student Nate Koenig. In 2009 it was connected with ROS, the software with which the parts of a robot talk to each other (C1). Source: classic.gazebosim.org. Today there is a supported pair of versions for each ROS 2 (state of December 2026). It is a usual choice when the whole software of a robot is to be tested. Attention with old tutorials: "Gazebo Classic" has not been supported since January 2025. Commands that begin with "gazebo" instead of "gz" are from that time.

WEBOTS was started in 1996 at EPFL in Lausanne and has been open source since December 2018. Editor, physics, sensors and many finished robots are in one window. It runs on an ordinary laptop. Therefore we use it in this course.

MUJOCO stands for "multi-joint dynamics with contact". Emanuel Todorov and colleagues wrote it for research on control. Since 2021 it has belonged to Google DeepMind, who made it free. It is a library: you write a program, and it calculates.

ISAAC SIM AND ISAAC LAB come from NVIDIA. Isaac Sim makes realistic pictures and large worlds. Isaac Lab trains learning robots in thousands of copies. Since version 3 Isaac Lab also runs without Isaac Sim.

VERSION NUMBERS change every few months. They stand in C2.G10, with their dates.

The colours on this slide only separate the four.`,
  );
  {
    const f = [
      ['Gazebo', 'works closely with ROS', 'You want to test the whole software of a robot: driving, many sensors, several robots.', X.A, tb.TbTopologyStar3],
      ['Webots', 'everything in one window', 'You want to start on an ordinary laptop, with finished robots, an editor and sensors.', X.S, md.MdHandyman],
      ['MuJoCo', 'a fast calculator', 'You want to study movement and contact, or let robots learn. You write Python.', X.T, tb.TbMathFunction],
      ['Isaac Sim, Isaac Lab', 'pictures, and many copies', 'You need realistic pictures (Sim) or thousands of learning robots (Lab). Both need an NVIDIA graphics card.', X.OK, md.MdMovie],
    ];
    for (let i = 0; i < 4; i++) {
      const x = 0.6 + (i % 2) * 6.18,
        y = 1.35 + Math.floor(i / 2) * 2.4;
      D.card(s, x, y, 5.95, 2.2);
      D.dot(s, x + 0.22, y + 0.22, 0.8, f[i][3], '');
      await D.icon(s, f[i][4], x + 0.355, y + 0.355, 0.53, 'FFFFFF', f[i][0]);
      D.txt(s, f[i][0], { x: x + 1.2, y: y + 0.16, w: 4.6, h: 0.45, fontSize: 22, bold: true });
      D.txt(s, f[i][1], { x: x + 1.2, y: y + 0.6, w: 4.6, h: 0.35, fontSize: 16, color: X.G });
      D.txt(s, f[i][2], { x: x + 0.25, y: y + 1.13, w: 5.5, h: 0.95, fontSize: 16.5 });
    }
  }
  D.txt(s, 'All four contain the same loop. They differ in what is built around it.', { x: 0.6, y: 6.15, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `${cites('gazebo_releases', 'webots_github', 'mujoco_doc', 'isaacsim_notes', 'isaaclab_docs')}. State of December 2026.`);

  s = D.slide(
    'Title only',
    'Side by side: what each program needs',
    null,
    `COMPARISON (3 min)
Do not read the table aloud. Ask questions:
"You have a laptop with a Mac and no NVIDIA card. Which lines are out?" Isaac Sim and Isaac Lab. Gazebo is possible, but its own documentation calls the window on macOS unstable.
"You want to test a driving program that is written for ROS 2." Gazebo first, Webots possible, Isaac Sim if you have the hardware.
"You need 10,000 realistic pictures with labels." Isaac Sim, or Blender.

ISAAC SIM needs at least a graphics card like the RTX 4080 with 16 GB of memory, and 32 GB of main memory, says its documentation for version 6.3. ISAAC LAB asks for less, because it can now run without Isaac Sim and its pictures: an NVIDIA card of the generation "Turing" or newer.

PHYSICS ENGINE: the part that calculates the loop. Some programs let you exchange it. Gazebo uses DART if nothing else is chosen.

LICENCES: Webots, Gazebo and MuJoCo are under the free licence Apache 2.0. Isaac Sim and Isaac Lab are open too, but parts of them have other licences. Read them before you build a product.

MACOS: MuJoCo 4.2 runs only on Macs with an Apple chip.

This table shows the state of December 2026. Look at the project page before you install.`,
  );
  D.table(
    s,
    [
      ['Program', 'Runs on', 'Strong at', 'Together with ROS 2'],
      ['**Gazebo**', 'Linux recommended. Windows, macOS: limited', 'software of whole robots', 'one version for each ROS 2'],
      ['**Webots**', 'Windows, macOS, Linux; ordinary laptop', 'quick start, sensors, teaching', 'with an add-on'],
      ['**MuJoCo**', 'Windows, macOS, Linux; Python or C', 'movement, contact, learning', 'not included'],
      ['**Isaac Sim**', 'Windows, Linux; large NVIDIA card (16 GB)', 'realistic pictures, large worlds', 'built in'],
      ['**Isaac Lab**', 'Windows, Linux; NVIDIA card', 'learning in thousands of copies', 'through Isaac Sim'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.75, 4.75, 3.4, 2.23], fs: 16.5, rowH: [0.46, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'State of **December 2026**. Requirements change. Look at the page of the project before you install something.', { x: 0.6, y: 5.75, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `${cites('gazebo_install', 'gazebo_ros', 'webots_github', 'mujoco_doc', 'isaacsim_requirements', 'isaaclab_install')}.`);
  D.deeper(s, 'C2.G10', 'engines and versions');

  s = D.slide(
    'Text left',
    'Thousands of worlds at the same time',
    [
      'A robot that learns by trial and error needs a lot of practice. A graphics card can calculate thousands of robots at the same moment.',
      'In 2021, 4,096 copies of a robot dog learned to walk on uneven ground. Together they practised for **34 days**. On one graphics card this took less than **20 minutes**.',
      'Afterwards the real robot walked with the same program.',
    ],
    `PARALLEL SIMULATION (3 min)
THE CALCULATION, with the numbers of the paper (Rudin and others, 2021): 4,096 robots x 24 steps per round x 1,500 rounds x 0.02 s per step = 2,949,120 s = 34.1 days. One "step" here is one decision of the robot. The physics takes four smaller steps of 5 ms in this time.

The chart is drawn to scale: 34 days are 49,152 minutes. The second bar is there, but it is thinner than a line.

WHY A GRAPHICS CARD IS GOOD AT IT: it does the same calculation on many numbers at once. 4,096 copies of one robot are the same calculation with other numbers. A single robot does not become faster. MuJoCo's documentation says that its version for graphics cards can be ten times slower than the normal one for a single scene.

The program was Isaac Gym, the ancestor of Isaac Lab. The time includes the learning, not only the physics.

THE REAL ROBOT: that it walked afterwards is a result of this group with this robot, and no rule. For the first test of a learned program nobody stands within reach, the speed is low, and a separate protective stop works without the program.

WHAT AND HOW they learn is a topic of D2.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'Minutes', labels: ['Practice of all copies together', 'Time on the clock'], values: [49152, 20] }], {
    x: 5.7, y: 1.35, w: 7.03, h: 3.0, barDir: 'bar', chartColors: [HX.s, HX.a], barGapWidthPct: 45, ...D.chartFonts, catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, catAxisOrientation: 'maxMin',
    valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 62000, valGridLine: { style: 'none' }, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '#,##0', dataLabelFontSize: 16, dataLabelFontBold: true,
    showLegend: false, showTitle: true, title: 'Learning to walk on uneven ground, in minutes', titleFontSize: 16, titleColor: X.INK,
    altText: 'Bar chart drawn to scale: 49,152 minutes of practice against 20 minutes on the clock', objectName: 'Practice and time',
  });
  [
    ['4,096', 'robots at once', X.S],
    ['36,000', 'decisions of each robot', X.T],
    ['0.02 s', 'for each decision', X.A],
  ].forEach((c, i) => big(s, 5.7 + i * 2.39, 4.55, 2.25, c[0], c[1], c[2], 1.2));
  D.txt(s, '4,096 × 36,000 × 0.02 s = 2,949,120 s = 34 days', { x: 5.7, y: 5.9, w: 7.03, h: 0.45, fontSize: 18, bold: true, align: 'center' });
  src(s, `${cites('rudin2022')}.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'C2.G10', 'many copies at once');

  s = D.slide(
    'Title only',
    'Other names that you will read',
    null,
    `DICTIONARY (2 min)
These names stand in papers and job advertisements. One sentence for each is enough.

NEWTON is a physics engine for graphics cards, not a program with windows. Disney Research, Google DeepMind and NVIDIA started it; since September 2025 it has been a project of the Linux Foundation. Isaac Lab uses it.
MUJOCO WARP is MuJoCo for NVIDIA graphics cards. MJX is the version for the Python library JAX.
PYBULLET was used in many papers on robot learning. The last package for Python is 3.2.7 of January 2025.
COPPELIASIM was called V-REP until 2019.
CARLA is made for self-driving cars.
UNITY and UNREAL are engines for games. BLENDER is a program for 3D artists. They are used to make training pictures for cameras (part 2).

ADVICE: learn one simulator well. The ideas of this lecture are the same in all of them.`,
  );
  rows(
    s,
    [
      ['Newton', 'Physics engine for graphics cards, used by Isaac Lab. A common project of several companies', X.A],
      ['MuJoCo Warp, MJX', 'MuJoCo on the graphics card, for thousands of copies', X.T],
      ['PyBullet', 'You will find it in many papers on robot learning. Last version: January 2025', X.G],
      ['CoppeliaSim', 'Complete simulator with a window, formerly called V-REP', X.S],
      ['CARLA', 'Streets, traffic and weather for self-driving cars', X.INK],
      ['Unity, Unreal, Blender', 'From games and films. Used to make training pictures for cameras', X.OK],
    ],
    0.6, 1.35, 12.13, 0.7, 0.1, 3.3, { f1: 18, f2: 17 },
  );
  D.txt(s, '**Learn one simulator well.** The loop inside is the same in all of them.', { x: 0.6, y: 6.2, w: 12.1, h: 0.42, fontSize: 18 });
  src(s, `${cites('newton_github', 'mujoco_warp', 'pybullet', 'rohmer2013', 'carla')}. State of December 2026.`);

  s = D.slide(
    'Text top',
    'How to choose: five questions',
    ['Stop at the first answer that excludes a program.'],
    `CHOOSING (3 min)
Walk through the example with the class: a student wants to teach a robot arm to push objects to a line, by trial and error, on a laptop.
1. What is the question? A movement with contact, and learning.
2. What must be right? Contact and friction. Pictures are not needed, the simulator tells where the objects are.
3. Which computer? A laptop without an NVIDIA card. Isaac Sim and Isaac Lab are out.
4. What exists already? Models of several arms are in the MuJoCo Menagerie, a free collection.
5. Who can help? Many examples and an active forum.
Choice: MuJoCo. At the end: the same movement in a second simulator, for example Webots. If the result is very different, it depended on the simulator and not on the robot.

QUESTION 4 is very practical. A good model of a robot takes a lot of work. If a tested model exists for one simulator, this often decides.`,
  );
  [
    ['What do you want to find out?', 'the software, the movement, the camera?', X.INK],
    ['What must be right, and what may be wrong?', 'contact, pictures or sensors?', X.T],
    ['Which computer do you have?', 'a laptop, a strong graphics card?', X.S],
    ['Is there a finished model of your robot?', 'it saves a lot of work', X.OK],
    ['Who can help you?', 'colleagues, a forum, the manufacturer', X.A],
  ].forEach((r, i) => {
    const y = 2.2 + i * 0.86;
    D.card(s, 0.6, y, 7.4, 0.76);
    D.dot(s, 0.78, y + 0.12, 0.53, r[2], String(i + 1), { fs: 18 });
    D.txt(s, r[0], { x: 1.5, y: y + 0.06, w: 6.3, h: 0.35, fontSize: 18, bold: true });
    D.txt(s, r[1], { x: 1.5, y: y + 0.4, w: 6.4, h: 0.3, fontSize: 15, color: X.G });
  });
  D.card(s, 8.25, 2.2, 4.48, 4.2, { fill: X.DK });
  D.txt(
    s,
    ['**Example: an arm learns to push**', '[[p|1]]  a movement with contact', '[[p|2]]  friction right, pictures not needed', '[[p|3]]  laptop: Isaac Sim and Lab are out', '[[p|4]]  yes, in the MuJoCo Menagerie', '[[p|5]]  many examples, active forum', '**Choice:** MuJoCo. Last test in a second simulator'],
    { x: 8.5, y: 2.35, w: 4.0, h: 3.9, fontSize: 17.5, color: X.W, paraSpaceAfter: 11 },
  );

  const cases = [
    ['The delivery robot', 'A company wants to test its driving software with ROS 2 before the robot is built.', md.MdLocalShipping],
    ['The course', '80 students, old laptops, two hours per week.', md.MdSchool],
    ['The humanoid', 'It must learn to climb stairs. It will fall very often.', tb.TbStairsUp],
    ['The camera', 'It must find shiny screws in a box. We have no pictures yet.', md.MdPhotoCamera],
    ['The motor', '“Is this motor strong enough for a ramp of 10 degrees?”', md.MdElectricBolt],
  ];
  s = D.slide(
    'Text top',
    'You decide: which simulator would you take?',
    ['Two minutes in pairs. More than one answer can be right. The reason counts.'],
    `CASES (4 min)
Two minutes in pairs, then collect the answers and the reasons. The next slide shows our choice.

Remind them of the five questions of the last slide. For each case the second question is the important one.`,
  );
  cases.forEach((r, i) => {
    const x = 0.6 + (i % 3) * 4.12,
      y = 1.95 + Math.floor(i / 3) * 2.4;
    D.card(s, x, y, 3.89, 2.2);
    D.dot(s, x + 0.2, y + 0.2, 0.62, X.T, String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: x + 1.0, y: y + 0.2, w: 2.75, h: 0.62, fontSize: 18.5, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.22, y: y + 0.97, w: 3.5, h: 1.15, fontSize: 17 });
  });
  D.card(s, 8.84, 4.35, 3.89, 2.2, { fill: X.DK });
  D.txt(s, ['**For each case:**', '- What must be right?', '- What may be wrong?', '- Do you need a simulator at all?'], { x: 9.06, y: 4.35, w: 3.5, h: 2.2, fontSize: 17, color: X.W, valign: 'middle', paraSpaceAfter: 5 });

  s = D.slide(
    'Title only',
    'What we would take',
    null,
    `OUR ANSWERS (3 min)
Other answers can be right, too. Ask for the reason.

1. The whole software is the question. Webots with its ROS 2 add-on would work as well.
2. It runs everywhere, and everything is in one window.
3. Very many attempts are needed, pictures at first not.
4. Here light, metal and shadows must look right. The physics is almost unimportant.
5. A calculation with force, radius and torque answers this in a few minutes (A4). Simulation is not always the right tool.

Case 5 is the most important one.`,
  );
  rows(
    s,
    [
      ['1  Delivery robot', '**Gazebo.** The whole software with ROS 2 must run, many sensors are needed', X.T],
      ['2  Course', '**Webots.** It runs on ordinary laptops, and everything is in one window', X.T],
      ['3  Humanoid', '**Isaac Lab**, or **MuJoCo** on a graphics card. Many copies must fall at the same time', X.T],
      ['4  Camera', '**Isaac Sim** or **Blender**. Light and metal must look right, physics hardly matters', X.T],
      ['5  Motor', '**None of them.** Paper and pencil answer it in a few minutes, with the rules of A4', X.A],
    ],
    0.6, 1.35, 12.13, 0.85, 0.12, 2.75, { f1: 19, f2: 18 },
  );
  D.txt(s, '**Case 5 is the most important one:** ask first whether you need a simulator at all.', { x: 0.6, y: 6.3, w: 12.1, h: 0.42, fontSize: 18 });

  // ════════════════ C2.4
  D.section('C2.4 Building a world and a robot', 'C2.4');

  s = opener(
    'C2.4',
    'How do I build a world and a robot?',
    ['In Webots, a robot is a text file that you can read, change, compare and copy. We write one, part by part.'],
    'About 42 minutes',
    `Transition slide (2 min).
A small robot is put together: body, wheels, a ball at the back, battery, computer, a mast with a laser, a camera. In a simulator you do the same with words.

This topic is practical. If possible, open Webots during the lecture and build along. The six worlds step_1.wbt to step_6.wbt are part of this week's exercise, one for each step.

If you do not want to work live, the pictures on the next slides show every step. All of them are pictures from Webots.`,
  );
  await D.fit(s, G + 'C2_part1_slide23_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: the parts of a small robot fly in and form a robot');

  s = D.slide(
    'Title only',
    'Six steps from a box to a robot',
    null,
    `THE SIX STEPS (4 min)
This is the overview. The next slides look at the steps one after the other.

1. SHAPE: a coloured box. It hangs in the air, because it has no mass. The simulator only draws it.
2. MASS and collision shape: now it falls and lies on the floor. The battery and the computer are decoration here.
3. WHEELS, joints, motors: it stands. It could move, but no program tells it to.
4. A SENSOR at the front.
5. A PROGRAM: the wheels turn.
6. A WORLD with something in it: it drives to the wall and stops.

ADVICE: press play after every step and look. If you build everything first and then press play, you search for five mistakes at the same time.

The worlds are in the folder of the exercise: step_1.wbt to step_6.wbt. They have a control panel of their own: a question for each step, and a referee that measures.`,
  );
  [
    ['Shape', 'It hangs in the air: no mass'],
    ['Mass and collision shape', 'It falls and lies on the floor'],
    ['Wheels, joints, motors', 'It stands, but does not move'],
    ['A sensor', 'It measures distances'],
    ['A program', 'The wheels turn'],
    ['A world', 'It drives to the wall and stops'],
  ].forEach((c, i) => {
    const x = 0.6 + (i % 3) * 4.12,
      y = 1.3 + Math.floor(i / 3) * 2.72;
    D.card(s, x, y, 3.89, 2.6);
    D.img(s, A + `C2_part1_slide24_topic4_b${i + 1}.jpg`, x + 0.12, y + 0.12, 3.65, 1.62, 'Webots picture of step ' + (i + 1));
    D.dot(s, x + 0.15, y + 1.87, 0.5, X.T, String(i + 1), { fs: 17 });
    D.txt(s, c[0], { x: x + 0.78, y: y + 1.8, w: 3.05, h: 0.35, fontSize: 17, bold: true });
    D.txt(s, c[1], { x: x + 0.78, y: y + 2.14, w: 3.08, h: 0.35, fontSize: 14.5, color: X.G });
  });

  s = D.slide(
    'Text left',
    'A robot is a tree of words',
    [
      'Open a Webots world with a text editor. You find a **tree**: the robot contains a body, two wheels and a sensor. A wheel contains a shape, a collision shape and a mass.',
      'Everything that hangs below a part moves together with it. If the robot drives, the wheels come along.',
      'Because it is text, you can compare two versions, and a short program can write a hundred worlds.',
      'Other simulators use other words for the same idea. Read one format, and you can guess the others.',
    ],
    `THE TREE (3 min)
Show the text on the right and let the students find the robot, the wheel, the motor and the mass. They can read it without knowing the language.

THREE DOTS mean that something was left out here. The complete file is step_6.wbt. Its last lines are the referee, which measures for the control panel.

DEF and USE: DEF gives a name, USE takes the same thing again. The tyre is defined once and used a second time as the collision shape.

DENSITY −1 tells Webots to use the given mass. Without it the standard density of 1000 kg per cubic metre counts, and the mass is ignored.

FORMATS
Webots: .wbt for worlds, .proto for robots that are used again.
ROS: URDF for the robot (A5.6 shows one).
Gazebo: SDF for robot and world.
MuJoCo: MJCF.
Isaac Sim: USD, a format from the film industry. The ending says how it is stored: .usda is text, .usdc is binary and cannot be read in a text editor, and .usd can be both (openusd.org, FAQ, December 2026).
XACRO is a small language for writing URDF files with variables, so that the length of an arm stands in one place.
Programs convert one into the other. Shapes and joints usually survive; materials, contacts and sensors often have to be set again. After each conversion, test the robot (slide "Five tests").

FINISHED MODELS: before you build a known robot yourself, look at the manufacturer, in the MuJoCo Menagerie and in the Webots documentation.`,
  );
  D.code(
    s,
    `Robot {
  children [
    DEF BODY Shape { ... }           # what you see
    HingeJoint {                     # left wheel
      device RotationalMotor { name "left motor" }
      endPoint Solid {
        children DEF TYRE Shape { ... }  # a name
        boundingObject USE TYRE      # the same again
        physics Physics { density -1 mass 0.15 }
      }
    }
    DistanceSensor { name "eye" }
  ]
  boundingObject USE BODY            # what can touch
  physics Physics { density -1 mass 2.5 }     # kg
  controller "first_drive"           # your program
}`,
    5.7, 1.35, 7.03, 4.3, 14,
  );
  D.txt(s, ['Shortened. The same idea in five file formats:', '**Webots** .wbt   **ROS** URDF   **Gazebo** SDF   **MuJoCo** MJCF   **Isaac Sim** USD'], { x: 5.7, y: 5.8, w: 7.03, h: 0.75, fontSize: 14.5, paraSpaceAfter: 4 });

  s = D.slide(
    'Text left',
    'Steps 1 and 2: a shape and a mass',
    [
      'A shape alone is only a picture. The box falls when it gets a **mass** and a collision shape.',
      '**Weigh the real robot,** with its power disconnected. Numbers from a drawing program are often without cables, screws and battery.',
      'The **centre of mass** is the point where you could balance the robot on one finger. If you give none, Webots calculates it from the collision shape. That is wrong for a robot with a heavy battery in one corner.',
    ],
    `SHAPE AND MASS (3 min)
Pictures: step_1.wbt and step_2.wbt after pressing play.

CENTRE OF MASS: show it with a ruler and a small weight. In our file it is given: centerOfMass −0.01 0 0, one centimetre behind the middle.

BEFORE ANYBODY TOUCHES OR LIFTS A REAL ROBOT: the robot is down on a support, its power is disconnected, and this is checked (try to start it: nothing may move). An emergency stop is not enough, because the energy is still connected.

HOW TO FIND IT for a real robot: put it on two scales, one under the front and one under the back. If the front scale shows 1 kg and the back scale 2 kg, the centre is at one third of the distance, counted from the back.

DENSITY: if you give no mass, Webots calculates it from the volume and the density of water, 1000 kg per cubic metre. For a hollow robot this is much too heavy. In our files the density is set to −1, so the given mass counts.

VERY DIFFERENT MASSES: a heavy object that stands on a very light one makes the calculation of the contact forces difficult. C2.G3 shows a tower with 100 kg on top.`,
  );
  D.img(s, A + 'C2_part1_slide24_topic4_b1.jpg', 5.7, 1.35, 3.4, 2.13, 'Webots: a coloured box hangs in the air');
  D.img(s, A + 'C2_part1_slide24_topic4_b2.jpg', 9.33, 1.35, 3.4, 2.13, 'Webots: the box lies on the floor');
  D.txt(s, 'Only a shape: it hangs in the air', { x: 5.7, y: 3.53, w: 3.4, h: 0.35, fontSize: 14.5, bold: true });
  D.txt(s, 'With a mass: it falls', { x: 9.33, y: 3.53, w: 3.4, h: 0.35, fontSize: 14.5, bold: true });
  D.code(
    s,
    `boundingObject USE BODY
physics Physics {
  density -1                  # use the mass below
  mass 2.5                    # kg, from the scale
  centerOfMass [ -0.01 0 0 ]  # 1 cm behind the middle
}`,
    5.7, 4.1, 7.03, 2.0, 14.5,
  );
  src(s, `${cites('webots_physics')}.`, 5.7, 6.25, 7.03);

  s = D.slide(
    'Text left',
    'How hard is it to turn? The inertia',
    [
      'Two rollers have the same size and the same mass, 1 kilogram. Still, the solid one arrives first.',
      'A rolling object has to turn, too. The mass of the hollow roller is far from the axis, so it is harder to turn.',
      'The number for this is called **inertia**. Mass far away from the axis counts more: twice as far, four times as much.',
      'If you give no inertia, Webots calculates it from the collision shape, as if it were filled evenly.',
    ],
    `INERTIA (3 min)
THE RACE: a ramp of 12 degrees, 1.5 m long. Simulation (MuJoCo, step 2 ms): 1.49 s and 1.69 s. By hand the same: 1.49 s and 1.69 s.

BY HAND: t = sqrt(2 L (1 + k) / (g sin 12°)), with k = 0.5 for the solid and 0.95 for the hollow roller (its wall is thin; with a wall of no thickness k would be 1).

DEMONSTRATION: two bottles of the same mass on a tilted table, one with sand, one with an empty middle. Or: sit on an office chair, turn, and pull in your arms.

"TWICE AS FAR, FOUR TIMES AS MUCH": the distance is squared in the formula. The axis is the one around which the roller turns.

A COMMON MISTAKE: copying the inertia "1 1 1" from an example. For our robot of 2.5 kg this is 28 times too much around the vertical axis. It then turns like a plate of 1.8 m x 1.3 m. The body has 0.036 kg m². C2.G6 shows how to test the numbers of a file.`,
  );
  await D.fit(s, G + 'C2_part1_slide26_topic4_roll.gif', 5.7, 1.35, 7.03, 3.63, 'Animation: a solid and a hollow roller of the same mass and size roll down a ramp; the solid one needs 1.49 seconds, the hollow one 1.69');
  formula(s, 'C2_part1_eq_inertia', ['**I** inertia (kg m²), **m** mass, **r** radius', 'solid roller: **k = 0.5**, our hollow one: **k = 0.95**'], 5.7, 5.15, 7.03, 1.4, { fs: 26, split: 2.5, size: 15.5 });
  D.deeper(s, 'C2.G6', 'is this inertia possible?');

  s = D.slide(
    'Text left',
    'Step 3: a joint holds two parts together',
    [
      'A **joint** connects two parts and leaves only certain movements free. A **hinge** leaves one turning movement, as at a door or a wheel.',
      'A hinge needs an **axis**, the direction around which it turns, and an **anchor**, the point through which the axis goes.',
      'Our robot has two wheels and one ball at the back. With three points of contact it stands firmly.',
      'Press play now: it must stand still.',
    ],
    `JOINTS (3 min)
Read the code aloud. axis 0 1 0: the wheel turns around the y axis. In Webots and ROS, x points forwards, y to the left, z up. anchor: 8 cm in front of the middle, 14 cm to the left, 3 cm below.

THE TABLE shows the three classical mistakes. Let the students guess the reason from the picture in their head, then read the right column.

THREE POINTS: a chair with three legs does not wobble. With four, one leg is usually a little in the air. In a simulation such a robot can tremble.

OTHER JOINTS: a slider leaves one straight movement, as a drawer or a lift. Webots calls it SliderJoint, ROS a prismatic joint.

THE BALL at the back is a fixed ball in our file. It is made perfectly slippery (friction 0), because a real caster ball would roll.

A joint takes freedom away: a free part can move in six ways, three straight and three turning. The hinge leaves one of them.`,
  );
  D.code(
    s,
    `HingeJoint {
  jointParameters HingeJointParameters {
    axis 0 1 0              # turns around y
    anchor 0.08 0.14 -0.03  # in metres
  }
  endPoint Solid { ... }    # the wheel
}`,
    5.7, 1.35, 7.03, 2.2, 14.5,
  );
  D.table(
    s,
    [
      ['What you see', 'What is wrong'],
      ['The wheel turns like a door', 'The axis points in the wrong direction'],
      ['The wheel flies around the robot', 'The anchor was forgotten'],
      ['The robot turns on the spot', 'The two axes are opposite'],
    ],
    { x: 5.7, y: 3.8, w: 7.03, colW: [3.3, 3.73], fs: 16, rowH: [0.45, 0.55, 0.55, 0.55] },
  );
  D.deeper(s, 'C2.G5', 'how joints are calculated');

  s = D.slide(
    'Text left',
    'Step 3: a motor needs limits',
    [
      'Without limits a simulated motor does what it is told at once, with any force.',
      'A real motor has a largest speed and a largest **torque**, the turning effect of a force. It is measured in newton metres (Nm).',
      '**Take both numbers from the data sheet.** Without them, a program learns movements that no real motor can make.',
    ],
    `MOTOR LIMITS (2 min)
CALCULATE TOGETHER (12 rad/s and 1 Nm are example values for this small robot)
Fastest drive: 12 rad/s x 0.055 m = 0.66 m/s. (A radian per second is a turning speed: one full turn is 6.28 radians.)
Largest push of one wheel: 1 Nm / 0.055 m = 18 N. Two wheels: 36 N.
The robot weighs 2.85 kg x 9.81 = 28 N. With a friction of 1 the wheels can push with 28 N at most, less because the ball carries a part of the weight. So the wheels slip before the motors reach their limit.

IF YOU SET NOTHING, Webots uses 10 rad/s and 10 Nm as limits. Ten newton metres is a strong motor for such a small robot.

WHAT IS STILL MISSING: a real motor needs time to become fast, gets hot, has a gear with friction and play, and receives its command late. C2.G8 adds these effects one after the other.`,
  );
  D.code(
    s,
    `RotationalMotor {
  name "left motor"
  maxVelocity 12     # rad/s (one turn is 6.28 rad)
  maxTorque 1        # Nm
}`,
    5.7, 1.35, 7.03, 1.75, 15,
  );
  big(s, 5.7, 3.35, 3.4, '0.66 m/s', 'fastest drive without slipping: 12 rad/s × 0.055 m wheel radius', X.S, 1.55);
  big(s, 9.33, 3.35, 3.4, '18 N', 'largest push of one wheel, if it does not slip: 1 Nm ÷ 0.055 m', X.A, 1.55);
  D.card(s, 5.7, 5.15, 7.03, 1.3);
  D.txt(s, 'If the robot drives faster than 0.66 m/s in the simulator, something is wrong in the file.', { x: 5.95, y: 5.15, w: 6.55, h: 1.3, fontSize: 18, valign: 'middle' });
  src(s, `Meaning of the settings: ${cites('webots_motor')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C2.G8', 'models of motors');

  s = D.slide(
    'Text left',
    'Steps 4 and 5: a sensor and a program',
    [
      'The distance sensor sits at the front. Its values get a little **noise**, small random errors, so that they are not too good.',
      'The program repeats three things: read the sensor, decide, command the motors. A real robot works in the same way.',
      '**robot.step** tells the simulator to calculate the next 16 milliseconds. Then the program continues.',
      'The program stops the wheels when the sensor says 30 centimetres or less.',
    ],
    `SENSOR AND PROGRAM (3 min)
This is the loop from A1: sense, think, act.

LINE BY LINE
getBasicTimeStep: the time step of the world, 16 ms here.
getDevice: finds a part by its name in the file.
enable: switches the sensor on.
setPosition(inf): the motor turns without end. setVelocity sets the speed. Without the first setVelocity(0.0) the motor starts with its largest speed, before the program has seen anything.
while robot.step(...) != -1: one turn of the loop for each time step, until the world is closed.

THE NOISE in our file grows from nothing at 0 m to 1 percent at 2 m. This number is the standard deviation. At 30 cm it is 0.15 percent, 0.45 mm: two of three values are less than this away from the true one, and about 3 of 100 are more than 1 mm away.

NO PROTECTION: the program stops in front of a wall in a simulator. It protects nobody. A real robot must also stop if a value is missing or wrong, and a robot near people needs a separate protective function (E3).

KEEP THEM APART: the program knows only the sensor values and the motors. If a program asks the simulator "where am I exactly?", it can no longer run on a real robot. Use the exact position only for measuring how good the robot is.

6 rad/s x 0.055 m = 0.33 m/s. In one time step the robot moves 5 mm.

THE PICTURE is step 6: the robot has driven to the wall and stopped.`,
  );
  D.code(
    s,
    `robot = Robot()
STEP = int(robot.getBasicTimeStep())
eye = robot.getDevice("eye")
eye.enable(STEP)
motors = [robot.getDevice("left motor"),
          robot.getDevice("right motor")]
for motor in motors:
    motor.setPosition(float("inf"))   # turn without end
    motor.setVelocity(0.0)

while robot.step(STEP) != -1:         # repeat
    speed = 6.0 if eye.getValue() > 0.30 else 0.0
    for motor in motors:
        motor.setVelocity(speed)      # rad/s`,
    5.7, 1.35, 7.03, 3.5, 14,
  );
  D.img(s, A + 'C2_part1_slide24_topic4_b6.jpg', 5.7, 5.0, 2.6, 2.6 * 0.625, 'The robot has stopped in front of the wall');
  D.txt(s, '**The complete program** of our robot, without the line that loads Webots. You find it in the exercise: controllers/first_drive.', { x: 8.5, y: 5.0, w: 4.23, h: 1.6, fontSize: 16.5, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Three lines that are easily forgotten',
    null,
    `FORGOTTEN LINES (2 min)
Read the left column and let the students guess the effect before you point to the middle column.

1. In Webots a sensor is off until the program switches it on. "nan" means "not a number". The comparison nan > 0.30 is false, so our robot would also stand still.
2. A Webots motor is a position motor at first: it wants to turn to a certain angle and stay there. The start angle is 0, so it stays. With "infinite" as the goal it turns without end, and the speed can be set.
3. The simulator waits for the program. Without robot.step it waits for ever.

ONE MORE: STEP must be a multiple of the basic time step of the world.

If a robot does nothing, check these three lines first. It is the most frequent question in the exercises.`,
  );
  D.table(
    s,
    [
      ['Forgotten line', 'What you see', 'Why'],
      ['eye.enable(STEP)', 'The sensor gives “nan”, not a number', 'A sensor is off until the program switches it on'],
      ['motor.setPosition(float("inf"))', 'The robot does not move', 'The motor holds its start angle, as it was built to do'],
      ['robot.step(STEP)', 'Everything stands still, also the time', 'The simulator waits for your program'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.0, 3.9, 4.23], fs: 18.5, rowH: [0.55, 1.05, 1.05, 1.05] },
  );
  D.card(s, 0.6, 5.45, 12.13, 0.95);
  D.txt(s, '**The robot does nothing?** Look for these three lines first.', { x: 0.9, y: 5.45, w: 11.5, h: 0.95, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Step 6: a world that is worth driving in',
    null,
    `THE WORLD (3 min)
In an empty world almost every robot works. A useful world contains what can go wrong.

FLOOR: thick (10 cm or more, remember the ball and the wall), with a friction for which you have a reason.
OBSTACLES: at least one that the robot sees well and one that it sees badly, for example a table with thin legs.
THINGS THAT CHANGE: a door that is sometimes closed, a person who walks through.
LIGHT: important for cameras and light sensors.
SEED: random things in a computer come from a start number, the seed. With the same seed the same random numbers come again. For exactly the same run, the program, the computer and the settings must be the same, too (C2.G10).
REFEREE: a second program that knows the exact positions and measures. In Webots it is called a Supervisor.

WORLDS WRITTEN BY A PROGRAM: a Webots world is a text file. A short script can write 100 different rooms. Then the result is no longer "it works in my room" but "it works in 97 of 100 rooms". E3 comes back to this.

Ask: "What would you put into the world to test a robot that carries coffee through this building?" Door sills, glass doors, students, a wet floor, bags on the floor. That is a test plan.`,
  );
  {
    const c = [
      ['Floor', 'Thick, not a thin sheet. With a friction for which you have a reason', X.G, md.MdTexture],
      ['Obstacles', 'One that the robot sees well, and one that it sees badly', X.A, md.MdWarning],
      ['Things that change', 'A door that is sometimes closed. A person who walks through', X.S, md.MdDirectionsWalk],
      ['Light', 'Important for cameras and light sensors', X.P, md.MdLightMode],
      ['A fixed seed', 'The start number for all random things. The same seed gives the same random numbers', X.T, md.MdCasino],
      ['A referee', 'A second program that knows the exact positions and measures', X.INK, md.MdSports],
    ];
    for (let i = 0; i < 6; i++) {
      const x = 0.6 + (i % 3) * 4.12,
        y = 1.35 + Math.floor(i / 3) * 2.3;
      D.card(s, x, y, 3.89, 2.1);
      D.dot(s, x + 0.22, y + 0.22, 0.65, c[i][2], '');
      await D.icon(s, c[i][3], x + 0.335, y + 0.335, 0.42, c[i][2] === X.P ? '17212B' : 'FFFFFF', c[i][0]);
      D.txt(s, c[i][0], { x: x + 1.05, y: y + 0.22, w: 2.75, h: 0.65, fontSize: 19, bold: true, valign: 'middle' });
      D.txt(s, c[i][1], { x: x + 0.22, y: y + 1.0, w: 3.5, h: 1.0, fontSize: 16 });
    }
  }
  D.txt(s, 'A Webots world is a text file. **A short script can write 100 different rooms**, and you test your robot in all of them.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Text left',
    'Three accidents at the start',
    [
      '**Parts overlap.** The simulator pushes them apart in a few steps. The upper box is shot into the air.',
      '**The collision shape is missing.** The robot looks perfect and falls through the floor, without any message.',
      '**The weight is too high.** With 9 kilograms on top of a mast, braking tips the robot over. The real robot would fall as well: here the simulator has done its job.',
    ],
    `ACCIDENTS (3 min)
All three were calculated with MuJoCo and are shown in slow motion, each at its own speed.

HOW TO FIND THEM
1. Overlap: let the simulator show the collision shapes (Webots: View, Optional Rendering). Leave a gap of one millimetre between parts that do not touch.
2. Falling through: both the robot and the floor need a collision shape.
3. Tipping: let the simulator show the centre of mass.

Ask before the third one: "Is this a mistake in the model?" It depends. If the real robot has this mast, the simulation has saved you a broken robot.

HALVING: delete half of the robot. Does the accident still happen? Then the mistake is in the other half. This finds a mistake in a few steps, in every kind of software.`,
  );
  await fig(s, G + 'C2_part1_slide30_topic4_mist.gif', 'Animation: three broken robots; in the first a box is shot upwards, the second falls through the floor, the third tips over when it brakes', {
    cap: 'In slow motion. MuJoCo.',
    key: '**What to do first:** show the collision shapes, halve the time step, delete half of the robot and try again.',
  });

  s = D.slide(
    'Title only',
    'What you see, and what helps',
    null,
    `REFERENCE TABLE (2 min)
Not to be read aloud. Students can photograph this slide.

SLOW MOTION: many drawing programs save millimetres, simulators calculate in metres. The robot is then 340 metres long. Gravity stays the same, so a fall over its own height takes about 32 times longer (the square root of 1000). It looks like slow motion.

TREMBLING: a step that is too long for a hard contact, or a detailed mesh as a collision shape.

TURNS TOO SLOWLY: the copied inertia "1 1 1", 28 times too large for our robot.

WHEELS SPIN: in Webots the friction belongs to a pair of materials (ContactProperties).

DIFFERENT EACH TIME: random numbers without a fixed seed, a program that uses the clock of the computer, or several threads for the physics (C2.G10).`,
  );
  D.table(
    s,
    [
      ['What you see', 'Probable reason', 'What helps'],
      ['Moves as if in slow motion', 'Millimetres read as metres', 'Scale by 0.001'],
      ['Trembles while it stands', 'Step too long, or a detailed collision shape', 'Smaller step, simple shapes'],
      ['Turns much too slowly', 'Inertia copied from another robot', 'Calculate it from mass and size'],
      ['Wheels spin, robot stays', 'No friction, or the body lies on the floor', 'Check the material and the height'],
      ['Another result each time', 'No fixed seed, or the clock of the computer', 'Fix the seed, use simulated time'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 4.9, 4.03], fs: 17.5, rowH: [0.5, 0.78, 0.78, 0.78, 0.78, 0.78] },
  );
  D.txt(s, 'The simulator shows what you wrote, and not always what you meant.', { x: 0.6, y: 6.15, w: 12.1, h: 0.42, fontSize: 18 });

  s = D.slide(
    'Text top',
    'Five tests: calculate first',
    ['Before you trust a model, test it. Each of these tests has an answer that you can find with paper and pencil. Fill in the empty column.'],
    `FIVE TESTS, PART 1 (3 min)
Give the class two minutes for the last column. The data stand on the slide.

1. A robot without a command should not move: 0.
2. Speed = 6 rad/s x 0.055 m = 0.33 m/s. Time for 1 m = 1 / 0.33 = 3.03 s.
3. The wheel should have rolled 1.000 m. The way of a wheel is its radius times the angle in radians: 1 m needs 1 / 0.055 = 18.2 radians, almost three turns.
4. Straight on: 0 to the side.
5. Ordered: 0.30 m.

WHY CALCULATE FIRST? If you see the result first, almost every number looks reasonable.

The next slide shows what Webots says.`,
  );
  D.table(
    s,
    [
      ['Test', 'What you know', 'Your answer'],
      ['**1  Stand still** for one second', 'no command', ''],
      ['**2  Drive one metre:** how long?', 'speed = radius 0.055 m × 6 rad/s', ''],
      ['**3  Ask the wheel:** how far has it rolled?', 'the robot has driven 1.000 m', ''],
      ['**4  Straight on:** how far to the side?', 'both wheels turn equally fast', ''],
      ['**5  Stop in front of the wall:** at which distance?', 'the program stops at 0.30 m', ''],
    ],
    { x: 0.6, y: 2.25, w: 12.13, colW: [5.2, 4.6, 2.33], fs: 18, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );

  s = D.slide(
    'Text left',
    'Five tests: what Webots says',
    [
      'The differences are small, and each has a reason. The robot needs a moment to start, the wheels slip a little, braking takes time.',
      'If a test fails, look for the reason. Do not change numbers until it fits.',
      'A side error of 0.0 mm tells you something, too: this world is **too perfect**.',
    ],
    `FIVE TESTS, PART 2 (3 min)
Webots R2027a, on macOS, December 2026. The students see the results of tests 1 (step_3), 2 (step_5) and 5 (step_6) in the control panel of the exercise. Tests 3 and 4 come from our own test program with the same robot.

1. Moved by 0.2 mm, sunk in by 0.5 mm. A robot that creeps away while it stands has a problem with its contacts.
2. 3.09 s instead of 3.03 s. The first command comes one step after the start (0.016 s), the robot starts from rest, and the time is counted in whole steps.
3. The encoder says 1.006 m for 1.000 m. An ENCODER is the sensor that counts how far a wheel has turned. The wheel slips by 0.6 percent. This is the beginning of the error with which robots lose their way (B1, C3).
4. 0.0 mm. The world is perfectly symmetric.
5. 0.29 m, measured from the sensor to the wall. The program sees the wall once per step, and the cart moves 5 mm in a step; then it brakes. The noise is small here: standard deviation 0.45 mm, so about 3 of 100 values are more than 1 mm off. Ten runs with other random numbers all gave 0.29 m.

The housing of the sensor is 2 cm long, so its front is 1 cm closer to the wall.

All five tests can be repeated: C2/C2_part1_webots_tests, world cart.wbt. There the robot stands for 1 s first, and the clock of test 2 starts with the first command. So test 2 gives 3.06 s there.

MORE TESTS for other robots: drop it from 10 cm. Let an arm hang and swing. Switch off gravity. Switch off the motors and watch whether the energy grows.

SOFTWARE PEOPLE call such small checks unit tests. Put them into a script and run them after each change of the model.`,
  );
  D.table(
    s,
    [
      ['Test', 'By hand', 'In Webots'],
      ['1  Stand still for 1 s', '0 mm', '0.2 mm'],
      ['2  Drive 1 m', '3.03 s', '3.09 s'],
      ['3  Way that the wheel rolled', '1.000 m', '1.006 m'],
      ['4  Error to the side', '0 mm', '0.0 mm'],
      ['5  Stops before the wall', '0.30 m', '0.29 m'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.75, 1.55, 1.73], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.2);
  D.txt(s, '**Put the five tests into a script.** Run it after each change of the model.', { x: 5.95, y: 5.2, w: 6.55, h: 1.2, fontSize: 19, valign: 'middle' });
  src(s, 'Our measurements, Webots R2027a: the worlds step_3, step_5 and step_6 of the exercise, and a test program.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text top',
    'How much detail does a model need?',
    ['It depends on your question. More detail means more numbers to measure, more computing time and more places for mistakes.'],
    `HOW MUCH DETAIL (3 min)
Four questions about the same robot dog.

1. "How long does the delivery route take?" The robot is a point that moves along a line. One number is enough: how far it has come.
2. "Does it fit through the door?" A box that drives and turns: x, y and the angle.
3. "Does it fall on the stairs?" All joints, masses, contacts, and motors with limits. The state has 37 numbers.
4. "Does the knee break?" Our model of the dog cannot answer this, because all its parts are perfectly stiff. Some robot simulators can also calculate parts that bend (MuJoCo since version 3.0). But for "does it break?" you need the data of the material, the bending, and a rule for when it breaks. Programs for the strength of materials do this: they cut the part into very many small elements.

START SIMPLE: begin with the simplest model that can answer the question. Add detail when a comparison with reality shows that something is missing.

This closes part 1. One question is left, and it is the subject of part 2: is the result true?`,
  );
  [
    ['How long does the route take?', 'a point that moves', '1', 'number: the place on the route', X.S],
    ['Does it fit through the door?', 'a box that drives and turns', '3', 'numbers: x, y and angle', X.T],
    ['Does it fall on the stairs?', 'joints, masses, contacts, motors with limits', '37', 'numbers in the state', X.A],
    ['Does the knee break?', 'another kind of program: the part is cut into small elements', 'very many', 'elements, bent and stretched', X.INK],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 2.45, 2.86, 3.35);
    D.txt(s, r[0], { x: x + 0.22, y: 2.58, w: 2.45, h: 0.8, fontSize: 19, bold: true, color: r[4] });
    D.txt(s, r[1], { x: x + 0.22, y: 3.45, w: 2.45, h: 0.95, fontSize: 16 });
    D.txt(s, r[2], { x: x + 0.22, y: 4.42, w: 2.45, h: 0.65, fontSize: i === 3 ? 26 : 34, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, r[3], { x: x + 0.22, y: 5.1, w: 2.45, h: 0.55, fontSize: 14, color: X.G });
  });
  D.txt(s, '**Start with the simplest model that can answer your question.** Add detail only when something is missing.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 18 });

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'C2');

  s = D.slide(
    'Text left',
    'This week in simulation: your simulator against Webots',
    [
      'Two balls fall from 1 metre. Webots moves the grey one, a very short simulator that you can change moves the orange one.',
      '**1. Guess first:** the floor takes no energy out of the orange ball. How high is its first jump? The first run starts by itself.',
      '**2.** Unzip **C2_1_your_simulator.zip** and open **worlds/duel.wbt** in Webots. A **control panel** opens in your browser.',
      '**3.** The settings of the orange ball are bad. Find out why and repair it. Then make the floor harder and throw the ball.',
      '**Extra:** step_1.wbt to step_6.wbt are the six steps of this lecture.',
    ],
    `THE EXERCISE (3 min)
The animation is a recording with good settings: METHOD = "semi", K = 20000, D = 48. The curves of the two balls lie almost on top of each other. Do not tell the values of the settings: experiment 5 asks for D. As delivered, the settings are bad on purpose.

THE GUESS COMES FIRST, because the first run is experiment 1 and starts as soon as the world is open (if it is paused: press play). Everybody writes down lower than 1 m, 1 m, or higher.

SETTINGS: the control panel in the browser has all settings and the same six experiments. The same numbers stand at the top of controllers/duel/duel.py. Whoever prefers the program changes them there, saves, and reloads the world.

After 6 seconds the console prints a table: how high the ball jumped after the first contact, the deepest point of the whole run, and the highest point of the last two seconds, for both balls. The panel shows these numbers for the orange ball. For the grey ball it shows the first jump and the curve; the two other numbers are only in the console. The board in the world changes its scale when a ball jumps higher.

Open the world once on your own computer before the lecture. Nothing has to be downloaded.

FOR FAST STUDENTS (in the README): small steps only in the contact, a floor that only pushes, two balls that hit each other.`,
  );
  await D.fit(s, G + 'C2_part1_slide34_simulation_ex1.gif', 5.7, 1.35, 7.03, 4.6, 'Recording: two balls jump next to a ruler in Webots, a board draws both heights');
  cap(s, 'With good settings the two curves lie almost on top of each other.', 5.7, 6.03, 7.03, 0.3);
  D.txt(s, '**Nothing is collected and nothing is graded.**', { x: 5.7, y: 6.35, w: 7.03, h: 0.35, fontSize: 16 });

  // pictures: C2_part1_panel_pictures.py
  s = D.slide(
    'Text left',
    'The control panel: open, predict, run',
    [
      'Open an experiment, choose what you expect, and press the button.',
      'You see the height of both balls. Every finished run becomes a line in a table.',
      'Under **Your own values** you can change everything yourself.',
      'The same values stand at the top of the program **duel.py**.',
    ],
    `THE PANEL (2 min)
Show it once live with experiment 1. Put the browser beside the Webots window. "Fast" at the top runs the simulation faster than real time. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

THE PICTURES: on the left experiment 3 is open, before its run. On the right a run has just begun: both balls still fall, so the two lines lie on each other. Orange is the student's simulator, the dashed line is Webots. The pictures show no result, because the experiments come on the next slides.

THE SIX STEPS have a panel of their own, with its own runs. Open worlds/step_1.wbt in Webots.`,
  );
  await D.fit(s, A + 'C2_part1_exercise_panel.png', 5.7, 1.35, 3.6, 4.9, 'Control panel in the browser: experiment 3 is open. It asks whether a harder floor is more realistic, offers two answers, and has two buttons, K = 20,000 and K = 300,000');
  await D.fit(s, A + 'C2_part1_exercise_panel_run.png', 9.45, 1.35, 3.28, 4.9, 'The panel at the beginning of a run: three numbers, and the height of both balls over the time. Both balls still fall, and the two lines lie on each other');

  s = D.slide(
    'Text left',
    'The simulator that you will repair',
    [
      'This function takes one step. It receives the height **z**, the speed **v** and the step **dt**, and returns the new height and speed.',
      'New is the number **D**, the damping. It takes energy out of the bounce.',
      'Look at the last line. The height uses the **old** speed. Do you remember the pendulum?',
    ],
    `THE PROGRAM (2 min)
Names: z is the height of the MIDDLE of the ball here, so the ball touches the floor when z is smaller than its radius of 0.10 m. In the lecture we used the height of the lowest point.

force: positive means up. −MASS * G is the weight.
K * depth: the spring. −D * v: the damper. While the ball sinks in, v is negative, so the damper pushes up. While it comes back, v is positive, and the damper pulls down.

The version on the slide is shortened. In duel.py there is one more condition: the floor has a thickness (FLOOR), so that the ball can fall through a thin floor in experiment 6. There you also choose between the old and the new speed with METHOD = "explicit" or "semi". This slide shows "explicit", as delivered.

DEMONSTRATION: let one student play the computer. He or she holds the values z and v, the class calculates one step.`,
  );
  D.code(
    s,
    `def step(z, v, dt):
    force = -MASS * G               # gravity
    depth = RADIUS - z              # in the floor?
    if depth > 0:
        force += K * depth - D * v  # push back
    a = force / MASS
    return z + dt * v, v + dt * a`,
    5.7, 1.35, 7.03, 2.55, 15,
  );
  D.table(
    s,
    [
      ['Setting', 'Meaning', 'As delivered'],
      ['METHOD', 'old or new speed for the place', '"explicit"'],
      ['DT', 'length of one step', '0.004 s'],
      ['K', 'stiffness of the floor', '2000 N/m'],
      ['D', 'damping of the floor', '0 Ns/m'],
    ],
    { x: 5.7, y: 4.15, w: 7.03, colW: [1.7, 3.33, 2.0], fs: 16, rowH: [0.42, 0.46, 0.46, 0.46, 0.46] },
  );
  cap(s, 'Shortened. The complete function is in controllers/duel/duel.py.', 5.7, 6.5, 7.03, 0.3);

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
Write the predictions down before each run. Number 1 runs as soon as the world is open, so its guess came on the slide before. It takes ten seconds per line. A wrong prediction is the interesting one.

The experiments have the same numbers in the README and here. In duel.py the settings are the names in capital letters. Each line starts from the settings as delivered: METHOD = "explicit", DT = 0.004, K = 2000, D = 0, FLOOR = 10, START_SPEED = 0. So before experiment 5 DT goes back to 0.004, and before experiment 6 D goes back to 0.

Experiments 1 to 4 repeat what the lecture has shown. Experiments 5 and 6 are new.

EXPERIMENT 5: one value is too small and one too large. Then the students halve the interval: first 60, and if the ball jumps too low, the middle between 20 and 60. A jump between 0.33 and 0.38 m is good enough.

If students work alone, tell them to stop here. The results are on the next slide.

Experiment 6 needs four settings at once: METHOD = "semi", K = 300000, FLOOR = 0.02, START_SPEED = -40. Run it with DT = 0.004 and then with 0.0005.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Settings in duel.py', 'Write down first'],
      ['**1  As delivered**', 'nothing changed', 'How high does the ball jump?'],
      ['**2  The new speed**', 'METHOD = "semi"', 'And now?'],
      ['**3  Harder floors**', '"semi", K = 20000, then K = 300000', 'Is harder also better?'],
      ['**4  Smaller steps**', '"semi", K = 300000, DT = 0.0005', 'How many more steps?'],
      ['**5  As high as Webots**', '"semi", K = 20000, D = 20, then 100. Then find D', 'Is it nearer to 20 or to 100?'],
      ['**6  Thrown at 40 m/s**', '"semi", K = 300000, FLOOR = 0.02, START_SPEED = -40, DT = 0.004, then 0.0005', 'Can the ball miss the floor?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.9, 4.23], fs: 16.5, rowH: [0.46, 0.66, 0.66, 0.66, 0.66, 0.66, 0.86] },
  );
  D.txt(s, '**Each line starts from the settings as delivered.** Write your predictions on paper. The next slide has our results.', { x: 0.6, y: 6.3, w: 12.1, h: 0.4, fontSize: 18 });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (4 min)
"First jump" is the height of the lowest point after the first contact. Start: 1 m. "Deepest point" belongs to the whole run of 6 seconds, so it can come from a later contact. The ball of Webots jumps to 0.35 m and sinks in by 11 mm.

1. The old speed adds energy: 1.81 m after the first contact, up to 5.77 m in the last two seconds.
2. The place now uses the new speed: 1.00 m each time. The energy is not kept exactly: the six jumps are between 1.0004 and 1.0026 m, within 0.3 percent of the start. But the ball sinks in by 104 mm, more than its radius. The floor is like a mattress.
3. K = 20000: 0.95 m and 33 mm, good. Later jumps go up to 1.07 m. K = 300000: 3.87 m, later more than 30 m. It sinks in by 11 mm at the first contact and by 28 mm later. The limit of the time step is 2 / sqrt(300000) = 3.65 ms, and we use 4 ms. With such a long step the height is chance: from 1 mm higher or lower the first jump is 2.87 m or 5.01 m.
4. With 0.5 ms the hard floor works: 0.98 m, 8 mm deep. It costs eight times as many steps.
5. D = 20 gives 0.66 m, D = 100 gives 0.09 m, and D = 48 gives 0.36 m. In the world file of Webots stands a bounce of 0.6: 0.6 x 0.6 = 0.36 of the height. Webots reached 0.35 m.
6. With 4 ms the ball moves 16 cm per step and goes through the floor of 2 cm. With 0.5 ms it is found, sinks in by about 7 cm and jumps to 83 m. By hand, without losses: 40² / (2 x 9.81) + 1 = 82.5 m. The ball of Webots loses energy and jumps to 29 m.

SINKS IN BY 7 cm, although the floor is only 2 cm thick? For our program the floor is a rule: it pushes upwards until the middle of the ball has passed the lower side. That is a range of 12 cm (2 cm of floor and 10 cm of radius). With 16 cm per step the program can miss this range. The ball then still overlaps the floor a little, but it is pushed no more.

The values of the orange ball can be calculated without Webots, too: C2/C2_part1_numbers.py duel gives the same numbers. The grey ball exists only in Webots.

Ask at the start of the next lecture: "In which experiment was your prediction wrong?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'First jump', 'Deepest point', 'What it shows'],
      ['**1  As delivered**', '1.81 m, later 5.77 m', '28 cm', 'the old speed adds energy'],
      ['**2  The new speed**', '1.00 m each time', '10 cm', 'the height stays within 0.3%, but the floor is too soft'],
      ['**3  Harder floors**', '0.95 m, then **3.87 m**', '3.3 cm, 2.8 cm', 'the step is too long for a very hard floor'],
      ['**4  Smaller steps**', '0.98 m', '0.8 cm', 'it works, with 8 times as many steps'],
      ['**5  As high as Webots**', 'D = 48: 0.36 m', '2.4 cm', 'damping takes out energy (Webots: 0.35\u00a0m)'],
      ['**6  Thrown at 40 m/s**', '4\u00a0ms: **falls through**, 0.5\u00a0ms: 83\u00a0m', '7 cm', 'one step of 16 cm can miss a thin floor'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 3.0, 1.85, 4.38], fs: 16.5, rowH: [0.46, 0.66, 0.66, 0.66, 0.66, 0.66, 0.8] },
  );
  D.txt(s, '**A few lines are already a simulator.**', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, 'Our runs in Webots R2027a, 6 seconds each.');

  s = D.slide(
    'Title only',
    'Three sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers of the topics and ask three students to complete the sentences.

NEXT, part 2: a simulation that runs is not yet a simulation that is right. How large is the gap to reality, how does a program get to the real robot, and how can learning prepare a robot for a world that nobody has measured?

UNTIL THEN: nobody tries a program of this exercise on a real robot without the steps of part 2. A good result in a simulator is no proof.`,
  );
  H.takeaway(
    s,
    [
      ['C2.1', 'A simulator is a loop: who touches whom, which forces, one small step in time. It knows only what is in its file.', X.A],
      ['C2.2', 'There is no best simulator. Ask what must be right, which computer you have, and which models exist.', X.S],
      ['C2.4', 'A Webots robot is a text file. Build it in small steps, press play after each one, and test it with numbers that you calculated before.', X.T],
    ],
    1.35,
    1.55,
  );
  D.txt(s, '**One question is still open: is the result true?** That is part 2.', { x: 0.6, y: 6.1, w: 12.1, h: 0.45, fontSize: 18 });

  const quizNotes = (where) => `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with the neighbour. The answers are on the ${where}, so that readers without a teacher can check themselves, too.`;
  H.quiz(
    [
      {
        name: 'small steps and contacts',
        notes: quizNotes('slide after the next one'),
        ask: [
          'A ball is 0.7 m high and falls at 2 m/s. The step is 0.1 s, gravity 10 m/s². First the speed, then the place: what comes next?',
          '50 objects lie in a box. How many pairs could touch each other?',
          'A ball 4 cm wide flies at 15 m/s towards a wall 3 cm thick. The step is 8 ms. Can it pass through the wall?',
          'A part of 2 kg stands on a floor with K = 80,000 N/m. Which step is the limit?',
        ],
      },
      {
        name: 'robots and reality',
        notes: quizNotes('next slide'),
        ask: [
          'A box has a friction of 0.6 on a ramp. At which angle does it start to slide?',
          'A simulated robot falls from a table as if in slow motion. What do you check first?',
          'A robot looks perfect and sinks through the floor. There is no message. What is missing?',
          'Your program works in simulation. Name three things that can still make the real robot fail.',
        ],
      },
    ],
    [
      '**−3 m/s** (3 m/s downwards) **and 0.4 m.** First −2 − 10 × 0.1, then 0.7 − 3 × 0.1.',
      '**1,225** pairs: 50 × 49 / 2.',
      '**Yes.** It moves 12 cm per step. Ball and wall together are only 7 cm thick.',
      '**10 ms** = 2 / √(80,000 / 2). A tenth of it, 1 ms, is a good start.',
      '**31 degrees.** The tangent of 31° is 0.6.',
      '**The size.** Probably millimetres were read as metres.',
      '**The collision shape**, at the robot or at the floor.',
      'For example another **friction**, a **delay**, a **weaker motor**, sensor noise, a loose cable.',
    ],
    `ANSWERS (3 min)
1. Speed −2 − 10 x 0.1 = −3 m/s. Height 0.7 − 3 x 0.1 = 0.4 m. It is a line of the table in C2.1.
2. 50 x 49 / 2 = 1,225.
3. 15 x 0.008 = 0.12 m per step. Ball and wall together are 0.04 + 0.03 = 0.07 m. It can happen that no step falls into this range.
4. 2 / sqrt(80000 / 2) = 2 / 200 = 0.01 s. Take a much shorter step, about 1 ms. The limit is no guarantee: for a part that bounces the result is poor already below it.
5. arctan 0.6 = 31 degrees.
6. Probably millimetres were read as metres, so the robot is a thousand times too large.
7. In Webots it is called boundingObject. The robot and the floor both need one.
8. Many answers are right. Sort them into the three groups: left out, approximated, wrong numbers.`,
  );

  D.terms(
    [
      ['Simulator', 'A program that calculates, in small steps, how a robot and its surroundings move.', 'C2.1'],
      ['Model', 'The description with which we calculate. It contains what is important and leaves out the rest.', 'C2.1'],
      ['Time step', 'The short time that one turn of the loop covers, for example 4 thousandths of a second.', 'C2.1'],
      ['Acceleration', 'How much the speed changes in one second. Gravity: about 10 metres per second, each second.', 'C2.1'],
      ['State', 'All numbers that the program must remember to calculate the next moment. A stiff object that flies freely: 13.', 'C2.1'],
      ['Semi-implicit Euler', 'A simple way to take a step: first the new speed, then the new place with this speed.', 'C2.1'],
      ['Visual shape', 'The shape that is drawn on the screen. It cannot touch anything.', 'C2.1'],
      ['Collision shape', 'The simple shape that can touch other things. In Webots it is called boundingObject.', 'C2.1'],
      ['Contact', 'A place where two objects touch, with a direction and a small depth.', 'C2.1'],
      ['Stiffness K', 'How hard a spring or a floor pushes back, in newtons for each metre of depth.', 'C2.1'],
      ['Damping', 'A force against the movement. It takes energy out, so that a bounce becomes smaller.', 'C2.1'],
      ['Friction coefficient μ', 'The largest friction force divided by the pressing force. It belongs to a pair of materials.', 'C2.1'],
      ['Tunnelling', 'A fast object passes through a thin one, because no step falls on the moment of contact.', 'C2.1'],
      ['Noise', 'Small random errors of a sensor.', 'C2.1'],
      ['Reality gap', 'The difference between what happens in simulation and what happens in reality.', 'C2.1'],
      ['Physics engine', 'The part of a simulator that calculates the loop. Some simulators can exchange it.', 'C2.2'],
      ['Graphics card', 'A computer part that does the same calculation on thousands of numbers at once.', 'C2.2'],
      ['ROS 2', 'Free software with which the programs of a robot exchange messages.', 'C2.2'],
      ['URDF, SDF, MJCF, USD', 'Formats that describe robots and worlds for different programs. The first three are text, USD can also be binary.', 'C2.4'],
      ['Centre of mass', 'The point where you could balance an object on one finger.', 'C2.4'],
      ['Inertia', 'How hard it is to start or stop the turning of an object. Mass far from the axis counts most.', 'C2.4'],
      ['Joint', 'A connection of two parts that leaves only certain movements free. A hinge leaves one turn.', 'C2.4'],
      ['Torque', 'The turning effect of a force. For a force at a right angle to the axis: force times the distance between its line and the axis, in newton metres.', 'C2.4'],
      ['Seed', 'The start number of all random numbers. The same seed gives the same random numbers again.', 'C2.4'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Simulators and their manuals',
        ids: ['webots_github', 'webots_worldinfo', 'webots_contact', 'webots_physics', 'webots_motor', 'gazebo_releases', 'gazebo_install', 'gazebo_physics', 'gazebo_classic', 'gazebo_ros', 'mujoco_doc', 'mujoco_computation', 'mujoco_speculative', 'mujoco_changelog', 'mujoco_warp', 'isaacsim_notes', 'isaacsim_requirements', 'isaaclab_docs', 'isaaclab_releases', 'isaaclab_install', 'newton_github', 'pybullet', 'carla'],
      },
      { head: 'Facts on the main slides', ids: ['michel2004', 'koenig2004', 'todorov2012', 'rohmer2013', 'rudin2022', 'yu2016', 'khoshelham2012', 'hwangbo2019', 'acosta2022', 'hairer2003', 'lelidec2024'] },
      {
        head: 'Go deeper',
        ids: ['stewart1996', 'anitescu1997', 'hunt1975', 'horak2019', 'cohen1995', 'gilbert1988', 'walker1982', 'baumgarte1972', 'featherstone2008', 'traversaro2016', 'elsheimy2008', 'keselman2017', 'makoviychuk2021', 'kadian2020', 'li2024simpler', 'jakobi1995', 'suh2022', 'erez2015'],
      },
      {
        head: 'To read next',
        ids: [['webots_tutorials', 'Build a robot from the beginning'], ['choi2021', 'What simulation can and cannot do'], 'collins2021'],
      },
      {
        head: 'Robot model, icons, our own pictures',
        ids: [['menagerie', 'Unitree Go2'], 'material_icons', 'tabler'],
        lines: ['Our own: all animations, pictures and charts (MuJoCo, Webots, Python)'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at arXiv or on the page of the project.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['C2.G1', 'Integration: accuracy, energy and the largest step', 'Orders, conserved quantities, stability, implicit steps'],
      ['C2.G2', 'Contact models', 'Spring and damper, hard contact, soft constraint'],
      ['C2.G3', 'Friction cones and contact solvers', 'Cone, pyramid, square; Gauss-Seidel and Newton'],
      ['C2.G4', 'Finding collisions, and fast objects', 'Sorting, convex shapes, looking ahead'],
      ['C2.G5', 'Joint coordinates or separate bodies', 'Cost, gaps in the joints, closed loops'],
      ['C2.G6', 'Inertia: three tests for a file', 'Positive, triangle rule, size of the box'],
      ['C2.G7', 'Models of sensors', 'Depth, gyroscope, delay'],
      ['C2.G8', 'Models of motors', 'Torque and speed, rotor behind the gear, learned models'],
      ['C2.G9', 'How large is the gap to reality?', 'Replay, correlation, ranking error'],
      ['C2.G10', 'Engines, versions, copies, repeatability', 'State of December 2026'],
    ],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need derivatives, vectors and matrices (A0).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

The measurements were made with C2/C2_part1_deeper_numbers.py, the speeds with C2/C2_part1_numbers.py, and those in Webots with the worlds in C2/C2_part1_webots_tests. The README in C2 lists the script of every picture.`,
  );

  // ──────────────── G1
  s = D.deep(
    'C2.G1',
    'Text left',
    'Order: how fast the error becomes smaller',
    [
      'You learn to choose a method by its **order**, its cost and its behaviour over a long time.',
      'h is the step, a(x) the acceleration. Halve the step: with order 1 the error is halved, with order 4 it is divided by 16.',
      'Both Euler methods have order 1 and need one force per step. The Runge-Kutta method RK4 has order 4 and needs four.',
      'High order pays only for smooth forces. Contacts are not smooth (last slide of C2.G1).',
    ],
    `ORDER OF A METHOD
The table was calculated with the pendulum of the main part: 1 m, start 1 rad, no friction, error of the angle after 2 s against a very fine solution.

Explicit Euler 20/10/5/2.5 ms: 8.2, 4.1, 2.1, 1.0 degrees. Semi-implicit: 0.66, 0.33, 0.16, 0.08. RK4: 1.3e-5, 7.8e-7, 4.7e-8, 2.9e-9.

The semi-implicit method is twelve times more accurate than the explicit one here, although both have order 1. The order says how the error falls, not how large it is.

With equal cost: RK4 with 20 ms needs as many forces as Euler with 5 ms, and is still about 10,000 times more accurate on this smooth problem.

The leapfrog or Störmer-Verlet method is the semi-implicit method with the speeds shifted by half a step. It has order 2.`,
  );
  D.card(s, 5.7, 1.35, 3.4, 1.55);
  D.eq(s, 'C2_part1_eq_G1_exp', 5.7, 1.35, { fs: 19, w: 3.4, h: 1.2 });
  D.txt(s, 'explicit Euler', { x: 5.7, y: 2.52, w: 3.4, h: 0.3, fontSize: 14, bold: true, align: 'center' });
  D.card(s, 9.33, 1.35, 3.4, 1.55);
  D.eq(s, 'C2_part1_eq_G1_semi', 9.33, 1.35, { fs: 19, w: 3.4, h: 1.2 });
  D.txt(s, 'semi-implicit Euler', { x: 9.33, y: 2.52, w: 3.4, h: 0.3, fontSize: 14, bold: true, align: 'center' });
  D.table(
    s,
    [
      ['Pendulum, error after 2 s', '20 ms', '10 ms', '5 ms'],
      ['Explicit Euler, order 1', '8.2°', '4.1°', '2.1°'],
      ['Semi-implicit Euler, order 1', '0.66°', '0.33°', '0.16°'],
      ['RK4, order 4', '0.000 013°', '0.000 000 8°', '0.000 000 05°'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [2.75, 1.3, 1.44, 1.54], fs: 14.5, rowH: [0.45, 0.5, 0.5, 0.5] },
  );
  D.card(s, 5.7, 5.35, 7.03, 1.05);
  D.txt(s, 'To check the order of your own program, halve the step and look at the error.', { x: 5.95, y: 5.35, w: 6.55, h: 1.05, fontSize: 17, valign: 'middle' });

  s = D.deep(
    'C2.G1',
    'Text left',
    'Why the new speed keeps the energy near its start',
    [
      'Take a mass on a spring with the angular frequency ω, without damping.',
      'In every explicit step the energy grows by the factor 1 + h²ω². A smaller step makes the growth slower, but does not stop it.',
      'The semi-implicit method keeps another quantity **constant** for this spring (second formula). Only for hω < 2 does it hold the energy in a band, narrow for small hω.',
      'For a pendulum such a quantity exists only approximately. With 10 ms the energy stayed within 1.5 percent for one hour.',
    ],
    `ENERGY AND SYMPLECTIC METHODS
First formula: insert the explicit step into E = v²/2 + ω²x²/2. The mixed terms cancel, and E(1 + h²ω²) remains. After n steps: (1 + h²ω²)^n, roughly exp(n h²ω²) = exp(t h ω²).

Check with the pendulum: ω² = 9.81, h = 0.01 s, t = 20 s: exp(1.96) = 7. The measured factor is 3.66, because the pendulum swings far beyond the range in which it is a linear spring. With h = 1 ms: exp(0.196) = 1.22, measured 1.18.

Second formula: calculate it before and after one semi-implicit step with v' = v − hω²x, x' = x + hv'. It is exactly the same, for every step h. But it says something about the energy only below the limit of the next slide.

THE BAND: with q = hω the largest and the smallest energy differ by the factor (1 + q/2) / (1 − q/2). For q = 0.18 (K = 2,000, 4 ms) this is 1.20, for q = 1 already 3, for q = 1.9 it is 39. For q ≥ 2 the quantity stays constant and place and speed still grow without a limit: K = 300,000 with 4 ms has q = 2.19, and the matrix of the next slide has the eigenvalues −2.38 and −0.42.

SYMPLECTIC is the name of methods that keep areas in the plane of place and momentum. This is another property than a constant energy: for small steps it leads to an energy that stays in a band, and it holds above the limit, too. Hairer, Lubich and Wanner explain the theory.

LIMITS: the result is for conservative forces and a constant step. Damping, friction, contacts and a changing step destroy it. Energy that stays constant is a necessary sign, not a proof that the path is right: the phase can still drift.`,
  );
  H.lines(
    s,
    J.energy.t,
    [
      ['explicit, 10 ms', J.energy.e, 'a'],
      ['explicit, 1 ms', J.energy.e1, 'p'],
      ['semi-implicit, 10 ms', J.energy.s, 's'],
    ],
    5.7, 1.3, 7.03, 3.15, { title: 'Energy of the pendulum, percent of the start', alt: 'Chart: with the explicit method the energy rises to 366 percent in 20 seconds with a step of 10 ms and to 118 percent with 1 ms; with the semi-implicit method it stays near 100 percent', lo: 0, hi: 400, unit: 100, x1: 20, xu: 5, xf: '0' },
  );
  D.card(s, 5.7, 4.6, 7.03, 0.9);
  D.eq(s, 'C2_part1_eq_G1_growth', 5.7, 4.6, { fs: 21, w: 4.0, h: 0.9 });
  D.txt(s, 'explicit: grows in each step', { x: 9.7, y: 4.6, w: 2.9, h: 0.9, fontSize: 15, valign: 'middle' });
  D.card(s, 5.7, 5.62, 7.03, 0.9);
  D.eq(s, 'C2_part1_eq_G1_kept', 5.7, 5.62, { fs: 17, w: 4.6, h: 0.9 });
  D.txt(s, 'semi-implicit: kept (a bound only for hω < 2)', { x: 10.35, y: 5.62, w: 2.3, h: 0.9, fontSize: 14, valign: 'middle' });
  src(s, `${cites('hairer2003')}. Energy per unit of mass.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'C2.G1',
    'Text left',
    'Where the limit of the step comes from',
    [
      'You can calculate the largest stable step for any spring and damper.',
      'One semi-implicit step is a multiplication by a matrix. Below the limit no eigenvalue is larger than 1 in size, and the movement stays bounded.',
      'Without damping this gives h < 2/ω with ω = √(K/m), the formula of the main part. **Damping makes the limit smaller**, not larger.',
      'Our hard floor (K = 300,000 N/m, 1 kg): 3.65 ms without damping, 1.51 ms with ζ = 1.',
    ],
    `STABILITY
ζ (zeta) is the damping ratio: ζ = D / (2 sqrt(K m)). At ζ = 1 a mass on a spring just does not swing.

The determinant of the matrix is 1 − 2ζωh, the trace 2 − 2ζωh − h²ω². The limit is reached when one eigenvalue becomes −1: 4 − 4ζωh − h²ω² = 0. Solve for hω, and you get the formula. The damping force uses the speed at the start of the step.

EXACTLY AT THE LIMIT the size of the eigenvalues is not enough: without damping both are −1, and the error grows a little in each step. Therefore the formula has < and not ≤.

Checked by eigenvalues: 2.0, 1.236, 0.828, 0.606 for ζ = 0, 0.5, 1, 1.5. The formula gives the same numbers.

THE SAME FOR A MOTOR: a speed controller with gain kv on an inertia I has the limit h < 2 I / kv. For a finger link of 0.00133 kg m² (a thin rod of 20 cm and 100 g) and kv = 2 this is 1.33 ms. Small links with strong control are a frequent reason why a robot model explodes.

A LIMIT FOR A SPRING THAT IS ALWAYS IN CONTACT is not a guarantee for a bouncing ball, and stable does not mean accurate: K = 300,000 with 2 ms is stable for the permanent spring, but our ball jumps to 0.82 m first and to 1.53 m later. For a pendulum the limit holds only for small swings; from a large angle a smaller step is already too long (A2, part 2).

IN THE EXERCISE: K = 5,000, D = 52 and 20 ms are just above the limit (h²K + 2hD = 4.08, the limit is 4). The ball then does not come to rest. It trembles by 3 mm on the floor.

SEVERAL CONTACTS ON ONE BODY add their stiffness. Four feet that are pressed down equally: four times K, half of the step. In general the largest frequency of the whole robot counts, from its mass matrix and its stiffness matrix.`,
  );
  H.lines(s, J.limit.zeta, [['largest h times ω', J.limit.formula, 't']], 5.7, 1.3, 7.03, 3.0, { title: 'Largest stable step, times ω', alt: 'Chart: the largest stable product of step and frequency falls from 2.0 without damping to 0.83 at a damping ratio of 1', lo: 0, hi: 2, unit: 0.5, x1: 1.5, xu: 0.5, xf: '0.0', xt: 'Damping ratio ζ' });
  D.card(s, 5.7, 4.45, 7.03, 1.1);
  D.eq(s, 'C2_part1_eq_G1_matrix', 5.7, 4.45, { fs: 17, w: 7.03, h: 1.1 });
  D.card(s, 5.7, 5.68, 7.03, 0.95);
  D.eq(s, 'C2_part1_eq_G1_limit', 5.7, 5.68, { fs: 20, w: 7.03, h: 0.95 });

  s = D.deep(
    'C2.G1',
    'Text left',
    'Contacts, and implicit steps',
    [
      'You learn why high order does not help with contacts, and what implicit methods do.',
      'At a contact the force changes suddenly, somewhere inside a step. RK4 then loses its order: with half the step the error can even grow.',
      'An **implicit** method uses the forces at the end of the step. For linear springs and dampers it has no stability limit.',
      'But it adds damping that is not in the model. At 4 ms our hard floor keeps only 17 percent of the energy per step.',
    ],
    `IMPLICIT METHODS
The table: a ball bounces on the floor with K = 20,000 N/m, D = 0. Error of the height after 0.75 s, compared with a very fine solution. RK4 is much better at some steps and not at others: it depends on where the contact falls inside the step.

THE FORMULA: M is the mass matrix, D the damping, K the stiffness, f the sum of all forces at the start of the step, with spring and damper: f = f(outside) − K x − D v. It is the linearised implicit Euler method. "Unconditionally stable" is true for the linear case.

IMPLICIT EULER ON THE HARD FLOOR, while the ball is in contact and without damping in the model: hω = 2.19. Per step the energy is multiplied by 1 / (1 + h²ω²) = 0.17. With 0.5 ms it is 0.93. The explicit method multiplies by 5.8.

MUJOCO: the standard integrator is semi-implicit Euler with implicit damping in the joints. "implicitfast" also treats the derivatives of the motor forces implicitly, and is what the documentation recommends for most models. Test with the finger link and a speed controller kv = 2: stable with Euler up to 1.38 ms, with RK4 up to 1.9 ms, with implicitfast also at 50 ms, the largest step that we tried. The next steps in the test were 1.4 and 2 ms. The capsule of the test has a little more inertia than the thin rod of the formula (1.33 ms).

A PRACTICAL ORDER OF STEPS: first the simplest method and a small step as reference, then larger steps until the result changes more than you can accept.`,
  );
  D.table(
    s,
    [
      ['Bouncing ball, error (mm) with step', '5 ms', '1.25 ms', '0.63 ms'],
      ['Semi-implicit Euler', '8.6', '1.7', '1.0'],
      ['RK4', '1.3', '0.05', '**0.22**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.73, 1.0, 1.15, 1.15], fs: 15, rowH: [0.62, 0.5, 0.5] },
  );
  formula(s, 'C2_part1_eq_G1_impl', 'one implicit step; **f**: all forces at its start', 5.7, 3.2, 7.03, 1.05, { fs: 18, split: 4.4, size: 15 });
  D.table(
    s,
    [
      ['Hard floor, K = 300,000 N/m, 4 ms', 'Energy after one step'],
      ['Explicit Euler', '× 5.8'],
      ['Implicit Euler', '× 0.17'],
      ['Without error', '× 1'],
    ],
    { x: 5.7, y: 4.5, w: 7.03, colW: [4.3, 2.73], fs: 15.5, rowH: [0.45, 0.45, 0.45, 0.45] },
  );
  src(s, `Integrators: ${cites('mujoco_computation')}.`, 5.7, 6.5, 7.03);

  // ──────────────── G2
  s = D.deep(
    'C2.G2',
    'Text left',
    'Spring and damper: what the numbers mean',
    [
      'You learn to choose K and D for a wanted bounce, and to see where the model is wrong.',
      'D sets the damping ratio ζ, and with it the bounce factor **e**: speed after divided by speed before the contact. D = 48 gives e = 0.58.',
      'The simple damper has two faults. At the first touch the force jumps to 213 N. At the end it **pulls** with 124 N, as if the floor were sticky.',
      'Hunt and Crossley let the damping grow with the depth x. Then the force starts and ends at zero.',
    ],
    `SPRING AND DAMPER
K = 20,000 N/m, D = 48 Ns/m, 1 kg, impact with 4.43 m/s.
ω = sqrt(K/m) = 141 rad/s, ζ = 0.170, e = 0.582, e² = 0.339 of the height, contact time 22.5 ms = 5.6 steps of 4 ms.
THE FORMULA FOR e holds for ζ < 1, without gravity, and if the contact ends when the ball leaves the floor at x = 0. With ζ = 1 or more the ball does not come back in this model.

In the exercise the ball jumps to 0.36 m (2.4 cm of difference comes from the long step and from gravity).

LINEAR DAMPER: 213 N at the first touch, 522 N at most, −124 N at the end, 24.6 mm deep.
HUNT-CROSSLEY in its simplest form, with a force that grows linearly with x (for round bodies x to the power 1.5 is usual). α = 0.158 s/m, chosen for the same e: 0 N at both ends, 617 N at most, 24.3 mm deep.

Many programs cut off the pulling force with max(0, F). Then e becomes a little larger.

A bounce factor is not a constant of the material. In measurements it falls with the speed of the impact. In the Hunt-Crossley model e is about 1 − αv for small speeds v, so it does this too.

STIFFNESS OF REAL CONTACTS: steel balls have a much larger K (Hertz) and contact times below a millisecond. Simulators use softer springs so that the step can be longer.`,
  );
  await fig(s, A + 'C2_part1_G2_loops.png', 'Chart of force over depth during one impact: the linear damper starts at 213 newtons and ends at minus 124; the model of Hunt and Crossley starts and ends at zero', {});
  D.card(s, 5.7, 5.1, 4.3, 1.4);
  D.eq(s, 'C2_part1_eq_G2_zeta', 5.7, 5.1, { fs: 16, w: 4.3, h: 1.4 });
  D.card(s, 10.13, 5.1, 2.6, 1.4);
  D.eq(s, 'C2_part1_eq_G2_hc', 10.13, 5.1, { fs: 15, w: 2.6, h: 1.0 });
  D.txt(s, 'Hunt and Crossley', { x: 10.13, y: 6.08, w: 2.6, h: 0.3, fontSize: 14, bold: true, align: 'center', color: X.S });
  src(s, `${cites('hunt1975')}.`, 5.7, 6.58, 7.03);

  s = D.deep(
    'C2.G2',
    'Text left',
    'Hard contact: one of two numbers is zero',
    [
      'You learn to read the formula behind Webots and Gazebo.',
      'Between ball and floor there is a gap **φ**. The contact gives a push **λ**, force times time. Neither can be negative, and one of them is zero: a gap or a push.',
      'For objects that touch, the program solves for the new speeds and all pushes at once. This is a **complementarity problem**.',
    ],
    `HARD CONTACT
Read the sign ⊥ as "at least one of the two is zero".

STEP: M mass matrix, v and v⁺ speeds before and after the step, h step, f all other forces, J the matrix that gives the speed at the contacts, Jv⁺ the speed with which the gap opens. The second line is used only for contacts that are closed at this moment. e is the bounce factor: with e = 0 the objects may not approach each other after the step, with e = 0.6 they leave with 60 percent of the speed of approach. min(J v, 0) means: only a speed of approach counts. If the gap already opens (J v is positive), this part is zero, and the contact may not pull the object back. If the rule were used for a contact that is still open, a ball in the air would already be stopped. A small extra term corrects depth that is already there.

OUR BALL: the push that stops 1 kg at 4.43 m/s is 4.43 Ns. With a bounce of e = 0.6 it is 1.6 times as much, 7.1 Ns. These numbers are for the impact alone. Gravity adds 0.04 Ns during one step of 4 ms. Spread over this step, the mean forces are about 1,100 and 1,800 N.

WITH FRICTION it becomes harder: a solution can be missing, or there can be several. With Coulomb's law the problem with forces and accelerations can have no solution (Painlevé). Stewart and Trinkle, and Anitescu and Potra, wrote it for speeds and pushes over a whole step, with a pyramid instead of the cone. Then a solution always exists. It need not be unique.

IN ENGINES: ODE (Webots) and DART (Gazebo) follow this line. ODE makes the rule a little soft with the numbers CFM and ERP. ERP says which part of the depth is repaired in one step (0.2 in Webots, if nothing else is set).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'C2_part1_eq_G2_comp', 5.7, 1.35, { fs: 28, w: 3.5, h: 1.35 });
  D.txt(s, ['**φ**  gap', '**λ**  push', '**⊥**  at least one is zero'], { x: 9.3, y: 1.35, w: 3.3, h: 1.35, fontSize: 15, valign: 'middle', paraSpaceAfter: 3 });
  D.card(s, 5.7, 2.85, 7.03, 1.6);
  D.eq(s, 'C2_part1_eq_G2_step', 5.7, 2.85, { fs: 18, w: 4.75, h: 1.6 });
  D.txt(s, ['**M** masses, **h** step', '**f** other forces', '**J v⁺** opening speed', '**e** bounce factor'], { x: 10.45, y: 2.85, w: 2.25, h: 1.6, fontSize: 14.5, valign: 'middle', paraSpaceAfter: 3 });
  D.table(
    s,
    [
      ['', 'Spring', 'Hard contact'],
      ['You choose', 'K and D', 'bounce factor'],
      ['Longest step', 'limited by K', 'not limited by K'],
      ['Several contacts', 'each alone', 'all together'],
    ],
    { x: 5.7, y: 4.65, w: 7.03, colW: [2.2, 2.1, 2.73], fs: 15, rowH: [0.42, 0.44, 0.44, 0.44] },
  );
  src(s, `${cites('stewart1996', 'anitescu1997', 'horak2019')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G2',
    'Text left',
    'MuJoCo: a contact that is allowed to be soft',
    [
      'You learn why a box can creep down a slope.',
      'MuJoCo looks for the acceleration closest to the free movement a₀ and to a wanted one, a*, at the contacts. The problem is **convex**, like a bowl with one lowest point: it has one solution.',
      'You set a time constant, not K. So the depth hardly depends on the mass. Friction gives way, too: the box **creeps**.',
    ],
    `SOFT CONSTRAINTS
SETTINGS: solref contains the time constant and the damping ratio of the contact. impratio says how much stiffer the friction is than the normal direction.

FORMULA: M mass matrix, a₀ acceleration without contacts, J contact matrix, s a convex function that contains the friction cone and the softness, φ the gap, k and b the spring and damper that follow from solref. While the objects overlap, φ is negative, so −kφ pushes them apart. The solution is unique, because the first term grows in every direction (M is positive definite); convex alone would not be enough.

MEASURED, ball at rest: 0.37 mm deep for 1, 10 and 100 kg with the standard setting (time constant 20 ms). With 4 ms: 0.017 mm. The spring of the main part: 0.49, 4.9 and 49 mm with K = 20,000.
The time constant should be at least two time steps. MuJoCo raises a smaller value to this limit, if nothing else is set.

CREEP: slope 15 degrees, μ = 0.6, which holds up to 31 degrees. Standard (pyramid, impratio 1): 0.92 mm/s. Elliptic cone: 0.66. impratio 10: 0.066. impratio 100: 0.0066. With the additional solver step "noslip" (3 repetitions) 0.0001 mm/s.
A creep of 1 mm/s matters when a hand holds an object for a minute.

WHY CONVEX? One solution, found fast, and the forces can also be calculated backwards from a measured movement. The disadvantage: at sliding contacts the relaxed problem lets objects separate a little.

Drake uses a related convex formulation. Le Lidec and others compare the families.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'C2_part1_eq_G2_mj', 5.7, 1.35, { fs: 16, w: 7.03, h: 1.25 });
  D.table(
    s,
    [
      ['A ball at rest sinks in', '1 kg', '10 kg', '100 kg'],
      ['Spring, K = 20,000 N/m', '0.49 mm', '4.9 mm', '49 mm'],
      ['MuJoCo, standard', '0.37 mm', '0.37 mm', '0.37 mm'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [3.1, 1.3, 1.3, 1.33], fs: 15.5, rowH: [0.44, 0.46, 0.46] },
  );
  D.table(
    s,
    [
      ['A box on a slope of 15°, μ = 0.6', 'Creeps'],
      ['Pyramid, impratio 1 (standard)', '0.92 mm/s'],
      ['Cone, impratio 1', '0.66 mm/s'],
      ['Cone, impratio 100', '0.007 mm/s'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [4.7, 2.33], fs: 15.5, rowH: [0.44, 0.46, 0.46, 0.46] },
  );
  src(s, `${cites('todorov2012', 'mujoco_computation', 'lelidec2024')}. Own measurements.`, 5.7, 6.5, 7.03);

  // ──────────────── G3
  s = D.deep(
    'C2.G3',
    'Text left',
    'Friction seen from above: cone, pyramid, square',
    [
      'You learn why a robot in simulation can slide differently in different directions.',
      'Friction acts along the floor in two directions, x and y. The exact rule limits the length of the arrow. In a picture with the normal force this is a **cone**.',
      'Straight edges are easier to calculate. A pyramid inside the cone gives too little friction along the diagonal, a square outside gives too much.',
      'Which shape a program uses is a setting. In MuJoCo you can choose “elliptic” for the exact cone.',
    ],
    `FRICTION CONE
The three pictures are cuts through the cone at one normal force.

PYRAMID INSIDE: MuJoCo's "pyramidal" cone with four edges along the axes. Along the diagonal only μ/√2 = 0.71 μ is left.
SQUARE OUTSIDE: each axis has its own limit. Along the diagonal √2 μ = 1.41 μ. Webots calls ODE in this way.

The axes of the pyramid are chosen by the program for each contact. They are often parallel to the axes of the world. So the result depends on the direction in which you put your robot into the world.

THE EXACT RULE also says that the friction force points against the sliding (maximum dissipation). Pyramids violate this too: a sliding object is turned away from its direction. The next slide shows it.

STRIBECK AND STATIC FRICTION: most robot simulators use one μ for holding and sliding. Real contacts differ (A4).`,
  );
  await fig(s, A + 'C2_part1_G3_cones.png', 'Three pictures of the allowed friction force from above: a circle, a diamond inside the circle, and a square around it; along the diagonal the largest force is 1.00, 0.71 and 1.41', {});
  formula(s, 'C2_part1_eq_G3_cone', ['**fₓ, f_y** friction force along the floor', '**fₙ** normal force'].map((t) => t.replace('f_y', 'fᵧ')), 5.7, 5.15, 7.03, 1.3, { fs: 23, split: 3.6, size: 15.5 });
  src(s, `${cites('mujoco_computation', 'lelidec2024', 'horak2019')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G3',
    'Text left',
    'The same push in three directions',
    [
      'You get a short test for your own simulator.',
      'An object slides over the floor with 2 m/s, μ = 0.3. By hand it stops after **0.68 m** in every direction.',
      'With the pyramid MuJoCo lets it slide 41 percent too far along the diagonal. Webots stops it 29 percent too early.',
      'At 22.5 degrees the object also leaves its direction. Seen from the start it ends at 9.7 degrees in Webots, and at 35 degrees with the pyramid of MuJoCo.',
    ],
    `TEST OF THE DIRECTIONS
The same flat cylinder in both programs, step 2 ms. MuJoCo 4.2 with normal settings except the cone, Webots R2027a.

BY HAND: v²/(2 μ g) = 4 / (2 x 0.3 x 9.81) = 0.680 m. Along the diagonal of the inner pyramid the friction is μ/√2: 0.961 m. For the outer square μ√2: 0.481 m.

THE TABLE gives the length of the way on the floor. At 22.5 degrees the way is a curve, so the distance from the start is shorter: 0.83 instead of 0.84 m (MuJoCo, pyramid) and 0.59 instead of 0.60 m (Webots).

WHY DOES IT TURN? In the square model each axis brakes with the full μ. The slower component of the speed is used up first, and the rest continues along the other axis. The pyramid does the opposite: it first brakes the faster component, until both are equal, and the object continues along the diagonal.

WHO NOTICES THIS? A robot that pushes objects over a table, a four-wheeled robot that turns on the spot, a learned controller that uses the wrong friction in one direction. If the robot always drives along the axes, everything looks right.

IN YOUR OWN PROJECT: turn the whole scene by 45 degrees and run it again. The result should not change.`,
  );
  D.table(
    s,
    [
      ['Braking distance', '0°', '22.5°', '45°'],
      ['By hand', '0.68 m', '0.68 m', '0.68 m'],
      ['MuJoCo, elliptic', '0.68 m', '0.68 m', '0.68 m'],
      ['MuJoCo, pyramidal (standard)', '0.68 m', '0.84 m', '[[a|0.96 m]]'],
      ['Webots R2027a', '0.68 m', '0.60 m', '[[a|0.48 m]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.4, 1.2, 1.2, 1.23], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62] },
  );
  D.card(s, 5.7, 4.65, 7.03, 1.6);
  D.txt(s, '**Test for your own scene:** turn everything by 45 degrees and run it again. The result should stay the same.', { x: 5.95, y: 4.65, w: 6.55, h: 1.6, fontSize: 18, valign: 'middle' });
  src(s, 'Own measurements: MuJoCo 4.2 and Webots R2027a, step 2 ms.', 5.7, 6.45, 7.03);

  s = D.deep(
    'C2.G3',
    'Text left',
    'Solvers: many quick rounds or a few careful ones',
    [
      'You learn what the setting “solver iterations” means.',
      '**Projected Gauss-Seidel** (PGS) goes from contact to contact and corrects each push. This disturbs the neighbours, so it goes round again.',
      'A push at the top of a tower needs many rounds until it arrives at the bottom. With 3 rounds our tower falls.',
      '**Newton** methods solve for all contacts together. One round costs more, but few are needed.',
    ],
    `SOLVERS
A is the matrix that says how much a push at contact j changes the speed at contact i; b is the speed without pushes. max(0, ...) keeps the push from pulling: this is the "projection".

MEASURED: tower of ten boxes of 1 kg, MuJoCo, 2 ms, 2 s.
OVERLAP is the largest depth of any contact during the 2 s.
PGS 1 and 3 rounds: the tower falls. 10 rounds: 1.70 mm, 74 µs per step. 100 rounds: 0.97 mm, about 350 µs. Newton: 1.05 mm, 23 µs.
Top box 100 kg: Newton stands (16.0 mm), PGS falls also with 100 rounds. Large mass ratios make the problem ill-conditioned.

WHO USES WHAT: Le Lidec and others name PGS as the usual choice in Bullet, PhysX, ODE and DART, and MuJoCo has it as an option. Webots calls the direct solver of ODE instead. The PhysX solver TGS divides the step into small parts and makes one round in each.

WARM START: begin with the pushes of the last step. For a robot that stands this saves most of the rounds.

A solver that stops too early does not report an error. The robot becomes soft, sinks in or slides. So check: double the number of rounds. If the result changes, there were too few.`,
  );
  D.table(
    s,
    [
      ['Tower of ten boxes', 'Deepest', 'Time per step'],
      ['PGS, 3 rounds', '[[a|falls]]', '38 µs'],
      ['PGS, 10 rounds', '1.7 mm', '74 µs'],
      ['PGS, 100 rounds', '1.0 mm', '350 µs'],
      ['Newton', '1.0 mm', '23 µs'],
      ['100 kg on top: PGS, 100 rounds', '[[a|falls]]', '180 µs'],
      ['100 kg on top: Newton', '16 mm', '24 µs'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.9, 1.5, 1.63], fs: 15.5, rowH: [0.44, 0.44, 0.44, 0.44, 0.44, 0.44, 0.44] },
  );
  formula(s, 'C2_part1_eq_G3_pgs', 'correction of the push **λᵢ** at contact i', 5.7, 4.75, 7.03, 1.35, { fs: 19, split: 4.4, size: 15 });
  src(s, `${cites('lelidec2024', 'mujoco_computation')}. Own measurements, MuJoCo 4.2.`, 5.7, 6.35, 7.03);

  // ──────────────── G4
  s = D.deep(
    'C2.G4',
    'Text left',
    'Sort first, then compare neighbours',
    [
      'You learn how a program finds the few real contacts among half a million pairs.',
      'Every object gets a box parallel to the axes. Its shadow on one axis is an interval. Sort all starts and ends: only objects whose shadows overlap can touch.',
      'From one step to the next the order hardly changes, so sorting again is cheap.',
      'Test with 1,000 boxes: 499,500 pairs, **19,654** after one axis, **112** pairs of boxes that really overlap.',
    ],
    `BROAD PHASE
This is "sort and sweep" or "sweep and prune", known from I-COLLIDE (Cohen and others, 1995). Using the order of the last step is called temporal coherence.

THE PICTURE: 21 pairs of 7 boxes. The shadows of A and B, C and D, E and F overlap. Only E and F overlap in the other direction, too. Only this pair goes to the exact test.

OUR TEST: 1,000 boxes with sides between 10 and 30 cm, at random places in a room of 10 x 10 x 3 m. The numbers belong to this scene.

OTHER METHODS: a tree of boxes (bounding volume hierarchy), which is good for meshes and rays; a grid of cells, which is good on graphics cards.

SOME PAIRS ARE NEVER TESTED: neighbours in the robot that always touch at a joint, and pairs that you exclude with filters. This saves time and prevents parts from pushing each other away.`,
  );
  await fig(s, A + 'C2_part1_G4_sweep.png', 'Seven boxes and their shadows on one axis; three pairs of shadows overlap, but only one pair of boxes', {
    cap: '7 boxes: 21 pairs, 3 pairs of shadows, 1 pair that really overlaps.',
    key: 'The exact test is needed for **1 of 21** pairs.',
    src: `${cites('cohen1995')}.`,
  });

  s = D.deep(
    'C2.G4',
    'Text left',
    'A cup needs more than one convex shape',
    [
      'You learn why the ball does not fall into your cup, and how to repair it.',
      'The fast exact tests work for **convex** shapes, shapes without hollows. Algorithms such as GJK find their distance without looking at every triangle.',
      'So a mesh is often replaced by its convex hull. A cup is then closed at the top. The ball lies on an invisible lid.',
      'The repair: build the hollow shape from several convex parts. Here a floor and 16 walls.',
    ],
    `NARROW PHASE
CONVEX: the straight line between any two points of the shape stays inside.

GJK (Gilbert, Johnson, Keerthi, 1988) works with the difference of the two shapes and finds the point nearest to the origin in a few steps. If the shapes overlap, another algorithm (for example EPA) finds the depth.

OUR TEST: the ball comes to rest 12 cm above the floor on the hull, and at 2.8 cm in the cup of a round floor and 16 flat walls.

CONVEX DECOMPOSITION: programs such as CoACD or V-HACD cut a mesh into convex parts automatically. Look at the result: handles, holes and thin edges are often lost.

OTHER WAYS: a signed distance field stores the distance to the surface on a grid. It can represent hollow shapes and threads of screws, and needs memory. Triangle meshes can also be used directly, usually only for objects that do not move.

TYPICAL PLACES: cups, bowls, drawers, gripper fingers with a recess, a peg in a hole.`,
  );
  await fig(s, A + 'C2_part1_G4_cup.png', 'Left: a ball lies on top of a cup that is one convex shape. Right: a ball lies inside a cup made of a floor and sixteen walls', {
    cap: 'MuJoCo. Left: the hull that the program uses. Right: a round floor and 16 walls.',
    key: 'Show the collision shapes **after** loading, not only in your drawing program.',
    src: `${cites('gilbert1988')}.`,
  });

  s = D.deep(
    'C2.G4',
    'Text left',
    'Fast objects: looking ahead',
    [
      'You learn how often a fast ball passes a wall, and which settings help.',
      'A **speculative contact** is created before the objects touch. The solver then **tries** to let the ball move only up to the wall.',
      '**Continuous collision detection** calculates the moment of impact and divides the step there. It is slower and more accurate.',
      'MuJoCo’s standard contact is so soft that the ball passes also with small steps.',
    ],
    `TUNNELLING, MEASURED
Ball: radius 5 cm, 40 m/s. Wall: 2 cm. 20 runs with different starting points, MuJoCo 4.2.

ROW 1 AND 2, hard: time constant of the contact = two time steps (32, 8 and 1 ms), the hardest setting that MuJoCo recommends. 18, 13 and 0 of 20 pass without looking ahead; 0 with speculative contacts. That none of 20 passed is no proof that none ever will.
ROW 3 AND 4, standard: time constant 20 ms. With a step of 16 ms MuJoCo raises it to 32 ms, so the first column is the same as above. The ball sinks in for several milliseconds. At 40 m/s it needs only 1.5 ms from the first touch until its middle has passed the middle of the wall (5 + 1 = 6 cm), and then the contact pushes it out on the other side.

THREE WAYS THROUGH THE WALL (without looking ahead)
16 ms, both settings, 18 balls: 16 were never in contact, 2 were first seen behind the middle of the wall and pushed out on the wrong side.
4 ms, 13 balls (hard): 5 never in contact, 8 first seen behind the middle. The other 7 were seen in front of it: the hard contact stopped them, the standard contact did not, so there all 20 pass.
0.5 ms, standard: all 20 were seen in front of the wall, and the contact was too weak.

LOOKING AHEAD, standard contact: it stops all 20 at 16 and 4 ms, and 14 of 20 at 0.5 ms. The solver tries to keep the ball in front of the wall, but a soft contact may be broken a little in each step, and here "a little" was too much 6 times.

SPECULATIVE contacts came with MuJoCo 4.0 and are switched off if nothing is set. They can also create a contact that would not have happened: an object that flies closely past an edge is disturbed.

THE CHANCE by hand: the ball sees the wall if a step falls into a range of 12 cm (diameter plus wall). At 4 ms and 16 cm per step: 12/16 = 75 percent are noticed (15 of our 20). But seeing it once is not enough: if the middle of the ball is already behind the middle of the wall, the contact pushes it out on the wrong side. So 13 of 20 passed.`,
  );
  D.table(
    s,
    [
      ['Ball passes the wall in … of 20 runs', '16 ms', '4 ms', '0.5 ms'],
      ['Hard contact', '18', '13', '0'],
      ['Hard contact, looking ahead', '0', '0', '0'],
      ['Standard contact', '18', '20', '**20**'],
      ['Standard contact, looking ahead', '0', '0', '6'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [4.0, 1.0, 1.0, 1.03], fs: 16.5, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 4.6, 7.03, 1.6);
  D.txt(s, '**Three things must fit together:** the step, the thickness of the wall and the hardness of the contact.', { x: 5.95, y: 4.6, w: 6.55, h: 1.6, fontSize: 18, valign: 'middle' });
  src(s, `${cites('mujoco_speculative')}. Own runs: 40 m/s, wall 2 cm, ball 10 cm, MuJoCo 4.2.`, 5.7, 6.4, 7.03);

  // ──────────────── G5
  s = D.deep(
    'C2.G5',
    'Text left',
    'Two ways to describe the same arm',
    [
      'You learn the main difference between two families of physics engines.',
      '**Joint coordinates** (reduced): the list of joint angles describes the arm, their speeds describe its movement. The parts cannot separate, because no angle describes a gap.',
      '**Separate bodies** (maximal): each part has its own place and speed. Extra equations hold the joints together, solved with the contacts.',
      'The robot dog: 13 parts × 6 − 12 hinges × 5 = 18 speeds in joint coordinates.',
    ],
    `COORDINATES
FIRST FORMULA: q joint angles, v joint speeds, M(q) mass matrix, c gravity and the effects of turning, τ motor torques, λ contact forces. The same equation as in A2.4 and A2.5.

SECOND FORMULA: v now contains the speeds of all parts. G is the matrix of the joint equations, λ the forces in the joints. The orange terms are the correction of Baumgarte: a spring and a damper that close gaps, because small errors add up. g is the gap.

THE PICTURE is a flat arm: each part has three numbers (x, y, angle), and each hinge gives two equations. 9 − 6 = 3.

JOINT COORDINATES: MuJoCo, DART, Drake, articulations in PhysX, Featherstone's algorithms.
SEPARATE BODIES: ODE (Webots), rigid bodies in Bullet and PhysX, several solvers of Newton.

CLOSED LOOPS, such as a four-bar linkage or a leg with a parallel rod, do not form a tree. In joint coordinates one joint has to be cut open and closed again with an equation. For separate bodies a loop is nothing special.`,
  );
  await fig(s, A + 'C2_part1_G5_two_ways.png', 'Left: an arm with three joint angles. Right: the same arm as three separate parts, each with x, y and angle, held together by six equations', {});
  D.card(s, 5.7, 5.1, 3.1, 1.35);
  D.eq(s, 'C2_part1_eq_G5_red', 5.7, 5.1, { fs: 15, w: 3.1, h: 1.35 });
  D.card(s, 8.93, 5.1, 3.8, 1.35);
  D.eq(s, 'C2_part1_eq_G5_max', 8.93, 5.1, { fs: 13, w: 3.8, h: 1.35 });
  src(s, `${cites('featherstone2008', 'baumgarte1972')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G5',
    'Text left',
    'What the choice costs',
    [
      'You see speed and accuracy of both ways on the same swinging chain.',
      'With separate bodies the joints open by up to 0.4 mm for one link and up to 37 mm for 60 links.',
      'Joint coordinates have no gap and were 2 to 9 times faster here.',
      'Separate bodies have advantages, too: closed loops, joints that can break, simple parallel calculation.',
    ],
    `MEASURED
Chain of rods, hinges, released from a horizontal position, 5 s, step 1 ms, MuJoCo 4.2.
Joints: 1, 5, 20, 60 speeds; 1.0, 1.2, 2.5, 9.8 µs per step.
Separate bodies, in the same program, each joint held with two points (six equations, one more than necessary): 6, 30, 120, 360 speeds; 1.7, 5.2, 24, 70 µs per step. Gap (distance of two points that should coincide) at most 0.41, 2.8, 14.7, 36.6 mm with the standard time constant of 20 ms. With 5 ms: 0.03, 1.9, 4.7, 49 mm: harder is not always better. Time and gap were measured in separate runs.

FAIRNESS: MuJoCo is made for joint coordinates. An engine that is made for separate bodies uses the structure of the equations and would be faster than this test. The gap depends on solver, step and settings.

COST IN THEORY: the mass matrix in joint coordinates is calculated with the composite rigid body algorithm (Walker and Orin 1982), at most with the square of the number of joints; its factorisation costs up to the third power, much less for a branched tree. Featherstone's articulated body algorithm grows only linearly.

FOR LEARNING on a graphics card both families are used today.`,
  );
  D.table(
    s,
    [
      ['Links in the chain', '1', '20', '60'],
      ['Joints: time per step', '1.0 µs', '2.5 µs', '9.8 µs'],
      ['Separate: time per step', '1.7 µs', '24 µs', '70 µs'],
      ['Joints: largest gap', '0', '0', '0'],
      ['Separate: largest gap', '0.4 mm', '15 mm', '[[a|37 mm]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.1, 1.3, 1.3, 1.33], fs: 15.5, rowH: [0.5, 0.58, 0.58, 0.58, 0.58] },
  );
  D.card(s, 5.7, 4.5, 7.03, 1.7);
  D.txt(s, '**Test for your engine:** how large does the gap in a joint become when the robot carries a heavy load?', { x: 5.95, y: 4.5, w: 6.55, h: 1.7, fontSize: 18, valign: 'middle' });
  src(s, `${cites('walker1982', 'featherstone2008')}. Own measurements, MuJoCo 4.2, step 1 ms.`, 5.7, 6.4, 7.03);

  // ──────────────── G6
  s = D.deep(
    'C2.G6',
    'Text left',
    'Is this inertia possible? Three tests',
    [
      'You learn to find a wrong inertia in a robot file in one minute.',
      'Test 1: all three main values must be **positive**. Test 2: any two of them together must be **at least as large as the third**.',
      'Test 3: calculate the **box** that has this mass and these values. Does its size fit the part?',
      'For our cart the values “1 1 1” pass the first two tests. The third says: a cube of 1.55 m.',
    ],
    `INERTIA TESTS
The three main values belong to the main axes of the part. If the file gives a full matrix with values outside the diagonal, calculate the eigenvalues first.

TEST 2: Iₓ + I_y = ∫(y² + z² + x² + z²) dm = I_z + 2∫z² dm ≥ I_z. Equality holds for a flat plate.

TEST 3: a filled box with sides a, b, c has Iₓ = m(b² + c²)/12 and so on. The formula on the slide gives the side along x; exchange the letters for the others.
Cart body, 0.34 x 0.24 x 0.07 m, 2.5 kg: 0.013, 0.0251, 0.0361 kg m². The way back gives 0.34, 0.24, 0.07 m again.
"1 1 1" with 2.5 kg: 1.55 m for each side. 1 / 0.0361 = 28 times too large about z.

MuJoCo refuses 0.01 0.01 0.05: "inertia must satisfy A + B >= C". Not every program checks this. A negative value can make the simulation explode far away from the real reason. A broken triangle rule often gives no message: the part then turns as no real part can.

IDENTIFICATION: if you estimate the values from measurements, add these conditions to the optimisation. Traversaro and others show how.`,
  );
  D.table(
    s,
    [
      ['About x, y, z (kg m²)', 'Test 1, 2', 'Box of 2.5 kg'],
      ['0.013  0.025  0.036', '[[k|passed]]', '0.34 × 0.24 × 0.07 m'],
      ['1  1  1', '[[k|passed]]', '[[a|1.55 × 1.55 × 1.55 m]]'],
      ['0.01  0.01  0.05', '[[a|2 failed]]', 'does not exist'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.75, 1.4, 2.88], fs: 16, rowH: [0.5, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 4.05, 3.3, 1.3);
  D.eq(s, 'C2_part1_eq_G6_tri', 5.7, 4.05, { fs: 22, w: 3.3, h: 1.0 });
  D.txt(s, 'test 2, for all three orders', { x: 5.7, y: 4.98, w: 3.3, h: 0.3, fontSize: 14, align: 'center', color: X.G });
  D.card(s, 9.13, 4.05, 3.6, 1.3);
  D.eq(s, 'C2_part1_eq_G6_size', 9.13, 4.05, { fs: 17, w: 3.6, h: 1.0 });
  D.txt(s, 'test 3: side of the box along x', { x: 9.13, y: 4.98, w: 3.6, h: 0.3, fontSize: 14, align: 'center', color: X.G });
  D.card(s, 5.7, 5.55, 7.03, 0.9);
  D.txt(s, 'The values must be given **about the centre of mass** of the part.', { x: 5.95, y: 5.55, w: 6.55, h: 0.9, fontSize: 17, valign: 'middle' });
  src(s, `${cites('traversaro2016')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G6',
    'Text left',
    'A heavy part away from the middle',
    [
      'You learn to add the inertia of a battery or a motor to a part.',
      'Moving a mass m by a distance d away from the axis adds **m d²**. This often counts more than the inertia of the part itself.',
      'A battery of 1.2 kg lies 10 cm from the middle. Around its own centre it has 0.002 kg m². The distance adds 0.012, five times as much.',
      'Shift all parts to the common centre of mass, then add them.',
    ],
    `PARALLEL AXES
The formula (Steiner, or the parallel axis theorem) holds for an axis through the centre of mass and a parallel axis at the distance d.

BATTERY: a box of 0.12 x 0.09 m, 1.2 kg: 1.2 x (0.12² + 0.09²)/12 = 0.00225 kg m². Shift: 1.2 x 0.10² = 0.012 kg m². Together 0.0143, for comparison the empty cart body: 0.036.

COMMON MISTAKES
1. The inertia of a CAD program is given about the origin of the drawing, not about the centre of mass.
2. Units: g mm² instead of kg m². The factor is 10⁻⁹.
3. The signs of the products of inertia: some programs export the sum, others its negative.
4. Webots and many others calculate the inertia as if the collision shape were filled evenly.

MEASURING: hang the single part on two threads and let it turn to and fro about the vertical axis (bifilar pendulum). Take a part off only when the robot is down on a support, its power is disconnected, and this is checked. Or move the robot, with nobody within reach, and identify the values from the torques (A2.G items on dynamics).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.3);
  D.eq(s, 'C2_part1_eq_G6_steiner', 5.7, 1.35, { fs: 26, w: 3.6, h: 1.3 });
  D.txt(s, ['**I** with index c: about the centre of the part', '**d**: distance of the two axes'], { x: 9.4, y: 1.35, w: 3.2, h: 1.3, fontSize: 15.5, valign: 'middle', paraSpaceAfter: 4 });
  s.addChart(
    pres.charts.BAR,
    [
      { name: 'about its own centre', labels: ['Battery, 1.2 kg', 'Body of the cart, 2.5 kg'], values: [0.00225, 0.0361] },
      { name: 'added by the distance, m d²', labels: ['Battery, 1.2 kg', 'Body of the cart, 2.5 kg'], values: [0.012, 0] },
    ],
    {
      x: 5.7, y: 2.8, w: 7.03, h: 3.6, barDir: 'bar', barGrouping: 'stacked', chartColors: [HX.s, HX.a], barGapWidthPct: 60, ...D.chartFonts, catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, catAxisOrientation: 'maxMin',
      valAxisMinVal: 0, valAxisMaxVal: 0.04, valAxisMajorUnit: 0.01, valAxisLabelFormatCode: '0.00', valAxisLabelFontSize: 13, showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK,
      showTitle: true, title: 'Inertia about the vertical axis (kg m²)', titleFontSize: 15, titleColor: X.INK,
      altText: 'Bar chart: battery 0.002 about its own centre plus 0.012 from the distance; body of the cart 0.036', objectName: 'Inertia of battery and body',
    },
  );

  // ──────────────── G7
  s = D.deep(
    'C2.G7',
    'Text left',
    'Distance sensors: noise that depends on the distance',
    [
      'You learn to replace “1 percent noise” by a model with a reason.',
      'A stereo camera compares two pictures. The shift between them, the disparity, is known to a fraction of a pixel. The error of the depth z then grows with the **square** of the distance.',
      'Example with f = 600 pixels, b = 5 cm and 0.1 pixels: 3 mm at 1 m, but 53 mm at 4 m.',
      'Missing points are as important as noise: edges, black and shiny surfaces, glass.',
    ],
    `DEPTH AND RANGE
f focal length in pixels, b distance between the two lenses, σ_d error of the disparity. The formula comes from z = f b / d by differentiation. The values are an example and not the data of a certain camera; Keselman and others describe a real one.

A LASER SCANNER measures the time of flight. Its error is nearly constant over a wide range, a few centimetres for small robots. It has other effects: the beam has a width and hits two things at an edge ("mixed pixels"); a turning scanner on a driving robot measures each point at another moment.

IN THE SIMULATOR
Webots: the lookup table of a distance sensor gives a noise for each distance. Gazebo: a normal distribution per sensor. For more, write a small program between simulator and robot software.
MuJoCo: no noise is added by the program. You add it.

RECIPE: 1. noise from the data sheet, 2. dropouts, 3. delay, 4. a constant error (calibration). Measure your own sensor against a wall at three distances. It takes ten minutes and replaces all guesses.`,
  );
  H.lines(s, J.depth.z, [['error of the depth', J.depth.s, 'a']], 5.7, 1.3, 7.03, 3.7, { title: 'Error of the depth (mm), one standard deviation', alt: 'Chart: the error of a stereo camera grows from below 1 millimetre at 0.5 metres to 53 millimetres at 4 metres', lo: 0, hi: 60, unit: 10, x1: 4, xu: 1, xf: '0', xt: 'Distance (m)' });
  formula(s, 'C2_part1_eq_G7_depth', ['**f** focal length in pixels, **b** distance of the lenses', '**σ** with index d: error of the disparity in pixels'], 5.7, 5.15, 7.03, 1.3, { fs: 23, split: 2.6, size: 15 });
  src(s, `${cites('keselman2017', 'khoshelham2012')}. Curve: example values.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G7',
    'Text left',
    'Gyroscopes and time: small errors that add up',
    [
      'You learn to turn a data sheet into numbers for the simulator.',
      'A gyroscope measures the turning speed. The data sheet gives a **noise density** n. The noise of one value also depends on the time Δt between two values.',
      'The angle is the sum of all values times Δt. Noise lets it wander slowly, a constant error (**bias**) lets it run away.',
    ],
    `INERTIAL SENSORS AND DELAY
Example: n = 0.014 °/s/√Hz, as in A3.G2. The data sheet counts only positive frequencies, the formulas count both signs, therefore the factor √2: N = 0.010 °/√s, the angle random walk. Many programs leave out this factor.
100 values per second: noise of one value 0.01 / √0.01 = 0.1 °/s. After t = 3600 s the angle has wandered by 0.01 x √3600 = 0.6°. A bias of 0.01 °/s gives 0.01 x 3600 = 36°. We simulated the first case 400 times and found a spread of 0.58°.

A FREQUENT MISTAKE: the same noise per value is kept when the sensor is read more often. With a value every 1 ms instead of every 10 ms the noise per value must be √10 times larger, or the angle wanders too little. What counts is the time between two sensor values, not the step of the physics.

The bias itself changes slowly. The Allan variance shows both parts in one plot (A3.G items; El-Sheimy and others).

DELAY: a camera picture is often 30 to 100 ms old when the program has evaluated it. In a simulator the value is new and exact. Store the values in a queue and give the program the old one. For control this is often more important than noise, because delay makes a feedback loop unstable (B1).

A SENSOR MODEL CAN ALSO BE TOO BAD: a program that is trained with too much noise becomes slow and careful.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'C2_part1_eq_G7_gyro', 5.7, 1.35, { fs: 22, w: 7.03, h: 1.0 });
  D.txt(s, 'data sheet; noise of one value; of the angle after the time t', { x: 5.7, y: 2.32, w: 7.03, h: 0.3, fontSize: 14, align: 'center', color: X.G });
  D.table(
    s,
    [
      ['Part of the model', 'Example', 'Effect'],
      ['Noise density n', '0.014 °/s/√Hz', '0.6° after 1 hour'],
      ['Bias', '0.01 °/s', '**36°** after 1 hour'],
      ['Delay', '0.1 s', '10 cm at 1 m/s'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.5, 2.1, 2.43], fs: 17, rowH: [0.48, 0.56, 0.56, 0.56] },
  );
  D.card(s, 5.7, 5.35, 7.03, 1.05);
  D.txt(s, 'If you change the time between two sensor values, change the noise per value, too.', { x: 5.95, y: 5.35, w: 6.55, h: 1.05, fontSize: 18, valign: 'middle' });
  src(s, `${cites('elsheimy2008')}. Example values.`, 5.7, 6.55, 7.03);

  // ──────────────── G8
  s = D.deep(
    'C2.G8',
    'Text left',
    'Two formulas that every motor model needs',
    [
      'You learn the two effects that are most often missing in a robot file.',
      '**Torque falls with speed.** At the highest speed ω₀ nothing is left for pushing. A constant limit gives the simulated robot too much strength in fast movements.',
      '**The rotor turns, too.** Behind a gear with the ratio N its inertia counts N² times. With N = 50 a small rotor becomes heavier to turn than the link itself.',
      'MuJoCo calls this value armature.',
    ],
    `MOTOR MODEL
FIRST FORMULA: straight line between the largest torque τ₀ at standstill and the speed ω₀ without load. It follows from the electric equations of a DC motor with a fixed voltage (A4). The electronics usually cut it at a lower torque, so that the motor does not get too hot.

SECOND FORMULA: example with a rotor of 4e-5 kg m² and N = 50: 2500 x 4e-5 = 0.10 kg m². The link in this example has 0.05. Together three times the inertia of the link.

CONSEQUENCES: a robot with high gear ratios feels stiff and heavy when you push it. The inertia of the rotors makes the simulation more stable, because small links become less "light". Some people add armature only for this reason. It then changes the movement, too: write it down.

ALSO MISSING IN MANY FILES: friction in the gear, play (backlash), elasticity of the gear, the inner current controller, saturation, temperature, a falling battery voltage.

WHERE TO GET THE NUMBERS: τ₀, ω₀, N and often the rotor inertia are in the data sheet of the motor. Friction has to be measured.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'C2_part1_eq_G8_limit', 5.7, 1.35, { fs: 21, w: 4.4, h: 1.45 });
  D.txt(s, ['**τ₀** torque at standstill', '**ω₀** speed without load'], { x: 10.0, y: 1.35, w: 2.6, h: 1.45, fontSize: 15, valign: 'middle', paraSpaceAfter: 4 });
  D.card(s, 5.7, 2.95, 7.03, 1.25);
  D.eq(s, 'C2_part1_eq_G8_refl', 5.7, 2.95, { fs: 23, w: 4.4, h: 1.25 });
  D.txt(s, '**N** gear ratio, here 50', { x: 10.0, y: 2.95, w: 2.6, h: 1.25, fontSize: 15, valign: 'middle' });
  big(s, 5.7, 4.4, 3.4, '0.05', 'kg m², the link itself', X.S, 1.35);
  big(s, 9.33, 4.4, 3.4, '0.10', 'kg m², the rotor seen through the gear', X.A, 1.35);
  D.txt(s, 'Example: rotor 0.00004 kg m², gear 50:1.', { x: 5.7, y: 5.95, w: 7.03, h: 0.4, fontSize: 16 });

  s = D.deep(
    'C2.G8',
    'Text left',
    'From the ideal motor to a real one',
    [
      'You see how each effect changes the same movement: turn a link by 1 radian.',
      'The ideal motor reaches 90 percent after 88 ms. With limits it needs 123 ms, with the inertia of the rotor 154 ms, and it swings over the goal by 7 percent. Friction and 20 ms of delay raise this to 16 percent.',
      'If a formula is not enough, measure: Hwangbo and others trained a **small neural network** with data of the real motors and put it into the simulator.',
      'Their robot dog then walked with a program that was trained only in simulation.',
    ],
    `STEP RESPONSE
Values of the example: link 0.05 kg m², rotor 0.10 kg m² behind the gear, controller kp = 100 Nm/rad, kd = 4.5 Nms/rad, largest torque 20 Nm, highest speed 12 rad/s, dry friction 1 Nm, delay 20 ms. With all effects 90 percent is reached after 153 ms, as early as without friction and delay, but the overshoot is larger. A joint of a robot dog has values of this size. They are not the data of a certain robot.

The same gains give another behaviour: gains that were tuned with the ideal motor are too aggressive for the real one. This is a common reason why a robot trembles or jumps when it is switched on for the first time. So nobody is within reach at this moment, the limits for torque and speed are low, and a separate protective stop works without the program.

ACTUATOR NETWORK (Hwangbo and others, 2019): input is the history of position errors and speeds of the joint, output is the torque. The robot ANYmal has springs in its joints, which are difficult to describe with formulas.

BETWEEN BOTH: formulas with a few measured parameters (friction, delay, kp, kd). Send a sine to the real joint, record it, and fit the parameters in the simulator until both curves agree. At the real joint: nobody within reach, start with a small and slow sine, and have a separate protective stop. C2_2 goes on from here.

WHAT TO CHECK FIRST: if a trained walking program fails on the robot, compare the commanded and the measured joint angles before you change the training.`,
  );
  H.lines(
    s,
    J.motor.t,
    [
      ['ideal', J.motor.ideal, 'g'],
      ['+ limits', J.motor.limit, 's'],
      ['+ rotor', J.motor.rotor, 't'],
      ['+ friction, delay', J.motor.all, 'a'],
    ],
    5.7, 1.3, 7.03, 4.2, { title: 'Angle of the link (rad), goal: 1', alt: 'Chart: the ideal motor reaches the goal without overshoot; with limits it is slower; with the rotor it overshoots by 7 percent, with friction and delay by 16 percent', lo: 0, hi: 1.2, unit: 0.2, x1: 0.6, xu: 0.1, xf: '0.0', fmt: '0.0' },
  );
  D.card(s, 5.7, 5.62, 7.03, 0.85);
  D.txt(s, 'The controller is the same in all four curves.', { x: 5.95, y: 5.62, w: 6.55, h: 0.85, fontSize: 17, valign: 'middle' });
  src(s, `${cites('hwangbo2019')}. Curves: own calculation with example values.`, 5.7, 6.55, 7.03);

  // ──────────────── G9
  s = D.deep(
    'C2.G9',
    'Text left',
    'Replay: the same commands in both worlds',
    [
      'You learn the first way to measure the gap: play the same commands and compare the movement.',
      'Record the commands and the positions of the real robot. Send the same commands to the simulator, from the same start. The error **e** is the root of the mean squared distance.',
      'In the simulator, do it without feedback. A controller corrects errors and hides the gap.',
      'With contacts the paths separate quickly. Then compare short pieces, or statistics of many runs.',
    ],
    `REPLAY
x_k is the measured quantity at time k: position, joint angle or force. e has the unit of x. Report it together with the length of the run.

RECORDING ON THE REAL ROBOT: nobody within reach, low speed, and a separate protective stop. Never play recorded commands without feedback on a robot that can fall, hit something or reach a person: nothing corrects its path. "Without feedback" on this slide is about the simulator.

SHORT PIECES: reset the simulator every 0.5 s to the measured state and compare the next 0.5 s. This shows where the model is wrong, for example only during impacts.

STATISTICS: throw an object 100 times and compare where it comes to rest.

EXAMPLE: Acosta and others used 550 recorded throws of a cube on a table, and jumps of the robot Cassie. They fitted friction, stiffness and damping in Drake, MuJoCo and Bullet to the data. Hits without a rebound were predicted well after the fit, elastic rebounds generally not. Above a certain value the stiffness hardly mattered.

WHAT REPLAY DOES NOT SAY: whether your PROGRAM will work. A small error can decide whether a gripper holds, and a large one can be unimportant. For this, look at the next slide.

DO NOT FIT AND TEST with the same recording. Keep a part of the data for the test, as in machine learning.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.6);
  D.eq(s, 'C2_part1_eq_G9_rmse', 5.7, 1.35, { fs: 22, w: 7.03, h: 1.6 });
  rows(
    s,
    [
      ['1  Record', 'commands and positions of the real robot', X.S],
      ['2  Replay', 'the same commands in the simulator, without feedback', X.T],
      ['3  Compare', 'calculate e, then look where the difference begins', X.A],
      ['4  Repeat', 'with new recordings that were not used for the fit', X.INK],
    ],
    5.7, 3.2, 7.03, 0.68, 0.12, 1.75, { f1: 17, f2: 15.5 },
  );
  src(s, `${cites('acosta2022')}.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'C2.G9',
    'Text left',
    'Does the simulator pick the right program?',
    [
      'You learn two numbers that say whether a simulator is good enough to choose between programs.',
      'Test several programs in both worlds. The **correlation** r tells whether the success rates rise and fall together. 1 means that all points lie on one rising line.',
      'The **ranking error** MMRV looks at pairs in the wrong order and asks how much success that costs. 0 means that the order is right.',
      'Example: eight braking programs. Simulator A has a wrong friction and still finds the best ones: r = 0.93. Simulator B misleads: r = −0.27.',
    ],
    `PREDICTIVE SIMULATION
THE EXAMPLE is made with three simulated worlds; no real robot was used. One plays the "real" world with μ = 0.60. Simulator A has 0.80, simulator B 0.25. Each of the eight programs brakes at another distance from the wall (0.10 to 0.50 m at 1 m/s). Success: the cart stops less than 15 cm in front of the wall without touching it. 2,000 runs each, with small random changes.
A: r = 0.93, MMRV = 0.08. B: r = −0.27, MMRV = 0.87.

SUCCESS RATES: "real" 0.72, 0.98, 0.99, 0.76, 0.16, 0, 0, 0. A: 0.95, 1.00, 0.93, 0.39, 0.02, 0, 0, 0. A puts program 2 first; in the "real" world program 3 is better by one hundredth.

FORMULA OF MMRV (Li and others 2024): N programs, R_i real success of program i. For each program take the worst mistake in the order with another program, then take the mean. The bracket is 1 if (simulation: i worse than j) and (reality: i worse than j) do not agree, and 0 otherwise. Equal values count as "not worse", as in the paper. This matters: with strict reversals only, B would have 0.78 instead of 0.87.

NUMBERS FROM PAPERS are on the next slide.

HOW MANY PROGRAMS? With three programs almost any correlation can be chance. Take more, clearly different ones (we suggest eight or more), and give a confidence interval.`,
  );
  s.addChart(
    pres.charts.BAR,
    [
      { name: '“real” world, μ = 0.60', labels: ['1', '2', '3', '4', '5', '6', '7', '8'], values: J.gap.real.map((v) => 100 * v) },
      { name: 'simulator A, μ = 0.80', labels: ['1', '2', '3', '4', '5', '6', '7', '8'], values: J.gap.good.map((v) => 100 * v) },
      { name: 'simulator B, μ = 0.25', labels: ['1', '2', '3', '4', '5', '6', '7', '8'], values: J.gap.bad.map((v) => 100 * v) },
    ],
    {
      x: 5.7, y: 1.3, w: 7.03, h: 3.8, barDir: 'col', barGrouping: 'clustered', chartColors: [HX.i, HX.s, HX.a], barGapWidthPct: 45, ...D.chartFonts, catAxisLabelFontSize: 14, catAxisLabelColor: X.INK, valAxisMinVal: 0, valAxisMaxVal: 100, valAxisMajorUnit: 25, valAxisLabelFontSize: 13,
      showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK, showCatAxisTitle: true, catAxisTitle: 'Program', catAxisTitleFontSize: 13, catAxisTitleColor: X.G, showTitle: true, title: 'Success of eight programs (percent)', titleFontSize: 15, titleColor: X.INK,
      altText: 'Bar chart: success rates of eight braking programs in the "real" world and in two simulators; simulator A shows a similar pattern, simulator B prefers other programs', objectName: 'Success in three worlds',
    },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.25);
  D.eq(s, 'C2_part1_eq_G9_mmrv', 5.7, 5.2, { fs: 15, w: 7.03, h: 1.25 });
  src(s, `${cites('li2024simpler')}. Example: all three worlds are simulated.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C2.G9',
    'Text top',
    'What others have measured',
    ['You get three published cases as a comparison for your own numbers. The setting was different each time, so do not compare the values with each other.'],
    `PUBLISHED GAPS
KADIAN AND OTHERS (2020): nine navigation models drove in a room and in its 3D scan. They call the correlation between simulation and reality "sim-vs-real correlation coefficient". For the success rate it was 0.18: the simulator said almost nothing about which model was better. One reason: in the simulator the robots had learned to slide along walls. After changing settings such as the sliding and the noise of the drive, it rose to 0.844. For the measure SPL (success weighted by the length of the path) it went from 0.603 to 0.875.

LI AND OTHERS (2024, SIMPLER): programs for robot arms, evaluated with camera pictures. They reduced the visual gap by putting photographs of the real background into the simulator, and fitted the behaviour of the arm. Pearson correlations between 0.855 and 0.976 in their main settings.

ACOSTA AND OTHERS (2022): see the slide before the last one.

THE WORD "reality gap" is at least 30 years old: Jakobi and others (1995) asked how much noise a simulator needs so that evolved controllers also work on the real robot. Too little noise and too much noise were both bad.

A CLOSING THOUGHT: a simulator is good or bad for a certain question. State the question, the measured number and the conditions.`,
  );
  D.table(
    s,
    [
      ['Study', 'Question', 'Result'],
      [`${D.cite('kadian2020')}`, 'Does the simulator show which navigation model is better?', 'Correlation **0.18**. After changing the settings of the simulator **0.84**'],
      [`${D.cite('li2024simpler')}`, 'Can programs for robot arms be compared in simulation?', 'Correlation 0.86 to 0.98 in the main settings'],
      [`${D.cite('acosta2022')}`, 'Do three engines predict a thrown cube and a landing robot?', 'Impacts without rebound: well. Elastic rebounds: generally not'],
    ],
    { x: 0.6, y: 2.4, w: 12.13, colW: [2.9, 4.6, 4.63], fs: 17, rowH: [0.5, 0.95, 0.8, 0.95] },
  );
  D.txt(s, '**A simulator is good for a certain question.** State the question, the number and the conditions.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `Success rates in the study of navigation; the words “reality gap” already in ${cites('jakobi1995')}.`);

  // ──────────────── G10
  s = D.deep(
    'C2.G10',
    'Text top',
    'Which engine calculates in which program?',
    ['You see on one page which method stands behind which program.'],
    `ENGINES
"Engine" means the part that calculates movement and contacts.

ODE: Webots uses its own copy. In the source code it calls the direct solver for all contacts of a group and a friction limit for each axis (G3).
DART is the standard engine of Gazebo; Bullet and others can be chosen. Its LCP solver is Dantzig's direct method if nothing else is set, PGS is possible.
PHYSX: rigid bodies as separate bodies, robots ("articulations") in joint coordinates. Solvers PGS and TGS.
MUJOCO: joint coordinates, soft and convex contacts, solvers Newton (standard), conjugate gradient, PGS.
NEWTON: a frame for several solvers. MuJoCo's equations for graphics cards are one of them. Others work with separate bodies, cloth or granular material.
BULLET: both descriptions are available.

COMPARING ENGINES is difficult. Erez and others suggest: look at the error over the computing time, for a scene with a known answer, and not at one of the two alone.

Drake and Pinocchio (with its simulators) are further names from research. They are strong in optimisation and control.`,
  );
  D.table(
    s,
    [
      ['Engine', 'Found in', 'Coordinates', 'Contact and solver'],
      ['**ODE**', 'Webots', 'separate bodies', 'hard with a little softness; direct solver'],
      ['**DART**', 'Gazebo (standard)', 'joints', 'hard; direct solver or Gauss-Seidel'],
      ['**PhysX**', 'Isaac Sim, Isaac Lab', 'joints for robots, else separate', 'hard; two kinds of Gauss-Seidel'],
      ['**MuJoCo**', 'MuJoCo, Newton', 'joints', 'soft and convex; Newton, CG, Gauss-Seidel'],
      ['**Newton**', 'Isaac Lab, Isaac Sim', 'depends on the solver', 'several solvers, for graphics cards'],
      ['**Bullet**', 'PyBullet, CoppeliaSim', 'both', 'hard; Gauss-Seidel'],
    ],
    { x: 0.6, y: 1.9, w: 12.13, colW: [1.5, 2.9, 3.2, 4.53], fs: 16, rowH: [0.48, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  D.txt(s, 'The setting decides, not only the name. Read which solver and which friction model your version uses.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 17.5 });
  src(s, `${cites('lelidec2024', 'gazebo_physics', 'mujoco_computation', 'newton_github', 'erez2015')}. State of December 2026.`);

  s = D.deep(
    'C2.G10',
    'Title only',
    'Versions and dates, December 2026',
    null,
    `VERSIONS
This is the only slide with version numbers. It was checked on 26 December 2026 at the pages of the projects. Update it once a year.

WEBOTS R2027a is the version of our exercises.
GAZEBO: Jetty is a version with long-term support. The old Gazebo Classic 11 reached its end in January 2025.
MUJOCO: 4.0 of 6 November 2026 brought speculative contacts (G4).
ISAAC SIM 6.3 needs Ubuntu 24.04 or 26.04, or Windows 11, and at least an RTX 4080 with 16 GB.
ISAAC LAB: 3.0.0 was released on 20 October 2026, 3.1.0 on 19 December 2026. It runs without Isaac Sim, with the engine Newton. The way through Isaac Sim is marked as outdated in 3.1.
NEWTON is a project of the Linux Foundation, started by Disney Research, Google DeepMind and NVIDIA.
Others: PyBullet 3.2.7 (January 2025, the package for Python), CARLA 1.0 (November 2026).

FOR YOUR PROJECT: write the version of the simulator into your report. The same model can behave differently in the next version, because standard values change.`,
  );
  D.table(
    s,
    [
      ['Program', 'Version', 'Released', 'Good to know'],
      ['**Webots**', 'R2027a', '3 December 2026', 'used in our exercises'],
      ['**Gazebo**', 'Jetty', 'September 2025', 'supported until May 2031'],
      ['**MuJoCo**', '4.2.0', '16 December 2026', 'looks ahead since 4.0 (November 2026)'],
      ['**Isaac Sim**', '6.3.0', '18 December 2026', 'needs a card like the RTX 4080, 16 GB'],
      ['**Isaac Lab**', '3.1.0', '19 December 2026', '3.0.0 came on 20 October 2026; runs without Isaac Sim'],
      ['**Newton**', '1.9.0', '10 December 2026', 'project of the Linux Foundation'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.9, 1.7, 2.7, 5.83], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '**Write the version of your simulator into every report.** Standard values change between versions.', { x: 0.6, y: 5.95, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `${cites('webots_github', 'gazebo_releases', 'mujoco_changelog', 'isaacsim_notes', 'isaaclab_releases', 'isaaclab_install', 'newton_github')}. Checked on 26 December 2026.`);

  s = D.deep(
    'C2.G10',
    'Text left',
    'Many copies: what “steps per second” hides',
    [
      'You learn to read the speed that a simulator promises.',
      'The training of the main part made 590 million physics steps in less than 20 minutes, **with** uneven ground and **with** learning.',
      'Our standing dog had neither, so the numbers in the table cannot be compared directly.',
      'A graphics card gains with thousands of equal scenes. For one scene it can be slower than a processor.',
    ],
    `THROUGHPUT
CALCULATION: 4,096 robots x 24 decisions x 1,500 rounds = 147 million decisions. Each contains 4 physics steps of 5 ms: 590 million. Divided by 1,200 s: 490,000 per second. "Less than 20 minutes" makes it a lower limit. The card was one of the year 2021.

WHAT TO ASK when you read a number
1. Which scene? Our dog has 4 contacts, our bowl 198: 200,000 against 9,000 steps per second.
2. Which time step? Steps per second say little without it. Better: simulated seconds per second.
3. With or without learning, cameras, and copying of data?
4. How many copies? The time per step and copy falls until the card is full.

SINGLE SCENE: the MuJoCo documentation says that MJX can be ten times slower than MuJoCo for one scene.

DIFFERENTIABLE SIMULATORS give the derivative of the result with respect to the inputs. At contacts and in chaotic movements the derivative can be useless or misleading. Suh and others compare it with methods that only use the results.

A processor with many cores also runs many copies, one per core.`,
  );
  D.table(
    s,
    [
      ['Who, which scene', 'Steps per second'],
      ['One core, dog standing, 4 contacts', '200,000'],
      ['One core, dog with fine contact shapes', '21,000'],
      ['One core, bowl with 198 contacts', '9,000'],
      ['One graphics card, 4,096 dogs walking and learning (2021)', 'about 500,000'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [4.9, 2.13], fs: 16.5, rowH: [0.5, 0.58, 0.58, 0.58, 0.85] },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.55);
  D.txt(s, '**Compare only the same scene** with the same time step.', { x: 5.95, y: 4.75, w: 6.55, h: 1.55, fontSize: 18, valign: 'middle' });
  src(s, `${cites('rudin2022', 'makoviychuk2021', 'suh2022')}. One core: Apple M5 Pro, MuJoCo 4.2.`, 5.7, 6.42, 7.03);

  s = D.deep(
    'C2.G10',
    'Text left',
    'The same run again, and one nanometre',
    [
      'You learn when a run can be repeated exactly and why comparing single runs is not enough.',
      'We ran the bowl twice with the same program on the same computer. The difference was **exactly zero**.',
      'Then we moved one of the 70 objects by one nanometre. After 1 second nothing could be seen. After 2 seconds the objects lay **3.6 cm** apart on average.',
      'Contacts enlarge small differences quickly, as in **chaotic** systems. Another processor or a new version can have the same effect.',
    ],
    `REPEATABILITY AND CHAOS
SAME RESULT needs: same program version, same processor type and compiler settings, same settings, same seed, same order of the calculations. Several threads can change the order of the additions, and rounding then differs in the last digit. Webots says that more than one physics thread can make runs that cannot be repeated. Graphics cards do not guarantee the order either.

THE CHART: the vertical axis is logarithmic. Each line upwards is a factor of 1,000. Only one of 70 objects was moved, so the mean starts at 1/70 nm. For about 0.8 s nothing grows. Then the largest difference grows from 1 nm to 20 cm in little more than one second. In the end it is limited by the size of the bowl.

CONSEQUENCES
1. Do not compare two single runs of a scene with many contacts. Compare the mean and the spread of many runs.
2. A program must not depend on such details. If it works only with one seed, it does not work.
3. For finding mistakes in your own program, exact repeatability is very valuable. Fix the seed and use one thread.

In reality the start is never known to a nanometre. So the exact path of 70 falling objects cannot be predicted, whatever the simulator can do.`,
  );
  await fig(s, A + 'C2_part1_G10_chaos.png', 'Chart with a logarithmic axis: the largest difference between two runs stays at 1 nanometre for 0.8 seconds and has grown to 20 centimetres after 2 seconds', {
    cap: 'Two runs of the bowl. In the second, one object started 1 nm to the side.',
    key: 'Compare **many runs**, with their mean and their spread.',
    src: `${cites('webots_worldinfo')}. Own runs, MuJoCo 4.2.`,
  });

  await D.save(path.join(__dirname, '../decks/C2_1_What_Is_Inside_a_Simulator.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
