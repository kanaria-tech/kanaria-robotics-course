// Lecture A5, part 1: Why does it not fall over?
// Main part for newcomers, "Go deeper" (A5.G1 to A5.G10) at the end.
// Every number is computed in A5/A5_part1_numbers.py or in the script of the picture.
// Order of the topics: A5.1 and A5.5 (balance and ground), then A5.2 and A5.7 (parts and time).
const fs = require('fs'),
  path = require('path');
const NAME = 'Why does it not fall over?';
const H = require('../lib/head.js')('A5', NAME, 1, 'A5_part1_title_picture.jpg');
const { D, pres, X, A, G, S, md, W, src, cap, opener, lines, fig, formula, cites } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'A5_part1_chart_data.json'), 'utf8'));
const P = 'A5_part1_';
const eq = (n) => P + 'eq_' + n;
const AMBER = 'B9770E'; // amber that can be read on light grey

(async () => {
  let s;
  // small native drawings
  const rect = (x, y, w, h, c, name, o = {}) => s.addShape(o.r ? S.roundRect : S.rect, { x, y, w, h, fill: { color: c }, line: { type: 'none' }, objectName: name, ...(o.r ? { rectRadius: o.r } : {}) });
  // the transport robot, k = inches for one metre, x = middle, y = floor; wide = distance of the axles in m, load at height h
  const robot = (x, y, k, h, wide = 0.3, col = X.S) => {
    rect(x - 0.012 * k, y - (h + 0.05) * k, 0.024 * k, h * k, X.G, 'Mast');
    rect(x - (wide / 2 + 0.05) * k, y - 0.155 * k, (wide + 0.1) * k, 0.1 * k, col, 'Body', { r: 0.03 });
    [-1, 1].forEach((q) => D.dot(s, x + (q * wide * k) / 2 - 0.06 * k, y - 0.12 * k, 0.12 * k, X.INK, ''));
    rect(x - 0.08 * k, y - (h + 0.08) * k, 0.16 * k, 0.16 * k, X.A, 'Load 5 kg', { r: 0.03 });
  };

  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture A5, part 1', 'Balance, ground, materials and wear', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture: a four-legged robot stands on uneven stones. The black and white disc is its centre of mass, the dotted line shows where the weight points, the teal area connects its four feet. While the yellow point stays inside the teal area, the robot can stand still without falling. All these words are explained in the first topic.

Ask: "Why does a computer engineer need mechanics?" Collect answers. One of them: the body decides what the program has to do. A tall narrow robot must brake gently, and the program has to know it.

HOW A5 IS DIVIDED
Part 1, this deck: A5.1 balance, A5.5 the ground, A5.2 materials and parts, A5.7 what breaks after some time.
Part 2: energy for a whole day (A5.3), people and dirt (A5.4), and the file that describes a robot (A5.6).

ORDER: the topic numbers belong to the course plan. We take A5.5 directly after A5.1, because the exercise needs both.

TWO LAYERS
The slides up to "Sources" are for everybody. School maths is enough. The slides after "Go deeper" (A5.G1 to A5.G10) are for readers who want derivations, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 225 minutes, if every slide is shown. Suggested split over two sessions.
Session 1 (about 105 minutes): opening, A5.1, A5.5, the exercise and the first four questions. This is everything that the exercise needs.
Session 2 (about 120 minutes): A5.2, A5.7, the other questions and the wrap-up.

SHORT VERSION (90 minutes): A5.1 without the lever and the payload; from A5.5 friction, slide or tip, steps and the table; from A5.2 strong and stiff, twice as long, the four shapes, the printed layers; from A5.7 resonance, the crack, the hole, screws and cables.
If you can keep only one slide from the second half, keep the one about the cable loop. Project groups need it every year.

THE RUNNING EXAMPLE is a small transport robot. Without load it has 12 kg. It carries 5 kg on a mast. The same robot drives in the exercise. In the second half it gets an arm of 50 cm.

WHAT THEY NEED: multiplying, dividing, and the tangent of an angle. The tangent is explained where it is used.`,
  );
  [
    ['A5.1', 'Where does all the weight go?', 'Weight, levers, centre of mass, tipping', '45 min', X.A],
    ['A5.5', 'How does it hold on to the ground?', 'Friction, steps, slip, soft ground', '40 min', X.G],
    ['A5.2', 'What is a robot made of?', 'Strong and stiff, materials, ways to make a part', '65 min', X.S],
    ['A5.7', 'What breaks after a thousand hours?', 'Vibration, cracks, screws and cables', '45 min', X.T],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.12;
    D.card(s, 0.6, y, 8.1, 0.98);
    D.txt(s, r[0], { x: 0.85, y, w: 1.1, h: 0.98, fontSize: 24, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, r[1], { x: 2.0, y: y + 0.14, w: 5.75, h: 0.36, fontSize: 18, bold: true });
    D.txt(s, r[2], { x: 2.0, y: y + 0.52, w: 5.6, h: 0.32, fontSize: 14.5, color: X.G });
    D.txt(s, r[3], { x: 7.7, y, w: 0.8, h: 0.98, fontSize: 14, color: X.G, valign: 'middle', align: 'right' });
  });
  await D.fit(s, A + P + 'robot.png', 9.0, 1.35, 3.73, 4.42, 'Drawing of the transport robot: body of 12 kg, wheels 30 cm apart, load of 5 kg at a height of 80 cm, centre of mass at 30 cm');
  D.txt(s, '**This week in simulation:** our robot carries a tall load and brakes. Compute first when its back wheels will lift, then try it.', {
    x: 0.6, y: 6.05, w: 12.13, h: 0.6, fontSize: 17,
  });

  s = D.slide(
    'Text left',
    'Follow the weight down to the floor',
    [
      'The Earth pulls the cup down. Gripper, arm, mast and base pass this load on. At the end the **floor presses back**.',
      'This chain of parts is called the **load path**. Every part on it is pulled, pressed, bent or twisted.',
      'If one part gives way, the cup goes down. A stiff arm on a soft mast is still a soft robot.',
      'Good designs keep the load path **short**.',
    ],
    `LOAD PATH (3 min)
Follow the numbers with the finger. The robot is a Stretch 3 of Hello Robot, a mobile robot for homes, drawn from its public model.

DEMONSTRATION: a student stretches out one arm and holds a book. Ask the class: "Which muscles work?" Fingers, forearm, shoulder, back, legs. The whole body is on the load path. Now bend the elbow, so that the book is near the body. The book has the same weight, but its distance from the shoulder is smaller, and the shoulder has less to do. The slide about the lever explains it.

Ask: "Why is the heavy base at the bottom?" The answer comes in A5.1.

Question for software students: "Which of these parts does your program know about?" Usually only the joints. Everything between the joints is treated as perfectly stiff.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 5.1);
    const r = await D.fit(s, A + P + 'slide03_opening_stretch.png', 7.1, 1.45, 4.0, 4.9, 'Mobile robot with a mast and a horizontal arm that holds a cup. A dashed line runs from the cup through gripper, arm, mast and base to the floor');
    const Q = (u, v) => [r.x + u * r.w, r.y + v * r.h];
    const n = [[0.05, 0.43], [0.3, 0.36], [0.62, 0.35], [0.93, 0.345], [0.8, 0.93], [0.93, 0.985]];
    const pa = [...n.slice(0, 4), [0.93, 0.8], ...n.slice(4)];
    pa.slice(1).forEach((q, i) => D.line(s, ...Q(...pa[i]), ...Q(...q), { color: X.A, w: 4, dash: 'sysDash' }));
    n.forEach((q, i) => {
      const [x, y] = Q(...q);
      D.dot(s, x - 0.16, y - 0.16, 0.32, X.A, String(i + 1), { fs: 14, line: X.W });
    });
    [
      ['1  the cup pulls down', 5.85, 4.0],
      ['2  the gripper holds it', 5.85, 1.95],
      ['3  the arm is bent', 5.85, 2.4],
      ['4  the mast is bent too', 11.0, 2.6],
      ['5  the base must not tip', 5.85, 5.65],
      ['6  the floor presses back', 11.0, 5.75],
    ].forEach((q) => D.txt(s, q[0], { x: q[1], y: q[2], w: q[1] > 9 ? 1.7 : 2.6, h: 0.55, fontSize: 14.5, bold: true }));
    src(s, `Robot model Stretch 3: ${cites('menagerie')}.`, 5.7, 6.55, 7.03);
  }

  D.courseMap(
    'A5',
    `COURSE MAP (1 min)
A5 is about the body of the robot. Motors and gears were in A4, forces and joints in A2. Tipping returns with mobile robots (B1) and with robots near people (E3), vibration returns with motion control, and the file that describes the body leads to simulation (C2).

If students keep one habit from today: before a program makes a robot faster, ask where the centre of mass is.`,
  );

  // ════════════════════════════════════════════════ A5.1
  D.section('A5.1 Loads and balance', 'A5.1');

  s = opener(
    'A5.1',
    'Where does all the weight go?',
    ['Every robot is pulled down, all the time. It stays on its wheels while its weight ends up between them.'],
    'About 45 minutes',
    `Transition slide (1 min).
The robot leans forwards. The dotted line hangs down from its centre of mass. The bar below shows the area between its wheels. When the point leaves the bar, the robot falls. The colour tells how close it is.

DEMONSTRATION: put a pencil box upright on the table and tilt it slowly with one finger. Ask the class to say "stop" when it is about to fall. Everybody can do it. We have a good feeling for the centre of mass.`,
  );
  await D.fit(s, G + P + 'slide04_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot with a tall load leans forwards until the line below its centre of mass almost leaves the wheels');

  s = D.slide(
    'Text left',
    'Weight is a force',
    [
      '**Mass** says how much material a thing has, in kilograms. A box of 5 kg has 5 kg on Earth and on the Moon.',
      '**Weight** is the force with which the Earth pulls this mass down. Forces are measured in **newtons** (N).',
      'Each kilogram on Earth is pulled with 9.81 N. This number is called **g**.',
      'A bar of chocolate of 100 g presses on your hand with about 1 N.',
    ],
    `MASS AND WEIGHT (3 min)
For a quick estimate take 10 in place of 9.81.
0.1 kg × 9.81 = 0.98 N. 5 kg: 49 N. 12 kg: 118 N. 17 kg: 167 N. The arrows on the slide are drawn to scale, except the smallest one. True to scale, the arrow of the chocolate would be too short to see.

Pass a bar of chocolate through the rows. "This is one newton. Remember the feeling." A bottle of water with one litre is 10 N.

Common mistake: "The robot weighs 12 kg." In daily life that is fine. In a calculation, 12 kg is the mass, and the weight is 118 N.

Ask: "What would the bathroom scale show on the Moon?" A scale measures the force and divides by the g of the Earth. On the Moon it would show about one sixth.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.75);
    [
      ['chocolate', '0.1 kg', '1 N', 0.98, 0.22, X.P],
      ['load', '5 kg', '49 N', 49.05, 0.5, X.A],
      ['robot', '12 kg', '118 N', 117.7, 0.72, X.S],
      ['both', '17 kg', '167 N', 166.8, 0.85, X.INK],
    ].forEach((q, i) => {
      const x = 6.6 + i * 1.72,
        top = 2.62,
        l = Math.max(0.12, (q[3] / 166.8) * 1.75);
      rect(x - q[4] / 2, top - q[4], q[4], q[4], q[5], q[0], { r: 0.05 });
      D.line(s, x, top + 0.04, x, top + 0.04 + l, { arrow: q[3] > 5, w: q[3] > 5 ? 5 : 3, color: X.A });
      D.txt(s, `${q[0]}, ${q[1]}`, { x: x - 0.85, y: 1.42, w: 1.7, h: 0.3, fontSize: 14, align: 'center' });
      D.txt(s, q[2], { x: x - 0.8, y: 4.62, w: 1.6, h: 0.4, fontSize: 19, bold: true, align: 'center', color: X.A });
    });
  }
  formula(s, eq('w'), ['**W** weight, a force', '**m** mass', '**g** 9.81 N for each kilogram'], 5.7, 5.25, 7.03, 1.35, { fs: 21, split: 4.45, size: 14.5 });

  s = D.slide(
    'Text left',
    'Two scales under a robot',
    [
      'Put one scale under the front wheels and one under the back wheels. Together they always show the whole mass: 17 kg.',
      'With the load in the middle, each scale shows 8.5 kg.',
      'Now the load moves forwards. The front scale shows more, the back scale less.',
      'At 51 cm the back scale shows **zero**. The back wheels still touch the ground, but they no longer press on it. A little further, and the robot falls forwards.',
    ],
    `TWO SCALES (4 min)
Let the animation run once without words. Then ask: "What will the back scale show when the load is 30 cm in front of the middle?" (3.5 kg.)

Values, load of 5 kg in front of the middle: 0 cm: 8.5 and 8.5 kg. 15 cm: front 11.0, back 6.0. 30 cm: 13.5 and 3.5. 45 cm: 16.0 and 1.0. 51 cm: 17.0 and 0.

The wheels are 30 cm apart. The robot without load has its centre of mass in the middle.

DEMONSTRATION: two kitchen scales, a ruler across them, and a glass of water that moves along the ruler. The sum stays the same.

This picture returns when the robot brakes. Then the load does not move, but the scales change in the same way.`,
  );
  await fig(s, G + P + 'topic1_scales.gif', 'Animation: a load of 5 kg moves forwards on a beam. The front scale rises to 17 kg, the back scale falls to zero, and the back wheels lift', {
    key: '**Tipping begins when one side carries nothing.**',
    fs: 20,
  });

  s = D.slide(
    'Text left',
    'Far out, a small weight becomes strong',
    [
      'What turns a plank is the force **times its distance** to the turning point. This product is called **torque**, in newton metres (Nm).',
      'In the animation, 1 kg balances 5 kg, because it sits five times as far out.',
      '**Example.** An arm holds 5 kg at 50 cm from its shoulder. The weight is 49 N, so the shoulder motor needs 24.5 Nm for this load.',
      '**Try it.** Hold a full bottle close to your body, then with a straight arm.',
    ],
    `LEVER AND TORQUE (3 min)
The plank: 5 kg at 0.20 m gives 49 N × 0.20 m = 9.8 Nm. 1 kg at 1.00 m gives 9.8 N × 1.00 m = 9.8 Nm. Balance.

Torque was introduced in A2.8. Here it decides two things: how strong the motors must be, and when a robot tips over.

The distance is measured at a right angle to the force. The weight points down, so the horizontal distance counts. An arm that hangs straight down needs no torque in the shoulder.

Ask: "Where is the handle of a door, and why?" Far from the hinges, so that a small force is enough. Let a student try to close the door by pushing close to the hinges.`,
  );
  await fig(s, G + P + 'topic1_lever.gif', 'Animation: a weight of 1 kg walks outwards on a plank until it balances a weight of 5 kg on the other side', {});
  formula(s, eq('lever'), ['**τ** torque', '**F** force', '**d** distance to the turning point, at a right angle to the force'], 5.7, 4.75, 7.03, 1.8, { fs: 20, split: 4.35, size: 14.5 });

  s = D.slide(
    'Text left',
    'What an arm can carry depends on the distance',
    [
      'The mass that a robot hand can carry is called **payload**. Data sheets often print one large number.',
      'The motor in the shoulder has a largest torque. It must hold the load and the arm itself.',
      '**Example.** A shoulder can hold 60 Nm, and the arm weighs 4 kg. At 1 m, the arm alone needs 20 Nm. The other 40 Nm hold a load of 4 kg. At 50 cm it is 10 kg.',
      '**Before you buy an arm,** ask for which distance this number is valid.',
    ],
    `PAYLOAD (3 min)
Example arm, not a product: largest torque in the shoulder 60 Nm, mass of the arm 4 kg, its centre in the middle between shoulder and hand.
Payload at distance r: m = (60 − 4 × 9.81 × r/2) / (9.81 × r).
0.3 m: 18.4 kg. 0.5 m: 10.2 kg. 0.7 m: 6.7 kg. 1.0 m: 4.1 kg.
At 1.0 m the arm itself needs 19.6 Nm, a third of the torque.

Data sheets of robot arms contain a similar curve: payload over the distance between the flange and the centre of mass of gripper and load. The flange is the plate where the gripper is screwed on. So this distance is another one than the distance to the shoulder in our chart. Look at both.

Ask: "A gripper has 1 kg and the arm carries 5 kg. How heavy may the box be?" At most 4 kg, and less if the gripper is long.

MOVING needs extra torque. An arm that lifts its load with 5 m/s² must push with (9.81 + 5) / 9.81 = 1.5 times the weight.`,
  );
  lines(s, J.pay.r, [['payload', J.pay.m, 's']], 5.7, 1.35, 7.03, 4.15, {
    title: 'Mass that the hand can carry, in kg',
    xt: 'Distance from the shoulder to the hand (m)',
    xu: 0.1, xf: '0.0', x0: 0.2, x1: 1.0, lo: 0, hi: 30, unit: 5,
    alt: 'Line chart: the payload falls from 18 kg at 0.3 m to 10 kg at 0.5 m and 4 kg at 1 m',
  });
  D.card(s, 5.7, 5.65, 7.03, 0.95);
  D.txt(s, '**The gripper counts, too.** An arm for 5 kg with a gripper of 1 kg lifts a box of at most 4 kg.', { x: 5.95, y: 5.65, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'One point for the whole weight',
    [
      'The Earth pulls on every part of a robot. For balance we can replace all these pulls by **one** pull at **one** point.',
      'This point is the **centre of mass**. Our pictures mark it with a black and white disc.',
      'A ruler stays level on a finger only if the finger is below its centre of mass.',
      'The point does not have to lie on the material. In a ring it is in the hole.',
    ],
    `CENTRE OF MASS, THE IDEA (3 min)
The ruler: 30 cm, 30 g. Eraser: 30 g, its middle at 28.5 cm. Centre: (15 × 30 + 28.5 × 30) / 60 = 21.75 cm.

DEMONSTRATION: lay a broom on two fingers and move the hands slowly towards each other. They always meet below the centre of mass, also with closed eyes. The hand that carries more has more friction and stops, the other one slides.

FOR THE CLASS: "Stand with your back and your heels against the wall. Pick up a coin from the floor in front of you without bending the knees." It does not work. The centre of mass would move in front of the feet, because the wall keeps the hips from going back.

Some books say centre of gravity. On Earth it is the same point.`,
  );
  await fig(s, A + P + 'topic1_balance_point.png', 'Three drawings: a ruler balances on a finger at its middle, a ruler with an eraser at one end balances nearer to the eraser, the centre of mass of a ring is in its hole', {
    key: '**Try it.** Lay a broom on two fingers and move them slowly together. They always meet below its centre of mass.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'Heavy parts pull the centre towards themselves',
    [
      'The centre of mass is an **average**. 5 kg count five times as much as 1 kg.',
      'Our robot without load has its centre at a height of 9.3 cm. With 5 kg at 80 cm it is at **30 cm**. We use this number from now on.',
      'When the load goes up by 1 metre, the centre goes up by 29 cm, because the load is 29% of the total mass.',
      'So put heavy things, such as the battery, at the bottom.',
    ],
    `CENTRE OF MASS, THE CALCULATION (4 min)
(12 kg × 9.3 cm + 5 kg × 80 cm) / 17 kg = 30.1 cm.
Load at 20 cm: 12.5 cm. At 30 cm: 15.4 cm. At 120 cm: 41.9 cm.

The 9.3 cm come from the exercise robot: body 10 kg at 10 cm, wheels 2 kg at 6 cm.

EXERCISE ON THE BOARD: three boxes of 5 kg at 30, 50 and 70 cm. (12 × 9.3 + 5 × 30 + 5 × 50 + 5 × 70) / 27 = 31.9 cm.

In the horizontal direction the same rule is valid. That was the picture with the two scales: 5 kg at 51 cm moves the common centre by 15 cm, exactly over the front wheels.

LINK TO MACHINE LEARNING: a weighted average, as in attention.`,
  );
  await fig(s, G + P + 'topic1_com_mast.gif', 'Animation: a load moves up and down a mast. The centre of mass follows, between 13 and 42 cm', {});
  formula(s, eq('comn'), ['**h** height of the common centre', 'Mass times height for each part, added, then divided by the total mass'], 5.7, 5.05, 7.03, 1.5, { fs: 18, split: 4.3, size: 14.5 });

  s = D.slide(
    'Text left',
    'Stay above your feet',
    [
      'Connect all points that touch the ground, as if you put a rubber band around them. This area is the **support area**.',
      'A robot that stands still does not fall while its centre of mass is above this area.',
      'A robot dog that lifts one foot stands on a triangle. So it first moves its body over the other three feet.',
      'When you walk, your centre of mass leaves this area at every step, and the next foot catches you. More in B1.',
    ],
    `SUPPORT AREA (3 min). In textbooks it is also called the support polygon.
Watch the disc in the animation: it moves before the foot moves. This slow way of walking is called static walking. The robot could stop at every moment and would not fall. McGhee and Frank described this rule for four-legged walking in 1968, with the distance from the centre of mass to the edge as the measure of safety.

A trotting robot dog, a walking person and a humanoid leave the area and catch themselves with the next step. This is dynamic walking. It is faster and needs a controller that works at every moment.

DEMONSTRATION: stand up. Lift your left foot slowly. What did your hips do before? They moved to the right. Now stand with your right shoulder and right foot against a wall and try again. It is not possible.

Ask: "Where is the support area of a person with a walking stick?" Two feet and the stick give a large triangle.`,
  );
  await fig(s, G + P + 'slide10_topic1_poly.gif', 'Animation: a four-legged robot seen from above lifts one foot at a time. Before that, its centre of mass moves into the triangle of the other three feet', {
    key: '**How safe is it?** Measure from the centre of mass to the nearest side of this area.',
    fs: 18,
    src: `Rule for walking slowly on four legs: ${cites('mcghee1968')}.`,
  });

  s = D.slide(
    'Text left',
    'Three, four or five wheels?',
    [
      'Three wheels in a triangle always touch the floor, also an uneven one. But the sides of the triangle pass close to the middle.',
      'What counts is the distance from the centre of mass to the **nearest side**. All wheels here stand on the same circle.',
      'Four wheels keep more distance, five even more. But on uneven ground a stiff frame leaves some of them in the air. A5.5 shows what helps.',
      '**Wheels further apart** help every robot.',
    ],
    `HOW MANY WHEELS (2 min)
Wheels on a circle with radius R, centre of mass in the middle. Distance to the nearest side: R × cos(180° / n). Three wheels: 0.50 R. Four: 0.71 R. Five: 0.81 R.

Ask: "How many wheels does your office chair have?" Usually five. Lean back: the chair lets you, because the nearest side is far away.

THREE WHEELS ALWAYS TOUCH: this is true for wheels in a triangle, while the robot stands or drives slowly. In a fast drive over a bump each wheel can jump. Three wheels in a row are different, see the slide "Only a wheel on the ground can push".

Look at the triangle: it is strong towards a wheel and weak towards the middle of a side. A robot with three wheels should brake in the direction of its single wheel.`,
  );
  [
    ['Three wheels', 3, 0.5, X.A],
    ['Four wheels', 4, 0.707, AMBER],
    ['Five wheels', 5, 0.809, X.OK],
  ].forEach((q, i) => {
    const x = 5.7 + i * 2.39,
      y = 1.35,
      w = 2.25,
      R = 0.86,
      cx = x + w / 2,
      cy = y + 1.75;
    D.card(s, x, y, w, 4.1);
    D.txt(s, q[0], { x, y: y + 0.12, w, h: 0.4, fontSize: 17, bold: true, align: 'center' });
    s.addShape(S.ellipse, { x: cx - R, y: cy - R, w: 2 * R, h: 2 * R, fill: { type: 'none' }, line: { color: X.G, width: 1, dashType: 'dash' }, objectName: 'Circle' });
    const n = q[1],
      a0 = Math.PI / 2 + Math.PI / n, // one side at the bottom
      pt = [...Array(n)].map((_, k) => [cx + R * Math.cos(a0 + (k * 2 * Math.PI) / n), cy + R * Math.sin(a0 + (k * 2 * Math.PI) / n)]);
    pt.forEach((p, k) => D.line(s, ...p, ...pt[(k + 1) % n], { color: X.OK, w: 3 }));
    D.line(s, cx, cy, cx, cy + R * q[2], { color: X.A, w: 3.5, arrow: true });
    pt.forEach((p) => D.dot(s, p[0] - 0.1, p[1] - 0.1, 0.2, X.INK, ''));
    D.dot(s, cx - 0.08, cy - 0.08, 0.16, X.INK, '');
    D.txt(s, [`**${q[2].toFixed(2)}** of the`, 'radius'], { x, y: y + 3.0, w, h: 0.9, fontSize: 18, align: 'center', color: q[3] });
  });
  D.txt(s, 'Seen from above. Orange: the distance from the centre of mass to the nearest side.', { x: 5.7, y: 5.65, w: 7.03, h: 0.6, fontSize: 16, color: X.G });

  s = D.slide(
    'Text left',
    'A slope can tip a robot that stands still',
    [
      'Left picture: the ground tilts, but the line from the centre of mass still points straight down. When it passes the lower wheels, the robot falls.',
      'Our robot falls at **26 degrees**. New ramps for wheelchairs climb at most 1:12 in the USA, about 5 degrees. There it stands safely.',
      'But a slope uses up a part of the reserve. A robot that also **brakes** on the way down falls much earlier (see the exercise).',
    ],
    `SLOPE (3 min)
Look at the left half of the animation. The right half, the curve, comes three slides later.

tan(angle) = b / h = 0.15 / 0.301 = 0.498, angle = 26.5 degrees. The TANGENT of the angle of a ramp is its rise divided by its length on the flat ground: a ramp that climbs 50 cm on 100 cm of ground has the tangent 0.5. Draw the triangle on the board. The sloping side is a little longer, 112 cm. Rise divided by this side is the sine, 0.45.

b is the distance from the centre of mass to the lower axle, measured along the slope. h is its height, measured at a right angle to the slope.

RAMPS: the rules for barrier-free buildings in the USA allow a slope of at most 1:12 (4.8 degrees) for new ramps. Short ramps in old buildings may be steeper if there is no space. Look up the rules for your country.

Braking downhill: on a slope of 10 degrees our robot already tips at 3.1 m/s², in place of 4.9 on the flat floor. The derivation is in A5.G1.`,
  );
  await fig(s, G + P + 'slide12_topic1_curve.gif', 'Animation, left half: the ground under a robot tilts, at 26 degrees the line below its centre of mass passes the lower wheels', {});
  formula(s, eq('tan'), ['**α** steepest angle. tan α = rise / length on the flat ground', '**b** centre of mass to the lower axle, **h** its height'], 5.7, 5.1, 7.03, 1.4, { fs: 21, split: 2.5, size: 15 });
  src(s, `Ramps at most 1:12: ${cites('ada2010')}.`, 5.7, 6.6, 7.03);

  s = D.slide(
    'Text left',
    'Braking moves the weight to the front wheels',
    [
      'When a bus brakes, you are pushed forwards. The same happens to every part of a robot.',
      'The violet pendulum shows which way is “down” for everything on board. The harder the robot brakes, the further it swings forwards.',
      'The two scales change as before. At 3 m/s² the front wheels carry 13.7 kg and the back wheels 3.3 kg.',
      'At **4.9 m/s²** the back wheels carry nothing. They begin to lift.',
    ],
    `BRAKING, THE FEELING (4 min)
Start with the unit. Braking with 1 m/s² means: every second the robot becomes 1 m/s slower. From 1.5 m/s with 3 m/s² it takes half a second to stop.

The robot in the animation drives to the right.

DEMONSTRATION: a key on a string, held by a student who walks and stops suddenly. The key swings forwards. The same with a cup of water: the water climbs up the front wall of the cup.

Numbers: at 3 m/s² the back wheels lose 17 × 3 × 0.301 / 0.30 = 51 N, that is 5.2 kg on the scale. 8.5 − 5.2 = 3.3 kg.

Ask: "Why do the front brakes of a bicycle hold better than the back brakes?" Because the weight moves to the front wheel. And why can you fall over the handlebar? You have found the limit of the next slide.

The pendulum and the "push" exist only for somebody who rides along. Seen from the floor, the load keeps its speed while the wheels are held back. Both descriptions give the same numbers.`,
  );
  await fig(s, G + P + 'topic1_brake_scales.gif', 'Animation: a robot brakes harder and harder. A pendulum on board swings forwards, the load on the back wheels falls to zero at 4.9 metres per second squared', {
    key: 'Braking with **1 m/s²** means: every second, the robot becomes 1 m/s slower.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'How hard may it brake?',
    [
      'Braking pushes the centre of mass forwards with m · a. The lever is its height **h**. So the robot is turned over its front wheels with the torque **m · a · h**.',
      'The weight m · g holds it down. The lever is **b**, the distance to the front axle. The torque is **m · g · b**.',
      'At the limit both torques are equal, and the mass m cancels. A heavy robot tips as easily as a light one of the same shape.',
      'Our robot with the load at 80 cm: **4.9 m/s²**.',
    ],
    `BRAKING, THE RULE (4 min)
On the board: braking m × a with lever h, weight m × g with lever b. Limit: m a h = m g b. The m cancels. a = g b / h.

Our robot: 9.81 × 0.15 / 0.301 = 4.9 m/s².

In the animation two robots brake equally hard. Left: load at 30 cm, limit 9.5. Right: load at 80 cm, limit 4.9.

THE SLANTED LINE from the centre of mass shows the direction of "down" on board, like the pendulum. If it meets the floor in front of the front wheel, the back wheels lift.

IMPORTANT: "the back wheels lift" does not yet mean "it falls". To fall, the centre of mass must move over the front axle, and for this it has to rise by 4.3 cm. That needs enough speed. Experiment 3 of the exercise shows it, and A5.G1 computes it.

Ask: "Does it help to add 5 kg to the body?" Yes, but because the centre of mass gets lower, not because the robot gets heavier.`,
  );
  await fig(s, G + P + 'slide11_topic1_tip.gif', 'Animation: two robots brake harder and harder. The one with the high load lifts its back wheels first', {});
  D.card(s, 5.7, 5.1, 7.03, 1.4);
  D.eq(s, eq('tip'), 5.8, 5.1, { fs: 21, w: 2.0, h: 1.4 });
  D.eq(s, eq('tipn'), 7.95, 5.1, { fs: 16, w: 2.35, h: 1.4 });
  D.txt(s, ['**a** braking at which the back wheels lift', '**g** 9.81 m/s²'], { x: 10.5, y: 5.1, w: 2.1, h: 1.4, fontSize: 14, valign: 'middle', paraSpaceAfter: 5 });
  D.deeper(s, 'A5.G1', 'Derivation, slope, falling');

  s = D.slide(
    'Text left',
    'In a curve, half the speed needs a quarter of the push',
    [
      'Right picture: in a curve the floor pushes the robot sideways. On board, everything feels pushed outwards.',
      'This push grows with the **square** of the speed: twice as fast needs four times the push.',
      'In a curve with a radius of 1 m our robot tips at 2.2 m/s, with 0.5 m at 1.6 m/s.',
      'A program can prevent this: before each curve, compute the largest allowed speed and stay well below it.',
    ],
    `CURVE (3 min)
Now the right half of the animation. The robot is seen from behind and drives through a curve with a radius of 1 m.

The push per kilogram is v² / r. The limit is the same as for braking, g b / h = 4.9 m/s², because in our calculation left and right wheels are also 30 cm apart. So v = sqrt(4.9 × r). (In the Webots world they are 32 cm apart, so that robot can drive a little faster.)
r = 2 m: 3.1 m/s. 1 m: 2.2 m/s. 0.5 m: 1.6 m/s. 0.25 m: 1.1 m/s.

THE LINE OF CODE: v = min(v, sqrt(a_allowed * r)). Choose a_allowed much smaller than the tipping limit, for example 1 m/s², so that the soup stays in the bowl. Then the robot drives 1 m/s in a curve of 1 m.

Ask: "What do motorcycles do in a curve?" They lean to the inside, so that the slanted line meets the tyres.

DEMONSTRATION: walk in a tight curve with a full cup of tea. You slow down without thinking.`,
  );
  await fig(s, G + P + 'slide12_topic1_curve.gif', 'Animation, right half: a robot drives faster and faster through a curve with a radius of 1 metre and tips at 2.2 metres per second', {});
  formula(s, eq('curve'), ['**v** speed at which the robot tips', '**a** tipping limit of the last slide: 4.9 m/s²', '**r** radius of the curve'], 5.7, 5.1, 7.03, 1.45, { fs: 21, split: 3.0, size: 15 });

  s = D.slide(
    'Text left',
    'A high load needs gentle braking',
    [
      'The curve shows our robot with 5 kg at different heights. At 30 cm it may brake with 9.5 m/s², at 80 cm with 4.9, at 120 cm with 3.5.',
      'With 10 kg the limit is lower at every height.',
      'Gentle braking needs more distance: 38 cm from 1.5 m/s with 3 m/s². The robot must also notice and react. 0.2 s add another 30 cm.',
      'So the height of the load is one of the things that limit the speed near people. A program that knows the load can choose the speed.',
    ],
    `CONSEQUENCES (3 min)
Limits for 5 kg: 30 cm: 9.5. 80 cm: 4.9. 120 cm: 3.5 m/s².
Stopping distance: s = v² / (2a). 1.5 m/s with 3 m/s²: 0.38 m. With 4.9: 0.23 m. 2 m/s with 3: 0.67 m. Twice the speed needs four times the distance.

REACTION: until the brakes work, the robot drives on. 0.2 s (an example for sensor, program and motor) at 1.5 m/s are 0.30 m, together 0.68 m. For a robot near people the formula is only a first estimate. There the stopping distance is measured, and standards ask for more reserve (E3).

CASE FOR DISCUSSION: a robot carries soup in a hospital. The kitchen puts the heavy pot on the top shelf, because it is easier for the back. What do you do? Answers: a sign, a weight sensor in each shelf (the robot drives slowly or refuses), a design in which the top shelf is too small for the pot. The last one cannot be used wrongly.

LINK TO AI: a policy that was trained with an empty robot has never seen this curve. In simulation one changes mass and height of the load at random. This is called domain randomisation and comes in C2.`,
  );
  lines(s, J.lim.h, [['Load 5 kg', J.lim.a5, 's'], ['Load 10 kg', J.lim.a10, 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Braking at which the back wheels lift, in m/s²',
    xt: 'Height of the load (m)',
    xu: 0.2, xf: '0.0', x0: 0.2, x1: 1.4, lo: 0, hi: 14, unit: 2,
    alt: 'Line chart: with 5 kg the limit falls from 12 to 3 metres per second squared when the load is higher, with 10 kg it is lower everywhere',
  });
  formula(s, eq('stop'), ['**s** braking distance', '**v** speed at the start', '**a** braking'], 5.7, 5.2, 7.03, 1.4, { fs: 20, split: 4.6, size: 15 });

  s = D.slide(
    'Title only',
    'Lower, wider, gentler or smarter',
    null,
    `WHAT BUILDERS AND PROGRAMMERS CAN DO (3 min)
Lower: load at 30 cm in place of 80: 4.9 becomes 9.5 m/s².
Wider: half the distance between the axles is 25 cm in place of 15: 4.9 becomes 8.1 m/s². A larger base does not fit through every door.
Gentler: a program that never brakes harder than 3 m/s² keeps a reserve. The robot must see people earlier.
Smarter: in the exercise the robot can move its load 12 cm backwards before it drives: 6.0 m/s². (During braking there is no time for it.) Or it measures the load with a sensor in the shelf.

Ask for each case: "Who has to decide it, and when?" The first two are decided on paper, before the robot is built. Later they are expensive. The last two are software and can be changed every day.

Ask: "Which two would you choose for a robot in a restaurant?"`,
  );
  [
    ['Lower', 'Load at 30 cm, not 80', '9.5 m/s²', X.S, [0.3, 0.3]],
    ['Wider', 'Axles 50 cm apart, not 30', '8.1 m/s²', X.T, [0.8, 0.5]],
    ['Gentler', 'The program never brakes harder than', '3 m/s²', AMBER, [0.8, 0.3]],
    ['Smarter', 'Move the load back by 12 cm before driving', '6.0 m/s²', X.INK, [0.8, 0.3]],
  ].forEach((q, i) => {
    const x = 0.6 + i * 3.08,
      w = 2.89;
    D.card(s, x, 1.35, w, 4.45);
    D.txt(s, q[0], { x: x + 0.2, y: 1.45, w: w - 0.4, h: 0.45, fontSize: 22, bold: true, color: q[3] });
    robot(x + w / 2, 4.15, 2.35, q[4][0], q[4][1]);
    D.line(s, x + 0.35, 4.15, x + w - 0.35, 4.15, { color: X.G, w: 2 });
    if (i === 3) {
      // the load on a shelf behind the mast
      D.line(s, x + w / 2 + 0.45, 2.27, x + w / 2 - 0.35 + 0.55, 2.27, { color: X.A, w: 3 });
      D.line(s, x + w / 2 - 0.22, 2.27, x + w / 2 - 0.62, 2.27, { color: X.A, w: 4, arrow: true });
    }
    D.txt(s, q[1], { x: x + 0.2, y: 4.3, w: w - 0.4, h: 0.62, fontSize: 15.5, valign: 'middle' });
    D.txt(s, q[2], { x: x + 0.2, y: 5.0, w: w - 0.4, h: 0.6, fontSize: 26, bold: true, color: q[3], valign: 'middle' });
  });
  D.txt(s, 'Our robot, load of 5 kg. Before: the back wheels lift at **4.9 m/s²**. The first two are decided on paper, the last two in the program.', { x: 0.6, y: 6.0, w: 12.13, h: 0.65, fontSize: 17 });

  // ════════════════════════════════════════════════ A5.5
  D.section('A5.5 Terrain', 'A5.5');

  s = opener(
    'A5.5',
    'How does it hold on to the ground?',
    ['Our robot touches the floor with four spots, each about as large as a coin. All driving, braking and steering goes through these spots.'],
    'About 40 minutes',
    `Transition slide (1 min).
A rover with six wheels on bumps. The wheels hang on beams with joints between them. All wheels stay on the ground, and the body moves less than the wheels. The name of this design is rocker-bogie. It comes back on the slide about suspension.

Ask: "Which places in this building would stop a robot with small wheels?" Door sills, the gap at the lift, a thick carpet, a cable on the floor, stairs. Write the answers on the board. At the end of the topic, go through the list again.`,
  );
  await D.fit(s, G + P + 'slide31_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a rover with six wheels on jointed beams drives over bumps, all wheels stay on the ground');

  s = D.slide(
    'Text left',
    'Friction is the only grip a wheel has',
    [
      'The motor turns the wheel. The **friction** between wheel and ground moves the robot.',
      'Friction has a limit, a fixed part of the load on the wheel. This part is the **friction coefficient μ** (say “mu”). Rubber on dry asphalt has about 0.9, on ice about 0.1.',
      '**Example.** Our robot presses on the floor with 167 N. With μ = 0.3 the floor holds it with at most 50 N. If the robot asks for more, it slides.',
    ],
    `FRICTION (4 min)
17 kg × 9.81 = 167 N. 0.3 × 167 = 50 N. Divided by 17 kg this is 2.9 m/s²: with μ = 0.3 our robot cannot brake harder than 2.9 m/s², whatever the motors can do. In general: a = μ × g.

In the animation the same ramp is lifted under two robots. Left: rubber on concrete, example value 0.9. Right: hard plastic on tiles, example value 0.3. The right one slides at 17 degrees, the left one would hold up to 42 degrees.

The word "coefficient" means: a number by which one multiplies.

The values of μ vary a lot: dust, water, temperature, age of the rubber. Never use a value from a table for a safety calculation. The next slide shows how to measure it.

ONLY DRIVEN WHEELS PUSH: if two of four wheels have motors, only the load on these two counts for driving. That is a reason to put the heavy battery above the driven wheels.

DEMONSTRATION: an eraser and a coin on a book. Lift the book slowly. "Which slides first?" Then put a second coin on top of the first. Does the heavier stack slide earlier? No, at the same angle.`,
  );
  await fig(s, G + P + 'slide32_topic5_ramp.gif', 'Animation: a ramp is lifted under two robots, the one with hard plastic wheels slides at 17 degrees, the one with rubber wheels still holds', {});
  formula(s, eq('fr'), ['**F** largest force along the ground', '**μ** friction coefficient', '**N** load on the wheels, a force'], 5.7, 5.05, 7.03, 1.4, { fs: 24, split: 2.6, size: 15 });
  src(s, `Tyres on dry road and on ice: ${cites('wong2008')}. Hard plastic on tiles: example value.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G2', 'Friction models');

  s = D.slide(
    'Text left',
    'Measure friction with a board and a phone',
    [
      'Tables give only a first guess. Dust, water and old rubber change the friction. Measure your own pair of wheel and floor:',
      '**1.** Take a board with the same surface as the floor.',
      '**2.** Take the load off the robot. Block its wheels, so that they cannot roll. Put a cushion at the lower end.',
      '**3.** Lift one end slowly until the robot starts to slide. Stop at 45° at the latest.',
      '**4.** Read the angle from a phone on the board.',
      'The tangent of this angle is μ. The mass does not matter.',
    ],
    `MEASURING FRICTION (3 min)
Board of 1 m, one end 40 cm high: sin(angle) = 0.40, angle 23.6 degrees, tan = 0.44.

Angles and values: 17 degrees 0.3; 22 degrees 0.4; 27 degrees 0.5; 31 degrees 0.6; 35 degrees 0.7; 42 degrees 0.9.

WHY WITHOUT THE LOAD? With the load at 80 cm our robot tips at 26 degrees. It would show no friction above 0.5. Without the load it tips only at 58 degrees (tan = 1.6). So it can still tip on a very rough board. The rule tan(angle) = μ is valid only if the robot slides, and does not roll or tip.

STOP AT 45 DEGREES. If the robot has not moved until then, write down "μ is larger than 1". This is enough for every robot of this course. The cushion lies at the lower end, all feet stay away, and nobody holds a hand below the robot.

WHY THE MASS DOES NOT MATTER: twice the mass pulls down the ramp twice as strongly, but it also presses twice as strongly on it.

This gives the friction at the moment when the sliding begins. Once it slides, friction is often a little smaller. Everybody knows it from moving a cupboard: the first centimetre is the hardest.

Repeat it five times and write down all values. The spread tells you how far you can trust the number.

GOOD HOMEWORK: shoe on the kitchen floor, dry and wet.`,
  );
  await fig(s, A + P + 'topic5_board.png', 'Drawing: a board of 100 cm is lifted by 40 cm at one end, a robot with blocked wheels begins to slide at 23.6 degrees, a phone on the board shows the angle', {});
  D.table(
    s,
    [
      ['Slides at', '17°', '27°', '35°'],
      ['Friction μ', '0.3', '0.5', '0.7'],
    ],
    { x: 5.7, y: 4.95, w: 7.03, colW: [2.53, 1.5, 1.5, 1.5], fs: 17, rowH: [0.5, 0.5] },
  );
  D.txt(s, 'tan(angle) = μ', { x: 5.7, y: 6.1, w: 7.03, h: 0.4, fontSize: 18, bold: true });

  s = D.slide(
    'Text left',
    'Does it slide or does it tip?',
    [
      'A braking robot has two limits. It **slides** when the brakes ask for more than friction allows. Its back wheels **lift** at the limit of A5.1.',
      'The smaller limit comes first, so compare μ with b/h. For our robot b/h is 0.15 / 0.30 = 0.5.',
      'Both robots drive **2 m/s**. The brakes ask for 8.8 m/s².',
      '**Wet floor, μ = 0.3:** the floor gives only 2.9. The wheels slide, and the robot stops after 70 cm, upright.',
      '**Dry floor, μ = 0.9:** the tyres hold, the back wheels lift, and at this speed it falls over. So limit the braking in the program.',
    ],
    `SLIDE OR TIP (4 min)
Both robots drive with 2 m/s, and from the green mark on the brakes ask for 8.8 m/s².
Sliding: a = μ g. Tipping: a = g b / h. Compare: μ against b / h.
Wet: the floor allows only 0.3 × 9.81 = 2.9 m/s². So the brakes block the wheels, and the robot slides: 2² / (2 × 2.94) = 0.68 m.
Dry: the floor allows 0.9 × 9.81 = 8.83 m/s². So the tyres hold, and the wheels are not blocked. But the back wheels lift from 4.9 on, and with 2 m/s there is enough energy to fall.

Load at 30 cm: b/h = 0.97. This robot slides on every normal floor before it tips. Load at 120 cm: b/h = 0.36.

WHAT THE COMPARISON SAYS: which limit comes first. It does not say that the robot falls. For this it also needs enough speed (experiment 3, A5.G1). And it is made for a robot that brakes with all wheels. If only the back wheels brake, they lose their load while braking, and our robot reaches only 2.3 m/s² with μ = 0.9.

Ask: "Which accident is better?" Sliding is often the smaller problem, but a robot that slides cannot steer and may run into somebody. A good program stays below both limits.

EXERCISE: in Webots the friction of the tyres is 1.4, so that the robot of our experiments tips before it slides. With fast students, change it to 0.45 in the world file and repeat experiment 3 with 2.5 m/s. The load at 0.8 m: the robot slides and stays upright (0.45 is smaller than b/h = 0.50). The load at 1.2 m: it falls (b/h = 0.36).`,
  );
  await fig(s, G + P + 'topic5_slide_or_tip.gif', 'Animation: the same robot brakes with 8.8 metres per second squared on two floors. On the wet floor the wheels slide, and it stops upright after 0.7 metres. On the dry floor the tyres hold, and it tips over', {
    key: '**μ smaller than b/h:** it slides first. **μ larger:** its back wheels lift first.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'A step is hard for a small wheel',
    [
      'Both wheels stand in front of the same step and are pushed forwards at the axle. The large one rolls over it. The small one stops.',
      'To get up, a wheel must turn about the **corner** of the step. The push has to lift the load with this short lever.',
      'What counts is the step compared with the **radius** of the wheel. A step of one third needs a push of 1.1 times the load, a step of three quarters almost 4 times.',
    ],
    `STEPS, THE IDEA (3 min)
The numbers in the animation: step 3/4 of the radius: push 4 times the load (3.9). Step 1/3 of the radius: 1.1 times.

The load is the part of the weight that rests on this wheel.

Everybody has experience with it: a suitcase with small wheels on cobblestones, a pram with large wheels at a kerb.

WITH A MOTOR IN THE WHEEL there is a second side. The load sits further from the corner of the step when the wheel is large: 22, 33 and 48 mm for a radius of 30, 60 and 120 mm and a step of 10 mm. So a large driven wheel needs a motor with more torque.

DEMONSTRATION: a coin and a round plate on the table, both rolled against a pencil. The coin stops, the plate rolls over it.

Ask: "What does a person with a pram do at a high kerb?" Press down the handle, so that the front wheels lift. The load on the front wheels becomes zero, and then the push needed is zero, too.`,
  );
  await fig(s, G + P + 'slide33_topic5_step.gif', 'Animation: a small wheel stops in front of a step, a large wheel rolls over the same step', {
    key: '**Large wheels climb better,** with the same push and the same load.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'How high may the step be?',
    [
      'The curve shows the push at the axle that a wheel without a motor needs, compared with its load. At a step of 30% of the radius, the push is as large as the load.',
      '**Example.** The teaching robot TurtleBot3 Burger has wheels with a radius of 33 mm. Its data sheet promises steps of 10 mm, which is 30%.',
      'A **driven** wheel also pulls itself up with friction, and speed helps. For stairs, legs are better: the robot dog Spot climbs steps of 30 cm.',
    ],
    `STEPS, THE NUMBERS (3 min)
Wheel with a radius of 60 mm, like our robot:
step 10 mm: 0.66 times the load. 20 mm: 1.1 times. 30 mm: 1.7 times.
One wheel of our robot carries 41.7 N. A step of 10 mm needs 28 N at this wheel.

The curve is for a wheel that is pushed at the axle and does not turn itself. TurtleBot3 has driven wheels, so the agreement with the 30% is partly luck. A5.G3 has the formula for driven wheels: with friction 0.9 such a wheel climbs up to 26% of its radius from standstill, without speed and without help from the other wheels.

FOR A BUILDING: ask for the height of the door sills and the gap at the lift before you buy a robot.

Go back to the list of obstacles on the board: which ones can our robot pass? Its wheels have a radius of 60 mm, so 18 mm is a reasonable limit.`,
  );
  lines(s, J.step.q, [['push', J.step.f, 'a']], 5.7, 1.35, 7.03, 3.55, {
    title: 'Push divided by load',
    xt: 'Height of the step / radius of the wheel',
    xu: 0.1, xf: '0.0', x1: 0.7, lo: 0, hi: 4, unit: 1,
    alt: 'Line chart: the push divided by the load grows from 0 to 1 at a step of 0.3 radius and to more than 3 at 0.7 radius',
  });
  D.table(
    s,
    [
      ['Our robot, wheel radius 60 mm', 'step 10 mm', '20 mm', '30 mm'],
      ['Push / load', '0.7', '1.1', '1.7'],
    ],
    { x: 5.7, y: 5.1, w: 7.03, colW: [3.4, 1.33, 1.15, 1.15], fs: 16, rowH: [0.6, 0.5] },
  );
  src(s, `Steps and wheels: ${cites('tb3_manual', 'turtlebot3', 'spot_datasheet')}. Curve: A5.G3.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'A5.G3', 'Steps and soft ground');

  s = D.slide(
    'Text left',
    'Only a wheel on the ground can push',
    [
      'Upper picture, seen from the side: three wheels **in a row** on a stiff frame. On bumps the frame rests on two of them. The third one hangs in the air and pushes nothing.',
      'Lower picture: every wheel has a **spring**. The springs share the load. The green bars show the load on each wheel.',
      'Springs also keep bumps away from the camera. But now the body can swing. So it needs **damping**: something that takes energy out of the swinging.',
      'Springs, dampers and joints between wheels and body are called the **suspension**.',
    ],
    `SUSPENSION (3 min)
Look at the bars. Above, one bar is almost always zero. Below, the bars change, but every wheel always carries at least 12% of the weight.

The animation is calculated for a slow drive: at every moment the loads add up to the weight and are in balance about the centre of mass (the disc). Above: the stiff frame rests on the two wheels that carry it. Below: three equal springs. The disc is not in the middle of the frame, so the loads are different also on a flat floor.

IN A ROW OR IN A TRIANGLE? Seen from the side, a stiff frame is a straight line. Two wheels are enough to hold it, and a third wheel in the same row is one too many. This happens on each side of a robot with six wheels. Three wheels in a triangle are different: they always touch.

DEMONSTRATION: a table with four legs on an uneven floor wobbles, a stool with three legs never does. Three points always lie in one plane, a fourth one usually does not.

Damping is explained in A5.7. In cars it is the job of the shock absorbers.

LINK TO ODOMETRY: a wheel in the air counts turns that never became distance. Lecture A3 showed what this does to the position.`,
  );
  await fig(s, G + P + 'slide34_topic5_susp.gif', 'Animation, seen from the side: with a stiff frame one of three wheels in a row hangs in the air, with springs all three share the load', {
    key: 'On a flat, clean floor a stiff frame is good enough. It is cheap and does not swing.',
    fs: 17,
  });

  s = D.slide(
    'Title only',
    'Three ways to keep the wheels on the ground',
    null,
    `THREE WAYS (2 min)
THREE WHEELS IN A TRIANGLE need no springs and no joint, as long as the robot drives slowly. The weak point is the small support area.

A JOINT IN THE FRAME: the drawing shows one side of a rover with six wheels, the rocker-bogie. The front beam turns freely, so its two wheels follow the ground. The Mars Exploration Rovers Spirit and Opportunity had it. A simpler version with four wheels: one joint in the middle, so that the front half and the back half of the robot can twist against each other. Many tractors have a front axle on such a joint.

SPRINGS are right for speed. A joint follows slow bumps, but at high speed the wheels have to be pushed back to the ground quickly.

Ask: "Which one has your robot vacuum cleaner?" Usually two driven wheels on springs and a small support wheel in front.`,
  );
  await D.fit(s, A + P + 'topic5_three_frames.png', 0.6, 1.35, 12.13, 3.14, 'Three drawings: a robot with three wheels seen from above, a frame with joints whose wheels follow a bump, a robot with a spring on each wheel');
  [
    ['Three wheels in a triangle', 'All touch without springs. But it tips more easily than with four wheels.', 'Small robots indoors'],
    ['Joints in the frame', 'All wheels touch without springs. At high speed they jump.', 'Mars rovers, slow field robots'],
    ['Springs', 'Good for high speed. But it has more parts, and it needs damping.', 'Cars, outdoor robots'],
  ].forEach((q, i) => {
    const x = 0.6 + i * 4.08;
    D.txt(s, [`**${q[0]}**`, q[1], `[[g|${q[2]}]]`], { x: x + 0.12, y: 4.68, w: 3.75, h: 1.75, fontSize: 17, paraSpaceAfter: 6 });
  });
  src(s, `Joints in the Mars Exploration Rovers: ${cites('harrington2004')}.`, 0.6, 6.55);

  s = D.slide(
    'Text left',
    'A pulling wheel always slips a little',
    [
      'The upper wheel rolls freely. It turns once and moves by exactly one circumference.',
      'The lower wheel pulls hard. Its rubber is stretched where it touches the ground, and the wheel turns a little further than the robot moves. This difference is called **slip**.',
      '**Example.** The surface of the wheel moves at 1.0 m/s and the robot at 0.8 m/s. The slip is 20%.',
      'The sensor on the wheel counts turns. With 20% slip it reports 1 m, although the robot moved only 80 cm.',
    ],
    `SLIP, THE IDEA (3 min)
The orange teeth print marks on the ground. Above, the distance between the marks is a quarter of the circumference. Below it is 20% shorter.

0% slip: perfect rolling. 100%: the wheel spins and the robot stands still.

WHEN THE ROBOT BRAKES, it is the other way round: the wheel is slower than the robot. Then one divides by the speed of the robot, the larger of the two. A blocked wheel has (0 − v) / v = −100%. In charts for braking the minus sign is often left out. Books use different definitions, so look at the first page.

HOW DOES THE ROBOT KNOW THAT IT SLIPS? The wheels say 1.0 m/s, a camera or a laser scanner says 0.8. The difference is the slip. The encoder alone cannot see it. This is one reason for sensor fusion (A3).

Ask: "Where on our campus would a robot slip most?"`,
  );
  await fig(s, G + P + 'topic5_slip.gif', 'Animation: a freely rolling wheel leaves marks at equal distances, a pulling wheel with 20 percent slip leaves marks closer together and covers less distance', {});
  formula(s, eq('slip'), ['For a wheel that pulls.', '**v wheel** speed of the surface of the wheel', '**v robot** speed of the robot'], 5.7, 5.05, 7.03, 1.5, { fs: 20, split: 4.0, size: 15 });

  s = D.slide(
    'Text left',
    'With too much slip, the grip gets smaller',
    [
      'The curves show how much friction a tyre delivers at each slip. In this example the best value on dry asphalt comes at 18% slip.',
      'After that the curve falls. A wheel that spins or is blocked holds less than a wheel that still rolls.',
      'Anti-lock brakes in cars use this: they release a wheel for a moment when it starts to block.',
      'A robot that is stuck in sand needs **less** motor power. A spinning wheel digs itself in.',
    ],
    `SLIP, THE CURVE (3 min)
The curves are calculated with the "magic formula" of Hans Pacejka, a well-known formula from vehicle technology, with our own example parameters. They show the typical shape. Real tyres are measured.
Dry: highest value 0.90 at 18% slip, 0.82 when blocked. Wet: 0.60 at 9%, 0.47 when blocked. Ice: 0.10, almost flat.

DEMONSTRATION: push a book over the table with one finger and increase the force slowly. It holds, holds, then jumps. The force to keep it moving is smaller than the force to start it.

HOW TO GET OUT OF THE SAND: turn the wheels slowly, let some air out of the tyres, drive back in your own tracks. A learned policy can find this out, too, if the simulation contains sand.

Ask: "What does a robot with a blocked front wheel lose besides braking force?" It cannot steer any more. A5.G2 shows why.`,
  );
  lines(s, J.slip.s, [['Dry asphalt', J.slip.dry, 'i'], ['Wet asphalt', J.slip.wet, 's'], ['Ice', J.slip.ice, 't']], 5.7, 1.35, 7.03, 4.15, {
    title: 'Friction that the tyre can use (example)',
    xt: 'Slip of the wheel in percent',
    xu: 20, xf: '0', x1: 100, lo: 0, hi: 1, unit: 0.2,
    alt: 'Line chart: friction on dry asphalt rises to 0.9 at 18 percent slip and then falls to 0.82, on wet asphalt it rises to 0.6, on ice it stays near 0.1',
  });
  D.card(s, 5.7, 5.65, 7.03, 0.8);
  D.txt(s, 'A little slip gives grip. Too much slip loses it.', { x: 5.95, y: 5.65, w: 6.55, h: 0.8, fontSize: 19, bold: true, valign: 'middle' });
  src(s, `Shape of the curves: ${cites('pacejka2012')}. Highest values: ${cites('wong2008')}.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The same weight on more area sinks in less',
    [
      'On soft ground, what counts is the weight **divided by the area** on which it rests: the **ground pressure**. Its unit is the pascal, 1 N per square metre.',
      '100 kPa (kilopascal) is about 1 kg on each square centimetre.',
      '**Example.** A robot of 60 kg on four small wheels, 4 cm² each, presses with 370 kPa. The same robot on two tracks presses with 5 kPa.',
      'A person on two shoes presses with 21 kPa and sinks into snow where the tracks do not.',
    ],
    `GROUND PRESSURE (3 min)
60 kg × 9.81 = 589 N. Wheels: 589 N / 16 cm² = 368 kPa. Tracks: two of 60 × 10 cm, 1,200 cm², 4.9 kPa. Factor 75.
Person: 75 kg on 350 cm²: 21 kPa. Robot dog: 33 kg on two feet while trotting, 15 cm² each (assumed): 110 kPa. Heel of a shoe: 60 kg on 1 cm²: 5,900 kPa. Such heels leave dents in wooden floors.

All masses and areas are example values.

SAME IDEA IN THE GRIPPER: a soft finger touches an egg with a large area and holds it. A hard finger with a small area breaks it.

Ask: "Why do farmers let air out of the tyres before they drive into the field?" The tyre gets flatter, the area grows, the pressure falls.`,
  );
  await fig(s, A + P + 'topic5_contact.png', 'Contact areas drawn to the same scale: heel 1 square centimetre, four small wheels 16, two dog feet 30, two shoes 350, two tracks 1,200 square centimetres, with the pressure of each', {});
  formula(s, eq('press'), ['**p** ground pressure', '**W** weight in newtons', '**A** area that touches the ground, in square metres'], 5.7, 5.1, 7.03, 1.45, { fs: 24, split: 2.4, size: 16 });

  s = D.slide(
    'Text left',
    'Who sinks into the sand?',
    [
      'Each line of the chart is ten times more than the one before. Between the tracks and a small heel lies a factor of more than 1,000.',
      'In dry sand, a formula gives these depths for the robot of 60 kg: small wheels **15 mm**, wide wheels **3.5 mm**, tracks **0.1 mm**.',
      'A wheel that has sunk in must climb out all the time, as if the ground went uphill. This costs energy.',
      '**On soft ground:** wide tyres with little air, or tracks.',
    ],
    `SOFT GROUND (3 min)
The depths come from the formula of Bekker with values for a dry sand (LETE sand) from the book by Wong: small wheels 368 kPa, width 2 cm: 15 mm. Wide wheels that touch the ground with 3 × 5 cm each (98 kPa, width 3 cm): 3.5 mm. Tracks, width 10 cm: 0.1 mm. The formula is made for flat plates. For small wheels it is only an estimate. A5.G3 has the details.

Ask: "Where does a robot dog stand in this chart?" Between the person and the wheels. Its feet sink in, but it can lift them out.

A farmer has another worry: heavy machines press the soil together, and plants grow badly there. Light robots are interesting for this reason.`,
  );
  s.addChart(
    pres.charts.BAR,
    [
      {
        name: 'kPa',
        labels: ['Two tracks', 'Person, standing', 'Robot dog, trotting', 'Four small wheels', 'Heel of a shoe'],
        values: [5, 21, 110, 370, 5900],
      },
    ],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 4.2, barDir: 'bar',
      chartColors: [H.HX.k, H.HX.s, H.HX.t, H.HX.a, H.HX.i],
      barGapWidthPct: 45,
      ...D.chartFonts,
      catAxisLabelFontSize: 15, valAxisLabelFontSize: 13,
      valAxisLogScaleBase: 10, valAxisMinVal: 1, valAxisMaxVal: 10000, valAxisLabelFormatCode: '#,##0',
      showValue: true, dataLabelFontSize: 15, dataLabelFormatCode: '#,##0', dataLabelColor: X.INK,
      showLegend: false, showTitle: true, title: 'Pressure on the ground in kPa (each line: ten times more)', titleFontSize: 15, titleColor: X.INK,
      altText: 'Bar chart: tracks 5, person 21, robot dog 110, four small wheels 370, heel of a shoe 5,900 kilopascal',
      objectName: 'Ground pressure',
    },
  );
  D.card(s, 5.7, 5.7, 7.03, 0.75);
  D.txt(s, 'Wide wheels in this example: 60 kg on four times 3 × 5 cm, 98 kPa.', { x: 5.95, y: 5.7, w: 6.55, h: 0.75, fontSize: 17, valign: 'middle' });
  src(s, `Sand: values and formula in ${cites('wong2008')}. Masses and areas: examples.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Wheels, tracks or legs?',
    null,
    `CHOICE (4 min)
Read the table column by column. Wheels win on every prepared floor. Tracks win on soft ground. Legs win where there is no continuous way, because they need only single good places for the feet.

WHY NOT TRACKS EVERYWHERE? To turn, a track must be dragged sideways over the ground. That costs energy, damages carpets and makes the position from the encoders unreliable.

LEGS need many motors, energy even when standing, and difficult software. How robots walk is lecture B1.

CLASSROOM GAME: name a place, the class answers. Supermarket (wheels). Collapsed house (tracks or legs). Vineyard on a slope (tracks). Offshore platform with stairs (legs). Mars (six wheels on joints).

CHANGE THE GROUND: often the best answer is a small ramp over the door sill. In a warehouse one can also level the floor and paint lines on it.`,
  );
  D.table(
    s,
    [
      ['', 'Wheels', 'Tracks', 'Legs'],
      ['**Office, hall**', '[[k|best]]', 'work, but damage carpets', 'work, need more energy'],
      ['**Grass, gravel**', 'large wheels with springs', '[[k|good]]', '[[k|good]]'],
      ['**Mud, sand, snow**', 'only wide ones', '[[k|best]]', 'feet sink in'],
      ['**Stairs, rubble**', '[[a|no]]', 'some can', '[[k|best]]'],
      ['**Energy per metre**', '[[k|lowest]]', 'higher', 'highest'],
      ['**Position from the motor sensors**', '[[k|good]]', '[[a|poor in turns]]', 'medium'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 2.85, 2.85, 2.83], fs: 17, rowH: [0.48, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  D.card(s, 0.6, 5.5, 12.13, 0.95);
  D.txt(s, '**Can you change the ground?** A small ramp over a door sill is often easier than a robot that climbs door sills.', { x: 0.85, y: 5.5, w: 11.65, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `Comparison of ways to move: ${cites('siegwart2011')}.`, 0.6, 6.6);

  // ════════════════════════════════════════════════ A5.2
  D.section('A5.2 Materials and processes', 'A5.2');

  s = opener(
    'A5.2',
    'What is a robot made of?',
    ['Aluminium, steel, plastic, carbon fibre, even wood. First we need two words, strong and stiff. Then we choose a shape, a material and a way to make the part.'],
    'About 65 minutes',
    `Transition slide (1 min). A good place to start the second session.
A gear grows layer by layer, as in a 3D printer. Its teeth are slanted. A milling machine would need a special tool for them.

Ask: "Who has used a 3D printer? What was the first thing that broke?" The answers usually lead directly to the slides about layers.

If you have old parts from a workshop, bring them: a bent sheet, a milled block, a printed bracket, a piece of carbon tube. Let them go through the rows. Students feel weight and stiffness better than they read them.`,
  );
  await D.fit(s, G + P + 'slide14_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a gear with slanted teeth grows layer by layer under a nozzle');

  s = D.slide(
    'Text left',
    'Strong and stiff are two different things',
    [
      '**Strong** means: it carries a large load before it breaks or stays bent.',
      '**Stiff** means: it bends very little under a load.',
      'A fishing rod is strong, but it bends. A glass rod is stiff, but it breaks early. A steel bar is both. Dry spaghetti is neither.',
      'A robot arm needs both. In a collision it must be strong. When it places a small part, it must be stiff: every millimetre of bending is an error.',
    ],
    `TWO WORDS (3 min)
Bring a plastic ruler, a strand of dry spaghetti, a rubber band. For each: "Strong? Stiff?" Let the class sort them into the four boxes.

In daily language the two words are mixed. In engineering they are measured in different ways, and the numbers come on the next slides.

Rubber is an interesting case: it is very soft, but hard to break. For a gripper finger that is exactly right.

There is a third property, toughness: how much energy a material takes in before it breaks. It must be strong and also stretch a lot. Glass is not tough. Steel is. A tough part warns you before it breaks, because it bends first.

Ask: "Which part of a robot should be soft?" Fingers, tyres, feet, covers near people.`,
  );
  {
    const x0 = 6.75, y0 = 1.35, w = 2.9, h = 2.35, gap = 0.16;
    [
      [0, 0, 'Fishing rod', 'strong, soft', X.S],
      [1, 0, 'Steel bar', 'strong, stiff', X.OK],
      [0, 1, 'Dry spaghetti', 'weak, soft', X.G],
      [1, 1, 'Glass rod', 'weak, stiff', X.T],
    ].forEach(([i, j, a, b, c]) => {
      const x = x0 + i * (w + gap), y = y0 + j * (h + gap);
      D.card(s, x, y, w, h);
      // a bar held at the left, bent a little or a lot
      rect(x + 0.25, y + 0.45, 0.12, 0.7, X.INK, 'Wall');
      const n = 10, L = 2.1, sag = i ? 0.05 : 0.62;
      for (let k = 0; k < n; k++) {
        const f = (u) => [x + 0.37 + L * u, y + 0.8 + sag * (u * u * (3 - u)) / 2];
        D.line(s, ...f(k / n), ...f((k + 1) / n), { color: c, w: j ? 3 : 8 });
      }
      D.txt(s, [`**${a}**`, b], { x: x + 0.2, y: y + 1.55, w: w - 0.4, h: 0.7, fontSize: 16, color: c === X.OK ? X.INK : X.INK });
    });
    D.txt(s, 'strong', { x: 5.7, y: 2.3, w: 0.95, h: 0.4, fontSize: 17, bold: true, align: 'right' });
    D.txt(s, 'weak', { x: 5.7, y: 4.8, w: 0.95, h: 0.4, fontSize: 17, bold: true, align: 'right' });
    D.txt(s, 'soft', { x: x0, y: 6.25, w, h: 0.35, fontSize: 17, bold: true, align: 'center' });
    D.txt(s, 'stiff', { x: x0 + w + gap, y: 6.25, w, h: 0.35, fontSize: 17, bold: true, align: 'center' });
  }

  s = D.slide(
    'Text left',
    'Stress: a force shared by an area',
    [
      'A thick rope carries more than a thin one. So we compare the force per area. This is the **stress σ** (sigma).',
      'Its unit is newton per square millimetre, also called **megapascal**, MPa.',
      '**Example.** 1 kg on a wire of 1 mm² gives 9.8 MPa.',
      'Simple building steel can take 235 MPa before it stays stretched. This limit is reached with 24 kg on the wire, and with 300 kg on a rod 4 mm thick.',
    ],
    `STRESS (3 min)
1 kg × 9.81 = 9.8 N on 1 mm²: 9.8 MPa.
235 N per mm² / 9.81 = 24 kg per mm².
A round rod with a diameter of 4 mm has π × 2² = 12.6 mm². 12.6 × 24 = 301 kg.
These loads are the limit and no safe loads. The next slides add a reserve. The 235 MPa are valid for thin pieces, thick ones have a little less.

Pressure on the ground and stress in a rod are the same kind of number: force divided by area. In the ground we used kPa, in metal MPa, a thousand times larger.

Show a rod or a knitting needle with a thickness of 4 mm. If it were made of this steel, it would keep its shape up to the weight of four adults. This is a calculation without any reserve. Nobody hangs on a rod to try it.

Ask: "Then why is a robot arm not made of 4 mm rods?" Because it would bend. That is the difference between strong and stiff.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.85);
    rect(6.1, 1.6, 6.23, 0.16, X.INK, 'Ceiling');
    [
      ['wire, 1 mm²', 6.9, 0.035, '1 kg', '9.8 MPa', 0.5, X.S],
      ['wire, 1 mm²', 9.0, 0.035, '24 kg', '235 MPa', 0.75, X.A],
      ['rod, 4 mm', 11.1, 0.13, '300 kg', '235 MPa', 1.1, X.A],
    ].forEach((q) => {
      rect(q[1] - q[2] / 2, 1.76, q[2], 1.35, X.G, q[0]);
      rect(q[1] - q[5] / 2, 3.1, q[5], q[5], q[6], q[3], { r: 0.05 });
      D.txt(s, q[3], { x: q[1] - 0.75, y: 3.1, w: 1.5, h: q[5], fontSize: q[5] > 1 ? 18 : q[5] > 0.6 ? 16 : 14, bold: true, color: X.W, align: 'center', valign: 'middle' });
      D.txt(s, q[0], { x: q[1] + 0.12, y: 2.2, w: 1.35, h: 0.55, fontSize: 14, color: X.G });
      D.txt(s, q[4], { x: q[1] - 1.0, y: 4.55, w: 2.0, h: 0.4, fontSize: 18, bold: true, align: 'center', color: q[6] });
    });
  }
  formula(s, eq('sig'), ['**σ** stress in MPa', '**F** force', '**A** area of the cross-section'], 5.7, 5.35, 7.03, 1.2, { fs: 22, split: 2.4, size: 15 });
  src(s, `Steel S235: ${cites('ovako_s235')}.`, 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Pull a rod until it breaks',
    [
      'A machine pulls a steel rod slowly. First the rod gets a little longer and **springs back** when the machine lets go. This is called **elastic**.',
      'Above a certain stress it **stays stretched**. This limit is the **yield strength**: at least 235 MPa for the steel S235.',
      'The highest stress is the **tensile strength**: at least 360 MPa. Then the rod gets thin at one place and breaks.',
      'A robot part must stay in the first region, so that it keeps its shape.',
    ],
    `TENSILE TEST (3 min)
The curve in the animation is a drawing with the two values of S235 from a data sheet: yield strength at least 235 MPa, tensile strength 360 to 510 MPa. Horizontal: not to scale.

In the elastic region a steel rod of 1 m gets only 1.1 mm longer until it reaches 235 MPa. Aluminium 6061 gets 4 mm longer until its yield strength of 276 MPa.

DEMONSTRATION: a paper clip. Bend it a little: it springs back. Bend it more: it stays bent. You have crossed the yield strength.

PLA and glass have almost no second region. They break without warning.

THE SLOPE of the first straight line tells how stiff the material is. It is called Young's modulus, E. Two slides later it appears in the formula for bending.`,
  );
  await fig(s, G + P + 'topic2_pull_test.gif', 'Animation: a steel rod is pulled in a machine. Up to 235 megapascals it springs back, then it stays stretched, at 360 it gets thin and breaks', {
    key: 'Below the **yield strength** a part springs back.',
    fs: 18,
    src: `Steel S235: ${cites('ovako_s235')}. The shape of the curve is a drawing.`,
  });

  s = D.slide(
    'Text left',
    'A safety factor keeps a reserve',
    [
      'Real loads are never known exactly. Somebody leans on the robot. It drives over a door sill.',
      'So we plan with a reserve. The **safety factor** says how many times the planned load a part could carry before it stays bent.',
      '**Example.** 100 kg hang on a rod of 4 mm: 78 MPa. The steel can take 235. The safety factor is 3.',
      'Choose a larger factor when people can be hurt, or when the load comes again and again.',
    ],
    `SAFETY FACTOR (3 min)
100 kg × 9.81 = 981 N on 12.57 mm² = 78 MPa. 235 / 78 = 3.0.

There is no single right value. For lifting machines, pressure vessels and aircraft, rules and standards prescribe it. For a student robot one often starts with 2 to 4 against yielding and tests the part.

ABSOLUTELY NO improvised lifting of people or over people, whatever the calculation says.

Ask: "Why not always take 10?" The part gets heavier. The motors must be larger, the battery too, and the next part has to carry all this.

LINK TO SOFTWARE: timeouts and memory limits are chosen with a reserve in the same way.

A5.G6 shows what to do when a part is bent and twisted at the same time, and why the scatter of the load matters.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.75);
    const y0 = 4.35, k = 2.35 / 235;
    [
      ['in use', 78, X.A, 7.1],
      ['can take', 235, X.OK, 9.3],
    ].forEach((q) => {
      rect(q[3], y0 - q[1] * k, 1.3, q[1] * k, q[2], q[0]);
      D.txt(s, `${q[1]} MPa`, { x: q[3] - 0.3, y: y0 - q[1] * k - 0.42, w: 1.9, h: 0.38, fontSize: 18, bold: true, align: 'center', color: q[2] });
      D.txt(s, q[0], { x: q[3] - 0.3, y: y0 + 0.08, w: 1.9, h: 0.4, fontSize: 17, align: 'center' });
    });
    D.line(s, 6.5, y0, 11.3, y0, { color: X.G, w: 2 });
    D.line(s, 11.1, y0 - 78 * k, 11.1, y0 - 235 * k, { color: X.INK, w: 2.5, both: true, arrow: true });
    D.txt(s, 'reserve', { x: 11.25, y: 2.5, w: 1.3, h: 0.4, fontSize: 17, bold: true });
  }
  D.card(s, 5.7, 5.2, 7.03, 1.35);
  D.eq(s, eq('sf'), 5.85, 5.2, { fs: 19, w: 4.6, h: 1.35 });
  D.txt(s, '235 / 78 = **3**', { x: 10.6, y: 5.2, w: 2.0, h: 1.35, fontSize: 20, valign: 'middle' });
  D.deeper(s, 'A5.G6', 'Stress and safety');

  s = D.slide(
    'Text left',
    'Twice as long bends eight times as much',
    [
      'Our robot gets an arm: an aluminium tube, 30 × 30 mm, wall 2 mm. It carries 2 kg at the end.',
      'With 50 cm the tip goes down by **0.4 mm**, with 100 cm by **3.3 mm**. Twice the length, 2 × 2 × 2 = 8 times the bending.',
      'The stress in the short arm is only 2% of the yield strength. It is strong enough, and still its tip is 0.4 mm too low.',
      'The program does not notice this, because its sensors measure only the joints.',
    ],
    `BENDING (4 min)
Aluminium 6061-T6. Load 2 kg, about 20 N. 50 cm: 20 × 500³ / (3 × 69,000 × 29,419) = 0.41 mm. 100 cm: 3.3 mm.
Stress at the wall: 5 MPa for the short arm, 10 MPa for the long one. Yield strength 276 MPa. The short arm would stay bent only with about 110 kg in the hand.
The weight of the tube itself is left out.

DEMONSTRATION: a plastic ruler. Hold it over the edge of the table with 10 cm free and push the end with one finger. Then with 20 cm free. Everybody feels the factor eight.

Ask: "How can we repair it?" A shorter arm, another shape, another material, a smaller load. Or software: compute the bending and correct for it.`,
  );
  await fig(s, G + P + 'slide05_topic1_bend.gif', 'Animation: two arms made of the same tube with the same load of 2 kilograms, the arm of double length bends eight times as much', {
    key: '**Length has the largest effect.** Make arms short.',
    fs: 18,
    src: `Yield strength 276 MPa: ${cites('protolabs_6061')}. Bending: own calculation.`,
  });

  s = D.slide(
    'Title only',
    'Load, length, material and shape decide how much it bends',
    null,
    `THE FORMULA (4 min)
Read the formula as a sentence: more load and more length bend it more. A stiffer material and a better shape bend it less.

20 N, 500 mm, E = 69,000 N/mm² for aluminium, I = 29,419 mm⁴ for the tube 30 × 30 × 2 mm. I = (30⁴ − 26⁴) / 12.

E is Young's modulus. Steel: 210,000 N/mm² = 210 GPa. So a steel tube of the same size bends three times less, and it is three times heavier.

I is called the second moment of area. It says how far the material is from the middle. The next two slides explain it with pictures. The word "moment" has nothing to do with time.

The formula is valid for an arm that is clamped at one end and loaded at the other. A shelf on two supports has 48 in place of 3. The derivation is in A5.G4.

Ask: "I halve the length and double the load. Does it bend more or less?" 2 / 8 = a quarter.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.65);
  D.eq(s, eq('def'), 0.9, 1.35, { fs: 27, w: 2.9, h: 1.65 });
  D.eq(s, eq('defn'), 4.2, 1.35, { fs: 20, w: 6.0, h: 1.65 });
  D.txt(s, ['**δ** (delta): how far', 'the tip goes down'], { x: 10.45, y: 1.35, w: 2.15, h: 1.65, fontSize: 16, valign: 'middle' });
  [
    ['F', 'Load', 'Twice the load', '× 2', X.A],
    ['L', 'Length', 'Twice the length', '× 8', X.S],
    ['E', 'Stiffness of the material', 'Steel, not aluminium', '÷ 3', X.G],
    ['I', 'Stiffness of the shape', 'Tube, not a solid bar of the same weight', '÷ 7', X.T],
  ].forEach((q, i) => {
    const x = 0.6 + i * 3.08, w = 2.89;
    D.card(s, x, 3.2, w, 3.1);
    D.txt(s, q[0], { x: x + 0.2, y: 3.3, w: 0.7, h: 0.65, fontSize: 32, bold: true, italic: true, color: q[4], valign: 'middle' });
    D.txt(s, q[1], { x: x + 0.85, y: 3.3, w: w - 1.0, h: 0.65, fontSize: 17, bold: true, valign: 'middle' });
    D.txt(s, q[2], { x: x + 0.2, y: 4.15, w: w - 0.4, h: 0.8, fontSize: 17 });
    D.txt(s, q[3], { x: x + 0.2, y: 5.05, w: w - 0.4, h: 0.65, fontSize: 32, bold: true, color: q[4], valign: 'middle' });
    D.txt(s, 'bending', { x: x + 0.2, y: 5.72, w: w - 0.4, h: 0.35, fontSize: 16, color: X.G });
  });
  D.deeper(s, 'A5.G4', 'Beam bending, derived');

  s = D.slide(
    'Text left',
    'The middle of a bar hardly helps against bending',
    [
      'Take a thick bar of foam, draw lines on it, and bend it.',
      'The upper layers get longer. They are pulled. The lower layers get shorter. They are pressed.',
      'The layer in the middle keeps its length. It is neither pulled nor pressed, so it adds almost nothing to the stiffness.',
      'So move the material from the middle to the outside. The result is a **tube**. Bones, bamboo and bicycle frames are built like this.',
    ],
    `WHY A TUBE (3 min)
DEMONSTRATION: a sponge or a pool noodle with straight lines drawn across it. Bend it. The lines move apart on one side and together on the other.

In the animation the bar has seven layers, each 700 mm long before the bending.

A layer that is twice as far from the middle is stretched twice as much, and it also has twice the lever. So it helps four times as much. That is the square in the second moment of area (A5.G4).

THE MIDDLE HAS ANOTHER JOB: it keeps the outer layers apart and stops them from sliding along each other (shear). So a tube needs its side walls, and an I-beam its thin plate in the middle.

DEMONSTRATION 2: a sheet of paper between two books cannot carry a pencil. Rolled to a tube, it carries a phone.

Ask: "Why not make the tube bigger and bigger, with a thinner and thinner wall?" In the end the wall folds, like a drinks can when you step on it. This is called buckling.`,
  );
  await fig(s, G + P + 'topic2_bent_layers.gif', 'Animation: a bar with seven drawn layers is bent. The top layer gets longer, the bottom layer gets shorter, the middle layer keeps its length', {
    key: 'Material far from the middle makes a part stiff.',
    fs: 19,
  });

  s = D.slide(
    'Text left',
    'Same weight, four shapes',
    [
      'All four bars have the same area, so one metre of each has the same mass. The numbers compare their stiffness against a load from above.',
      'The tube is **7 times** as stiff as the solid bar.',
      'A flat bar is very stiff when it stands and very soft when it lies. That is why a shelf board bends.',
      'Robot arms are pushed and twisted from all sides. A tube is stiff in all directions, so it is a good first choice.',
    ],
    `FOUR SHAPES (3 min)
Area 224 mm² each. Solid square 15 × 15 mm: I = 4,181 mm⁴. This is our unit, 1.
Flat bar 45 × 5 mm, lying: 467 mm⁴, 0.1 times. The same bar standing: 37,500 mm⁴, 9 times. But it tips over sideways and folds if it is not guided.
Tube 30 × 30 × 2 mm: 29,419 mm⁴, 7 times.
The drawings have the same scale.

DEMONSTRATION: a plastic ruler, first lying, then standing on its edge. Same ruler, same material.

Ask: "Which way does a door hinge have to carry, and how is its plate placed?"`,
  );
  {
    [
      ['Flat bar, lying', '× 0.1', X.G, [[1.62, 0.18]]],
      ['Solid bar', '× 1', X.S, [[0.54, 0.54]]],
      ['Tube', '× 7', X.T, [[1.08, 1.08], [0.936, 0.936]]],
      ['Flat bar, standing', '× 9', X.A, [[0.18, 1.62]]],
    ].forEach((q, i) => {
      const x = 5.7 + (i % 2) * 3.63, y = 1.35 + Math.floor(i / 2) * 2.6;
      D.card(s, x, y, 3.4, 2.42);
      D.txt(s, q[0], { x: x + 0.2, y: y + 0.1, w: 3, h: 0.35, fontSize: 17, bold: true });
      D.txt(s, q[1], { x: x + 1.85, y: y + 1.0, w: 1.4, h: 0.7, fontSize: 32, bold: true, color: q[2], align: 'right', valign: 'middle' });
      q[3].forEach(([w, h], j) => rect(x + 1.05 - w / 2, y + 1.42 - h / 2, w, h, j ? X.LT : q[2], q[0]));
    });
  }
  D.txt(s, 'Cross-sections with 224 mm² each: 0.6 kg per metre in aluminium.', { x: 5.7, y: 6.5, w: 7.03, h: 0.35, fontSize: 15, color: X.G });

  s = D.slide(
    'Text left',
    'Fold a sheet, and it becomes 60 times stiffer',
    [
      'A flat sheet of aluminium, 2 mm thick, lies on two supports. With 2 kg in the middle it bends by 5.7 mm.',
      'Now fold down 2 cm at two edges of the same sheet. The same load bends it by only 0.09 mm.',
      'The edges stand far away from the middle of the bending. It is the same idea as in the tube.',
      'Car doors, shelves and computer cases are made of folded sheet. For a robot frame it is a cheap and light solution.',
    ],
    `FOLDING (2 min)
Sheet 200 mm wide, 500 mm between the supports, 2 mm thick, load 20 N.
Flat: I = 200 × 2³ / 12 = 133 mm⁴, bending 5.7 mm.
Folded: 164 mm stay flat, two edges point down, 20 mm high. I = 7,957 mm⁴, bending 0.09 mm. Factor 60. The amount of material is the same. The rounding of the corners is left out.

DEMONSTRATION: a sheet of paper over two books cannot carry a pen. Fold it like an accordion: it carries a phone.

WHEN YOU DRAW ONE: the inner radius should be about as large as the thickness of the sheet, holes must keep a distance from the fold. The workshop that bends the sheet has a page with its rules. Read it before you draw.

Ask: "Where in this room do you see folded sheet?" Radiators, lamps, door frames, the projector.`,
  );
  await fig(s, A + P + 'slide19_topic2_sheet.png', 'A flat sheet bends 5.7 mm under 2 kg, the same sheet with folded edges only 0.09 mm', {
    key: '**2 cm of folded edge:** 60 times stiffer, the same material.',
    fs: 19,
  });

  s = D.slide(
    'Text left',
    'Three metals lie on one line',
    [
      'Each point is a material. To the right it is heavier, upwards it is stiffer. Each grid line is ten times more.',
      'On the green line the stiffness **per kilogram** is the same. Steel, titanium and aluminium lie on it.',
      'Why then so much aluminium in robots? For the same mass it has three times the volume of steel. This volume can become a wider tube.',
      '**Carbon fibre** has two points: very stiff along the fibres, and eleven times softer across them than along them.',
    ],
    `MAP OF MATERIALS (4 min)
Such pictures are called Ashby charts, after the engineer Michael Ashby.

Stiffness here is Young's modulus, the E of the bending formula.
Steel 210 GPa and 7.85 kg per litre: 26.8. Titanium 114 / 4.43 = 25.7. Aluminium 69 / 2.70 = 25.6.
Carbon fibre with epoxy, all fibres in one direction: 126 GPa along, 11 GPa across. So along it is almost twice as stiff as aluminium, and across six times softer than aluminium. Plates with fibres in all directions are in between, about 50 GPa.
PLA 3.5 GPa: twenty times softer than aluminium. For covers and brackets this is enough.

Look at wood: a point near the line, for little money. Laser-cut plywood is a serious material for a first robot.

STIFFNESS PER KILOGRAM is the right number for a rod that is pulled. For an arm that is bent, light materials win by more. A5.G5 shows why.

Ask: "Your drone arm vibrates. Do you change the material or the shape?" First the shape.`,
  );
  await D.fit(s, A + P + 'topic2_matmap.png', 5.7, 1.35, 7.03, 4.35, 'Map of materials: density on the horizontal axis, stiffness on the vertical axis. Steel, titanium and aluminium lie on one line. Carbon fibre has two points, along and across the fibres');
  D.card(s, 5.7, 5.8, 7.03, 0.7);
  D.txt(s, 'GPa is the unit of stiffness: 1 GPa = 1,000 N/mm².', { x: 5.95, y: 5.8, w: 6.55, h: 0.7, fontSize: 16, valign: 'middle' });
  src(s, `${cites('ashby2016', 'soden1998', 'protolabs_6061')}.`, 5.7, 6.6, 7.03);
  D.deeper(s, 'A5.G5', 'Stiffness per weight');

  s = D.slide(
    'Title only',
    'Which material for which part?',
    null,
    `CHOICE OF MATERIAL (3 min)
Start with the last column and ask "Why?" for each row.

ALUMINIUM 6061 or 6082 can be milled, drilled and bought as standard profiles with slots. It is a safe first choice.
STEEL for everything that is small and highly loaded: shafts, gears, screws. It costs little.
PRINTING PLASTIC: PLA is easy to print, but it becomes soft at about 60 °C. Near a motor or in a car in summer take PETG, ABS or nylon.
CARBON FIBRE: drilling and cutting make dust that must not be breathed in. Work with suction and a mask.
PLYWOOD: laser-cut in minutes. The layers are glued with the grain in turns, so that it is strong in both directions.
RUBBER AND TPU: where contact with people, floors and fruit is wanted.

Ask: "Which of these can you buy within one hour from here?" That question decides many projects.`,
  );
  D.table(
    s,
    [
      ['Material', 'Strong point', 'Weak point', 'In a robot'],
      ['**Aluminium**', 'Light, easy to cut and drill', 'Gets tired under many loads (A5.7)', 'Frames, arms, housings'],
      ['**Steel**', 'Strong, stiff, cheap', 'Heavy, most types rust', 'Shafts, gears, screws'],
      ['**Printing plastic**', 'Any shape, ready the next day', 'Weak between the layers, PLA gets soft at 60 °C', 'Brackets, covers'],
      ['**Carbon fibre**', 'Stiff and very light', 'Only along the fibres, expensive', 'Drone arms, masts'],
      ['**Plywood**', 'Light, cheap, laser-cut in minutes', 'Does not like water', 'First versions of a frame'],
      ['**Rubber, TPU**', 'Soft, good grip', 'Wears down', 'Tyres, feet, gripper fingers'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 3.4, 3.73, 2.8], fs: 16.5, rowH: [0.48, 0.66, 0.6, 0.76, 0.66, 0.66, 0.6] },
  );
  src(s, `Materials in general: ${cites('ashby2016')}. PLA and heat: ${cites('farah2016')}.`, 0.6, 6.5);

  s = D.slide(
    'Text left',
    'Four ways to make a part',
    [
      '**3D printing** adds plastic layer by layer. Drawn in the evening, in your hand the next morning.',
      '**Milling** starts with a solid block and cuts away what is too much. The part is exact and strong. A round tool cannot make a sharp inner corner.',
      '**Laser cutting and bending** starts with a flat sheet. The bent edges make it stiff.',
      '**Injection moulding** presses hot plastic into a steel form. The form is expensive, each part is cheap.',
    ],
    `FOUR WAYS (4 min)
Go through the drawings with one part in mind: the bracket that holds a camera. How would it look when it is printed, milled, bent, moulded?

A computer controls the milling machine: CNC means computer numerical control. The program for it is a list of positions and speeds, like a robot program.

A fifth way is casting: liquid metal in a form. Housings of gearboxes are made like this.

TIP FOR PROJECTS: draw the first version so that it can be laser-cut. It forces you to think in simple shapes.

A video of a milling machine and of an injection moulding machine, two minutes each, helps here more than words. Search for one before the lecture.`,
  );
  await fig(s, A + P + 'topic2_methods.png', 'Four drawings: a printer adds layers, a milling tool cuts into a block, a sheet is bent over an edge, hot plastic is pressed into a form', {
    key: 'Printing adds material, milling removes it, bending and moulding change its shape.',
    fs: 18,
  });

  s = D.slide(
    'Title only',
    'How exact, how fast, how strong?',
    null,
    `COMPARING THE WAYS (3 min)
"Good to about" is what a large online service promises for normal parts without extra agreement. A specialist can do better for more money.
Every number belongs to a certain kind of size:
Printing: melted plastic wire (FDM), a simple desktop machine, ±0.5 mm, for large parts ±0.5% of the size.
Milling: metal, sizes above 6 and up to 30 mm, ±0.1 mm. For plastic parts of this size the same service promises only ±0.2 mm.
Bent sheet: ±0.25 mm from a bend to the edge of the sheet (0.254 mm, a hundredth of an inch), and ±1 degree for each bend. The cut itself: ±0.2 mm.
Injection moulding: ±0.25 mm.

WHAT DOES 0.1 MM MEAN? A sheet of paper is 0.1 mm thick. The seat of a ball bearing must be about ten times more exact than that. It needs an extra step: reaming or turning.

TIMES are typical for ordering from a service and depend on the country. A printer in your own lab is the fastest.

Ask: "Which row fits the bracket for a camera that you need tomorrow?"`,
  );
  D.table(
    s,
    [
      ['', 'Good to about', 'From drawing to part', 'Watch out for'],
      ['**3D printing**', '± 0.5 mm, large parts ± 0.5%', 'hours', 'Layers come apart, heat'],
      ['**Milling**, metal', '± 0.1 mm for 6 to 30 mm', 'days', 'Every minute of the machine costs money'],
      ['**Bent sheet metal**', '± 0.25 mm from bend to edge, ± 1°', 'days', 'Only shapes that can be folded'],
      ['**Injection moulding**', '± 0.25 mm', 'weeks', 'The steel form costs thousands of euros'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 3.4, 2.4, 3.33], fs: 18, rowH: [0.52, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 0.6, 5.15, 12.13, 1.1);
  D.txt(s, '**0.1 mm** is the thickness of a sheet of paper. A hole for a ball bearing must be more exact than that and needs an extra step.', { x: 0.85, y: 5.15, w: 11.65, h: 1.1, fontSize: 18, valign: 'middle' });
  src(s, `Tolerances: ${cites('protolabs_tolerances')}. Times and costs: typical, they depend on the service.`, 0.6, 6.5);

  s = D.slide(
    'Text left',
    'How many pieces do you need?',
    [
      'The chart shows the cost of **one piece** in an example. Printing always costs the same. Milling and moulding have a cost at the start, which is shared by all pieces.',
      'Up to about 230 pieces, milling is cheaper than moulding. From 930 pieces on, moulding is even cheaper than printing.',
      'So first ask: **how many?** One piece: print it. Hundreds: compare milling, folding and printing. Many thousands: pay for the steel form.',
    ],
    `COST (3 min)
Assumed prices for a small bracket: printing 6 euros each. Milling 60 euros for the preparation, then 22 each. Moulding 5,000 euros for the form, then 0.60 each. These are example numbers. Ask a service for real ones.

Equal cost: moulding and milling at (5,000 − 60) / (22 − 0.6) = 231 pieces. Moulding and printing at 5,000 / (6 − 0.6) = 926 pieces.
In this example printing is always cheaper than milling. One mills because the part must be exact and strong.

Both axes count in tens.

THE SAME CURVE IN SOFTWARE: a neural network costs a lot to train and almost nothing for each use.`,
  );
  s.addChart(
    pres.charts.LINE,
    [
      { name: '3D printing', labels: J.cost.n.map(String), values: J.cost.pr },
      { name: 'Milling', labels: J.cost.n.map(String), values: J.cost.cnc },
      { name: 'Injection moulding', labels: J.cost.n.map(String), values: J.cost.mold },
    ],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 4.2,
      chartColors: [H.HX.t, H.HX.s, H.HX.a], lineSize: 3, lineDataSymbolSize: 8,
      ...D.chartFonts, catAxisLabelFontSize: 13, valAxisLabelFontSize: 13,
      valAxisLogScaleBase: 10, valAxisMinVal: 0.1, valAxisMaxVal: 10000, valAxisLabelFormatCode: '#,##0.##', catAxisLabelPos: 'low',
      showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK,
      showCatAxisTitle: true, catAxisTitle: 'Number of pieces', catAxisTitleFontSize: 13, catAxisTitleColor: X.G,
      showTitle: true, title: 'Example: cost of one piece in euros', titleFontSize: 15, titleColor: X.INK,
      altText: 'Line chart: printing stays at 6 euros, milling falls from 82 to 22 euros, moulding falls from 5,000 euros to about 1 euro',
      objectName: 'Cost per piece',
    },
  );
  D.txt(s, 'Assumed: printing **6 €** each. Milling **60 €** at the start, then **22 €** each. Moulding **5,000 €** at the start, then **0.60 €** each.', { x: 5.7, y: 5.75, w: 7.03, h: 0.75, fontSize: 16 });

  s = D.slide(
    'Text left',
    'A printed part is weak between its layers',
    [
      'A printer lays one line of plastic next to the other. Along a line the plastic is one piece. Between two layers it is only **glued by its own heat**.',
      'In the animation: same arm, same plastic, same load. Printed lying down, it holds. Printed standing up, it breaks between two layers.',
      'Wood is similar. It splits easily along the grain.',
      'So decide how the part will lie on the printing plate **before** you draw it.',
    ],
    `LAYERS (3 min)
DEMONSTRATION: a piece of firewood or a wooden ice cream stick. It splits along the grain easily, across it hardly.

In laboratory tests on PLA and PETG, parts pulled along the lines fail because the plastic itself tears. Parts pulled across the layers fail because the layers come apart, at a clearly lower stress. How much lower depends on the printer, the temperature and the material.

GOOD LAB HOUR: print two small bars, one lying, one standing, clamp them and hang a bucket on the end. The bucket hangs just above the floor, and all feet stay away. Fill in water until they break. Weigh the bucket. Ten minutes, and the students will remember it.

The animation is a drawing of the principle. The force is not to scale.`,
  );
  await fig(s, G + P + 'slide18_topic2_layers.gif', 'Animation: an arm printed lying down holds the load, the same arm printed standing up breaks between two layers', {
    key: 'The lines of plastic should run **in the direction of the pull**.',
    fs: 18,
    src: `Tests on printed bars: ${cites('ramos2025')}. The animation shows the principle.`,
  });

  s = D.slide(
    'Title only',
    'Turn it, bolt it or split it',
    null,
    `HELP FOR PRINTED PARTS (3 min)
TURN: choose the side that lies on the plate so that the lines run along the pull. It costs nothing.
BOLT: a long steel screw through all layers. The steel takes the pull, the plastic is only pressed together. Layers do not come apart when they are pressed.
SPLIT: a flat L-shaped bracket can lie on its side, then the lines can run along both arms. But if the part is wide, or if it is pulled in three directions, one of the pulls goes across the layers, however it lies. Then print two straight parts and screw them together. All this is about printers that lay down melted plastic wire (FDM).

HEAT: the glass transition is the temperature at which a plastic becomes soft. PLA about 60 °C. PETG about 80, ABS about 100 (rounded, check the data sheet of your material).

Round every inner corner with 2 to 3 mm. A5.7 explains why.

Ask: "A hook for a heavy bag: how do you lay it on the plate?" Flat on its side, so that every line follows the shape of the hook.`,
  );
  await D.fit(s, A + P + 'topic2_print_rescue.png', 0.6, 1.35, 12.13, 3.14, 'Three drawings: a part whose lines run along the pull, a long screw that presses the layers together, an L-shaped bracket made of two parts');
  [
    ['Turn it', 'Lay the part on the plate so that the lines follow the pull.'],
    ['Bolt it', 'The steel screw carries the pull. The plastic is only pressed.'],
    ['Split it', 'No direction is right for all pulls? Print two straight parts, each in its best direction.'],
  ].forEach((q, i) => {
    const x = 0.6 + i * 4.08;
    D.txt(s, q[1], { x: x + 0.12, y: 4.62, w: 3.75, h: 0.95, fontSize: 17 });
  });
  D.card(s, 0.6, 5.7, 12.13, 0.75);
  D.txt(s, '**Keep PLA away from heat.** It becomes soft at about 60 °C, near a motor or in a car in summer.', { x: 0.85, y: 5.7, w: 11.65, h: 0.75, fontSize: 18, valign: 'middle' });
  src(s, `PLA and heat: ${cites('farah2016')}.`, 0.6, 6.6);

  s = D.slide(
    'Text left',
    'A program can look for the best shape',
    [
      'A program divides a plate into 5,400 squares. For each square it computes how much less the arm would bend with more material there.',
      'Then it moves material from squares that help little to squares that help much. This is one round. The amount stays the same.',
      'After 56 rounds a framework is left. It is 6.8 times as stiff as a solid straight bar of the same weight.',
      'This is **topology optimisation**. Neural networks are trained in a similar way (A5.G7).',
    ],
    `TOPOLOGY OPTIMISATION (3 min)
The animation was computed for this course: 120 × 45 squares, 40% of the area may be filled, a wall on the left, a load at the right end. The method is called SIMP. The well-known teaching program of Ole Sigmund for it has 99 lines.

COMPARISON: the straight bar has the same length and the same amount of material and goes from the wall to the load. Compared with a very thin plate of full height and the same amount of material, the framework is only 1.2 times as stiff. But such a thin plate would fold sideways. So the real gain depends on what you compare with.

ANOTHER LOAD: we took the finished framework and pulled it to the right in place of down. Now it has only 0.32 times the stiffness of the straight bar. The program had never heard of this load. We stopped after 56 rounds, because the last ten brought only 0.2%.

Bones do something similar: they get thicker where they are loaded.

Ask: "How would you make this part?" 3D printing, or cutting it out of a plate with a laser or a water jet.

A5.G7 compares it line by line with the training of a neural network.`,
  );
  await fig(s, G + P + 'topic2_topo.gif', 'Animation: a grey plate turns into a light framework in 56 rounds, its stiffness grows to 6.8 times that of a straight bar', {
    key: '**Pulled along its length, this part is 3 times softer than the bar.** Give the program all loads that will happen.',
    fs: 17,
    src: `Method: ${cites('sigmund2001', 'bendsoe2003')}. Own calculation.`,
  });
  D.deeper(s, 'A5.G7', 'Compared with training');

  s = D.slide(
    'Text left',
    'Half a degree of play is a large error at the hand',
    [
      'Gears, screws and bearings need a small gap to move. So a joint can turn a little while its motor does not turn. This free movement is called **play**.',
      'In the animation the shoulder has a play of 0.5 degrees. At a distance of 1 m the hand can move by **8.7 mm**.',
      'The longer the arm, the larger the error. The motor sensor does not see it.',
      '**Test it:** arm down on a support, power disconnected. Hold the motor shaft and move the hand with two fingers.',
    ],
    `PLAY (2 min)
1 m × sin(0.5°) = 8.7 mm. The animation draws the angle 24 times larger, the numbers are true.

Play and bending look similar from outside. The difference: with play the hand moves freely for some millimetres and then stops hard. With bending the resistance grows from the beginning.

WHAT HELPS: gearboxes with little play (harmonic drives, A4), a second sensor at the output side of the gearbox, or a spring that always pushes to the same side.

HOW TO TEST SAFELY: first the three steps of the slide "Looking for the cause": arm down on a firm support, power disconnected, check that nothing moves. Do not hold the arm with your hands, because an arm without power can drop. The play can be felt sideways while the arm lies on its support.

Measure the play of a cheap hobby servo in class: a straw of 30 cm on its horn makes it visible.

Ask: "The gripper misses, once to the left, once to the right. Bending or play?" Play. Bending would always go to the same side.`,
  );
  await fig(s, G + P + 'topic2_play.gif', 'Animation: a play of half a degree in the shoulder lets the arm move by 2.6 mm at 0.3 m, 5.2 mm at 0.6 m and 8.7 mm at 1 m', {});
  D.table(
    s,
    [
      ['Play in the shoulder', 'at 0.3 m', 'at 0.6 m', 'at 1.0 m'],
      ['0.1°', '0.5 mm', '1.0 mm', '1.7 mm'],
      ['0.5°', '2.6 mm', '5.2 mm', '8.7 mm'],
    ],
    { x: 5.7, y: 4.75, w: 7.03, colW: [2.5, 1.51, 1.51, 1.51], fs: 17, rowH: [0.5, 0.5, 0.5] },
  );

  s = D.slide(
    'Title only',
    'Your turn: what would you take?',
    null,
    `CLASS EXERCISE (4 min)
Two minutes in pairs, then collect. There is more than one good answer. What counts is the reason. Our answers are on the next slide.

Choose a material from: aluminium, steel, carbon fibre, hard plastic, soft plastic. Choose a way to make it from: printing, milling or turning, cutting and bending, moulding.

One of the six needs a material that is as soft as possible. Let the class find it.`,
  );
  const parts = [
    ['1', 'A bracket for a camera', 'One piece, needed tomorrow, close to a warm motor', X.A],
    ['2', 'The frame of a small robot', '20 pieces, stiff, cheap, some changes are likely', X.S],
    ['3', 'The shaft in a gearbox', 'Turns millions of times and must be exact', X.T],
    ['4', 'The arm of a drone', '40 cm long, every gram counts', X.S],
    ['5', 'The cover of a vacuum robot', '100,000 pieces, must look good', X.A],
    ['6', 'The fingers for picking tomatoes', 'Every tomato has another shape', X.T],
  ];
  parts.forEach((q, i) => {
    const x = 0.6 + (i % 3) * 4.11, y = 1.35 + Math.floor(i / 3) * 2.1;
    D.card(s, x, y, 3.91, 1.9);
    D.dot(s, x + 0.2, y + 0.22, 0.46, q[3], q[0], { fs: 17 });
    D.txt(s, q[1], { x: x + 0.82, y: y + 0.17, w: 2.95, h: 0.58, fontSize: 17, bold: true, valign: 'middle' });
    D.txt(s, q[2], { x: x + 0.22, y: y + 0.9, w: 3.5, h: 0.9, fontSize: 16 });
  });
  D.txt(s, ['**Material:** aluminium, steel, carbon fibre, hard plastic, soft plastic.', '**Made by:** printing, milling or turning, cutting and bending, moulding.', 'Give a reason for each choice.'], { x: 0.6, y: 5.6, w: 12.1, h: 1.1, fontSize: 17, paraSpaceAfter: 5 });

  s = D.slide(
    'Title only',
    'One good answer for each part',
    null,
    `ANSWERS (3 min)
1. PETG or ABS, because PLA becomes soft near a warm motor. Print it lying down, with a round corner.
2. A second good answer: standard aluminium profiles with slots, screwed together. Heavier, but easy to change.
3. Hardened steel, turned and then ground. No plastic, no aluminium: it is bent and twisted with every turn (fatigue, A5.7).
4. The load on a drone arm comes mainly from one direction, so the fibres can run along the arm.
5. The form costs thousands of euros, but shared by 100,000 pieces it is a few cents.
6. The soft one. The finger adapts itself to the shape, and the software does not need to know the exact shape of the tomato. Researchers call this morphological computation, or soft robotics.`,
  );
  D.table(
    s,
    [
      ['Part', 'Our choice', 'Reason'],
      ['**1  Camera bracket**', 'PETG plastic, printed', 'One piece, tomorrow. PLA would get soft near the motor'],
      ['**2  Frame**', 'Aluminium sheet, cut and bent', 'Stiff and light, a changed drawing costs little'],
      ['**3  Gearbox shaft**', 'Hard steel, turned and ground', 'Survives millions of turns, very exact'],
      ['**4  Drone arm**', 'Carbon fibre tube', 'Stiff and light, the load comes from one direction'],
      ['**5  Cover**', 'Plastic, moulded', 'The cost of the form is shared by 100,000 pieces'],
      ['**6  Tomato fingers**', 'Soft plastic or rubber', 'The finger takes the shape of the tomato'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 3.9, 5.33], fs: 17, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );

  // ════════════════════════════════════════════════ A5.7
  D.section('A5.7 Vibration, fatigue, screws, cables', 'A5.7');

  s = opener(
    'A5.7',
    'What breaks after a thousand hours?',
    ['On the first day everything works. Then come vibration, repetition and dust. A load that is harmless once can break a part when it comes a million times.'],
    'About 45 minutes',
    `Transition slide (1 min).
Three times the same bar, clamped on the left. It can swing in different ways: slowly as a whole, or faster with quiet points in between. Every part has such favourite movements. They are called modes.

Ask: "Where have you met this?" A swing on the playground, the washing machine at one certain speed, the mirror of a bus, a guitar string.`,
  );
  await D.fit(s, G + P + 'slide22_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: three bars swing in their first, second and third mode');

  s = D.slide(
    'Text left',
    'Every part has its own rhythm',
    [
      'Three cameras stand on three masts. The floor shakes with 2 pushes per second. The middle mast swings ten times as far as the floor.',
      'After one push, a mast swings with its own rhythm. This is its **natural frequency**, in **hertz** (Hz), swings per second.',
      'The middle mast has 2.0 Hz, like the floor. Each push comes at the right moment and adds to the swing. This is called **resonance**.',
      'In a robot the pushes come from wheels, motors, propellers and gears. They blur the camera pictures.',
    ],
    `RESONANCE (4 min)
The animation is a simulation of three masses on springs with 5 percent damping. Natural frequencies 1.3, 2.0 and 3.1 Hz. The floor shakes with 2.0 Hz. The camera moves 0.7, 10.0 and 1.7 times as far as the floor.

Let the class guess first: "Which mast swings most?" Many say the longest one.

DEMONSTRATION: a heavy key on a string of 25 cm. Move your hand very slowly: the key follows. Very quickly: the key stands almost still. With one swing per second: a tiny movement of the hand is enough for a large swing. All three cases of the picture with one key.

CASE FROM PRACTICE: a robot with a tall mast drives over tiles of 10 cm with 0.6 m/s. Its wheels meet 6 gaps per second. If the mast has 6 Hz, the camera picture shakes at this speed and is calm at 0.4 and 0.8 m/s. To drive a little faster or slower is a good repair.

Ask: "How do you find the frequency of your mast?" With the robot switched off, push the mast once and film it in slow motion, or tape a phone with an acceleration app to it.`,
  );
  await fig(s, G + P + 'topic7_resonance.gif', 'Animation: the floor shakes twice per second, the mast with a natural frequency of 2 hertz swings ten times as far as the floor, the longer and the shorter mast swing much less', {
    key: 'Neither the longest nor the shortest mast swings most, but the one with **the rhythm of the floor**.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'The more it bends, the slower it swings',
    [
      'Stiff parts swing fast, heavy parts swing slowly. One number contains both: how far the part bends under its load.',
      'So a ruler is enough for an estimate: measure the bending in millimetres and use the formula.',
      '**Example.** Our arm of 50 cm bends by 0.4 mm under 2 kg. It swings with 25 Hz. The arm of 1 m bends by 3.3 mm and swings with 9 Hz.',
      'A motor controller that corrects too fast can start such a swing itself.',
    ],
    `FREQUENCY FROM BENDING (3 min)
f = 1/(2π) × sqrt(k/m), and the bending is δ = m g / k. So f = 1/(2π) × sqrt(g/δ). With g = 9,810 mm/s²: sqrt(9,810) / 6.283 = 15.8.
0.1 mm: 50 Hz. 0.41 mm: 25 Hz. 1 mm: 15.8 Hz. 3.3 mm: 8.7 Hz. 4 mm: 7.9 Hz.

The formula is an estimate for one mass at the end of a light arm. The bending must come from the weight of the mass itself.

A RULE FOR CONTROL: with a simple controller, a joint can react with at most about a third of the natural frequency that the arm has with the joint held still. For 25 Hz that is about 8 Hz. More in A5.G8.

DEMONSTRATION: a ruler over the edge of the table. Push the end down and let go: with 20 cm free it buzzes slowly, with 10 cm fast.

Ask: "The camera on a mast bends it by 1 mm. The propellers turn 16 times per second. What do you do?" Change something. This is resonance.`,
  );
  {
    const xs = [...Array(50)].map((_, i) => (0.1 * (i + 1)).toFixed(1));
    lines(s, xs, [['f', xs.map((d) => 15.76 / Math.sqrt(+d)), 's']], 5.7, 1.35, 7.03, 3.6, {
      title: 'Natural frequency in hertz',
      xt: 'Bending under its own load (mm)',
      xu: 1, xf: '0', x1: 5, lo: 0, hi: 50, unit: 10,
      alt: 'Line chart: the natural frequency falls from 50 hertz at 0.1 mm of bending to 16 hertz at 1 mm and 8 hertz at 4 mm',
    });
  }
  formula(s, eq('fsag'), ['**f** natural frequency', '**δ** bending in millimetres', '1 mm: 16 Hz. 4 mm: 8 Hz.'], 5.7, 5.1, 7.03, 1.4, { fs: 21, split: 3.4, size: 16 });
  src(s, `Natural frequency: ${cites('rao2016')}.`, 5.7, 6.6, 7.03);

  s = D.slide(
    'Text left',
    'Damping makes the peak smaller',
    [
      'A swing gets smaller when something takes energy out of it: rubber, foam, friction. This is called **damping**.',
      'The chart shows how far a camera moves, compared with the floor. At the natural frequency (1.0) a metal mast moves 10 times as far, with more damping 2.2 times.',
      'At fast shaking, to the right of 1.4, the camera moves **less** than the floor. So a very **soft** mounting can protect a camera, too.',
    ],
    `DAMPING, AND WAYS OUT (4 min)
Horizontal: frequency of the shaking divided by the natural frequency. Vertical: movement of the camera divided by movement of the floor.
Little damping (5%): 10 at the natural frequency. More damping (25%): 2.2 at the natural frequency. The highest point of this curve is 2.3, a little to the left, at 0.95. Both curves go through 1 at 1.41, the square root of 2. To the right of it, more damping is slightly worse: at 3.0 the values are 0.13 and 0.22.

THREE WAYS OUT
1. Change the source: another speed, a balanced wheel or propeller.
2. Change the natural frequency: make the mast shorter or stiffer, or mount the camera so softly that its frequency is far below the shaking.
3. Take energy out: rubber feet, foam.

EXAMPLE FOR SOFT MOUNTING: rubber feet that give way by 4 mm: 7.9 Hz. A motor with 25 turns per second shakes with 25 Hz, 3.2 times more. Only 12% of the shaking arrives with little damping, and about 20% with rubber that damps a lot.

Ask: "Rubber feet under a camera of a robot that drives over tiles with 6 gaps per second: good or bad?" With 7.9 Hz, bad: close to resonance.`,
  );
  lines(s, J.amp.q, [['Little damping (metal)', J.amp.a, 'a'], ['More damping (rubber)', J.amp.b, 's']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Movement of the camera / movement of the floor',
    xt: 'Frequency of the shaking / natural frequency',
    xu: 0.5, xf: '0.0', x1: 3, lo: 0, hi: 11, unit: 2,
    alt: 'Line chart: with little damping the movement grows tenfold at the natural frequency, with more damping the highest value is 2.3, a little below the natural frequency. Beyond 1.4 both are below 1',
  });
  D.card(s, 5.7, 5.42, 7.03, 1.1);
  D.txt(s, '**What helps:** another speed, a stiffer or shorter mast, a very soft mounting, or damping.', { x: 5.95, y: 5.42, w: 6.55, h: 1.1, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'A5.G8', 'Vibration and control');

  s = D.slide(
    'Text left',
    'A crack grows a little with every swing',
    [
      'Bend a paper clip once, and it holds. Bend it back and forth ten or twenty times, and it breaks. This is called **fatigue**.',
      'It starts with a tiny crack, often at a scratch or a corner. Each load makes the crack a little longer.',
      'In the animation the crack starts with 0.5 mm. After half of all loads it is only 1 mm long. Almost the whole growth happens at the end.',
    ],
    `FATIGUE, THE IDEA (3 min)
DEMONSTRATION: give paper clips to the first row. Who breaks one with the fewest bends? Usually 5 to 20.

The curve in the animation is calculated with the law of Paris with the exponent 4, from 0.5 mm to 20 mm: after 50% of the loads 1.0 mm, after 75% 1.9 mm, after 90% 4.1 mm, after 95% 6.8 mm. A5.G9 has the formula.

HOW TO FIND A CRACK: look with a lamp and a magnifying glass, use a coloured liquid that creeps into the crack, or measure the natural frequency. A part with a crack is softer, so it swings more slowly.

A broken surface tells the story: the slowly grown part is smooth, often with fine lines like the rings of a tree. The rest is rough. That is the part that broke in the last moment.

Ask: "Which part of your bicycle is loaded most often?" The pedal crank: at every turn.`,
  );
  await fig(s, G + P + 'topic7_crack.gif', 'Animation: a plate is pulled again and again. A crack grows slowly from 0.5 to 1 millimetre in the first half of its life and very fast at the end', {
    key: '**A part can look perfect the day before it breaks.** So machines are inspected regularly.',
    fs: 18,
    src: `Growth of the crack: formula of ${cites('paris1963')}, example values.`,
  });

  s = D.slide(
    'Text left',
    'How many loads does a part survive?',
    [
      'The smaller the stress, the more often a part can carry it. The chart counts the loads in powers of ten: 6 means a million.',
      'Aluminium 6061 yields at 276 MPa. A stress that swings to and fro 500 million times may only have about **97 MPa**, and the curve keeps falling.',
      'For steel the curve becomes almost flat after some million loads.',
      '**Count your loads.** A leg that makes one step per second, 16 hours a day, makes 21 million steps in a year.',
    ],
    `FATIGUE, THE CURVE (3 min)
21 million: 3,600 × 16 × 365.

THE CHART: the vertical axis is a stress that swings, for example 97 means from 97 MPa of pull to 97 MPa of pressure and back. For aluminium 6061-T6 the data sheet gives 97 MPa for 500 million loads. The yield strength of 276 MPa is another test, one slow pull. The material does not become weaker bit by bit: a crack grows in it. The start of the line at a thousand loads is an estimate, 90% of the tensile strength: 279 MPa. The steel is a typical simple structural steel. Its line is flat at the left end, because we never draw it above the yield strength of 235 MPa. Do not design a part from this picture.

THE ALMOST FLAT PART: older books say that steel endures small loads for ever. Tests with a billion and more loads have shown breaks below this limit, too. For most robots the flat part is still a good guide.

10 PERCENT LESS STRESS gives this aluminium part almost 4 times the life.

WHY IT MATTERS FOR SOFTWARE PEOPLE: you decide how the robot moves. A badly tuned controller that trembles produces loads, thousands per hour. Smooth motion (A2.10) makes parts live longer.`,
  );
  lines(s, J.sn.l, [['Aluminium 6061-T6', J.sn.al, 'a'], ['Simple steel (typical)', J.sn.st, 'g']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Swinging stress in MPa that a part survives',
    xt: 'Number of loads until it breaks: 10 to the power of …',
    xu: 1, xf: '0', x0: 3, x1: 9, lo: 0, hi: 300, unit: 50,
    alt: 'Line chart: aluminium falls from 279 MPa at a thousand loads to below 100 MPa at 500 million loads and keeps falling. Steel is level at its yield strength of 235 MPa up to about 40,000 loads, falls to 180 MPa at a million loads and then stays level',
  });
  D.card(s, 5.7, 5.42, 7.03, 1.05);
  D.eq(s, eq('cyc'), 5.9, 5.42, { fs: 19, w: 6.6, h: 1.05 });
  src(s, `${cites('protolabs_6061', 'bathias1999')}. The lines between the known points are simplified.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G9', 'Curves, mixed loads, cracks');

  s = D.slide(
    'Text left',
    'At the edge of a hole the stress is three times as large',
    [
      'A plate is pulled to the left and to the right. Far away from the hole the stress is normal (× 1).',
      'The force must go around the hole. It crowds together at the upper and lower edge. There the stress is **three times** as large.',
      'A smaller hole does not help, as long as the plate is much larger than the hole.',
    ],
    `HOLES (3 min)
The picture is calculated with the exact formula for a wide plate with a round hole (published by the engineer Kirsch in 1898). The colours show the stress in the direction of the pull, compared with the stress far away. On the left and right side of the hole there is almost no stress in this direction. (Across the pull, the material is pressed there.)

COMPARE with water that flows around a stone: it runs faster where it has to squeeze past.

Ask: "Would a smaller hole help?" Let them vote. The answer is no: the factor depends on the shape, not on the size. But a small hole leaves more material in a narrow part, and that helps in another way.

DEMONSTRATION: a strip of paper, pull: it is strong. Make a tiny cut with scissors at the edge, pull again: it tears at once, exactly there.

This effect has a name: stress concentration.`,
  );
  await fig(s, A + P + 'topic7_kirsch.png', 'Calculated stress around a hole in a plate that is pulled to both sides: three times the normal stress at the upper and lower edge of the hole, almost none at its left and right side', {
    key: 'Cracks often start at the edge of a hole.',
    fs: 18,
    src: `Factor 3 at a round hole: ${cites('pilkey2008')}. Picture: own calculation.`,
  });

  s = D.slide(
    'Text left',
    'Round every inner corner',
    [
      'The lines show the way of the force around a cut of 5 mm. At a sharp tip they crowd together.',
      'A saw cut makes the stress about **15 times** as large, a radius of 1 mm **5.5 times**, a radius of 5 mm **3 times**.',
      'In 1954 two passenger jets of the type Comet broke apart in the air. In a test, a crack in the cabin wall started at the corner of a window.',
      'In a design program (CAD) a round corner costs one click.',
    ],
    `CORNERS (3 min)
Formula: 1 + 2 × sqrt(depth / radius). It is exact for an elliptical hole in a wide plate. For a cut at the edge it is a good estimate. Depth 5 mm: radius 0.1 mm: 15. Radius 1 mm: 5.5. Radius 5 mm: 3. A5.G6 uses it again.

THE COMET: the first passenger jet. The cabin was pressurised at every flight, so its wall was loaded and unloaded each time. In a water tank a complete cabin was tested: 1,230 real flights and 1,830 simulated ones, then it failed. The crack started at the corner of a window. Since then aircraft are tested in this way, and their windows have large round corners.

FOR 3D PRINTING: a radius of 2 to 3 mm at the foot of a hook makes it live much longer.

FOR SHAFTS: where a shaft changes from thick to thin, the step needs a round corner too. Many shafts break exactly there.

Ask: "Find a sharp inner corner in this room." Plastic chairs often have white lines at such places: tiny cracks.`,
  );
  await fig(s, A + P + 'topic7_corners.png', 'Three plates with a cut of 5 mm that are pulled: a sharp saw cut gives 15 times the stress, a radius of 1 mm 5.5 times, a radius of 5 mm 3 times', {
    key: '**Large radius, small stress.** And never scratch a part that carries a load.',
    fs: 18,
    src: `Formula for notches: ${cites('pilkey2008')}. Comet: ${cites('faa_comet')}.`,
  });

  s = D.slide(
    'Text left',
    'A tight screw is a stretched spring',
    [
      'When you tighten a screw, it gets a little longer, like a very stiff spring. It pulls the two parts together. This pull is called **preload**.',
      'The parts hold because they are pressed together. Friction between them stops them from sliding.',
      'If the parts are shaken sideways and begin to slip, the screw turns back a little each time. The preload gets smaller, and in the end the screw falls out.',
      'So a loose screw usually did not break. It lost its preload.',
    ],
    `SCREWS, THE IDEA (3 min)
The drawing shows the screw as a spring. The right side shows the idea without numbers. The self-loosening under sideways vibration was described by Gerhard Junker in 1969. His test machine is still used today.

HOW LITTLE IT IS: an M4 screw with 20 mm between head and nut gets only 0.037 mm longer. If the surfaces settle by 0.005 mm, about 10% of the preload is gone. In a joint of twice the length it is half of that. That is why long thin screws hold better than short thick ones (A5.G10).

DEMONSTRATION: two wooden boards, a rubber band around them. Pull the band tight: the boards cannot be shifted. Loose: they slide.

Ask: "Who has ever lost a screw from glasses or a bicycle?" Almost everybody. The reason was the same.`,
  );
  await fig(s, G + P + 'topic7_screw.gif', 'Animation: a screw, drawn as a spring, is tightened and presses two plates together. When the plates are shaken sideways, the tension falls and the screw turns back', {
    key: '**Keep the parts from slipping,** and the screw stays tight.',
    fs: 18,
    src: `Loosening by sideways shaking: ${cites('junker1969')}.`,
  });

  s = D.slide(
    'Text left',
    'How tight is tight enough?',
    [
      'Too loose, and the joint slips. Too tight, and the screw breaks or tears its thread out of the plastic.',
      'The head of a steel screw shows its **class**. Class 8.8 stays bent only above 640 MPa. The table uses 60% of that.',
      'A **torque wrench** clicks at the right torque. For aluminium and plastic use less than the table.',
      'Near motors, use thread glue or a lock nut, and paint a line.',
    ],
    `SCREWS, THE NUMBERS (3 min)
The table is computed, not copied: preload = 60% of the yield strength (640 MPa for class 8.8) times the stressed area of the thread. Torque = 0.2 × diameter × preload. The factor 0.2 stands for usual friction in the thread and under the head. With oil the same torque pulls much harder. Look up the value of the manufacturer for a real machine.

M4 means: diameter 4 mm. 1 Nm is the weight of 1 kg on a lever of 10 cm.

8.8: the first number times 100 is the tensile strength, 800 MPa. The second number says how much of it is reached at the yield strength: 80%, that is 640 MPa.

RULES FOR PROJECT GROUPS
1. Use one or two sizes of screws for the whole robot. Then one tool is enough.
2. Do not drive a metal screw into printed plastic again and again. Use brass inserts that are melted in.
3. Thread glue exists in weak and strong versions. Take the weak one where you open the robot often.
4. After the first hour of driving, switch the robot off and check all screws once.`,
  );
  D.table(
    s,
    [
      ['Steel screw, class 8.8', 'Presses with', 'as much as', 'Tighten with'],
      ...[[0, 200], [1, 340], [2, 560], [3, 790]].map(([i, kg]) => [`**${J.bolt[i][0]}**`, `${(J.bolt[i][2] / 1000).toFixed(1)} kN`, `${kg} kg`, `${J.bolt[i][3].toFixed(1)} Nm`]),
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.38, 1.55, 1.45, 1.65], fs: 17, rowH: [0.5, 0.5, 0.5, 0.5, 0.5] },
  );
  {
    D.card(s, 5.7, 4.05, 7.03, 2.3);
    [
      ['in place', 7.3, 0, X.OK],
      ['has turned', 10.6, 35, X.A],
    ].forEach(([t, x, a, c]) => {
      rect(x - 0.95, 4.25, 1.9, 1.45, 'CFD6DC', 'Part', { r: 0.05 });
      s.addShape(S.hexagon, { x: x - 0.5, y: 4.54, w: 1.0, h: 0.87, rotate: a, fill: { color: X.G }, line: { type: 'none' }, objectName: 'Screw head' });
      const r = (d, L) => [x + L * Math.cos((d * Math.PI) / 180), 4.975 + L * Math.sin((d * Math.PI) / 180)];
      D.line(s, ...r(a, 0.08), ...r(a, 0.47), { color: X.P, w: 6 });
      D.line(s, ...r(0, 0.56), ...r(0, 0.9), { color: X.P, w: 6 });
      D.txt(s, t, { x: x - 1.2, y: 5.8, w: 2.4, h: 0.4, fontSize: 17, bold: true, align: 'center', color: c });
    });
    D.txt(s, 'paint line', { x: 8.35, y: 4.78, w: 1.2, h: 0.4, fontSize: 15, align: 'center', color: AMBER, bold: true });
  }
  src(s, `Own calculation with values from ${cites('iso898-1-2013', 'barrett1990')}.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'A5.G10', 'Joints and bearings');

  s = D.slide(
    'Text left',
    'A cable over a joint needs a loose loop',
    [
      'A cable over a joint is bent with every movement. Its thin copper wires get tired like every other metal.',
      'If it is short and tight, it always bends at the same point. After some time a wire breaks inside. From outside you see nothing.',
      'The robot then fails only in certain positions, and people look for the error in the software.',
      'A loose loop spreads the bending. **Fix the cable on both sides of the joint and leave a loop between.**',
    ],
    `CABLES, THE IDEA (3 min)
For project groups this is one of the most useful slides of the lecture.

The difficult thing is how cables fail: not at once, but sometimes. "The camera disappears when the arm is on the left." Students search in the drivers for days. The first test must be the cable.

HOW TO TEST SAFELY: a bad contact can make the robot jump, and an arm without power can drop. So make the robot safe first.
1. Move the arm down, until it lies in its rest position or on a firm support. Do not hold it with your hands.
2. Disconnect the power of the motors: main switch off, plug or battery out, as the manual of the robot says. The emergency stop is not enough. It stops the robot, but the energy is still connected.
3. Check: give a small command to move. Nothing may move.
The sensor may stay on, if it has its own supply. Then bend the cable by hand and watch the signal. If motors and sensor share one supply: take the cable out and bend it while a multimeter measures the contact.
At a large robot arm only trained people do this.

NUMBERS: a copper wire of 0.08 mm on a bending radius of 20 mm is stretched by 0.2%. A wire of 0.25 mm on the same radius by 0.62%. That is why cables for moving joints consist of very many, very thin wires.

DEMONSTRATION: ask who has a phone charging cable that only works in a certain position. Where is it broken? Directly behind the plug.

Ask: "Where does the cable in your robot bend most?" Let them look at a real robot that is switched off.`,
  );
  await fig(s, G + P + 'slide28_topic7_cable.gif', 'Animation: a tight cable over a joint bends at one point and breaks after some movements, a cable with a loose loop bends a little everywhere', {
    key: '**A sensor fails sometimes?** First arm down and motor power disconnected. Then bend its cable by hand and watch the signal.',
    fs: 17,
  });

  s = D.slide(
    'Title only',
    'Six rules for cables',
    null,
    `CABLES, THE RULES (2 min)
Let a student read each rule, and ask for a counter-example from the lab.

RADIUS: the cable maker igus gives 10 times the outer diameter as a general rule for moving cables. The data sheet of your cable has the exact value. For a cable of 6 mm this means a radius of 60 mm.

CABLE TYPE: ordinary network cable is made for walls. It does not like to be moved.

LONG WAYS: a chain of plastic links (energy chain) guides the cables. For endless turning there are slip rings.

SEPARATION: the currents of the motors are switched thousands of times per second and disturb thin signal cables beside them. More in E4.

PLUG: glue or a cable tie next to the plug takes the pull.

GROUP TASK: five minutes, two groups swap robots (switched off, battery out) and look for broken rules.`,
  );
  await (async () => {
    const list = [
      [md.MdLoop, 'Loop', 'Fix the cable on both sides of a joint. Leave a loop between.', H.HX.s],
      [md.MdArchitecture, 'Radius', 'Bend a moving cable no tighter than 10 times its thickness.', H.HX.t],
      [md.MdPower, 'Plug', 'Hold the cable near the plug, so that the plug carries no load.', H.HX.a],
      [md.MdCable, 'Right cable', 'Use highly flexible cable with thin wires for moving joints.', H.HX.s],
      [md.MdCallSplit, 'Distance', 'Keep motor cables away from sensor cables.', H.HX.t],
      [md.MdLabel, 'Label', 'Write the same name on both ends. A piece of tape is enough.', H.HX.a],
    ];
    for (const [i, q] of list.entries()) {
      const x = 0.6 + (i % 3) * 4.11, y = 1.35 + Math.floor(i / 3) * 2.5;
      D.card(s, x, y, 3.91, 2.3);
      if (q[0]) await D.icon(s, q[0], x + 0.25, y + 0.22, 0.55, q[3], q[1]); // the icon needs the plain colour number
      D.txt(s, q[1], { x: x + 1.0, y: y + 0.22, w: 2.75, h: 0.55, fontSize: 20, bold: true, valign: 'middle', color: q[3] });
      D.txt(s, q[2], { x: x + 0.25, y: y + 0.95, w: 3.45, h: 1.2, fontSize: 17 });
    }
  })();
  src(s, `Bending radius: ${cites('igus_bend')}.`, 0.6, 6.5);

  s = D.slide(
    'Text left',
    'A worn bearing knocks',
    [
      'A **ball bearing** lets a shaft turn easily. Steel balls roll between two rings.',
      'After many turns a tiny pit can break out of the outer ring. Each ball that rolls over it gives a small knock.',
      '**Example.** 7 balls, a shaft with 25 turns per second: geometry says 64 knocks per second. This number is known in advance.',
      'A vibration sensor on the housing records both signals on the right. The knocks are in the lower one, but they are hard to see.',
    ],
    `BEARINGS, THE SIGNAL (3 min)
Bearing in the example: 7 balls of 4 mm on a circle of 15 mm, about the size of a skateboard bearing. Number of balls that pass a point of the outer ring per second: 7/2 × 25 × (1 − 4/15) = 64.2. A5.G10 derives it.

The signals are simulated for this slide: rotation 25 Hz, noise, and in the lower signal 64 knocks per second, each of them ringing for a short time.

DEMONSTRATION: turn a new and an old skateboard bearing with your fingers, close to your ear. The old one scratches and knocks. For a motor, play a recording. To make one yourself: fix a phone or a vibration sensor to the housing while the motor is switched off and unplugged, step back, and then let it run.
NEVER hold a tool, a hand or an ear against a running motor. The tool can slip or be pulled in, and the face would be beside a turning shaft.

Ask: "Can you count the knocks in the lower signal?" In 0.12 seconds there are about 8. It is hard. The next slide sorts the signal.

Rolling bearings are a wear part. How long one lives can be computed from the load (A5.G10).`,
  );
  D.txt(s, '**New bearing**, 0.12 seconds', { x: 5.7, y: 1.35, w: 7.03, h: 0.35, fontSize: 16, color: X.S });
  lines(s, J.vib.t, [['New bearing', J.vib.h, 's']], 5.7, 1.7, 7.03, 2.1, {
    bare: true, xu: 20, xf: '0', x1: 120, lo: -2, hi: 2, unit: 1, ls: 1.75, alt: 'Line chart: vibration signal with a new bearing, a regular wave with noise',
  });
  D.txt(s, '**Worn bearing**, 0.12 seconds', { x: 5.7, y: 3.95, w: 7.03, h: 0.35, fontSize: 16, color: X.A });
  lines(s, J.vib.t, [['Worn bearing', J.vib.w, 'a']], 5.7, 4.3, 7.03, 2.1, {
    bare: true, xu: 20, xf: '0', x1: 120, lo: -2, hi: 2, unit: 1, ls: 1.75, alt: 'Line chart: vibration signal with a worn bearing, the same wave with short extra knocks',
  });
  src(s, 'Simulated signals. Horizontal: time in milliseconds.', 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Sorted by frequency, the damage becomes visible',
    [
      'A program can sort a signal by frequency, like a music app: deep tones left, high tones right.',
      'Both signals have a peak at 25 Hz, the turning shaft, and one at 300 Hz, a gear with 12 teeth.',
      'Only the worn bearing has peaks at **64 Hz**, 128, 193 and 257. These are the knocks.',
      'A program can learn the sound of a healthy robot and report new peaks. Changing the bearing before it fails is called **predictive maintenance**.',
    ],
    `BEARINGS, THE SPECTRUM (3 min)
The tool is the Fourier transform. Students know it from signals and systems.

The peak at 300 Hz is in both signals: a gear with 12 teeth on the same shaft, 12 × 25. It is part of a healthy machine.
The knocks come 64.2 times per second. Their peaks are at 64, 128, 193 and 257 Hz. The housing rings at about 210 Hz after each knock, so the peak at 193 Hz is the highest of them. In practice one uses this ringing: one filters around it and looks at how its strength goes up and down (envelope, A5.G10).

THE AI PART: this is anomaly detection. There are many recordings of the healthy machine and almost none of the broken one, so a normal classifier has too few examples. One trains a model of the healthy state and measures the distance to it. A project for a semester: a phone or a cheap acceleration sensor, a small fan with a closed grille, and a piece of tape on one blade. Sensor and tape are fixed only while the fan is unplugged.

THE TRAP: the sound also changes with speed, load and temperature. A model that has only seen the robot in summer raises the alarm in winter.

Ask: "Which other signals tell us that something is getting worse?" Motor current for the same movement (friction), temperature, time for a movement. They are often already in the log files.`,
  );
  D.txt(s, '**New bearing:** the shaft and the gear', { x: 5.7, y: 1.35, w: 7.03, h: 0.35, fontSize: 16, color: X.S });
  lines(s, J.vib.f, [['New bearing', J.vib.sh, 's']], 5.7, 1.7, 7.03, 2.1, {
    bare: true, xu: 50, xf: '0', x1: 400, lo: 0, hi: 0.5, unit: 0.1, ls: 2.5, alt: 'Line chart: the signal of the new bearing, sorted by frequency, has peaks at 25 and at 300 hertz',
  });
  D.txt(s, '**Worn bearing:** the knocks are new', { x: 5.7, y: 3.95, w: 7.03, h: 0.35, fontSize: 16, color: X.A });
  lines(s, J.vib.f, [['Worn bearing', J.vib.sw, 'a']], 5.7, 4.3, 7.03, 2.1, {
    bare: true, xu: 50, xf: '0', x1: 400, lo: 0, hi: 0.5, unit: 0.1, ls: 2.5, alt: 'Line chart: the signal of the worn bearing has the same peaks at 25 and 300 hertz and new ones at 64, 128, 193 and 257 hertz',
  });
  src(s, `Method: ${cites('randall2011')}. Simulated signals. Horizontal: frequency in hertz.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'Looking for the cause',
    null,
    `DIAGNOSIS (3 min)
Use it as a game: cover the three right columns, read a sign, the class guesses.

SAFETY FIRST, three steps before anybody touches the robot:
1. Arm down, in its rest position or on a firm support. Nobody holds it: an arm without power can drop.
2. Power disconnected: main switch off, plug or battery out, as the manual says. The emergency stop is not enough. It stops the robot, but the energy is still connected. Rules for repair work say this clearly, for example those of OSHA in the USA: a push button does not count as a device that separates a machine from its energy.
3. Check: try to start it. Nothing may move.
The test "Drive faster and slower" needs power. Watch it from a distance.
Take the load out of the hand before you turn a joint.

THE ORDER OF THE SEARCH: look, shake, measure, and only then read the code. The first two take a minute.

The table also shows why logging is so valuable. A picture that is blurred "sometimes" is a mystery. A picture that is blurred at 0.6 m/s is a solved case.

BENDING OR PLAY: always to the same side means bent or bending. Once left, once right means play.

A TIP FOR ALL PROJECT GROUPS: keep a list next to the robot. Date, what happened, what was done. After four weeks the list shows which part has to be built anew.`,
  );
  D.table(
    s,
    [
      ['What you notice', 'Probable cause', 'Quick test', 'Repair'],
      ['**A sensor fails** in one arm position', 'Broken wire', 'Bend the cable', 'New cable, with a loop'],
      ['**A new rattle**', 'Loose screw', 'Look for broken paint lines', 'Tighten it'],
      ['**Blurred pictures** at one speed', 'Resonance of the mast', 'Drive faster and slower', 'Stiffer mast'],
      ['**Misses to the same side**', 'A bent bracket', 'Compare with drawing', 'New part'],
      ['**Misses left and right**', 'Play in a joint', 'Move the hand', 'New gearbox'],
      ['**A motor gets hotter**', 'Dirt, worn bearing', 'Turn the joint', 'Clean it, new bearing'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 2.7, 3.1, 2.73], fs: 16, rowH: [0.46, 0.62, 0.55, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, ['**Before you touch the robot:** arm down on a support, power disconnected, checked. An emergency stop is not enough.', 'Then look, shake and measure. Read the code last.'], { x: 0.6, y: 5.7, w: 12.1, h: 0.8, fontSize: 17.5 });
  src(s, `Safe repair: ${cites('osha1910_147')}.`, 0.6, 6.55);

  // ════════════════════════════════════════════════ wrap up
  D.section('Exercise and wrap-up', 'A5');

  s = D.slide(
    'Text left',
    'This week in simulation: the tall load',
    [
      'Our robot lifts its load of 5 kg, drives to a green line and brakes. Does it stand, lift its back wheels, or fall over?',
      '**1.** Unzip **A5_1_tall_load.zip**. The README has the masses. Compute the limit for a load at 0.3 m, 0.8 m and 1.2 m on paper.',
      '**2.** Open **worlds/tall_load.wbt** in Webots.',
      '**3.** The first run starts by itself. Watch the tilt.',
      '**4.** A **control panel** opens in your browser. The same numbers stand at the top of **controllers/brake/brake.py**.',
    ],
    `THE EXERCISE (3 min)
If you teach in two sessions, show this slide at the end of the first one. The exercise needs only A5.1 and A5.5.

The film shows two runs until the brakes begin to work, both with the load at 80 cm. Both robots drive 2.1 m/s at the green line. Left the robot will brake with 4.5 m/s², right with 10. These are not the values of the first run: the file starts with SPEED 1.5 and BRAKE 3, and then nothing lifts. Let the class vote: "What happens next?" The end of the film comes after the results.

Open the files once on your own computer before the lecture. Nothing has to be downloaded from inside Webots.

The simulator does not know our formula. It computes forces and contacts, step by step. And still the wheels lift almost where the formula says: between 4.7 and 4.8 in place of 4.9 m/s².

The tyres in the simulation hold better than most real ones (friction 1.4), so that the robot tips before it slides.

GOING FURTHER (README): a program that holds the speed while the robot tilts by more than 1 degree, and then brakes on. We tried it with BRAKE 10 and 2.5 m/s: the robot tilts by only 2.3 degrees and does not fall. It stands after 68 cm; without falling and with full braking it would be 31 cm.`,
  );
  await fig(s, G + P + 'topic_sim_question.gif', 'Recording: the same robot drives twice to a green line with 2.1 metres per second. There it will brake, once with 4.5 and once with 10 metres per second squared', {
    cap: '**What happens next?** 2.1 m/s, braking with 4.5 (left) and 10 (right).',
  });
  D.code(
    s,
    '# the values in the file, not the ones of the film\nHEIGHT = 0.8        # m, height of the load\nLOAD   = 5.0        # kg\nSHIFT  = 0.0        # m, load forwards, minus: back\nSPEED  = 1.5        # m/s\nBRAKE  = 3.0        # m/s^2\nSLOPE  = 0          # degrees, downhill',
    5.7, 4.35, 7.03, 2.05, 14.5,
  );

  // picture: A5_panel_pictures.py, part1
  s = D.slide(
    'Text left wide',
    'The control panel: six numbers',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'It draws the tilt over time, and a **map of the limit**: the curve is our formula, the marks are your runs. Circle: stands. Square: lifted. Cross: fell.',
      'Under **Your own values** you can change everything yourself.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser. "Fast" at the top runs the simulation faster than real time.

THE MAP: to the right the height of the load, upwards the braking. The curve is the function limit() of the program. A mark below the curve should be a green circle, a mark above it an orange square or a red cross. The map shows only runs with the same LOAD, SHIFT and SLOPE as now, and only runs that reached the green line and then stopped or fell. All other runs are in the table. The speed is not on the map: runs with the same braking and a different speed lie on the same place, for example in experiments 3 and 7. Compare them in the table. In experiment 6 the students repair limit(), and the curve moves down between their two marks.

Whoever prefers the program changes the values in brake.py, saves the file, and loads the world again. The panel never changes the file.

BRAKE IS AN ORDER: the program slows down the wheels with this value. How fast the robot itself slows down depends on the ground and on the contact of the wheels.

Number 7 in the panel is one more task: from which speed on does the robot fall, when it brakes with 10 m/s²? We found: it comes back from 1.9 m/s and falls from 1.95 m/s.`,
  );
  D.table(
    s,
    [
      ['In brake.py', 'Start value', 'What it is'],
      ['**HEIGHT**', '0.8 m', 'middle of the load above the ground'],
      ['**LOAD**', '5 kg', 'the robot itself has 12 kg'],
      ['**SHIFT**', '0 m', 'load forwards, minus: backwards'],
      ['**SPEED**', '1.5 m/s', 'at the green line'],
      ['**BRAKE**', '3 m/s²', 'how fast the wheels slow down'],
      ['**SLOPE**', '0°', 'downhill, minus: uphill'],
    ],
    { x: 0.6, y: 3.85, w: 6.1, colW: [1.35, 1.25, 3.5], fs: 14.5, rowH: 0.38 },
  );
  await D.fit(s, A + P + 'exercise_panel_first.png', 7.1, 1.35, 5.63, 5.2, 'Control panel in the browser: experiment 1 is open. It asks what the simulator will show for a braking of 4.5 and 5.5 metres per second squared, offers three answers, and has two buttons Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
Write the prediction down before pressing play. A wrong prediction is the interesting one: it shows where your picture of the robot is not right yet.

The results are on the next slide. If students work alone, tell them to stop here first.

The numbers are the same in the README, in the control panel and here. Each button sets all six values, also if somebody has changed the program. Whoever works in the program must put the start values back before each experiment. The panel has one more, number 7 (see the slide before).

The function limit() in the program contains the formula of the lecture. In experiment 6 they repair it. It changes only the prediction (the curve on the map and the number that is printed at the end), and not the braking. A hint for those who are stuck: on a slope, a part of the weight already pulls forwards.

The repaired program needs sin and cos, and the angle in radians:
from math import cos, radians, sin   (first line)
t = radians(SLOPE)   (inside limit())
return G * ((FRONT - forward) / height * cos(t) - sin(t))

Many forget the cosine. This gives 3.2 in place of 3.1 and passes the test with 3.0 and 3.4. So the panel has a third button: SLOPE 20 with BRAKE 1.4. The right formula says 1.2, without the cosine it says 1.5, and in Webots the robot falls over.

Ask at the start of the next lecture: "Whose formula for the slope was right at the first attempt?"`,
  );
  D.table(
    s,
    [
      ['Change', 'Write down before you run it'],
      ['**1  BRAKE** = 4.5, then 5.5', 'The formula says 4.9. Is it right?'],
      ['**2  BRAKE** = 4 with **HEIGHT** = 0.3, 0.8, 1.2', 'At which height do the back wheels lift?'],
      ['**3  BRAKE** = 10, then also **SPEED** = 2.5', 'Do the wheels only lift, or does the robot fall?'],
      ['**4  SHIFT** = −0.12 with **BRAKE** = 5.5', 'Does it help to move the load back by 12 cm?'],
      ['**5  SLOPE** = 10 with **BRAKE** = 4.5', 'The program still says 4.9. Do you believe it?'],
      ['**6**  Keep the slope, repair **limit()**. Test 3.0 and 3.4, then **SLOPE** = 20 with 1.4', 'What is missing in the formula?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.2, 5.93], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.74] },
  );
  D.card(s, 0.6, 5.75, 12.13, 0.85);
  D.txt(s, '**All other values are the start values:** HEIGHT 0.8, LOAD 5, SHIFT 0, SPEED 1.5, SLOPE 0. Each button of the panel sets all six.', { x: 0.85, y: 5.75, w: 11.65, h: 0.85, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
Measured in Webots R2027a with the exercise world. Small differences on other computers are normal. Tilt means: the largest angle between the body of the robot and the floor. The program says "lifted" when both back wheels are in the air for more than 0.02 seconds after the green line, and "fell over" when the robot tilts by more than 60 degrees for half a second.

1. The limit by formula is 4.9. At 4.5 nothing moves, at 5.5 the back wheels lift by 2.5 degrees. At 4.7 they keep the contact, at 4.8 they lose it.
2. Braking with 4: at 0.3 m the limit is 9.5, at 0.8 m 4.9, at 1.2 m 3.5. Only the highest load lifts the wheels, by 2.7 degrees.
3. Braking twice as hard as the limit tilts the robot by 12 degrees, and it comes down again. With more speed it falls. The next slide explains it.
4. Moving the load 12 cm backwards raises the limit from 4.9 to 6.0. The robot stands.
5. On a slope of 10 degrees the robot falls at 4.5, although the program says 4.9.
6. The limit on this slope, with the repaired formula: 9.81 × (cos 10° × 0.498 − sin 10°) = 3.1 m/s². Measured: 3.0 stands, 3.4 lifts by 4 degrees. The harder test on 20 degrees: the formula says 1.2, and with 1.4 the robot falls over.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Limit by formula', 'Result'],
      ['**1**  BRAKE 4.5, then 5.5', '4.9', 'stands, then lifts by 2.5°'],
      ['**2**  HEIGHT 0.3, 0.8, 1.2 with BRAKE 4', '9.5, 4.9, 3.5', 'stands, stands, lifts by 2.7°'],
      ['**3**  BRAKE 10, then also SPEED 2.5', '4.9', 'lifts by 12°, then [[a|falls over]]'],
      ['**4**  SHIFT −0.12 with BRAKE 5.5', '6.0', 'stands'],
      ['**5**  SLOPE 10 with BRAKE 4.5', '4.9 (made for a flat floor)', '[[a|falls over]]'],
      ['**6**  Repaired: BRAKE 3.0, then 3.4', '3.1', 'stands, then lifts by 4.0°'],
      ['**6**  Repaired: SLOPE 20 with BRAKE 1.4', '1.2', '[[a|falls over]]'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.2, 3.3, 3.63], fs: 17, rowH: [0.44, 0.49, 0.49, 0.49, 0.49, 0.49, 0.49, 0.49] },
  );
  D.card(s, 0.6, 5.35, 12.13, 1.2);
  D.txt(s, '**A formula is valid only for the situation for which it was made.** Ours was made for a flat floor. On a slope it needs a second part (A5.G1):', { x: 0.85, y: 5.35, w: 6.6, h: 1.2, fontSize: 17, valign: 'middle' });
  D.eq(s, eq('g1lim'), 7.6, 5.35, { fs: 19, w: 4.9, h: 1.2 });

  s = D.slide(
    'Text left',
    'Lifting is not yet falling',
    [
      'Left: the robot brakes with 4.5 m/s², below the limit. Nothing lifts.',
      'Right: it brakes with 10 m/s², twice the limit. The back wheels lift.',
      'To fall, its centre of mass must get over the front wheels. For this it has to rise by **4.3 cm**, like a ball that rolls over a small hill.',
      'From 1.5 m/s the robot turns by 12 degrees and comes back. In the film it drives 2.1 m/s. This is enough to get over the hill.',
    ],
    `LIFTING AND FALLING (2 min)
The film from the first slide of the exercise, now with its end. The curve below is the tilt in degrees. It is cut at 33 degrees.

Both runs have the load at 80 cm, and the robot drives 2.1 m/s at the green line. In experiment 3 it drives 2.5 m/s. (It speeds up with 1.5 m/s², so for this speed the green line stands further away.) It falls in both cases.

Our own calculation says that the robot falls from 1.8 m/s on when it brakes with 10 m/s². In Webots it still comes back from 1.9 m/s (27 degrees) and falls from 1.95 m/s: this is number 7 in the panel. Why is there a difference? Our calculation turns the robot about a fixed point, like a box on its edge. The real wheel is round: when the robot tilts, it rolls a little forwards on its braked wheels, and the point of contact moves with it. With round wheels the calculation gives 1.96 m/s, close to Webots. A5.G1 has more.

THE HILL: the centre of mass is 30.1 cm above the ground, so 24.1 cm above the front axle (wheel radius 6 cm), and 15 cm behind it. The distance to the axle is sqrt(15² + 24.1²) = 28.4 cm. When the centre of mass is exactly above the axle, it is 28.4 + 6 = 34.4 cm high, 4.3 cm more than before. For a box that turns about a fixed edge the hill would be 3.5 cm.

Ask: "What would you program, if you had a tilt sensor on board?" Stop slowing down for a moment, as soon as the robot tilts. Our robot then comes back, but it needs more distance.`,
  );
  await fig(s, G + P + 'slide38_simulation_ex1.gif', 'Recording: the same robot brakes with 4.5 and with 10 metres per second squared, the second one falls over', {
    key: 'A fast robot with a high load is in danger, also when it hits a **door sill**.',
    fs: 18,
    cap: 'Recorded in Webots R2027a.',
  });

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the topic numbers and ask four students to complete the sentences.

One picture for the whole lecture: the line from the load to the ground. It must stay between the wheels (A5.1), it must hold on to the ground (A5.5), its parts must not bend too much (A5.2), and they must survive repetition (A5.7).

NEXT, part 2: energy for a whole day, robots next to people and in the rain, and the file that tells a computer what the robot looks like.`,
  );
  H.takeaway(s, [
    ['A5.1', 'A robot tips when its weight, together with braking or a curve, points past the wheels. Low and wide is harder to tip.', X.A],
    ['A5.5', 'Only a wheel that presses on the ground can push, and never harder than friction allows.', X.G],
    ['A5.2', 'Strong and stiff are different. Twice the length bends eight times as much, and a tube beats a solid bar.', X.S],
    ['A5.7', 'Small loads that come a million times break parts: at sharp corners, in loose screws, in bent cables.', X.T],
  ], 1.1, 1.25);

  H.quiz(
    [
      {
        name: 'balance and ground',
        ask: [
          'A robot of 20 kg has its centre of mass at 10 cm. You put 10 kg on it, at a height of 60 cm. Where is the common centre now?',
          'The centre of mass is 40 cm high and 20 cm behind the front axle. How hard may the robot brake?',
          'Friction is 0.4. How steep can a ramp be before the robot slides? Does it slide or tip first, if b/h is 0.5?',
          'A wheel without a motor has a radius of 50 mm. It is pushed with a force as large as its load. Which step does it climb?',
        ],
      },
      {
        name: 'parts and time',
        ask: [
          'An arm becomes three times as long. How much more does it bend under the same load?',
          'A bracket gives way by 0.25 mm under the camera. What is its natural frequency?',
          'A printed hook broke at its foot after one week. Name two things to look at first.',
          'The camera on the gripper fails only when the arm is stretched to the left. What do you test first, and how?',
          'A camera on a mast is blurred at 0.6 m/s, but sharp at 0.4 and at 0.8 m/s. Why?',
        ],
      },
    ],
    [
      '(20 × 10 + 10 × 60) / 30 = **27 cm**',
      '9.81 × 0.20 / 0.40 = **4.9 m/s²**. The mass does not matter.',
      'Up to **22°**, because tan 22° is 0.4. It slides first, because 0.4 is smaller than 0.5.',
      'About 30% of the radius: **15 mm**.',
      '3 × 3 × 3 = **27 times**',
      '15.8 / √0.25 = **32 Hz**',
      'The direction of the layers, and whether the inner corner is round.',
      'The cable. First arm down and motor power disconnected. Then bend it by hand and watch the signal.',
      'Resonance. At 0.6 m/s the shaking has the natural frequency of the mast.',
    ],
    `ANSWERS (4 min)
1. (20 × 10 + 10 × 60) / 30 = 800 / 30 = 26.7 cm.
2. 9.81 × 0.20 / 0.40 = 4.9 m/s². The mass does not matter.
3. The angle whose tangent is 0.4 is 21.8 degrees. 0.4 is smaller than 0.5, so it slides before it tips.
4. The push is as large as the load at 29.3% of the radius: 14.6 mm. A wheel with a motor follows another formula, see A5.G3.
5. 3 × 3 × 3 = 27.
6. 15.8 / sqrt(0.25) = 15.8 / 0.5 = 31.6 Hz.
7. The direction of the layers (was it printed standing up?) and the inner corner at the foot (is it round?). A warm place would be a third suspect, if it is PLA.
8. A broken wire. The motor power is disconnected, because a bad contact can make the robot jump. The arm lies on a support, because it can drop without power. The emergency stop alone is not enough.
9. For example tiles of 10 cm: at 0.6 m/s the wheels meet 6 gaps per second, and the mast has 6 Hz. Help: another speed, a stiffer mast, more damping.`,
  );

  D.terms(
    [
      ['Load path', 'The chain of parts through which a load goes down to the ground.', 'A5.1'],
      ['Mass', 'How much material a thing has, in kilograms. It is the same everywhere.', 'A5.1'],
      ['Weight', 'The force with which the Earth pulls on a mass, in newtons. 1 kg is pulled with 9.81 N.', 'A5.1'],
      ['Torque', 'The turning effect of a force: force times its distance to the turning point, in newton metres.', 'A5.1'],
      ['Payload', 'The mass that a robot can carry. For an arm it depends on the distance to the shoulder.', 'A5.1'],
      ['Centre of mass', 'The average place of all mass. For balance, the whole weight acts at this point.', 'A5.1'],
      ['Support area', 'Also support polygon. The area between all points that touch the ground, as if a rubber band were around them.', 'A5.1'],
      ['Tipping', 'Turning over the front wheels or over a side. It begins when the wheels on the other side carry nothing.', 'A5.1'],
      ['Friction', 'The force between two surfaces that resists sliding. It is the only grip a wheel has.', 'A5.5'],
      ['Friction coefficient μ', 'The largest friction force divided by the force that presses the surfaces together.', 'A5.5'],
      ['Suspension', 'Springs or joints that keep all wheels on uneven ground.', 'A5.5'],
      ['Slip', 'The difference between the speed of the surface of a wheel and the speed of the robot, divided by the larger one.', 'A5.5'],
      ['Ground pressure', 'Weight divided by the area that touches the ground, in kilopascal.', 'A5.5'],
      ['Strong', 'It carries a large load before it breaks or stays bent.', 'A5.2'],
      ['Stiff', 'It bends very little under a load. The opposite is soft.', 'A5.2'],
      ['Stress', 'Force divided by the area of the cross-section, in N/mm². The same unit is called megapascal, MPa.', 'A5.2'],
      ['Yield strength', 'The stress above which a part does not spring back completely.', 'A5.2'],
      ['Tensile strength', 'The largest stress that a material reaches when it is pulled until it breaks.', 'A5.2'],
      ['Safety factor', 'How many times the planned load a part could carry before it stays bent or breaks.', 'A5.2'],
      ['Young’s modulus E', 'How stiff a material is, without its shape. Steel 210 GPa, aluminium 69 GPa.', 'A5.2'],
      ['Milling (CNC)', 'A turning tool, guided by a computer, cuts a part out of a solid block.', 'A5.2'],
      ['Topology optimisation', 'A program that finds out where material is needed and leaves out the rest.', 'A5.2'],
      ['Play', 'The free movement of a joint while its motor does not turn.', 'A5.2'],
      ['Natural frequency', 'How many times per second a part swings by itself after one push, in hertz (Hz).', 'A5.7'],
      ['Resonance', 'Pushes that come in the rhythm of the part make the swing larger and larger.', 'A5.7'],
      ['Damping', 'Everything that takes energy out of a swing: rubber, foam, friction.', 'A5.7'],
      ['Fatigue', 'Damage by loads that are harmless once and come very often. A crack grows a little each time.', 'A5.7'],
      ['Stress concentration', 'The larger stress at a hole, a notch or a sharp inner corner.', 'A5.7'],
      ['Preload', 'The tension of a tightened screw. It presses the parts together.', 'A5.7'],
      ['Predictive maintenance', 'Repair at the right time, because signals show that a part is getting worse.', 'A5.7'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['ada2010', 'mcghee1968', ['wong2008', 'Friction of tyres, soft ground'], ['tb3_manual', 'Step of 10 mm'], ['turtlebot3', 'Wheel radius 33 mm'], 'spot_datasheet', 'harrington2004', 'pacejka2012', 'siegwart2011', 'ovako_s235', 'protolabs_6061', 'ashby2016', 'soden1998', 'farah2016', 'protolabs_tolerances', 'osha1910_147', 'ramos2025', 'sigmund2001', 'bendsoe2003', 'rao2016', 'paris1963', 'bathias1999', 'pilkey2008', 'faa_comet', 'junker1969', 'iso898-1-2013', 'barrett1990', 'igus_bend', 'randall2011'],
      },
      {
        head: 'Go deeper',
        ids: ['papadopoulos1996', 'vukobratovic2004', 'olsson1998', 'popov2017', 'caron2015', ['budynas2020', 'Beams, shafts, fatigue, screws, bearings'], 'andreassen2011', 'book1992', 'miner1945', 'iso281-2007', 'skf_608'],
      },
      {
        head: 'To read next',
        ids: [['gordon2003', 'Mechanics in plain words, with stories']],
      },
      { head: 'Robot models, programs, icons', ids: [['menagerie', 'Spot and Stretch 3'], 'material_icons'], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      {
        head: 'Made for this course',
        lines: ['All pictures, animations, charts and calculated values, except the icons'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, in a library catalogue or on the page of the organisation.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A5.G1', 'Tipping with acceleration and slope', 'Derivation, every direction, and the speed that is needed to fall'],
      ['A5.G2', 'Friction models for tyres and feet', 'Coulomb, Stribeck, magic formula, friction ellipse, flat feet'],
      ['A5.G3', 'Steps and soft ground, in formulas', 'Pushed and driven wheels, sinkage after Bekker'],
      ['A5.G4', 'Beam bending, derived', 'From a bent piece to F L³ / 3 E I, and its limits'],
      ['A5.G5', 'Stiffness per weight', 'Which material for a rod, an arm, a plate; fibre angles'],
      ['A5.G6', 'Stress, notches and safety factors', 'Bending plus twisting, notch formula, scatter'],
      ['A5.G7', 'Topology optimisation is training', 'Parameters, loss, gradient, regularisation'],
      ['A5.G8', 'Vibration, isolation and control', 'Transmissibility, modes, and how fast a controller may be'],
      ['A5.G9', 'Fatigue: curves, mixed loads, cracks', 'S-N curve, Goodman, Miner, Paris'],
      ['A5.G10', 'Bolted joints and bearings', 'Torque and preload, joint diagram, bearing life and faults'],
    ],
    `GO DEEPER
Ten items for readers who want derivations, limits and literature. They need derivatives, integrals and vectors.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.`,
  );

  // ──────────────── G1
  s = D.deep(
    'A5.G1',
    'Text left',
    'All forces on one picture',
    [
      'This item derives the tipping limit on a slope, for every direction, and the speed that is needed to fall.',
      'The robot brakes with **a** on a slope **θ**. Seen from on board, the braking is a force m a at the centre of mass, forwards.',
      'Take the torques about the contact point of the front wheel. The weight has two parts: across the slope it holds the robot down (lever b), along the slope it helps to tip it (lever h).',
      'The rest is carried by the back wheels, **2b** away.',
    ],
    `DERIVATION
Torques about the front contact point, rigid robot, no springs, planar motion:
N_back · 2b = m g cos θ · b − m g sin θ · h − m a · h.
θ is positive downhill in driving direction.

The friction force of both axles goes through the line of the ground and has no lever about the contact point. So for a given deceleration a it does not matter which wheels brake. But the wheels decide how large a can be. If only the back wheels brake on a flat floor, a = μ g b / (2b + μ h). With μ = 0.9 our robot reaches 2.3 m/s² and never lifts its back wheels.

Assumption: the centre of mass is in the middle between the axles. Otherwise replace 2b by the wheelbase.

Check with numbers, a = 3 m/s², θ = 0: N_back = 17 × 9.81 / 2 − 17 × 3 × 0.301 / 0.30 = 83.4 − 51.2 = 32.2 N.`,
  );
  await D.fit(s, A + P + 'G1_forces.png', 5.7, 1.35, 7.03, 4.31, 'Robot on a slope of 10 degrees with all forces: weight, inertial force of the braking, normal forces at both axles and the friction force');
  D.card(s, 5.7, 5.75, 7.03, 0.95);
  D.eq(s, eq('g1back'), 5.8, 5.75, { fs: 16, w: 6.83, h: 0.95 });

  s = D.deep(
    'A5.G1',
    'Text left',
    'The limit on a slope, and how the load moves',
    [
      'The back wheels lift when their load is zero. The mass cancels. For θ = 0 the main slide returns, for a = 0 the tangent rule.',
      'Before that, braking moves the load **ΔN** from the back to the front axle. It grows in proportion to a.',
      'Our robot (b = 0.15 m, h = 0.301 m): on a ramp of 1:12 the limit is 4.05 m/s², on 10° it is 3.1. Uphill it grows: on 10° to 6.5.',
      'The back brakes lose their grip first. So a brake control must watch each axle.',
    ],
    `LIMIT AND LOAD TRANSFER
a_max = g (b/h cos θ − sin θ). Values: 0°: 4.89. 4.76° (1:12): 4.05. 10°: 3.11. 15°: 2.18. 20°: 1.24. 26.5°: 0. Uphill 10°: 6.51.

Experiment 6 of the exercise: 3.0 stands, 3.4 lifts.

ΔN = m a h / (2b): for a = 3 m/s² 51.2 N.

With springs the body pitches forwards, the centre of mass moves by a small distance, and the limit gets a little smaller. The transfer is the same in steady braking.

The friction needed at each axle follows from N. If only the back wheels brake, the largest braking is μ N_back / m, and N_back shrinks while you brake (last slide).`,
  );
  {
    const xs = [...Array(43)].map((_, i) => String(-15 + i));
    lines(s, xs, [['limit', xs.map((d) => { const t = (+d * Math.PI) / 180; return Math.max(0, 9.81 * ((0.15 / 0.3012) * Math.cos(t) - Math.sin(t))); }), 't']], 5.7, 1.35, 7.03, 3.55, {
      title: 'Largest braking in m/s² before the back wheels lift',
      xt: 'Slope in degrees, positive = downhill', xu: 5, xf: '0', x0: -15, x1: 27, lo: 0, hi: 8, unit: 2,
      alt: 'Line chart: the braking limit falls from 7.3 metres per second squared at 15 degrees uphill over 4.9 on the flat floor to zero at 26.5 degrees downhill',
    });
  }
  formula(s, eq('g1lim'), null, 5.7, 5.05, 4.35, 1.4, { fs: 18 });
  formula(s, eq('g1tr'), null, 10.2, 5.05, 2.53, 1.4, { fs: 18 });

  s = D.deep(
    'A5.G1',
    'Text left',
    'Every direction: the nearest edge decides',
    [
      'For each edge i of the support area let **d** be the distance from the centre of mass and **n** the direction towards the edge.',
      '**u** is the direction in which everything on board is pushed: forwards when the robot brakes. n and u have length 1.',
      'The same test with another name: the **zero moment point** (centre of mass, shifted by h a / g) must stay inside the polygon. Valid for constant height and without rotation of the body.',
      'If an arm pushes, the height of its force counts, too: use the force-angle margin.',
    ],
    `EVERY DIRECTION
Only edges with n·u > 0 count. The picture uses the same circle for both robots: four wheels at the corners of a square of 30 × 30 cm, three wheels on the circle through these corners, centre of mass in its middle, h = 0.301 m.
Four wheels: 4.9 forwards and sideways, 6.9 along the diagonal. Three wheels, single wheel in front: 6.9 forwards, 4.0 sideways, 3.5 at its weakest (towards the middle of a side, for example backwards). So three wheels are strong towards a wheel and weak towards an edge.

ZERO MOMENT POINT: shift = h a / g. At 3 m/s²: 9.2 cm of 15 cm. The term comes from Vukobratović and is used for humanoid robots (B1).

FORCE-ANGLE MARGIN (Papadopoulos and Rey, 1996). A robot tips about an edge, so each edge is tested by itself:
1. Add up everything that acts on the body, without the forces from the ground: weight, braking, the push of an arm. Keep only the part at a right angle to this edge. A force along the edge cannot tip the robot over it.
2. A moment about the edge also counts. Replace it by a force at the centre of mass (and an opposite one at the edge), and add this force.
3. Measure the angle between this sum and the shortest line from the centre of mass to the edge. Inside the support area it counts as positive, outside as negative. At zero the tipping begins.
4. The smallest angle of all edges, multiplied by the size of the total force, is the margin.
It also works for a mobile robot whose arm pushes against a wall. There the height matters: 10 N at a height of 1 m tip with 10 Nm, at 0.1 m only with 1 Nm.

On uneven ground the contact points do not lie in one plane. Then use the edges between neighbouring contact points in space.`,
  );
  await D.fit(s, A + P + 'G1_edges.png', 5.7, 1.35, 7.03, 3.63, 'Seen from above: tipping limits of a robot with four wheels, 4.9 forwards and sideways and 6.9 diagonally, and of one with three wheels on the same circle, 6.9 forwards, 4.0 sideways and 3.5 in its weakest direction');
  formula(s, eq('g1edge'), 'only edges with **n**·**u** > 0', 5.7, 5.1, 7.03, 1.35, { fs: 20, split: 4.6, size: 15 });
  src(s, `${cites('vukobratovic2004', 'papadopoulos1996')}. Limits in m/s², own calculation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G1',
    'Text left',
    'From lifting to falling',
    [
      'When the back wheels lift, the robot turns about its front contact point, also after it has stopped. It falls if this rotation can lift the centre of mass over the contact point.',
      'The chart is calculated with a **fixed** turning point, like a box on its edge. Each curve ends where our robot begins to fall: at **1.8 m/s** when it brakes with 10 m/s², at 2.2 m/s with 7 m/s². Round wheels allow about 0.2 m/s more.',
      'Worst case: the wheels hit a kerb and stop at once. Then the angular momentum about the front contact decides. In this simple model our robot falls from **1.3 m/s** on.',
    ],
    `FALLING
Equation while the back wheels are in the air: I_o φ'' = m a y − m g x, with y the height of the centre of mass and x its horizontal distance behind the contact point (negative when it has passed it), and I_o the moment of inertia about this point. When the robot has stopped, a = 0. From then on energy decides: it falls if ½ I_o φ'² is larger than m g (sqrt(b² + h²) − y).

EXAMPLE, 1.8 m/s and 10 m/s²: after 0.18 s the robot has stopped. It is tilted by only 6.6 degrees, far from the 26.5 degrees of the balance point. But it turns with 1.34 rad/s, and this is just enough: 0.13 J more than needed. It falls.
I_o = 1.98 + 17 × (0.15² + 0.301²) = 3.90 kg m².

Our simulation against Webots: 1.5 m/s, 5.5 m/s²: 2.2 against 2.5 degrees. 1.5 m/s, 10 m/s²: 11.9 against 11.7. 2.1 m/s, 10 m/s²: falls in both. At 1.8 and 1.9 m/s our calculation says that it falls, and in Webots it comes back (21 and 27 degrees).
With 7 m/s² the critical speed is 2.21 m/s. In Webots the robot comes back at 2.3 and falls at 2.4.

THE CHART shows only the runs in which the robot comes back. Close to the critical speed a very small step in speed gives much more tilt. The grey line is the balance point, 26.5 degrees. A robot that gets further falls, so no run ends with a largest tilt of, for example, 50 degrees.

WHY IS WEBOTS LATER? Our calculation turns the robot about a fixed point, like a box on its edge. But the wheels are round (6 cm) and braked. When the robot tilts, it rolls forwards on them, and the point of contact moves with it. Then the balance point is at 31.9 degrees and not at 26.5, and the centre of mass must rise by 4.3 cm and not by 3.5. The same calculation with round wheels gives 1.96 m/s for 10 m/s² and 2.42 m/s for 7 m/s². This is close to Webots (between 1.90 and 1.95, and between 2.3 and 2.4).

SUDDEN STOP: angular momentum about the contact point before: m v h. After: I_o ω. Energy needed: m g × 3.53 cm = 5.9 J. This gives the formula on the slide: 1.32 m/s. The model assumes that the wheels stick at the kerb and that the robot turns about the point where they touch the ground. At a high kerb the turning point is higher. A calculation with v²/2g = 3.5 cm (0.83 m/s) ignores that a part of the movement is lost in the hit.

This is why speed limits for robots with a high load are useful even when the brakes are gentle: a robot that hits an obstacle does not brake gently.`,
  );
  lines(s, J.fall.v, [['braking 10 m/s²', J.fall.a10, 'a'], ['braking 7 m/s²', J.fall.a7, 's'], ['balance point', J.fall.v.map(() => 26.5), 'g']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Largest tilt in degrees. Where a curve ends, the robot falls',
    xt: 'Speed when the braking starts (m/s)', xu: 0.5, xf: '0.0', x0: 0.5, x1: 2.5, lo: 0, hi: 30, unit: 5,
    alt: 'Line chart: with 10 metres per second squared the tilt grows to 12 degrees at 1.5 metres per second, then very fast, and the curve ends at 1.78 metres per second at the balance point of 26.5 degrees. With 7 the curve ends there at 2.21 metres per second',
  });
  formula(s, eq('g1v'), ['sudden stop at a kerb', '**I** moment of inertia about the front contact: 3.9 kg m²'], 5.7, 5.25, 7.03, 1.3, { fs: 17, split: 4.3, size: 15 });

  // ──────────────── G2
  s = D.deep(
    'A5.G2',
    'Text left',
    'Friction models, from one number to a curve',
    [
      'This item helps to choose a friction model for a simulation or a controller.',
      '**Coulomb:** the friction force is at most μ N. It does not depend on the area, because the real contact area of rough surfaces grows with the load.',
      '**Stribeck:** friction falls when sliding begins. This makes robots jerk at low speed (stick-slip).',
      '**LuGre** also describes the tiny bending of the surfaces before they slide.',
    ],
    `FRICTION MODELS
Rubber does not follow Coulomb's law exactly: its μ gets smaller with higher pressure. That is why wide tyres help racing cars. Popov explains contact and rubber friction in detail.

STICK-SLIP: a slow robot joint stands, the controller increases the torque, the joint jumps, passes the goal, and stands again. Cures: friction compensation, a little vibration (dither), better lubrication. The review by Olsson and colleagues compares the models for controllers.

IN SIMULATORS: MuJoCo, Webots (ODE) and others use Coulomb friction with a friction cone or a pyramid and a small softness. The pyramid allows up to 41% more force along its diagonals.

Most "sim-to-real" problems of walking robots contain a wrong friction value. So it is changed at random in training.`,
  );
  D.table(
    s,
    [
      ['Model', 'It knows', 'Use it for'],
      ['**Coulomb**', 'one number μ', 'planning, simulators'],
      ['**Stribeck**', 'μ falls when sliding begins', 'slow joints, brakes'],
      ['**LuGre**', 'bending before sliding', 'exact controllers'],
      ['**Slip curve**', 'a rolling tyre', 'driving, brake control'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.5, 2.85, 2.68], fs: 16, rowH: [0.46, 0.66, 0.66, 0.72, 0.72] },
  );
  formula(s, eq('g2stri'), ['Index **s**: at rest. Index **k**: while sliding', '**v** sliding speed'], 5.7, 4.85, 7.03, 1.5, { fs: 18, split: 4.35, size: 14.5 });
  src(s, `${cites('olsson1998', 'popov2017')}.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A5.G2',
    'Text left',
    'Tyres: magic formula and friction ellipse',
    [
      'Pacejka’s **magic formula** fits measured tyre curves with four numbers: B (slope), C (shape), D (peak) and E (curvature). s is the slip.',
      'A tyre has one budget of grip for both directions. Used lengthwise, it is missing sideways. The limit is close to an ellipse.',
      '**Example.** Braking with 60% of the grip leaves 80% for steering. With 90% only 44% is left. A blocked wheel cannot steer at all.',
      'Robots with small hard wheels need own measurements. Tables are for car tyres.',
    ],
    `TYRES
Parameters of the chart in the main part (own example values): dry B = 10, C = 1.9, D = 0.90, E = 0.97. Wet B = 12, C = 2.3, D = 0.60, E = 1. Ice B = 4, C = 2, D = 0.10, E = 1.
Peak: dry 0.90 at 18% slip, 0.82 at 100%.

The full model has dozens of parameters and contains load, camber and speed. "Magic" because there is no physical derivation of the shape.

Friction ellipse: sqrt(1 − 0.6²) = 0.8; sqrt(1 − 0.9²) = 0.44.

SKID STEERING: robots with four fixed wheels or tracks turn by sliding sideways. Their turning radius depends on friction and on the position of the centre of mass, so odometry needs a calibration for each floor.

MECANUM WHEELS slip with small rollers and have less usable grip than normal wheels (B1).`,
  );
  {
    // friction ellipse, two halves as lines
    const n = 60, th = [...Array(n + 1)].map((_, i) => (Math.PI / 2) * (i / n));
    const xs = th.map((t) => (100 * Math.sin(t)).toFixed(2));
    lines(s, xs, [['sideways', th.map((t) => +(100 * Math.cos(t)).toFixed(2)), 's']], 5.7, 1.35, 7.03, 3.3, {
      title: 'Grip left for steering, in percent',
      xt: 'Grip used for braking, in percent', xu: 20, xf: '0', x1: 100, lo: 0, hi: 100, unit: 20,
      alt: 'Line chart, a quarter of an ellipse: with 60 percent of the grip used for braking, 80 percent is left sideways, with 90 percent only 44',
    });
  }
  D.card(s, 5.7, 4.75, 7.03, 0.85);
  D.eq(s, eq('g2magic'), 5.85, 4.75, { fs: 16, w: 6.73, h: 0.85 });
  D.card(s, 5.7, 5.7, 7.03, 0.85);
  D.eq(s, eq('g2ell'), 5.85, 5.7, { fs: 15, w: 6.73, h: 0.85 });
  src(s, `${cites('pacejka2012')}. Example parameters.`, 5.7, 6.62, 7.03);

  s = D.deep(
    'A5.G2',
    'Text left',
    'Feet: friction cone and flat soles',
    [
      'A point foot can only press, and its force must stay inside the **friction cone**. With μ = 0.6 the force may lean by at most 31°.',
      'A flat foot can also resist tilting. The **centre of pressure** must stay under the sole. The largest tilting torques are the load times half the width or half the length.',
      'Turning on the spot is limited too, by friction at the sole. Together these limits form the **contact wrench cone**.',
      'Controllers for walking robots check these limits for each foot.',
    ],
    `FEET
Example sole 20 × 10 cm, load 300 N: X = 0.10 m, Y = 0.05 m: at most 30 Nm about the side axis and 15 Nm about the long axis.

Friction cone: arctan(0.6) = 31 degrees. In optimisation the cone is often replaced by a pyramid with four sides. Then the limits are linear. With a quadratic goal this is a quadratic program, which a computer solves very fast. The pyramid is only an approximation: inside the cone it is too strict, around the cone too generous.

Caron, Pham and Nakamura give the closed form for a rectangular sole. The limit on the yaw torque depends on all other components.

When all contacts lie in one horizontal plane, these conditions contain the one of A5.G1: the zero moment point is inside the support area. This condition is necessary, but alone it is not enough. A foot can still slide, or turn on the spot.

Grasping uses the same cones: a finger is a foot that presses against an object (D1).`,
  );
  await D.fit(s, A + P + 'G2_foot.png', 5.7, 1.35, 7.03, 3.63, 'Left: friction cone of a point foot, one force inside holds, one outside slips. Right: flat foot with five limits, such as pressing only, centre of pressure inside the sole and limited turning');
  formula(s, eq('g2cone'), null, 5.7, 5.1, 2.95, 1.3, { fs: 18 });
  formula(s, eq('g2foot'), null, 8.8, 5.1, 3.93, 1.3, { fs: 18 });
  src(s, `${cites('caron2015')}. X, Y: half length and half width of the sole.`, 5.7, 6.5, 7.03);

  // ──────────────── G3
  s = D.deep(
    'A5.G3',
    'Text left',
    'A step, for pushed and for driven wheels',
    [
      'This item gives the formulas behind the curve for steps and for soft ground.',
      '**Pushed wheel:** at the moment of lifting only the corner carries. The torques of push **F** and load **W** about it are equal.',
      '**Driven wheel alone:** the force at the corner points straight up. It must lie in the friction cone of the corner. This limits h/r.',
      '**All wheels driven:** the other wheels push, too. A real robot lies between both cases.',
    ],
    `STEPS
Angle φ between the vertical and the line from the corner to the axle: cos φ = (r − h)/r. Pushed wheel: F/W = tan φ.
Driven wheel without push: the corner force is vertical, W. Its angle to the contact normal is φ, so tan φ ≤ μ. This gives h/r ≤ 1 − 1/sqrt(1 + μ²).

Values: μ = 0.5: 0.11. 0.7: 0.18. 0.9: 0.26. 1.0: 0.29.
For the same angle φ the pushed wheel needs F = W tan φ. So "driven with μ" and "pushed with F = μ W" have the same limit.

TurtleBot3 (10 mm on 33 mm, 0.30) would need μ = 1.03 with one driven wheel at standstill. The robot has two driven wheels, a ball caster, and usually some speed. So the simple formula gives the right size, but it does not explain the data sheet.

Tracks and rocker-bogies climb obstacles higher than the wheel radius, because other contact points push and support.`,
  );
  await D.fit(s, A + P + 'G3_step.png', 5.7, 1.35, 7.03, 3.63, 'A wheel at a step turns about the corner: lever of the push F is r minus h, lever of the load W is the horizontal distance to the corner');
  formula(s, eq('g3step'), 'pushed', 5.7, 5.1, 3.55, 1.0, { fs: 15, split: 2.55, size: 15 });
  formula(s, eq('g3mu'), 'driven', 9.4, 5.1, 3.33, 1.0, { fs: 15, split: 2.45, size: 15 });
  D.txt(s, 'Driven, alone: **μ = 0.5: 11%** of r. **0.7: 18%**. **0.9: 26%**. **1.0: 29%**.', { x: 5.7, y: 6.2, w: 7.03, h: 0.4, fontSize: 15.5 });

  s = D.deep(
    'A5.G3',
    'Text left',
    'How deep does a plate sink?',
    [
      'Bekker’s equation links the pressure **p** with the sinkage **z**. It has three constants for each soil. **w** is the smaller side of the contact area.',
      'Dry sand in the chart: n = 0.793, the two k are 102 and 5,301 (in kN and m).',
      'The robot of 60 kg from A5.5: small wheels (368 kPa, 2 cm) 15 mm, wide wheels (98 kPa, 3 cm) 3.5 mm, tracks (4.9 kPa, 10 cm) 0.1 mm.',
      '**Limits.** The equation is made for flat plates, slow loads and even soil. For small wheels it often predicts too little.',
    ],
    `SOFT GROUND
p = (k_c / w + k_φ) z^n. Solve for z: z = (p / (k_c/w + k_φ))^(1/n).

Wide wheels: (98.1 / (102 / 0.03 + 5,301))^(1/0.793) = 0.0035 m.
Units: k_c = 102 kN/m^(n+1), k_φ = 5,301 kN/m^(n+2).

The values are for LETE sand in the book by Wong (4th edition). There are tables for clay, loam and snow. For a real field, one presses a plate into the ground with a measuring device (bevameter).

From sinkage to resistance: rolling in sand presses a new track all the time. The work per metre is the integral of p over z times the width. So half the sinkage saves more than half of the energy.

Slip makes a wheel sink deeper, because it digs the sand away (slip sinkage). The simple equation does not contain it.

The rover Spirit got stuck in soft ground in May 2009 (NASA, science.nasa.gov/mission/mer-spirit).`,
  );
  lines(s, J.sink.z, [['plate 2 cm wide', J.sink.b2, 'a'], ['plate 10 cm wide', J.sink.b10, 's']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Pressure in kPa that dry sand carries',
    xt: 'Sinkage (mm)', xu: 5, xf: '0', x1: 40, lo: 0, hi: 900, unit: 150,
    alt: 'Line chart: the pressure grows with the sinkage, a plate of 2 cm width reaches 368 kilopascal at 15 mm, a wide plate carries less at the same sinkage',
  });
  formula(s, eq('g3bek'), ['**p** pressure, **z** sinkage', '**n** and both **k**: constants of the soil'], 5.7, 5.25, 7.03, 1.2, { fs: 19, split: 3.4, size: 15 });
  src(s, `Equation and sand values: ${cites('wong2008')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G4
  s = D.deep(
    'A5.G4',
    'Text left',
    'From a bent piece to the second moment of area',
    [
      'This item derives F L³ / 3 E I in two steps and shows when it is wrong.',
      '**Step 1.** A short piece of the beam is bent to a circle with radius R. The middle layer keeps its length. A layer at the distance y gets longer by the part y / R.',
      'Stress is E times this strain, so it grows from the middle to the outside.',
      'Add the torques of all layers, y times σ dA. The integral of y² is called **I**, the second moment of area.',
    ],
    `STEP 1
Assumptions (Euler and Bernoulli): cross-sections stay flat and at a right angle to the middle line, the material is elastic, the bending is small.

The square: one y from the strain, one y from the lever. That is why material far outside counts so much.

Rectangle with width w and height t: I = w t³ / 12. Square tube: (30⁴ − 26⁴) / 12 = 29,419 mm⁴. Round rod: π d⁴ / 64. For parts beside the middle line use the parallel axis theorem: add A d². The folded sheet of the main part is computed like this: 133 → 7,957 mm⁴.

R of our arm at the shoulder: E I / M = 69,000 × 29,419 / 9,810 = 207 m. An almost straight arm.`,
  );
  await D.fit(s, A + P + 'G4_curvature.png', 5.7, 1.35, 7.03, 3.63, 'Left: a short piece of a beam bent to a circle, outer layers are longer, the middle layer keeps its length. Right: the bending moment along an arm falls from F times L at the wall to zero at the load');
  formula(s, eq('g4eps'), null, 5.7, 5.1, 7.03, 0.7, { fs: 16 });
  D.card(s, 5.7, 5.9, 7.03, 0.8);
  D.eq(s, eq('g4m'), 5.85, 5.9, { fs: 15, w: 6.73, h: 0.8 });

  s = D.deep(
    'A5.G4',
    'Text left',
    'From the moment to the bending line',
    [
      '**Step 2.** The curvature 1/R is the second derivative w″ of the bending line. The load gives M(x) = F (L − x).',
      'Integrate twice. At the wall both the bending and the slope are zero.',
      'The table has other common cases. A shelf on two supports bends 16 times less than an arm.',
      'Loads add up: compute each alone and add.',
    ],
    `STEP 2
w'' = F (L − x) / (E I). w' = F (L x − x²/2) / (E I). w = F (L x²/2 − x³/6) / (E I). At x = L: L³/2 − L³/6 = L³/3.

The slope at the end is F L² / (2 E I): the hand also points a little downwards. For our arm: 20 × 500² / (2 × 69,000 × 29,419) = 0.00123 rad = 0.07 degrees. With a gripper of 20 cm this adds 0.25 mm.

Own weight, arm of 50 cm: q = 0.0059 N/mm, bending q L⁴ / (8 E I) = 0.02 mm. Arm of 1 m: 0.37 mm. It grows with L⁴.

Superposition works because the equation is linear.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.95);
  D.eq(s, eq('g4w'), 5.85, 1.35, { fs: 17, w: 6.73, h: 0.95 });
  D.card(s, 5.7, 2.4, 7.03, 0.95);
  D.eq(s, eq('g4d'), 5.85, 2.4, { fs: 17, w: 6.73, h: 0.95 });
  D.table(
    s,
    [
      ['Beam', 'Load', 'Largest bending'],
      ['Arm', 'F at the end', 'F L³ / (3 E I)'],
      ['Arm', 'q along its length', 'q L⁴ / (8 E I)'],
      ['On two supports', 'F in the middle', 'F L³ / (48 E I)'],
      ['Clamped at both ends', 'F in the middle', 'F L³ / (192 E I)'],
    ],
    { x: 5.7, y: 3.55, w: 7.03, colW: [2.75, 2.13, 2.15], fs: 16, rowH: [0.46, 0.54, 0.54, 0.54, 0.54] },
  );
  src(s, `Beam cases: ${cites('budynas2020')}. q: load per length.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'A5.G4',
    'Text left',
    'When the formula is not enough',
    [
      'The largest stress is at the wall, in the outermost layer: 5 MPa in our arm.',
      '**Joints bend, too.** In the example the gearbox doubles the error.',
      '**Thin walls** fold before the material yields (buckling). Thicker walls or ribs help.',
      '**Short, thick arms** also deform by shear. Above a length of ten times the height one can neglect it.',
      '**Large bending** needs a nonlinear model.',
    ],
    `LIMITS
Largest stress: M y / I = 9,810 Nmm × 15 mm / 29,419 mm⁴ = 5.0 MPa.

JOINT STIFFNESS, example values: gearbox 12,000 Nm/rad. It holds the load, 20 N at 0.5 m, and the tube itself, 3 N at 0.25 m: together 10.8 Nm. Angle 10.8 / 12,000 = 0.0009 rad. At the hand 0.45 mm, a little more than the bending of the tube. Data sheets of gearboxes give the torsional stiffness.

So before you order a thicker tube, compute the share of each part: joint, bearing, tube, gripper. They act like springs in a row: their bendings add up.

Industrial robots store such stiffness values in their controller and correct the joint angles for the known load.

SHEAR: for a solid square bar with L = 10 heights, shear adds less than 1% in metal. For a thin-walled tube it is several times more, but still small.`,
  );
  formula(s, eq('g4s'), ['**M** bending moment at the wall', '**y** distance of the outermost layer from the middle'], 5.7, 1.35, 7.03, 1.35, { fs: 21, split: 2.9, size: 15 });
  D.table(
    s,
    [
      ['Arm of 50 cm with 2 kg', 'Error at the hand'],
      ['Bending of the tube', '0.41 mm'],
      ['Bending under its own weight', '0.02 mm'],
      ['Gearbox, 12,000 Nm per radian (example)', '0.45 mm'],
      ['**Sum, if the program ignores it**', '**0.88 mm**'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [4.83, 2.2], fs: 17, rowH: [0.5, 0.52, 0.52, 0.52, 0.56] },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, 'The errors in a chain of parts add up.', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 17, valign: 'middle' });

  // ──────────────── G5
  s = D.deep(
    'A5.G5',
    'Text left',
    'Which number compares materials fairly?',
    [
      'This item shows why the best light material depends on the job.',
      'Take an arm of given length and stiffness. Its cross-section may grow in both directions: k ~ E A² / L³. With m = ρ L A, the mass is proportional to **ρ / √E**.',
      'So for bent arms compare **√E / ρ**, for rods that are pulled **E / ρ**, for plates with free thickness **∛E / ρ**.',
      'For the bent arm, wood is as good as carbon fibre, and aluminium beats steel by a factor of 1.7.',
    ],
    `MATERIAL INDICES (Ashby)
Units: E in GPa, ρ in kg per litre.

Rod: k = E A / L, m = ρ L A, so m = k L² ρ / E.
Beam with a square or scaled cross-section: I ~ A².
Plate of given width: I ~ t³.

Three cases. (1) The cross-section may grow in both directions: √E / ρ, as on the slide. (2) The shape is fixed completely, the same tube in another material: only E counts for the stiffness, and steel wins. (3) A thin tube with a fixed outer size and a free wall thickness t: stiffness ~ E t, mass ~ ρ t. Then E / ρ counts, and the metals are equal.

The index is only about stiffness. For strength, use the yield strength in place of E with other exponents (2/3 for beams).

Carbon along the fibres: 126 GPa, 1.6 kg per litre. A tube for all load directions has fibres in several directions, about 50 GPa: √50 / 1.6 = 4.4. Then wood is ahead on paper, but it needs much more volume and changes with humidity.`,
  );
  D.table(
    s,
    [
      ['Larger is better', 'Rod  E / ρ', 'Arm  √E / ρ', 'Plate  ∛E / ρ'],
      ['**Steel**', '27', '1.8', '0.8'],
      ['**Titanium**', '26', '2.4', '1.1'],
      ['**Aluminium**', '26', '3.1', '1.5'],
      ['**PLA**', '2.8', '1.5', '1.2'],
      ['**Carbon, along**', '79', '7.0', '3.1'],
      ['**Wood, along**', '22', '6.6', '4.4'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.23, 1.55, 1.6, 1.65], fs: 17, rowH: [0.48, 0.48, 0.48, 0.48, 0.48, 0.48, 0.48] },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.35);
  D.eq(s, eq('g5m'), 5.85, 5.0, { fs: 18, w: 6.73, h: 1.35 });
  src(s, `Method: ${cites('ashby2016')}. E in GPa, ρ in kg per litre, rounded values.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A5.G5',
    'Text left',
    'Carbon fibre: a few degrees matter',
    [
      'A layer with all fibres in one direction has 126 GPa along the fibres and 11 GPa across.',
      'The chart shows the stiffness in between. A load that is only **10°** off the fibres already meets a third less stiffness. At 45° there are 16 GPa left, less than a quarter of aluminium.',
      'Real parts stack layers in several directions, for example equally many at 0°, 45°, −45° and 90°. This plate has about 51 GPa in every direction of its plane.',
      'So say where the load comes from before you order a tube.',
    ],
    `CARBON FIBRE
Values for AS4 fibres in 3501-6 epoxy: E1 = 126 GPa, E2 = 11 GPa, G12 = 6.6 GPa, ν12 = 0.28, from the data set of the World-Wide Failure Exercise.
0°: 126. 5°: 112. 10°: 84. 15°: 61. 30°: 26.5. 45°: 16.3. 90°: 11.

The formula is for one free layer that is pulled at an angle. In a stack the layers hold each other, so the stack is stiffer than the average of the free layers.

Quasi-isotropic plate, computed with classical laminate theory: 51 GPa. Density 1.6: 51 / 1.6 = 32, a little better than aluminium (26). The large advantage exists only when the direction of the load is known.

HOLES in carbon fibre cut fibres and create weak edges. Tubes are therefore glued into metal ends or clamped.

Carbon fibre conducts electricity and makes aluminium corrode where they touch. A thin layer of glass fibre between them helps.`,
  );
  lines(s, J.ply.t, [['E', J.ply.E, 'i']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Stiffness of one layer in GPa',
    xt: 'Angle between pull and fibres (degrees)', xu: 15, xf: '0', x1: 90, lo: 0, hi: 140, unit: 20,
    alt: 'Line chart: the stiffness falls from 126 gigapascal at 0 degrees to 84 at 10, 27 at 30 and 11 at 90 degrees',
  });
  D.card(s, 5.7, 5.25, 7.03, 1.2);
  D.eq(s, eq('g5ply'), 5.8, 5.25, { fs: 14, w: 6.83, h: 1.2 });
  src(s, `Values of the layer: ${cites('soden1998')}. Plate: own calculation.`, 5.7, 6.55, 7.03);

  // ──────────────── G6
  s = D.deep(
    'A5.G6',
    'Text left',
    'Bent and twisted at the same time',
    [
      'This item shows how to check a part with several loads and a notch.',
      'A shaft of 10 mm is bent with 29.4 Nm and twisted with 12 Nm. Both loads are largest at the surface: σ = 300 MPa, τ = 61 MPa.',
      'Metal yields when the **von Mises stress** reaches the yield strength. Shear counts with the factor 3 under the root.',
      'Result: 318 MPa. For a steel with 355 MPa the safety factor is only 1.1. With **12 mm** it is 1.9.',
    ],
    `COMBINED LOADS
σ = 32 × 29,400 / (π × 10³) = 300 MPa. τ = 16 × 12,000 / (π × 10³) = 61 MPa. sqrt(300² + 3 × 61²) = 318 MPa. 355 / 318 = 1.12.
12 mm: all stresses × (10/12)³ = 0.579: 184 MPa, factor 1.93.
20% more diameter gives 73% more strength, because the stress falls with d³.

The loads fit to an arm of 60 cm that carries 5 kg: 49 N × 0.6 m = 29.4 Nm.

Von Mises is for ductile metals. For brittle materials (cast iron, PLA, glass) use the largest pulling stress. For fibre composites use criteria for each direction.

Under repeated loads this static check is not enough. A rotating shaft is pulled and pressed at every turn, so go on with A5.G9 and add the notch factor.`,
  );
  formula(s, eq('g6bt'), ['**M** bending moment', '**T** torque of the shaft', '**d** diameter'], 5.7, 1.35, 7.03, 1.35, { fs: 19, split: 4.5, size: 15 });
  D.card(s, 5.7, 2.85, 7.03, 1.15);
  D.eq(s, eq('g6vm'), 5.85, 2.85, { fs: 17, w: 6.73, h: 1.15 });
  D.table(
    s,
    [
      ['Diameter', 'Bending σ', 'Shear τ', 'Safety factor'],
      ['10 mm', '300 MPa', '61 MPa', '355 / 318 = 1.1'],
      ['12 mm', '173 MPa', '35 MPa', '355 / 184 = 1.9'],
    ],
    { x: 5.7, y: 4.2, w: 7.03, colW: [1.4, 1.65, 1.55, 2.43], fs: 16, rowH: [0.5, 0.5, 0.5] },
  );
  D.txt(s, 'Steel with a yield strength of 355 MPa. The stress falls with d³.', { x: 5.7, y: 5.85, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, `Method: ${cites('budynas2020')}.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A5.G6',
    'Text left',
    'How much does a notch cost?',
    [
      'For an elliptical hole in a wide plate, the largest stress is σ (1 + 2 √(a/ρ)). A round hole has a = ρ and gives 3. For a cut at the edge with the depth **a** and the radius **ρ** at its tip it is a good estimate.',
      'A sharp crack has ρ close to 0. Then the formula goes to infinity, and one needs fracture mechanics (A5.G9).',
      '**One slow load, ductile metal:** the tip yields a little, and the peak becomes flatter.',
      '**Many loads, or brittle material:** the notch counts almost fully.',
    ],
    `NOTCHES
Depth 5 mm: radius 0.1 mm: 1 + 2 sqrt(50) = 15.1. Radius 1 mm: 5.5. Radius 5 mm: 3.

For real shapes (steps in shafts, keyways, threads) use the charts in Peterson's book or a finite element program. In a finite element model with a perfectly sharp corner the stress grows without end when the mesh gets finer. That number has no meaning. Draw the real radius.

NOTCH SENSITIVITY q between 0 and 1: the fatigue notch factor is K_f = 1 + q (K_t − 1). For high-strength steel q is close to 1, for soft metals and small radii it is lower.

Our shaft with a step has one factor for bending and one for twisting, for example 1.8 and 1.4: sqrt((1.8 × 300)² + 3 × (1.4 × 61)²) = 560 MPa at the surface. For many turns this shaft breaks.

Where to put a notch if you must: into a region with low stress, and never where two notches meet.`,
  );
  {
    const xs = [...Array(60)].map((_, i) => (0.1 + i * 0.1).toFixed(1));
    lines(s, xs, [['depth 5 mm', xs.map((r) => 1 + 2 * Math.sqrt(5 / +r)), 'a'], ['depth 1 mm', xs.map((r) => 1 + 2 * Math.sqrt(1 / +r)), 's']], 5.7, 1.35, 7.03, 3.75, {
      title: 'Stress at the tip compared with the plate',
      xt: 'Radius at the tip (mm)', xu: 1, xf: '0', x0: 0, x1: 6, lo: 0, hi: 16, unit: 2,
      alt: 'Line chart: for a cut of 5 mm the factor falls from 15 at a radius of 0.1 mm to 5.5 at 1 mm and 3 at 5 mm, for a cut of 1 mm it is lower',
    });
  }
  formula(s, eq('g6not'), ['**a** half length of the hole or depth of the cut', '**ρ** radius at its tip'], 5.7, 5.25, 7.03, 1.2, { fs: 19, split: 4.0, size: 16 });
  src(s, `${cites('pilkey2008')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G6',
    'Text left',
    'What a safety factor really protects from',
    [
      'Load and strength both scatter. What counts is the **reserve**, strength minus load. The part fails when the reserve is below zero (right picture).',
      'A factor of 2.3 between the averages says little without the width of the curves. If the load scatters by 30 MPa, one part in a million stays bent. With 60 MPa it is one in 200.',
      'So first make the load known: measure it, limit the motor current, add an end stop.',
      'Check separately: static load, fatigue, buckling, bending. Each has its own factor.',
    ],
    `SCATTER
Normal distributions, independent of each other. All ± values are standard deviations. The strength is the yield strength, 276 ± 14 MPa, so "fails" means here: it stays bent. Load 118 MPa.
The reserve has the average 276 − 118 = 158 MPa.
Load ± 30: spread sqrt(30² + 14²) = 33.1, 4.8 standard deviations, probability 9 × 10⁻⁷.
Load ± 60: spread 61.6, 2.6 standard deviations, probability 0.5%.
Real distributions have heavier tails than the normal distribution, so do not trust such small numbers literally.

Modern building codes use partial factors: the load is multiplied by one factor, the strength divided by another.

For machines near people, standards define minimum factors and proof tests. Read the standard for your product.

LINK TO MACHINE LEARNING: the same picture as two overlapping classes and a threshold.`,
  );
  await D.fit(s, A + P + 'G6_margin.png', 5.7, 1.35, 7.03, 3.4, 'Left: two bell curves, the stress in use around 118 megapascals and the strength around 276. Right: the reserve, strength minus load, around 158 megapascals. With a load that scatters by 60 the curve reaches below zero, there the part fails');
  D.table(
    s,
    [
      ['Average factor 2.3', 'scatter of the load', 'parts that stay bent'],
      ['Load well known', '± 30 MPa', '1 in 1,000,000'],
      ['Load badly known', '± 60 MPa', '1 in 200'],
    ],
    { x: 5.7, y: 4.95, w: 7.03, colW: [2.6, 2.3, 2.13], fs: 16, rowH: [0.48, 0.48, 0.48] },
  );
  src(s, `Method: ${cites('budynas2020')}. Example values, normal distribution, strength ± 14 MPa.`, 5.7, 6.55, 7.03);

  // ──────────────── G7
  s = D.deep(
    'A5.G7',
    'Text top',
    'Topology optimisation as an optimisation problem',
    ['This item compares the method, line by line, with the training of a neural network. Find densities x between 0 and 1 that make the part as stiff as possible with a fixed amount of material.'],
    `SIMP
Our run: 120 × 45 = 5,400 elements, volume fraction 0.4, exponent p = 3, filter radius about two elements.

compliance c = Fᵀ U: load times displacement, twice the energy that is stored in the bent part. Small compliance means stiff.
K(x) U = F: the finite element equation, solved in every round.
Exponent p = 3: half-filled elements give only an eighth of the stiffness and are therefore not worth it. The solution moves towards 0 and 1.

WHAT THE SLIDE LEAVES OUT: our program filters the densities. The design variables x are averaged over their neighbours, x̃ = H x, and x̃ is used for the stiffness and the volume. By the chain rule the gradient is then Hᵀ times the gradient on the slide. An empty element keeps a stiffness of one millionth, so that the equations can be solved.

GRADIENT: the adjoint method. Because c is the compliance, the adjoint solution is −U itself, so no second solve is needed. Backpropagation is the same idea for a chain of layers.

UPDATE: optimality criteria, a fixed-point rule that keeps the volume constant by bisection.

FILTER: without it a checkerboard pattern appears, which is an artefact of the elements.

WHEN TO STOP: we ran 56 rounds. In the last ten the stiffness grew by only 0.2%, although single squares at the edges still changed.

Programs: Sigmund's 99 lines of MATLAB, the faster 88 lines of Andreassen and colleagues.`,
  );
  D.card(s, 0.6, 2.3, 12.13, 1.15);
  D.eq(s, eq('g7'), 0.8, 2.3, { fs: 18, w: 11.7, h: 1.15 });
  D.card(s, 0.6, 3.6, 4.7, 1.3);
  D.eq(s, eq('g7d'), 0.75, 3.6, { fs: 18, w: 4.4, h: 1.3 });
  D.txt(
    s,
    ['**c** compliance: load × displacement, small = stiff', '**K, U, F** stiffness, displacements, load', '**p = 3** makes grey elements useless', '**0.4** share of the area that may be filled', 'The gradient needs only the solution U.'],
    { x: 0.6, y: 5.05, w: 4.7, h: 1.6, fontSize: 14.5, paraSpaceAfter: 3 },
  );
  {
    const n = J.topo.k.map((_, i) => String(i));
    lines(s, n, [['stiffness', J.topo.k, 'a']], 5.6, 3.6, 7.13, 2.85, {
      title: 'Stiffness compared with a solid bar of the same weight',
      xt: 'Round', xu: 10, xf: '0', x0: 0, x1: 56, lo: 0, hi: 8, unit: 2,
      alt: 'Line chart: the stiffness grows from 0.9 to 6.8 times that of a solid bar within 56 rounds',
    });
  }
  src(s, `${cites('sigmund2001', 'bendsoe2003', 'andreassen2011')}. Own calculation.`, 0.6, 6.72);

  s = D.deep(
    'A5.G7',
    'Title only',
    'The same words in two fields',
    null,
    `COMPARISON
OVERFITTING is the most useful line. Our framework is optimal for one load at one point. The same load from below gives the same stiffness, because the model is linear. But pull it along its length, and it has only a third of the stiffness of the solid bar of the same weight (computed). Use several load cases, weighted, in the objective: the same as a varied training set.

DIFFERENCES: the volume constraint is hard, the number of parameters is small, and each evaluation needs the solution of a linear system. The problem with p = 3 is not convex, so the result depends on the start, as in training.

Other goals: minimum mass with a stress limit (difficult, because the stress is local), largest natural frequency, compliant mechanisms such as grippers that move because they bend.

MANUFACTURING: add constraints for a smallest thickness, for overhangs in 3D printing, or for one milling direction. Without them the result is often a picture that cannot be made.

RESEARCH: networks that predict a good start for the optimiser, and differentiable simulators that optimise shape and controller together.`,
  );
  D.table(
    s,
    [
      ['', 'Topology optimisation', 'Training a neural network'],
      ['**Parameters**', 'density of each of 5,400 elements', 'weights'],
      ['**Loss**', 'how far the part gives way', 'how wrong the outputs are'],
      ['**Data**', 'the load cases', 'the training examples'],
      ['**Gradient**', 'adjoint method, one solution of K U = F', 'backpropagation, one backward pass'],
      ['**Regularisation**', 'filter over neighbours, smallest thickness', 'weight decay, dropout'],
      ['**Overfitting**', 'weak against loads that were not in the program', 'bad on data that were not in the training'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 5.0, 4.73], fs: 17, rowH: [0.48, 0.58, 0.58, 0.58, 0.58, 0.58, 0.66] },
  );
  D.card(s, 0.6, 5.65, 12.13, 0.9);
  D.txt(s, 'Give the program every load that will happen, also the push from the side and the fall from the table.', { x: 0.85, y: 5.65, w: 11.65, h: 0.9, fontSize: 18, valign: 'middle' });
  src(s, `${cites('bendsoe2003')}.`, 0.6, 6.65);

  // ──────────────── G8
  s = D.deep(
    'A5.G8',
    'Text left',
    'From the floor to the camera: transmissibility',
    [
      'This item gives the formula of the resonance chart and a rule for controllers.',
      '**T** is the movement of the camera divided by the movement of the floor. **q** compares the shaking frequency with the natural frequency, **ζ** is the damping ratio.',
      'Isolation begins at q = √2, whatever the damping is. Beyond it, more damping lets **more** shaking through.',
      '**Example.** Feet that sag by 4 mm have 7.9 Hz. A motor with 25 Hz: q = 3.2. With ζ = 0.05, 12% arrives, with ζ = 0.25 it is 20%.',
    ],
    `TRANSMISSIBILITY
Base excitation of a mass on a spring with a viscous damper. Peak for ζ = 0.05: 10.06. For ζ = 0.25: 2.28.
At q = 3: 0.13 and 0.22. At q = 3.17 with ζ close to 0: 1 / (3.17² − 1) = 0.11, with ζ = 0.05: 0.12, with ζ = 0.25: 0.20. So damping has two sides: it saves the camera when the machine starts and passes through the resonance, and it costs isolation afterwards.

For a force that acts on the mass itself (an unbalanced motor on a stand), the numerator is 1 and the formula is different. Many tables mix the two cases.

SOFT MOUNTING needs space: 4 mm static sag, and more when the robot brakes. And it must be softer than the structure below it.

WIRE ROPE or rubber isolators under drone cameras: the sag under gravity gives the frequency directly.

A rolling shutter turns vibration into wavy images. If the frequency cannot be avoided, a shorter exposure time helps against blur.`,
  );
  lines(s, J.amp.q, [['ζ = 0.05', J.amp.a, 'a'], ['ζ = 0.25', J.amp.b, 's']], 5.7, 1.35, 7.03, 3.75, {
    title: 'T, movement of the camera / movement of the floor (cut at 3)',
    xt: 'q', xu: 0.5, xf: '0.0', x1: 3, lo: 0, hi: 3, unit: 0.5,
    alt: 'Line chart: both curves cross the value 1 at q = 1.41. To the right of it the curve with more damping is higher',
  });
  formula(s, eq('g8t'), null, 5.7, 5.25, 7.03, 1.25, { fs: 17 });
  src(s, `${cites('rao2016')}.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'A5.G8',
    'Text left',
    'How fast may the controller of a soft arm be?',
    [
      'A controller pushes against the error. If it reacts as fast as the arm swings, it feeds the swing.',
      'The fastest swing that a controller can still follow is its **bandwidth**. A classic result for simple joint control: the bandwidth is at most about **one third** of the natural frequency with a clamped joint.',
      '**What helps:** smooth commands, a notch filter at the natural frequency, a sensor at the hand, or a stiffer arm.',
    ],
    `CONTROL OF SOFT ARMS
f0 = 1/(2π) sqrt(k/m) = 1/(2π) sqrt(g/δ), with δ the static bending under the weight of the mass.

The one-third rule is from work on large space manipulators, summed up in a NASA report by Book. It is for collocated PD control: sensor and motor sit at the same place.

A sensor at the hand (non-collocated) sees the bending, but the control becomes harder: there is a delay between pushing and seeing, and high gains make it unstable.

SMOOTH COMMANDS: a movement with a limited jerk contains little energy at the natural frequency (A2.10).

HIGHER MODES: a uniform clamped beam without a load has its second natural frequency at 6.3 times and the third at 17.5 times the first one. With a heavy load at the end, as in our arm, the ratios are different.

LEARNED POLICIES: do not mix two numbers. How often a policy sends new targets (for example 50 times per second) is its update rate. What shakes the arm is the part of the command near its natural frequency. What counts is the command that the motor carries out, not the one that the policy had in mind.
Jumping targets contain such a part. But also a slow, smooth target can contain it, if every value is held until the next one comes: then the motor gets a staircase. EXAMPLE: a slow swing with 1 Hz, sent 26 times per second and held. The staircase contains a part with 25 Hz, the natural frequency of our arm, with 4% of the size of the swing. An arm with little damping makes it up to ten times larger.
WHAT HELPS: let the joint controller draw a straight or curved line between two targets (interpolation), at its own high rate. In the example a straight line leaves only 0.2%. And choose an update rate that is not close to the natural frequency.

The natural frequency changes with the posture and with the load in the hand. Measure it in the worst posture, with nobody in the reach of the arm.`,
  );
  D.table(
    s,
    [
      ['Arm (same tube, 2 kg)', 'Bending', 'Natural frequency', 'Bandwidth up to'],
      ['50 cm', '0.41 mm', '25 Hz', 'about 8 Hz'],
      ['100 cm', '3.3 mm', '8.7 Hz', 'about 3 Hz'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 1.23, 1.75, 1.65], fs: 16.5, rowH: [0.66, 0.6, 0.6] },
  );
  formula(s, eq('g8k'), ['**k** stiffness, **m** mass', '**δ** bending under the weight of m'], 5.7, 3.5, 7.03, 1.4, { fs: 19, split: 4.1, size: 15 });
  D.card(s, 5.7, 5.05, 7.03, 1.3);
  D.txt(s, 'Twice the length: the bandwidth must be 2.8 times smaller.', { x: 5.95, y: 5.05, w: 6.55, h: 1.3, fontSize: 18, valign: 'middle' });
  src(s, `One-third rule: ${cites('book1992')}.`, 5.7, 6.5, 7.03);

  // ──────────────── G9
  s = D.deep(
    'A5.G9',
    'Text left',
    'S-N curve and mean stress',
    [
      'This item shows how to estimate a life in loads, from the data sheet to the crack.',
      'On log-log paper the curve of aluminium is close to a straight line (**Basquin**). Between 10³ and 5·10⁸ loads our line has the exponent 12.36. So 10% less stress gives almost 4 times the life.',
      'A constant pull on top makes it worse. The **Goodman** line adds both parts: the swinging part, divided by the fatigue strength, and the constant part, divided by the tensile strength.',
    ],
    `S-N CURVE
Line through 279 MPa at 10³ (0.9 × tensile strength of 310, a usual rule for bending) and 96.5 MPa at 5 × 10⁸ (data sheet).
N(100) = 3.2 × 10⁸, N(120) = 3.4 × 10⁷, N(150) = 2.1 × 10⁶, N(180) = 2.3 × 10⁵, N(200) = 6 × 10⁴.
0.9^(−12.36) = 3.7. The exponent is log(5 × 10⁸ / 10³) / log(279 / 96.5). The left end of the line is an estimate and no measured value. All lives are for stresses that swing around zero.

Goodman example: amplitude 60, mean 80 MPa: 60/96.5 + 80/310 = 0.88, n = 1.14.

REAL PARTS are worse than polished test bars. Correct S_e for surface, size, kind of load, temperature and wanted reliability, and divide by the fatigue notch factor. Together this often halves the value.

SCATTER: at the same stress, lives differ by a factor of 2 to 10 between equal parts. Use the logarithm of the life in statistics.

STEEL: the knee at about 10⁶ loads exists in most tests, but steels break also after 10⁹ loads, from inclusions below the surface (Bathias). WELDS and additive parts have their own curves.`,
  );
  D.table(
    s,
    [
      ['Amplitude, aluminium 6061-T6', 'Loads until it breaks', 'at 1 load per second'],
      ['100 MPa', '320 million', '10 years'],
      ['120 MPa', '34 million', '1.1 years'],
      ['150 MPa', '2.1 million', '25 days'],
      ['200 MPa', '61,000', '17 hours'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.75, 2.2, 2.08], fs: 16, rowH: [0.66, 0.5, 0.5, 0.5, 0.5] },
  );
  formula(s, eq('g9b'), ['**Basquin**', 'σ₀ = 96.5 MPa, N₀ = 5·10⁸'], 5.7, 4.2, 7.03, 1.1, { fs: 18, split: 3.6, size: 15.5 });
  formula(s, eq('g9g'), ['**Goodman**, n = safety factor', '80 ± 60 MPa: n = 1.14'], 5.7, 5.4, 7.03, 1.05, { fs: 18, split: 3.6, size: 15.5 });
  src(s, `Data: ${cites('protolabs_6061')}. Method: ${cites('budynas2020')}. Polished bars, no notch.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G9',
    'Text left',
    'Mixed loads: every load uses up a part of the life',
    [
      '**Miner’s rule** adds up the parts of the life that each group of loads uses: loads that happen, divided by loads that are possible.',
      'In the example one year uses 17% of the life. The part lasts about **6 years**.',
      'The few hard loads count: 10,000 emergency stops do a quarter of the damage.',
      '**Limits.** The order of the loads does not enter, although it matters. The result is a rough estimate, often wrong by a factor of 2 or more.',
    ],
    `MINER'S RULE
Per year: 1,000,000 loads with 120 MPa, 200,000 with 150 MPa, 10,000 with 180 MPa.
1e6 / 3.38e7 = 0.030. 2e5 / 2.14e6 = 0.093. 1e4 / 2.25e5 = 0.044. Sum 0.167. 1 / 0.167 = 6.0 years.
Share of the emergency stops: 0.044 / 0.167 = 26%.

HOW TO COUNT: a measured signal has loads of all sizes. The rainflow method splits it into closed cycles. There are libraries for Python.

LINK TO SOFTWARE: a robot can count its own loads. Log strain or motor current, turn it into stress at the critical place, run rainflow counting on board, add the damage, and order a new part in time. The step from current to stress needs a calibration: load the arm with known weights, stay out from under it, and measure or compute the stress. This is predictive maintenance with a formula, without any training data.

A smoother motion planner reduces the amplitude. With the exponent 12, 10% less peak torque gives almost 4 times the life.`,
  );
  D.table(
    s,
    [
      ['Load in one year', 'happens', 'possible', 'used up'],
      ['120 MPa, normal work', '1,000,000', '33.8 million', '3.0%'],
      ['150 MPa, heavy parts', '200,000', '2.14 million', '9.3%'],
      ['180 MPa, emergency stops', '10,000', '225,000', '4.4%'],
      ['**Together**', '', '', '**16.7%**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.95, 1.35, 1.5, 1.23], fs: 16, rowH: [0.5, 0.56, 0.56, 0.56, 0.56] },
  );
  formula(s, eq('g9m'), ['**n** loads that happen', '**N** loads until it breaks at this stress'], 5.7, 4.35, 7.03, 1.3, { fs: 20, split: 3.9, size: 15.5 });
  D.txt(s, '1 / 0.167 = **6 years**', { x: 5.7, y: 5.85, w: 7.03, h: 0.45, fontSize: 19 });
  src(s, `${cites('miner1945')}. Example loads, aluminium 6061-T6 without a notch.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A5.G9',
    'Text left',
    'How a crack grows, and when to inspect',
    [
      'How hard the tip of a crack is loaded is measured by the **stress intensity** ΔK. It grows with the swing of the stress and with √a, a is the length. **Paris’ law** says how much longer the crack gets with each load.',
      'With the exponent 4, the reciprocal of the length falls in a straight line. So the crack is short for most of its life.',
      '**Inspection.** If an inspector can see 2 mm, 23% of the life is left in this example. Plan at least two inspections in this time.',
      'Small cracks and corrosion can be faster than the law says.',
    ],
    `CRACK GROWTH
da/dN = C (ΔK)^m with ΔK = Y Δσ sqrt(π a). Paris and Erdogan proposed m = 4. Many metals have an exponent between 2 and 4. At the tip itself the stress of the ideal theory is infinite, so one uses ΔK, the strength of the field around the tip. Assumed here: Y constant, the same stress swing every time.
For m = 4 and constant Y: 1/a = 1/a0 − c N. From 0.5 mm to 20 mm: 1/a falls from 2.0 to 0.05 per mm. At 2 mm: 1/a = 0.5, share of life used (2 − 0.5) / 1.95 = 77%.

There is a threshold below which cracks do not grow, and near the end the growth is faster than the law, until the remaining cross-section breaks.

DAMAGE TOLERANCE in aviation: assume that a crack of the smallest visible size exists, compute how long it needs to become critical, and inspect several times in this time. A real plan also needs measured data of the crack growth, the real loads, and the chance that an inspector misses a crack. Our 23% belong to this example only.

FINDING CRACKS: dye penetrant, eddy current, ultrasound, or a change in natural frequency. For robots, the last one is cheap: an arm that swings more slowly than last year has become softer.`,
  );
  lines(s, J.crack.n, [['length', J.crack.a, 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Length of the crack in mm',
    xt: 'Part of all loads until it breaks, in percent', xu: 10, xf: '0', x1: 100, lo: 0, hi: 20, unit: 5,
    alt: 'Line chart: the crack grows from 0.5 to 1 mm in the first half of its life, reaches 2 mm at 77 percent and 20 mm at the end',
  });
  D.card(s, 5.7, 5.25, 7.03, 1.2);
  D.eq(s, eq('g9p'), 5.85, 5.25, { fs: 17, w: 6.73, h: 1.2 });
  src(s, `${cites('paris1963')}. Exponent 4, from 0.5 mm to 20 mm.`, 5.7, 6.55, 7.03);

  // ──────────────── G10
  s = D.deep(
    'A5.G10',
    'Text left',
    'From torque to preload',
    [
      'This item explains the torque table, the force in a joint, and the life and the sound of a ball bearing.',
      'The simple rule is T = K d F with **K = 0.2**. It hides the friction: about half of the torque is lost under the head and a third in the thread. Only 13% stretches the screw.',
      'So friction decides. The same torque can give 25% more or less preload, and with oil much more.',
      'Critical joints are tightened by angle, or the length of the screw is measured.',
    ],
    `TORQUE AND PRELOAD
M4, class 8.8: stressed area 8.78 mm². 60% of 640 MPa: 3,370 N. T = 0.2 × 0.004 m × 3,370 N = 2.7 Nm.

Shares for M4 with friction 0.15 in thread and head: pitch 13%, thread 36%, head 51%. The computed K is 0.21.

SELF-LOCKING: the angle of an M4 thread is 3.6 degrees. On a flat surface, friction of 0.15 holds up to 8.5 degrees. The sides of the thread slope by 30 degrees and press harder on each other, so in the thread friction holds up to about 9.8 degrees (tan = 0.15 / cos 30°). So a screw does not turn back under a pull alone. When the parts slip sideways, friction is used up in this direction, and the screw can turn (Junker). It is the friction ellipse of A5.G2 again.

The NASA manual says that K = 0.2 is commonly used but should not be used blindly, and gives ±25% for the preload with a torque wrench.

ALUMINIUM THREADS: screw in at least 1.5 to 2 diameters deep, or use a thread insert.
PLASTIC: preload creeps away in hours. Use metal sleeves, so that metal presses on metal.`,
  );
  D.table(
    s,
    [
      ['Class 8.8', 'Stressed area', 'Preload', 'Torque'],
      ...J.bolt.map((b) => [`**${b[0]}**`, `${b[1].toFixed(1)} mm²`, `${(b[2] / 1000).toFixed(1)} kN`, `${b[3].toFixed(1)} Nm`]),
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.63, 1.9, 1.75, 1.75], fs: 16.5, rowH: [0.46, 0.44, 0.44, 0.44, 0.44, 0.44] },
  );
  formula(s, eq('g10t'), null, 5.7, 4.2, 7.03, 0.95, { fs: 17 });
  // where the torque goes
  {
    let x = 5.7;
    [['head 51%', 0.51, X.G], ['thread 36%', 0.36, X.S], ['pull 13%', 0.13, X.A]].forEach(([t, k, c]) => {
      s.addShape(S.rect, { x, y: 5.35, w: 7.03 * k, h: 0.5, fill: { color: c }, line: { type: 'none' }, objectName: t });
      D.txt(s, t, { x, y: k > 0.2 ? 5.35 : 5.87, w: 7.03 * k + (k > 0.2 ? 0 : 0.1), h: k > 0.2 ? 0.5 : 0.35, fontSize: 15, bold: true, color: k > 0.2 ? X.W : c, align: 'center', valign: 'middle' });
      x += 7.03 * k;
    });
  }
  src(s, `${cites('iso898-1-2013', 'barrett1990', 'junker1969')}. Shares: friction 0.15.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A5.G10',
    'Text left',
    'Why preload saves the screw',
    [
      'Screw and plates are two springs. Tightening stretches the screw and presses the plates.',
      'An outside pull is shared. In our example the force in the screw grows by only **30%** of it. The rest relieves the plates. While they stay pressed, the load of the screw changes little, and it lives longer.',
      'M4, 3.4 kN, outside pull 2 kN: screw 4.0 kN, plates still 2.0 kN. The joint opens at 4.8 kN. Sideways, friction holds 670 N without the pull and only **390 N** with it.',
      'Long thin screws are softer and lose less preload.',
    ],
    `JOINT DIAGRAM
Example: M4, 20 mm of steel screw between head and nut, aluminium plates. Stiffness of the screw 92 kN/mm, of the plates 216 kN/mm (example value from a cylinder model). Φ = 92 / 308 = 0.30.
Screw force = preload + Φ × outside pull = 3.37 + 0.6 = 3.97 kN. Plates = 3.37 − 0.7 × 2 = 1.97 kN. Opens at 3.37 / 0.7 = 4.8 kN.
Sideways, friction 0.2, one screw: 0.2 × 3,370 N = 674 N. With the outside pull the plates are pressed with 1,970 N: 394 N.
The screw still sees 0.6 kN of change with every load. Check its fatigue, too.

SETTLING: the screw is only 37 µm longer. If the surfaces flatten by 5 µm, screw and plates both relax: 0.005 mm / (1/92 + 1/216) = 0.32 kN, about 10% of the preload. In a joint of twice the length both springs are softer, and it is 5%. Paint, plastic washers and dirt in the joint settle more.

Design rules: metal on metal, few surfaces, long screws (sleeves if necessary), and at least two screws, so that the parts cannot turn.

Never let a screw carry the sideways load with its shank by accident. Use pins or a shoulder for position and shear.`,
  );
  await D.fit(s, A + P + 'G10_joint.png', 5.7, 1.35, 7.03, 3.63, 'Joint diagram: the force in the screw rises with its length, the force in the plates falls. An outside pull of 2 kilonewtons raises the screw from 3.4 to 4.0 and lowers the plates to 2.0 kilonewtons');
  formula(s, eq('g10p'), ['**Φ** part of the outside pull that goes into the screw', 'stiffness in kN/mm'], 5.7, 5.1, 7.03, 1.35, { fs: 18, split: 4.4, size: 15 });
  src(s, `Method: ${cites('budynas2020')}. Example values.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G10',
    'Text left',
    'How long does a ball bearing live?',
    [
      'Bearings fail by fatigue of the ring surface. ISO 281 gives **L₁₀**, the life that 90% of a large group reach.',
      '**C** is in the catalogue, **P** is the load. With the power 3, twice the load means an eighth of the life.',
      'The table is for one bearing of the size 608 (8 × 22 × 7 mm, C = 3.25 kN) at 25 turns per second.',
      'Dirt, missing grease, wrong fits and blows end the life of most small bearings much earlier than this formula.',
    ],
    `BEARING LIFE
L10 = (3250 / 100)³ million turns = 34,300 million turns. At 25 turns per second: 381,000 hours. 200 N: 47,700 hours. 400 N: 5,960 hours.
C is the value of one variant (608-2RSLTN9/HC5C3WT). Data sheets of other bearings of the size 608 give 3.3 to 3.65 kN. With 3.45 kN the life at 100 N is 456,000 hours. P is the equivalent load: a mix of radial and axial load is turned into one number with the rules of the catalogue.
400 N is far more than the radial load in most student robots. The bearing outlives the robot if it stays clean.

The standard refines the formula with factors for lubrication, contamination and reliability.

STATIC LIMIT: a bearing that stands still or swings by a few degrees must be checked against the static load rating C0. Small movements press the grease away and make dents (false brinelling). Robot joints do this often.

DO NOT press a bearing on by hitting the wrong ring: the blow goes through the balls. Press on the ring that has the tight fit.

PRELOAD for bearings: two angular contact bearings pressed against each other have no play. This is common in robot joints.`,
  );
  D.table(
    s,
    [
      ['Load on the bearing', 'Life L₁₀', 'in years, day and night'],
      ['100 N', '381,000 hours', '44'],
      ['200 N', '47,700 hours', '5.4'],
      ['400 N', '5,960 hours', '0.7'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 2.3, 2.33], fs: 17, rowH: [0.62, 0.58, 0.58, 0.58] },
  );
  formula(s, eq('g10l'), ['**C** dynamic load rating', '**P** load on the bearing', 'both in newtons'], 5.7, 4.0, 7.03, 1.45, { fs: 22, split: 4.0, size: 16 });
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  D.txt(s, 'Twice the load: **one eighth** of the life.', { x: 5.95, y: 5.6, w: 6.55, h: 0.8, fontSize: 19, valign: 'middle' });
  src(s, `${cites('iso281-2007')}. C: ${cites('skf_608')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G10',
    'Text left',
    'How to hear a damaged bearing',
    [
      'The geometry gives the rate of the knocks for each fault: **n** balls, ball diameter **d**, circle of the balls **D**, shaft speed **f**. Our example: 7 balls, 4 mm, 15 mm, 25 Hz.',
      'A knock is short, so it makes the housing ring at a high frequency. **Envelope analysis** keeps only this ringing, takes its strength over time, and sorts that by frequency.',
      'In the chart the 64 Hz of the knocks are the largest peak. Shaft and gear are gone.',
      'Real balls slip a little, so the peaks lie 1 to 2% beside the formula.',
    ],
    `ENVELOPE ANALYSIS
Outer ring: n/2 f_s (1 − d/D) = 64.2 Hz. Inner ring: n/2 f_s (1 + d/D) = 110.8. Ball: it turns D/(2d) f_s (1 − (d/D)²) = 43.5 times per second. A pit in a ball hits the outer and the inner ring once per turn, so it can knock 87 times per second. Cage: f_s/2 (1 − d/D) = 9.2. (Contact angle 0.)

Our signal: ringing at 210 Hz, band 130 to 285 Hz, so that the gear at 300 Hz stays outside, envelope with the Hilbert transform. Real housings ring at some kilohertz, so one needs a sensor with a high sampling rate.

SIMPLE NUMBERS also change: the effective value (rms) from 0.38 to 0.51, the peak from 1.1 to 1.8, the kurtosis (how spiky a signal is) from 2.2 to 2.9. For a pure sine wave the kurtosis is 1.5, for noise 3.

An inner ring fault moves with the shaft through the loaded zone, so its peaks have neighbours at a distance of 25 Hz.

FOR LEARNING SYSTEMS: these physical features need few examples. A network on raw data needs many, and it often learns the test bench in place of the fault. The tutorial by Randall and Antoni is the best start.`,
  );
  lines(s, J.env.f, [['envelope', J.env.s, 'a']], 5.7, 1.35, 7.03, 3.05, {
    title: 'Spectrum of the envelope, worn bearing',
    xt: 'Frequency (Hz)', xu: 50, xf: '0', x1: 400, lo: 0, hi: 0.2, unit: 0.05, ls: 2.5,
    alt: 'Line chart: the spectrum of the envelope has one clear peak at 64 hertz and small ones at its multiples',
  });
  D.table(
    s,
    [
      ['Damage on', 'outer ring', 'inner ring', 'ball'],
      ['Knocks per second', '64', '111', '87'],
    ],
    { x: 5.7, y: 4.5, w: 7.03, colW: [2.53, 1.5, 1.5, 1.5], fs: 15.5, rowH: [0.42, 0.42] },
  );
  D.card(s, 5.7, 5.5, 7.03, 0.95);
  D.eq(s, eq('g10f'), 5.85, 5.5, { fs: 17, w: 6.73, h: 0.95 });
  src(s, `${cites('randall2011')}. Simulated signal.`, 5.7, 6.55, 7.03);

  await D.save(path.join(__dirname, '../decks/A5_1_Why_Does_It_Not_Fall_Over.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
