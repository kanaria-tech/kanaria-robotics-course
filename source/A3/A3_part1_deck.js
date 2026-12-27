// Lecture A3, part 1: What can a robot sense?
// Main part for newcomers, "Go deeper" (A3.G1 to A3.G10) at the end; part 2 of A3 continues with A3.G11.
// Every number is computed in A3/A3_part1_numbers.py, in the script of the picture, or comes from the source on the slide.
// Pictures: A3/A3_part1_raw_data_figures.py, A3_part1_go_deeper_figures.py, A3_part1_pictures_of_the_room.py and the A3_part1_animations_*.py
const fs = require('fs'),
  path = require('path');
const NAME = 'What can a robot sense?';
const H = require('../lib/head.js')('A3', NAME, 1, 'A3_part1_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, W, src, cap, opener, big, box, lines, HX, cites, formula, fig } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'A3_part1_chart_data.json'), 'utf8'));
const EQ = 'A3_part1_eq_';

(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture A3, part 1', 'Encoders, cameras, lasers, touch, satellites', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture is a robot dog in a room, seen with the eyes of a laser scanner. Every dot is one measured distance: red is near, blue is far. The black circle around the dog is the place where the scanner does not look, because the beams pass over it.

Ask: "What can you recognise?" A chair, a table, some boxes. "What is missing?" Everything behind the boxes and everything under the table top. A glass wall would be missing, too: light passes through it. We come back to that in five minutes.

HOW A3 IS DIVIDED
Part 1, this deck: which senses exist, what they really deliver, and how each of them is fooled. Topics A3.1, A3.2, A3.7, A3.8, in this order.
Part 2: how a voltage becomes a number that you can trust. Sampling, filters, cables, calibration, time, data sheets (A3.3 to A3.6, and A3.9).

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (A3.G1 to A3.G10) are for readers who want the formulas, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 240 minutes: 200 for the four topics and 40 for the opening, the exercise and the questions at the end. Suggested split over two sessions of two hours: first the opening, A3.1 and A3.2 up to the mistakes of the laser, then the rest.

SHORT VERSION (100 minutes): from A3.1 the encoder, the wheels, the accelerometer, the gyroscope and the mixture; from A3.2 the four pictures of one room, the two cameras, the picture with holes, the laser with its mistakes, ultrasonic, and the table "What each of them misses"; from A3.7 the skin with a camera; from A3.8 the circles and the last table. This is enough for the exercise.

THE RED THREAD: every sensor feels one simple physical thing, a count, a voltage, a time, a brightness. Everything else that a robot believes about the world is calculated from it, and each calculation rests on an assumption.

For each sensor we go the same way: what it feels, the raw data it sends, what we calculate from them, how it is fooled.`,
  );
  H.roadmap(s, [
    ['A3.1', 'What does the robot know about itself?', 'Encoders, inertial sensors, motor current', '55 min', X.A],
    ['A3.2', 'What does it know about the world?', 'Cameras, depth, laser, ultrasonic, radar, and what each of them misses', '90 min', X.S],
    ['A3.7', 'What does touch add?', 'Forces at the wrist, skin with a camera inside, a camera that reports changes', '25 min', X.T],
    ['A3.8', 'Where on Earth am I?', 'Satellites, corrections to the centimetre, radio indoors', '30 min', X.G],
  ]);
  D.txt(s, '**This week in simulation:** a cart with three sensors drives past seven objects. Predict which sensor misses which object.', {
    x: 0.6,
    y: 5.8,
    w: 12.1,
    h: 0.5,
    fontSize: 17,
  });

  D.courseMap(
    'A3',
    `COURSE MAP (1 min)
A3 is the "sense" in sense, think, act. Its results are used in almost every later lecture: wheels and their errors in B1, camera pictures in C3, laser maps in C4, touch in B3 and D1, learning from sensor data in part D.

If students keep one habit from today: for each sensor ask what it really feels, what is assumed, and when the assumption is wrong.`,
  );

  s = D.slide(
    'Text left',
    'The laser reports a free way, and there is a door',
    [
      'The **meal robot** brings lunch through a hospital corridor. It will stay with us for the whole lecture.',
      'Its laser scanner measures the distance ahead, to the centimetre. It reports 1.9 m of free way, and in the same moment the robot hits a door.',
      'The door is made of glass. The light went through it and came back from the wall behind.',
      'So the number was **right**, and the conclusion “the way is free” was **wrong**. Many mistakes with sensors have this form.',
    ],
    `THE STORY OF THE LECTURE (3 min)
Let the first half of the animation run. Ask: "Is the laser broken?" No. It measured the distance to the wall behind the door, very exactly.

Second half: the same robot with an ultrasonic sensor in addition. Sound does not pass through a pane of glass, it comes back. The robot stops 0.5 m before the door, while the laser still reports 2.4 m.

Two questions come out of this story, and they are the plan of the lecture: How does each sensor work, so that I know when to believe it? And which two sensors belong together?

The numbers are from our simulation: 1 m/s, a wall 1.9 m behind the door.`,
  );
  await fig(s, G + 'A3_part1_opening_glass_door.gif', 'Animation: a robot with a laser drives into a glass door because the laser measures the wall behind; with an ultrasonic sensor it stops in time', {
    key: 'Sound comes back from glass. With an **ultrasonic sensor** in addition, the robot stops half a metre before the door.',
  });

  s = D.slide(
    'Text top',
    'Every sensor feels one simple thing',
    ['No sensor feels “a door” or “I am here”. It feels something simple, and the rest is calculated. The calculation **assumes** something about the world.'],
    `ONE TABLE FOR THE WHOLE LECTURE (4 min)
Go through one row slowly, for example the wheel. The encoder counts slots that pass by. From the count we calculate the distance driven. This assumes that the wheel rolls and never slips. On a wet floor the count is right and the distance is wrong.

Let the students find the last column for the accelerometer when it comes: the robot brakes, and the sensor cannot tell braking from tilting.

WORDS: we say that a sensor "feels" something, or that a robot "knows" or "believes" it. This is a picture. The sensor measures, and the robot calculates.

A broken sensor that reports an error is easy to handle. A healthy sensor in the wrong situation is dangerous, because everything looks normal.

The four rows are the four topics of today: A3.1, A3.2 (twice) and A3.8.`,
  );
  D.table(
    s,
    [
      ['Sensor', 'It feels', 'We calculate', 'It is fooled when'],
      ['**Encoder on a wheel**', 'Slots that pass by', 'The distance driven', 'the wheel slips'],
      ['**Laser scanner**', 'The time until light returns', 'The distance to an object', 'the light passes through glass'],
      ['**Camera**', 'The brightness of each pixel', '“A cup, two metres away”', 'the lamp goes out'],
      ['**Satellite receiver**', 'The arrival times of radio signals', 'A place on Earth', 'a signal takes a detour'],
    ],
    { x: 0.6, y: 2.35, w: 12.13, colW: [2.9, 3.4, 3.0, 2.83], fs: 18, rowH: [0.5, 0.68, 0.68, 0.68, 0.68] },
  );
  D.txt(s, '**Three questions for every sensor today:** What does it feel? What do we assume? When is that wrong?', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 18.5 });

  s = D.slide(
    'Title only',
    'A robot has three kinds of questions',
    null,
    `MAP OF THE SENSES (3 min)
The technical words: sensors for the robot's own body are called proprioceptive, sensors for the outside world exteroceptive.

Humans have both. Close your eyes and touch your nose. Muscles and joints report where the arm is. Encoders do the same for a robot.
Stand on one leg with open eyes, then with closed eyes. Your inner ear feels turning and tilting. It works, and together with the eyes it works much better. Combining sensors comes back in a few slides.

Ask: "Which group is enough for an arm in a car factory?" For a long time only the first one, because the world around it was built so that everything stood in its place. As soon as things may move, the second group is needed.`,
  );
  for (const [i, r] of [
    ['Its own body', 'Where are my joints? Am I tilted? How hard do I push?', ['Encoder: angle of a joint', 'Inertial sensor: turning, tilting, pushes', 'Motor current: torque', 'Force sensor at the wrist'], X.A, tb.TbRobot, 'A3.1 and A3.7'],
    ['The world around it', 'What is there? How far away? Does it move?', ['Camera: colours and shapes', 'Laser, depth camera: distances', 'Ultrasonic: something is near', 'Radar: distance and speed'], X.S, md.MdVisibility, 'A3.2'],
    ['Its place', 'Where am I on a map that others use, too?', ['Satellites: outdoors', 'Radio anchors: indoors', 'Or: compare the view with a map (lecture C4)'], X.T, md.MdPlace, 'A3.8'],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.4, 3.89, 4.95);
    D.dot(s, x + 0.25, 1.62, 0.85, r[3], '');
    await D.icon(s, r[4], x + 0.45, 1.82, 0.45, W, r[0]);
    D.txt(s, r[0], { x: x + 1.28, y: 1.62, w: 2.5, h: 0.85, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.27, y: 2.7, w: 3.4, h: 0.85, fontSize: 17, bold: true, color: r[3] });
    D.txt(s, r[2].map((q) => '- ' + q), { x: x + 0.27, y: 3.7, w: 3.45, h: 1.95, fontSize: 16, paraSpaceAfter: 6 });
    D.txt(s, r[5], { x: x + 0.27, y: 5.8, w: 3.4, h: 0.35, fontSize: 14, color: X.G });
  }

  // ════════════════ A3.1
  D.section('A3.1 Sensing the robot itself', 'A3.1');

  s = opener(
    'A3.1',
    'Eyes closed, where is your hand?',
    ['Before a robot looks at the world, it has to know its own body: the angle of every joint, which way is down, and how hard it pushes.'],
    'About 55 minutes',
    `Transition slide (1 min).
The arrows on the robot dog are the axes of the inertial sensor in its body. When the body tilts, the arrows tilt. The dog needs this tilt at every moment, otherwise it falls.

Ask: "How does the dog notice that its foot is on the ground?" Possible answers: a switch in the foot, the current of the knee motor, the shock in the accelerometer.`,
  );
  await D.fit(s, G + 'A3_part1_slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot dog tilts its body, the axes of its inertial sensor tilt with it');

  s = D.slide(
    'Title only',
    'The hidden senses of two robots',
    null,
    `WHERE THE SENSORS ARE (3 min)
Neither robot looks as if it had many sensors, because the ones for its own body are hidden inside.

LEFT: a robot arm with six joints, the UR5e from lecture A2. In every joint: an encoder for the angle, a measurement of the motor current, and a temperature sensor that protects the motor. This model has in addition a force and torque sensor at the wrist.

RIGHT: the TurtleBot3 from lecture A1, a small teaching robot. The encoder is inside each wheel motor, the inertial sensor sits on the controller board. The laser scanner on top looks at the world; that is topic A3.2.

Count together: six angles, six currents, six temperatures, and six numbers from the wrist. 24 numbers, many times per second, before the robot has looked at anything.

LINK TO MACHINE LEARNING: this list is called the proprioceptive state. When a paper on robot learning says that the network receives "images and proprioception", this list is meant.`,
  );
  D.card(s, 0.6, 1.35, 5.95, 5.3);
  D.card(s, 6.78, 1.35, 5.95, 5.3);
  const ur = await D.fit(s, A + 'A3_part1_slide06_topic1_own_ur.png', 0.85, 1.75, 3.2, 4.0, 'Robot arm UR5e with its six joints marked');
  await D.fit(s, A + 'A3_part1_slide06_topic1_own_tb.png', 7.0, 1.85, 3.05, 3.7, 'Small wheeled robot with its decks, boards and wheels visible');
  const P0 = J.own.pts.map((p) => [ur.x + p[0] * ur.w, ur.y + p[1] * ur.h]);
  [0, 1, 2, 3, 4, 5].forEach((i) =>
    D.dot(s, P0[i][0] - 0.13 + [0, 0.14, 0, -0.1, 0.1, 0][i], P0[i][1] - 0.13 + [0.12, 0, 0, 0.1, -0.02, 0.1][i], 0.26, X.A, String(i + 1), { fs: 12, line: X.W }),
  );
  D.txt(s, ['**Robot arm, six joints**', '[[a|In every joint:]] angle, motor current, temperature', '[[s|At the wrist:]] three forces and three torques'], { x: 4.2, y: 1.85, w: 2.2, h: 3.4, fontSize: 16, paraSpaceAfter: 9 });
  D.txt(s, '6 + 6 + 6 + 6 = **24 numbers**, many times per second', { x: 0.85, y: 5.95, w: 5.5, h: 0.5, fontSize: 16.5 });
  D.txt(s, ['**Small mobile robot**', '[[a|In each wheel:]] the angle', '[[t|On the board:]] inertial sensor, battery voltage', '[[s|On top:]] a laser scanner, which looks at the world'], { x: 10.3, y: 1.85, w: 2.25, h: 3.4, fontSize: 16, paraSpaceAfter: 9 });
  D.txt(s, 'From two wheel angles it calculates where it is', { x: 7.03, y: 5.95, w: 5.5, h: 0.5, fontSize: 16.5 });
  src(s, `What the arm reports: ${cites('ur_rtde')}.`, 0.6, 6.68);

  s = D.slide(
    'Text left',
    'An encoder counts slots',
    [
      'How far has a wheel turned? An **encoder** measures it by counting.',
      'A disc with slots sits on the axle. A lamp shines from one side, a light sensor looks from the other. Slot, no slot, slot: each change is counted.',
      '**Raw data:** a signal that is on or off. A circuit counts its changes, and the program reads one whole number, the **count**.',
      'Many robots use a small magnet and a chip that feels its direction. The result is again a count.',
    ],
    `ENCODER (4 min)
Let the animation run once without words. For now look only at sensor A (teal). The second sensor is the topic of the next slide.

The drawing has 16 slots, so that one can see them. Each slot gives four counts, 64 per turn. The wheel motors of the TurtleBot3 have a magnetic encoder with 4,096 counts per turn.

EXAMPLE on the slide: 1,024 of 4,096 counts is a quarter of a turn, 90 degrees.

Ask: "The count is 8,192. What can you say about the wheel?" Two full turns away from the place where the counter was set to zero, if the counter keeps counting after a full turn. (Some motors can be set so that they start again at 0 after each turn. The manual tells.) Whether the robot has moved is another question: the wheel could have been in the air.`,
  );
  await fig(s, G + 'A3_part1_slide07_topic1_enc.gif', 'Animation: a slotted disc turns left and right, two light sensors produce shifted signals, a counter counts up and down', {});
  formula(s, EQ + 'enc', 'A wheel with 4,096 counts per turn: the count **1,024** means 90°, a quarter turn.', 5.7, 5.05, 7.03, 1.5, { split: 4.15, fs: 20, size: 16 });
  src(s, `4,096 counts per turn: wheel motor of the TurtleBot3, ${cites('xl430_manual')}.`, 5.7, 6.65, 7.03);

  s = D.slide(
    'Text left',
    'A second light sensor tells the direction',
    [
      'With one light sensor the robot can count, but it cannot tell forwards from backwards. So there are two, **A** and **B**, a quarter of a slot apart.',
      'If A changes first, the wheel turns left, and the count goes up. If B changes first, it turns right, and the count goes down.',
      'Both sensors together change four times per slot. 16 slots give 64 counts per turn.',
      '**How it is fooled:** if the program looks too rarely, slots pass unseen. So a special circuit does the counting.',
    ],
    `DIRECTION (3 min)
Point at the two signals and ask: "How do you see from the curves that the direction changed?" The order of the steps reverses.

This way of reading is called quadrature, because the two signals are a quarter of a period apart.

LOST COUNTS: at 1 m/s a wheel with a radius of 33 mm and 4,096 counts per turn makes almost 20,000 counts per second. A program would have to look every 50 millionths of a second. A counter circuit in the microcontroller does that without the program.

A3.G1 shows how a program notices that a count was lost, and how one gets a smooth speed from counts. Looking too rarely has a name, aliasing, and is the first topic of part 2 (A3.3).`,
  );
  await fig(s, G + 'A3_part1_slide07_topic1_enc.gif', 'Animation: signals A and B of an encoder; their order shows the direction of turning', {
    key: '**A first: left. B first: right.** The order of the steps shows the direction.',
  });
  D.deeper(s, 'A3.G1', 'Lost counts, speed');

  s = D.slide(
    'Text left',
    'After switching on, some encoders have forgotten the angle',
    [
      'An **incremental** encoder counts changes. After switching on, the count is zero, wherever the arm stands. The robot must first drive to a known point. This is called **homing**.',
      'An **absolute** encoder has a pattern that is different at every angle. It knows the angle at once.',
      'In this pattern only **one** ring changes from field to field. So a reader on a border is wrong by one field at most.',
    ],
    `INCREMENTAL AND ABSOLUTE (3 min)
Ask first: "You switch a robot arm on, and it does not know its angles. What could go wrong during homing?" It moves without knowing where it is. If something stands in the way, it hits it.

3D printers are a well-known example of homing: at the start they drive slowly against a switch in the corner.

The pattern is called Gray code. Let the students check it: follow a border between two fields; only one ring changes. A3.G1 explains why ordinary binary numbers would be dangerous here. Four rings give 2 to the power of 4 = 16 fields, 12 rings give 4,096.

And if the joint can turn more than once? Then the number of full turns has to be remembered, too, by a battery or a second gear.`,
  );
  await fig(s, A + 'A3_part1_slide08_topic1_discs.png', 'Two encoder discs: one ring of equal slots, and four rings with a Gray code pattern', {});
  D.table(
    s,
    [
      ['', 'Incremental', 'Absolute'],
      ['After switching on', 'Drive to a known point first', 'Knows the angle at once'],
      ['After a lost count', 'Wrong until the next homing', 'Right at the next reading'],
      ['Typical place', '3D printers, wheels', 'Joints of robot arms'],
    ],
    { x: 5.7, y: 4.65, w: 7.03, colW: [1.95, 2.65, 2.43], fs: 15, rowH: [0.42, 0.48, 0.48, 0.48] },
  );
  D.deeper(s, 'A3.G1', 'Gray code');

  s = D.slide(
    'Text left',
    'How fine is fine enough?',
    [
      'Our wheel motor divides one turn into 4,096 counts. One count is less than a tenth of a degree. Is that good?',
      'On a **wheel** it is plenty. One count is a twentieth of a millimetre of driving.',
      'In the **shoulder of an arm** the same small angle is far away from the hand. There it becomes more than a millimetre.',
      'So ask: **what does one count mean at the place where it matters?**',
    ],
    `RESOLUTION (3 min)
On the board: 360 / 4,096 = 0.088 degrees = 0.00153 radians.
Wheel with a radius of 33 mm: 0.00153 x 33 mm = 0.05 mm.
Arm with a reach of 850 mm: 0.00153 x 850 mm = 1.3 mm.
Path = angle (in radians) times radius, that is all.

The count is a property of the sensor. What it means is a property of the machine.

Many arms have the encoder on the motor side of the gear. With a gear of 100 to 1 the counts at the joint become 100 times finer. But the play and the bending of the gear are not seen. So some arms have two encoders per joint, one before and one after the gear.

FINE IS NOT THE SAME AS CORRECT. A ruler with fine lines that was printed 2 per cent too long is fine and wrong. This difference is a topic of part 2 (A3.5).`,
  );
  D.eq(s, EQ + 'res', 5.7, 1.35, { fs: 26, w: 7.03, h: 0.9 });
  D.card(s, 5.7, 2.4, 3.4, 4.1);
  D.card(s, 9.33, 2.4, 3.4, 4.1);
  D.txt(s, 'On a wheel', { x: 5.95, y: 2.52, w: 2.9, h: 0.4, fontSize: 18, bold: true });
  D.txt(s, 'In a shoulder', { x: 9.58, y: 2.52, w: 2.9, h: 0.4, fontSize: 18, bold: true });
  s.addShape(S.ellipse, { x: 6.75, y: 3.15, w: 1.3, h: 1.3, fill: { color: X.DK }, line: { type: 'none' }, objectName: 'Wheel' });
  s.addShape(S.ellipse, { x: 7.2, y: 3.6, w: 0.4, h: 0.4, fill: { color: X.P }, line: { type: 'none' }, objectName: 'Hub' });
  D.line(s, 6.1, 4.48, 8.8, 4.48, { w: 2.5, color: X.G });
  D.txt(s, 'radius 33 mm', { x: 5.95, y: 4.56, w: 2.9, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
  D.line(s, 9.75, 4.4, 12.35, 3.35, { w: 9, color: X.G });
  D.line(s, 9.75, 4.4, 12.42, 3.68, { w: 2, color: X.A, dash: 'dash' });
  D.dot(s, 9.53, 4.18, 0.44, X.INK, '');
  D.txt(s, 'reach 850 mm', { x: 10.5, y: 4.56, w: 2.1, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
  D.txt(s, '0.05 mm', { x: 5.95, y: 5.0, w: 2.9, h: 0.7, fontSize: 34, bold: true, color: X.OK, align: 'center' });
  D.txt(s, '1.3 mm', { x: 9.58, y: 5.0, w: 2.9, h: 0.7, fontSize: 34, bold: true, color: X.A, align: 'center' });
  D.txt(s, 'per count: plenty', { x: 5.95, y: 5.75, w: 2.9, h: 0.35, fontSize: 16, align: 'center' });
  D.txt(s, 'per count: too coarse', { x: 9.58, y: 5.75, w: 2.9, h: 0.35, fontSize: 16, align: 'center' });

  s = D.slide(
    'Title only',
    'From two wheel counts to a place on the floor',
    null,
    `ODOMETRY, THE IDEA (3 min)
Show the three cases with two pencils or with your own legs. Longer steps with the right leg turn you to the left.

The computer does this many times per second: a tiny step forward, a tiny turn, add it to the last position. Lecture B1 has the formulas.

PREDICTION: let everybody write down a number before you go on. Typical answers: 8 cm (1 per cent of 8 m), sometimes 2 cm. The next slide shows the answer: 70 cm.

The four turns are made on the spot. In our calculation the small error during these turns is included.

Do not give the answer here. The interesting question on the next slide is why the obvious answer, 1 per cent of 8 metres, is so far off.`,
  );
  for (const [i, r] of [
    ['Both wheels the same', 'The robot drives straight on.', 1, 1],
    ['Right wheel farther', 'It drives a curve to the left.', 0.55, 1],
    ['Equally far, but opposite', 'It turns on the spot.', -0.7, 0.7],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.35, 3.89, 3.2);
    const cx = x + 1.945,
      cy = 2.45;
    s.addShape(S.ellipse, { x: cx - 0.45, y: cy - 0.45, w: 0.9, h: 0.9, fill: { color: X.DK }, line: { type: 'none' }, objectName: 'Robot from above' });
    s.addShape(S.ellipse, { x: cx - 0.08, y: cy - 0.38, w: 0.16, h: 0.16, fill: { color: X.S }, line: { type: 'none' }, objectName: 'Front' });
    for (const [k, v] of [[-1, r[2]], [1, r[3]]]) {
      s.addShape(S.roundRect, { x: cx + k * 0.6 - 0.09, y: cy - 0.24, w: 0.18, h: 0.48, rectRadius: 0.04, fill: { color: X.G }, line: { type: 'none' }, objectName: k < 0 ? 'Left wheel' : 'Right wheel' });
      D.line(s, cx + k * 0.86, cy + (v > 0 ? 0.35 : -0.35), cx + k * 0.86, cy + (v > 0 ? 0.35 : -0.35) - v * 1.0, { w: 4, color: X.A, arrow: true });
    }
    D.txt(s, r[0], { x: x + 0.15, y: 3.35, w: 3.6, h: 0.4, fontSize: 17.5, bold: true, align: 'center' });
    D.txt(s, r[1], { x: x + 0.15, y: 3.8, w: 3.6, h: 0.4, fontSize: 16, align: 'center' });
  }
  D.txt(s, 'The computer adds up many such small steps and always knows where the robot should be. This is called **odometry**. It works in the dark, needs no extra part, and never looks at the world.', {
    x: 0.6, y: 4.75, w: 12.13, h: 0.75, fontSize: 17.5 });
  D.card(s, 0.6, 5.6, 12.13, 0.95, { fill: 'FDF1DC' });
  D.txt(s, '**Predict:** the wheels are 16 cm apart, and the right one is 1% larger than the program assumes. The robot drives a square with sides of 2 m and turns left at each corner. How far from the start does it end?', {
    x: 0.85, y: 5.6, w: 11.6, h: 0.95, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'One per cent on one wheel, 70 centimetres in the end',
    [
      'The robot reports: “I am back at the start.” But it stands 70\u00a0cm away and looks in a wrong direction.',
      'The larger wheel makes the robot **turn a little** with every metre, by 3.6 degrees. It does not notice.',
      'After a few metres it drives in a wrong direction, and each further metre adds to the error.',
      'Slipping wheels, carpets and worn tyres have the same effect. Because odometry only adds, the error **grows without limit**.',
    ],
    `ODOMETRY, THE RESULT (4 min)
Compare with the predictions. One per cent of 8 m would be 8 cm. The robot is wrong by 70 cm.

Why so much? The larger wheel drives 1 cm more in each metre. The wheels are 16 cm apart. 1 cm / 16 cm = 0.0625 radians = 3.6 degrees per metre. After 8 m the direction is wrong by 30 degrees.

RULE TO REMEMBER: errors of direction hurt more than errors of distance.

Position = last position + movement: this is called dead reckoning, a word from navigation at sea. All methods of this kind drift. Sooner or later the robot has to look at the world. Lecture B1 measures and reduces these errors, C4 removes them with a map.

DEMONSTRATION: a student closes the eyes and walks a square of 2 metres by counting steps. The class marks the start and the end.`,
  );
  await fig(s, G + 'A3_part1_slide10_topic1_odo.gif', 'Animation: a robot believes that it drives a square, but its real path bends away', {});
  big(s, 5.7, 5.2, 2.25, '1%', 'difference between the two wheels', X.INK);
  big(s, 8.09, 5.2, 2.25, '3.6°', 'wrong direction after each metre', X.T);
  big(s, 10.48, 5.2, 2.25, '70 cm', 'wrong position after 8 metres', X.A);

  s = D.slide(
    'Text left',
    'An accelerometer is a weight on springs',
    [
      'In your phone sits a tiny weight on tiny springs. A chip measures how far the weight is pushed aside. Such a sensor is called an **accelerometer**.',
      '**Standing still**, the weight sags, because gravity pulls. The sensor reports 1 g. So it shows which way is down.',
      '**Pushed** to the side, the weight stays behind.',
      '**Falling**, it floats, and the sensor reports zero.',
      '**g** is the pull of gravity, 9.81 m/s².',
    ],
    `ACCELEROMETER (4 min)
Go through the three boxes one after the other.

LEFT, tilting: the sensor measures gravity along its own axes. From the two numbers one gets the tilt, see the next slide. At 28 degrees: 0.47 g and 0.88 g.
MIDDLE, moved to and fro without tilting.
RIGHT, free fall: zero in all directions. Some laptops used this to notice a fall and to protect the hard disk.

DEMONSTRATION: hang a key on a string. Stand still: it shows down. Walk quickly: it swings back.

Students find it strange that a sensor on the table reports 1 g although nothing moves. The table pushes the housing up, and the springs have to carry the weight. That push is what the sensor feels.`,
  );
  await fig(s, G + 'A3_part1_slide11_topic1_acc.gif', 'Animation: a mass on springs in a box that is tilted, pushed to the side, and falling', {
    cap: 'The orange weight (the “mass”) in three situations.',
    key: '**Raw data:** three numbers, the push along x, y and z, for example (0.00, 0.00, 1.00) g at rest.',
  });

  s = D.slide(
    'Text left',
    'To an accelerometer, a push looks like a tilt',
    [
      'The left box is **tilted** by 28 degrees. It reports 0.47 g along its floor and 0.88 g upwards. The robot calculates back: 0.47 / 0.88 is the tangent of 28°.',
      'The middle box stands upright and is **pushed**: 0.6 g along the floor, 1 g upwards. The same calculation gives 31°, and this is wrong.',
      'The sensor measures gravity and push as **one** arrow. It cannot tell them apart.',
      'The meal robot brakes from 1 m/s within half a metre. During this time its accelerometer reports a tilt of almost **6 degrees**, on a flat floor.',
    ],
    `PUSH OR TILT (3 min)
THE SIZE OF THE TILT FROM TWO NUMBERS: tilt = atan2(along the floor, upwards). atan2(0.47, 0.88) = 28 degrees, atan2(0.6, 1.0) = 31 degrees.
WITH ITS SIGN, for x forwards, z upwards and "leaning forwards is positive": a robot that leans forwards reports a negative x, so tilt = atan2(-x, z). The filter on the slide "One line of code does the mixing" needs this form. Without the minus sign it would pull a robot that leans forwards by 20 degrees towards -20 degrees.

Is there really no difference? The length of the arrow gives a hint: 1.17 g in the pushed box, 1 g at rest. For the gentle braking of the meal robot the length is 1.005 g. The offset of a normal sensor is larger than that.

The braking robot: from 1 m/s to 0 within 0.5 m is a deceleration of 1 m/s². atan(1 / 9.81) = 5.8 degrees. A curve is a push, too, to the side: at 1 m/s on a circle with a radius of 1 m it is the same 1 m/s², and it lasts as long as the curve.

Repeat the demonstration with the key on a string. Hide your legs behind the desk. Let the class see only the string and decide whether you walk or stand on a slope.

This is physics, no weakness of the product. A mass on springs feels gravity and acceleration in the same way (Einstein's equivalence principle), so one measurement contains only their sum.

What helps is a second sensor that is not disturbed by pushes. It comes on the next slides.`,
  );
  await fig(s, G + 'A3_part1_slide11_topic1_acc.gif', 'The tilted box and the pushed box: in both, the mass hangs to one side', {
    key: '**How it is fooled:** each start, stop, curve and bump looks like a tilt. At rest, or straight on at constant speed, the tilt is right.',
  });

  s = D.slide(
    'Text left',
    'A gyroscope feels turning, and hardly anything else',
    [
      'A **gyroscope** measures how fast a body turns, in degrees per second. A push hardly disturbs it.',
      'Three accelerometers and three gyroscopes fit on one chip, called an **IMU** (inertial measurement unit). Phones and drones have one.',
      '**Raw data:** six curves. Here the robot is first tilted forwards by 20 degrees and later pushed.',
      'The tilt shows in both, and it **stays** in the accelerometer. The push shows clearly only in the accelerometer.',
    ],
    `WHAT AN IMU SENDS (4 min)
Cover the labels at the top of the picture and let the class say what happens in each part.

STILL: accelerometer z = 1 g, everything else about zero, with a little noise.
TILTED FORWARDS BY 20 DEGREES: the gyroscope shows a short peak while the robot is turning (almost 40 degrees per second) and returns to zero. The accelerometer changes and stays changed: x = -0.33 g and z = 0.95 g with the offset of the simulated chip (-0.34 and 0.94 without). Its tilt is atan2(0.33, 0.95) = 19 degrees: one degree wrong because of the offset. Minus, because x points forwards, and the front of the robot has gone down.
PUSHED: only the accelerometer reacts clearly. A real gyroscope feels a push a little, too. The data sheet names 0.1 degrees per second for a push of 1 g. That is as small as the noise in this picture, and our simulation leaves it out. Strong vibration, for example near the motors of a drone, can matter.

So the two sensors together can tell a push from a tilt. That is the idea of the next slides.

The curves are simulated with the noise and offset values of the Bosch BMI088 data sheet.

INSIDE a gyroscope chip a small mass vibrates. When the chip turns, the vibration is pushed sideways (Coriolis force), and this is measured.

DO IT NOW: the app phyphox shows these six curves of your own phone.`,
  );
  await fig(s, A + 'A3_part1_topic1_imu_curves.png', 'Six curves of an inertial sensor while a robot stands still, is tilted, stands still and is pushed', {
    key: 'With both kinds of sensors a computer can tell a push from a tilt.',
  });
  src(s, `Simulated with values from ${cites('bmi088_datasheet')}. See your own curves with the app phyphox: ${cites('staacks2018')}.`, 5.7, 6.65, 7.03);

  s = D.slide(
    'Text left',
    'Added up, a gyroscope slowly drifts away',
    [
      'To get the angle, the computer adds up: speed times time, again and again. Over a few seconds this is excellent.',
      'But a gyroscope never shows exactly zero when it stands still. This small constant error is called **offset**.',
      'An offset of **1 degree per second** is allowed by the data sheet of a good chip. After one minute it has grown to **60 degrees**.',
      'In the chart the shape of the orange curve is right. It wanders away from the grey one.',
    ],
    `GYROSCOPE AND DRIFT (3 min)
The chart is a simulation with the values of the Bosch BMI088, a chip for drones and robots: offset up to 1 degree per second, noise 0.014 degrees per second per root hertz, 100 measurements per second. The robot rocks by plus and minus 12 degrees.

The noise is almost invisible in the chart: random errors partly cancel (0.08 degrees after a minute), a constant error adds up (60 degrees).

Ask: "How could you repair this?" The answer that students usually find: let the robot stand still for a second, measure the offset and subtract it. Correct, and many drones do it after switching on. This is why they must not be moved in that moment. But the offset changes with temperature, so a part of the problem returns.

ADDING UP TURNS A CONSTANT ERROR INTO A GROWING ONE. The same happened to the wheels.`,
  );
  lines(s, J.imu.t, [['True tilt', J.imu.true, 'g'], ['Gyroscope, added up', J.imu.gyro, 'a']], 5.7, 1.35, 7.03, 5.15, {
    title: 'Tilt of a rocking robot in degrees',
    xt: 'Time (s)', xu: 10, xf: '0', lo: -20, hi: 80, unit: 20,
    alt: 'Line chart: the true tilt swings between minus 12 and 12 degrees, the added gyroscope values climb to about 70 degrees within 60 seconds',
  });
  src(s, `Simulated with values from ${cites('bmi088_datasheet')}.`, 5.7, 6.6, 7.03);
  D.deeper(s, 'A3.G2', 'Noise and offset');

  s = D.slide(
    'Text left',
    'Two weak sensors make one good one',
    [
      '**Accelerometer:** right on average, but each push disturbs it.',
      '**Gyroscope:** smooth and quick, but it drifts.',
      'Their mistakes are opposite. So take the quick movements from the gyroscope, and let the accelerometer pull the result back slowly.',
      'The chart shows a robot that is pushed around. Over one minute the accelerometer alone is wrong by 4.6 degrees, the mixture by 2.6 degrees, and it does not drift.',
      'Combining sensors like this is called **sensor fusion**.',
    ],
    `SENSOR FUSION, THE SMALLEST EXAMPLE (4 min)
Let the class describe the amber curve: it jumps with each push. And the green one: it follows the grey one, a little beside it.

The numbers are root mean square errors: square all errors, take the average, take the root. Large errors count more than in a simple average. Both are taken over the whole simulation of 60 seconds. The chart shows its first 20 seconds; there alone it is 4.7 and 2.7 degrees.

What remains in the green curve: about 1 degree because the gyroscope pushes away with 1 degree per second, and the rest from pushes that last about a second. If the robot first stands still, measures the offset and subtracts it, the first part is gone.

Fusion is one of the large ideas of robotics: find two sensors whose mistakes are different, and combine them. It returns in A3.2 with the laser and the ultrasonic sensor.`,
  );
  lines(s, J.imu2.t, [['Accelerometer alone', J.imu2.acc, 'p'], ['Mixture of both', J.imu2.est, 'k'], ['True tilt', J.imu2.true, 'g']], 5.7, 1.35, 7.03, 5.2, {
    title: 'Tilt in degrees, the first 20 seconds of the minute',
    xt: 'Time (s)', xu: 5, xf: '0', lo: -30, hi: 30, unit: 10,
    alt: 'Line chart: the accelerometer jumps around the true tilt, the mixture follows it closely',
  });

  s = D.slide(
    'Text top',
    'One line of code does the mixing',
    ['A hundred times per second the computer keeps **99%** of its own calculation and takes **1%** from the tilt that the accelerometer shows. This is called a **complementary filter**.'],
    `ONE STEP, WITH NUMBERS (4 min)
Read the first formula aloud: "New tilt = almost the old tilt plus what the gyroscope says, and a little bit of the accelerometer."

The step: the old tilt is 10 degrees. The gyroscope says 5 degrees per second, times a hundredth of a second gives 0.05 degrees. So 10.05. The accelerometer says 13 degrees. 0.99 x 10.05 + 0.01 x 13 = 10.08.

One per cent sounds like nothing. But it happens 100 times per second. After about one second the result has moved most of the way to the accelerometer. So quick changes come mainly from the gyroscope, slow ones mainly from the accelerometer. The change between the two is gradual: at one swing in about 6 seconds both count equally (A3.G3).

THE TILT FROM THE ACCELEROMETER is not measured directly. It is calculated from two of its numbers, with the right sign: atan2(-x, z), in degrees, as in the notes of the slide "To an accelerometer, a push looks like a tilt".

Ask: "What happens with 0.999 and 0.001?" Smoother, but ten times more error from the drift. "And with 0.9 and 0.1?" Little drift, but each push is visible.

LINK TO MACHINE LEARNING: "keep 99 per cent of the old value and add 1 per cent of the new one" is the moving average in many training programs.

A better way to choose the two weights is the Kalman filter, lecture C3.`,
  );
  D.card(s, 0.6, 2.35, 12.13, 1.2);
  D.eq(s, EQ + 'fuse', 0.8, 2.35, { fs: 24, w: 11.7, h: 1.2 });
  D.txt(s, 'One step with numbers', { x: 0.6, y: 3.75, w: 6, h: 0.35, fontSize: 18, bold: true });
  D.card(s, 0.6, 4.15, 12.13, 1.2);
  D.eq(s, EQ + 'fusenum', 0.8, 4.15, { fs: 24, w: 11.7, h: 1.2 });
  for (const [i, r] of [
    ['[[a|Gyroscope: 5 degrees per second]]', 'In a hundredth of a second (Δt) the robot turned by 0.05°.'],
    ['[[s|Tilt from the accelerometer: 13 degrees]]', 'It may be a push. So it gets a small weight.'],
    ['[[k|New tilt: 10.08 degrees]]', 'A short push hardly counts. A difference that lasts is taken over in a few seconds.'],
  ].entries())
    D.txt(s, r, { x: 0.6 + i * 4.12, y: 5.5, w: 3.89, h: 1.1, fontSize: 16, paraSpaceAfter: 3 });
  D.deeper(s, 'A3.G3', 'Two filters in one');

  s = D.slide(
    'Text left',
    'Adding up twice: why a phone loses its place in seconds',
    [
      'An accelerometer knows each push. In theory a phone can add up the pushes and find out where it is.',
      'In practice a small offset spoils it. A good chip may be wrong by **20 thousandths of g**, about 0.2 m/s².',
      'Added up once, this gives a wrong speed, and added up again a wrong place. The error grows with the **square of time**.',
      'After ten seconds the phone believes that it is in the next room, after a minute in the next street.',
    ],
    `DOUBLE INTEGRATION (3 min)
Offset 20 mg = 0.02 x 9.81 = 0.196 m/s², from the data sheet of the BMI088.
Half times 0.196 times t squared: 0.1 m after 1 s, 2.5 m after 5 s, 9.8 m after 10 s, 353 m after 60 s.

There is a second effect. If the tilt is wrong by 1 degree, a small part of gravity (0.017 g) is taken for a movement: 8.6 m after 10 s.

Students like to propose an app that measures the length of a table with the accelerometer. Let them try it.

HOW IT IS DONE: the camera finds the same points again and again, and the IMU fills the time between two pictures. Augmented reality on phones and many drones work like this. Lecture C4.

Submarines do navigate for a long time with inertial sensors. Theirs are far larger and far more expensive.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'Error', labels: ['after 1 s', 'after 2 s', 'after 5 s', 'after 10 s'], values: [0.1, 0.4, 2.5, 9.8] }], {
    x: 5.7, y: 1.35, w: 7.03, h: 3.5, barDir: 'bar', chartColors: [HX.a], barGapWidthPct: 45, ...D.chartFonts,
    catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, catAxisOrientation: 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 11,
    showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0.0" m"', dataLabelFontSize: 16, dataLabelFontBold: true, showLegend: false,
    showTitle: true, title: 'Error of the place, in metres, from an offset of 0.2 m/s²', titleFontSize: 15, titleColor: X.INK,
    altText: 'Bar chart: 0.1 m after 1 s, 0.4 m after 2 s, 2.5 m after 5 s, 9.8 m after 10 s', objectName: 'Position error',
  });
  formula(s, EQ + 'dblnum', 'Half times offset times time squared. After **one minute** it is 350 metres.', 5.7, 5.0, 7.03, 1.45, { split: 4.2, fs: 18, size: 16 });
  src(s, `Offset: ${cites('bmi088_datasheet')}. Phones use the camera, too: ${cites('leutenegger2015')}.`, 5.7, 6.6, 7.03);

  s = D.slide(
    'Text left',
    'A motor can feel, too',
    [
      'The harder a motor pushes, the more electric **current** flows. Its turning force is called **torque**.',
      'From a model of its masses and its friction the robot knows which torque the next movement should need.',
      'If the measured torque differs clearly from the expected one, larger or smaller, **something probably touches the arm**.',
      'In our simulation the alarm comes 16 thousandths of a second after the touch. The arm needs 8 more until it turns round.',
      'On a real arm such an alarm **does not protect people**. Never test it with your hand.',
    ],
    `COLLISION WITHOUT A FORCE SENSOR (4 min)
This is the arm of lecture A2: 1.2 kg, centre of mass 0.30 m from the joint. The dotted curve is the torque that the model expects (A2.4), the orange curve is what the motor really gives. As soon as the difference is larger than 1.5 newton metres, the program gives an alarm and orders the arm to go back by 9 degrees. AN ALARM IS NOT A STOP: at this moment the arm still moves into the hand and pushes with 14 newtons. The motor first has to brake it. After 8 more thousandths of a second it turns round. The largest push, 17 newtons, comes between the two, and the hand has been pushed away by 1 cm. Then the motor torque is negative for a moment: it pulls backwards.

SAFETY: an alarm that your own program calculates is no protection for people. The program can be too slow, the model can be wrong, the computer can hang. Nobody stands within reach of a real arm while such a program is tried out, and nobody tests it with a hand. Makers of arms for work next to people build such functions in and have them checked for safety (E3).

Ask: "Why not a limit of 0.1 newton metres?" Because friction is never known exactly. The arm would turn back all the time without a reason. A low limit gives false alarms, a high limit gives bruises. Each alarm in robotics has this conflict; A3.2 comes back to it.

HOW IT IS FOOLED: between motor and arm sits a gear. Its friction can be larger than the force of a light touch. Very sensitive arms have a torque sensor behind the gear.

Many robot dogs go the other way: strong motors and gears with a small ratio, so little friction. The leg feels the ground through the motor.`,
  );
  await fig(s, G + 'A3_part1_slide15_topic1_coll.gif', 'Animation: an arm meets a hand, the measured motor torque leaves the expected curve, and the arm turns round and goes back', {
    key: '**Raw data:** the current of each motor, many times per second. It is measured anyway, without an extra sensor.',
  });
  src(s, `Overview of such methods: ${cites('haddadin2017')}.`, 5.7, 6.65, 7.03);
  D.deeper(s, 'A3.G4', 'Without a sensor');

  s = D.slide(
    'Title only',
    'What tells what: the senses of its own body',
    null,
    `SUMMARY OF A3.1 (3 min)
Cover the last column and let the students fill it in.

JOINT TORQUE SENSOR: a metal part with thin spokes that bends a little. Glued strips change their electrical resistance when they are stretched (strain gauges). The sensor sits behind the gear, so the friction of the gear does not disturb it. Some arms that work next to people have one in each joint. In a mode that the maker has built in for this, one can guide them by hand. Never push a real arm with your hand to find out what its sensor or your program does (B2, part 2).

CONTACT SWITCH: one bit. The bumper of a robot vacuum cleaner is one. Cheap and simple, but it reports only after the robot has touched something.

ASK: "A robot dog stands on ice and one foot slips. Which of these sensors notices it first?" The encoders of the leg (sudden movement), the gyroscope (the body starts to tilt), the current (no resistance). In practice they are combined.`,
  );
  D.table(
    s,
    [
      ['Sensor', 'It feels', 'Good at', 'Fooled by'],
      ['**Encoder**', 'Slots or a magnet that turns', 'Angles of joints and wheels', 'Slipping wheels, play in the gear'],
      ['**Accelerometer**', 'Gravity and pushes together', 'Which way is down, on average', 'Starts, stops, curves, vibration'],
      ['**Gyroscope**', 'How fast it turns', 'Quick rotations', 'Its own offset: the angle drifts'],
      ['**Motor current**', 'Torque of the motor', 'Collisions, without extra parts', 'Friction in the gear'],
      ['**Joint torque sensor**', 'How much a metal part bends', 'Gentle contact, guiding by hand', 'Overload, temperature'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 3.2, 3.23, 3.0], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  D.txt(s, '**None of them looks at the world.** A robot with only these senses walks straight into a wall.', { x: 0.6, y: 5.75, w: 12.1, h: 0.45, fontSize: 18.5 });

  // ════════════════ A3.2
  D.section('A3.2 Sensing the world', 'A3.2');

  s = opener(
    'A3.2',
    'What is out there, and how far away?',
    ['Light, laser, sound, radio waves. Each of them brings back a different part of the world, and each of them has things that it cannot see at all.'],
    'About 90 minutes',
    `Transition slide (1 min).
The animation shows the points that a laser scanner has measured in a room, seen from all sides. The dark mark in the middle is the place of the scanner. Red is near, blue is far.

Ask: "If you could have only one sense, which one would you take?" Nearly everybody says: the eyes. Then: "In the dark? In smoke? In front of a glass door?"`,
  );
  await D.fit(s, G + 'A3_part1_slide17_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: coloured points that a laser scanner has measured in a room, seen from all sides, with the place of the scanner in the middle');

  s = D.slide(
    'Title only',
    'One room, four sensors, four different worlds',
    null,
    `ONE ROOM, FOUR SENSORS (5 min)
All four pictures were computed from the same 3D room, at the same moment. The four sensors sit on the same robot: the camera 42 cm above the floor, the laser and the ultrasonic sensor 17 cm.

CAMERA: colours, shapes, the glass wall on the right (you see its frame). Not one distance.
DEPTH CAMERA: a distance for every pixel. Red is near, blue is far, black means "I do not know".
2D LASER SCANNER: one horizontal slice through the room, 17 cm above the floor, in all directions, very precise. The table exists only as four legs. The room is seen from above here.
ULTRASONIC: one number. Something is 2.41 m away, somewhere in this cone. (It is a leg of the table. The sensor does not say so.)

QUESTIONS
"Which of the four would you take to follow a person with a red pullover?" The camera.
"To drive through a door in the dark?" The laser scanner.
"To stop before the glass wall?" The ultrasonic sensor, the only one that feels it for sure.
"Where is the glass wall in the laser scan?" It is not there. The laser sees the shelf behind it.`,
  );
  for (const [i, im] of [
    ['A3_part1_slide18_topic2_s_cam.jpg', 'Camera', 'Everything has a colour. Nothing has a distance.'],
    ['A3_part1_slide18_topic2_s_depth.jpg', 'Depth camera', 'Red is near, blue is far, black: no answer.'],
    ['A3_part1_slide18_topic2_s_lidar.png', 'Laser scanner, from above', 'A flat, precise slice, all around the robot.'],
    ['A3_part1_slide18_topic2_s_sonar.png', 'Ultrasonic, from above', 'One number for the whole cone.'],
  ].entries()) {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.28 + Math.floor(i / 2) * 2.74;
    D.card(s, x, y, 5.95, 2.62);
    D.img(s, A + im[0], x + 0.12, y + 0.12, 3.8, 2.375, im[1] + ': picture of the same room');
    D.txt(s, [`**${im[1]}**`, im[2]], { x: x + 4.07, y: y + 0.15, w: 1.78, h: 2.3, fontSize: 16, paraSpaceAfter: 6 });
  }

  s = D.slide(
    'Text left',
    'A camera sends numbers, and no names',
    [
      'For us the picture shows a cup. The computer receives a table of numbers, one for the brightness of each small square, called **pixel**. Small numbers are dark, large numbers are bright.',
      'Nothing in this table says “cup”. To find the cup is the work of software, today mostly a neural network (lecture C3).',
      'Cameras are small and cheap, and they see colours, texts and shapes. This is why so many robots have one.',
      '**What is missing:** the distance.',
    ],
    `CAMERA (3 min)
The calculation: 1280 x 720 pixels x 3 colours = 2,764,800 numbers. Times 30 pictures per second = 83 million bytes per second. One hour = 300 gigabytes. For this reason pictures are compressed before they are sent or stored.

Three points matter for robots:
1. The amount of data. It decides which cable and which computer you need (part 2, A3.4).
2. The delay. Exposure, transfer and a neural network together can take 50 to 100 milliseconds. A robot at 1 m/s has moved 5 to 10 cm meanwhile.
3. The missing distance: next slide.

Ask: "Where exactly is the edge of the cup in this table?" There is no single place, the numbers change over two or three pixels. Software can find edges more finely than one pixel.`,
  );
  await fig(s, A + 'A3_part1_slide19_topic2_pix.png', 'Two cups, and a small part of the picture enlarged as a grid of numbers', {});
  big(s, 5.7, 4.98, 2.25, '2.8', 'million numbers in one HD picture', X.INK, 1.5);
  big(s, 8.09, 4.98, 2.25, '83 MB', 'per second at 30 pictures per second', X.A, 1.5);
  big(s, 10.48, 4.98, 2.25, '0', 'distances', X.T, 1.5);

  s = D.slide(
    'Text right',
    'Which cup is bigger?',
    [
      'In the upper picture both cups have the same size. The lower picture shows them from the side: the green cup is **three times as big** and three times as far away.',
      'One camera cannot know this. Each pixel tells a **direction**. Along this direction the object may be near and small, or far and large.',
      'People know how big a cup is, and guess. Neural networks learn to guess in a similar way, and they fail on unusual things.',
      'To **measure** the distance a robot needs more: a second camera, a movement, or its own light.',
    ],
    `SCALE (3 min)
Show only the upper picture first (cover the lower half with a sheet of paper) and let the class vote.

This is similar triangles: size in the picture = f x size / distance. Three times the size and three times the distance give the same picture.

Holiday photos where somebody "holds" a tower between two fingers use this effect.

DEPTH FROM ONE PICTURE: networks such as MiDaS were trained with many different pictures and say for each pixel whether it is nearer or farther. The order is often right; metres need extra knowledge. Ask: "Would you let a robot arm grasp with such a depth?" A good topic for discussion.`,
  );
  D.img(s, A + 'A3_part1_slide20_topic2_cups_cam.jpg', 0.6, 1.35, 4.75, 2.64, 'Camera picture: two cups of the same size');
  D.img(s, A + 'A3_part1_slide20_topic2_cups_side.jpg', 0.6, 4.1, 4.42, 2.455, 'Side view: one cup is small and near, the other large and far away');
  D.txt(s, 'what the camera sees', { x: 5.5, y: 1.4, w: 2.1, h: 0.7, fontSize: 16, bold: true, color: X.T });
  D.txt(s, 'the same cups from the side', { x: 5.2, y: 4.15, w: 2.4, h: 0.7, fontSize: 16, bold: true, color: X.S });
  src(s, `Guessing depth from one picture: ${cites('ranftl2022')}.`, 0.6, 6.66, 7);

  s = D.slide(
    'Title only',
    'Three ways to ruin a picture',
    null,
    `WHAT CAN GO WRONG WITH LIGHT (3 min)
All four are the same view of the same room.

TOO DARK: little light arrives. The camera amplifies what it has, and it amplifies the noise, too.
MOVING: the shutter is open for a certain time. If the camera moves meanwhile, each point becomes a line. In dim light the shutter stays open longer, so darkness and blur come together.
GLARE: the sun or a lamp shines into the lens. A camera chip can show only a certain range between dark and bright. What is brighter becomes white, and the rest disappears.

Ask: "Which of the three can software repair afterwards?" Noise partly, blur partly, glare not at all: what was never measured cannot be calculated.

LINK TO MACHINE LEARNING: a network that was trained only on pictures like the first one will have trouble with the other three. This is one reason why robots work in the laboratory and fail outside. Training pictures are therefore darkened, blurred and overexposed on purpose (data augmentation).`,
  );
  for (const [i, im] of [
    ['ok', 'Good light', 'What the programmer had on the day of the test.'],
    ['dark', 'Too dark', 'Little light, much noise. Helps: a lamp on the robot, a longer exposure.'],
    ['blur', 'Moving', 'Each point becomes a line. Helps: more light, a shorter exposure.'],
    ['glare', 'Glare', 'White is white, nothing can be saved. Helps: look elsewhere.'],
  ].entries()) {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.28 + Math.floor(i / 2) * 2.74;
    D.card(s, x, y, 5.95, 2.62);
    D.img(s, A + `A3_part1_slide21_topic2_r_${im[0]}.jpg`, x + 0.12, y + 0.12, 3.62, 2.376, 'The same room: ' + im[1]);
    D.txt(s, im[1], { x: x + 3.92, y: y + 0.15, w: 1.9, h: 0.4, fontSize: 18, bold: true, color: i ? X.A : X.OK });
    D.txt(s, im[2], { x: x + 3.92, y: y + 0.65, w: 1.88, h: 1.85, fontSize: 16 });
  }

  s = D.slide(
    'Text left',
    'Two cameras measure distance',
    [
      '**Try it.** Hold up a finger and close one eye, then the other. The finger jumps. A near finger jumps a lot, a far tree hardly moves.',
      'A **stereo camera** has two lenses a few centimetres apart. A program looks for the same point in both pictures and measures by how many pixels it has shifted.',
      'A **large shift** means near, a **small shift** means far.',
      '**How it is fooled:** on a white wall all places look alike. The program finds no matching point, and there is no distance.',
    ],
    `STEREO, THE IDEA (4 min)
Do the finger experiment with the whole class first.

In the animation the box comes closer: at 2.20 m the shift is 38 pixels, at 0.50 m it is 168 pixels. The two cameras are 12 cm apart; the drawing shows them wider apart.

The technical word for the shift is disparity.

FINDING THE SAME POINT is the difficult part. Classical programs compare small windows along the same line of both pictures, newer ones use neural networks. White walls, glass, and repeated patterns such as fences are difficult for both.

Many depth cameras project a pattern of infrared dots, invisible for us. Then the white wall has something to find, too. This is called active stereo; the RealSense camera on a later slide works like this.`,
  );
  await fig(s, G + 'A3_part1_topic2_two_cameras.gif', 'Animation: a box moves towards two cameras, its shift between the two pictures grows', {
    key: 'The box comes from 2.2 m to 0.5 m. Its shift grows from 38 to 168 pixels.',
  });

  s = D.slide(
    'Text left',
    'From the shift to the distance: one division',
    [
      'The distance is a fixed number, divided by the shift.',
      'The fixed number belongs to the camera. For ours it is 700 pixels times 0.12 m, which gives 84.',
      'Shift 84 pixels: 84 / 84 = **1 metre**. Shift 42 pixels: 84 / 42 = **2 metres**.',
      'Look at the curve. Nearby it is steep: a few centimetres change the shift by many pixels. Far away it is flat: between 8 and 10 metres the shift changes by only two pixels.',
    ],
    `STEREO, THE FORMULA (3 min)
z is the distance, f the focal length of the lens in pixels, b the distance between the two lenses, d the shift (disparity).

Where does it come from? Similar triangles, one minute on the board: shift / f = b / z.

Why "f in pixels"? It is the focal length divided by the size of one pixel. It says how many pixels wide an object of 1 m appears at a distance of 1 m. In part 2 we measure it (camera calibration, A3.5).

VALUES: 0.5 m: 168 pixels. 1 m: 84. 2 m: 42. 4 m: 21. 8 m: 10.5. 10 m: 8.4.

Ask: "The program is wrong by one pixel. Does it matter at 1 m? At 10 m?" At 1 m about 1 cm. At 10 m more than 1 m. The next slide shows the curve.`,
  );
  {
    const xs = [];
    for (let z = 0.5; z <= 10.001; z += 0.1) xs.push(+z.toFixed(2));
    lines(s, xs, [['Shift', xs.map((z) => 84 / z), 's']], 5.7, 1.35, 7.03, 3.6, {
      title: 'Shift between the two pictures, in pixels', xt: 'Distance (m)', xu: 1, xf: '0', x0: 0, x1: 10, lo: 0, hi: 180, unit: 40,
      alt: 'Curve: the shift is 168 pixels at half a metre, 84 at one metre, 21 at four metres and 8 at ten metres',
    });
  }
  D.card(s, 5.7, 5.1, 7.03, 1.45);
  D.eq(s, EQ + 'z', 5.85, 5.1, { fs: 23, w: 1.6, h: 1.45 });
  D.txt(s, ['**z** distance, [[a|d]] shift in pixels', '**f** focal length in pixels, **b** distance between the lenses'], { x: 7.55, y: 5.1, w: 2.6, h: 1.45, fontSize: 14, valign: 'middle', paraSpaceAfter: 3 });
  D.eq(s, EQ + 'znum', 10.2, 5.1, { fs: 16, w: 2.45, h: 1.45 });

  s = D.slide(
    'Text left',
    'Far away, two cameras can only guess',
    [
      'The program never finds the matching point perfectly. Let it be wrong by a quarter of a pixel.',
      'Nearby the shift is large, and the mistake hardly matters. Far away the shift is small, and the same mistake is a large part of it. **Twice the distance, four times the error.**',
      'A laser measures a time. Its error stays almost the same.',
      'So depth cameras belong near the **hand**, for grasping within two or three metres. Lasers belong on the **wheels**.',
    ],
    `ERROR GROWS WITH THE SQUARE (3 min)
Focal length 700 pixels, 12 cm between the lenses, a mistake of 0.25 pixel: 0.3 cm at 1 m, 1.2 cm at 2 m, 4.8 cm at 4 m, 7.4 cm at 5 m, 30 cm at 10 m.
The laser line at 2 cm is the value of the Livox Mid-360 data sheet (one standard deviation at 10 m).

Ask: "What can a manufacturer do to make stereo better at a distance?" Look at the formula: lenses farther apart (then the camera is blind nearby), a stronger lens (then the field of view is smaller), better matching.

Our own eyes are about 6 cm apart. Far away they do not help us either. We use experience.

A3.G5 derives the formula of the error.`,
  );
  lines(s, J.stereo.z, [['Two cameras, 12 cm apart', J.stereo.e, 'a'], ['Laser scanner (its value for 10 m)', J.stereo.l, 's']], 5.7, 1.35, 7.03, 5.1, {
    title: 'Error of the distance in centimetres', xt: 'Distance to the object (m)', xu: 1, xf: '0', x0: 0, x1: 10, lo: 0, hi: 30, unit: 5,
    alt: 'Line chart: the error of the two cameras grows from almost nothing to 30 cm at 10 m, the laser stays at 2 cm',
  });
  src(s, `Our calculation, mistake of 0.25 pixel. Laser: standard deviation of 2 cm at 10 m, ${cites('livox_mid360')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'A3.G5', 'Where the square is from');

  s = D.slide(
    'Text left',
    'What a depth camera sends: a picture with holes',
    [
      '**Raw data:** a picture in which each pixel is a distance.',
      '**1** Beside the box lies a shadow. The second lens cannot see this part.',
      '**2** The wall is too far away for this camera.',
      '**3** The glass is missing. The camera reports the shelf **behind** it, 0.9 m too far away.',
      'With black pixels the robot knows that it knows nothing. Number 3 is dangerous: a wrong distance that looks right.',
    ],
    `RAW DATA OF A DEPTH CAMERA (3 min)
The picture was computed from our 3D room with the model of a depth camera: two lenses, a largest distance, and glass that lets light pass.

The pane stands 3.5 m away, the shelf behind it 4.4 m.

Ask: "What does your program do with a black pixel?" Many programs store it as the number 0. If the next program looks for the smallest distance, it finds an obstacle at 0 m, in the middle of the camera. Or it treats black as "very far", and the robot drives on. Decide on purpose, and write it down.

Glass, mirrors, shiny metal and black surfaces are difficult for all depth cameras. Grasping transparent objects is a research field of its own.

A3.G5 compares four ways to build a depth camera.`,
  );
  await fig(s, A + 'A3_part1_topic2_depth_holes.png', 'A camera picture and the depth picture of the same room with three numbered problems: a shadow beside a box, a wall too far away, and a shelf seen through glass', {
    key: 'Red is near, blue is far, black is no answer.',
  });
  src(s, `Transparent objects and depth cameras: ${cites('sajjan2020')}. How such a camera works: ${cites('keselman2017')}.`, 5.7, 6.65, 7.03);
  D.deeper(s, 'A3.G5', 'Four kinds of cameras');

  s = D.slide(
    'Text left',
    'A laser scanner is a stopwatch for light',
    [
      'A laser sends a very short flash. It hits something, a little light comes back, and a stopwatch measures the time.',
      'Light is quick: 3 metres there and back take 20 **billionths** of a second.',
      'Then the beam turns a little, and the next flash follows. After one turn the robot has a map of the walls around it.',
      'It brings its own light, so darkness does not matter. The method is called **LiDAR**, light detection and ranging.',
    ],
    `LIDAR (4 min)
Calculate together: distance = c x t / 2, with c the speed of light, 300,000 km per second. With t = 20 nanoseconds: 3 x 10^8 x 20 x 10^-9 / 2 = 3.0 m. Why divide by two? There and back.
One centimetre: 67 picoseconds. The stopwatch must be extremely good.

In the scan on the right: the straight lines are walls. The small groups of points are legs of furniture and a plant. Ask: "Where is the glass wall?" It is missing. "And where is the table?" Four points.

Other lasers measure in other ways, for example with the angle under which the spot appears, or with the phase of the light (A3.G5).`,
  );
  await fig(s, G + 'A3_part1_slide25_topic2_tof.gif', 'Animation: a light pulse travels to a wall and back while a stopwatch counts nanoseconds; a turning beam draws a map', {});
  D.card(s, 5.7, 5.1, 7.03, 1.45);
  D.eq(s, EQ + 'tof', 5.9, 5.1, { fs: 22, w: 2.9, h: 1.45 });
  D.txt(s, ['**c** is the speed of light, [[a|t]] the measured time.', '1 metre there and back takes 6.7 billionths of a second.'], { x: 9.0, y: 5.1, w: 3.55, h: 1.45, fontSize: 15.5, valign: 'middle', paraSpaceAfter: 4 });

  s = D.slide(
    'Text left',
    'What a laser scanner sends: a list of distances',
    [
      '**Raw data:** a list. For each angle one distance, 360 numbers per turn for a small scanner.',
      'There are no walls and no doors in this list. To find them is again the work of a program.',
      'Angle and distance together give a point on the floor. All points together are called a **scan**.',
      'Between two beams there is a gap. With one beam per degree it is 9 cm wide at a distance of 5 m. A thin pole can hide in it.',
    ],
    `RAW DATA OF A LASER SCANNER (3 min)
Let the animation run once and follow the list on the right: angle 0, 1, 2 and so on, with the measured distance.

From the list to points: x = distance x cos(angle), y = distance x sin(angle). Sine and cosine were in A2.1.

THE GAP: one degree is 0.0175 radians, times 5 m gives 8.7 cm.

In the exercise the students see the same effect in time: a cart that drives fast moves so far between two measurements that a pole of 12 mm can fall through. It is then luck whether the laser hits it.

In this room every beam brought an answer. Often a list also has entries without one: nothing came back. As with the depth camera, somebody has to decide what they mean. In ROS 2 such an entry is written as "infinite".`,
  );
  await fig(s, G + 'A3_part1_topic2_laser_list.gif', 'Animation: a beam turns in a room, 360 distances appear as points and as a list of angles and distances', {
    key: 'One turn, 360 angles, 360 distances. This list is **everything** that the scanner knows about the room.',
  });

  s = D.slide(
    'Text right',
    'A flat laser sees a flat world',
    [
      'Many scanners measure in **one horizontal plane**. On this robot it lies 17 cm above the floor.',
      'It sees the legs of the table and misses the table top. A robot taller than the table drives into it.',
      'It also misses everything lower than the plane: a doorstep, a cable, a sleeping cat.',
      'A **3D scanner** has many planes. It costs more and sends far more data.',
      '**Ask:** what does the sensor see at the height where my robot can hit something?',
    ],
    `2D AND 3D (3 min)
The picture is computed: the red lines are the rays of a 2D scanner on the TurtleBot3 model, one every 0.9 degrees.

Find together: the four legs of the table, the legs of the chairs, the box, the pot of the plant. Then: what does the robot not know? The table top, the upper box, the leaves of the plant.

Robot vacuum cleaners with a laser tower have a bumper in addition, because the cross bars of some chairs are lower than the tower.

Discussion: "The meal robot is 1.40 m tall. Where do you put the 2D scanner?" There is no good height for everything. It needs a second sensor, for example a depth camera that looks down.`,
  );
  D.img(s, A + 'A3_part1_slide26_topic2_slice.jpg', 0.6, 1.35, 7.03, 4.31, 'A small robot in a room, the rays of its laser scanner form a flat fan that hits only the legs of the furniture');
  D.card(s, 0.6, 5.75, 7.03, 0.8);
  D.txt(s, 'Orange dots: all that the robot knows about this room.', { x: 0.85, y: 5.75, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Glass, black cloth and edges fool a laser',
    [
      '**Glass:** the light passes through. The scanner reports the wall behind the door.',
      '**Black cloth:** it swallows the light. Too little comes back, and the scanner has no answer.',
      '**Edges:** the light spot is some millimetres wide. It can hit a box **and** the wall behind it. Then the scanner reports a point in between, in the air.',
      'Direct **sunlight** disturbs some scanners as well. The data sheet names the limit.',
    ],
    `TYPICAL MISTAKES OF A LASER (4 min)
GLASS: at most angles the light passes through the pane or is reflected to another place. Only when the beam hits the pane at a right angle does the scanner see it. A robot that drives along a glass front sees single points where the beam stands at a right angle.

BLACK CLOTH: the Mid-360 data sheet gives a range of 40 m on a surface that reflects 10 per cent of the light and 70 m on one that reflects 80 per cent. Black velvet reflects much less than 10 per cent.

EDGES: the wrong points in the air are called mixed pixels. A map program can take them for a small obstacle in a doorway, and the robot does not want to pass.

SUN: the data sheet of the LDS-02 (scanner of the TurtleBot3) names 25,000 lux as the limit. Direct sunlight has around 100,000 lux.

A3.G6 explains echo strength, beam width, and how one writes these mistakes as a formula.`,
  );
  await fig(s, A + 'A3_part1_topic2_laser_fooled.png', 'Three drawings: a beam passes through glass and is returned by the wall behind; a beam is swallowed by black cloth; a wide beam hits a box and the wall and the reported point lies between them', {
    key: 'In each case the stopwatch works well. The **assumption** “the light came straight back from the first object” is wrong.',
  });
  src(s, `Glass: ${cites('foster2013')}. Edges: ${cites('tuley2005')}. Sunlight: ${cites('lds02_manual')}.`, 5.7, 6.65, 7.03);
  D.deeper(s, 'A3.G6', 'Echoes and edges');

  s = D.slide(
    'Text left',
    'Ultrasonic: send a sound, wait for the echo',
    [
      'Bats do it, and many cars do it when they park. The sensor sends a short sound, too high for our ears, and waits for the echo.',
      'Sound is almost a million times slower than light. So a simple stopwatch is enough, and the sensor is cheap.',
      '**It sees glass**, because glass sends sound back. Colour and darkness do not matter.',
      '**How it is fooled:** a turned wall sends the echo elsewhere, and a curtain swallows it. In both cases the program often says “the way is free”.',
    ],
    `ULTRASONIC (4 min)
The three boxes: straight wall, turned wall, curtain. The second and the third give the same result: no echo. And many programs translate "no echo" into "largest distance", which means "the way is free". Ask: "What should it say instead?" "I do not know."

Speed of light divided by speed of sound: about 870,000.

THE HC-SR04, a common hobby sensor: 40 kHz, eight waves, 2 to 400 cm, 15 degrees, at least 60 ms between two measurements. So 16 measurements per second at best, because one has to wait until the old echo has died away.

The rule of thumb of its data sheet: microseconds divided by 58 = centimetres. Check: 2 x 1 cm / 0.0343 cm per microsecond = 58.3.

The speed of sound changes with temperature: 331 m/s at 0 degrees Celsius, 349 m/s at 30 degrees. That is 5 per cent if the program does not correct it.

In the exercise the students find the angle at which a board disappears.`,
  );
  await fig(s, G + 'A3_part1_slide28_topic2_sonar.gif', 'Animation: a sound wave returns from a straight wall, is lost at a turned wall, and disappears in a curtain', {});
  formula(s, EQ + 'son', 'A wall 1 m away: the echo returns after 5.8 thousandths of a second. **343 m/s** is the speed of sound.', 5.7, 5.05, 7.03, 1.5, { split: 3.5, fs: 18, size: 16 });

  s = D.slide(
    'Text left',
    'What an ultrasonic sensor hears',
    [
      '**Raw data:** a loudness that rises and falls. At first the sensor hears its own sound. This part (grey) is not counted.',
      'Then a circuit compares the loudness with a fixed level, the **threshold**. The first moment above it counts as the echo. The whole curve becomes **one time**.',
      'From a curtain only a weak echo returns, from a turned wall almost none. Both stay below the threshold, and the sensor reports nothing.',
      'The sound spreads in a **cone**. The sensor knows how far, but not where in the cone.',
    ],
    `THE ECHO AS A CURVE (3 min)
Top curve: a wall 1 m away. The echo begins after 5.83 milliseconds and is well above the dotted line. It needs a moment to rise, so the circuit notices it after 5.9 milliseconds and reports 1.01 m. Such small constant errors are removed by calibration (part 2, A3.5).
Middle: the echo is there, but too weak. Bottom: almost nothing comes back.

Ask: "Why not lower the threshold?" Then noise, the sound of the sensor itself and echoes from the floor would also count. The robot would stop for nothing. This is the same conflict as with the motor that feels a hand: a low limit gives false alarms, a high limit misses things. A3.G8 draws it as a curve.

THE CONE: 15 degrees at 2 m is about half a metre wide.

THE BLIND ZONE: as long as the sensor hears its own sound, it cannot hear an echo. Eight waves at 40 kHz last 0.2 ms, plus the time in which the membrane swings on. That is why very near objects (below 2 cm for this sensor) are not seen. In our picture the first 1.2 milliseconds are not counted, so this drawn sensor is blind for the first 20 cm.

The curves are computed by us.`,
  );
  await fig(s, A + 'A3_part1_topic2_echo_curves.png', 'Loudness over time for three walls: a strong echo from a straight wall after 5.8 milliseconds, weak echoes from a curtain and from a turned wall below the threshold', {
    key: 'Only the first echo is loud enough. It crosses the level after 5.9\u00a0ms: the sensor reports 1.01\u00a0m.',
  });
  src(s, `Values of a typical small sensor: ${cites('hcsr04_datasheet')}. Curves: our calculation.`, 5.7, 6.65, 7.03);

  s = D.slide(
    'Text left',
    'Radar measures how fast something approaches',
    [
      'Radar sends radio waves. The time until the echo returns gives the distance, as with the laser.',
      'If the object comes closer, the waves of the echo are **pushed together**, like the siren of an approaching ambulance. This **Doppler effect** gives the speed at once.',
      'It is only the speed **towards** the radar or away from it. When somebody walks past, it is zero only at the nearest point.',
      'The waves are about 4 mm long. They pass through fog, dust and plastic.',
    ],
    `RADAR (3 min)
In the animation the effect is exaggerated very strongly. Numbers for a car radar at 77 GHz (77 billion waves per second): the wave is 3.9 mm long. An object that approaches with 10 m/s changes the 77 GHz by 5.1 kHz, less than a tenth of a millionth. Electronics can measure that easily.

WALKING PAST: a person walks at 1 m/s along a straight line that passes the radar at a distance of 3 m. At the nearest point the distance does not change: 0 m/s. After 1 second the radar reports 0.32 m/s, after 4 seconds 0.8 m/s. The speed towards the radar is zero only while the person moves at a right angle to the line of sight.

Camera and laser can calculate a speed, too, from two positions. They need time for it, and the result is noisy.

WHY THROUGH FOG? A drop of fog is far smaller than a wave of 4 mm, and the wave hardly notices it. Light has waves of half a thousandth of a millimetre and is scattered.

WHERE IT IS USED: cars, machines in dusty places, height sensors of drones.

HOW IT IS FOOLED: metal reflects very well, so guard rails and tunnels produce objects that do not exist, and the wave can arrive by way of a wall.`,
  );
  await fig(s, G + 'A3_part1_slide27_topic2_dop.gif', 'Animation: the echo from a standing object keeps its rhythm, the echo from an approaching object is compressed', {
    cap: 'Drawn much too strong. In reality the change is less than a millionth.',
    key: 'Coming closer: **more waves per second** in the echo. Moving away: fewer.',
  });
  src(s, `Radar in cars: ${cites('patole2017')}.`, 5.7, 6.65, 7.03);

  s = D.slide(
    'Text left',
    'What a radar sends: a map of distance and speed',
    [
      '**Raw data**, after a first calculation: bright spots. To the right: the distance. Up or down: the speed.',
      'The person comes closer, the trolley moves away. Post and wall stand still, on the middle line.',
      'So a radar finds **things that move** at once, even among many things that stand still.',
      'It does not say which spot is the person. It has no colours, no shapes, and only a rough direction.',
    ],
    `RAW DATA OF A RADAR (3 min)
This is called a range-Doppler map. We computed it for a radar at 77 GHz with a sweep of 1 GHz.

Read it with the class: person 6.0 m, trolley 4.2 m, post 3.0 m, wall 9.0 m. The person has a strong spot for the body and two weaker ones for the swinging arms and legs. Programs recognise walking people by this pattern. The map has one value every 15 cm and every 0.063 m/s. Each spot is wider than this step: about 22 cm and 0.09 m/s at half of its power, because the calculation fades every measurement in and out (Hann window), which keeps false spots beside the strong ones small. Two things melt into one spot only if they are nearly equal in both. Body and arms of the person are 10 cm apart, and still the map separates them by their speeds.

Ask: "The meal robot itself drives at 1 m/s. What happens to the post and the wall?" Things straight ahead come closer with 1 m/s, things at the side more slowly (1 m/s times the cosine of the direction). A radar on a robot must know its own speed, or find it from the many things that stand still.

A3.G7 explains how one gets this picture from a wave whose frequency rises.`,
  );
  await fig(s, A + 'A3_part1_topic2_radar_map.png', 'Map with distance to the right and speed upwards: spots for a person who approaches, a trolley that moves away, and a post and a wall that stand still', {
    key: 'The person makes three spots, because arms and legs swing back and forth.',
  });
  D.deeper(s, 'A3.G7', 'From a ramp to the map');

  // the matrix, first empty, then with the answers
  const matrix = (s, show) => {
    const rowsM = [
        ['Glass door', 'y', 'r', 'r', 'y', 'g'],
        ['Black sofa', 'y', 'y', 'y', 'y', 'y'],
        ['Thin pole, cable', 'y', 'y', 'y', 'y', 'y'],
        ['Smooth wall, turned away', 'y', 'g', 'g', 'y', 'r'],
        ['Darkness', 'r', 'g', 'g', 'g', 'g'],
        ['Direct sun', 'y', 'y', 'y', 'g', 'g'],
        ['Thick dust or fog', 'r', 'r', 'r', 'g', 'y'],
      ],
      cols = ['Camera', 'Depth camera*', 'Laser', 'Radar', 'Ultrasonic'],
      cl = { g: [X.OK, '✓  works'], y: [X.P, '~  depends'], r: [X.A, '✗  fails'] };
    const x0 = 3.55, cw = 1.836, y0 = 1.3, rh = 0.62;
    cols.forEach((c, j) => D.txt(s, c, { x: x0 + j * cw, y: y0, w: cw - 0.1, h: 0.42, fontSize: 16, bold: true, align: 'center', valign: 'middle' }));
    rowsM.forEach((r, i) => {
      const y = y0 + 0.47 + i * rh;
      D.txt(s, r[0], { x: 0.6, y, w: 2.9, h: rh - 0.08, fontSize: 16.5, bold: true, valign: 'middle' });
      r.slice(1).forEach((v, j) =>
        s.addText(show ? cl[v][1] : '?', {
          shape: S.roundRect, rectRadius: 0.06, x: x0 + j * cw, y, w: cw - 0.1, h: rh - 0.08,
          fill: { color: show ? cl[v][0] : 'EDF1F4' }, color: !show ? X.G : v === 'y' ? X.INK : X.W, fontSize: 15, bold: true, align: 'center', valign: 'middle', margin: 0,
          objectName: r[0] + ', ' + cols[j],
        }),
      );
    });
  };

  s = D.slide(
    'Title only',
    'Predict: which sensor notices what?',
    null,
    `FILL IN THE TABLE (5 min)
THE STAR: the depth camera of this table projects its own dots or its own light. Two ordinary cameras without a lamp would fail in the dark and at a white wall (A3.G5).

Two minutes in pairs, on paper. The question for each field: does the sensor notice that something is there?

Hints if a pair gets stuck: What does the sensor send? Does it come back? Does it bring its own light?

Do not show the next slide before each pair has at least the rows for the glass door and for darkness.`,
  );
  matrix(s, false);
  D.txt(s, 'Copy the table. Write **works**, **depends** or **fails** into each field. *A depth camera that brings its own light.', { x: 0.6, y: 6.3, w: 12.1, h: 0.42, fontSize: 18 });

  s = D.slide(
    'Title only',
    'What each of them misses',
    null,
    `THE ANSWERS (5 min)
Take the fields where most pairs were wrong.

GLASS: light passes through or is reflected elsewhere. A camera sometimes sees the frame or a reflection. Sound comes back well.
BLACK SOFA: it swallows light, and soft cloth swallows sound. Each sensor "depends". What is left is a bumper. It reports the sofa only when the robot touches it, which is good enough for a slow and light vacuum cleaner.
THIN POLE, CABLE: may fall between two beams or two pixels. Radar likes metal, but a cable is a weak echo.
SMOOTH WALL, TURNED AWAY: two ordinary cameras need a pattern; depth cameras with their own dots or their own light manage. Smooth surfaces act like mirrors for sound and partly for radar.
SUN: washes out the infrared light of depth cameras and of simple lasers. A depth camera with two lenses can use the sunlight itself. A camera has glare only if it looks towards the sun.
DUST AND FOG: light is scattered. The laser measures the dust cloud.

These are tendencies, judged by us from the physics and from the sources on the last slides. Devices differ. Test the case that matters to you.`,
  );
  matrix(s, true);
  D.txt(s, '**Each column has a weak field.** So one sensor is seldom enough. These are tendencies: test your case. *With its own light.', { x: 0.6, y: 6.3, w: 12.1, h: 0.42, fontSize: 17.5 });

  s = D.slide(
    'Title only',
    'Four real devices, side by side',
    null,
    `NUMBERS FROM DATA SHEETS (3 min)
The values come from the manufacturers, checked in December 2026. They hold under good conditions. How to read such a sheet critically is a topic of part 2 (A3.9).

HC-SR04: the hobby sensor from many beginner kits.
LDS-02: a small scanner of the TurtleBot3. Its successor LDS-03 reaches 12 m.
RealSense D435i: a depth camera with two lenses and a projector, common in papers on grasping. It also contains an IMU.
Livox Mid-360: a 3D laser scanner for robot dogs and other mobile robots.

"GOOD UP TO" does not mean the same in each row. For the RealSense it is the end of the recommended range (0.3 to 3 m); it still sees something farther away. For the others it is the largest distance.

THE NEAR END: HC-SR04 from 2 cm, LDS-02 from 16 cm, RealSense from about 28 cm (at its largest picture), Mid-360 from 10 cm.
THE ERROR, as the makers give it: LDS-02 ±10 mm from 16 to 30 cm, ±3 per cent from there to 6 m, ±5 per cent up to 8 m. RealSense below 2 per cent at 2 m. Mid-360: a spread of at most 2 cm at 10 m. This is one standard deviation (A0) and no largest error, measured at 25 °C on a surface that reflects 80 per cent of the light. So these numbers cannot simply be compared.

The last column: 16 per second is one distance every 60 ms. The depth camera: our calculation, 1280 x 720 pixels x 30 pictures per second = 28 million.

Ask: "Which one would you put on a robot vacuum cleaner? On a robot that sorts parcels? On a lawn mower?" There is no single right answer. The reasons count.`,
  );
  D.table(
    s,
    [
      ['Device', 'Good up to', 'It sees', 'Distances per second'],
      ['**HC-SR04**, ultrasonic', '4 m', 'one cone, 15° wide', 'about 16'],
      ['**LDS-02**, laser scanner', '8 m', 'a flat slice, all around', '2,300'],
      ['**RealSense D435i**, depth camera', '3 m', 'a picture, 87° × 58°', '28 million'],
      ['**Livox Mid-360**, 3D laser scanner', '40 m on dark surfaces', 'all around, 59° high', '200,000'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 2.9, 2.83, 2.2], fs: 18, rowH: [0.5, 0.75, 0.75, 0.75, 0.75] },
  );
  D.txt(s, 'The depth camera sends the most data and reaches the least far. **The largest number does not decide.** Ask which device sees what can hurt //your// robot.', { x: 0.6, y: 5.25, w: 12.1, h: 0.85, fontSize: 18.5 });
  src(s, `${cites('hcsr04_datasheet', 'lds02_manual', 'realsense_d435i', 'livox_mid360')}. Values of the manufacturers, December 2026.`);

  s = D.slide(
    'Title only',
    'Two sensors help if they fail differently',
    null,
    `PARTNERS (4 min)
Read the picture row by row. The laser misses the glass door and the black curtain. The ultrasonic sensor misses the curtain (soft) and the turned wall. The third row: the program orders a stop as soon as one of the two reports something.

Ask: "Why not two lasers?" Both miss the glass, for the same reason. Two devices of the same kind protect against a broken device. Two different kinds protect against a difficult situation.

The black curtain stays dangerous for both. This is worth a discussion: no pair is perfect. A bumper is the third partner. But it reports a touch, so it comes too late to avoid one. The meal robot of the next slides drives at 1 m/s and needs another half a metre until it stands.

SAFETY: these rules help a robot to get along. They do not protect people. For that one needs devices that are made and checked for safety, for example a safety laser scanner that switches the drive off by itself (E3).

In the exercise of this week the students search for a rule that is right for seven objects. Do not tell them the answer.`,
  );
  {
    const cols = ['Wooden box', 'Glass door', 'Smooth wall, turned', 'Black curtain'],
      rw = [
        ['Laser', X.S, [1, 0, 1, 0]],
        ['Ultrasonic', X.T, [1, 1, 0, 0]],
        ['Stop if one of them reports', X.INK, [1, 1, 1, 0]],
      ],
      x0 = 4.2, cw = 2.13;
    cols.forEach((c, j) => D.txt(s, c, { x: x0 + j * cw, y: 1.35, w: cw - 0.15, h: 0.6, fontSize: 17, bold: true, align: 'center', valign: 'middle' }));
    rw.forEach((r, i) => {
      const y = 2.05 + i * 0.95 + (i === 2 ? 0.15 : 0);
      D.txt(s, r[0], { x: 0.6, y, w: 3.5, h: 0.8, fontSize: 18, bold: true, color: r[1], valign: 'middle' });
      r[2].forEach((v, j) =>
        s.addText(v ? (i < 2 ? '✓  sees it' : '✓  stops') : i < 2 ? '✗  misses it' : '✗  drives on', {
          shape: S.roundRect, rectRadius: 0.06, x: x0 + j * cw, y, w: cw - 0.15, h: 0.8, fill: { color: v ? X.OK : X.A }, color: X.W, fontSize: 16, bold: true, align: 'center', valign: 'middle', margin: 0,
          objectName: r[0] + ', ' + cols[j],
        }),
      );
    });
  }
  D.card(s, 0.6, 5.15, 5.95, 1.4);
  D.txt(s, ['**Two of the same kind**', 'help when one device breaks. Both miss the glass door for the same reason.'], { x: 0.85, y: 5.15, w: 5.5, h: 1.4, fontSize: 17, valign: 'middle', paraSpaceAfter: 3 });
  D.card(s, 6.78, 5.15, 5.95, 1.4);
  D.txt(s, ['**Two different kinds**', 'help in a difficult situation. For the black curtain it needs a third one: a bumper, which reports only the touch.'], { x: 7.03, y: 5.15, w: 5.5, h: 1.4, fontSize: 17, valign: 'middle', paraSpaceAfter: 3 });

  s = D.slide(
    'Title only',
    '“Or” misses less, “and” gives fewer false alarms',
    null,
    `OR AND AND (4 min)
Two yes-or-no answers can be combined in two simple ways.

OR: stop if one of them sees something. Nothing gets lost easily, but each false alarm of each sensor stops the robot.
AND: stop only if both see something. False alarms become rare, but one blind sensor is enough for a crash.

Let the students fill in the last two columns: cover them first.

Ask: "Which rule for the brake of the meal robot?" Or. (This is about chairs and doors. The protection of people never hangs on such a rule in your program: E3.) "Which rule for the arm that throws away faulty parts?" There a false alarm costs a good part, so perhaps "and". The task decides.

LINK TO MACHINE LEARNING: how many real objects are found is called recall. How many alarms are right is called precision. "Or" raises the first. "And" usually raises the second, because false alarms rarely come from both sensors at once.

If the sensors deliver probabilities instead of yes and no, one can do better than both rules: A3.G8, and lectures C3 and C4.`,
  );
  D.table(
    s,
    [
      ['Situation', 'Laser / ultrasonic', '“Or”: one is enough', '“And”: both must see it'],
      ['**Wooden box**', 'yes / yes', '[[k|stops]]', '[[k|stops]]'],
      ['**Glass door**', 'no / yes', '[[k|stops]]', '[[a|crash]]'],
      ['**Smooth wall, turned**', 'yes / no', '[[k|stops]]', '[[a|crash]]'],
      ['**Free way, but a false echo**', 'no / yes', '[[a|stops for nothing]]', '[[k|drives on]]'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.7, 2.63, 2.8, 3.0], fs: 18, rowH: [0.5, 0.7, 0.7, 0.7, 0.7] },
  );
  D.card(s, 0.6, 4.95, 5.95, 1.55);
  D.txt(s, ['**“Or” for a brake.** A stop for nothing costs a few seconds. A crash costs more.'], { x: 0.85, y: 4.95, w: 5.5, h: 1.55, fontSize: 18, valign: 'middle' });
  D.card(s, 6.78, 4.95, 5.95, 1.55);
  D.txt(s, ['**“And” when an alarm is expensive,** for example before a good part is thrown away.'], { x: 7.03, y: 4.95, w: 5.5, h: 1.55, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'A3.G8', 'Better than or / and');

  s = D.slide(
    'Text top',
    'Choosing sensors: five questions, in this order',
    ['Start with the task and leave the catalogue closed. After the third question most devices are already out.'],
    `CHOOSING (3 min)
Go through the questions once without an example. The next slide answers them for the meal robot.

The fifth question is often forgotten. A sensor whose failures you know is worth more than a better one that surprises you.

Question 2 contains the speed: a drone that flies towards a wall at 10 m/s needs a new answer many times per second, and a longer view.`,
  );
  [
    ['What must the robot know?', 'A free way? A distance? A name? A speed?', X.INK],
    ['How far, how fine, how often?', 'The speed and the braking distance give the numbers.', X.T],
    ['What does the place look like?', 'Glass, sun, dust, darkness, people, rain.', X.S],
    ['What can the robot carry?', 'Weight, battery, computer, cables, money.', X.G],
    ['How does it fail, and who notices?', 'Choose a partner that fails differently.', X.A],
  ].forEach((r, i) => {
    const y = 2.05 + i * 0.93;
    D.card(s, 0.6, y, 12.13, 0.8);
    D.dot(s, 0.82, y + 0.12, 0.56, r[2], String(i + 1), { fs: 19 });
    D.txt(s, r[0], { x: 1.65, y, w: 4.8, h: 0.8, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 6.5, y, w: 6.0, h: 0.8, fontSize: 18, valign: 'middle' });
  });

  s = D.slide(
    'Title only',
    'The meal robot answers the five questions',
    null,
    `THE EXAMPLE (4 min)
2. HOW FAR? At 1 m/s the robot needs time to react: say 0.2 seconds, in which it drives 0.2 m. Then it brakes with 1 m/s²: one second and another 0.5 m. Together 0.7 m and 1.2 seconds.
In these 1.2 seconds a person who walks towards it at 1.5 m/s comes 1.8 m closer. Together 2.5 m. We choose 3 m, so that a little reserve is left.
This is an exercise with simple assumptions. For a real product the safety standards say how one has to calculate (E3).

3. THE PLACE: glass doors in many corridors, a shiny floor, day and night, people in dark clothes, beds with thin legs.

5. HOW DOES IT FAIL? The laser misses glass, so ultrasonic. The wheels of a bed lie below the plane of the laser, so a depth camera that looks down. If all of them miss something, a bumper reports the touch. It does not avoid it: at 1 m/s and with this brake the robot still drives half a metre after the touch, plus the time to react. So it must be slow where the other sensors see badly, or its soft edge must be as deep as this way.

PEOPLE: this choice of sensors is for finding the way. On a real robot in a corridor with people, a checked safety device must be able to stop it without your program (E3).

Ask: "What changes if the robot drives twice as fast?" The braking distance grows four times: 2 m instead of 0.5 m, plus 0.4 m for the reaction. It needs 2.2 seconds, and the person comes 3.3 m closer. Together 5.7 m instead of 2.5 m.`,
  );
  D.table(
    s,
    [
      ['Question', 'Answer for the hospital corridor'],
      ['**1  What must it know?**', 'Is the way in front of me free?'],
      ['**2  How far, how often?**', 'It stops in 0.7 m (1.2 s). A person comes 1.8 m closer meanwhile. We choose 3\u00a0m ahead, 10 times per second'],
      ['**3  What does the place look like?**', 'Glass doors, shiny floor, day and night, dark clothes'],
      ['**4  What can it carry?**', 'One shift with one battery, a medium computer'],
      ['**5  How does it fail?**', 'The laser misses glass. The wheels of beds lie below its plane'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 8.13], fs: 17.5, rowH: [0.48, 0.6, 0.75, 0.6, 0.6, 0.6] },
  );
  D.card(s, 0.6, 5.3, 12.13, 1.2, { fill: X.DK });
  D.txt(s, '**Our choice:** a flat laser for the corridor, ultrasonic for the glass, a depth camera that looks down for low things, and a bumper that reports a touch. **People** need devices that are made and checked for safety (E3).', { x: 0.9, y: 5.3, w: 11.55, h: 1.2, fontSize: 19, color: X.W, valign: 'middle' });

  s = D.slide(
    'Text top',
    'You decide: five robots in trouble',
    ['Two minutes in pairs. Which sensor fails, why, and what would you add? The next slide has our answers.'],
    `CASES FOR DISCUSSION (6 min)
Give two minutes, then collect. Accept each answer with a good reason, and compare with the next slide.

All five have the same form: the sensor measures something correctly, but not the thing we wanted.`,
  );
  for (const [i, r] of [
    ['The vacuum cleaner', 'It runs into the black sofa again and again. The white one is no problem.', md.MdCleaningServices],
    ['The delivery robot', 'It drives at full speed towards the glass door of the office.', md.MdLocalShipping],
    ['The drone', 'Over the lake it slowly drifts away, although there is no wind.', tb.TbDrone],
    ['The robot arm', 'It grasps cardboard boxes well and clear plastic bottles never.', md.MdPrecisionManufacturing],
    ['The tractor', 'It stops every few minutes in an empty field, always on dry days.', md.MdAgriculture],
  ].entries()) {
    const x = 0.6 + (i % 3) * 4.12,
      y = 1.95 + Math.floor(i / 3) * 2.35;
    D.card(s, x, y, 3.89, 2.15);
    D.dot(s, x + 0.2, y + 0.2, 0.62, [X.S, X.T, X.A, X.INK, X.OK][i], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: x + 1.0, y: y + 0.2, w: 2.2, h: 0.62, fontSize: 18, bold: true, valign: 'middle' });
    await D.icon(s, r[2], x + 3.25, y + 0.27, 0.45, HX.g, r[0]);
    D.txt(s, r[1], { x: x + 0.22, y: y + 0.97, w: 3.5, h: 1.1, fontSize: 16.5 });
  }
  D.card(s, 8.84, 4.3, 3.89, 2.15, { fill: X.DK });
  D.txt(s, ['**For each robot:**', '- Which sensor fails?', '- What was assumed?', '- What would you add?'], { x: 9.06, y: 4.3, w: 3.5, h: 2.15, fontSize: 17, color: X.W, valign: 'middle', paraSpaceAfter: 5 });

  s = D.slide(
    'Title only',
    'Five robots in trouble: our answers',
    null,
    `ANSWERS (3 min)
1. Black cloth reflects little infrared light. The laser or the depth camera gets no answer, and the program calls it "free". Ultrasonic is not ideal for soft cloth. A bumper reports the touch, and a light, slow vacuum cleaner may touch a sofa.
2. The laser looks through the door. A cheap help: a strip of foil on the door at the height of the laser. Or the door is marked in the map.
3. Many drones hold their place with a camera that looks down. Over water the pattern moves with the waves, and the drone follows it. Outdoors satellites give the place.
4. The depth camera sees the table through the bottle. An ordinary camera with a trained network can find the bottle, light from behind helps, and fingers that feel close until they touch.
5. Laser and camera take the dust for a wall. Radar passes through the dust.

Other answers are possible. The important part is the second column: which assumption was wrong.`,
  );
  D.table(
    s,
    [
      ['Robot', 'It assumed', 'What really happened', 'We would add'],
      ['**1  Vacuum cleaner**', 'No light comes back: nothing is there', 'The black cloth swallowed the light', 'A bumper'],
      ['**2  Delivery robot**', 'The light came from the first object', 'It passed through the glass door', 'Ultrasonic, or a strip of foil on the door'],
      ['**3  Drone**', 'The ground stands still', 'The waves moved', 'Satellites'],
      ['**4  Robot arm**', 'The distance belongs to the bottle', 'It belongs to the table behind it', 'Fingers that feel, or a trained network'],
      ['**5  Tractor**', 'What sends light back is solid', 'It was a cloud of dust', 'Radar'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 3.3, 3.2, 3.03], fs: 17, rowH: [0.48, 0.85, 0.85, 0.7, 0.85, 0.7] },
  );

  // ════════════════ A3.7
  D.section('A3.7 Touch and beyond', 'A3.7');

  s = opener(
    'A3.7',
    'What does the hand know that the eye does not?',
    ['When a hand closes around an object, it covers the view of the camera. From this moment on, feeling helps more than seeing.'],
    'About 25 minutes',
    `Transition slide (1 min).
The hand closes around a ball. The finger tips turn orange when they touch.

DEMONSTRATION: put a key, a coin and a rubber into a bag. A student finds the key without looking. Easy for a child, hard for a robot.

Second demonstration: button a shirt with thick gloves. Eyes open, everything visible, and it hardly works.

Lecture B3 ("Touch and contact") continues here with friction, pushing, slipping and putting parts together.`,
  );
  await D.fit(s, G + 'A3_part1_slide34_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot hand closes around a ball, the finger tips light up when they touch');

  s = D.slide(
    'Text left',
    'Six numbers at the wrist',
    [
      'A **force and torque sensor** sits between the arm and the hand. Inside is a metal cross that bends a tiny bit under load.',
      '**Raw data:** six numbers. Three forces, and three torques (the twist) around the same three directions.',
      'It feels everything that the hand holds. When a hammer touches a nail, the robot feels it at the wrist, as you do.',
      '**How it is fooled:** the hand itself has a weight. Before measuring, the robot must subtract it.',
    ],
    `FORCE AND TORQUE (3 min)
DEMONSTRATION: hold a hammer (or a full bottle) at the end of the handle, then near the head. Same weight, very different twist.

Torque was explained in A2.4 and in topic A3.1 today: a turning force, force times lever.

Subtracting the weight of the hand is called taring, as on a kitchen scale. When the hand turns, the direction of its weight in the sensor changes, too. So the subtraction has to be calculated for each direction. A3.G9 shows how the robot finds the weight and the centre of its own hand by itself.

Inside: strips on the metal cross that change their electrical resistance when they are stretched (strain gauges), the same principle as in the joint torque sensor.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 5.2, { fill: 'F1F4F6' });
  await D.fit(s, A + 'A3_part1_slide35_topic7_ft.png', 5.85, 1.5, 3.6, 4.9, 'Robot arm that holds a hammer, with a round force and torque sensor at the wrist');
  D.txt(s, ['[[s|the sensor]]', 'between arm and hand'], { x: 10.05, y: 2.7, w: 2.5, h: 0.8, fontSize: 17, bold: false });
  D.line(s, 9.95, 3.05, 8.15, 3.15, { color: X.S, w: 2, arrow: true });
  D.txt(s, ['**3 forces**', 'in newtons (N)'], { x: 10.05, y: 4.1, w: 2.5, h: 0.75, fontSize: 17 });
  D.txt(s, ['**3 torques**', 'in newton metres (Nm)'], { x: 10.05, y: 5.1, w: 2.5, h: 0.75, fontSize: 17 });
  D.deeper(s, 'A3.G9', 'The weight of the hand');

  s = D.slide(
    'Text left',
    'From six numbers to the weight and the lever',
    [
      'The robot holds the hammer still and level. The sensor reports a force of **4.9 N** downwards and a twist of **0.59 Nm**.',
      '**How heavy?** Force divided by g. That is half a kilogram.',
      '**Where is the weight?** Torque divided by force. That is 12 cm from the wrist, near the head of the hammer.',
      'So the robot knows without a camera that it holds something heavy at the far end. It can grip and swing accordingly.',
    ],
    `WEIGHING (3 min)
Do both divisions with the class.

g = 9.81 m/s²: each kilogram is pulled down with 9.81 newtons.

LEVER: the same weight farther away twists more. Torque = force x distance, so distance = torque / force.

This works only when the hand is still. When the arm accelerates, the mass of the hammer pushes back, and the sensor feels that, too.

Ask: "The robot holds a bottle and pours water into a glass. What do the numbers do?" The force gets smaller, and the lever changes. A robot can pour by weight, without looking.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 5.2, { fill: 'F1F4F6' });
  await D.fit(s, A + 'A3_part1_slide35_topic7_ft.png', 5.8, 1.5, 2.9, 4.9, 'Robot arm that holds a hammer, with a round force and torque sensor at the wrist');
  D.txt(s, 'How heavy?', { x: 8.95, y: 1.6, w: 3.5, h: 0.4, fontSize: 17, bold: true, color: X.S });
  D.card(s, 8.95, 2.05, 3.6, 1.6);
  D.eq(s, EQ + 'mass', 9.0, 2.05, { fs: 16, w: 3.5, h: 1.6 });
  D.txt(s, 'How far from the wrist?', { x: 8.95, y: 4.05, w: 3.5, h: 0.4, fontSize: 17, bold: true, color: X.T });
  D.card(s, 8.95, 4.5, 3.6, 1.6);
  D.eq(s, EQ + 'lev', 9.0, 4.5, { fs: 16, w: 3.5, h: 1.6 });

  s = D.slide(
    'Text left',
    'What the wrist feels when the hammer touches the table',
    [
      'The arm lowers the hammer. When it touches the table, both curves fall: the table now carries a part of the weight.',
      'The force falls by 3.1 N, the torque by 0.59 Nm. The difference tells **where** the hammer touches: 0.59 divided by 3.1 is 0.19 m, at the tip of the head.',
            'No camera is needed for this. Six numbers at the wrist give a sense of touch in everything that the hand holds.',
    ],
    `RAW DATA OF THE WRIST (3 min)
The curves were computed with a small model: hammer of 0.5 kg, centre 12 cm from the wrist, contact at 19 cm, noise of a typical sensor.

BEFORE the contact: force 4.9 N, torque 0.59 Nm (previous slide).
AFTER: 1.8 N and almost 0 Nm. The table pushes up with 3.1 N at a distance of 0.19 m. 3.1 x 0.19 = 0.59 Nm.

Ask: "What would the curves do if the hammer touched with the end of the handle, near the hand?" The force changes, the torque hardly.

A blind person feels the ground with a stick in the same way.`,
  );
  await fig(s, A + 'A3_part1_topic7_wrist_curves.png', 'Two curves over time: the force falls from 4.9 to 1.8 newtons and the torque from 0.59 to 0 newton metres at the moment of contact', {});
  D.card(s, 5.7, 5.55, 7.03, 1.0);
  D.eq(s, EQ + 'touch', 5.85, 5.55, { fs: 17, w: 2.7, h: 1.0 });
  D.txt(s, 'Change of the torque, divided by change of the force: where it touches.', { x: 8.75, y: 5.55, w: 3.8, h: 1.0, fontSize: 16, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Finding a hole by feeling',
    [
      'A robot puts a pin into a hole that is only a tenth of a millimetre wider. The camera is not precise enough, and the hand covers the view.',
      'So the robot does what you do with a key in the dark. It presses **lightly**, moves around, and waits until the resistance disappears.',
      'The curve of the force tells the story: contact, search, a sudden drop when the pin slips into the hole, and a clear stop at the bottom.',
    ],
    `PIN IN HOLE (3 min)
The curve is a sketch, not a measurement. The shape is typical.

Plugs into sockets, bearings onto shafts, a USB connector: a large part of assembly has this form. People do it many times a day without thinking about it.

A robot that only follows positions presses harder and harder when it is half a millimetre beside the hole. A robot that controls the force gives way like a soft spring (A2.5).

Ask: "How does the robot distinguish the bottom of the hole from a pin that is stuck half-way?" By the depth. Force and position together give the answer. Another example of combining sensors.

Lecture B3 has the whole story: friction, tilted pins that jam, search patterns, and what learning adds.`,
  );
  {
    const px = [0, 0.4, 0.5, 0.6, 1.0, 1.4, 1.8, 2.2, 2.35, 2.45, 2.6, 3.2, 3.8, 4.4, 4.9, 5.0, 5.1, 5.6],
      py = [0, 0, 3, 5, 5.4, 4.7, 5.3, 4.9, 5.2, 1.0, 0.8, 1.2, 1.5, 1.8, 2.0, 7, 12, 12];
    lines(s, px, [['Force downwards', py, 'a']], 5.7, 1.35, 7.03, 4.1, {
      title: 'Force in newtons while a pin goes into a hole (sketch)', xt: 'Time (s)', xu: 1, xf: '0', x1: 5.6, lo: 0, hi: 14, unit: 2,
      alt: 'Sketched curve: the force rises at contact, varies during the search, drops when the hole is found, rises slowly while sliding, and jumps at the bottom',
    });
    const tg = (t, x, y, c, w = 1.35) => D.txt(s, t, { x, y, w, h: 0.3, fontSize: 14, bold: true, color: c, align: 'center' });
    tg('contact', 6.0, 2.95, X.T, 1.0);
    tg('search', 7.35, 2.95, X.G);
    tg('hole found', 8.75, 3.85, X.OK, 1.3);
    tg('sliding in', 10.1, 3.85, X.G);
    tg('bottom', 10.55, 2.2, X.A, 0.9);
  }
  D.card(s, 5.7, 5.55, 7.03, 1.0);
  D.txt(s, '**Pressing gently and searching** needs less precision than hitting the hole at once. Lecture B3 continues here.', { x: 5.95, y: 5.55, w: 6.55, h: 1.0, fontSize: 17, valign: 'middle' });

  s = D.slide(
    'Text left',
    'A skin with a camera inside',
    [
      'A finger tip that feels thousands of points: put a **camera behind a soft gel**.',
      'The object presses into the gel. Three coloured lamps shine from three sides, so each slope gets its own colour. A computer turns the colours into a shape.',
      '**Raw data:** pictures, like from any camera. So neural networks for pictures can be used for touch.',
      'The idea is known as **GelSight**. The object here is a hexagon nut.',
    ],
    `TACTILE SENSING (4 min)
The animation is a simulation: the shape of a nut pressed into a gel, lit by a red, a green and a blue lamp.

The idea was published by Micah Johnson and Edward Adelson at MIT in 2009. DIGIT (2020) is an open design that laboratories can build themselves.

HOW FINE? The versions that fit into a robot finger see details of 0.03 to 0.1 mm (Yuan and others, 2017). A human finger tip can feel the direction of grooves that are about 1 mm wide (Van Boven and Johnson, 1994). These are different tests, but the difference is large.

DEMONSTRATION: press a finger against a drinking glass and look through the glass. You see the white contact area and the lines of the skin. This is what the camera sees.

Weak points: the gel wears out, the finger becomes thick, and a camera is slow compared with our skin.`,
  );
  await fig(s, G + 'A3_part1_slide37_topic7_tac.gif', 'Animation: a hexagon nut is pressed into a gel and pulled sideways, the camera behind the gel sees its shape and moving dots', {
    key: 'Such a finger sees details of 0.03 to 0.1 mm, finer than a human finger tip can feel.',
  });
  src(s, `${cites('johnson2009', 'yuan2017')}. Human finger, about 1 mm: ${cites('vanboven1994')}.`, 5.7, 6.65, 7.03);
  D.deeper(s, 'A3.G9', 'Shape from colours');

  s = D.slide(
    'Text left',
    'The skin tells three things: contact, pull, slip',
    [
      '**Contact:** the shape appears in the gel.',
      '**Pull:** black dots are printed on the gel. When the object is pulled sideways, they move with it.',
      '**Slip:** the object moves on, the dots jump back. Now the hand must grip harder.',
      'You hold a glass with a little more force than needed, and close the fingers when it starts to slip. A robot without this sense has to grip too hard.',
    ],
    `SLIP (3 min)
Watch the animation again, this time only the black dots and the line of text at the lower left: contact, pulled, slipping.

DEMONSTRATION: hold a smooth pen loosely and let somebody pull it. The fingers close before you have thought about it. Johansson and Westling measured this reflex in 1987: it takes less than a tenth of a second.

A hand that has to grip hard "to be safe" breaks the strawberry.

THE OTHER KINDS of robot skin in the table: they give less detail and are thinner, cheaper and quicker. A foam or a foil can cover a whole arm. A skin that works like a phone screen (capacitive) notices even a hand that comes near.

Lecture B3 explains friction and slip, D1 uses them for grasping.`,
  );
  await fig(s, G + 'A3_part1_slide37_topic7_tac.gif', 'The nut is pulled sideways: the dots on the gel move, then the nut slips', {});
  D.table(
    s,
    [
      ['Other kinds of skin', 'How it feels'],
      ['**Foam or foil**', 'Pressure changes the electrical resistance'],
      ['**Like a phone screen**', 'Two layers come closer'],
      ['**Magnet in rubber**', 'A chip feels how the magnet moves'],
    ],
    { x: 5.7, y: 5.05, w: 7.03, colW: [2.35, 4.68], fs: 14.5, rowH: [0.36, 0.4, 0.4, 0.4] },
  );
  src(s, `Reflex against slip: ${cites('johansson1987')}. A skin for everybody to build: ${cites('lambeta2020')}.`, 5.7, 6.68, 7.03);

  s = D.slide(
    'Text left',
    'A camera that reports only changes',
    [
      'An ordinary camera collects light, sends a whole picture, and begins again. What moves meanwhile is blurred, and most of what it sends is the same as before.',
      'In an **event camera** each pixel works for itself. As long as nothing changes, it is silent. When it becomes brighter or darker, it reports this at once.',
      'A ball flies through the room. The ordinary camera takes 12 blurred pictures. The event camera follows the edge of the ball almost without a gap.',
    ],
    `EVENT CAMERA (3 min)
The animation is a simulation in slow motion: 0.42 seconds of flight, 1,200 computed images per second. A pixel reports when its brightness has changed by about a quarter.

LEFT: the last picture that is finished. The camera collects light for 33 ms, and only then the picture exists. So for the first 33 ms there is none, and later the ball is always behind. RIGHT: the events of the last 8 ms. The two sides do not show the same moment: this is the point. (Many cameras collect light for a shorter time. Then the blur is smaller, and between two pictures the camera is blind.)

Orange: became brighter. Teal: became darker. Nothing else is sent.

Ask: "What does the event camera see when nothing moves?" Nothing at all. An empty picture. If the camera itself moves, all edges in the room appear.

WHERE IT IS USED: drones that avoid thrown objects, counting very fast parts, watching vibrations, driving at night with bright headlights.`,
  );
  await fig(s, G + 'A3_part1_slide38_topic7_event.gif', 'Animation: a ball crosses a room; the ordinary camera shows a blurred ball that is behind, the event camera only its moving edge', {
    key: 'Good for very quick things, and for scenes with bright and dark parts. **How it is fooled:** a person who stands still is invisible.',
  });
  src(s, `Overview: ${cites('gallego2022')}.`, 5.7, 6.65, 7.03);

  s = D.slide(
    'Text left',
    'What an event camera sends: a list of changes',
    [
      '**Raw data:** a list. Each line says when (in millionths of a second, µs), which pixel, and brighter or darker.',
      'During the flight of the ball the ordinary camera sends almost 3 million values, the event camera about 70,000 events.',
      'This is a new kind of data. Networks for pictures expect pictures. So one collects the events of a few milliseconds into a picture, or uses other methods.',
    ],
    `RAW DATA OF AN EVENT CAMERA (3 min)
The four lines come from our simulation: the ball in the animation after 0.1 seconds. The flight lasts 0.42 seconds.

Counting: the ordinary camera sends 12 pictures with 240,000 pixels each, together 2.9 million values. The event camera sent 68,342 events.
If the camera itself moves, everything changes, and the advantage in the amount of data disappears.

THE TABLE BELOW: the event sensor is the Sony IMX636, 1280 x 720 pixels. 120 dB means that the brightest and the darkest part of the scene may differ by a factor of a million.

THE SOFTWARE is an open field: methods for sequences and points, or networks that work with single pulses like nerve cells (spiking networks). Interesting for students who like biologically inspired computing.`,
  );
  D.table(
    s,
    [
      ['Time (µs)', 'Pixel (column, row)', 'Change'],
      ['100,000', '121, 192', 'brighter'],
      ['100,000', '171, 193', 'darker'],
      ['100,833', '122, 193', 'brighter'],
      ['100,833', '128, 193', 'darker'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 2.83, 2.0], fs: 16, rowH: [0.42, 0.4, 0.4, 0.4, 0.4] },
  );
  cap(s, 'Four of the events from our simulation.', 5.7, 3.45, 7.03, 0.3);
  D.table(
    s,
    [
      ['', 'Ordinary camera', 'Event camera'],
      ['**Sends**', 'All pixels', 'Only changes'],
      ['**Delay**', '33 ms to the next picture', 'Below 0.1 ms in good light'],
      ['**Nothing moves**', 'Still a picture', 'Silence'],
    ],
    { x: 5.7, y: 4.1, w: 7.03, colW: [1.85, 2.68, 2.5], fs: 16, rowH: [0.42, 0.6, 0.6, 0.5] },
  );
  src(s, `Event camera: values of the Sony IMX636, December 2026, ${cites('imx636_page')}.`, 5.7, 6.5, 7.03);

  // ════════════════ A3.8
  D.section('A3.8 Absolute position', 'A3.8');

  s = opener(
    'A3.8',
    'Where on Earth am I?',
    ['Wheels drift, inertial sensors drift. From time to time somebody from outside has to say: you are here. Outdoors, clocks in the sky do it.'],
    'About 30 minutes',
    `Transition slide (1 min).
The picture is to scale: the Earth, and the orbits of the satellites 20,180 km above it. Six planes, tilted by 55 degrees, 24 positions. Each satellite needs a little less than 12 hours for one turn. (GPS today has more than 24 active satellites.)

Ask: "What do these satellites send to your phone? Your position?" Many students believe so. The satellites do not know that you exist. They send the time and the place where they are. Your phone calculates the rest.

GPS is the American system. Galileo is the European one, GLONASS the Russian, BeiDou the Chinese. Together: GNSS, global navigation satellite systems. Phones use several of them at once.`,
  );
  await D.fit(s, G + 'A3_part1_slide39_topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: the Earth and 24 navigation satellites on six orbits, drawn to scale');

  s = D.slide(
    'Text left',
    'Satellites send the time, the phone calculates the place',
    [
      'Each satellite says again and again: “It is now exactly this time, and I am here.” The later the signal arrives, the farther away is the satellite.',
      'In a flat world **one** distance puts you somewhere on a circle. **Two** circles meet at two points. **Three** leave one place.',
      'In space the circles become spheres, like the skin of a ball. Three spheres leave two points. Often only one of them is near the ground.',
      '**Raw data:** one arrival time for each satellite. Your place is not sent: the phone calculates it.',
    ],
    `THE CIRCLES (4 min)
Let the animation run once and look only at the circles. The clock comes on the next slide.

TWO POINTS: they lie like mirror images on both sides of the plane through the three satellites. Mostly one of them is far out in space. But if this plane passes near the centre of the Earth, both can be near the ground, for example 200 km apart. Then only one more distance decides, or knowing roughly where one is.

The signal needs about 67 milliseconds from the satellite to the ground. Times the speed of light gives 20,000 km.

DEMONSTRATION: three students are satellites. Each holds a string of a certain length; you are where the three ends meet.

A satellite receiver only listens. This is why millions of phones can use the same satellites at the same time.

Satellite positioning in general is called GNSS; GPS is the American system.`,
  );
  await fig(s, G + 'A3_part1_topic8_circles.gif', 'Animation: circles around three satellites; with a wrong receiver clock they do not meet, after correcting the clock they meet in one point', {
    key: 'Light travels 30 centimetres in a **billionth** of a second. So everything depends on good clocks.',
  });

  s = D.slide(
    'Text left',
    'The phone’s own clock is wrong: a fourth satellite helps',
    [
      'The satellites carry atomic clocks. The clock in your phone is cheap. If it is ahead by only 100 billionths of a second, **all** distances come out 30 m too long.',
      'Then the circles do not meet in one point.',
      'The error is the same for all satellites. So the phone moves its clock until all circles meet. Now it knows the place **and** the exact time.',
      'Three numbers for the place, one for the clock: four unknowns. So it needs **four** satellites.',
    ],
    `THE CLOCK (4 min)
Second look at the animation: in the middle part the circles do not meet. Ask: "What can we do now?" Turn your own clock back until they meet. There is only one setting for which all circles go through one point.

In the flat world there are three unknowns, x, y and time, so three satellites. In the real world four: x, y, z, time.

With more than four satellites there are more equations than unknowns. The receiver takes the best compromise (least squares, A3.G10).

BY THE WAY: therefore satellite receivers are also used as clocks. Part 2 uses them to synchronise sensors (A3.6).

RELATIVITY, for the curious: the clocks in the satellites run faster by 38 millionths of a second per day than on the ground, because of their speed and the weaker gravity. Without correction the distances would be wrong by about 11 km more each day (Ashby, 2003).`,
  );
  await fig(s, G + 'A3_part1_topic8_circles.gif', 'The same animation: the circles meet only after the clock of the receiver has been corrected', {});
  big(s, 5.7, 5.15, 3.4, '30 m', 'error from 100 billionths of a second', X.A, 1.4);
  big(s, 9.33, 5.15, 3.4, '4', 'unknowns: x, y, z and the clock of the phone', X.T, 1.4);
  D.deeper(s, 'A3.G10', 'The equations');

  s = D.slide(
    'Text left',
    'In the city the signal takes a detour',
    [
      'Between tall buildings the direct way is blocked. Only a signal that a glass front has reflected arrives. Its way is longer. The receiver assumes a straight line, so the satellite seems **farther away**, and the place comes out wrong.',
      'Often the direct and a reflected signal arrive together and disturb each other. This is called **multipath**. The distance can then be too long or too short.',
      'Under trees and bridges the signal becomes weak. Indoors almost nothing arrives.',
    ],
    `THE DETOUR (3 min)
Remember the table at the beginning: "a satellite receiver is fooled when a signal takes a detour". The time was measured correctly. The assumption of a straight line was wrong. The technical word for the case in the picture is non-line-of-sight reception.

THE AIR: its upper layers slow the signal down a little, too. Better receivers calculate this away with two radio frequencies.

Students know the effect: you stand still in the city centre, and the blue dot jumps to the next street.

For robots this is worse than for people. A person sees that the dot is wrong. A delivery robot that believes it is on the other side of the street has a problem. So in cities one uses satellites for the rough place, and laser or camera with a map for the exact place (C4).

With a 3D model of the city one can calculate which satellites should be visible, and ignore the others (shadow matching, Groves 2011).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 5.15);
  s.addShape(S.rect, { x: 5.95, y: 3.0, w: 1.75, h: 2.9, fill: { color: X.G }, line: { type: 'none' }, objectName: 'Building left' });
  s.addShape(S.rect, { x: 10.55, y: 2.45, w: 1.95, h: 3.45, fill: { color: X.G }, line: { type: 'none' }, objectName: 'Building right' });
  for (let i = 0; i < 4; i++)
    for (let j = 0; j < 3; j++) {
      s.addShape(S.rect, { x: 6.13 + j * 0.5, y: 3.2 + i * 0.62, w: 0.32, h: 0.36, fill: { color: 'C9D6DE' }, line: { type: 'none' }, objectName: 'Window' });
      s.addShape(S.rect, { x: 10.75 + j * 0.56, y: 2.75 + i * 0.72, w: 0.36, h: 0.4, fill: { color: 'C9D6DE' }, line: { type: 'none' }, objectName: 'Window' });
    }
  D.line(s, 5.95, 5.9, 12.5, 5.9, { w: 3, color: X.INK });
  s.addShape(S.roundRect, { x: 8.0, y: 5.5, w: 0.75, h: 0.32, rectRadius: 0.06, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Robot' });
  D.dot(s, 8.05, 5.71, 0.2, X.INK, '');
  D.dot(s, 8.5, 5.71, 0.2, X.INK, '');
  await D.icon(s, tb.TbSatellite, 6.0, 1.45, 0.7, HX.t, 'Satellite');
  D.line(s, 6.55, 2.1, 7.0, 2.93, { w: 2.5, color: X.G, dash: 'dash' });
  D.txt(s, 'blocked', { x: 7.05, y: 2.45, w: 0.95, h: 0.3, fontSize: 14, bold: true, color: X.G });
  D.line(s, 6.75, 1.9, 10.53, 3.65, { w: 3, color: X.A });
  D.line(s, 10.53, 3.65, 8.5, 5.45, { w: 3, color: X.A, arrow: true });
  D.txt(s, 'detour', { x: 9.6, y: 4.65, w: 1.0, h: 0.3, fontSize: 15, bold: true, color: X.A });
  D.txt(s, 'The receiver calculates: the satellite is farther away.', { x: 5.95, y: 6.02, w: 6.6, h: 0.38, fontSize: 16, align: 'center' });

  s = D.slide(
    'Text left',
    'Standing still, and the position jumps',
    [
      '**Raw data of a receiver that does not move:** 200 positions, one after the other.',
      'Under an **open sky** they form a small cloud. A phone is usually within 5 metres of the true place.',
      'In a **narrow street** the cloud is large, and its middle is wrong. In our simulation half of the positions are more than 20 m away.',
      'An average helps only **in part**. The random errors become smaller. The error that the detours bring stays: here the average is still 11 m wrong.',
    ],
    `RAW DATA (3 min)
The pictures are simulated. Open sky: gps.gov says that smartphones are typically within 4.9 m of the true place. We chose the errors so that 95 per cent of the points lie within 4.9 m. Street: only a strip of the sky is visible, and two of the signals take a detour of 3 to 20 m.

Ask: "Which direction is worse in the street, along or across?" Across: there the positions spread by 26 m, along the street by 5 m (standard deviation). The visible satellites stand in a line along the street. Across is the direction that tells you on which side of the street you are.

TRY IT: let a phone lie on a window sill for ten minutes with an app that records the position, and look at the track.

THE AVERAGE: random errors go to both sides and partly cancel. A detour makes a distance too long, never too short, so its error does not cancel. The single positions still jump, because the detours change (in our simulation after every 8 positions, 25 times in all): some lie east, some west of the true place. But their middle is wrong: 6 m to the west and 10 m to the north. With many more positions it does not get better, about 14 m remain. We had the same with the offset of the gyroscope (bias).`,
  );
  await fig(s, A + 'A3_part1_topic8_position_cloud.png', 'Two clouds of 200 positions: small under an open sky, large and shifted to one side in a narrow street', {
    key: 'One receiver, at rest. In cities with very tall buildings more than 50 m of error have been reported.',
  });
  src(s, `Simulated. Open sky, 4.9 m: ${cites('gpsgov_accuracy')}. More than 50 m: ${cites('hsu2017')}.`, 5.7, 6.65, 7.03);

  s = D.slide(
    'Text left',
    'It matters where the satellites stand',
    [
      'Each distance has a small error, so each circle is really a **band**. You are somewhere in the area where the bands cross.',
      'If the satellites stand far apart in the sky, this area is small. If they stand close together, it becomes **long and thin**.',
      'Receivers report a number for this, the **DOP** (dilution of precision). It says by which factor the error grows. It does not notice detours.',
    ],
    `GEOMETRY (3 min)
DEMONSTRATION: two students stand in the front corners of the room and point at an object. The class sees where the two lines cross. Then both stand next to each other and point again. A tiny movement of an arm now moves the crossing point by metres.

Two cameras that stand close together have the same problem with far objects.

THE HEIGHT is as a rule less precise than the place on the map, because all satellites are above you and none below. In a narrow street the direction across it can be worse still.

THE LAST COLUMN is a multiplication: 3 m times the DOP. The 3 m are our example for the error of one distance. The DOP knows only where the satellites stand. It does not notice a detour: with a DOP of 1 the place can still be 30 m wrong.

WHAT THE PROGRAM DOES: it compares the last column with the width of the way. On a field of 50 m an error of 6 m may be good enough, on a pavement it is not.

A3.G10 calculates DOP for an open sky and for a street.`,
  );
  await fig(s, A + 'A3_part1_slide43_topic8_dopfig.png', 'Two bands that cross at a large angle give a small area; at a flat angle the area is long', {});
  D.table(
    s,
    [
      ['Reported DOP', 'Satellites', '3 m of error per distance become'],
      ['**1 to 2**', 'All over the sky', '3 to 6 m'],
      ['**2 to 5**', 'A part of the sky is hidden', '6 to 15 m'],
      ['**above 5**', 'Only a narrow strip of sky', 'more than 15 m'],
    ],
    { x: 5.7, y: 4.55, w: 7.03, colW: [1.7, 2.6, 2.73], fs: 15.5, rowH: [0.42, 0.5, 0.5, 0.5] },
  );
  D.deeper(s, 'A3.G10', 'Calculate the DOP');

  s = D.slide(
    'Text left',
    'A second receiver that stands still gives centimetres',
    [
      'A tractor drives between two rows of plants. An error of five metres is useless there.',
      'So a second receiver, the **base**, stands at a point that is known exactly. It knows how far each satellite really is, and so it finds the error of each measurement.',
      'Both also measure the radio **wave itself**. It is 19 cm long, and a small part of a wave can be measured.',
      'The method is called **RTK**. With a free sky and a base nearby, good modules reach about 1 cm.',
    ],
    `RTK (4 min)
RTK means real-time kinematic.

THE PICTURE: the base finds an error for each satellite (+2.4 m, +3.1 m, -0.8 m in our example). The tractor is near, its signals take the same way through the air and have the same errors. It subtracts them, one by one, before it calculates its place. In real systems the base sends its own measurements and its known place by radio, and the receiver on the tractor does the whole calculation. The result is the same.

NUMBERS of a common module, the u-blox ZED-F9P (December 2026): 1 cm, plus 1 mm for each kilometre to the base, ready in less than 10 seconds. The maker adds that this depends on the air, the antenna, the way to the base and other conditions. Half of the positions are better than this whole value, the other half worse (this is called CEP, circular error probable). So 10 km from the base it is 2 cm. Under trees it takes longer or does not work.

THE DIFFICULTY: the receiver sees where it is within one wave, but not how many full waves lie between it and the satellite. As long as it is unsure, it reports "float" (some decimetres). When all whole numbers are found, it reports "fix" (1 to 2 cm). Your program must look at this word. A robot that treats float like fix drives over the plants.

A farmer does not always need a second receiver. Many countries have networks that send the corrections over the internet.`,
  );
  await fig(s, A + 'A3_part1_topic8_correction.png', 'A fixed base measures the error of each satellite and sends the three numbers by radio to a tractor nearby', {
    key: 'One correction **per satellite**. The tractor nearby has the same errors and subtracts them.',
    fs: 17,
  });
  src(s, `Accuracy of a module, December 2026: ${cites('zedf9p_page')}. Textbook: ${cites('teunissen2017')}.`, 5.7, 6.65, 7.03);
  D.deeper(s, 'A3.G10', 'Counting whole waves');

  s = D.slide(
    'Text left',
    'Indoors: hang your own satellites on the walls',
    [
      'In a hall there is no sky. So one hangs four small radio devices on the walls, at measured places. They are called **anchors**.',
      'The robot asks, the anchor answers after a known time, and the robot measures the whole round with **its own** clock.',
      '**Ultra-wideband** radio (UWB) uses very short pulses, so the moment of arrival can be measured very finely.',
      'With a free view the place is good to about **10 cm**. People and metal shelves make it worse.',
    ],
    `ULTRA-WIDEBAND (4 min)
The formula in the picture: flight time = (round time - reply time) / 2.

Compare with the satellites: they only speak and never listen. UWB anchors have to answer each robot separately, so the number of robots is limited.

HOW GOOD? A comparison in a hall of 8 x 6 m with eight anchors and free view: half of the positions within about 5 cm, nine of ten within about 10 cm (Bastiaens and others, 2022). With metal cupboards in the way it became worse.
The simulation on the right: four anchors, 8 x 5 m, each distance with a random error of 10 cm.

Good enough for a transport robot, not for grasping.

ALTERNATIVES INDOORS: visual markers on the ceiling or on the floor, or the laser compares with a map and nothing has to be installed. Both come in part C.`,
  );
  await fig(s, G + 'A3_part1_slide45_topic8_uwb.gif', 'Animation: robot and anchor exchange two messages; on the right a robot drives a figure of eight and its position is estimated from four anchors', {
    key: 'Ten centimetres of distance are a third of a billionth of a second.',
  });
  src(s, `Measured in a hall of 8 × 6 m with free view: ${cites('bastiaens2022')}. Animation: our simulation.`, 5.7, 6.65, 7.03);
  D.deeper(s, 'A3.G10', 'Two clocks that differ');

  s = D.slide(
    'Title only',
    'Which one works where',
    null,
    `SUMMARY OF A3.8 (3 min)
Let the students suggest the middle column before you show it.

UNDER WATER radio hardly gets through. Diving robots use sound and inertial sensors, and come up from time to time to ask the satellites.

THE PATTERN, and the bridge to part C: a quick sensor that drifts (wheels, IMU) plus a slow one that does not drift (satellites, UWB, laser with a map). The first fills the gaps, the second removes the drift. You have seen it in small: gyroscope and accelerometer.

A question to finish with: "Is there a robot that needs none of all this?" Yes: an arm that is screwed to the floor.`,
  );
  D.table(
    s,
    [
      ['Place', 'What works', 'Why'],
      ['**Open field**', 'Satellites with a base (RTK)', 'Free sky, corrections by radio'],
      ['**City street**', 'Satellites for the rough place, laser or camera with a map for the exact one', 'The signal takes detours'],
      ['**Warehouse**', 'Radio anchors, markers, or a laser with a map', 'No sky, but one may install something'],
      ['**Tunnel, mine**', 'Wheels, IMU, laser', 'Nothing comes in from outside'],
      ['**Under water**', 'Sound, IMU', 'Radio hardly gets through water'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 5.6, 4.33], fs: 17.5, rowH: [0.5, 0.65, 0.85, 0.65, 0.65, 0.65] },
  );
  D.card(s, 0.6, 5.6, 12.13, 0.95);
  D.txt(s, '**The pattern of navigation:** something quick that drifts, corrected by something slow that does not drift.', { x: 0.85, y: 5.6, w: 11.6, h: 0.95, fontSize: 19, valign: 'middle' });

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'A3');

  s = D.slide(
    'Text left',
    'This week in simulation: who sees the glass?',
    [
      'A cart drives past seven objects. A laser, an ultrasonic sensor and a simple camera look at each of them. None of the three gets all seven right.',
      '**1.** Write down first which sensor misses which object.',
      '**2.** Unzip **A3_1_blind_spots.zip** and open **worlds/blind_spots.wbt** in Webots.',
      '**3.** Press play. A **control panel** opens in your browser. Put it beside the Webots window.',
      'A **rule** decides from the three sensors: stop or go on? Can you find one that is right for all seven objects?',
    ],
    `THE EXERCISE (2 min)
The animation is a recording of the exercise, about 1.6 times faster than real time. The lower part is the map that the program draws while the cart is driving: orange is the laser, teal the ultrasonic sensor. The violet bar shows where the camera notices something. The lowest bar shows where the rule says "stop". The cart itself does not stop, it only writes the answer down. An object counts as found if the rule says "stop" at least once while the cart is within 12 cm of the middle of the object.

The seven objects from left to right: wooden box, glass pane, white box in front of the white wall, board turned by 40 degrees, thin pole of 12 mm, table, and a poster: a flat brown picture of a box. The camera program only compares brightness, so it cannot know that the brown area is flat.

Nothing has to be downloaded from inside Webots. Open the files once on your own computer before the lecture.

TELL THE STUDENTS (it is also in the README): a simulated laser does not know that light often passes through glass. Therefore the pane has a narrow slot at the height of the laser. A simulator only knows what somebody has put into it.

THE CODE under the picture shows two of the rules in the program. NEAR is 1.2 m, the wall is 1.42 m away.

Nothing is collected and nothing is graded.`,
  );
  await fig(s, G + 'A3_part1_slide47_simulation_ex1.gif', 'Recording: a cart drives past seven objects in Webots while a map of the measured distances is drawn', {});
  D.code(s, '# in survey.py, function obstacle. True: stop\n"laser": laser < NEAR,\n"ultrasonic": ultrasonic < NEAR,', 5.7, 5.45, 7.03, 1.15, 15);

  // FIGURE A3_part1_exercise_panel_first.png | the control panel of the exercise, A3/A3_part1_panel_picture.py
  s = D.slide(
    'Text left wide',
    'The control panel: five values',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the values for you.',
      'The map shows the route from above. A line that stays at the wall has **missed** the object.',
      'Under **Your own values** you can change the five values yourself. They also stand at the top of the program **survey.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press "Run: laser", and watch the map. Orange is what the laser reports, teal what the ultrasonic sensor reports. Two bars behind the wall show where the camera sees something and where the rule says "stop". Each piece of a bar goes from one measurement to the next, so at high speed a single report is a short dash. After the run the table says how many of the seven objects were right, and where the rule was wrong.

"Fast" at the top runs the simulation faster than real time. One drive takes 12 seconds in real time.

THE PROGRAM: controllers/survey/survey.py. The five values at the top have the same names as in the table on this slide. Whoever prefers the program changes them there, saves the file, and loads the world again (File > Reload World). The panel never changes the file.

RULE chooses one of seven rules in the function obstacle. The last one, "my own rule", is for the students. It says "go on" until somebody writes a rule there (experiment 6).`,
  );
  D.table(
    s,
    [
      ['In survey.py', 'Start value', 'What it is'],
      ['**RULE**', 'laser', 'Which rule decides'],
      ['**NEAR**', '1.2 m', 'Closer than this is an obstacle'],
      ['**SPEED**', '0.5 m/s', 'Speed of the cart'],
      ['**BOARD_ANGLE**', '40°', 'How far the board is turned away'],
      ['**DARK**', 'False', 'True: the lamp is off'],
    ],
    { x: 0.6, y: 3.95, w: 6.1, colW: [1.7, 1.2, 3.2], fs: 14, rowH: 0.43 },
  );
  await D.fit(s, A + 'A3_part1_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1, one sensor alone, is open. It asks which sensor gets the most objects right, offers three predictions, and has three buttons: laser, ultrasonic and camera.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers 1 to 6 are the numbers in the panel. Choose or write the prediction before pressing Run. It takes ten seconds, and it shows what one has understood.

The results are on the next slide. If students work alone, tell them to stop here first.

Experiment 2 is the best one: more sensors are not always better.

Ask at the start of the next lecture: "Which rule did you find, and which object almost cost you the last point?"`,
  );
  D.table(
    s,
    [
      ['Change in survey.py', 'What it means', 'Write down before you run it'],
      ['**1  One sensor alone**', 'RULE = laser, then ultrasonic, then camera', 'Which one is best? Which objects does it miss?'],
      ['**2  “or” and “and”**', 'RULE combines two sensors, then all three', 'Can you get 7 of 7? Does the third sensor help?'],
      ['**3  BOARD_ANGLE = 30, then 35**', 'Ultrasonic alone. The board is turned less', 'When does the echo get lost?'],
      ['**4  SPEED = 2.0, then 3.0**', 'Laser alone. The cart drives faster', 'Does it still see the thin pole?'],
      ['**5  DARK = True**', 'The light is off', 'For which sensor does it matter?'],
      ['**6  Your own rule**', 'Stop if at least two sensors report something', 'Which objects are missed now?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 4.5, 4.03], fs: 17, rowH: [0.48, 0.7, 0.7, 0.7, 0.7, 0.6, 0.7] },
  );
  D.txt(s, 'Choose your predictions in the panel or write them down. Our results are next.', { x: 0.6, y: 6.2, w: 12.1, h: 0.4, fontSize: 18, bold: true });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
Measured in Webots R2027a with the exercise world.

1. The laser misses the glass and the table: its plane lies below the table top. It does see the legs of the table, but they stand 20 cm beside the middle, and the program counts only the 12 cm around the middle. The ultrasonic sensor misses only the turned board. The camera misses the glass and the white box in front of the white wall, and it gives a false alarm at the poster. (The cart itself drives on in every case. "Stop" is only the answer of the rule.)
2. "laser or ultrasonic" gives 7 of 7. With "and" it is 4. With the camera as a third "or" it is 6: at the poster the rule says "stop", a false alarm. The camera program compares 105 points in the middle of the picture with the empty wall. It reports something when at least 8 of them are clearly brighter or darker (by more than 20 of 255 steps). The brown poster is darker.
3. The ultrasonic sensor still sees the board at 30 degrees and has lost it at 35. The limit is between 33 and 34 degrees. With the slider the students can find it. From 65 degrees on the board is seen again: the sound hits its narrow edge.
4. The laser measures every 16 thousandths of a second. At 2 m/s the cart moves 32 mm between two measurements. The pole is 12 mm thick and falls through: 4 of 7 with the laser alone. At 3 m/s, with 48 mm between two measurements, the laser hits it again: 5 of 7. It depends on where exactly the pole stands. We moved the pole ten times by 3 mm: at 2 m/s the laser hit it in 4 of 10 runs. One good test proves nothing. This is the bridge to part 2, sampling.
5. In the dark the camera alone drops from 4 to 1. It gets only the poster right: it sees nothing, so it is not fooled. The laser still gets 5 and the ultrasonic sensor 6, the same as in the light.
6. With "at least two of three" there is no false alarm at the poster any more, but only the ultrasonic sensor sees the glass, so the glass is missed: 6 of 7. Fewer false alarms often mean more misses.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Result', 'Why'],
      ['**1  One sensor alone**', 'Laser 5 of 7, ultrasonic **6 of 7**, camera 4 of 7', 'Each has its own blind spots'],
      ['**2  “or” and “and”**', 'Laser or ultrasonic: **7 of 7**. With “and”: 4. With the camera as a third “or”: 6', 'The camera reacts to the flat poster, too'],
      ['**3  BOARD_ANGLE**', 'Seen at 30°, lost at 35°', 'The echo misses the sensor'],
      ['**4  SPEED**', 'Laser at 2 m/s: 4 of 7, pole lost. At 3 m/s: 5 of 7', 'Luck: 32 or 48 mm between two measurements, 12 mm of pole'],
      ['**5  DARK = True**', 'Camera alone: 1 of 7. The others do not change', 'Laser and ultrasonic bring their own signal'],
      ['**6  Two of three**', '6 of 7. The glass is missed', 'Fewer false alarms, more misses'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 5.2, 4.03], fs: 17, rowH: [0.48, 0.55, 0.75, 0.5, 0.75, 0.6, 0.65] },
  );
  D.txt(s, '**A second sensor helped, and a third one made it worse.** What counts is where each of them fails.', { x: 0.6, y: 6.1, w: 12.1, h: 0.45, fontSize: 18.5 });

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the topic numbers and ask four students to complete the sentences.

NEXT, part 2: how do you turn the signal of a sensor into a number that you can trust? Sampling, noise, filters, cables, calibration, time, and how to read a data sheet critically.`,
  );
  H.takeaway(
    s,
    [
      ['A3.1', 'A robot feels its own body with encoders, inertial sensors and motor current. They are quick, they never look at the world, and most of them drift.', X.A],
      ['A3.2', 'Camera for “what”, depth and laser for “where”, radar for “how fast”, ultrasonic for glass. Each of them is blind to something.', X.S],
      ['A3.7', 'After contact the hand knows more than the eye: how heavy, where it touches, whether it slips.', X.T],
      ['A3.8', 'Satellites send the time, the receiver calculates the place. Its own clock is the fourth unknown.', X.G],
    ],
    1.1,
    1.25,
  );

  H.quiz(
    [
      {
        name: 'the body, and distances',
        ask: [
          'An encoder has 4,096 counts per turn. What is one count at the end of an arm of 50 cm?',
          'A robot brakes on a flat floor. Why does its accelerometer report a tilt?',
          'A gyroscope has an offset of 0.5° per second. How wrong is the angle after two minutes?',
          'Two cameras are wrong by 1 cm at a distance of 2 m. What do you expect at 4 m?',
        ],
      },
      {
        name: 'light, satellites, touch',
        ask: [
          'A laser looks at a wall 15 m away. After which time does the light return?',
          'A robot stops at walls but not at a glass door. Which sensor does it use, and what do you add?',
          'A place in space has three numbers. Why does a satellite receiver need four satellites?',
          'The wrist feels 7.85 N and 1.2 Nm. How heavy is the object, and how long is the lever?',
        ],
      },
    ],
    [
      '0.088° is 0.00153 radians. Times 500 mm: **0.77 mm**.',
      'The weight on the springs moves on, as if the robot leaned. The sensor cannot tell the two apart.',
      'The offset is added up: 0.5 × 120 = **60°**.',
      'Twice the distance, four times the error: about **4 cm**.',
      '30 m there and back, at 300,000 km/s: **100 billionths of a second**.',
      'A laser: its light passes through glass. Add ultrasonic. A second laser would fail, too.',
      'Its own clock is not exact. The error of the clock is the fourth unknown.',
      '7.85 / 9.81 = **0.80 kg**, and 1.2 / 7.85 = **0.15 m**.',
    ],
    `ANSWERS (4 min)
1. 360 / 4,096 = 0.088 degrees = 0.00153 radians. Times 500 mm = 0.77 mm.
2. Braking looks like a tilt: the weight on the springs moves on. The sensor cannot tell a push from a tilt.
3. The offset 0.5 degrees per second is added up: 0.5 x 120 = 60 degrees.
4. Four times as much: about 4 cm. The error of two cameras grows with the square of the distance.
5. t = 2 d / c = 30 m / (300,000,000 m/s) = 100 billionths of a second.
6. A laser (or a depth camera): the light passes through the glass. Add ultrasonic, because sound comes back from glass. A second laser would fail in the same way.
7. Its own clock is not exact. The error of the clock is a fourth unknown and needs a fourth satellite. (With an exact clock three distances would leave two points. Often one of them is far away from the ground, but not always.)
8. 7.85 / 9.81 = 0.80 kg. 1.2 / 7.85 = 0.15 m.`,
  );

  D.terms(
    [
      ['Encoder', 'Counts how far a shaft has turned, with slots and light or with a magnet.', 'A3.1'],
      ['Incremental, absolute', 'An incremental encoder counts changes and forgets the angle without power. An absolute one reads the angle at once.', 'A3.1'],
      ['Homing', 'Driving to a known point after switching on, to find the zero of the angles.', 'A3.1'],
      ['Odometry', 'Calculating the place of a robot from the turning of its wheels. The error grows without limit.', 'A3.1'],
      ['Accelerometer', 'A weight on springs. It feels gravity and the push of starting, braking or a curve together.', 'A3.1'],
      ['g', 'The pull of gravity on Earth, 9.81 m/s².', 'A3.1'],
      ['Gyroscope', 'Feels how fast a body turns, in degrees per second.', 'A3.1'],
      ['IMU', 'Inertial measurement unit: three accelerometers and three gyroscopes on one chip.', 'A3.1'],
      ['Offset', 'A constant error. The sensor does not show zero when it should. Also called bias.', 'A3.1'],
      ['Drift', 'An error that grows with time, because small errors are added up.', 'A3.1'],
      ['Sensor fusion', 'Combining sensors so that one corrects the mistakes of the other.', 'A3.1'],
      ['Complementary filter', 'One line of code: quick changes from the gyroscope, slow ones from the accelerometer.', 'A3.1'],
      ['Torque', 'A turning force: force times lever, in newton metres (Nm).', 'A3.1'],
      ['Joint torque sensor', 'A metal part behind the gear that bends a little and so measures the torque of a joint.', 'A3.1'],
      ['Proprioception', 'The sense of the own body: joint angles, motor currents, forces.', 'A3.1'],
      ['Pixel', 'One small square of a picture. For the computer it is a number, or three.', 'A3.2'],
      ['Stereo camera', 'Two lenses side by side. The shift between the two pictures gives the distance.', 'A3.2'],
      ['Disparity', 'The shift of a point between the two pictures of a stereo camera, in pixels.', 'A3.2'],
      ['Focal length', 'How many pixels wide an object of 1 m appears at a distance of 1 m. A property of the lens.', 'A3.2'],
      ['Depth camera', 'A camera in which each pixel is a distance. Black pixels mean: no answer.', 'A3.2'],
      ['LiDAR', 'Light detection and ranging: distances from the time that light needs. Also called laser scanner.', 'A3.2'],
      ['Scan', 'All distances of one turn of a laser scanner.', 'A3.2'],
      ['Threshold', 'A fixed level. What is above it counts as an echo, a contact or an alarm.', 'A3.2'],
      ['Doppler effect', 'Waves from an approaching object are pushed together. Radar measures speed with it.', 'A3.2'],
      ['Bumper', 'A switch at the front of a robot that closes when it touches something.', 'A3.2'],
      ['False alarm', 'The sensor reports something, and nothing is there.', 'A3.2'],
      ['Force and torque sensor', 'Sits at the wrist and measures three forces and three torques. Also written force–torque sensor.', 'A3.7'],
      ['Taring', 'Subtracting the weight of the empty hand before measuring, as on a kitchen scale.', 'A3.7'],
      ['Slip', 'The held object starts to move against the finger. The hand must grip harder.', 'A3.7'],
      ['Event camera', 'A camera whose pixels report only changes of brightness, each with its time.', 'A3.7'],
      ['GNSS', 'Global navigation satellite systems: GPS, Galileo, GLONASS, BeiDou.', 'A3.8'],
      ['Multipath', 'The direct signal and a reflected one arrive together and disturb each other. The distance comes out wrong.', 'A3.8'],
      ['DOP', 'Dilution of precision: by which factor the positions of the satellites enlarge the error.', 'A3.8'],
      ['RTK', 'Real-time kinematic: a second, fixed receiver sends corrections. About 1 cm with a free sky and a base nearby.', 'A3.8'],
      ['Anchor', 'A radio device at a known place. The robot measures its distance to several of them.', 'A3.8'],
      ['UWB', 'Ultra-wideband: radio with very short pulses, measures distances indoors to about 10 cm.', 'A3.8'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: [
          'ur_rtde', 'xl430_manual', 'bmi088_datasheet', 'haddadin2017', 'leutenegger2015', 'ranftl2022', 'sajjan2020', 'keselman2017', 'foster2013', 'tuley2005', 'lds02_manual', 'hcsr04_datasheet', 'realsense_d435i', 'livox_mid360', 'patole2017',
          'johnson2009', 'lambeta2020', 'yuan2017', 'vanboven1994', 'johansson1987', 'gallego2022', 'imx636_page', 'gpsgov_accuracy', 'gpsgov_space', 'ashby2003', 'groves2011', 'hsu2017', 'zedf9p_page', 'teunissen2017', 'bastiaens2022',
        ],
      },
      {
        head: 'Go deeper',
        ids: ['bmi088_flyer', 'elsheimy2008', 'mahony2008', 'deluca2006', 'zhang2012', 'foix2011', 'thrun2005', 'fawcett2006', 'woodham1980', 'teunissen1995', 'neirynck2016'],
      },
      {
        head: 'To read and to play next',
        ids: [['siegwart2011', 'Chapter 4 on perception'], 'corke2023', ['staacks2018', 'The free app phyphox shows the sensors of your phone as live curves']],
      },
      { head: 'Robot models, programs, icons', ids: [['menagerie', 'UR5e, Unitree Go2, Shadow Hand'], 'turtlebot3', 'todorov2012', 'material_icons', ['tabler', 'MIT licence']], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures, animations and charts except the icons. One 3D room is used for all pictures of A3.2',
          'Curves of sensors are simulated with the values of the data sheets. The force curve of the pin in the hole is a sketch',
        ],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A3.G1', 'Encoders: lost counts, Gray code, speed', 'A state machine, a code with one change, two ways to get a speed'],
      ['A3.G2', 'Errors of an inertial sensor, and the Allan deviation', 'Offset, noise, wander, and how to measure them'],
      ['A3.G3', 'The complementary filter, seen as two filters', 'Choosing the time constant, learning the offset'],
      ['A3.G4', 'Feeling a collision without a sensor', 'The momentum observer'],
      ['A3.G5', 'Depth cameras: four principles and their errors', 'Error of stereo, time of flight and its repeats'],
      ['A3.G6', 'Lasers: echo strength, beam width, a sensor model', 'Why range depends on colour, points in the air, four kinds of errors'],
      ['A3.G7', 'Radar: from a frequency ramp to distance and speed', 'Two Fourier transforms, and what limits the detail'],
      ['A3.G8', 'Combining alarms with probabilities', 'Thresholds, and Bayes instead of “or” and “and”'],
      ['A3.G9', 'Touch: calibrating the wrist, shape from colours', 'Finding the weight of the hand; three lamps, one surface'],
      ['A3.G10', 'Satellites and radio: equations, geometry, clocks', 'Least squares, DOP, whole waves, two-way ranging'],
    ],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need vectors, matrices and derivatives (A0, A2).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide. Part 2 of A3 continues with A3.G11.`,
  );

  // ──────────────── G1
  s = D.deep(
    'A3.G1',
    'Text left',
    'Four states, and a test for lost counts',
    [
      'After this item you can write an encoder program that notices its own mistakes, and get a smooth speed from it.',
      'A and B together have four states. Turning left goes round the circle 00, 10, 11, 01. Each step is one count.',
      'A jump across the circle, for example from 00 to 11, is impossible for the disc. If the program sees one, **at least one count was lost**.',
      'The table in the code has 16 entries, one for each pair “old state, new state”.',
    ],
    `QUADRATURE AS A STATE MACHINE
state = 2 A + B. The index is 4 x old + new. Four entries are +1, four are -1, four are 0 (no change), four are impossible.

Check one entry with the class: old = 00 (0), new = 10 (2): index 2, entry +1.

BEFORE THE LOOP: count = 0, invalid = 0, and old = the state at the start.

LIMIT: this finds a jump of two steps, but not how many counts were lost, and a disturbance on the cable looks the same. After three missed steps the program sees one step in the wrong direction and does not notice. So the program must look often enough. A wheel with radius 33 mm at 1 m/s turns 4.8 times per second; with 4,096 counts per turn that is 19,800 counts per second, one every 51 microseconds. This is why microcontrollers have a counter circuit for encoders.

The right half of the picture belongs to the slide after the next one.`,
  );
  D.img(s, A + 'A3_part1_G1_four_states.png', 5.7, 1.35, 7.03, 3.63, 'Four states of an encoder on a circle with counts plus one and minus one, impossible diagonals; beside it two curves of a speed calculated from counts');
  D.code(s, 'X = None                   # impossible\nSTEP = [ 0, -1, +1,  X,    +1,  0,  X, -1,\n        -1,  X,  0, +1,     X, +1, -1,  0]\nstep = STEP[4*old + new]   # old, new = 2*A + B\nif step is X: invalid += 1\nelse:         count += step\nold = new', 5.7, 5.08, 7.03, 1.64, 12);

  s = D.deep(
    'A3.G1',
    'Text left',
    'Gray code: neighbours differ in one ring',
    [
      'An absolute disc has one light sensor per ring. They never switch at exactly the same moment.',
      'With ordinary binary numbers the step from 7 to 8 changes **all four** rings: 0111 becomes 1000. For a short time any number from 0 to 15 can appear.',
      'In Gray code only **one** ring changes. While it switches, the disc reads 7 or 8, and nothing else.',
      'The conversion is short in both directions.',
    ],
    `GRAY CODE
gray = b XOR (b shifted right by one).
Example: b = 7 = 0111, shifted 0011, XOR gives 0100. b = 8 = 1000, shifted 0100, XOR gives 1100. Only the first digit differs.

Back: b = 0; while gray: b ^= gray; gray >>= 1.

With n rings the disc has 2^n fields. 12 rings give 4,096 fields of 0.088 degrees. Real absolute encoders for robot joints often use a magnetic or an optical track with a long number sequence instead of many rings; the idea "a unique pattern at every angle" is the same.

Last and first field also differ in one ring only, so the code closes around the disc.`,
  );
  await fig(s, A + 'A3_part1_slide08_topic1_discs.png', 'Two encoder discs: one ring of equal slots, and four rings with a Gray code pattern', {});
  D.table(
    s,
    [
      ['Number', 'Binary', 'Gray code'],
      ['7', '0111', '0100'],
      ['8', '[[a|1000]]', '[[a|1]]100'],
    ],
    { x: 5.7, y: 4.6, w: 3.4, colW: [1.0, 1.15, 1.25], fs: 16, rowH: [0.42, 0.45, 0.45] },
  );
  D.code(s, 'gray = b ^ (b >> 1)\n\nb = 0\nwhile gray:\n    b ^= gray\n    gray >>= 1', 9.33, 4.6, 3.4, 1.75, 14);

  s = D.deep(
    'A3.G1',
    'Text left',
    'A speed from counts: two ways',
    [
      '**Count for a fixed time T.** With 4,096 counts per turn and T = 10 ms the result moves in steps of 0.024 turns per second. At low speed this is a staircase.',
      '**Measure the time between two counts.** At low speed this is fine and smooth. At high speed the times become too short to measure well.',
      'A common solution switches between both, or a small filter estimates angle and speed together.',
    ],
    `SPEED FROM COUNTS
N = counts per turn, Delta n = counts in the time T, Delta t = time between two counts.

One count per 10 ms = 1/4,096 turn per 0.01 s = 0.0244 turns per second = 1.46 revolutions per minute. For T = 1 ms it is ten times as much: 14.6 revolutions per minute. A short T gives a quick and coarse speed, a long T a fine and late one.

WHY IT MATTERS: a controller with a D part (A2.5) uses the speed. The staircase goes directly into the motor, and one hears it as a rough noise.

The estimation of angle and speed together is a small tracking loop (phase-locked loop) or a Kalman filter (C3).`,
  );
  D.img(s, A + 'A3_part1_G1_four_states.png', 5.7, 1.35, 7.03, 3.63, 'Right half: speed from counts in ten milliseconds moves in steps, speed from the time between two counts is smooth');
  D.card(s, 5.7, 5.15, 3.4, 1.4);
  D.eq(s, EQ + 'wcount', 5.8, 5.15, { fs: 19, w: 3.2, h: 1.0 });
  D.txt(s, 'fixed time T', { x: 5.8, y: 6.1, w: 3.2, h: 0.35, fontSize: 14, align: 'center', color: X.G });
  D.card(s, 9.33, 5.15, 3.4, 1.4);
  D.eq(s, EQ + 'wtime', 9.43, 5.15, { fs: 19, w: 3.2, h: 1.0 });
  D.txt(s, 'time between two counts', { x: 9.43, y: 6.1, w: 3.2, h: 0.35, fontSize: 14, align: 'center', color: X.G });

  // ──────────────── G2
  s = D.deep(
    'A3.G2',
    'Text top',
    'What an inertial sensor adds to the truth',
    ['After this item you can read the noise lines of a data sheet and say how wrong an angle is after a minute.'],
    `THE MODEL
omega_m, a_m: what the sensor reports. omega, a: the truth. b(t): offset that wanders slowly. n(t): white noise. R: orientation of the sensor, g: gravity.

The minus sign in a - g: an accelerometer at rest feels the push of the table upwards.

This is the model that filters and camera-inertial systems use (C3, C4). The offsets are part of their unknowns.

What is left out here: scale errors (a turn of 100 degrees is reported as 101), axes that are not exactly at right angles, and the influence of vibration. Part 2 calibrates the scale (A3.5).

The wandering offset (below 2 degrees per hour) is from the short product sheet of the manufacturer. It is a typical value from a statistical test, no guarantee, and no constant error. The 0.03 degrees only show the size: 2 degrees per hour for one minute. In the simulation of the next slides, where this error really wanders (flicker noise), the angle after one minute is wrong by 0.06 degrees (standard deviation).`,
  );
  D.card(s, 0.6, 1.95, 12.13, 1.05);
  D.eq(s, EQ + 'imu', 0.8, 1.95, { fs: 22, w: 11.7, h: 1.05 });
  D.table(
    s,
    [
      ['Part of the error', 'Data sheet of the BMI088 gyroscope', 'Angle error after one minute'],
      ['**Offset** after switching on', 'up to 1 °/s', '60°'],
      ['**Offset** when it becomes 10 °C warmer', '0.015 °/s for each °C', '9°'],
      ['**White noise**', '0.014 °/s per √Hz', '0.08°'],
      ['**Wandering offset** (at constant temperature)', 'below 2 °/h', '0.03° if it stayed at 2 °/h'],
    ],
    { x: 0.6, y: 3.2, w: 12.13, colW: [4.9, 4.2, 3.03], fs: 17, rowH: [0.48, 0.52, 0.52, 0.52, 0.52] },
  );
  D.txt(s, '**Order of work:** first subtract the offset at rest, then care about temperature. Noise matters little in a minute.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 17.5 });
  src(s, `${cites('bmi088_datasheet')}. Wandering offset: ${cites('bmi088_flyer')}. December 2026. Last column: our calculation.`, 0.6, 6.62);

  s = D.deep(
    'A3.G2',
    'Text left',
    'White noise grows with the square root of time',
    [
      'Noise is different in each measurement, and positive and negative errors partly cancel. So the angle error grows slowly, with √t.',
      'The data sheet gives the **noise density**, 0.014 °/s per √Hz. Divided by √2 it is **N** = 0.010. So the error is 0.01° after one second and 0.08° after a minute.',
      'A constant offset does not cancel. It grows with t in the angle, and with t² in the position.',
      'For the position from an accelerometer, the noise part grows with t to the power of 1.5.',
    ],
    `RANDOM WALK
Angle error (one standard deviation) = N x sqrt(t). 0.010 x sqrt(60) = 0.077 degrees.

WHY THE ROOT OF 2? The data sheet counts only positive frequencies: 0.014 x sqrt(50 Hz) = 0.1 degrees per second of noise at a bandwidth of 50 Hz. The formula for the sum counts positive and negative ones, so half of the density belongs to each. Many programs and papers leave this factor out and get 0.11 degrees. If a value is called "angle random walk", it is already N.

UNITS: degrees per second per root hertz is the same as degrees per root second.

ACCELEROMETER of the same chip: 160 micro-g per root hertz for x and y. Divided by the root of 2: 113 micro-g = 0.00111 m/s² per root hertz. Position error = N x sqrt(t³/3) = 0.30 m after a minute. The offset of 20 thousandths of g gives 353 m in the same time. So the offset matters most. A wrong tilt matters, too, because a part of gravity then looks like a movement: 1 degree of tilt gives 0.171 m/s² and 8.6 m after ten seconds.

IN A FILTER: with a sampling time dt, the noise of one gyroscope sample has the standard deviation N / sqrt(dt); its contribution to the angle in one step is N x sqrt(dt).`,
  );
  {
    const xs = [];
    for (let t = 0; t <= 60.001; t += 0.5) xs.push(t);
    lines(s, xs, [['White noise', xs.map((t) => (0.014 / Math.SQRT2) * Math.sqrt(t)), 's'], ['Offset of 0.005 °/s left after subtracting', xs.map((t) => 0.005 * t), 'a']], 5.7, 1.35, 7.03, 3.9, {
      title: 'Error of the angle, in degrees', xt: 'Time (s)', xu: 10, xf: '0', lo: 0, hi: 0.3, unit: 0.05, fmt: '0.00',
      alt: 'Two curves: the error from white noise flattens and reaches 0.08 degrees after a minute, the error from a small remaining offset is a straight line and reaches 0.3 degrees',
    });
  }
  formula(s, EQ + 'arw', '**t** time, **σ** standard deviation of the angle. An offset of 0.005 °/s overtakes the noise after 4 seconds.', 5.7, 5.4, 7.03, 1.15, { split: 2.4, fs: 22, size: 15 });

  s = D.deep(
    'A3.G2',
    'Text left',
    'The Allan deviation shows both in one plot',
    [
      'Let the sensor lie still for hours. Cut the record into pieces of length τ, take the average of each piece, and look at the difference between neighbours.',
      '**Short pieces:** noise dominates. The curve falls with slope −½. Read N at τ = 1 s: 0.010.',
      '**Long pieces:** the offset itself wanders. The curve becomes flat and rises.',
      'The lowest point says how long averaging helps: in this simulation about 26 minutes.',
    ],
    `ALLAN DEVIATION
Developed by David Allan in 1966 for clocks, later used for inertial sensors (El-Sheimy and others, 2008).

THE PICTURE: a simulated gyroscope with the noise of the BMI088, 100 hours at one value per second. At 1 s one reads N = 0.010 degrees per second. The lowest point is 1.8 degrees per hour at about 1,600 seconds (26 minutes). With other random numbers it moves by some minutes: only few long pieces fit into 100 hours.

The number "bias instability" in data sheets is read from the flat part. It is the best that the sensor can do at constant temperature on a table. In a robot that becomes warm it is much worse. A robot that measures its offset after switching on needs only some seconds of rest.

HOMEWORK: record your phone for two hours with phyphox and compute the curve. The simple version, with pieces that do not overlap (our picture uses overlapping pieces, which gives a smoother curve):

for m in lengths: means = w[:n//m*m].reshape(-1, m).mean(1); adev = sqrt(0.5 * mean(diff(means)**2))`,
  );
  await fig(s, A + 'A3_part1_G2_allan.png', 'Allan deviation of a gyroscope over the averaging time, both axes logarithmic: falling with slope minus one half, flat, and rising', {});
  formula(s, EQ + 'allan', 'Half the mean squared difference of neighbouring averages.', 5.7, 5.45, 7.03, 1.1, { split: 4.1, fs: 18, size: 15 });
  src(s, `Method: ${cites('elsheimy2008')}. Simulated sensor with values from ${cites('bmi088_datasheet')}.`, 5.7, 6.65, 7.03);

  // ──────────────── G3
  s = D.deep(
    'A3.G3',
    'Text left',
    'One line of code is two filters that add up to one',
    [
      'After this item you can choose the weights of the filter on purpose.',
      'The accelerometer goes through a **low-pass** filter: slow changes pass. The sum of the gyroscope goes through a **high-pass** filter: quick changes pass. Together they add up to exactly 1: nothing is lost and nothing counts twice. Hence the name.',
      'The border between slow and quick is the **time constant τ**. The weights 0.99 and 0.01 at 100 Hz mean τ of about one second.',
    ],
    `THE FREQUENCY VIEW
theta_acc is the tilt from the accelerometer, omega_gyro the turning speed, s the variable of the Laplace transform. 1/s means "added up over time". 1/(1+tau s) + tau s/(1+tau s) = 1.

THE LEFT HALF of the picture shows the size of each part. The formulas add up to 1, the drawn sizes do not: where the curves cross, each has the size 0.71. The two parts are then shifted against each other in time, so that the sum is still 1. The crossing lies at 1/(2 pi tau) = 0.16 swings per second, one swing in about 6 seconds.

alpha = tau / (tau + dt). With alpha = 0.99 and dt = 0.01 s: tau = 0.99 s.

THE RIGHT HALF of the picture: the error of the result for different time constants, in the simulation of the main slide.
Short tau: pushes on the accelerometer get through. Long tau: the offset of the gyroscope gets through; it leaves a constant error of about offset x tau.
With an offset of 1 degree per second the best tau is about 1 s (error 2.6 degrees). If one first subtracts the offset until 0.05 degrees per second remain, the best tau is about 12 s (error 1.1 degrees).

So first improve the offset, then the filter.`,
  );
  await fig(s, A + 'A3_part1_G3_two_filters.png', 'Left: size of the low-pass and of the high-pass part over the frequency, they cross at 0.16 swings per second. Right: error over the time constant for a large and a small offset of the gyroscope', {});
  D.card(s, 5.7, 5.1, 7.03, 1.5);
  D.eq(s, EQ + 'cf', 5.8, 5.1, { fs: 17, w: 6.8, h: 0.85 });
  D.eq(s, EQ + 'tau', 5.8, 5.9, { fs: 15, w: 6.8, h: 0.65 });

  s = D.deep(
    'A3.G3',
    'Text left',
    'A better filter learns the offset',
    [
      'The simple filter leaves a constant error: offset times τ. It can be removed with one more line.',
      'If the accelerometer says “more” again and again, the gyroscope must have an offset. So the difference is **added up slowly** and becomes the estimate of the offset.',
      'This is a PI controller for the tilt (A2.5), known as the **Mahony filter**. Many small drones fly with it, in three dimensions and with rotation matrices or quaternions.',
    ],
    `THE MAHONY FILTER, IN THE PLANE
theta hat: estimated tilt, b hat: estimated offset, k_P and k_I: two positive numbers. k_P = 1/tau. k_I is much smaller.

Steady state: the difference is zero, and b hat equals the offset.

DANGER: the accelerometer is wrong while the robot accelerates. During a long acceleration (a car, a plane in a curve) the filter learns a wrong offset. Therefore good programs switch the correction off when the length of the measured acceleration is far from 1 g.

HEADING: gravity says nothing about the turn around the vertical axis. For this one needs a compass, wheels, a camera or satellites. An IMU alone drifts in yaw, always.

KALMAN: the Kalman filter has the same form with these two unknowns, and it calculates k_P and k_I from the noise of the two sensors (C3).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.0);
  D.eq(s, EQ + 'mahony1', 5.9, 1.4, { fs: 22, w: 6.6, h: 1.0 });
  D.eq(s, EQ + 'mahony2', 5.9, 2.3, { fs: 22, w: 6.6, h: 0.95 });
  D.code(s, 'tilt, b = 0.0, 0.0\nwhile True:\n    w, a = read_gyro(), tilt_from_accelerometer()\n    e = a - tilt\n    b    -= KI * e * dt            # learn offset\n    tilt += (w - b + KP * e) * dt  # and turn', 5.7, 3.55, 7.03, 2.0, 15);
  D.txt(s, 'Example: KP = 1 per second, KI = 0.1 per second².', { x: 5.7, y: 5.75, w: 7.03, h: 0.4, fontSize: 16 });
  src(s, `${cites('mahony2008')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G4
  s = D.deep(
    'A3.G4',
    'Text left',
    'The momentum observer: a torque without a sensor',
    [
      'After this item you can estimate the torque of a contact from the motor current and the encoder.',
      'The simple way, “measured minus expected torque”, needs the acceleration. That means differentiating the encoder twice, and it is very noisy.',
      'The **momentum** p of the arm needs only the speed. Its change must come from the motor, from gravity and friction, or from **outside**.',
      'The observer adds up what is known. What is left over, **r**, follows the torque from outside.',
    ],
    `THE IDEA
De Luca, Albu-Schäffer, Haddadin and Hirzinger, 2006; overview by Haddadin, De Luca and Albu-Schäffer, 2017.

THE PICTURE: one joint. A hand pushes with 4 Nm. With K = 100 per second the estimate follows quickly, with K = 20 per second slowly. If the alarm level is 1.5 Nm, the alarm comes after 4 ms and after 20 ms. This is the time until the program knows it. The arm needs more time until it stands, and such an alarm is no protection for people (slide 22). (Pushing back means a negative torque in this picture.)

K is the only number to choose. Large K: quick and noisy. Small K: slow and smooth. It is the low-pass filter of A3.G3 again, with time constant 1/K.

Sum up to the direction of the contact: for an arm with several joints r is a vector. Contact at link 3 changes only r1, r2 and r3. So the last joint with a large r is a clue to the link that was touched. It is no proof: a force whose line passes through the axis of joint 3 gives no torque there.`,
  );
  await fig(s, A + 'A3_part1_G4_observer.png', 'Estimated outside torque over time for two values of K; the larger K follows faster; a wrong gravity model leaves a small constant error', {
    key: '**K** decides how quickly the estimate follows, and how much noise passes.',
  });
  src(s, `${cites('deluca2006', 'haddadin2017')}. Picture: our simulation.`, 5.7, 6.65, 7.03);

  s = D.deep(
    'A3.G4',
    'Text top',
    'The equations, and where they fail',
    ['The arm obeys the first line. The observer computes the second one with numbers that the robot has. Together they give the third.'],
    `THE DERIVATION
Equation of motion: M(q) q'' + C(q,q') q' + g(q) + tau_f = tau + tau_ext. With p = M q' and M' = C + C^T one gets the first line.

q joint angles, M mass matrix, C centrifugal and Coriolis terms, g gravity, tau_f friction, tau motor torque, tau_ext torque from outside (what we look for), r the estimate.

The second line contains no acceleration. The third line follows by differentiating: a first-order low-pass for each joint.

WHERE IT FAILS
A model error looks like a contact. In the simulation the mass is wrong by 5 per cent, and r stays at -0.17 Nm without any contact. The alarm level must be above all such errors. Friction in the gear is usually the largest part, and it changes with temperature.

With a torque sensor behind the gear, tau is measured there and the friction of the motor side drops out. This is how sensitive arms can work with much lower levels. Lower levels make the alarm earlier, not certain.`,
  );
  [['mom', 2.15], ['obs', 3.2], ['obs2', 4.25]].forEach(([e, y]) => {
    D.card(s, 0.6, y, 12.13, 0.92);
    D.eq(s, EQ + e, 0.8, y, { fs: 21, w: 11.7, h: 0.92 });
  });
  D.txt(s, ['**p** momentum, **M** masses, **C** centrifugal terms, **g** gravity, **K** a gain per second', '**τ** torque of the motor; with index f: friction; with index ext: from outside. [[s|r]] is the estimate of it'], { x: 0.6, y: 5.3, w: 7.2, h: 1.0, fontSize: 15.5, paraSpaceAfter: 3 });
  D.card(s, 8.0, 5.35, 4.73, 1.15);
  D.txt(s, '**It fails** when the model is wrong: friction and unknown loads look like a contact.', { x: 8.2, y: 5.35, w: 4.35, h: 1.15, fontSize: 16, valign: 'middle' });

  // ──────────────── G5
  s = D.deep(
    'A3.G5',
    'Text top',
    'Four principles of depth cameras',
    ['After this item you can choose the kind of depth camera for a place. All four deliver the same kind of picture.'],
    `FOUR KINDS
PASSIVE STEREO: two ordinary cameras. Needs a pattern on the surfaces.
ACTIVE STEREO: the same, plus a projector of infrared dots. The RealSense D435i works like this. Outdoors the dots are washed out, but then the sun lights up the texture.
STRUCTURED LIGHT: the projector replaces the second eye. The first Kinect (2010) worked like this. It brought depth pictures to robotics at the price of a toy (Zhang 2012).
TIME OF FLIGHT: either a flash and a stopwatch per pixel, or light that is modulated and a measurement of its phase (third slide of this item).

SEVERAL CAMERAS in one room: passive stereo does not care. Dots of other cameras rather help active stereo. A structured-light camera is disturbed by a foreign pattern, and a time-of-flight camera by foreign light of the same frequency.

GLASS, mirrors, shiny metal and black velvet are difficult for all four.

The table shows tendencies. The data sheet has the numbers of one product.`,
  );
  D.table(
    s,
    [
      ['Kind', 'How it works', 'Strong', 'Weak'],
      ['**Passive stereo**', 'Two cameras, find the same point', 'Sunlight, large distances', 'Darkness, white walls'],
      ['**Active stereo**', 'The same, plus projected infrared dots', 'White walls, darkness', 'In the sun the dots disappear'],
      ['**Structured light**', 'One camera, one projector with a known pattern', 'Fine detail indoors', 'Sunlight, foreign patterns'],
      ['**Time of flight**', 'Own light; each pixel measures the travel time', 'White walls, darkness, small size', 'Sunlight, corners (light bounces twice)'],
    ],
    { x: 0.6, y: 2.2, w: 12.13, colW: [2.3, 4.0, 2.83, 3.0], fs: 16.5, rowH: [0.46, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'Glass, mirrors, shiny metal and black velvet are difficult for all of them.', { x: 0.6, y: 5.85, w: 12.1, h: 0.4, fontSize: 17.5, bold: true });
  src(s, `Active stereo: ${cites('keselman2017')}. Structured light: ${cites('zhang2012')}. Time of flight: ${cites('foix2011')}.`, 0.6, 6.55);

  s = D.deep(
    'A3.G5',
    'Text left',
    'Why the error of stereo grows with the square',
    [
      'The distance is z = f b / d. How much does z change when d is wrong by a little? The derivative says it.',
      'Replace d by f b / z, and z appears **squared**.',
      'The formula also shows what a designer can do: a larger distance b between the lenses, a longer focal length f, or better matching (smaller σ of the shift).',
      'Each of them costs something: a blind zone nearby, a narrow view, more computing.',
    ],
    `ERROR PROPAGATION
sigma_d is the error of the shift in pixels (0.25 in our example), sigma_z the error of the distance.

With f = 700 pixels and b = 0.12 m: 0.3 cm at 1 m, 1.2 cm at 2 m, 4.8 cm at 4 m, 19 cm at 8 m.

For large errors the straight-line approximation is not enough: the shift is symmetric around its mean, but the distance is not. Far away the errors towards "too far" are larger than towards "too near". Programs that build maps therefore often work with 1/z (inverse depth), where the error is nearly symmetric.

THE BLIND ZONE: the search for the shift ends at a largest value. With 128 pixels as the limit, everything nearer than 84/128 = 0.66 m has no answer.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, EQ + 'dz', 5.8, 1.35, { fs: 18, w: 6.83, h: 1.35 });
  D.table(
    s,
    [
      ['Distance', 'Shift', 'Error for ¼ pixel'],
      ['1 m', '84 pixels', '0.3 cm'],
      ['2 m', '42 pixels', '1.2 cm'],
      ['4 m', '21 pixels', '4.8 cm'],
      ['8 m', '10.5 pixels', '19 cm'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.1, 2.3, 2.63], fs: 17, rowH: [0.46, 0.5, 0.5, 0.5, 0.5] },
  );
  D.card(s, 5.7, 5.65, 7.03, 0.95);
  D.txt(s, 'Each doubling of the distance halves the shift and multiplies the error by four.', { x: 5.95, y: 5.65, w: 6.55, h: 0.95, fontSize: 17, valign: 'middle' });

  s = D.deep(
    'A3.G5',
    'Text left',
    'Time of flight with waves: exact, but it repeats',
    [
      'Many cameras do not time a flash. Their lamp becomes brighter and darker many million times per second, and each pixel measures how far the returning wave is **shifted** (its phase φ).',
      'After a full wave the shift starts again at zero. At 100 MHz an object at 0.5 m, 2.0 m and 3.5 m gives the same answer.',
      'Two frequencies solve this: only one distance fits both.',
      'High frequencies are fine but repeat early, low ones are coarse and repeat late.',
    ],
    `PHASE MEASUREMENT
f_m is the modulation frequency, c the speed of light, phi the phase in radians. The factor 4 pi contains the way there and back.

20 MHz: unique up to 7.5 m. 100 MHz: unique up to 1.5 m. Both together: the pair of phases repeats only after 7.5 m, and the detail is that of 100 MHz.

ERRORS
- Corners: a part of the light bounces from wall to wall and arrives later. The corner looks rounded (multipath, as with satellites).
- Edges: a pixel sees two surfaces and reports a mixture.
- Movement: the phase is computed from several pictures taken one after the other.

The same idea, a fine measurement that repeats plus something that resolves the repeats, returns with satellites: A3.G10 counts whole radio waves.`,
  );
  await fig(s, A + 'A3_part1_G5_phase.png', 'Phase over distance for two modulation frequencies: at 20 megahertz unique up to 7.5 metres, at 100 megahertz it repeats every 1.5 metres', {});
  formula(s, EQ + 'phase', '**φ** measured phase, **f** frequency of the lamp. 20 MHz: 7.5 m. 100 MHz: 1.5 m.', 5.7, 5.1, 7.03, 1.4, { split: 4.2, fs: 18, size: 15 });
  src(s, `Overview: ${cites('foix2011')}.`, 5.7, 6.6, 7.03);

  // ──────────────── G6
  s = D.deep(
    'A3.G6',
    'Text left',
    'How much light comes back',
    [
      'After this item you can explain why a data sheet names a surface with each range, and write the mistakes of a laser as a formula.',
      'A rough surface scatters the light in all directions. The part that reaches the lens falls with the **square** of the distance.',
      'It also depends on the brightness ρ of the surface and on the angle α of the beam.',
      'Data sheets give 80% for a bright surface and 10% for a dark one.',
    ],
    `THE LASER EQUATION, SHORT FORM
P_received is the received power, z the distance, rho the part of the light that is scattered back (reflectivity), alpha the angle between the beam and the normal of the surface.

This holds when the spot is smaller than the object. For a thin wire the received power falls with the third power, for a small object with the fourth, as with radar.

EXAMPLE: from 10 to 80 per cent reflectivity the power grows by a factor of 8. If only the received power counted, the range would grow by the square root of 8 = 2.8. The data sheet of the Mid-360 gives 40 m and 70 m, a factor of 1.75. So other limits play a role, for example background light. A small lesson: a formula shows the direction, the measurement gives the number.

INTENSITY: many scanners report the strength of the echo in addition. Lane markings, reflectors and foil stand out. One can use it to find a strip of foil on a glass door.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, EQ + 'lidar', 5.9, 1.35, { fs: 24, w: 6.6, h: 1.35 });
  D.table(
    s,
    [
      ['Range of one scanner', 'Surface reflects', 'Range'],
      ['Data sheet', '10%', '40 m'],
      ['Data sheet', '80%', '70 m, 1.75 times as far'],
      ['The formula alone', '8 times more light', '√8 = 2.8 times as far'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.45, 2.08, 2.5], fs: 16, rowH: [0.46, 0.5, 0.75, 0.75] },
  );
  D.card(s, 5.7, 5.6, 7.03, 0.9);
  D.txt(s, 'The formula gives the direction. The real device has more limits, for example sunlight.', { x: 5.95, y: 5.6, w: 6.55, h: 0.9, fontSize: 16.5, valign: 'middle' });
  src(s, `Range values: ${cites('livox_mid360')}, at 100,000 lux.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'A3.G6',
    'Text left',
    'One beam, two surfaces, one wrong point',
    [
      'The spot of a laser grows with the distance. At an edge it lies on the box **and** on the wall.',
      'If both are far apart, two echoes come back. A good scanner reports both, or the stronger one.',
      'If they are close together, the two echoes **melt into one**. Here the box stands at 3.0\u00a0m and the wall at 3.6\u00a0m, and the scanner reports 3.3 m, the middle of the echo. There is nothing at this place.',
      'Programs drop points that have no neighbour at a similar distance.',
    ],
    `MIXED PIXELS (left half of the picture)
Box at 3.0 m and wall at 4.6 m: two separate peaks. Wall at 3.6 m: one broad peak in the middle.

The width of a pulse decides what can be separated: a pulse of 5 nanoseconds is 1.5 m long, so there and back 0.75 m.

Tuley, Vandapel and Hebert (2005) analysed such points for a scanner with phase measurement and showed how to filter them.

In a map these points look like a thin veil behind each edge. For a robot that wants to pass a doorway they look like a post in the middle.

The simple filter: compare the angle between the line of sight and the line to the neighbouring point. If it is very small, the point is suspicious.`,
  );
  await fig(s, A + 'A3_part1_G6_returns_and_model.png', 'Left: echoes of a beam on an edge, two separate peaks or one peak in between. Right: a curve with four parts that describes the errors of a distance sensor', {
    key: 'Left half: the echo at an edge, over the distance. Below, both echoes have melted into one.',
  });
  src(s, `Such points and how to filter them: ${cites('tuley2005')}. Picture: our calculation.`, 5.7, 6.65, 7.03);

  s = D.deep(
    'A3.G6',
    'Text left',
    'A sensor model: four kinds of answers',
    [
      'A robot that compares its scan with a map must know which errors to expect. The **beam model** adds four parts:',
      '**1** a hit near the true distance, with a little noise',
      '**2** something unexpected in front, for example a person',
      '**3** no echo: the largest value',
      '**4** a random value',
      'The weights w are learned from data. Without parts 2 to 4 one person in the corridor could make the robot believe that it is lost.',
    ],
    `THE BEAM MODEL (right half of the picture)
From Thrun, Burgard, Fox: Probabilistic Robotics, chapter 6.

p(z) is the probability density of the measured distance z for one beam, when the map says what the true distance is. The four weights add up to 1.

LEARNING THE WEIGHTS: drive through a known map, collect thousands of beams, and fit the weights (expectation maximisation). The weights are different for each place: a mall at noon has a large part 2, a building with glass a large part 3 and also hits behind the glass, which this model does not contain.

INDEPENDENCE: programs multiply the values of all beams. Neighbouring beams hit the same person, so they are not independent, and the product becomes too sure. In practice one uses only some of the beams, or takes a root.

Lecture C4 uses this for finding the place in a map.`,
  );
  await fig(s, A + 'A3_part1_G6_returns_and_model.png', 'Right half: probability of a measured distance as the sum of a hit, something unexpected in front, no echo and a random value', {});
  D.card(s, 5.7, 5.15, 7.03, 1.25);
  D.eq(s, EQ + 'beam', 5.85, 5.15, { fs: 17, w: 6.73, h: 1.25 });
  src(s, `Right half of the picture. Model: ${cites('thrun2005')}, chapter 6.`, 5.7, 6.55, 7.03);

  // ──────────────── G7
  s = D.deep(
    'A3.G7',
    'Text left',
    'A rising frequency turns distance into a tone',
    [
      'After this item you can say how fine a radar sees, from three numbers in its data sheet.',
      'The radar sends a wave whose frequency **rises** (a ramp). The echo returns later. In the meantime the radar has moved on to a higher frequency.',
      'The difference between both is a constant tone, the **beat frequency**. Far objects give a high tone, near ones a low tone.',
      'A Fourier transform finds all tones at once: all distances.',
    ],
    `FMCW RADAR (frequency-modulated continuous wave)
B is the sweep of the frequency, T the duration of the ramp, z the distance, f_b the beat frequency.

EXAMPLE: B = 1 GHz in T = 50 microseconds, object at 30 m. The echo needs 0.2 microseconds. The beat frequency is 4.0 MHz. An ordinary converter can measure that; nobody has to time billionths of a second.

SPEED: the phase of the tone changes a little from ramp to ramp when the object moves (next slide). A second Fourier transform, over the ramps, gives the speed. The result is the map of the main slide.

Our picture on the main slide: 77 GHz, 1 GHz sweep, 512 ramps of 60 microseconds.`,
  );
  await fig(s, A + 'A3_part1_G7_ramps.png', 'Sent and received frequency over time: two parallel ramps, the echo is delayed; the difference is a constant beat frequency', {});
  formula(s, EQ + 'fb', '**B** sweep, **T** time of one ramp, **z** distance. 1 GHz in 50 µs, 30 m: 4 MHz.', 5.7, 5.1, 7.03, 1.4, { split: 3.95, fs: 17, size: 15 });
  src(s, `Overview: ${cites('patole2017')}.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'A3.G7',
    'Text top',
    'What limits the detail: sweep, time, antennas',
    ['Distance, speed and direction are found by three Fourier transforms: along the ramp, over many ramps, and over the antennas.'],
    `RESOLUTION
DISTANCE: c / (2B). It depends only on the sweep, not on the carrier frequency. 150 MHz: 1 m. 1 GHz: 15 cm. 4 GHz: 3.7 cm.

SPEED: from ramp to ramp the echo travels a slightly different way, and its phase turns by 4 pi v T_c / lambda. N ramps of duration T_c. In 20 ms of observation at 77 GHz: 0.10 m/s. In 31 ms (our picture): 0.063 m/s. These are the best values. The window in our picture makes the spots almost one and a half times as wide. The largest speed without confusion is lambda / (4 T_c): 19 m/s for ramps of 50 microseconds.

DIRECTION: n antennas side by side, half a wavelength apart. theta is the angle to the side, 0 is straight ahead. There it is about 2/n radians: 14 degrees with 8 antennas, 0.6 degrees with 192. To the side the row of antennas looks shorter, and the detail gets worse: at 60 degrees twice as bad, 29 and 1.2 degrees. Radars with several senders and receivers combine them to many virtual antennas (MIMO).

Compare with the laser: a fraction of a degree without effort. This is why the radar knows "how fast" and hardly "what".

"Resolution" means: two things can be separated. The distance of one single thing can be measured much more finely.`,
  );
  for (const [i, r] of [
    ['Distance', 'resz', 'Sweep B', '1 GHz: 15 cm. 4 GHz: 4 cm', X.S],
    ['Speed', 'resv', 'N ramps of time T', '20 ms at 77 GHz: 0.1 m/s', X.A],
    ['Direction', 'resa', 'n antennas in a row', 'Straight ahead (θ = 0): 8 antennas 14°, 192: 0.6°', X.T],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 2.2, 3.89, 3.6);
    D.txt(s, r[0], { x: x + 0.2, y: 2.35, w: 3.5, h: 0.45, fontSize: 20, bold: true, color: r[4], align: 'center' });
    D.eq(s, EQ + r[1], x + 0.2, 2.9, { fs: 26, w: 3.5, h: 1.2 });
    D.txt(s, ['**' + r[2] + '**', r[3]], { x: x + 0.2, y: 4.3, w: 3.5, h: 1.2, fontSize: 17, align: 'center', paraSpaceAfter: 4 });
  }
  D.txt(s, 'Smaller is finer. Each value says when two things can be told apart. **λ** is the wavelength, 3.9 mm at 77 GHz.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 17 });

  // ──────────────── G8
  s = D.deep(
    'A3.G8',
    'Text left',
    'Moving the threshold moves both errors',
    [
      'After this item you can compare alarm rules with numbers.',
      'One sensor: noise around 0, an object around 2, threshold 1. It finds 84% of the objects and gives 16% false alarms. Another threshold moves along the **curve**.',
      '**“Or”** and **“and”** with two such sensors are two single points.',
      'Adding both strengths before the threshold gives a better curve: at 16% false alarms it finds 97%.',
      'So keep the numbers as long as possible, and decide late.',
    ],
    `ROC CURVE (receiver operating characteristic)
To the right: false alarms. Upwards: objects found. A perfect sensor sits in the upper left corner. Fawcett (2006) is a good introduction.

THE NUMBERS: both sensors have normal noise with standard deviation 1. Empty: mean 0. Object: mean 2.
One sensor with threshold 1: false alarms 15.9 per cent, found 84.1 per cent.
"Or": 29 per cent and 97.5 per cent. "And": 2.5 per cent and 71 per cent.
Sum of both signals: the object stands at 4, the noise is sqrt(2). At 15.9 per cent false alarms it finds 96.6 per cent.

This holds for independent noise and for objects that both sensors can see. For a glass door the laser has no signal at all, and "or" is the right idea: a model of the situation is part of the decision.

IN MACHINE LEARNING the same: combining the inputs of two networks (early fusion) or their yes/no answers (late fusion).`,
  );
  await fig(s, A + 'A3_part1_G8_threshold.png', 'Left: two bell curves with a threshold. Right: found objects over false alarms for one sensor, for or, for and, and for the sum of both', {
    key: 'A threshold is a choice between two kinds of mistakes. More information moves the whole curve.',
  });
  src(s, `Introduction: ${cites('fawcett2006')}. Picture: our calculation.`, 5.7, 6.65, 7.03);

  s = D.deep(
    'A3.G8',
    'Text top',
    'Bayes: each sensor multiplies the odds',
    ['Two sensors are combined by one multiplication each. This holds if their errors are independent, both when an object is there and when none is.'],
    `ODDS
Odds = probability of yes divided by probability of no. 1 per cent is 1 to 99.

z1 and z2 are the measurements. P(z | object) is the probability of this measurement when an object is there. The fraction is called likelihood ratio.

The same sensors as on the slide before, each only with its yes or no: P(alarm | object) / P(alarm | free) = 0.841 / 0.159 = 5.3. Each alarm multiplies the odds by 5.3. The table follows from this.

A silent sensor multiplies by 0.159 / 0.841 = 0.19.

WHY THE START MATTERS: objects are rare. After one alarm it is still a false alarm in 95 of 100 cases. This is no contradiction to the 16 per cent of false alarms: 16 of 100 free cases give an alarm, and there are 99 times more free cases. A robot that brakes at the first alarm brakes for nothing most of the time, and that may be right: it depends on the cost of both mistakes.

INDEPENDENT? Two lasers in front of a glass door are both silent for the same reason. If one multiplies their answers, the robot becomes very sure and is wrong. This is the mathematical version of "sensors must fail differently".

In lecture C4 each cell of a map stores its odds (as a logarithm, so that multiplying becomes adding).`,
  );
  D.card(s, 0.6, 1.95, 12.13, 1.75);
  D.eq(s, EQ + 'bayes', 0.8, 1.95, { fs: 19, w: 11.7, h: 1.75 });
  D.table(
    s,
    [
      ['Example: an object is there in 1 of 100 cases', 'Probability of an object'],
      ['Before any measurement', '1%'],
      ['One alarm', '5%'],
      ['Two alarms, independent sensors', '22%'],
      ['Three alarms, independent sensors', '60%'],
    ],
    { x: 0.6, y: 3.9, w: 7.4, colW: [4.9, 2.5], fs: 16.5, rowH: [0.46, 0.44, 0.44, 0.44, 0.44] },
  );
  D.card(s, 8.25, 3.9, 4.48, 2.25);
  D.txt(s, ['**Two lasers before a glass door**', 'are both silent for the same reason. They are not independent, and the product makes the robot sure of something wrong.'], { x: 8.5, y: 3.9, w: 4.0, h: 2.25, fontSize: 16.5, valign: 'middle', paraSpaceAfter: 5 });
  src(s, 'Each alarm: 84% if an object is there, 16% if not (sensor of the slide before). Our calculation.', 0.6, 6.5);

  // ──────────────── G9
  s = D.deep(
    'A3.G9',
    'Text left',
    'The robot weighs its own hand',
    [
      'After this item you can subtract the weight of a resting hand in any orientation.',
      'The sensor reports the weight of the hand, turned into its own axes, plus an offset. Ten numbers are unknown.',
      'Turn the hand into six or more different orientations and hold it still. Each gives six equations. **Least squares** gives the ten numbers.',
      'From then on, measured minus calculated is the contact.',
    ],
    `CALIBRATING A WRIST SENSOR
F and M: measured force and torque. R: orientation of the sensor in the world, known from the forward kinematics (A2.2). R transposed turns gravity into the axes of the sensor. F0, M0: offsets.

Solve in two steps, both linear. First F: unknown m and F0 (4 numbers). Then M: unknown c and M0 (6 numbers), with the weight already known.

TYPICAL MISTAKES
- All orientations similar: the equations are nearly the same, and c becomes wrong. Turn the hand upside down as well.
- A cable that pulls at the hand. Its force changes with the posture and is not in the model.
- Temperature: strain gauges drift. Many programs set the sensor to zero directly before each contact.
- Moving hand: the formula on the slide is for a hand at rest. If the hand accelerates with a, its part of the force is R transposed times m (g - a), and turning adds more torques. So measure at rest.

The same method finds mass and centre of an unknown object in the hand: do it once with and once without the object. That is the hammer of the main slide.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, EQ + 'grav', 5.8, 1.35, { fs: 18, w: 6.83, h: 1.35 });
  D.table(
    s,
    [
      ['Symbol', 'Meaning', 'Known?'],
      ['F, M', 'force and torque', 'measured'],
      ['R', 'orientation of the sensor', 'from the joint angles'],
      ['m, c', 'mass and centre of the hand', 'unknown, 1 + 3'],
      ['F₀, M₀', 'offsets of the sensor', 'unknown, 3 + 3'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.1, 3.5, 2.43], fs: 16, rowH: [0.46, 0.55, 0.55, 0.55, 0.55] },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, 'g is gravity as an arrow that points down, in the world.', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 16, valign: 'middle' });

  s = D.deep(
    'A3.G9',
    'Text left',
    'Three lamps, one surface',
    [
      'How does a gel finger calculate a shape from colours? Red, green and blue lamps shine from three sides.',
      'The brightness in each colour depends on the angle between the lamp and the surface. Three brightness values give the direction n in which each point of the surface faces.',
      'From n follow the slopes in x and y. Adding up the slopes gives the **height**.',
      'In our simulation a nut is pressed in by 0.6 mm. With 1% noise the height is found again, with an average error (RMS) below a thousandth of a millimetre.',
    ],
    `PHOTOMETRIC STEREO
Woodham, 1980. For a matt surface: I_i = rho l_i . n. I_i: brightness under lamp i, l_i: direction of the lamp, n: normal of the surface, rho: how bright the surface is. Three lamps, one 3 x 3 matrix L.

FROM SLOPES TO HEIGHT: solve the Poisson equation, in practice with a fast Fourier transform. With noise the slopes of neighbouring points contradict each other a little; the Fourier solution is the best fit.

OUR SIMULATION is ideal: matt surface, known lamps, no shadows, noise 1 per cent. The error of the height is 0.0007 mm (root mean square), at single points up to 0.004 mm. We assume that the border of the gel is flat. Real fingers are not so perfect. Lamps are near and not equally bright, the gel shines, steep edges lie in the shadow. So one presses a ball of known size into the gel at many places and stores a table from colour to slope. Published sensors for fingers resolve 0.03 to 0.1 mm (Yuan and others, 2017).

Today a small neural network often replaces the table.`,
  );
  await fig(s, A + 'A3_part1_G9_shape_from_colours.png', 'Left the colours of a pressed nut, middle the slopes, right the calculated height with a profile', {});
  D.card(s, 5.7, 4.65, 3.75, 1.9);
  D.eq(s, EQ + 'photo', 5.75, 4.65, { fs: 14, w: 3.65, h: 1.9 });
  D.card(s, 9.6, 4.65, 3.13, 1.9);
  D.eq(s, EQ + 'slope', 9.65, 4.65, { fs: 14, w: 3.03, h: 1.05 });
  D.txt(s, 'h height, l lamps, I brightness, ρ of the gel', { x: 9.75, y: 5.65, w: 2.85, h: 0.8, fontSize: 14, align: 'center' });
  src(s, `${cites('woodham1980', 'yuan2017')}. Picture: our simulation.`, 5.7, 6.65, 7.03);

  // ──────────────── G10
  s = D.deep(
    'A3.G10',
    'Text left',
    'Four unknowns: the equation of a satellite receiver',
    [
      'After this item you can write a small program that finds a position from satellite distances.',
      'The measured distance ρ to satellite i is the true distance plus the clock error. It is called **pseudorange**.',
      'Guess a place, compare calculated and measured distances, correct, repeat. This is Newton’s method, as in the inverse kinematics (A2.3). The centre of the Earth is a good enough first guess.',
      'More than four satellites: least squares.',
    ],
    `THE EQUATION
x, y, z: place of the receiver. x_i, y_i, z_i: place of satellite i, from its message. c: speed of light. delta t: error of the receiver's clock. e_i: arrow of length 1 from the receiver to satellite i. H: one row per satellite.

One step: (1) distances and arrows for the present guess, (2) Delta rho = measured minus calculated, (3) solve for Delta x (three coordinates and c times delta t), (4) add it. Four or five steps are enough, because the satellites are far away and the equation is almost linear.

SIGN: c delta t is positive when the clock of the receiver is ahead. Then all distances look too long.

A LARGER VIEW: "unknown place plus unknown offset, more equations than unknowns, solve by least squares" is the pattern of calibration (A3.5), of maps (C4) and of many other problems in robotics.

Before this step a receiver corrects the clocks of the satellites (they are included in the message, with the effects of relativity) and the delay in the air.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, EQ + 'rho', 5.8, 1.35, { fs: 17, w: 6.83, h: 1.35 });
  D.card(s, 5.7, 2.85, 7.03, 1.15);
  D.eq(s, EQ + 'lsq', 5.8, 2.85, { fs: 19, w: 3.9, h: 1.15 });
  D.eq(s, EQ + 'hrow', 9.8, 2.85, { fs: 17, w: 2.85, h: 1.15 });
  D.code(s, 'x = np.zeros(4)                 # place and c*dt\nfor k in range(6):\n    d = np.linalg.norm(sat - x[:3], axis=1)\n    e = (sat - x[:3]) / d[:, None]\n    H = np.c_[-e, np.ones(len(sat))]\n    x += np.linalg.lstsq(H, rho - (d + x[3]))[0]', 5.7, 4.2, 7.03, 1.95, 14.5);
  src(s, `Textbook: ${cites('teunissen2017')}. sat: one row per satellite, rho: measured distances.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'A3.G10',
    'Text left',
    'DOP: geometry as a number',
    [
      'The matrix H contains only directions. So one can calculate how the positions of the satellites enlarge the error, before measuring anything.',
      '**Open sky:** the error of one distance is multiplied by 0.6 to the east, 0.7 to the north and 2.0 upwards.',
      '**Street** from south to north: 1.2 along the street, 7.0 across it.',
      'The height is worst in the open sky, because no satellite stands below us.',
    ],
    `DILUTION OF PRECISION
Q = (H^T H)^-1, for four unknowns a 4 x 4 matrix. For "east, north, up" the arrows in H must be written in these directions, not in the axes of the Earth of the last slide. The formula also assumes that all distances have independent errors of the same size. HDOP = sqrt(Q11 + Q22), here 0.95 for the open sky. VDOP = sqrt(Q33). sigma_rho is the error of one distance.

In the street of our example HDOP is 7.1. An error of 3 m per distance becomes 21 m across the street, and that is without any detour.

WHY THE HEIGHT IS BAD: moving up makes all distances shorter, because all satellites are above. A clock that is ahead makes all of them longer. The two can nearly cancel each other, so the receiver can hardly tell them apart. What separates the two is that the satellites stand at different heights in the sky: moving up changes the distance to a high satellite much and to a low one little, the clock changes both in the same way. If all stood at the same height, high or low, the receiver could not separate them at all. Most satellites stand high, so the low ones are valuable: without those below 40 degrees the factor for the height in our open sky grows from 2.0 to 5.4. (Their signals take the longest way through the air, so they are also the worst ones.)

THE COMMON FORM: Q is the inverse of the information matrix. The ellipse of an arm near a singularity (A2.G10) and the long area of two flat crossing bands are the same mathematics.

In narrow streets a model of the buildings helps: which satellites can be visible from which side of the street? (shadow matching, Groves 2011).`,
  );
  await fig(s, A + 'A3_part1_G10_sky.png', 'Two maps of the sky with satellites: open sky with satellites in all directions, and a street in which only a strip from north to south is visible', {});
  formula(s, EQ + 'dopeq', '**σ** with index ρ: error of one distance. Other directions in the same way.', 5.7, 5.1, 7.03, 1.4, { split: 4.35, fs: 17, size: 15 });
  src(s, `Our calculation. Buildings as a help: ${cites('groves2011')}.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'A3.G10',
    'Text left',
    'RTK: find the whole number of waves',
    [
      'A receiver can measure the phase φ of the radio wave to a few millimetres. But it can only count on from the moment when it begins. For each satellite a **whole number** N stays unknown.',
      'Two satellites leave many candidates: in the picture 19 places within half a metre. A third satellite leaves 5, if 2 cm of error are allowed.',
      'With more satellites, two frequencies and some time, only one place fits: the receiver reports **fix**. Before that it reports **float**.',
      'The base removes the errors that both receivers share.',
    ],
    `CARRIER PHASE
lambda = 19.03 cm for the GPS frequency L1 (1575.42 MHz). phi_i: the phase in waves, counted on by the receiver as long as the signal does not break off. N_i: a whole number with a sign, unknown, that belongs to the start of this count. It stays the same while the count goes on.
EXAMPLE without other errors: the satellite is 10.25 waves away. The receiver sees only the part 0.25 and begins its count there. 0.25 = 10.25 + N, so N = -10: the ten whole waves that it could not see. The satellite moves away by 3 waves: the count says 3.25, the distance is 13.25, and N is still -10.

DIFFERENCES: subtract the base from the rover: satellite clocks and most of the air disappear. Subtract one satellite from another: the clocks of both receivers disappear. What is left are the three coordinates and whole numbers.

FINDING THE NUMBERS: least squares first gives numbers with decimals (float). Rounding each of them separately would often be wrong, because their errors are strongly linked. The LAMBDA method (Teunissen, 1995) changes the variables so that their errors are hardly linked any more. Then it searches the whole numbers that fit best, changes back, and tests whether the best set is clearly better than the second best.

THE PICTURE is a flat world in which the clocks are known. A place counts as a candidate if the third wave front passes within 2 cm of it. With 1 cm only one place would be left.

LIMITS: the errors in the air are only equal near the base. The module of the main slide: 1 cm plus 1 mm per kilometre, so 2 cm at 10 km (half of the positions are better, with a free sky). Under a bridge the count breaks off. After it N is another number, and the search starts again. A wrong fix is possible: centimetre-fine and half a metre wrong. Good programs compare with the wheels.`,
  );
  await fig(s, A + 'A3_part1_G10_waves.png', 'Wave fronts of two and of three satellites; the points where fronts of all satellites cross are the candidates for the place', {});
  D.card(s, 5.7, 5.0, 7.03, 1.0);
  D.eq(s, EQ + 'phasegnss', 5.85, 5.0, { fs: 18, w: 6.73, h: 1.0 });
  D.txt(s, '**N** unknown whole number, with a sign. **λ** wavelength, 19 cm. **δt** error of the clocks.', { x: 5.7, y: 6.1, w: 7.03, h: 0.35, fontSize: 15 });
  src(s, `Search for the whole numbers: ${cites('teunissen1995')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A3.G10',
    'Text left',
    'Radio ranging: two clocks that run differently',
    [
      'In UWB the robot subtracts the reply time of the anchor. But the anchor measures this time with **its own** clock.',
      'In our example the clock of the anchor is 20 millionths faster. The reply takes 300 µs, so the error is 3 billionths of a second, or **90 cm**.',
      'A **third message** helps: robot and anchor each measure a round (R₁, R₂) and a reply (D₁, D₂). In the formula on the right the clock error almost disappears.',
    ],
    `TWO-WAY RANGING
e: relative difference of the two clocks, 20 parts per million = 0.00002. t_reply = 300 microseconds. Error = e x t_reply / 2 = 3 nanoseconds, times c = 0.90 m.

DOUBLE-SIDED two-way ranging, in the form of Neirynck, Luk and McLaughlin (2016): the two replies need not be equally long. In our calculation (the clock of the robot right, the clock of the anchor 20 ppm fast, two replies of 300 microseconds, 10 m of distance) the error falls from 90 cm to 0.1 mm. With both clocks wrong, 20 and 40 ppm, it is 0.3 mm. What remains in practice are noise, detours and the delay in the antennas (it has to be calibrated once).

THE OTHER WAY: the anchors have a common clock (by cable), the robot only sends or only listens, and one uses the differences of the arrival times. Then any number of robots can listen, as with satellites.

The formula is another case of "the unknown clock": satellites solve it with one more satellite, UWB with one more message.`,
  );
  await fig(s, A + 'A3_part1_G10_messages.png', 'Left: two messages between robot and anchor with one round time and one reply time. Right: three messages with two round times and two reply times', {});
  D.card(s, 5.7, 5.1, 2.9, 1.4);
  D.eq(s, EQ + 'sstwr', 5.8, 5.1, { fs: 17, w: 2.7, h: 0.95 });
  D.txt(s, 'two messages: 90 cm', { x: 5.8, y: 6.0, w: 2.7, h: 0.35, fontSize: 14, align: 'center', color: X.G });
  D.card(s, 8.75, 5.1, 3.98, 1.4);
  D.eq(s, EQ + 'dstwr', 8.85, 5.1, { fs: 15, w: 3.78, h: 0.95 });
  D.txt(s, 'three messages: below 1 mm', { x: 8.85, y: 6.0, w: 3.78, h: 0.35, fontSize: 14, align: 'center', color: X.G });
  src(s, `${cites('neirynck2016')}. Numbers: our calculation, 20 ppm, 300 µs, 10 m.`, 5.7, 6.6, 7.03);

  await D.save(path.join(__dirname, '../decks/A3_1_What_a_Robot_Can_Sense.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
