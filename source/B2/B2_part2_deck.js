// Deck B2_2 "What changes at contact?": node B2/B2_part2_deck.js -> decks/B2_2_What_Changes_at_Contact.pptx
// Numbers: B2_part2_numbers_all.py, B2_part2_robot_numbers.py, B2_part2_webots_measure.py
// Pictures: B2_part2_figures_2d.py, B2_part2_animations_3d.py and the older scripts B2_part2_*.py
// Sign convention: F = force of the hand on its surroundings, tau = J^T F. F_ext = force on the hand.
const fs = require('fs'),
  path = require('path');
const NAME = 'What changes at contact?';
const H = require('../lib/head.js')('B2', NAME, 2, 'B2_part2_title_picture.jpg');
const { D, pres, X, A, G, md, src, opener, lines, big, box, fig, formula, HX } = H;
const load = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const N = load('B2_part2_numbers_all.json');
const R = load('B2_part2_robot_numbers.json');
const P = 'B2_part2_';
const Q = P + 'eq_';
// a bar or column chart with labels at the bars
const bar = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(
    pres.charts.BAR,
    series.map((q) => ({ name: q[0], labels, values: q[1] })),
    {
      x, y, w, h,
      barDir: o.dir || 'bar',
      barGrouping: 'clustered',
      chartColors: series.map((q) => HX[q[2]] || q[2]),
      barGapWidthPct: o.gap || 45,
      ...D.chartFonts,
      catAxisLabelFontSize: o.cf || 14,
      catAxisLabelColor: X.INK,
      catAxisOrientation: (o.dir || 'bar') === 'bar' ? 'maxMin' : 'minMax',
      valAxisHidden: true,
      valGridLine: { style: 'none' },
      showValue: true,
      dataLabelPosition: 'outEnd',
      dataLabelFormatCode: o.fmt || '#,##0',
      dataLabelFontSize: o.df || 15,
      dataLabelFontBold: true,
      dataLabelColor: X.INK,
      valAxisMinVal: o.lo ?? 0,
      valAxisMaxVal: o.hi,
      ...(o.log ? { valAxisLogScaleBase: 10 } : {}),
      showLegend: series.length > 1,
      legendPos: 'b',
      legendFontSize: 14,
      legendColor: X.INK,
      showTitle: !!o.title,
      title: o.title,
      titleFontSize: 15,
      titleColor: X.INK,
      showCatAxisTitle: !!o.xt,
      catAxisTitle: o.xt,
      catAxisTitleFontSize: 13,
      catAxisTitleColor: X.G,
      altText: o.alt,
      objectName: (o.title || o.alt).slice(0, 60),
    },
  );
// one important sentence on a dark card
const key = (s, t, x, y, w, h, fs_ = 18) => {
  D.card(s, x, y, w, h, { fill: X.DK });
  D.txt(s, t, { x: x + 0.3, y, w: w - 0.55, h, fontSize: fs_, color: X.W, valign: 'middle', paraSpaceAfter: 3 });
};
// three columns with a coloured stripe: [title, text, big number or '', small text, colour]
const cols3 = (s, list, y = 2.45, h = 4.1, o = {}) =>
  list.forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, y, 3.89, h);
    D.card(s, x, y, 3.89, 0.12, { fill: r[4], r: 0.02 });
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.28, w: 3.4, h: 0.5, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: y + 0.86, w: 3.4, h: o.th || 1.35, fontSize: o.fs || 17, paraSpaceAfter: 5 });
    if (r[2]) D.txt(s, r[2], { x: x + 0.25, y: y + h - 1.62, w: 3.4, h: 0.7, fontSize: 34, bold: true, color: r[4], valign: 'middle' });
    if (r[3]) D.txt(s, r[3], { x: x + 0.25, y: y + h - 0.9, w: 3.4, h: 0.75, fontSize: 15, color: X.G });
  });
(async () => {
  let s;
  // ════════════════════════════════════════════════ OPENING
  D.section('Opening', '');
  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture B2, part 2', 'Force, teleoperation, looking while moving, two hands', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
Two robot hands hold a ball. Each hand has 24 joints. The picture is rendered from the model of the Shadow Hand.

DEMONSTRATION: take a sheet of paper between two fingers. Ask: "How hard do I press?" Nobody knows the number. Then take a paper cup in the same way. The hand uses another force, and you did not have to think about it.

HOW B2 IS DIVIDED
Part 1: moving through free air. Which arm, which way, a complete job, the factory (B2.1, B2.2, B2.4, B2.6).
Part 2, this deck: touching. Force (B2.3), a person who leads the arm (B2.5), a camera that leads the hand (B2.7), two arms and many fingers (B2.8).

TWO LAYERS: the main slides need only school mathematics. The slides "Go deeper" at the end have the formulas, the limits and the literature. Links lead there and back.

SHORT VERSION (about 95 minutes): from B2.3 everything up to "What you command, what you give up", then the hammering program and the network; from B2.5 leader and follower, the person in the loop and teaching by hand; from B2.7 "Look once or look all the time", why the error disappears, and "First look, then feel"; from B2.8 the box between two arms and the three slides about how good the robots are.

From earlier lectures we use: P and D control (A2.5), the force and torque sensor (A3.7), the pose of a hand (A2). Each word is explained again in one sentence.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 2',
    null,
    `QUESTIONS OF TODAY (2 min)
TWO SESSIONS: first the start, B2.3 and B2.5 (about 95 minutes), then B2.7, B2.8, exercise and quiz (about 95 minutes). The short version is in the notes of the first slide.

ONE EXAMPLE comes back in every topic: a surface is not where the plan says. The hand presses too hard, or it does not touch at all. We solve it with a spring in the program, with a person, with a camera, and with a second arm.

A PATTERN TO WATCH FOR: a program that looks and corrects becomes restless when it corrects too strongly and too late. We meet it three times: an arm presses on steel, a person steers a robot far away, a camera leads a hand. How strong is too strong? That is another number for each loop. B2.G16 calculates it for ours.`,
  );
  H.roadmap(s, [
    ['B2.3', 'How hard does it push?', 'Position control, a virtual spring, force control', '55 min', X.T],
    ['B2.5', 'Can a person lead the arm?', 'Leader and follower, delay, teaching by hand', '30 min', X.A],
    ['B2.7', 'Can the eye lead the hand?', 'A camera that looks again and again while the hand moves', '35 min', X.S],
    ['B2.8', 'Why have two hands?', 'Two arms with one box, hands with many joints', '40 min', X.G],
  ]);
  D.txt(s, '**This week in simulation:** a tool wipes a pane of glass that is not exactly where the drawing says. Does the glass survive? The first run starts by itself, so write down your guess before you open the world.', { x: 0.6, y: 5.8, w: 12.1, h: 0.7, fontSize: 18 });

  s = D.slide(
    'Text left',
    'The wall is one centimetre closer',
    [
      'The plan says: move the hand to this point, close to the wall. But the wall stands 1 cm closer than in the drawing. The goal is now **inside** the wall.',
      'The program does not know that. It sees that the hand has not arrived, and pushes harder.',
      'In free air an error of 1 cm is an error of 1 cm. At a wall it becomes a **force**.',
    ],
    `THE STARTING POINT (3 min)
THE SIMULATION: a hand of 5 kg moves to a goal that lies 10 mm behind the surface. The position controller has a stiffness of 20,000 N/m. The wall gives way a little, like 50,000 N/m. The force grows to 143 N, the weight of about 14.6 kg.

WHAT IS POSITION CONTROL HERE? A P and a D part (A2.5): force = 20,000 N/m × error, minus a brake. So it is a very stiff spring, too, and the force ends at 143 N. With an I part, as in many real position controllers, the force would go on growing until a limit stops it.

DEMONSTRATION: push with a stiff index finger against the table and imagine that the table is 1 cm lower than it is. Now do the same with a relaxed hand.

WHERE DOES THE CENTIMETRE COME FROM? A camera error, a part that lies crooked, a drawing that is not up to date. In part 1 (B2.4) the errors of our example added up to 3.6 mm, and that was a good value.

QUESTION: "Who is wrong here: the program, the drawing or the wall?" The program does what it was told. The order was the wrong one for a contact.`,
  );
  await fig(s, G + P + 'topic3_wall_pos.gif', 'Animation: a hand under position control moves to a goal 10 mm behind the surface of a wall; the force on the wall grows from 0 to 143 newtons and stays there', {
    key: 'Nobody ordered 143 newtons. One wrong centimetre made them.',
    src: 'Own simulation: hand of 5 kg, arm 20,000 N/m, wall 50,000 N/m',
  });

  s = D.slide(
    'Text left',
    'Stiffness turns an error into a force',
    [
      'How hard does the arm push? That depends on its **stiffness** k: how much force it uses for every metre of error e. The unit is newton per metre (N/m).',
      'The same centimetre costs a soft arm 5 N, the weight of a small bottle of water. A light arm uses 200 N, a stiff factory arm would use the weight of one tonne.',
      'Here the wall does not give way at all. A real one does, and the force is smaller.',
    ],
    `STIFFNESS (3 min)
CALCULATE TOGETHER: force = stiffness times error.
500 N/m × 0.01 m = 5 N, the weight of about 0.5 kg.
20,000 N/m × 0.01 m = 200 N, about 20 kg.
1,000,000 N/m × 0.01 m = 10,000 N, about one tonne.

The three values are typical sizes, chosen for the example. They are no data of a product. The scale of the chart is logarithmic: each step is ten times more.

WHY 143 N ON THE LAST SLIDE AND 200 N HERE? Here the wall does not move at all. In the simulation the wall gives way, too. Arm and wall are two springs in a row, and two springs in a row are softer than each of them: 1 / (1/20,000 + 1/50,000) = 14,286 N/m, times 0.01 m = 143 N.

QUESTION: "Why not build every arm soft?" A soft arm is moved away by its load and by every cable. Stiff is exact, soft is gentle. We want both: at different moments, or in different directions. This is topic B2.3.`,
  );
  bar(s, ['Soft: 500 N/m', 'Light arm: 20,000 N/m', 'Factory arm: 1,000,000 N/m'], [['Force', [5, 200, 10000], 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Force in newtons for an error of 1 cm (logarithmic scale)',
    cf: 15,
    df: 17,
    lo: 1,
    log: true,
    hi: 200000,
    alt: 'Bar chart: 5 newtons for a soft arm, 200 for a light arm, 10,000 for a stiff factory arm',
  });
  formula(s, Q + 'fk', null, 5.7, 5.25, 7.03, 1.1, { fs: 23 });
  src(s, 'The three stiffness values are examples of a typical size', 5.7, 6.5, 7);

  D.courseMap(
    'B2',
    `COURSE MAP (1 min)
We come from A2 (control), A3 (sensors, also for force) and part 1 of this lecture (movement in free air).

What comes later: B3 is about touch and contact in detail: pushing, sliding, jamming, putting a pin into a hole. B4 is about a whole body that moves and presses at the same time. D2 uses the demonstrations of topic B2.5 to train networks. E3 is about safety near people.`,
  );

  // ════════════════════════════════════════════════ B2.3
  D.section('B2.3 Position, force and impedance control', 'B2.3');
  s = opener(
    'B2.3',
    'How hard does it push?',
    ['You can wipe the roof of a car with closed eyes, although nobody told you its exact shape. What does your hand do that a position controller does not do?'],
    'About 55 minutes',
    `OPENER (1 min)
The arm follows a curved surface. The orange arrow is the force of the hand on the surface: always at a right angle to it, always equally large.

Ask: "Which numbers does the program control here?" Along the surface: the position. At a right angle to it: the force. Two kinds of control at the same time, in different directions.

DEMONSTRATION: close your eyes and stroke with one finger over the edge of the table, a book, a bottle. You feel the force and give way.`,
  );
  await D.fit(s, G + P + 'slide04_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: an arm with a round tool follows a curved surface, an orange arrow shows the constant force of the hand on the surface, at a right angle to it');

  s = D.slide(
    'Text left',
    'Which way does the force point?',
    [
      'A contact always has two forces. The hand pushes on the wall, and the wall pushes back on the hand. They are equally large and point in opposite directions.',
      'So we need one rule for the whole course:',
      '[[a|F]] is the force that the **hand** exerts on its surroundings.',
      '[[g|F with the index ext]] is the force that acts **on the hand** from outside.',
      'A program **orders** a force with the motors: [[a|F cmd]] (command). At rest all of it arrives as F. In motion a part of it moves the arm.',
    ],
    `SIGNS (3 min)
This slide looks dry. It prevents the most frequent mistake in a first force controller: a wrong sign.

THE TWO PICTURES
Left: the hand presses on the wall with F to the right. The wall presses on the hand with F ext to the left.
Right: a person pushes the hand to the left with F ext. The virtual spring orders a force to the right, and the hand presses on the person with F.
The two forces of a contact are always equally large and opposite, at rest and in motion (Newton's third law).

ORDERED AND ARRIVED. F cmd is what the program orders at the hand. The forces that carry the weight of the arm (and those that come from its speed) are added separately and are not in F cmd. At rest, and without friction in the joints, F = F cmd. While the hand speeds up, a part of F cmd moves the mass of the arm. In free air the program can order F cmd = 15 N, but the hand touches nothing: F = 0.

A WRONG SIGN in a program: the arm runs away instead of giving way.

WHAT DOES A SENSOR SHOW? A force sensor at the wrist can report either of the two, depending on the maker (A3.7). Find out in a simulator: put a force that you know on the hand, for example 5 N to the right, and look at the sign and the size of the number.

SAFETY: never push a real arm with your hand to see what happens. If the sign is wrong, the arm runs away or towards you. On a real arm check the sensor as the manual of the maker says, together with a trained person, and with a known weight. Before anybody hangs this weight on the arm: arm down on a support, power disconnected, checked (A5.7, OSHA 1910.147). An emergency stop is not enough. The number is read later, with no program that moves the arm and with nobody within reach.

IN THE EXERCISE of this week the function press() returns the force that the motor adds after it has carried the weight of the tool, with "up" as positive. A tool that presses down on the glass with 15 N therefore has the value −15.`,
  );
  await fig(s, A + P + 'topic3_sign.png', 'Two drawings. Left: a hand presses on a wall, F points into the wall, F ext points back at the hand. Right: a person pushes the hand with F ext, the hand answers with F in the opposite direction; F equals minus F ext', {
    key: 'Say for every arrow: **who** pushes on **whom**?',
  });
  D.deeper(s, 'B2.G12', 'Forces and joint torques');

  s = D.slide(
    'Text left',
    'A virtual spring: “be pulled there”',
    [
      'Position control says: “Go to this point”, and is very stiff. Here is a softer order: “Be pulled to this point by a **spring**.”',
      'The goal is the same, 10 mm behind the surface. But a small force is enough to hold back a soft spring. The hand stops at the wall.',
      'With 500 N/m, the wrong centimetre costs **5 N** instead of 143 N.',
      'The small peak is the moment when the moving hand is stopped.',
    ],
    `VIRTUAL SPRING (3 min)
THE SIMULATION is the same as before: the same hand, the same wall, the same goal. Only two numbers of the program are different: 500 N/m instead of 20,000 N/m, and a smaller brake (100 instead of 600 Ns/m).

500 N/m × 0.010 m = 5 N. (The wall also gives way by 0.1 mm, which does not change the rounded number.)

THE PEAK: 24 N for a very short time. The hand arrives with about 6 cm per second, and its 5 kg have to be stopped by the wall. We come back to it: "The first touch is a hit".

QUESTION: "What does the soft spring cost?" In free air the hand is less exact. Hang 1 kg on it, and without a correction it sinks by 9.8 N / 500 N/m = 2 cm.

THE NAME in the literature is impedance control. The word comes from electrical engineering. Here it means: the relation between a movement and the force that answers it. Neville Hogan described it for robots in 1985.`,
  );
  await fig(s, G + P + 'topic3_wall_imp.gif', 'Animation: a hand is pulled by a virtual spring to a goal 10 mm behind the surface of a wall; after a short peak of 24 newtons the force on the wall stays at 5 newtons', {
    key: 'The error is the same. The force falls from 143 N to 5 N.',
    src: 'Own simulation, spring 500 N/m. Idea: ' + D.cite('hogan1985'),
  });

  s = D.slide(
    'Text left',
    'There is no spring in the arm',
    [
      'The program measures where the hand is and calculates the force that a spring **would** make. The motors produce it. That happens about 1,000 times per second.',
      'So the stiffness is a number in the software: soft while searching, stiff while carrying.',
      'In the animation somebody pushes the hand with 20 N. The soft setting gives way by 5 cm, the stiff one by 1 cm. Both come back.',
    ],
    `HOW THE PROGRAM DOES IT (4 min)
THREE LINES, about 1,000 times per second:
1 F cmd = k (goal − position) − d × speed
2 turn this force of the hand into torques of the joints (lecture A2: the Jacobian)
3 add the torques that carry the weight of the arm

THE SIMULATION: the Franka arm in MuJoCo, controlled only by torques. 20 N / 400 N/m = 5 cm, 20 N / 2,000 N/m = 1 cm. The simulated arm gives the same values.

THE GREY ARROW is a push ON the hand, F ext. The spring answers with F in the other direction.

THIS NEEDS joints that can produce a wanted torque: motors with little friction, or a torque sensor in every joint, as in the Franka arm. A classic factory arm with large gears cannot do it directly. "Two ways to make an arm soft" shows what it can do.

DEMONSTRATION with a student: "Stretch your arm. I push your hand." First: "Hold it stiff." Then: "Be soft, but come back."

QUESTION: "Is a soft robot automatically safe?" No. It is gentler after the contact, but the first hit depends on speed and mass, and a mistake in the program can switch the softness off. A low speed or a small force alone protects nobody (lecture E3).`,
  );
  await D.fit(s, G + P + 'slide06_topic3_spring.gif', 5.7, 1.35, 7.03, 3.52, 'Animation: the same push of 20 N on the hand moves a soft arm by 5 cm and a stiff arm by 1 cm');
  formula(s, Q + 'imp', ['[[t|k]]: stiffness, [[t|d]]: brake (next slide)', '[[s|goal]] minus x: the way still missing', 'v: speed, with its sign'], 5.7, 5.02, 7.03, 1.2, { fs: 21, split: 3.75, size: 14.5 });
  src(s, 'Own simulation with the model of the Franka arm: ' + D.cite('menagerie'), 5.7, 6.33, 7);
  D.deeper(s, 'B2.G14', 'How heavy is a hand?');

  s = D.slide(
    'Text left',
    'A spring alone swings and swings',
    [
      'Pull a mass on a spring and let it go: it swings. A robot hand should not do that.',
      'So the program adds a brake, the part −d v of the last formula: a force against the speed. It is called **damping**.',
      'Too little: the hand swings many times. Too much: it creeps back.',
      'With the right value it is back after 0.3 s (within 5%). Four times the stiffness needs about twice the damping.',
    ],
    `DAMPING (2 min)
THE CHART: 5 kg on a virtual spring of 500 N/m, moved by 5 cm and let go. No contact.
d = 10 Ns/m: swings 1.6 times per second and needs 2.9 s until it stays within 5% (2.5 mm).
d = 70 Ns/m: 0.3 s, and it passes the goal by only 2.3 mm.
d = 200 Ns/m: 1.2 s, without passing the goal.

THE RULE: d = 2 × 0.7 × √(k × m) = 1.4 × √2,500 = 70. With four times the stiffness the root doubles.

You know this from lecture A2.5: the spring is the P part, the damping is the D part. What is new is the aim: we WANT the P part to be weak.

WHY IS THERE NO I PART? The I part adds force until the error is zero. At a wall the error never becomes zero, so the force would grow and grow.

DEMONSTRATION: a door with a door closer. With too little oil it slams, with too much it takes for ever.`,
  );
  lines(s, N.damp.t, [['d = 10: swings', N.damp['10'].x, 'a'], ['d = 200: creeps', N.damp['200'].x, 'g'], ['d = 70: good', N.damp['70'].x, 's']], 5.7, 1.35, 7.03, 4.95, {
    title: 'Distance from the goal after letting go (mm)',
    xt: 'Time (s)',
    xu: 0.5,
    xf: '0.0',
    x1: 2,
    lo: -40,
    hi: 60,
    unit: 20,
    alt: 'Line chart: with little damping the hand swings between plus 50 and minus 37 mm, with much damping it creeps back, with the right damping it returns in 0.3 seconds',
  });
  src(s, 'Own calculation: 5 kg, 500 N/m, damping d in newton seconds per metre', 5.7, 6.4, 7);
  D.deeper(s, 'B2.G13', 'The spring in equations');

  s = D.slide(
    'Text left',
    'To press gently: a soft spring, pulled far',
    [
      'You want to wipe with 15 N, but the surface may be 4 mm higher or lower than in the drawing.',
      'Put the goal **deep below** the surface and use a **soft** spring: 30 mm and 500 N/m give 15 N.',
      'If the surface is 4 mm higher, the spring is pulled by 34 mm: 17 N. Hardly a difference.',
      'A stiff spring of 20,000 N/m needs only 0.75 mm for 15 N. With the same error it presses with 95 N, or it does not touch at all.',
    ],
    `SOFT AND FAR (3 min)
You need this for the exercise. Take your time.

CALCULATE TOGETHER, soft: 500 N/m × 0.030 m = 15 N. Surface 4 mm higher: 500 × 0.034 = 17 N. 4 mm lower: 500 × 0.026 = 13 N.
Stiff: 20,000 × 0.00075 = 15 N. 4 mm higher: 20,000 × 0.00475 = 95 N. 1 mm lower: the goal lies above the surface, no contact, 0 N.

The reason: what counts is the error COMPARED WITH the stretch of the spring. 4 of 30 is little, 4 of 0.75 is a lot.

The chart is a calculation without friction, for a surface that does not give way.

QUESTION: "And with 500 N/m and a goal only 2 mm deep?" 1 N. Soft alone does not press. This is one of the experiments of this week.`,
  );
  lines(s, N.soft.e, [['Stiff: 20,000 N/m, goal 0.75 mm deep', N.soft.stiff, 'a'], ['Soft: 500 N/m, goal 30 mm deep', N.soft.soft, 's']], 5.7, 1.35, 7.03, 3.85, {
    title: 'Force on the surface (N), wanted: 15 N',
    xt: 'Surface higher than in the drawing (mm)',
    xu: 2,
    xf: '0',
    x0: -4,
    x1: 4,
    lo: 0,
    hi: 100,
    unit: 25,
    alt: 'Line chart: with a soft spring the force stays between 13 and 17 newtons for errors of plus and minus 4 mm; with a stiff spring it goes from 0 to 95 newtons',
  });
  formula(s, Q + 'far', null, 5.7, 5.32, 7.03, 1.0, { fs: 22 });
  src(s, 'Own calculation. In the exercise you press on a glass that is up to 4 mm higher', 5.7, 6.42, 7);

  s = D.slide(
    'Text left',
    'Force control: “press with 15 N”',
    [
      'The third order does not name a point at all: “Press with 15 newtons.”',
      'The simplest way: the motors push with 15 N, and a brake limits the speed. This is our simulation. With a force **sensor** the program can also correct: too little, move on; too much, go back.',
      'Where the wall stands does not matter. **The wall decides the position.**',
      'The right choice when the force is the product: polishing, wiping.',
    ],
    `FORCE CONTROL (3 min)
THE SIMULATION: the same hand and wall. The program orders 15 N and brakes with 150 Ns/m. At rest the force is exactly 15 N, although the program knows nothing about the wall. (The simulated motor has no friction.)

THE PEAK: 43 N at the first contact, almost three times the wanted value. In free air nothing holds the hand, so it moves on, with 15 N / 150 Ns/m = 0.1 m/s. The wall has to stop it. A slower approach makes the peak smaller.

TWO KINDS
Without a force sensor, this simulation: ordered force = 15 N − 150 Ns/m × speed. The program measures the speed for the brake, but it does not measure the force. It needs motors with little friction.
With a force sensor: a sensor in the hand measures the force, and the program corrects the difference. This also removes the error from friction, and it can hammer: we see it in a few slides.
The exercise of this week uses the first kind.

EXAMPLES from daily life: brushing your teeth, writing with a pencil, massaging.`,
  );
  await fig(s, G + P + 'topic3_wall_force.gif', 'Animation: a hand that is pushed with a constant force moves until it meets the wall; after a peak of 43 newtons the force settles at the wanted 15 newtons', {
    key: 'Exactly 15 N, wherever the wall stands.',
    src: 'Own simulation: ordered force 15 N, damping 150 Ns/m',
  });

  s = D.slide(
    'Text left',
    'Force control does not know where it is',
    [
      'In free air the hand meets no resistance. So it moves on and on.',
      'In our exercise the glass ends after 80 cm. If the way is longer, the tool falls over the edge and hits the table.',
      'The damping limits its speed. A strong brake makes the fall slow.',
      'Real programs add three more limits.',
    ],
    `THE EDGE (3 min)
DEMONSTRATION: ask a student to lean lightly against your hand. Then take your hand away. (Warn the student first, and allow only a light lean.)

NUMBERS FROM THE EXERCISE, measured in Webots: force control with 15 N and END = 0.86, so 6 cm past the edge. Largest speed on the way down: 0.08 m/s with DAMPING = 200, 1.14 m/s with DAMPING = 10. The tool becomes faster until the table stops it, so this is also the speed of the hit.

A USEFUL FORMULA before the first run: the largest speed in free air = ordered force / damping. 15 / 200 = 0.075 m/s. For damping 10 it would be 1.5 m/s, but the tool reaches the table before that.

THE SPRING OF THE SLIDE BEFORE does not fall: its goal is a point 30 mm below the drawing. It goes there and stays.

THREE LIMITS on the right: they turn many mistakes into a stop. The tool still needs some way to stop: a limit at 10 mm stopped it at 10 mm with DAMPING = 200, but only at 32 mm with DAMPING = 10 (number 9 in the panel). For a robot near people these limits belong into the safety part of the controller, not only into your program (lecture E3).`,
  );
  big(s, 5.7, 1.35, 3.43, '0.08 m/s', 'on the way down, damping 200 Ns/m', X.OK, 1.35);
  big(s, 9.3, 1.35, 3.43, '1.14 m/s', 'on the way down, damping 10 Ns/m', X.A, 1.35);
  D.card(s, 5.7, 2.9, 7.03, 3.35);
  D.txt(s, 'Three limits for every force controller', { x: 5.95, y: 3.0, w: 6.5, h: 0.5, fontSize: 19, bold: true, valign: 'middle' });
  [
    ['Position', '“At most 2 cm below the drawing.”', X.S],
    ['Speed', '“At most 5 cm per second.”', X.T],
    ['Time', '“No contact for 0.5 s: stop.”', X.A],
  ].forEach((r, i) => {
    const y = 3.62 + i * 0.86;
    D.dot(s, 5.95, y + 0.08, 0.56, r[2], String(i + 1), { fs: 18 });
    D.txt(s, ['**' + r[0] + '**', r[1]], { x: 6.75, y: y - 0.02, w: 5.8, h: 0.78, fontSize: 17, valign: 'middle', paraSpaceAfter: 1 });
  });
  src(s, 'Speeds: measured in the simulation of the exercise. The three limits are examples', 5.7, 6.4, 7);

  s = D.slide(
    'Text left',
    'Three orders, one wall',
    [
      'All three programs are correct. They answer three different questions.',
      '[[a|Position:]] a very small error in free air, but violent at a wall in the wrong place.',
      '[[t|Spring:]] forgives errors. A load pulls it farther away from its goal.',
      '[[s|Force:]] at rest the wanted force, and no idea where it is.',
      'Before you choose, ask: what is the product of this job, the place or the force?',
    ],
    `COMPARE (3 min)
The three simulations of the last slides side by side: the same hand, the same wall, 1 cm closer than in the plan.

QUESTIONS FOR THE CLASS
"Which of the three do you use when you open a drawer?" Mostly the spring: the rails lead, you follow.
"When you press a button?" Force, with a limit for the way.
"When you draw a straight line with a ruler?" Along the ruler position, against the ruler force. Two answers in one movement. This leads to "Soft in one direction, stiff in the others".

LOOK AT THE BEGINNING: in free air all three move. The force controller moves because it pushes with 15 N and nothing pushes back. It measures its speed for the brake, but no force.`,
  );
  await fig(s, G + P + 'slide05_topic3_wall.gif', 'Animation: three hands meet a wall that is one centimetre closer than planned; position control pushes with 143 N, the spring with 5 N, force control with 15 N', {
    key: '**143 N**, **5 N** or **15 N**: the same hand, the same wall, three programs.',
    src: 'Own simulation: hand of 5 kg, wall 50,000 N/m',
  });

  s = D.slide(
    'Title only',
    'What you command, what you give up',
    null,
    `COMPARISON (2 min)
Read it row by row with the class. Hide the last row first and let them fill it.

THE IDEA IN ONE SENTENCE: in one direction of a contact you can choose the position or the force, never both. The world decides the other one. With the spring you choose how the two belong together.

This is physics. Hold your hand against a wall: you can choose how hard you press, but the wall decides where your hand is. In free air it is the other way round: you choose where the hand is, and the force on the surroundings is zero, whatever you want.

POSITION CONTROL AND SPRING are relatives: our position controller is a spring with 20,000 N/m, the soft one has 500 N/m. Without a load both arrive at their goal. With a load of 1 kg that nobody carries separately, both sink: 9.81 / 20,000 = 0.5 mm and 9.81 / 500 = 2 cm. What differs is the aim. Position control wants the error to become zero, and often adds an I part for it: then the force at the wall grows until something stops it. The virtual spring accepts an error, so that the force stays small.

ONE MORE EXAMPLE for each column: laser cutting, plugging in a cable, grinding a weld.

QUESTION: "A robot helps a person to stand up. Which column?" The middle one. The person moves in a way that nobody can plan.`,
  );
  D.table(
    s,
    [
      ['', 'Position control', 'Virtual spring (impedance)', 'Force control'],
      ['**You choose**', 'Where the hand is', 'How much force an error costs', 'How hard the hand presses'],
      ['**The world decides**', 'The force', 'Both, within your limits', 'The position'],
      ['**In free air, 1 kg of load**', '0.5 mm too low', '2 cm too low', 'Runs away'],
      ['**Wall in the wrong place**', 'A large force: 143 N here', 'A small force', 'The wanted force'],
      ['**Typical work**', 'Weld, cut, stack', 'Insert, open doors, work with people', 'Polish, wipe, press'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.75, 2.85, 3.55, 2.98], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  key(s, 'In one direction of a contact you choose the position **or** the force. With the spring you choose how the two belong together.', 0.6, 5.75, 12.13, 0.85, 18);

  s = D.slide(
    'Text left',
    'The first touch is a hit',
    [
      'A hand that moves has energy. When it meets a hard surface, it has to stop within a very short way, and that needs a large force.',
      'With 5 kg and 0.1 m/s on a hard surface the peak is 50 N, after 16 milliseconds. A measurement that is 20 ms late cannot prevent it.',
      'What helps: arrive **slowly**, or put something **soft** on the tip. Half the speed gives half the peak. A surface that is ten times softer gives about a third.',
    ],
    `THE FIRST TOUCH (3 min)
THE MODEL: a free mass of 5 kg meets a spring. No motor pushes. The largest force is speed times the root of (mass times stiffness). Hard: 50,000 N/m, root of 250,000 = 500, so the force is 500 times the speed. With a soft pad 5,000 N/m: 158 times the speed. √10 = 3.2, so about a third.

WHY DOES THE FORCE LOOP COME TOO LATE? With these values the peak comes after 16 milliseconds, and after 31 the hand jumps off again. A measurement that is 20 ms late reports the contact after the peak. A faster loop in the joints can lower the peak a little, and a program that expects the surface can slow down before.

A TYPICAL PROGRAM: move fast until 5 cm before the surface, then slowly (1 to 5 cm per second) until the sensor feels 2 N, then change to force control.

WHICH MASS? The hand feels heavier in some directions than in others, because the arm hangs on it. B2.G14 calculates it for our arm: between 3 and 8 kg.

NEAR PEOPLE this peak is a main question: B2.G24 calculates an example and says where the limits stand. For the hit of a leg or a gear: A4.G11.

DEMONSTRATION: knock on the table with a key, then with a fingertip.`,
  );
  bar(s, ['0.05 m/s', '0.1 m/s', '0.2 m/s', '0.4 m/s'], [['Hard surface', N.hit.hard.slice(1), 'a'], ['Soft pad on the tip', N.hit.pad.slice(1), 's']], 5.7, 1.35, 7.03, 4.6, {
    dir: 'col',
    title: 'Largest force at the first touch (N)',
    xt: 'Speed of the hand at the contact',
    cf: 15,
    df: 16,
    hi: 230,
    alt: 'Column chart: on a hard surface 25, 50, 100 and 200 newtons for 0.05, 0.1, 0.2 and 0.4 metres per second; with a soft pad 8, 16, 32 and 63 newtons',
  });
  src(s, 'Own calculation: free mass of 5 kg, 50,000 N/m (hard) and 5,000 N/m (soft pad)', 5.7, 6.1, 7);
  D.deeper(s, 'B2.G24', 'Contact with people');

  s = D.slide(
    'Text left',
    'Why does it hammer on steel?',
    [
      'A robot touches a metal table and starts to hammer on it, about twelve times per second. On a soft mat the same program is calm.',
      'The program is a force controller with a sensor. The measured value arrives 0.02 seconds late.',
      'It feels too little force and moves on. When the message “enough!” arrives, the hand has already gone too far. It goes back, again too far, and so on.',
    ],
    `HAMMERING (3 min)
THE SIMULATION: speed = 0.002 m/s for every newton that is missing. The measurement is 20 ms old. The arm is ideal and follows at once. Soft surface: 5,000 N/m. Hard surface: 50,000 N/m. On the hard one the force jumps between 0 and 38 N, 12 times per second, and for about a third of the time the tool is in the air.

The animation is slower than reality, and the ways are drawn much too large: on the hard surface the tool goes in by less than 1 mm.

QUESTION BEFORE THE NEXT SLIDE: "The program is the same. What is different on steel?" Collect ideas.

THE SPRING CONTROLLER does not have this problem, as long as its joints produce the torque quickly: it needs no measured force. B2.G15 shows why.

DEMONSTRATION: a shower with a long pipe. The water is too cold, you turn, nothing happens, you turn more, and then it is burning hot.`,
  );
  await fig(s, G + P + 'topic3_hammer.gif', 'Animation: the same force controller on a soft surface, where the force rises calmly to 15 newtons, and on a hard surface, where it jumps between 0 and 38 newtons', {
    key: 'Wanted: 15 N. On the hard surface: 0 to 38 N, again and again.',
    src: 'Own simulation: 5,000 and 50,000 N/m, measurement 0.02 s late, ideal arm',
  });
  D.deeper(s, 'B2.G15', 'Why a spring stays calm');

  s = D.slide(
    'Text left',
    'Too strong and too late',
    [
      'On steel, one step of 0.1 mm changes the force by 5 N. On the soft mat it is only 0.5 N. So on steel the same program is **ten times stronger**.',
      'A strong correction with a late measurement goes too far. The controller fights against its own past.',
      'What helps: measure faster, correct more gently, or make the **tip softer**. A piece of rubber is often the cheapest way.',
    ],
    `WHY (3 min)
THE STRENGTH of the whole loop = strength of the program × stiffness of the surface. Soft mat: 0.002 × 5,000 = 10 per second. Steel: 0.002 × 50,000 = 100 per second.

STRENGTH × DELAY for our three surfaces: 10 × 0.02 = 0.2, 40 × 0.02 = 0.8, 100 × 0.02 = 2.0. The first one never passes 15 N. The second one swings a few times around 15 N, less each time. The third one never comes to rest.

WHERE IS THE LIMIT? For this ideal loop at 1.57, that is a surface of 39,000 N/m. CAREFUL: this number belongs to this loop. If the arm itself needs 0.05 s to follow, the limit falls to 1.06, or 26,500 N/m. For the person and the camera of the next topics there are other numbers again. Do not learn 1.57 by heart. Learn the direction: stronger and later are bad together. B2.G16 has the calculation.

The names "soft mat", "wood" and "steel" are examples. The real value depends on the whole chain: sensor, tool, table.

"The world is a part of the loop": this is new compared with lecture A2, where the arm moved in free air.`,
  );
  lines(s, N.delay.t, [['Hard: 50,000 N/m', N.delay['50000'].F, 'a'], ['Medium: 20,000 N/m', N.delay['20000'].F, 'p'], ['Soft: 5,000 N/m', N.delay['5000'].F, 's']], 5.7, 1.35, 7.03, 3.7, {
    title: 'Force (N) with the same program, wanted: 15 N',
    xt: 'Time (s)',
    xu: 0.2,
    xf: '0.0',
    x1: 0.8,
    lo: 0,
    hi: 40,
    unit: 10,
    alt: 'Line chart: on the soft surface the force rises calmly to 15 N, on the medium one it goes to 20 N and settles, on the hard one it jumps between 0 and 38 N',
  });
  [['0.002 × stiffness', '10', '40', '100 per second'], ['× delay 0.02 s', '0.2', '0.8', '2.0']].forEach((r, i) => {
    D.txt(s, r[0], { x: 5.95, y: 5.28 + i * 0.5, w: 2.4, h: 0.45, fontSize: 16, valign: 'middle' });
    [X.S, 'A86400', X.A].forEach((c, k) => D.txt(s, r[k + 1], { x: 8.35 + k * 1.25, y: 5.28 + i * 0.5, w: k === 2 ? 1.95 : 1.2, h: 0.45, fontSize: 17, bold: true, color: c, valign: 'middle' }));
  });
  src(s, 'Own simulation: speed = 0.002 m/s for every newton that is missing. The limit lies at 1.57 (B2.G16)', 5.7, 6.42, 7);
  D.deeper(s, 'B2.G16', 'The limit of a late loop');

  s = D.slide(
    'Text left',
    'Soft in one direction, stiff in the others',
    [
      'To wipe a table you need both kinds of control at the same time. Look at the directions of the **task**, not at the joints of the robot.',
      '[[a|Along the strip:]] position. The way is the product.',
      '[[k|Across the strip:]] position, so that no gap is left.',
      '**Down:** force, 15 N. The table decides the height.',
      'This mixture is called **hybrid control**.',
    ],
    `DIRECTIONS OF THE TASK (3 min)
Put a real object on the desk and let the class find the directions: a book to wipe, a bottle with a screw cap, a drawer, a light switch.

THE FIRST QUESTION in every contact job: which direction belongs to the world, and which one belongs to me?

COMPARE WITH PART 1: the SCARA arm is soft sideways and stiff downwards because of its bearings. Here we choose it in software, in any direction, also on a slope.

THE DIRECTIONS TURN WITH THE SURFACE. On the car roof of the opener, "down" is another direction at every point. It comes from a model, from a camera, or from the force itself: on a smooth surface the measured force points at a right angle to it.

THE ORANGE ARROW is F, the force of the hand on the table.

HISTORY: Matthew Mason described the idea of the directions in 1981, Marc Raibert and John Craig built a controller with it in the same year.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 5.0);
  {
    const p = await D.fit(s, A + P + 'slide10_topic3_task.png', 5.95, 1.65, 6.5, 4.5, 'A violet tool with a round tip wipes a plate: a red arrow points along the strip, a green arrow across it');
    const at = (u, v) => [p.x + u * p.w, p.y + v * p.h];
    let q = at(0.7, 0.6);
    D.txt(s, ['**along**', 'position'], { x: q[0], y: q[1], w: 1.5, h: 0.6, fontSize: 16 });
    q = at(0.61, 0.28);
    D.txt(s, ['**across**', 'position'], { x: q[0], y: q[1], w: 1.5, h: 0.6, fontSize: 16 });
    q = at(0.18, 0.02);
    D.line(s, q[0] + 0.9, q[1] + 0.1, q[0] + 0.9, q[1] + 1.35, { arrow: true, w: 5, color: X.A });
    D.txt(s, ['**down**', 'force 15 N'], { x: q[0] - 0.55, y: q[1] + 0.35, w: 1.3, h: 0.6, fontSize: 16, align: 'right' });
  }
  src(s, 'Idea: ' + H.cites('mason1981', 'raibert1981'), 5.7, 6.45, 7);
  D.deeper(s, 'B2.G19', 'Hybrid control');

  s = D.slide(
    'Title only',
    'Four jobs, sorted by direction',
    null,
    `FOUR JOBS (3 min)
Hide the table and let groups of three fill in one row each. Then compare.

DRAWER: along the rails you pull. Sideways the rails lead: if the arm insists on its own line, the drawer jams.
SCREW CAP: turn it, and at the end limit the torque. Down: a light force, so that the thread catches. Sideways and tilt: soft, so that the cap finds its place.
PLUG: push it in with a limited force. Sideways soft: the plug slides into the hole.
WIPE: from the last slide.

THE PATTERN: where the world leads, be soft. Where the product is a place, be stiff. Where the product is a pressure, control the force.

How a robot SEARCHES for the hole, and what it does when a plug tilts and jams, is a topic of its own: lecture B3.

"Soft" means the virtual spring with a small stiffness. "Position" can be a stiff spring.`,
  );
  D.table(
    s,
    [
      ['Job', 'You decide the position', 'You decide the force', 'The world leads: be soft'],
      ['**Wipe a table**', 'Along and across the strip', 'Down', 'Tilt of the tool'],
      ['**Open a drawer**', 'Along the rails', 'Only a limit', 'Sideways, up and down'],
      ['**Put in a plug**', 'Turn about its own axis', 'Along the hole', 'Sideways and tilt'],
      ['**Close a screw cap**', 'Turn, until the torque limit', 'Down, lightly', 'Sideways and tilt'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.7, 3.35, 2.7, 3.38], fs: 18, rowH: [0.52, 0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'Where the world leads, be soft. How a robot searches for a hole and what it does when a part jams: lecture B3.', 0.6, 5.55, 12.13, 0.9, 18);

  s = D.slide(
    'Title only',
    'Two ways to make an arm soft',
    null,
    `IMPEDANCE AND ADMITTANCE (3 min)
A slide for people who want to buy or build something. The two words are easy to confuse, so say them slowly.

IMPEDANCE: the robot measures a movement and answers with a force. The arm itself must be easy to push: little friction, or a torque sensor in every joint. Example: the Franka arm.

ADMITTANCE: the robot measures a force and answers with a movement. The arm can be heavy and stiff. It needs a force sensor at the wrist and its normal position controller. This is how a classic factory arm becomes soft.

WHERE EACH ONE IS WEAK: impedance has small position errors in free air, because friction eats small forces. Admittance can hammer at a hard contact, as on the last slides: the force is measured first and turned into a movement afterwards. B2.G17 calculates the limit.

WHERE IS THE SENSOR? A sensor at the wrist feels only what happens behind it. If somebody pushes the elbow, only sensors in the joints notice it.

QUESTION: "Which one is your own arm?" Closer to the first: a muscle gives way like a spring by itself.`,
  );
  for (const [i, r] of [
    ['Impedance', 'measures a movement, answers with a force', '“You moved me 5 cm, so I push back with 20 N.”', ['Needs an arm that is easy to push, or torque sensors in the joints', 'Good at a hard contact', 'Less exact in free air'], X.T, md.MdOpenInFull],
    ['Admittance', 'measures a force, answers with a movement', '“You push with 20 N, so I go back 5 cm.”', ['Works with most arms, plus a force sensor at the wrist', 'Good in free air and with heavy tools', 'Can hammer at a hard contact'], X.S, md.MdTouchApp],
  ].entries()) {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.35, 5.95, 4.05);
    D.dot(s, x + 0.3, 1.62, 0.9, r[4], '');
    await D.icon(s, r[5], x + 0.5, 1.82, 0.5, 'FFFFFF', r[0]);
    D.txt(s, ['**' + r[0] + '**'], { x: x + 1.45, y: 1.58, w: 4.2, h: 0.5, fontSize: 24, valign: 'middle' });
    D.txt(s, r[1], { x: x + 1.45, y: 2.08, w: 4.4, h: 0.45, fontSize: 17, color: X.G, valign: 'middle' });
    D.txt(s, '//' + r[2] + '//', { x: x + 0.3, y: 2.85, w: 5.4, h: 0.5, fontSize: 18 });
    D.txt(s, r[3].map((q) => '- ' + q), { x: x + 0.3, y: 3.5, w: 5.4, h: 2.1, fontSize: 17, paraSpaceAfter: 8 });
  }
  D.txt(s, 'For the person who pushes, both feel the same.', { x: 0.6, y: 5.6, w: 12.1, h: 0.45, fontSize: 17.5 });
  src(s, 'Properties of both: ' + H.cites('ott2010', 'keemink2018'), 0.6, 6.15, 8);
  D.deeper(s, 'B2.G17', 'Impedance or admittance');

  s = D.slide(
    'Text left',
    'Where does the neural network sit?',
    [
      'A network that looks at pictures needs time. It may give a new answer 20 times per second. A hard contact is over in a few hundredths of a second.',
      'So robots work in **layers**. The slow layer says where to go, and sometimes how softly.',
      'The fast layer is the virtual spring. It works 1,000 times per second and never waits for the slow one.',
    ],
    `LAYERS (3 min)
WHAT THE SLOW LAYER SENDS: usually the goal of the spring, as a short list of poses for the next moments. In some research programs the network also chooses the stiffness (Adaptive Compliance Policy, 2025).

20 answers per second is an example. Networks of this kind work between a few and some tens of answers per second.

1,000 times per second is the rate of the real-time interface of the Franka arm.

THE SAME PATTERN is everywhere in this course: slow planning above, fast control below. In lecture A1 it was sense, think, act with different clocks.

QUESTION: "Why not run the network 1,000 times per second?" The camera delivers only 30 to 60 pictures per second, and a large network needs longer than a millisecond for one picture.`,
  );
  [
    ['Camera and network', '“Go there, be soft”', 'for example\n20 times per second', X.T, 1.35],
    ['Virtual spring', 'position and speed in, torques out', '1,000 times\nper second', X.S, 2.85],
    ['Motors', 'turn current into torque', 'faster still', X.A, 4.35],
  ].forEach((r, i) => {
    box(s, r[0], r[1], 5.7, r[4], 4.5, 1.12, r[3], { fs: 21, fs2: 16 });
    D.txt(s, r[2].split('\n'), { x: 10.45, y: r[4], w: 2.28, h: 1.12, fontSize: 17, bold: true, valign: 'middle', color: r[3] });
    if (i < 2) D.line(s, 7.95, r[4] + 1.14, 7.95, r[4] + 1.47, { arrow: true, w: 2.5 });
  });
  src(s, '1,000 per second: ' + D.cite('franka_fci') + '. Network that chooses the stiffness: ' + D.cite('hou2025acp'), 5.7, 5.75, 7);

  s = D.slide(
    'Text left',
    'The spring forgives the network',
    [
      'Between two answers of the network, 0.05 seconds pass. A hand with 0.2 m/s moves **1 cm**, blind.',
      'If this centimetre goes into a hard table, a stiff arm presses with 200 N in the end, a soft spring with 5 N.',
      'The **first touch** is another question: at this speed a free hand of 5 kg hits a hard surface with 100 N. So slow down near the table.',
      'Therefore learned programs for contact jobs often steer the goal of a spring and not the motors.',
    ],
    `WHY THE LAYER HELPS (3 min)
CALCULATE TOGETHER: 1 s / 20 = 0.05 s. 0.2 m/s × 0.05 s = 0.01 m. 20,000 × 0.01 = 200 N, 500 × 0.01 = 5 N.

TWO SEPARATE CALCULATIONS. Do not add their results.
AT REST: the goal is 1 cm inside a table that does not give way at all: 200 N and 5 N. If the table gives way like 50,000 N/m, it is 143 N and still 5 N.
THE FIRST TOUCH: a free hand of 5 kg, without the push of its motors, meets a surface of 50,000 N/m: 0.2 × √(5 × 50,000) = 100 N (slide "The first touch is a hit"). A hand that is driven has another peak.
So the soft spring makes the LASTING force small. It does not make a fast hit harmless. A low speed near the table, a soft tip and a limit for the force are still needed.

COULD THE NETWORK MAKE THE SPRING ITSELF, 20 times per second? B2.G16 calculates it for our hand of 5 kg with values that are one step old: the spring must then be softer than 490 N/m, otherwise it swings more and more. In practice one would stay far below, for example at 150 N/m. With 1,000 steps per second the same calculation allows more than a million.

LINK TO D2: a policy that predicts a short list of future goals fits well to this layer. The spring follows the list while the network calculates the next one.`,
  );
  big(s, 5.7, 1.35, 7.03, '1 cm', 'moves the hand between two answers of the network, at 0.2 m/s', X.INK, 1.5);
  D.line(s, 7.4, 2.9, 7.4, 3.3, { arrow: true, w: 2.5 });
  D.line(s, 11.0, 2.9, 11.0, 3.3, { arrow: true, w: 2.5 });
  big(s, 5.7, 3.35, 3.43, '200 N', 'at rest, stiff arm (20,000 N/m)', X.A, 1.5);
  big(s, 9.3, 3.35, 3.43, '5 N', 'at rest, soft spring (500 N/m)', X.S, 1.5);
  key(s, 'Slow and clever above, fast and simple below.', 5.7, 5.05, 7.03, 0.8, 19);
  src(s, 'Own calculation, example numbers', 5.7, 6.0, 7);

  s = D.slide(
    'Title only',
    'Your turn: which order would you give?',
    null,
    `YOUR TURN (3 min)
Two minutes in pairs. For each job: position, spring or force, and in which direction? The answers are on the next slide, so stop here first.

There is often more than one good answer. The reason counts.`,
  );
  [
    ['Write with a pen on paper', 'The paper lies on a table that is a little crooked.', X.S],
    ['Hand over a cup to a person', 'The person takes it at a moment that you do not know.', X.T],
    ['Drill a hole at a marked point', 'The drill must not slip away, and it must not break.', X.A],
    ['Put a book into a full shelf', 'The gap is 2 mm wider than the book.', X.G],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.28;
    D.card(s, 0.6, y, 12.13, 1.12);
    D.dot(s, 0.85, y + 0.24, 0.64, r[2], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: 1.8, y, w: 4.6, h: 1.12, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 6.5, y, w: 6.0, h: 1.12, fontSize: 18, valign: 'middle' });
  });

  s = D.slide(
    'Title only',
    'Our answers',
    null,
    `ANSWERS (2 min)
1 PEN: a hybrid job like wiping. About 1 N is enough for a ballpoint pen on paper (our own estimate, press on a kitchen scale and look).
2 CUP: the person pulls. A soft hand gives way, and the pull is the sign to open the fingers. A position controller would hold the cup against the person.
3 DRILL: position across, so that the drill stays on the mark. Along the axis a limited force: the material decides how fast it goes.
4 BOOK: position from the camera is good to a few millimetres, and the gap forgives only 2 mm (1 mm on each side). Soft sideways, the neighbours lead the book. If the book tilts, it jams: lecture B3.

If a group has another answer with a good reason, take it.`,
  );
  D.table(
    s,
    [
      ['Job', 'Our choice', 'Why'],
      ['**1  Pen on paper**', 'Along the paper: position. Down: force', 'The line is the product. The table decides the height'],
      ['**2  Hand over a cup**', 'A soft spring in all directions', 'The person leads. The pull is the sign to let go'],
      ['**3  Drill a hole**', 'Sideways: position. Along the drill: force', 'The mark decides the place, the material the speed'],
      ['**4  Book into a shelf**', 'Inwards: slowly, with a force limit. Sideways: soft', 'The neighbours lead the book'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.9, 4.6, 4.63], fs: 18, rowH: [0.52, 0.95, 0.95, 0.95, 0.95] },
  );
  D.txt(s, 'Another answer can be right as well. Ask for each direction: what is the product, and who leads?', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 18 });

  // ════════════════════════════════════════════════ B2.5
  D.section('B2.5 Teleoperation and teaching by hand', 'B2.5');
  s = opener(
    'B2.5',
    'One hand moves two arms',
    ['A person sees the scene, understands it and knows what to do. How can this person lend these abilities to an arm that stands somewhere else?'],
    'About 30 minutes',
    `OPENER (1 min)
The teal arm is the leader. A person holds it and moves it. The orange arm is the follower and copies every joint.

Ask: "Where do people do this for a living?" Surgery with a console beside the patient, nuclear plants, the deep sea, bomb disposal, space.

WHY THIS TOPIC IN AN AI PROGRAMME? Language models learn from text that people have already written. For robot movements the collections are much smaller. Open X-Embodiment (2023) joined data of 22 robots, but for your robot and your job there are often no examples. Somebody has to produce the examples, and steering a robot from a distance is one way to do it.

THE WORDS: teleoperation means "working from a distance". Leader and follower are the two arms.`,
  );
  await D.fit(s, G + P + 'slide14_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a teal arm is moved and an orange arm copies its movement with a small delay');

  s = D.slide(
    'Text left',
    'Leader and follower',
    [
      'Build two arms with the same joints. A person moves the small one, the **leader**. The other one, the **follower**, gets the same joint angles, many times per second.',
      'No inverse kinematics is needed. Six numbers go through a cable.',
      'The person also feels limits: when a joint of the leader is at its end, the hand notices it.',
      'Look at the two points on every line. The follower is always a little late.',
    ],
    `LEADER AND FOLLOWER (3 min)
Watch the points on the right in the animation: teal first, orange behind it. The last line is the gripper.

THE PROGRAM: read the angles of the leader, check the limits, send them to the follower, store everything for later. B2.G20 has the code.

WHY IS THAT EASIER THAN A JOYSTICK? A joystick gives speeds in x, y, z and three turns. The person has to translate a movement of the hand into six numbers. With a leader arm the hand does what it wants to do.

DEMONSTRATION: two students stand side by side. One moves an arm slowly, the other copies it. Then the copying student closes the eyes and gets instructions in words: "left, a bit up, turn". The first is a leader arm, the second a joystick.

WEAK POINT: a leader fits only robots with similar joints.

In the animation the follower is late by about a tenth of a second. That is a value of the drawing, not a measurement.`,
  );
  await fig(s, G + P + 'slide15_topic5_lead.gif', 'Animation: a leader arm and a follower arm move, a panel shows six joint angles of both, the follower is a little late', {
    key: 'The hand of the person does what it wants to do. The robot copies the joints.',
    src: 'Model of the SO-101 arm: ' + D.cite('menagerie'),
  });

  s = D.slide(
    'Title only',
    'Five ways to hand over your movement',
    null,
    `DEVICES (4 min)
"What you move" decides the mathematics. A leader arm sends joint angles. The others send a pose or a speed of the hand, and the robot needs inverse kinematics for it (A2.3).

LET THE STUDENTS GUESS the last two columns first.

HEADSET: free movement in space with two hands, but the arms get tired, and nothing stops your hand when the robot meets a wall.
3D MOUSE: a knob that you can push, pull and turn in six directions.
A CAMERA THAT WATCHES YOUR HAND needs nothing in the hand. But fingers hide behind each other, and a hand has more joints than a gripper.

PRICES as given in the U-Arm paper (version of March 2026): U-Arm $50.5 with 6 joints and $56.8 with 7, GELLO $270, 3D mouse $220, headset $500, game controller $20. They are the statements of the authors of one of these devices.

QUESTION: "You need 500 demonstrations of folding a towel. Which device?" Two leader arms, or a headset with two controllers. A towel needs two hands.`,
  );
  D.table(
    s,
    [
      ['Device', 'You move', 'Strong', 'Weak'],
      ['**Leader arm** ($50 to 270)', 'a copy of the joints', 'Fast, you feel the limits', 'Fits only similar arms'],
      ['**Headset with controllers** ($500)', 'your hands in space', 'Free movement, two hands', 'Tired arms, nothing stops you'],
      ['**3D mouse** ($220)', 'a knob in six directions', 'Small, precise', 'Slow, needs practice'],
      ['**Game controller** ($20)', 'two sticks and buttons', 'Cheap, well known', 'Few directions at once'],
      ['**Camera that watches you**', 'your own hand', 'Nothing to hold', 'Fingers hide each other'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.75, 2.8, 2.8, 2.78], fs: 17, rowH: [0.5, 0.76, 0.76, 0.76, 0.76, 0.76] },
  );
  D.txt(s, 'Only the leader arm sends joint angles. With the others, the robot needs inverse kinematics.', { x: 0.6, y: 5.95, w: 12.1, h: 0.45, fontSize: 17.5 });
  src(s, 'Prices of the parts or the device: ' + H.cites('zou2025', 'wu2024gello'), 0.6, 6.5, 12);

  s = D.slide(
    'Text left',
    'Fast or careful? One comparison',
    [
      'The makers of a cheap leader arm compared it with a game controller. People steered a real arm through five tasks.',
      'With the leader arm a task took **17.7 s**, with the game controller 29.0 s.',
      'But 76% of the attempts succeeded with the leader arm, and 83% with the controller.',
      'The paper does not say how many people and how many attempts there were. So take it as a hint, not as a law.',
    ],
    `HOW TO READ A COMPARISON (3 min)
SOURCE: U-Arm, a paper on arXiv, version of March 2026. Robot: an xArm6. Five tasks with grasping and placing. Averages over the tasks: 17.70 s and 75.8% for the leader arm, 29.04 s and 83.0% for the game controller.

WHAT IS MISSING: the number of people, their practice, the number of attempts. And the authors built one of the two devices. This is no accusation: many papers are like that. It is a reason to read them with care.

QUESTIONS THAT YOU SHOULD ASK for every such table (we need them again at the end of today):
Who measured? How many attempts? In the real world or in a simulation? What was changed between the attempts?

DISCUSSION: "For collecting training data, what is better: fast with more failures, or slow with fewer?" A failed attempt can be thrown away. Count the good attempts per hour: 3,600 / 17.7 × 0.758 = 154 against 3,600 / 29.04 × 0.83 = 103, without the time for putting things back.`,
  );
  bar(s, ['Leader arm', 'Game controller'], [['Seconds for one task', [17.7, 29.0], 's']], 5.7, 1.35, 7.03, 2.4, { title: 'Time for one task (s)', fmt: '0.0', cf: 16, df: 18, hi: 35, alt: 'Bar chart: leader arm 17.7 seconds, game controller 29.0 seconds' });
  bar(s, ['Leader arm', 'Game controller'], [['Success', [75.8, 83.0], 'a']], 5.7, 3.85, 7.03, 2.4, { title: 'Successful attempts (%)', fmt: '0', cf: 16, df: 18, hi: 100, alt: 'Bar chart: leader arm 76 per cent, game controller 83 per cent' });
  src(s, 'Real arm, five tasks, number of attempts not given: ' + D.cite('zou2025'), 5.7, 6.4, 7);

  s = D.slide(
    'Text left',
    'The person is part of the loop',
    [
      'With a delay the person sees the **past**. On the screen the hand is still far away, so you push on. In reality it has already arrived.',
      'We let a simulated person follow a square of 20 cm, always with the same strength of correction. Only the delay changes.',
      'With 0.3 s the line is about three times as bad. With 0.6 s it is no square any more.',
      'Too strong and too late: we know this from the hammer on steel.',
    ],
    `DELAY (3 min)
THE MODEL: the simulated person corrects with 2 per second (an error of 1 cm gives 2 cm/s), reacts after 0.15 s, and sees the picture 0, 0.3 or 0.6 s late. The person also knows how fast the point on the line moves. Small random movements are added. Mean distance from the line: 0.3, 0.9 and 1.5 cm. It is a model, not a measurement with people.

STRENGTH × WHOLE DELAY: 2 × 0.15 = 0.3, 2 × 0.45 = 0.9, 2 × 0.75 = 1.5. For this simple model the limit is 1.57, so the last one is nearly unstable. Another person with another arm has another limit.

DEMONSTRATION: one student with closed eyes, the other gives commands to touch a pen on the desk. Then the helper has to count "one, two" in the head before each command. The hand begins to swing.

QUESTION: "What would you do as the person?" Correct more gently, or move and wait. Next slide.`,
  );
  await fig(s, G + P + 'slide17_topic5_tele.gif', 'Animation: a simulated person traces a square without delay, with 0.3 s and with 0.6 s delay; the mean error grows from 0.3 to 0.9 and 1.5 cm', {
    key: 'Same person, same strength. Only the delay is different.',
    src: 'Own model: strength 2 per second, reaction time 0.15 s. Not measured with people',
  });

  s = D.slide(
    'Text left',
    'Delay costs time',
    [
      'A person who notices the delay corrects more gently. The hand becomes calm again, and **slow**.',
      'In our model the time grows in step with the whole delay, picture plus reaction: twice the delay, twice the time.',
      'Real people often change their strategy: move a little, **wait**, look, move again. William Ferrell described this in 1965.',
      'To the Moon and back, a radio signal needs 2.6 seconds.',
    ],
    `DELAY AND TIME (3 min)
THE CHART: the same model of a person as before, but now with the best strength for each delay. Time until the hand stays within 5% of the way to the goal. The whole delay is the extra delay plus 0.15 s of reaction. The time is 2.3 times the whole delay. With 2 s extra: 2.15 × 2.28 = 4.9 s.

Real people are slower: they need time to look and to decide. The model shows only the part that comes from the delay.

MOVE AND WAIT: Thomas Sheridan and William Ferrell studied it in the 1960s with the question how a person on Earth could control a machine on the Moon. Distance about 384,400 km, light needs 1.28 s one way.

WHAT HELPS
Shorten the way of the signal.
Show a prediction: draw the hand where it will be, not where it was.
Give the robot reflexes of its own: the person says where, the robot does the last centimetre. This is the next slide.`,
  );
  bar(s, ['0 s', '0.25 s', '0.5 s', '1 s', '2 s'], [['Time', ['0', '0.25', '0.5', '1.0', '2.0'].map((k) => N.person.time[k].t5), 's']], 5.7, 1.35, 7.03, 4.75, {
    dir: 'col',
    title: 'Time until the hand stays within 5% of the way (s)',
    xt: 'Extra delay of the picture',
    fmt: '0.0',
    cf: 16,
    df: 18,
    gap: 55,
    hi: 5.8,
    alt: 'Column chart: 0.3 seconds without extra delay, 0.9 with 0.25 s, 1.5 with 0.5 s, 2.6 with 1 s, 4.9 with 2 s',
  });
  src(s, 'Own model: reaction 0.15 s, best strength for each delay. Move and wait: ' + D.cite('ferrell1965'), 5.7, 6.3, 7);

  s = D.slide(
    'Title only',
    'What the person does not feel',
    null,
    `FORCE FEEDBACK (3 min)
Ask first: "You control a robot hand over a screen and grasp an egg. What is missing?" The feeling. You see that the shell breaks, but too late.

THREE ANSWERS
1 SHOW IT: a coloured bar or a sound for the force. Cheap, and it cannot make the arms swing by itself.
2 GIVE IT BACK: the leader has motors, too. If the follower touches a wall, the leader pushes against your hand. The technical word is bilateral control. Now the force travels back with a delay, and the two arms can begin to hammer. In our simulation of B2.G20 this happens with a delay of 0.02 s in each direction. There are methods that keep it calm, but then a wall feels softer than it is.
3 LIMIT IT: the follower is soft. The person says where, the spring limits the force.

EVERYDAY EXAMPLE: a game controller that vibrates (1).

THE MOON: 1 and 3. With 2.6 s of delay, direct force feedback would arrive long after the contact.

FOR TRAINING DATA: if the person does not feel the force, the demonstrations contain clumsy pushes, and the network learns them.`,
  );
  for (const [i, r] of [
    ['Show it', 'A bar, a colour or a sound tells the force.', ['Cheap, stays calm', 'You have to look at it'], X.S, md.MdVisibility],
    ['Give it back', 'Motors in the leader push against your hand.', ['You feel the contact', 'With a delay both arms can hammer'], X.A, md.MdSyncAlt],
    ['Limit it', 'The follower is soft. A spring limits the force.', ['Helps with every delay', 'You still feel nothing'], X.T, md.MdOpenInFull],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.35, 3.89, 3.95);
    D.dot(s, x + 0.25, 1.6, 0.84, r[3], '');
    await D.icon(s, r[4], x + 0.38, 1.73, 0.58, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.3, y: 1.6, w: 2.45, h: 0.84, fontSize: 23, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.7, w: 3.45, h: 0.95, fontSize: 18 });
    D.txt(s, ['**+**  ' + r[2][0], '**−**  ' + r[2][1]], { x: x + 0.25, y: 3.75, w: 3.45, h: 1.4, fontSize: 17, paraSpaceAfter: 7 });
  }
  key(s, 'Would you choose “give it back” for a robot on the Moon? The signal needs 2.6 seconds there and back.', 0.6, 5.5, 12.13, 0.8, 18);
  D.deeper(s, 'B2.G20', 'Feeling over a distance');

  s = D.slide(
    'Text left',
    'Teaching by hand',
    [
      'Another way: take the arm itself and lead it. For this it has to be easy to move.',
      'Switch the motors off? Then it falls, as on the left. (Not every real arm has brakes that hold it.)',
      'Better: the program calculates which torques **carry the weight** of the arm at this moment, and gives these.',
      'You pull with about 10 N, and the arm follows. You let go, and it stays. Press “store”: the point is taught.',
      'On a real arm: only with the function that the maker has built in, and with a trained person.',
    ],
    `HAND GUIDING (3 min)
THE WORDS: gravity compensation (the motors carry the weight), hand guiding or lead-through programming, and in papers kinesthetic teaching.

SIMULATION with the Franka arm in MuJoCo. Left: no torque. The hand falls from 56 cm to 10 cm above the floor in half a second; there the animation stops, a hit is not calculated. Right: torque = weight and speed forces of the arm in this posture, and a small brake at each joint (9 Nms/rad). Carrying the weight alone does not stop a moving arm, the brake does. A person is modelled as a soft pull, 10 N on average, 20 N at most. After letting go, the hand drifts by less than a millimetre.

DEMONSTRATION: a student stretches one arm to the side, relaxed. Another one carries the weight, one hand under the elbow and one under the wrist. A third person can now lead the hand with one finger.

SAFETY: here the person touches an arm with working motors. In this course we do it only in the simulation. On a real arm use only the function for hand guiding that the maker has built in, together with a trained person, after a risk assessment (lecture E3). A low speed or a small force alone protects nobody.

WHICH ARMS CAN DO IT? Many cobots. A large factory arm only with a force sensor and admittance control.

SEVEN JOINTS: while you hold the hand, you can also push the elbow aside. The hand stays, the elbow moves (part 1, B2.1). B2.G18 shows how a program does both.

A WEAK POINT for learning from pictures: your own hand is in the picture, and later it is missing.`,
  );
  await D.fit(s, G + P + 'slide19_topic5_guide.gif', 5.7, 1.35, 7.03, 3.52, 'Animation: without motor torque the arm falls; with the weight carried by the motors a person leads the hand through the air and it stays where it is left');
  big(s, 5.7, 5.02, 2.25, '0.5 s', 'for a fall of 46 cm', X.A, 1.35);
  big(s, 8.09, 5.02, 2.25, '10 N', 'mean pull of the person', X.T, 1.35);
  big(s, 10.48, 5.02, 2.25, '< 1 mm', 'drift after letting go', X.S, 1.35);
  src(s, 'Own simulation with the model of the Franka arm: ' + D.cite('menagerie'), 5.7, 6.45, 7);
  D.deeper(s, 'B2.G18', 'Hand and elbow');

  s = D.slide(
    'Text left',
    'Tell the arm what it carries',
    [
      'The program can carry the weight only if it knows it: all links, and the **tool**.',
      'You mount a new gripper of 0.7 kg and forget to enter it. When you let go, the arm sinks. In our simulation the hand is **21 cm** lower after one second.',
      'If you enter a gripper that is not there, the arm rises.',
      'So after a new tool, first enter its weight and where this weight sits.',
    ],
    `THE TOOL (2 min)
SIMULATION: Franka arm, posture as in the last animation, a point mass of 0.7 kg, 6 cm below the flange. The joints have the same friction as while guiding. The hand sinks by 8.5 cm in 0.5 s, 21 cm in 1 s, 37 cm in 2 s. A real arm has more friction in its joints and sinks more slowly or not at all, but every force that it feels is then wrong by the weight of the tool.

SAFETY: this is a typical surprise of the first day with a cobot. In this course we do it only in the simulation. BEFORE ANYBODY MOUNTS A TOOL OR TOUCHES THE ARM: arm down on a support, power disconnected, checked (A5.7, OSHA 1910.147). An emergency stop is not enough. Then follow the manual of the maker, together with a trained person: enter the data and check them with the arm low above a support, at low speed, with nobody within reach. A stop button does not prevent the first wrong movement, and a low speed alone protects nobody.

THE DATA: mass, centre of the mass, and for fast movements also the inertia. Many controllers can measure them: the arm moves to a few postures and weighs its own hand (A3.G9 shows the calculation).

THE SAME ERROR in force control: 0.7 kg are 6.9 N. A program that wants to press with 5 N will be wrong by more than that.`,
  );
  bar(s, ['after 0.5 s', 'after 1 s', 'after 2 s'], [['Centimetres', [8.5, 20.6, 36.6], 'a']], 5.7, 1.35, 7.03, 3.7, { title: 'How far the hand sinks with an unknown tool of 0.7 kg (cm)', fmt: '0', cf: 17, df: 18, hi: 44, alt: 'Bar chart: the hand sinks 9 cm in half a second, 21 cm in one second, 37 cm in two seconds' });
  key(s, 'New tool? Enter its weight before the arm moves. Mount it only with the arm down on a support, power disconnected, checked.', 5.7, 5.25, 7.03, 0.95, 18);
  src(s, 'Own simulation with little friction in the joints. A real arm sinks more slowly', 5.7, 6.35, 7);

  s = D.slide(
    'Title only',
    'Repeat it or learn from it?',
    null,
    `PLAYBACK AND LEARNING (3 min)
The bridge to lecture D2 (learning by watching). Do not explain the learning here.

PLAYBACK: record once, play a thousand times. Good for a painting robot: an experienced painter leads the arm once, the robot repeats it. If the car stands 5 cm further to the left, the paint is 5 cm beside it.

LEARNING uses many recordings together with the pictures. It does not store one path. It stores the connection between what is seen and what was done. If the cup stands somewhere else, another path comes out.

HOW MANY DEMONSTRATIONS? That depends on the task and the method. One well-known example, ALOHA (2023), used 50 for most of its tasks.

WHAT HAS TO BE RECORDED? Let the class collect: joint angles, gripper, pictures of all cameras, the command of the leader, and one common clock (time stamps, A3.6).

QUESTION: "Which column for a camera that films a commercial, ten times the same movement?" Playback.`,
  );
  D.table(
    s,
    [
      ['', 'Repeat (playback)', 'Learn from demonstrations'],
      ['**Demonstrations**', 'One good one', 'Often tens or more'],
      ['**What is stored**', 'The path of the joints', 'Pictures, angles, commands, one common clock'],
      ['**The cup stands somewhere else**', 'The hand grips the air', 'It can find the cup, if the examples were varied'],
      ['**Can you predict the path?**', 'Yes', 'Only by testing'],
      ['**Good for**', 'Paint, glue, camera movements', 'Untidy tables, soft things'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.9, 3.6, 4.63], fs: 18, rowH: [0.52, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  D.txt(s, 'How a network learns from demonstrations is the topic of lecture D2. Example with 50 demonstrations per task: ALOHA.', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 17.5 });
  src(s, D.cite('zhao2023'), 0.6, 6.5, 8);

  s = D.slide(
    'Text left',
    'Record the wish',
    [
      'The person presses on a table through two arms. The follower stops at the table. The leader goes on, 10 mm deeper.',
      'These 10 mm are the wish to press. The spring in the follower turns them into a force: 1,000 N/m × 0.010 m = 10 N.',
      'Whoever records only the follower loses this. The robot then learns to **touch** the table, but not to press.',
      'So store the angles of the leader as well.',
    ],
    `THE WISH (2 min)
CALCULATE: a spring of 1,000 N/m, pulled by 0.010 m, gives 10 N. The stiffness is an example.

CAREFUL: a difference of positions is no force. It becomes one through the known stiffness of the follower, and only at rest. While both arms move, the follower is behind the leader in free air as well.

It is the idea of B2.3 again: a goal below the surface.

THE SAME IDEA IN A PAPER: the authors of ALOHA record the joint positions of the leader as the action, because the difference between leader and follower contains the force.

FOR COMPUTER ENGINEERS: the label of your training data is the command, not the result. In free air both are nearly the same, and nobody notices the mistake. At the first contact the policy is too weak.`,
  );
  await fig(s, A + P + 'topic5_wish.png', 'Two drawings: the leader is 10 mm below the height of the table; the follower stands on the table and a spring pulls it towards a goal 10 mm deeper, with 1,000 newtons per metre times 10 mm, equal to 10 newtons', {
    key: 'At rest: stiffness × (leader − follower) = the force that the person wanted.',
    src: 'The leader as the recorded action: ' + D.cite('zhao2023'),
  });

  // ════════════════════════════════════════════════ B2.7
  D.section('B2.7 Visual servoing', 'B2.7');
  s = opener(
    'B2.7',
    'Look while you move',
    ['Look at a needle for a long time, close your eyes, and then thread it. Hardly anybody can do that. With open eyes you look, move a little and look again.'],
    'About 35 minutes',
    `OPENER (1 min)
A camera moves above a plate with four coloured points until it sees the points at the right places in its picture.

DEMONSTRATION FIRST: a student looks at a pen on the desk, closes the eyes, takes two steps and tries to touch its tip. Then the same with open eyes. The hand is the same, the pen is the same. The difference is the loop.

The technical name is visual servoing: a movement that is steered by what a camera sees, again and again.`,
  );
  await D.fit(s, G + P + 'slide21_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a camera moves above a plate with four coloured points, dotted lines connect camera and points');

  s = D.slide(
    'Text left',
    'Look once or look all the time',
    [
      'In part 1 the robot took one picture, calculated the goal and moved there. If the camera is wrong, the hand lands beside the goal. If somebody moves the box, it does not notice.',
      'On the right the **same bad camera** looks 30 times per second. After every picture the hand moves a small part of the way that is left.',
      'The box is moved, and the hand still arrives.',
    ],
    `LOOK AND MOVE (4 min)
THE CAMERA in both pictures is mounted 5 degrees crooked and measures 5% too much.

IN THE ANIMATION the box is moved by 13 cm in the middle. Left: the hand ends 105 mm beside the box. Right: 1 mm.

WITHOUT MOVING THE BOX, for a goal 40 cm away: looking once gives an error of 41 mm. The 5 degrees alone: 0.40 m × sin 5° = 35 mm. The 5% alone: 20 mm. They point in different directions, so together they give 41 mm, not 55.

THE LOOP: after every picture the hand moves 15% of the way that the camera reports.

QUESTION: "Where does the loop fail?" When the camera cannot see the goal, and when it is late. Both come later.`,
  );
  await fig(s, G + P + 'topic7_look.gif', 'Animation: on the left the hand moves after one look and ends 105 mm beside the box that was moved; on the right it looks all the time and arrives with an error of 1 mm', {
    key: 'The same camera, the same error. One look: **105 mm** off. Many looks: **1 mm**.',
    src: 'Own simulation: camera wrong by 5° and 5%, 15% of the rest per picture',
  });

  s = D.slide(
    'Text left',
    'Why the error disappears',
    [
      'The crooked camera says: “40 cm, that way”, and the direction is wrong by 5°. The hand moves a small step, a little to the side.',
      'New picture: “35 cm, that way”. Again 5° wrong, but now of a **shorter** way.',
      'At the goal the camera sees no difference at all. And 5° of nothing is nothing.',
      'Condition: the camera sees the **goal and the hand**, or it sits on the hand.',
    ],
    `WHY (3 min)
CALCULATE A FEW STEPS TOGETHER: 400 mm, then each picture leaves about 84% of the way: 337, 284, 240 ... After 20 pictures 13 mm are left, after 40 pictures 0.4 mm. At 30 pictures per second that is 1.3 seconds.

THE CONDITION is important. The camera must compare hand and goal in the same picture, or it must sit on the hand and know how the goal should look from the right place. If it measures only where the goal is, and the arm measures where the hand is, the errors between the two remain.

HOW CROOKED MAY THE CAMERA BE? In this simple loop without a delay up to about 85 degrees. At 86 degrees every step leads a little farther away, although the camera sees everything. With a late picture or a stronger correction the limit is lower. So the sentence "the error disappears" is for a small error and a gentle correction, as here: 5 degrees and 15%. Good question for the class: "What happens at 180 degrees?" The hand runs away from the goal.

A small error of the scale is harmless, too: 5% too much makes the steps 5% larger.

LINK TO PART 1: the absolute accuracy of an arm (B2.1) matters less in such a loop.`,
  );
  bar(s, N.look.k.map(String), [['Error', N.look.bars.map((v) => (v > 10 ? Math.round(v) : v)), 's']], 5.7, 1.35, 7.03, 4.1, {
    dir: 'col',
    title: 'Distance from the goal (mm), with the crooked camera',
    xt: 'Number of pictures',
    fmt: 'General',
    cf: 16,
    df: 16,
    gap: 45,
    hi: 460,
    alt: 'Column chart: 400 mm at the start, 171 after 5 pictures, 73 after 10, 31 after 15, 13 after 20, 2.4 after 30, 0.4 after 40',
  });
  key(s, 'One look: 41 mm beside the goal. 40 pictures: 0.4 mm.', 5.7, 5.6, 7.03, 0.75, 18);
  src(s, 'Own calculation: camera wrong by 5° and 5%, 15% of the rest per picture', 5.7, 6.45, 7);

  s = D.slide(
    'Text left',
    'Four points lead the camera home',
    [
      'The camera sits on the hand. You do not have to know **where** the object is. Store one picture that shows how it should look from the right place. This is the goal.',
      'Then compare: where are the four points now, and where should they be? The difference is the error, in **pixels**.',
      'The program moves the camera so that every point comes closer to its cross.',
    ],
    `IMAGE-BASED VISUAL SERVOING (4 min)
THE SIMULATION is a real calculation with all six directions of movement. Start: 78 cm above the plate, shifted by 24 and 16 cm, turned by 35 degrees and tilted. Goal: 50 cm above the middle.

LOOK AT THE RIGHT PICTURE: the points go nearly straight to their crosses. Now the left picture: the camera flies a curve. The program cares only about the picture. The way in space is a result.

WHY FOUR POINTS? The camera has six directions, so it needs six numbers. Three points give six. But with three points there are several places with the same picture. The fourth point decides.

THE DISTANCE to the points is needed in the calculation, but not exactly. We tested wrong values of 20 cm, 1 m and 2 m for all points: the camera still arrives, on another way or in another time.

SOURCE: François Chaumette and Seth Hutchinson, Visual servo control, part I (2006). Very readable.`,
  );
  await fig(s, G + P + 'slide23_topic7_ibvs.gif', 'Animation: a camera above a plate with four points, and its picture in which the points move to their crosses', {
    key: 'The program never calculates where the plate is in metres.',
    src: 'Own simulation. Method: ' + D.cite('chaumette2006'),
  });

  s = D.slide(
    'Text top',
    'How the picture answers a movement',
    ['Every movement of the camera has its own pattern in the picture. Read a pattern backwards, and you have the controller: “The points must go to the right? Then move to the left.”'],
    `THE PATTERNS (3 min)
DEMONSTRATION: everybody takes out a phone, opens the camera and points it at a lamp on the ceiling. Move closer, to the side, turn, tilt, and watch the lamp.

Let the class answer: "The points should come closer together. What do you do?" Move back. "They should turn clockwise in the picture?" Turn the camera anticlockwise.

THE DIFFICULT PAIR: compare "to the left" and "turn to the left". If the object is small and far away, both patterns look nearly the same: all points move to the right. The program can then mix up the two movements. Large objects near the camera are easier. In numbers: for four points on a square of 20 cm at 50 cm the matrix behind the patterns has the condition number 64, for a square of 4 cm at 1 m it is 5,000 (B2.G21).

LINK TO C3.7: a robot that watches how all points move can also find out how it moved itself. This is visual odometry.`,
  );
  await D.fit(s, A + P + 'slide24_topic7_flow.png', 0.6, 2.45, 12.13, 3.4, 'Four patterns of arrows: forward, points fly outwards; to the left, points move right; turning, points go in a circle; tilting up, points move down');
  D.txt(s, '**Careful:** “move left” and “turn left” look nearly the same when the object is small and far away.', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Text left',
    'From pixels to a movement',
    [
      'Four points with two numbers each: the error is a list of **eight** numbers.',
      'The camera can move in **six** ways: along three axes and about three axes.',
      'A table, the matrix **L**, says how each of the six ways shifts the points. These are the patterns of the last slide.',
      'The program reads it backwards: which movement makes the error smaller? A small step, then the next picture.',
    ],
    `THE CALCULATION (3 min)
THE FORMULA: v is the speed of the camera (six numbers), s the points now (eight numbers), s* the points in the stored picture. In the formula they are pixels, counted from the middle and divided by the focal length (B2.G21). L with the plus sign is the pseudo-inverse: the best answer when there are more equations than unknowns.

λ says how strongly the program corrects: 4 per second means that the error would shrink with the speed "four times its own size per second".

THE JACOBIAN of lecture A2 did the same for the joints: a matrix that translates small movements. Here the chain is: pixels, movement of the camera, movement of the joints.

Do not explain the matrix in detail here. B2.G21 writes down its two rows for one point.

QUESTION: "Why a small step and not the whole way at once?" The matrix is right only near the present place, and the camera may be crooked.`,
  );
  box(s, 'Picture now', 'numbers s', 5.7, 1.4, 2.2, 1.05, X.S, { fs: 18, fs2: 15 });
  box(s, 'Goal picture', 'numbers s*', 5.7, 2.75, 2.2, 1.05, X.G, { fs: 18, fs2: 15 });
  box(s, 'Error', 's − s*', 8.45, 2.08, 1.85, 1.05, X.P, { fs: 18, fs2: 15 });
  box(s, 'Movement', 'six speeds v', 10.88, 2.08, 1.85, 1.05, X.A, { fs: 18, fs2: 15 });
  D.line(s, 7.92, 1.93, 8.4, 2.4, { arrow: true, w: 2.5 });
  D.line(s, 7.92, 3.27, 8.4, 2.82, { arrow: true, w: 2.5 });
  D.line(s, 10.32, 2.6, 10.83, 2.6, { arrow: true, w: 2.5 });
  D.txt(s, '−λ L⁺', { x: 10.08, y: 2.1, w: 0.95, h: 0.4, fontSize: 16, bold: true, align: 'center', color: X.T });
  formula(s, Q + 'vs', ['[[a|v]]: movement of the camera', '[[s|s − s*]]: error in the picture', '[[t|λ]]: how strongly to correct', 'L⁺: the patterns, read backwards'], 5.7, 4.2, 7.03, 1.6, { fs: 25, split: 3.7, size: 15.5 });
  src(s, D.cite('chaumette2006'), 5.7, 5.95, 7);
  D.deeper(s, 'B2.G21', 'Visual servoing, equations');

  s = D.slide(
    'Title only',
    'Pixels or metres?',
    null,
    `TWO SCHOOLS (3 min)
POSITION-BASED: calculate where the object is in metres (for example with a printed mark or a network that estimates the pose), then move the hand there, and repeat. Easy to understand, easy to combine with the planner of part 1. An error between camera and hand remains.

IMAGE-BASED: stay in pixels. The goal is a picture. A small error of the camera hardly matters, but the way through space can be a detour.

"A CROOKED CAMERA": the statement is for a camera on the hand and a goal picture that was taken with the same camera.

ASK: "Which of the two does a person use for threading a needle?" Pixels. You do not know the distance from your eye to the needle in centimetres. You see the thread beside the hole and move it until it is not beside the hole.

THE LAST STEP, from a speed of the hand to speeds of the joints: MoveIt Servo does this for real arms (part 1, B2.G8).`,
  );
  D.table(
    s,
    [
      ['', 'In metres (position-based)', 'In pixels (image-based)'],
      ['**The goal is**', 'A pose: 10 cm above the cup', 'A picture: so should the cup look'],
      ['**The program calculates**', 'Where the object is in space', 'How the points have to move'],
      ['**A crooked camera**', 'Leaves an error at the end', 'The error disappears'],
      ['**The way through space**', 'Straight, easy to predict', 'Can be a detour'],
      ['**Good for**', 'Work with a planner and obstacles', 'The last ten centimetres'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.1, 4.4, 4.63], fs: 18, rowH: [0.52, 0.76, 0.76, 0.76, 0.76, 0.76] },
  );
  key(s, 'Threading a needle works in pixels: you do not know its distance in centimetres, you see that the thread is beside the hole.', 0.6, 5.85, 12.13, 0.85, 17.5);

  s = D.slide(
    'Title only',
    'Where does the camera sit?',
    null,
    `TWO PLACES (2 min)
ON THE HAND (in papers: eye-in-hand): the picture becomes better the closer the hand comes. In the last centimetres the object is too close, out of focus, or hidden by the fingers.

ON A STAND (eye-to-hand): sees hand and object together. But the arm often stands in front of the object, and from far away a millimetre is less than a pixel.

CALCULATE: a camera with 1,000 pixels across sees a width of 1 m on the table. One pixel is 1 mm. On the hand, 20 cm above the table, the same camera sees perhaps 20 cm: one pixel is 0.2 mm.

MANY SYSTEMS USE BOTH: the stand for finding, the hand for the last part. The ALOHA system of B2.8 has two cameras on the wrists and two on the frame.

QUESTION: "Where are your own eyes?" On a stand. For the last centimetre you use your fingertips.`,
  );
  for (const [i, r] of [
    ['On the hand', 'The nearer the hand, the better the picture', 'In the last centimetres the fingers hide the object', 'One pixel: about 0.2 mm, seen from 20 cm', X.S, md.MdPanTool],
    ['On a stand', 'Sees hand and object together, and everything around', 'The arm often stands in front of the object', 'One pixel: about 1 mm, seen from 1 m', X.T, md.MdVideocam],
  ].entries()) {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.4, 5.95, 3.95);
    D.dot(s, x + 0.3, 1.67, 0.9, r[4], '');
    await D.icon(s, r[5], x + 0.48, 1.85, 0.54, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.45, y: 1.67, w: 4.2, h: 0.9, fontSize: 25, bold: true, valign: 'middle' });
    D.txt(s, ['**+**  ' + r[1], '**−**  ' + r[2]], { x: x + 0.3, y: 2.85, w: 5.35, h: 1.55, fontSize: 18.5, paraSpaceAfter: 9 });
    D.txt(s, r[3], { x: x + 0.3, y: 4.6, w: 5.35, h: 0.5, fontSize: 18, bold: true, color: r[4], valign: 'middle' });
  }
  D.txt(s, 'Many robots use both: the camera on the stand to **find** the object, the camera on the hand for the **last part** of the way.', { x: 0.6, y: 5.6, w: 12.1, h: 0.6, fontSize: 18.5 });
  src(s, 'Pixels: own example, 1,000 pixels across a picture that is as wide as the distance', 0.6, 6.45, 12);

  s = D.slide(
    'Text left',
    'The camera is late, so be gentle',
    [
      'A picture has to be taken, sent and understood. Together this easily takes a tenth of a second.',
      'So a camera loop has the same problem as the hammer and the person: **too strong and too late**.',
      'Correct with 1 per second: calm, but slow. With 4: quick. With 12: the hand swings around the goal.',
      'To become faster, first make the **picture** faster: a smaller picture or a smaller network.',
    ],
    `STRENGTH AND DELAY (3 min)
THE CHART: the error with a delay of 0.12 s. 1 per second: within 5% after 2.6 s. 4 per second: after 0.3 s, it passes the goal by 3%. 12 per second: swings, and needs 6.2 s.

"4 per second" means: an error of 1 cm gives a speed of 4 cm/s.

THE LIMIT OF THIS LOOP, with continuous pictures and an ideal arm: 13 per second (1.57 / 0.12). With 30 pictures per second that are three pictures late, the calculation gives 13.4 per second. An arm that needs time to follow has a lower limit (B2.G16).

WHERE DO 120 ms COME FROM? An example: exposure 10, transfer 15, network 50, waiting 15, arm 30. Measure your own: film a running stopwatch together with the picture on the screen (A3.6).

PREDICTION: the program knows which commands it has sent in the last 0.12 s, so it can calculate where the hand is now. This allows a stronger correction.`,
  );
  lines(s, N.vs.t, [['12 per second', N.vs['12'].e, 'a'], ['1 per second', N.vs['1'].e, 'g'], ['4 per second', N.vs['4'].e, 's']], 5.7, 1.35, 7.03, 4.85, {
    title: 'Remaining error (%), picture 0.12 s late',
    xt: 'Time (s)',
    xu: 0.5,
    xf: '0.0',
    x1: 3,
    lo: -100,
    hi: 100,
    unit: 50,
    alt: 'Line chart: with 1 per second the error becomes small slowly, with 4 it is gone after 0.3 seconds, with 12 it swings between minus 95 and plus 100 per cent',
  });
  src(s, 'Own calculation, arm without its own delay', 5.7, 6.3, 7);
  D.deeper(s, 'B2.G16', 'The limit of a late loop');

  s = D.slide(
    'Title only',
    'When looking is not enough',
    null,
    `FAILURES (2 min)
1 THE POINTS LEAVE THE PICTURE: with three of four points the loop can often go on, but several places of the camera can have the same picture, and near some places the calculation becomes unreliable. With two points it is not enough. Good programs notice the loss, slow down and look for the point again.
2 NOTHING TO HOLD ON TO: a white plate, a glass, a shiny tap. Networks have moved this limit: they can recognise the handle of a new cup without a printed mark. They have not removed it.
3 THE WAY IS A DETOUR: next slide.
4 THE LAST CENTIMETRE: the fingers hide the object. Now the camera has to hand over to the sense of touch.

DEMONSTRATION: hold your phone camera close to a white wall and move it. Can you see from the picture how far you moved?`,
  );
  [
    ['The points leave the picture', 'The camera turns, and a point is gone. With three points, several places can fit the same picture.', 'Stop and search', X.A],
    ['Nothing to hold on to', 'A white plate, a glass, a shiny tap: no point that can be found again.', 'Marks, other light, a network', X.P],
    ['A long detour', 'The points take a straight way in the picture, the camera does not.', 'Next slide', X.T],
    ['The last centimetre', 'The fingers hide the object.', 'Change to touch', X.S],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.28;
    D.card(s, 0.6, y, 12.13, 1.12);
    D.dot(s, 0.85, y + 0.24, 0.64, r[3], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: 1.8, y, w: 3.4, h: 1.12, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 5.3, y, w: 4.4, h: 1.12, fontSize: 17, valign: 'middle' });
    D.txt(s, r[2], { x: 9.95, y, w: 2.6, h: 1.12, fontSize: 17, bold: true, valign: 'middle' });
  });

  s = D.slide(
    'Text left',
    'The camera that flies away',
    [
      'The camera is already at the right place. It is only **turned**, by 150°. Turning back would be enough.',
      'But the program wants every point to go straight to its cross. For that, the points first have to come closer together.',
      'Points come together when the camera moves **away**. So it flies from 50 cm to almost 2 m, turns, and comes back.',
      'What helps: calculate the turn separately, or plan a few pictures in between.',
    ],
    `THE DETOUR (3 min)
A small classic of the field. François Chaumette described it in 1998. In English papers: camera retreat.

THE SIMULATION: start and goal 50 cm above the plate, turned by 150 degrees. Largest distance 1.94 m. With 90 degrees: 0.71 m. With 165 degrees: about 3.9 m. The formula is in B2.G21: 50 cm divided by the cosine of half the angle.

AT EXACTLY 180 DEGREES all straight ways go through the middle of the picture. All four points would have to meet there, and that happens only for a camera infinitely far away. In our calculation it flies up and up and does not turn.

A REAL ARM would reach the end of its workspace long before.

DEMONSTRATION: turn your phone camera upside down and try to follow a pen on the table with it.`,
  );
  await fig(s, G + P + 'topic7_retreat.gif', 'Animation: a camera that is turned by 150 degrees flies from 50 cm up to 1.94 m above the plate while the points move on straight lines, and then returns to 50 cm', {
    key: 'Largest distance: **71 cm** for a turn of 90°, **1.94 m** for 150°.',
    src: 'Own simulation. Described by ' + H.cites('chaumette1998', 'corke2001'),
  });
  D.deeper(s, 'B2.G21', 'Visual servoing, equations');

  s = D.slide(
    'Text left',
    'First look, then feel',
    [
      'Press a button with a finger. From far away the camera leads: fast, and without contact.',
      'Shortly before the button, the hand hides it. Now the hand goes on slowly, in the direction that it has.',
      'At the first contact the **force** takes over: press until 5 N are felt, then stop.',
      'Camera for the way, force for the last centimetre: this joins the two halves of today.',
    ],
    `THE HANDOVER (2 min)
THE ANIMATION is a schematic drawing with simple rules: camera until 3 cm above the button, then straight down with 2 cm per second, then the force rises to 5 N. The hit at the first touch is not calculated.

WHY SLOWLY? "The first touch is a hit": with 2 cm per second and 5 kg on a hard surface the peak is about 10 N.

A STATE MACHINE (B2.4 in part 1): three states, and a condition for every change. "Distance below 3 cm", "force above 1 N", "force 5 N reached". And always the question: what if the condition never comes true? No contact after 5 cm: stop.

QUESTION: "Which sense leads when you put a key into a lock?" First the eyes, then the fingers.

Lecture B3 goes on from here: searching with touch when the first contact is beside the hole.`,
  );
  await fig(s, G + P + 'topic7_handover.gif', 'Animation in three parts: the camera leads the hand above a button, the hand hides the button and moves slowly down, then the force leads and the hand presses with 5 newtons', {
    key: 'Three states: look, approach slowly, press.',
    src: 'Schematic animation with simple rules, no simulated contact',
  });

  s = D.slide(
    'Title only',
    'From four points to a neural network',
    null,
    `THEN AND NOW (2 min)
The loop stays the same: picture, error, movement, picture. What changes is the answer to the question "what is compared?"

1 PRINTED MARKS: square codes such as AprilTag. Found reliably and precisely. Somebody has to put them there.
2 CORNERS AND PATTERNS that can be found again (SIFT, ORB). Works on a cereal box, not on a white cup.
3 FEATURES FROM A LARGE NETWORK: every part of the picture gets a description. "Handle of a cup" looks similar on two different cups. An example with a vision transformer (ViT-VS, 2025): six objects that the robot had not seen before, of three kinds (toy cars, shoes, mugs), five attempts with each. 27 of the 30 attempts succeeded.
4 THE WHOLE POLICY: picture in, movement out. No person chooses any more what is compared. But it is a loop as well.

WHY IS THIS VIEW USEFUL? What you learned today stays true: a late picture and a strong correction make the hand swing, and the last centimetre is hidden. If a learned policy swings around the goal, look at the delay before you collect more data.

QUESTION: "Which row do you choose for a robot that charges electric cars?" 1 or 2, or a trained detector: the socket is always the same.`,
  );
  D.table(
    s,
    [
      ['What is compared', 'Example', 'Strong', 'Weak'],
      ['**Printed marks**', 'AprilTag', 'Reliable, precise', 'Somebody has to put them there'],
      ['**Corners and patterns**', 'SIFT, ORB', 'Boxes, books, buildings', 'White, shiny or glass things'],
      ['**Features of a network**', '“the handle” of a new cup', 'Works with new objects', 'Slower, sometimes wrong'],
      ['**The network decides**', 'picture in, movement out', 'Nobody chooses features', 'Many examples, hard to check'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 3.0, 2.85, 3.08], fs: 17.5, rowH: [0.52, 0.76, 0.76, 0.76, 0.76] },
  );
  {
    const y = 5.25;
    [['Picture', X.S], ['What is wrong?', X.T], ['Small movement', X.A]].forEach((r, i) => {
      box(s, r[0], '', 0.6 + i * 2.75, y, 2.35, 0.75, r[1], { fs: 17 });
      if (i < 2) D.line(s, 2.97 + i * 2.75, y + 0.37, 3.33 + i * 2.75, y + 0.37, { arrow: true, w: 2.5 });
    });
    D.line(s, 7.27, y + 0.77, 7.27, y + 1.05, { w: 2.5 });
    D.line(s, 7.27, y + 1.05, 1.77, y + 1.05, { w: 2.5 });
    D.line(s, 1.77, y + 1.05, 1.77, y + 0.79, { arrow: true, w: 2.5 });
  }
  D.txt(s, 'The loop is the same in all four rows. So a learned program with a late camera can swing, too.', { x: 8.75, y: 5.2, w: 3.98, h: 1.15, fontSize: 17.5, valign: 'middle' });
  src(s, H.cites('olson2011', 'lowe2004', 'rublee2011', 'scherl2025'), 0.6, 6.6, 12);

  // ════════════════════════════════════════════════ B2.8
  D.section('B2.8 Two arms and many fingers', 'B2.8');
  s = opener(
    'B2.8',
    'Why have two hands?',
    ['Try to open a bottle with one hand, or to tie your shoes. Most things around us were made for two hands with ten fingers.'],
    'About 40 minutes',
    `OPENER (1 min)
The hand picks up a small ball with thumb and index finger, puts it away, and moves its fingers one after the other. 24 joints move.

DEMONSTRATION: everybody keeps one hand behind the back for one minute and tries to take the cap off a pen, tear a page out of a notebook, open a water bottle. Then talk about what replaced the other hand: the table, the knees, the teeth.

A robot with one arm does the same: it needs a clamp, a tray, a holder. In a factory somebody builds the holder. At home nobody does.

The numbers about today's robots near the end were checked in December 2026. They will change quickly.`,
  );
  D.img(s, G + P + 'slide29_topic8_opener.gif', 7.0, 1.4, 6.1, 6.1, 'Animation: a robot hand with 24 joints pinches a small ball and moves its fingers one after the other');

  s = D.slide(
    'Title only',
    'Three ways to use two arms',
    null,
    `THREE KINDS (3 min)
Let the class sort their own examples. Buttering bread: hold and work. Playing the piano: side by side, but with a common clock. Carrying a sofa with a friend: both hold.

SIDE BY SIDE: two robots that share a space. The only connection is: do not hit each other. For the planner of part 1 it is one robot with 12 or 14 joints. Or simpler: a traffic light. Only one arm may be in the shared space.

HOLD AND WORK: one arm is a clever clamp. What counts is where the two hands are relative to each other, not where they are in the room. So both arms can move together to a comfortable place.

BOTH HOLD: arms and object form a closed chain. Now every small error becomes a force inside the object. Next slide.

QUESTION: "Which of the three is the easiest to program?" Side by side, because the arms need to know little about each other.

An overview of the field: Christian Smith and others, 2012.`,
  );
  for (const [i, r] of [
    ['Side by side', 'Two jobs at the same time. The rule: do not hit each other.', ['Two arms at one belt', 'Pack two boxes'], 'Know each other: a little', X.S, md.MdCallSplit],
    ['Hold and work', 'One arm holds, the other one works. What counts is the distance between the hands.', ['Open a bottle', 'Cut bread, sew, solder'], 'Know each other: well', X.A, md.MdBuild],
    ['Both hold it', 'The object connects the arms. Every error becomes a force.', ['Carry a large box', 'Pull a sheet tight'], 'Know each other: all the time', X.T, md.MdInventory2],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.4, 3.89, 4.6);
    D.dot(s, x + 0.25, 1.65, 0.84, r[4], '');
    await D.icon(s, r[5], x + 0.38, 1.78, 0.58, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.28, y: 1.65, w: 2.5, h: 0.84, fontSize: 22, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.75, w: 3.45, h: 1.25, fontSize: 17.5 });
    D.txt(s, r[2].map((q) => '- ' + q), { x: x + 0.25, y: 4.05, w: 3.45, h: 0.95, fontSize: 17, paraSpaceAfter: 6 });
    D.txt(s, r[3], { x: x + 0.25, y: 5.3, w: 3.45, h: 0.45, fontSize: 16.5, bold: true, color: r[4], valign: 'middle' });
  }
  src(s, 'Overview of robots with two arms: ' + D.cite('smith2012dual'), 0.6, 6.25, 12);

  s = D.slide(
    'Text left',
    'Two arms, one box, one millimetre',
    [
      'Two arms carry a box. Each one follows its own plan. The plans are good: they differ by one millimetre at most.',
      'If both arms are stiff, this millimetre has no place to go. The arms squeeze the box with **100 N**.',
      'Nobody ordered this force. The box does not even move because of it: the two forces cancel each other **inside** the box.',
      'If one of the two arms is soft, the same millimetre costs 1 N.',
    ],
    `INTERNAL FORCE (3 min)
CALCULATE TOGETHER: two springs of 200 N/mm in a row are half as stiff as one: 100 N/mm. One millimetre: 100 N. If one arm has only 1 N/mm, the pair has about 1 N/mm: one newton. The softer one decides.

It is the example of the start again (arm and wall, two springs in a row), but now the "wall" is the other arm.

THE VALUES are examples: 200 N/mm = 200,000 N/m for an arm under position control, 1 N/mm = 1,000 N/m for a virtual spring.

THE ANIMATION: both arms follow the box with inverse kinematics, the force comes from the formula.

DEMONSTRATION: two students carry a book between their flat hands, each with one hand, around the table. Nobody speaks. It works. "How do you know what the other one does?" Through the force in the book.
Then: "Now hold your arms as stiff as possible." The book bends or falls.

The arms in the picture are the pair of the ALOHA system for research.`,
  );
  await D.fit(s, G + P + 'slide31_topic8_two.gif', 5.7, 1.35, 7.03, 3.55, 'Animation: two arms carry a yellow box, bars show the squeezing force: up to 100 newtons if both arms are stiff, up to 1 newton if one is soft');
  formula(s, Q + 'sq', null, 5.7, 5.1, 7.03, 1.2, { fs: 21 });
  src(s, 'Own calculation, stiffness values are examples. Arms: ' + D.cite('menagerie'), 5.7, 6.45, 7);

  s = D.slide(
    'Text left',
    'One arm leads, the other one is soft',
    [
      'The usual recipe: one arm follows the plan, the other one holds the box with a soft spring.',
      'But zero squeeze is not the goal. Two flat hands need **friction** to carry a box, and for friction they have to press.',
      'So look at the directions again. All that moves the box: position. The squeeze between the hands: force, for example 20 N.',
      'This is hybrid control for two arms.',
    ],
    `ONE LEADS (2 min)
THE PICTURE: orange arrows are forces of the hands on the box, grey is the weight. Right: both press with 20 N, nothing is left over, the box stays. Left: 21.5 N against 18.5 N, 3 N are left over. They accelerate the box of 1.5 kg with 2 m/s². Flat hands can only push, so the box is squeezed all the time.

HOW MUCH SQUEEZE? The box weighs 1.5 × 9.81 = 14.7 N. Each hand has to hold half of it by friction: 7.36 N. With a coefficient of friction of 0.5, each hand has to press with at least 7.36 / 0.5 = 14.7 N. We take 20 N, so that a small disturbance does not drop the box.

TOO LITTLE squeeze: the box slides down. TOO MUCH: the box is crushed. In between there is room, and a soft spring stays in it.

BOTH SOFT is possible as well. Then a program adds the wanted squeeze on top. The calculation for this is in B2.G22: from the forces of both hands it separates the part that moves the box from the part that squeezes it.

ASK: "Which of the two arms should lead?" The one that knows the way better, or the stronger one.

Friction in detail: lecture B3.`,
  );
  await fig(s, A + P + 'topic8_internal.png', 'Two drawings of a box between two flat hands. Left: the left hand pushes with 21.5 newtons, the right one with 18.5, so 3 newtons move the box to the right. Right: both push with 20 newtons, the sum is zero, the box is squeezed and stays. In both, friction of 7.4 newtons at each hand carries the weight of 14.7 newtons', {
    key: 'The difference of the two pushes moves the box, the rest squeezes it. Below 15 N per hand this box of 1.5 kg would slide down.',
    src: 'Own example: flat hands, coefficient of friction 0.5',
  });
  D.deeper(s, 'B2.G22', 'The force inside the box');

  s = D.slide(
    'Title only',
    'The same hand, four ways to hold',
    null,
    `GRASPS (2 min)
Let everybody do the four grasps with an own object: bottle, pen, key, bag.

POWER: the object lies in the palm, all fingers close around it. Many contacts, much force, no movement inside the hand.
PINCH: only the tips of thumb and index finger. Precise, weak.
TRIPOD: thumb, index and middle finger. Precise, and the object can be turned.
HOOK: the fingers are hooks, the thumb is not needed.

HOW MANY MORE? The GRASP taxonomy (Feix and others, 2016) lists 33 types of human grasps.

WHY FIVE FINGERS THEN? A two-finger gripper can pinch, and with long fingers it can do something like a power grasp. For many jobs in a factory this is enough. A hand has two advantages: it can use tools that were made for people, and it can move an object inside the hand.

THE PICTURES: model of the Shadow Hand, joint angles set by hand, objects placed by calculation. They show the shape of the grasp, not a simulated force.

How a robot finds the place to grip: lectures A3 and D1.`,
  );
  [
    ['Power', 'all fingers and the palm', 'Hammer, bottle, handle', X.A],
    ['Pinch', 'two fingertips', 'Needle, coin, berry', X.S],
    ['Tripod', 'thumb and two fingers', 'Pen, screw, dice', X.T],
    ['Hook', 'four fingers, no thumb', 'Bag, bucket, drawer', X.G],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 1.35, 2.86, 4.95);
    D.img(s, A + D.fullName(`b2_g${i + 1}.png`), x + 0.1, 1.42, 2.66, 3.286, 'Robot hand, ' + r[0].toLowerCase() + ' grasp: ' + r[1]);
    D.txt(s, r[0], { x: x + 0.22, y: 4.75, w: 2.5, h: 0.45, fontSize: 22, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.22, y: 5.2, w: 2.5, h: 0.4, fontSize: 17 });
    D.txt(s, r[2], { x: x + 0.22, y: 5.65, w: 2.5, h: 0.45, fontSize: 15.5, color: X.G });
  });
  src(s, '33 types of human grasps: ' + D.cite('feix2016') + '. Hand: Shadow Hand, ' + D.cite('menagerie'), 0.6, 6.45, 12);

  s = D.slide(
    'Text left',
    'More joints, more trouble',
    [
      'A simple gripper has one motor: open, close. The hand in our pictures has **24 joints** and 20 motors. All of them must fit into a hand or a forearm.',
      'More joints mean more motors, more cables, more heat, and more things that can break.',
      'They also mean more numbers for the program. The joint map of part 1 now has 24 axes.',
      'Many robots choose the middle: three fingers, or five fingers with only six motors.',
    ],
    `HANDS (3 min)
NUMBERS: Shadow Hand 24 joints, 20 of them driven, 20 motors: in the four fingers the last two joints are coupled. LEAP Hand: 16 joints, 16 motors.

COUPLED FINGERS: "five fingers with six motors" often means one motor per finger that bends all its joints together with a cable or a linkage, and two for the thumb. Such a finger wraps itself around an object: when the first link touches, the others go on. The mechanics does the work of a program. The technical word is under-actuated: fewer motors than joints. A4.7 and A4.G19 calculate such a finger. Books and hands about it: Birglen and others (2008), Dollar and Howe (2010), Odhner and others (2014).

QUESTION: "Where would you put 20 motors?" In the forearm, with cables like tendons (Shadow Hand, and your own arm), or into the fingers (LEAP Hand). Then the fingers become thick.

WEIGHT: the Shadow Hand weighs 4.3 kg, with the forearm. The Franka arm carries 3 kg.`,
  );
  bar(s, ['Two-finger gripper', 'LEAP Hand', 'Shadow Hand'], [['Joints', [1, 16, 24], 't'], ['Motors', [1, 16, 20], 'p']], 5.7, 1.35, 7.03, 4.7, {
    title: 'Joints and motors',
    cf: 17,
    df: 17,
    hi: 28,
    gap: 45,
    alt: 'Bar chart: gripper 1 joint and 1 motor, LEAP Hand 16 and 16, Shadow Hand 24 and 20',
  });
  src(s, H.cites('shadow_hand', 'shaw2023') + '. The two fingers of the gripper move together: counted as one joint', 5.7, 6.2, 7);

  s = D.slide(
    'Text left',
    'What did a hand cost in 2023?',
    [
      'In 2023 a university group built a hand with 16 joints. The parts cost about **$2,000**, and the plans are free.',
      'In the same paper the authors give prices for two hands that one can buy: $16,000 and $100,000.',
      'Read such numbers with care: the parts of one hand, the shop price of another, given by the makers of the cheapest one, three years ago.',
      'What you do not see in a price: how long does it work before it breaks?',
    ],
    `PRICES (2 min)
SOURCE: Kenneth Shaw, Ananye Agarwal, Deepak Pathak, LEAP Hand, 2023. LEAP Hand $2,000 (parts), Allegro Hand $16,000, Shadow Hand $100,000. We have not checked today's prices. Ask the makers.

WHY IT MATTERS FOR AI: a hand that costs as much as a laptop can be bought by many groups. Then many people can compare their programs on the same hardware.

WHAT BREAKS: cables, small motors, the skin. If a class has the time, let them list the parts of a human hand that repair themselves.

FOR INDUSTRIAL ENGINEERS: the price of the hand is a small part of the cost. Count spare parts, stops and the time of the person who repairs it (OEE, part 1, B2.6).`,
  );
  bar(s, ['LEAP Hand (parts)', 'Allegro Hand', 'Shadow Hand'], [['Price', [2000, 16000, 100000], 'p']], 5.7, 1.35, 7.03, 4.7, {
    title: 'US dollars, as given by the authors in 2023',
    fmt: '#,##0',
    cf: 17,
    df: 18,
    hi: 130000,
    gap: 60,
    alt: 'Bar chart: LEAP Hand 2,000 dollars for the parts, Allegro Hand 16,000, Shadow Hand 100,000',
  });
  src(s, D.cite('shaw2023'), 5.7, 6.2, 7);

  s = D.slide(
    'Text left',
    'Two knobs for 24 joints',
    [
      'When you take a glass, you do not think about each joint. The fingers move **together**, in a few basic patterns.',
      'A well-known study measured 15 joint angles while people formed grips for many familiar objects. Two patterns explained more than 80% of the differences.',
      'The animation shows the idea with two knobs, “close” and “pinch”. Each knob moves many joints.',
      'So a program can search with two or five numbers instead of 24. The details come later.',
    ],
    `SYNERGIES (3 min)
STUDY: Marco Santello, Martha Flanders, John Soechting, Postural hand synergies for tool use, 1998. People shaped the hand as if they used the object. The method is principal component analysis. The first two components gave more than 80% of the variance. The authors also found that the small rest carries information about the object. It is more than noise.

FOR COMPUTER ENGINEERS: the "patterns" are eigenvectors. B2.G23 does the calculation with our own hand model.

THE TWO KNOBS of the animation were chosen by us to show the idea. They are not the components of the study.

DEMONSTRATION: bend only your ring finger. The neighbours come along.

WHERE IT IS USEFUL: hands with few motors, a prosthesis with only two signals from the muscles, a network that gives five numbers instead of 24.

WHERE IT ENDS: turning a coin between the fingers needs exactly the movements that are missing in the first two patterns.`,
  );
  await D.fit(s, G + P + 'slide34_topic8_syn.gif', 5.7, 1.35, 7.03, 3.55, 'Animation: two sliders called close and pinch move all 24 joints of a robot hand together');
  big(s, 5.7, 5.05, 3.43, '24 → 2', 'numbers that the program chooses', X.T, 1.3);
  big(s, 9.3, 5.05, 3.43, '> 80%', 'of the differences, in the study', X.S, 1.3);
  src(s, 'Study: ' + D.cite('santello1998') + '. The two knobs are our own', 5.7, 6.5, 7);
  D.deeper(s, 'B2.G23', 'Patterns of the hand');

  s = D.slide(
    'Text left',
    'Rolling a stick between two fingers',
    [
      'Take a pen and turn it between thumb and index finger, without the other hand and without the table.',
      'The fingers move in opposite directions and **roll** the stick. With each stroke of 40 mm the stick turns by 229°. The animation shows two strokes.',
      'Then both fingers are at their ends. To go on, somebody has to hold the stick while they go back.',
      'So you need a **third** finger.',
    ],
    `ROLLING (2 min)
CALCULATE: the stick has a radius of 10 mm. The finger moves by 40 mm relative to the middle of the stick, from −20 to +20. Rolling without sliding: angle = way / radius = 4 rad = 229 degrees.

DEMONSTRATION: a pencil for everybody. Roll it between thumb and index finger: how far does it turn? Then turn it once around and watch which finger takes over, and when. Few people can explain it, although they can do it.

THE WORDS: in-hand manipulation (moving an object inside the hand), rolling, sliding, finger gaiting (the fingers "walk" around the object, as in gait).

A TWO-FINGER GRIPPER helps itself in another way: it puts the object down, turns the hand and grips again.`,
  );
  await D.fit(s, G + P + 'slide35_topic8_roll.gif', 5.7, 1.35, 7.03, 3.55, 'Animation: two fingers move in opposite directions and roll a stick by 229 degrees, a third finger holds it while they go back, and a second stroke brings it to 458 degrees');
  formula(s, Q + 'roll', null, 5.7, 5.1, 7.03, 1.2, { fs: 21 });
  src(s, 'Own calculation: rolling without sliding', 5.7, 6.45, 7);

  s = D.slide(
    'Text left',
    'Why is changing fingers hard?',
    [
      'While a pen turns, fingers touch it and leave it all the time. With four fingers, each of which touches or does not touch, there are 2⁴ = **16** cases at every moment.',
      'The planner of part 1 knew only one case: touch nothing.',
      'In 2019 a robot hand turned the sides of a Rubik’s cube. A network had learned it in simulation.',
      'Of ten attempts, six reached 15 turns, and two reached 26. A hard cube can need that many.',
    ],
    `CHANGING CONTACTS (3 min)
SIXTEEN is the smallest number: with "sticks", "rolls" and "slides" for each finger there are more.

THE EXAMPLE: OpenAI, Solving Rubik's Cube with a Robot Hand, 2019. Shadow Hand, ten trials with the best policy. Half of a difficult scramble (15 turns of a side) worked in 60% of the trials, the whole one (26 turns) in 20%. The network was trained only in simulation, with physics that was changed at random. The order of the turns came from a normal solver. The network did only the movement of the fingers. The year before, the same group turned a block with letters in the hand.

THE METHOD, reinforcement learning in simulation, is a topic of lecture D2.

THE MISSING SENSE: touch. Without it the robot must guess when a finger has lost its contact (A3.7).

HOW a planner deals with changing contacts, and how pushing, sliding and rolling are calculated: lecture B3.`,
  );
  {
    // sixteen contact cases as a table of dots
    D.card(s, 5.7, 1.35, 7.03, 3.55);
    D.txt(s, 'Four fingers, 16 cases (dark: the finger touches)', { x: 5.95, y: 1.45, w: 6.5, h: 0.45, fontSize: 16, bold: true, valign: 'middle' });
    for (let k = 0; k < 16; k++) {
      const cx = 5.98 + (k % 4) * 1.68,
        cy = 2.05 + Math.floor(k / 4) * 0.69;
      for (let f = 0; f < 4; f++) {
        const on = (k >> (3 - f)) & 1;
        s.addShape(pres.shapes.OVAL, { x: cx + f * 0.35, y: cy + 0.12, w: 0.28, h: 0.28, fill: { color: on ? X.T : 'FFFFFF' }, line: { color: on ? X.T : 'B8BEC6', width: 1.25 }, objectName: `Case ${k + 1}, finger ${f + 1}: ${on ? 'touches' : 'free'}` });
      }
    }
  }
  big(s, 5.7, 5.05, 3.43, '6 of 10', 'reached 15 turns', X.S, 1.3);
  big(s, 9.3, 5.05, 3.43, '2 of 10', 'reached all 26 turns', X.A, 1.3);
  src(s, 'Shadow Hand, real robot, ten trials: ' + D.cite('openai2019'), 5.7, 6.5, 7);

  s = D.slide(
    'Text left',
    'How good are they? In simulation',
    [
      'A test of September 2026: **26 tasks** with two arms, 12 different hands, learned programs, everything in simulation.',
      'In scenes that they know, the best program succeeds in about half of the attempts.',
      'Then the testers change background, light, camera, places and the height of the table. The best one falls from **48.5% to 19.8%**.',
      'A result from a known scene tells you little about a new one.',
    ],
    `SIMULATION (3 min)
SOURCE: Bench2Dex, a paper on arXiv, 14 September 2026. 26 tasks with two arms, 12 hands, about 1,300 demonstrations by teleoperation, 50 test runs for each task and condition. "Known scene" is the matched condition of the paper, "changed scene" has all disturbances together. The numbers are averages over the tasks.

THE FOUR PROGRAMS
GR00T N1.5 (NVIDIA) and π0.5 (Physical Intelligence): large networks, trained before with much other data and then with these demonstrations.
ACT (from the ALOHA project, 2023) and Diffusion Policy: smaller, trained only with these demonstrations.
They come back in lectures D2 and D3.

ASK: "Which one loses least?" π0.5: from 27 to 20, a loss of about a quarter. The others lose more than half. Be careful with a conclusion from one test.

These are hard tasks with many fingers. Simple tasks with a gripper go better.`,
  );
  bar(s, ['GR00T N1.5', 'ACT', 'π0.5', 'Diffusion Policy'], [['Known scene', [48.5, 29.5, 27.3, 12.9], 's'], ['Changed scene', [19.8, 13.0, 19.7, 3.8], 'a']], 5.7, 1.35, 7.03, 4.95, {
    title: 'Successful attempts (%), simulation',
    cf: 16,
    df: 16,
    fmt: '0.0',
    hi: 58,
    gap: 45,
    alt: 'Bar chart: GR00T N1.5 48.5 per cent in the known scene and 19.8 in the changed scene, ACT 29.5 and 13.0, pi 0.5 27.3 and 19.7, Diffusion Policy 12.9 and 3.8',
  });
  src(s, 'Bench2Dex, 50 attempts per task and scene: ' + D.cite('yang2026'), 5.7, 6.45, 7);

  s = D.slide(
    'Text left',
    'How good are they? On a real table',
    [
      'Real arms, five of six jobs of one paper, 50 demonstrations for most jobs, 25 attempts for each. The same method, trained again for each job.',
      'Putting a battery into a remote control: 96%. Threading a thin velcro strip: 20%.',
      'A second test, 2026: two Franka arms, four jobs that need both arms, 15 attempts per job. The best of three programs trained with real examples reached **15%**.',
      'So “how good is the robot?” has no answer without the **job** and the **conditions**.',
    ],
    `REAL ROBOTS (3 min)
FIRST SOURCE: ALOHA with ACT, 2023. Two real arms with simple grippers. 50 demonstrations per task (100 for the velcro), 25 attempts. Open cup 84%, thread velcro 20%, prepare tape 64%, put on a shoe 92%, slot a battery 96%. The sixth job, opening a zip bag, had 88%. For each job a network of its own was trained. The programs were tested in the scene in which they were trained.

SECOND SOURCE: DuoBench, version of November 2026. Two Franka FR3, four tasks, 50 demonstrations per task, 15 attempts per task, so 60 for each program. Trained on real data: π0.5 15%, X-VLA 5%, ACT 3%. The best value for a single task was 53% (handing over a cube, with simulated and real training data).

WHY SO DIFFERENT? Other tasks, other robots, other rules for "success". You cannot compare the two tests with each other.

ONE MORE of December 2026, RoboShadow: nine tasks with five layouts each on a real table with two arms. Large language models that see pictures and write commands succeeded in 5 to 21 of the 45 layouts, π0.5 in 4. On the real table the language models had no time limit, because they answer slowly. (Models of OpenAI and Anthropic took part. Programs of these companies helped to make this course, so check this one yourself.)`,
  );
  bar(s, ['Slot a battery', 'Put on a shoe', 'Open a cup', 'Prepare tape', 'Thread velcro'], [['Success', [96, 92, 84, 64, 20], 's']], 5.7, 1.35, 7.03, 4.3, {
    title: 'Successful attempts (%), real robot, known scene',
    cf: 16.5,
    df: 17,
    hi: 112,
    gap: 45,
    alt: 'Bar chart: slot a battery 96 per cent, put on a shoe 92, open a cup 84, prepare tape 64, thread velcro 20',
  });
  src(s, 'Chart: ALOHA with ACT, 25 attempts per job, ' + D.cite('zhao2023'), 5.7, 5.8, 7);
  src(s, 'Second test: DuoBench, ' + D.cite('julg2026'), 5.7, 6.12, 7);

  s = D.slide(
    'Text left',
    'How good are they? In a factory',
    [
      'In April 2026 Siemens reported a two-week test in its factory in Erlangen, Germany. A robot with two arms on wheels moved boxes for people.',
      'The company says: 60 boxes per hour, and **more than 90%** of the moves succeeded.',
      'This is a statement of the company. We found no independent check.',
      'If every failure needed a person, one in ten would mean a call every ten minutes.',
    ],
    `FACTORY (3 min)
SOURCE: press release of Siemens, 16 April 2026, about the robot HMND 01 Alpha of the company Humanoid. The test itself was in January 2026. 60 moves of boxes per hour, more than 8 hours, pick and place success above 90%.

THE CALCULATION: 60 boxes per hour are one per minute. If one of ten fails, there is one failure every ten minutes. Whether a failure stops the work, we do not know: perhaps the robot tries again. The press release says "above 90%", so the real distance may be longer. With 99% it would be about one per 100 minutes, with 99.99% one per 167 hours.

WHAT A PRESS RELEASE DOES NOT TELL: what counts as success, who helped the robot and how often, how many attempts there were.

ASK THE CLASS for three questions to the company. Good ones: "How many times did a person help?" "What happened to the other 10%?" "How fast is a person at this station?"

It is a large step all the same: a robot with two arms worked in a real factory for whole shifts.`,
  );
  big(s, 5.7, 1.35, 3.43, '60', 'boxes per hour', X.S, 1.45);
  big(s, 9.3, 1.35, 3.43, '> 90%', 'of the moves succeeded', X.T, 1.45);
  D.card(s, 5.7, 3.0, 7.03, 3.0);
  D.txt(s, 'Ask before you believe a number', { x: 5.95, y: 3.1, w: 6.5, h: 0.5, fontSize: 19, bold: true, valign: 'middle' });
  D.txt(s, ['- **Who** measured, and does this person sell the robot?', '- **How many** attempts?', '- Simulation, laboratory or real work?', '- What **changed** between the attempts?', '- Did a person **help**?'], { x: 5.95, y: 3.65, w: 6.6, h: 2.3, fontSize: 17.5, paraSpaceAfter: 6 });
  src(s, 'Statement of the company: ' + D.cite('siemens2026humanoid'), 5.7, 6.15, 7);

  s = D.slide(
    'Text left',
    'How much does “7 of 10” tell you?',
    [
      'A robot succeeds in 7 of 10 attempts. Is it a 70% robot?',
      'Perhaps. But a robot with 45% can also be lucky ten times, and one with 85% can be unlucky.',
      'The bars show which true values fit the result. After 10 attempts: 40% to 89%. After 100: 60% to 78%. After 1,000: 67% to 73%.',
      'To halve the bar you need **four times** as many attempts.',
    ],
    `ATTEMPTS (3 min)
THE BARS are 95% intervals: if we made many such tests, about 95 of 100 bars would contain the true value. The method (Wilson) is in B2.G25.

DEMONSTRATION: everybody throws a coin ten times and counts heads. Collect the results: 3, 7, 5, 6, 4 ... All coins are equally good. Seven heads of ten do not make a 70% coin.

FOR A FACTORY: to show with 95% certainty that a robot succeeds in 99.99% of all attempts, you need 29,956 attempts in a row without one failure. At one per minute that is about three weeks without a break.

LINK: the 15 attempts per task of the test on the slide before give wide bars, too. 25 attempts and 96% success: 80% to 99%.`,
  );
  await fig(s, A + P + 'topic8_attempts.png', 'Three horizontal bars around 70 per cent: 7 of 10 reaches from 40 to 89 per cent, 70 of 100 from 60 to 78, 700 of 1,000 from 67 to 73', {
    key: 'A small number of attempts gives a wide bar. Ask for it.',
    src: 'Own calculation, 95% interval: ' + D.cite('brown2001interval'),
  });
  D.deeper(s, 'B2.G25', 'Reading a success rate');

  s = D.slide(
    'Title only',
    'Gripper or hand?',
    null,
    `DECISION (3 min)
A summary of B2.8 as a decision. Let the class vote before you show the last column.

START WITH THE CHEAPEST TOOL that does the job. Suction cup, then two fingers, then special fingers, then a hand. Every step costs money, weight, time and repairs.

"MADE FOR PEOPLE" is the strongest argument for hands: door handles, scissors, spray bottles, light switches, zips. A robot at home meets them all.

THE MIDDLE WAY: a tool changer. The arm puts the gripper away and takes a screwdriver.

WEIGHT: a hand of 1 kg on an arm that carries 3 kg takes a third of the payload (part 1, B2.1).

QUESTIONS WITHOUT A SINGLE ANSWER
"Does a humanoid robot in a car factory need five fingers?" Two sides of the class argue.
"Could a robot have a better hand than ours?" Three fingers that turn all the way around, suction in the palm, cameras in the fingertips.`,
  );
  D.table(
    s,
    [
      ['Question', 'Two-finger gripper', 'Hand with many joints'],
      ['**How many different things?**', 'A few, or all of similar size', 'Many shapes and sizes'],
      ['**Tools made for people?**', 'Only with special fingers', 'Scissors, spray bottle, door handle'],
      ['**Turn it inside the hand?**', 'Put it down and grip again', 'Possible, not yet reliable'],
      ['**What can break?**', 'Little: one motor', 'Cables, small motors, skin'],
      ['**When?**', '**First choice, if it can do the job**', 'If the things were made for hands and you cannot change them'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.3, 4.2, 4.63], fs: 18, rowH: [0.52, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  D.txt(s, '**In between:** three fingers, soft fingers, suction cups, and a tool changer. A robot can take off its hand and put on another one.', { x: 0.6, y: 5.95, w: 12.1, h: 0.6, fontSize: 18 });

  // ════════════════════════════════════════════════ EXERCISE AND WRAP-UP
  D.section('Exercise and wrap-up', '');
  s = D.slide(
    'Text left',
    'This week in simulation: wipe the glass',
    [
      'A tool wipes a pane of glass. The drawing says that the glass is flat. In reality it is up to 4 mm higher in one half and a little lower in the other.',
      '**1.** Guess first, because the first run starts by itself: does the glass survive? Write it down.',
      '**2.** Unzip **B2_2_wipe_the_glass.zip** and open **worlds/wipe_the_glass.wbt** in Webots. Red is the force, violet the height of the tool, green is clean.',
      '**3.** A **control panel** opens in your browser. Put it beside the Webots window.',
    ],
    `THE EXERCISE (2 min)
Folder: B2_2_wipe_the_glass. Simulator: Webots R2027a. All settings are in the control panel and at the top of the program wipe.py. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

The recording shows STIFFNESS = 500 and PUSH = 30: the goal lies 30 mm below the surface of the drawing. The numbers of the six experiments come four slides later: let the students guess first.

LET THEM CALCULATE BEFORE THE FIRST RUN: stiffness 20,000 N/m, the glass is 4 mm higher and the goal lies 2 mm below the drawing. 6 mm × 20,000 N/m = 120 N. The glass breaks above 60 N, so at 3 mm of stretch: with PUSH = 2 the glass may be only 1 mm higher than drawn, with PUSH = 0 3 mm. At which place this happens cannot be calculated, because the shape of the glass is hidden. The students measure it.

LIMITS OF THE MODEL: the motor produces exactly the ordered force (at most 250 N), without friction. So this force control needs no force sensor. It measures only the height and calculates the speed for the brake from it. A real arm needs a force sensor, or joints with torque control. The glass does not bend. "Broken" means only "above 60 N", and "clean" means "at least 8 N once in this strip of 1 cm". Both numbers are examples.`,
  );
  await D.fit(s, G + P + 'slide38_simulation_ex2.gif', 5.7, 1.35, 7.03, 3.94, 'Recording: a tool wipes a pane of glass from left to right, the display above shows the force between 8 and 60 newtons and a green line for clean');
  big(s, 5.7, 5.42, 2.25, '8 N', 'the dirt needs', X.OK, 1.2);
  big(s, 8.09, 5.42, 2.25, '60 N', 'above: it breaks', X.A, 1.2);
  big(s, 10.48, 5.42, 2.25, '4 mm', 'error of the drawing', X.S, 1.2);

  // picture: B2_shared_panel_pictures.py
  s = D.slide(
    'Text left wide',
    'The control panel: predict, run, compare',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'Two curves show the run: the contact force with the limits 8 N and 60 N, and the height of the tool.',
      'Every finished run becomes a line in a table: first touch, smallest and largest force, clean or broken.',
      'Under **Your own values** you can change all settings yourself.',
    ],
    `THE PANEL (1 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line.

THE TWO CURVES: red is the contact force. The two dotted lines belong to the glass. Above 60 N it breaks. A strip of 1 cm becomes clean if the force is at least 8 N once in it. Behind the edge (x more than 0.80 m) the force is zero while the tool falls, and on the table it comes back; there it breaks and cleans nothing. The curve has one point every 0.02 s and can miss the top of a short hit. The column "First touch" of the table has it.
Violet is the height of the tool above the drawing. As long as the tool touches the glass, this line is the real shape of the glass.

"Fast" at the top runs the simulation as fast as the computer can. "Real time" is better for watching.

Whoever prefers the program changes the same settings at the top of wipe.py, saves the file, and resets the simulation. The panel never changes the file.`,
  );
  await D.fit(s, A + P + 'exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks whether the glass survives a spring of 20,000 newtons per metre, offers three answers, and has two buttons Run.');

  s = D.slide(
    'Title only',
    'Four lines that press',
    null,
    `THE PROGRAM (3 min)
THE SIGN: our F is the force of the tool on the glass. It points down. The glass pushes back up with the same force. The file tools.py adds the force that carries the weight of the tool (1 kg, 9.81 N upwards), so press() is only the part that is left. With −15 the motor gives −15 + 9.81 = −5.2 N, the weight gives the other 9.8 N, and together the tool presses with 15 N.

EXAMPLE: STIFFNESS = 500, PUSH = 30, glass as in the drawing: goal − height = −0.030 m, times 500 = −15 N. Speed 0. The tool presses down with 15 N.

THE BRAKE: if the tool moves down, speed is negative, and −DAMPING × speed is positive: against the movement. A wrong sign here makes a brake into a motor. Try it once, in the simulation only: the tool jumps.

HEIGHT is measured from the drawing's zero, planned is the planned height: 0 on the glass, a little more on the way down to it.

MODE = "force" or "position": the second one is the virtual spring. With a stiffness of 20,000 N/m it is close to a position controller.`,
  );
  D.code(s, 'if MODE == "force":\n    return -FORCE - DAMPING * speed\ntarget = planned - PUSH / 1000\nreturn STIFFNESS * (target - height) - DAMPING * speed', 0.6, 1.35, 12.13, 1.6, 17);
  D.txt(
    s,
    [
      '**press()** returns the ordered force on the tool **without its weight**: another part of the program carries that. Here **up is positive**.',
      '**Force control:** −15 N, so it presses down. And a brake against the speed.',
      '**Virtual spring:** the goal lies PUSH millimetres below the drawing. Above the goal the bracket is negative: the spring pulls down.',
    ],
    { x: 0.6, y: 3.2, w: 4.75, h: 3.1, fontSize: 18, paraSpaceAfter: 9 },
  );
  D.table(
    s,
    [
      ['Setting', 'As delivered', 'Meaning'],
      ['MODE', '"position"', 'virtual spring. Or "force": force control'],
      ['STIFFNESS', '20000', 'N/m, the k of the spring'],
      ['PUSH', '2', 'mm, how deep the goal lies'],
      ['FORCE', '15', 'N, only for MODE = "force"'],
      ['DAMPING', '200', 'Ns/m, the brake'],
      ['SPEED, END', '0.10, 0.78', 'm/s along the glass, m where it stops'],
    ],
    { x: 5.7, y: 3.2, w: 7.03, colW: [1.6, 1.5, 3.93], fs: 15, rowH: [0.42, 0.44, 0.44, 0.44, 0.44, 0.44, 0.44] },
  );

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
Write the prediction down before you press Run. It takes ten seconds and you learn much more.

The results are on the next slide. If students work alone, tell them to stop here first.

In the control panel the experiments have the same numbers 1 to 6. In the program you change the settings at the top of wipe.py.

UNITS: STIFFNESS in N/m, PUSH in millimetres, FORCE in newton, DAMPING in Ns/m, SPEED in m/s, END in metres.

BACK TO THE START after each experiment: MODE = "position", STIFFNESS = 20000, PUSH = 2, FORCE = 15, DAMPING = 200, SPEED = 0.10, END = 0.78. Experiments 4 to 6 all need MODE = "force". Save the file, then reset the simulation.

For fast students, numbers 7 to 9 in the panel: the soft spring over the edge, 13 N and 17 N in the table at SPEED = 0.5 (one number is enough, and what does it do to the first touch and to the fall?), and a border in the function press(). For number 9 use the buttons in the panel: they put all other settings back. Otherwise the settings of number 8 stay.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Setting', 'Your prediction'],
      ['**1  As delivered**', 'change nothing, then PUSH = 0', 'Does the glass survive?'],
      ['**2  A softer spring**', 'STIFFNESS = 2000, PUSH = 8', 'Smallest and largest force?'],
      ['**3  A very soft spring**', 'STIFFNESS = 500 with PUSH = 30, then PUSH = 2', 'Is it enough to be soft?'],
      ['**4  Force control**', 'MODE = "force"', 'Who decides the height of the tool now?'],
      ['**5  Faster**', 'MODE = "force", SPEED = 0.5', 'Why does the force change more?'],
      ['**6  Too far**', 'MODE = "force", END = 0.86, then also DAMPING = 10', 'The glass ends at 0.80 m. What happens?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 5.0, 4.23], fs: 16.5, rowH: [0.48, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, 'Choose the experiment in the control panel, or change the lines at the top of **wipe.py** and **set them back afterwards**. Our results are on the next slide.', { x: 0.6, y: 6.05, w: 12.1, h: 0.65, fontSize: 17 });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
Measured in Webots R2027a with the exercise world in December 2026.

1 As delivered: broken at x = 0.08 m, 8% clean. PUSH 0: broken at x = 0.20 m, 22% clean. The tool starts at x = 0.02 m, so it has wiped 6 cm and 18 cm. The glass is up to 4 mm higher: 4 mm × 20,000 N/m = 80 N, broken as well, only later.
2 STIFFNESS 2000, PUSH 8: 11 to 25 N, average 18 N, 100% clean.
3 STIFFNESS 500, PUSH 30: 13 to 18 N, average 15 N, 100%. PUSH 2: 0 to 3 N, 0%. Soft alone does not press. The spring has to be pulled far.
4 Force control: 13 to 17 N, average 15 N, 100%. The glass decides the height: the violet line draws its shape.
   Why not exactly 15 N? The brake adds or takes force while the tool goes up and down. With FORCE 40: 37 to 43 N.
5 SPEED 0.5: 11 to 20 N. The tool goes up and down faster, so the brake takes or adds more. The rest of the change comes from the mass of the tool. With DAMPING 20 (number 8 in the panel) the table shows 13 and 17 N, before rounding 12.6 and 16.9 N. But the first touch is now a hit of 43 N instead of 16 N. And with END 0.86 as well the tool hits the table with 0.74 m/s.
6 END 0.86: the tool falls over the edge, with at most 0.08 m/s. With DAMPING 10: 1.14 m/s at the end of the fall, and a first touch of 53 N, already near the limit of the glass. A small brake makes the force more even on the way and hurts at both ends of it.

HOW THE PROGRAM MEASURES: the force is calculated from the ordered force and the acceleration of the tool, as a mean over ten steps of 2 ms. The way down and the first 5 mm are left out of the smallest and largest force; their largest value stands in the column "First touch". A strip of 1 cm counts as clean if the force was at least 8 N once in it. The glass breaks above 60 N.

THE SPRING OVER THE EDGE (number 7 in the panel): STIFFNESS 500, PUSH 30, END 0.86: the tool goes over the edge and stops at its goal, 30 mm below the drawing. It does not touch the table.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Force', 'What happened'],
      ['**1  As delivered,** PUSH = 0', 'above 60 N', '**Broken** at x = 8 cm, with PUSH = 0 at x = 20 cm'],
      ['**2  2,000 N/m, 8 mm**', '11 to 25 N', '100% clean'],
      ['**3  500 N/m, 30 mm, 2 mm**', '13 to 18 N, 0 to 3 N', '100% clean, then **0%**'],
      ['**4  Force control**', '13 to 17 N', '100% clean. The glass decides the height'],
      ['**5  Faster**', '11 to 20 N', '100% clean. The brake takes and adds force'],
      ['**6  Too far,** DAMPING = 10', 'zero while it falls', 'Falls onto the table with 0.08 m/s, then with **1.14 m/s**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.7, 3.0, 5.43], fs: 16.5, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'A soft spring, pulled far, is nearly a force controller. But it has a goal: also with END = 0.86 the tool with 500 N/m and 30 mm does not fall onto the table.', 0.6, 5.75, 12.13, 0.85, 17.5);

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask four students to complete the sentences.

THE PATTERN OF THE DAY: ask for the three places where "too strong and too late" made a robot restless. An arm on steel, a person with a late picture, a camera that leads a hand. It is also true for a shower and for driving a car behind another car. The limit is another number each time.

NEXT: B3 goes on with touch: pushing, sliding, jamming, a pin in a hole. Then grasps and perception (D1), learning from demonstrations (D2), safety near people (E3).`,
  );
  H.takeaway(
    s,
    [
      ['B2.3', 'Stiffness turns an error into a force. In one direction you choose position or force. A virtual spring lets you choose how the two belong together.', X.T],
      ['B2.5', 'A person can lead an arm with a second arm, a headset or the bare hand. A delay makes the person slow. Record the leader: it contains the wish to press.', X.A],
      ['B2.7', 'A camera that is mounted a little crooked still leads the hand to the goal, if it sees goal and hand all the time. Correct gently, above all if the picture is late.', X.S],
      ['B2.8', 'Two arms with one object: at least one has to be soft. For every success rate ask: which job, which conditions, how many attempts?', X.G],
    ],
    1.1,
    1.25,
  );

  H.quiz(
    [
      {
        name: 'force',
        ask: [
          'A virtual spring of 2,000 N/m, and a very hard wall is 5 mm closer than planned. How large is the force at rest?',
          'A hand presses with 20 N to the right against a wall. Which way does F point, which way F ext?',
          'A force controller with 15 N and a damping of 100 Ns/m reaches the end of the table. How fast does it become?',
          'The same program is calm on foam and hammers on steel. Why? Name two things that help.',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are on the slide after the next one.`,
      },
      {
        name: 'person, camera, two arms',
        ask: [
          'Why should you record the leader arm and not only the follower?',
          'A camera is mounted 5° crooked. How far beside the goal do you land after 30 cm with one look? And with many?',
          'Two arms, each 200 N/mm stiff, hold a box. Their plans differ by 0.5 mm. How strong is the squeeze?',
          'Robot A succeeds in 8 of 10 attempts, robot B in 6 of 10. Is A better?',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are on the next slide.`,
      },
    ],
    [
      '2,000 N/m × 0.005 m = **10 N**.',
      'F to the **right**: hand on wall. F ext to the **left**: wall on hand. Equally large.',
      '15 N / 100 Ns/m = **0.15 m/s**, until something stops it.',
      'On steel the same step gives more force. Rubber on the tip, a gentler program, a faster measurement.',
      'The follower stops at the table, the leader goes deeper. Stiffness × this difference is the **force** that the person wanted.',
      '0.30 m × sin 5° = **26 mm**. With many looks and gentle corrections nearly zero.',
      'Two springs in a row: 100 N/mm × 0.5 mm = **50 N**.',
      'We cannot say. With ten attempts, both results fit to the same robot.',
    ],
    `ANSWERS (3 min)
2 The example of the first picture in B2.3.
1 If the wall itself gives way like 50,000 N/m, two springs in a row: 9.6 N.
3 This is the speed in free air: ordered force divided by damping.
4 See "Too strong and too late". The strength of the loop contains the stiffness of the surface.
6 In the loop, 5 degrees of a shorter and shorter way.
8 Two equally good robots show such a difference or a larger one in 63% of all such tests (B2.G25). With 80 of 100 against 60 of 100 it would be 0.3%. Do not decide by the overlap of the two ranges (49% to 94% and 31% to 83%): ranges can overlap although the difference is real.`,
  );

  D.terms(
    [
      ['Contact force', 'The force between two things that touch. In this course F is the force of the hand on its surroundings.', 'B2.3'],
      ['Stiffness', 'How much force is needed for every metre of way. Unit: newton per metre (N/m).', 'B2.3'],
      ['Position control', 'The program brings the hand to a point, whatever force this needs.', 'B2.3'],
      ['Virtual spring', 'A program lets the motors act like a spring between the hand and its goal. Technical name: impedance control.', 'B2.3'],
      ['Damping', 'A brake: a force against the speed. Unit: newton second per metre (Ns/m).', 'B2.3'],
      ['Force control', 'The program moves the hand until the wanted force is there. The world decides the position.', 'B2.3'],
      ['Hybrid control', 'Position control in some directions of a task, force control in the others.', 'B2.3'],
      ['Admittance control', 'The robot measures a force and answers with a movement. This makes a stiff arm act softly.', 'B2.3'],
      ['Teleoperation', 'A person controls a robot from a distance.', 'B2.5'],
      ['Leader, follower', 'Two arms: a person moves the leader, the follower copies its joints.', 'B2.5'],
      ['Delay', 'The time between an event and the moment when the program or the person knows it.', 'B2.5'],
      ['Force feedback', 'Motors in the device push against the hand of the person, so that he or she feels the contact.', 'B2.5'],
      ['Gravity compensation', 'The motors carry the weight of the arm and the tool, no more and no less.', 'B2.5'],
      ['Hand guiding', 'A person takes the arm itself and leads it. In papers: kinesthetic teaching.', 'B2.5'],
      ['Playback', 'The robot repeats a recorded movement exactly.', 'B2.5'],
      ['Demonstration', 'A recorded example of a job, done by a person.', 'B2.5'],
      ['Visual servoing', 'A camera leads the hand while it moves: look, correct a little, look again.', 'B2.7'],
      ['Position-based', 'Visual servoing in metres: the program calculates where the object is.', 'B2.7'],
      ['Image-based', 'Visual servoing in pixels: the picture should become like a stored one.', 'B2.7'],
      ['Eye-in-hand', 'The camera is mounted on the hand. The other way: eye-to-hand, on a stand.', 'B2.7'],
      ['Camera retreat', 'A detour of image-based control: the camera moves away, although it only had to turn.', 'B2.7'],
      ['Feature', 'Something in a picture that can be found again: a corner, a mark, a handle.', 'B2.7'],
      ['Internal force', 'Forces that squeeze or pull an object and cancel each other. They do not move it.', 'B2.8'],
      ['Pinch', 'A grasp with two fingertips. Precise, but weak.', 'B2.8'],
      ['Synergy', 'A pattern in which many joints of the hand move together.', 'B2.8'],
      ['In-hand manipulation', 'Turning or moving an object inside the hand, without putting it down.', 'B2.8'],
      ['Under-actuated', 'A mechanism with fewer motors than joints.', 'B2.8'],
      ['Benchmark', 'A fixed test with fixed rules, so that different programs can be compared.', 'B2.8'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['hogan1985', 'mason1981', 'raibert1981', 'ott2010', 'keemink2018', 'franka_fci', 'hou2025acp', 'zou2025', 'wu2024gello', 'ferrell1965', 'zhao2023', 'chaumette2006', 'chaumette1998', 'corke2001', 'olson2011', 'lowe2004', 'rublee2011', 'scherl2025', 'smith2012dual', 'feix2016', 'shadow_hand', 'shaw2023', 'birglen2008', 'dollar2010', 'odhner2014', 'santello1998', 'openai2019', 'yang2026', 'julg2026', 'zhang2026roboshadow', 'siemens2026humanoid', 'brown2001interval', 'osha1910_147'],
      },
      {
        head: 'Go deeper',
        ids: ['siciliano2016', 'khatib1987', 'nakanishi2008', 'dietrich2015', 'colgatehogan1988', 'colgate1994', 'colgate1997', 'albu2007passivity', 'eppinger1992', 'whitney1987', 'astrom2021', 'vanderborght2013', 'salisbury1980', 'duffy1990', 'anderson1989', 'niemeyer1991', 'lawrence1993', 'hokayem2006', 'chaumette2007', 'malis1999', 'caccavale2008', 'iso15066-2016', 'iso10218-2-2025', 'zanella2026', 'hartmann2026', 'ifa2022_cobots'],
      },
      { head: 'To read next', ids: [['lynch2017', 'Free PDF from the authors. Chapter 11: control of motion and force'], ['tedrake_manipulation', 'Free online book. Chapter on force control'], ['corke2023', 'Chapters on vision-based control'], ['moveit_servo', 'A speed of the hand becomes speeds of the joints']] },
      { head: 'Robot models and programs', ids: [['menagerie', 'Franka arm, Shadow Hand, ALOHA arms, SO-101'], ['material_icons', 'Icons']], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      { head: 'Made for this course', lines: ['All pictures, animations and charts. Forces, delays and camera ways were calculated or simulated by us. The person with a delay is a model. We measured no people. Stiffness values of arms and surfaces are examples. The results of the exercise were measured in Webots'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at the website of the maker.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['B2.G12', 'Force signs and joint torques', 'Why τ = Jᵀ F, and what 15 N cost each joint of an arm'],
      ['B2.G13', 'Impedance control in equations', 'The law, the choice of stiffness and brake, a program'],
      ['B2.G14', 'Operational space: how heavy is a hand?', 'The inertia that you feel at the hand, and a controller that uses it'],
      ['B2.G15', 'Passivity: why a spring stays calm', 'A proof with energy, and what a computer changes'],
      ['B2.G16', 'The limit of a late loop', 'Where 1.57 comes from, and why your loop has another number'],
      ['B2.G17', 'Impedance or admittance?', 'The two block diagrams, and the largest surface stiffness'],
      ['B2.G18', 'Redundancy and the null space', 'Move the elbow, hold the hand: three ways, measured'],
      ['B2.G19', 'Hybrid control', 'Directions as a matrix, and four traps'],
      ['B2.G20', 'Teleoperation with force', 'The program of a leader arm, and waves against the delay'],
      ['B2.G21', 'Visual servoing in equations', 'The matrix of a point, when it arrives, the detour'],
      ['B2.G22', 'Two arms: the force inside the box', 'Move and squeeze, separated by a matrix'],
      ['B2.G23', 'Patterns of the hand', 'Principal components of joint angles'],
      ['B2.G24', 'When the hand meets a person', 'The state of the standard, and one worked example'],
      ['B2.G25', 'Reading a success rate', 'Intervals, comparisons, and zero failures'],
    ],
    `GO DEEPER (1 min if you show it)
Fourteen items for readers who want the formulas, the limits and the literature. Every line on the slide is a link, and every main slide with more behind it has a link at the bottom.

A good way through the force items: B2.G12, G13, G15, G16. For arms with seven joints add G14 and G18. For computer vision: G21. For everybody who reads papers about robot learning: G25.

The numbers continue those of part 1.`,
  );

  // ---------------------------------------------------------------- G12
  s = D.deep(
    'B2.G12',
    'Text left',
    'From a force at the hand to torques at the joints',
    [
      'This item shows which torque each joint needs so that the hand presses with a wanted force.',
      'Force and torque of the hand on its surroundings form one list of six numbers, the **wrench** F.',
      'The power is the same at the hand and at the joints. J is the Jacobian (A2.G9), here with the rows for movement first.',
      'This holds for **every** joint speed. So τ = Jᵀ F.',
    ],
    `WRENCH AND TORQUE
ORDER OF THE NUMBERS: here force first, then torque, and speed first, then turning, as in most programs of robot makers. A2.G9 follows the book of Lynch and Park and has turning and torque first. Both are correct. If you take a Jacobian from there, exchange its upper and lower three rows.

f: force (3 numbers, in N), m: torque (3 numbers, in Nm). Both describe what the HAND does to its SURROUNDINGS, given in the same frame and for the same point as the Jacobian.

THE DERIVATION: power at the hand, that the arm gives to the surroundings: F^T v. Power of the motors: τ^T q-dot. At rest or in a slow movement without friction, and with the weight of the arm carried separately, both are equal. With v = J q-dot: τ^T q-dot = F^T J q-dot for all q-dot, so τ^T = F^T J, and τ = J^T F.

THE OTHER SIGN: for a force ON the hand, F_ext = −F, the joints must hold with τ = −J^T F_ext. In many books the external force stands on the other side of the equation of motion: M q̈ + c + g = τ + J^T F_ext. This is the same convention: there the external force helps the motors.

NO INVERSE OF J is needed. Therefore this formula also works at a singularity and with seven joints. At a singularity a force in the blocked direction needs no torque: a stretched leg carries you without muscles.`,
  );
  formula(s, Q + 'wrench', ['f: force, m: torque of the hand', 'τ: torques of the motors'], 5.7, 1.35, 7.03, 1.75, { fs: 24, split: 3.95, size: 15 });
  D.card(s, 5.7, 3.25, 7.03, 1.35);
  D.txt(s, 'Power at the joints = power at the hand', { x: 5.95, y: 3.32, w: 6.5, h: 0.4, fontSize: 16, bold: true, valign: 'middle' });
  D.eq(s, Q + 'power', 5.95, 3.75, { fs: 23, w: 6.5, h: 0.75 });
  key(s, 'F: hand on its surroundings. The answer on the hand is −F.', 5.7, 4.8, 7.03, 0.8, 17.5);
  src(s, H.cites('lynch2017', 'siciliano2016'), 5.7, 5.8, 7);

  s = D.deep(
    'B2.G12',
    'Text left',
    'What do 15 newtons cost each joint?',
    [
      'The Franka arm presses downwards with 15 N. Three of its seven joints have to work for it.',
      'Joint 2, the shoulder: +6.75 Nm. Joint 4, the elbow: −7.21 Nm. Joint 6: −1.32 Nm. The other four add nothing for the pressing.',
      'Now add the weight of the arm. The shoulder needs −15.03 Nm for it. Together: **−8.28 Nm**.',
      'So pressing down makes the work of the shoulder **easier**: the table carries a part of the arm.',
    ],
    `AN EXAMPLE WITH NUMBERS
Franka arm in MuJoCo, hand at (0.45, 0, 0.564) m, tool pointing down. J^T with F = (0, 0, −15) N.

Joints 2, 4, 6:
pressing (J^T F): +6.75, −7.21, −1.32 Nm
gravity g(q): −15.03, +19.19, +1.69 Nm
sum: −8.28, +11.98, +0.37 Nm
Joints 3 and 5 carry a little weight as well (−0.3 and +0.6 Nm), but the pressing changes nothing there. THE MODEL is the Franka Emika Panda of the MuJoCo Menagerie, the arm before the Franka Research 3.

THE SIGN of a joint torque belongs to the direction in which the joint counts its angle. It says nothing about "up" or "down". Look at your own robot model.

QUESTION: "And if the arm pushes up against a ceiling with 15 N?" Then the shoulder needs −15.03 − 6.75 = −21.8 Nm.

A FORCE SENSOR FROM MOTOR TORQUES: turn the formula around. At rest, measured torque minus gravity minus friction gives J^T F. Franka and other arms estimate the contact force in this way. Three limits: in motion the forces from acceleration and speed must be subtracted, too. One must know where the contact is, because J belongs to this point. And at a singularity a part of the force cannot be seen. Friction is the weak point in practice.`,
  );
  await D.fit(s, A + P + 'G12_press.png', 5.7, 1.35, 3.6, 3.6, 'Franka arm that presses downwards with 15 newtons; torques +6.75 at joint 2, −7.21 at joint 4 and −1.32 newton metres at joint 6');
  D.table(
    s,
    [
      ['Joint', 'Press', 'Weight', 'Sum'],
      ['2', '+6.75', '−15.03', '**−8.28**'],
      ['4', '−7.21', '+19.19', '**+11.98**'],
      ['6', '−1.32', '+1.69', '**+0.37**'],
    ],
    { x: 9.45, y: 1.35, w: 3.28, colW: [0.66, 0.8, 0.94, 0.88], fs: 14, rowH: [0.5, 0.55, 0.55, 0.55] },
  );
  D.txt(s, ['All torques in Nm.', 'To push **up** against a ceiling, the shoulder would need −21.8 Nm.'], { x: 9.45, y: 3.7, w: 3.28, h: 1.25, fontSize: 16, paraSpaceAfter: 4 });
  formula(s, Q + 'hold', null, 5.7, 5.15, 7.03, 0.95, { fs: 22 });
  src(s, 'Own calculation, model of the Franka arm: ' + D.cite('menagerie'), 5.7, 6.2, 7);

  // ---------------------------------------------------------------- G13
  s = D.deep(
    'B2.G13',
    'Text left',
    'The law of the virtual spring',
    [
      'This item turns the spring of B2.3 into a controller for all six directions of the hand.',
      'The error e goes from the goal to the hand. Spring and brake pull against it. Jᵀ turns their force into torques.',
      'Then the hand reacts to a push like a mass on a spring. The program chooses **K** and **D**. The mass **Λ** (B2.G14) is the one of the arm.',
    ],
    `IMPEDANCE LAW
e = x − x_goal: position error (3 numbers) and orientation error (3 numbers, next slide). K: stiffness matrix, D: damping matrix, both symmetric and positive.

THE CLOSED LOOP: put the law into M q̈ + c + g = τ + J^T F_ext. The result is Λ ë + D ė + K e = F_ext, if the goal stands still and two things are left out: the part J-dot q-dot, and the friction of the joints. For the turning part this holds for small angles only: the derivative of the vector "axis times angle" is equal to the speed of turning only near zero.

THE ORDERED FORCE: the bracket −K e − D ė is F cmd of B2.3. The parts c and g are added separately and are not in it. At rest F cmd arrives at the surroundings as F.

THE SIGNS: if somebody pushes with F_ext to the right, the hand moves to the right (e positive) until K e = F_ext. The ordered force is then F cmd = −K e = −F_ext: to the left. This is the picture "Which way does the force point?".

SHAPING THE MASS, TOO? Possible in theory: the program measures F_ext and makes the hand feel lighter. With a perfect sensor and no delay any mass would be possible. In practice the sensor is late, noisy, and the arm bends, so the loop becomes unstable if the wanted mass is much smaller than the real one. Most arms leave the mass as it is. In this simple form the method is also called compliance control or Cartesian stiffness control (Salisbury, 1980).

A MOVING GOAL: use ė = v − v_goal in the brake, and add Λ times the wanted acceleration.`,
  );
  formula(s, Q + 'implaw', ['−K e: spring. −D ė: brake', 'c: forces from speed', 'g: weight of the arm'], 5.7, 1.35, 7.03, 1.45, { fs: 19, split: 4.3, size: 14.5 });
  D.card(s, 5.7, 2.95, 7.03, 1.2);
  D.eq(s, Q + 'impclosed', 5.9, 2.95, { fs: 22, w: 6.6, h: 1.2 });
  D.table(
    s,
    [
      ['Push of 10 N, K = 500 N/m', 'The hand'],
      ['After a long time', 'stands 20 mm away: 10 / 500'],
      ['At the first moment', 'accelerates with 10 N / Λ'],
      ['After letting go', 'comes back in 0.3 s, with D = 70'],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [3.4, 3.63], fs: 15.5, rowH: [0.42, 0.45, 0.45, 0.45] },
  );
  src(s, H.cites('hogan1985', 'salisbury1980', 'siciliano2016'), 5.7, 6.35, 7);

  s = D.deep(
    'B2.G13',
    'Text left',
    'How to choose stiffness and brake',
    [
      '**Stiffness:** ask how much the force may change. 4 mm of error and at most 2 N: 500 N/m.',
      '**Brake:** from stiffness and mass. ζ = 0.7 is quick and hardly passes the goal.',
      'The mass is not 5 kg in every direction (B2.G14). A program that knows Λ can choose D for each direction.',
      '**Turning:** the same with an angle. θ is the angle that is still missing, û its axis.',
    ],
    `CHOOSING THE NUMBERS
STIFFNESS IN DIRECTIONS: K = R diag(k₁, k₂, k₃) R^T. R turns the task frame into the base frame. For wiping on a slope: k small along the normal, large along the surface.

TYPICAL SIZE: the examples of this lecture use 200 to 2,000 N/m for the Franka arm. The upper limit comes from the elasticity and friction of the joints and from the time step.

DAMPING FOR A MATRIX: solve the generalised eigenvalue problem K u = λ Λ u; in this basis both matrices are diagonal, and each direction gets d = 2 ζ √λ (with Λ-normalised vectors). Because Λ changes with the posture, D is calculated again in every step.

ORIENTATION: never subtract Euler angles. Use the rotation from the hand to the goal, R_goal R^T, as axis and angle: θ û. Or use twice the vector part of the quaternion error. Both agree for small angles. The torque m belongs to the base frame, like the Jacobian. Units: K_r in Nm/rad, D_r in Nms/rad.

UNITS OF THE FORMULA: √(kg · N/m) = kg/s = Ns/m.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, Q + 'impdamp', 5.9, 1.35, { fs: 20, w: 6.6, h: 1.25 });
  D.table(
    s,
    [
      ['ζ', 'Passes the goal by', 'Back after (within 5%)'],
      ['0.1', '36 mm of 50', '2.9 s'],
      ['0.7', '2.3 mm', '0.3 s'],
      ['2.0', 'never', '1.2 s'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [1.2, 2.9, 2.93], fs: 16, rowH: [0.45, 0.46, 0.46, 0.46] },
  );
  formula(s, Q + 'impori', ['m: ordered torque of the hand', 'Kᵣ in Nm per radian', 'ω: speed of turning'], 5.7, 4.85, 7.03, 1.25, { fs: 22, split: 4.2, size: 14.5 });
  src(s, 'Table: own calculation, 5 kg, 500 N/m, start 50 mm away. ' + H.cites('siciliano2016'), 5.7, 6.3, 7);

  s = D.deep(
    'B2.G13',
    'Title only',
    'The controller as a program',
    null,
    `PROGRAM
This runs about 1,000 times per second, on a computer that keeps the time. The names follow NumPy.

LINE BY LINE
R: orientation of the hand now, Rg: wanted orientation, both matrices of 3 × 3. Rg @ diag @ Rg.T turns the stiffness from the frame of the task into the base frame. We take Rg and not R, so that K stays constant while the hand turns. That keeps the energy count of B2.G15 simple.
rotvec: axis times angle of the rotation from the hand to the goal, in radians.
J: Jacobian in the base frame, for the point at the tip of the tool. First three rows: movement, last three rows: turning.
f and m: the ordered force and torque of the hand, F cmd, without the parts for weight and speed. The sign is the one of the whole course: hand on its surroundings.
coriolis, gravity: from the model of the arm. THIS IS A GENERAL PROGRAM for an arm that takes plain motor torques. The interface of the Franka arm adds the gravity part by itself: leave gravity(q) out there, or the arm goes up.
The last lines are for safety: limit the torque and its change. A jump of the goal by 10 cm would otherwise give a jump of the force of 80 N in the stiff directions. Better: move the goal in small steps.

WITH SEVEN JOINTS add a second part that keeps the elbow in a good place (B2.G18).

TEST IT IN A SIMULATOR, for example MuJoCo: K small (100 N/m), push the hand with a force of 5 N. It must give way by 5 cm and come back. If it runs away, a sign is wrong. ON A REAL ARM a stop button does not prevent the first wrong movement. Only with a trained person, after the simulation, with the limits of the maker switched on, and nobody within reach. A small K or a low speed alone protects nobody. Before anybody touches the arm: arm down on a support, power disconnected, checked (A5.7).`,
  );
  D.code(
    s,
    `# Rg: wanted orientation of the hand
K = Rg @ np.diag([800, 800, 200]) @ Rg.T      # N/m, soft along z
D = Rg @ np.diag([90, 90, 45]) @ Rg.T         # Ns/m

e = x - x_goal                                # metres
turn = rotvec(Rg @ R.T)                       # missing angle, radians

f = -K @ e - D @ v                            # ordered force, F_cmd
m = 20 * turn - 2 * omega                     # ordered torque
tau = J.T @ np.concatenate([f, m])            # joint torques
tau += coriolis(q, qd) + gravity(q)           # some arms add gravity!

tau = np.clip(tau, tau_last - 1, tau_last + 1)   # 1 Nm per step
tau = np.clip(tau, -TAU_MAX, TAU_MAX)`,
    0.6,
    1.25,
    12.13,
    4.1,
    15.5,
  );
  D.txt(s, ['**First run: in a simulator.** Small K, push the simulated hand a little: it must come **back**. If it runs away, a sign is wrong.', 'On a real arm only with a trained person, and nobody within reach.'], { x: 0.6, y: 5.56, w: 12.1, h: 0.9, fontSize: 16.5, paraSpaceAfter: 4 });
  src(s, '1,000 steps per second: ' + D.cite('franka_fci') + '. Numbers: own example', 0.6, 6.5, 12);

  // ---------------------------------------------------------------- G14
  s = D.deep(
    'B2.G14',
    'Text left',
    'How heavy is a hand?',
    [
      'This item calculates the mass that you feel when you push a robot hand.',
      'M is the mass matrix for the joints. With the Jacobian it becomes the mass matrix of the hand, **Λ**, the operational space inertia.',
      'It is different in each direction. Near the base, a forward push meets 6.2 kg, a sideways push 3.3 kg.',
      'mᵤ is the mass for one direction u. All links of this model weigh 16.7 kg together.',
    ],
    `CARTESIAN INERTIA
WHERE IT COMES FROM: at rest, without gravity, a force F_ext at the hand gives the joint torques J^T F_ext, so q̈ = M⁻¹ J^T F_ext and ẍ = J M⁻¹ J^T F_ext. The matrix in between is the inverse of Λ. Λ⁻¹ always exists. Λ itself does not exist at a singularity: in the blocked direction the hand feels infinitely heavy.

ONE NUMBER FOR ONE DIRECTION u: m_u = 1 / (u^T Λ⁻¹ u). This is the mass that decides the first touch (B2.3) and the safety calculation (B2.G24). It is not the same as u^T Λ u, which holds if the hand is forced to move along u.

CALCULATED with the MuJoCo model of the Franka arm, translation only (3 × 3), including 0.1 kg m² at each joint for the rotor of the motor. This value of the model is already multiplied by the square of the gear ratio. The model is the Franka Emika Panda, without a hand. Near: hand at (0.45, 0, 0.56) m. Far: (0.74, 0, 0.51) m.

THE MOTORS COUNT: the inertia of a rotor is multiplied by the square of the gear ratio. With gears of 100 : 1 and more, the rotors can feel heavier than the links.

QUESTION: "Why does the hand become lighter sideways when it is far away?" The arm turns about its vertical axis, and the lever is longer.`,
  );
  formula(s, Q + 'lam', null, 5.7, 1.35, 3.95, 1.75, { fs: 23 });
  D.card(s, 9.8, 1.35, 2.93, 1.75);
  D.eq(s, Q + 'effm', 9.95, 1.35, { fs: 20, w: 2.65, h: 1.75 });
  bar(s, ['Forward', 'Sideways', 'Up'], [['Near the base (45 cm)', R.lambda_work.eff, 's'], ['Far away (74 cm)', R.lambda_far.eff, 'a']], 5.7, 3.25, 7.03, 2.95, {
    dir: 'col',
    title: 'Mass that a push feels at the hand (kg)',
    fmt: '0.0',
    cf: 15,
    df: 15,
    hi: 10,
    alt: 'Column chart: near the base 6.2 kg forward, 3.3 sideways, 3.7 up; far away 8.3, 2.9 and 3.8 kg',
  });
  src(s, 'Own calculation, ' + D.cite('menagerie') + '. Method: ' + D.cite('khatib1987'), 5.7, 6.35, 7);

  s = D.deep(
    'B2.G14',
    'Text left',
    'Push forward, and it moves up as well',
    [
      'A free ball moves in the direction in which you push it. A robot hand does not.',
      'Push the hand forward with 10 N. It accelerates forward and up, **23°** beside your push. Farther out the angle is 15°.',
      'The ellipse shows the acceleration for a push of 10 N in every direction: long side, light hand. Short side, heavy hand.',
      'If you want a straight reaction, the force has to correct for this.',
    ],
    `THE ELLIPSE
For all forces with the length 10 N in the x-z plane, the accelerations Λ⁻¹ F lie on an ellipse. The picture shows forward and up. The third part, sideways, is very small here (0.03 m/s²). Its axes are the directions in which push and movement agree.

NUMBERS, near: a push of 10 N in x gives (1.61, 0.03, 0.69) m/s². The angle is atan(0.69 / 1.61) = 23°. Far: (1.20, 0.04, 0.31), 15°.
To accelerate only forward with 1 m/s² near the base, the force must be (7.0, −0.1, −1.8) N: forward and a little down.

THE EQUATION: F_tot is all that the motors do, seen at the hand: τ = J^T F_tot. It has three parts, F_tot = F_cmd + μ + p: the ordered force F_cmd of B2.3, and what carries the weight and the speed forces of the arm itself. The surroundings feel F = −F_ext = F_tot − Λ ẍ − μ − p = F_cmd − Λ ẍ. At rest F = F_cmd.

WHY DOES THE SPRING CONTROLLER WORK WITHOUT IT? At rest only the spring counts, and it points in the right direction. The ellipse decides the way back: the hand returns on a slightly curved line. For slow jobs this does not matter.

LINK: the manipulability ellipse of A2 looks at speeds and uses only J. This one looks at accelerations and contains the masses.`,
  );
  await D.fit(s, A + P + 'G14_ellipse.png', 5.7, 1.35, 7.03, 3.5, 'Two postures of the Franka arm with an ellipse at the hand; a push of 10 newtons forward gives an acceleration that points forward and up');
  D.card(s, 5.7, 5.0, 7.03, 1.1);
  D.eq(s, Q + 'opdyn', 5.95, 5.0, { fs: 23, w: 6.5, h: 1.1 });
  src(s, 'F tot: all that the motors do. μ: forces from speed, p: weight. Own calculation, ' + D.cite('menagerie'), 5.7, 6.25, 7);

  s = D.deep(
    'B2.G14',
    'Text left',
    'Control in the space of the hand',
    [
      'If the model is known, the program can cancel mass, weight and speed forces. In free air the hand then accelerates as ordered, in every direction.',
      'Oussama Khatib called this **operational space** control (1987). It is computed torque control (A2.G17) for the hand.',
      'A push from outside still adds Λ⁻¹ F ext. And errors of the model become errors of the hand.',
    ],
    `OPERATIONAL SPACE CONTROL
F_tot is all that the motors do, seen at the hand. Its first part is the ordered force F_cmd, the other two carry the speed forces and the weight.
The hats mean: calculated with the model. a_ref is the wanted acceleration, for example a_goal − K_p e − K_d ė. Now K_p has the unit 1/s² and not N/m: the real stiffness is Λ K_p. It changes with the posture.

WITH A CONTACT: put the law into the equation of motion. ẍ = a_ref + Λ⁻¹ F_ext. For a mass of 5 kg a push of 10 N adds 2 m/s², also with a perfect model.

COMPARE
Impedance law of B2.G13: stiffness is chosen in N/m, the inertia stays natural. Robust, good at contact. Is it passive? Only under the conditions of the next slide (B2.G15), and the program of B2.G13 breaks one of them: it cancels the speed forces c.
Operational space: acceleration is chosen, the inertia is cancelled. Exact in motion, but the stiffness at the contact depends on Λ, and the proof of B2.G15 does not cover it.

SINGULARITIES: near one, Λ becomes very large. Usual remedy: calculate the inverse with small singular values limited or removed, and give up the blocked direction.

IN PRACTICE: Nakanishi and others (2008) compared several versions on a real arm with seven joints. Simple versions without the full mass matrix were often as good or better, because the model was not exact.

REFERENCE FOR THE WHOLE BODY: with a floating base and contacts at the feet the same idea becomes whole-body control: lecture B4.`,
  );
  formula(s, Q + 'opctl', ['a: wanted acceleration of the hand', 'hats: from the model of the arm'], 5.7, 1.35, 7.03, 1.35, { fs: 24, split: 3.7, size: 15 });
  D.table(
    s,
    [
      ['', 'Impedance (B2.G13)', 'Operational space'],
      ['**You choose**', 'K in N/m', 'acceleration'],
      ['**Mass**', 'stays', 'is cancelled'],
      ['**Model**', 'weight, speed forces', 'the same, and M'],
      ['**At a contact**', 'known stiffness', 'changes with posture'],
      ['**Quick movement**', 'less exact', 'exact, if the model is'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [2.0, 2.4, 2.63], fs: 16, rowH: [0.45, 0.54, 0.54, 0.54, 0.54, 0.54] },
  );
  src(s, H.cites('khatib1987', 'nakanishi2008'), 5.7, 6.3, 7);

  // ---------------------------------------------------------------- G15
  s = D.deep(
    'B2.G15',
    'Text left',
    'A spring with a brake never makes energy',
    [
      'This item explains why the virtual spring stays calm on steel, while a late force controller hammers.',
      'Count the energy V: movement of the mass, plus what is stored in the spring.',
      'It changes in two ways only. Somebody pushes from outside, or the brake takes energy **away**.',
      'A system that can never give back more energy than it received is called **passive**. A real spring is passive, and so are a stone and a table.',
    ],
    `PASSIVITY
One direction, goal at rest: m dv/dt = −k e − d v + F_ext, with v = de/dt.
V-dot = m v dv/dt + k e v = v (−k e − d v + F_ext) + k e v = F_ext v − d v².

THE INTEGRAL: energy received from outside, over any time and for any push, is at least V(T) − V(0). And V is never negative. So one can never take out more than V(0), the energy stored at the start.

THE PORT: force and speed at the same point, F_ext and v. The product is the power that flows INTO the robot. With our F = −F_ext: the power that the robot gives to its surroundings is F v.

FOR A WHOLE ARM: take the law τ = −J^T (K e + D v) + g(q), with constant K and a goal at rest, and do NOT cancel the speed forces c = C q-dot. V = ½ q-dot^T M q-dot + ½ e^T K e. Then V-dot = F_ext^T v − v^T D v. In the calculation two terms cancel each other: + ½ q-dot^T M-dot q-dot, because the masses seen by the joints change, and − q-dot^T C q-dot, the power of the speed forces. They are equal because M-dot − 2C is skew symmetric. Each of them alone is NOT zero: for our Franka arm in the posture of B2.G12, with joint speeds of 1 to 2 rad/s, we calculated 3 W, and −3 W for the movement backwards.
So if the program cancels c, as the one of B2.G13 does, the term ½ q-dot^T M-dot q-dot remains. If K turns with the hand, a term ½ e^T K-dot e remains. Both are small in slow movements, but this proof does not hold any more.

PASSIVE DOES NOT MEAN "COMES TO REST". It means: the energy cannot grow by itself. A spring without a brake is passive and swings for ever. The brake takes the energy away.

FOR ARMS WITH ELASTIC JOINTS the proof needs more: the torque sensors and the motor inertia have to be included (Albu-Schäffer, Ott, Hirzinger, 2007).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, Q + 'energy', 5.95, 1.35, { fs: 23, w: 6.5, h: 1.0 });
  D.card(s, 5.7, 2.5, 7.03, 1.0);
  D.eq(s, Q + 'denergy', 5.95, 2.5, { fs: 23, w: 6.5, h: 1.0 });
  D.card(s, 5.7, 3.65, 7.03, 1.2);
  D.eq(s, Q + 'passive', 5.95, 3.65, { fs: 21, w: 6.5, h: 1.2 });
  key(s, 'Two passive things that touch are passive together. So at every passive surface, soft or hard, the swinging cannot grow by itself.', 5.7, 5.05, 7.03, 1.05, 17);
  src(s, H.cites('colgatehogan1988', 'hogan1985', 'albu2007passivity'), 5.7, 6.3, 7);

  s = D.deep(
    'B2.G15',
    'Text left',
    'What a delay does to the energy',
    [
      'A hand of 5 kg presses on a hard surface with a virtual spring. We add up its energy in every moment.',
      '**No delay:** the energy only falls. The hand comes to rest.',
      '**20 ms late:** the spring pushes in the wrong moments and pumps energy in. The hand hardly calms down.',
      '**40 ms late:** each hit is harder than the one before.',
      'The spring has not changed. Its passivity is gone.',
    ],
    `ENERGY WITH A DELAY
SIMULATION: 5 kg, k = 2,000 N/m, d = 60 Ns/m, surface 50,000 N/m without its own brake. Start 30 mm above the surface, goal 7.5 mm below it. Energy = movement + virtual spring + surface. Start 1.41 J. At rest 0.05 J remain in the two springs.

20 ms: the energy goes up to 1.65 J and is still 1.2 J after one second. 40 ms: 5.7 J after 0.2 s, 5,800 J after 1 s in the calculation. A real motor would reach its limit before.

WHAT ELSE BREAKS PASSIVITY
A stiffness that changes with time: raising k while the spring is stretched adds energy.
A moving goal: the program that moves it does work. This is wanted, but it belongs into the energy count.
A brake that uses a filtered, late speed.
A network that chooses goals: it can move them in step with the oscillation.
A remedy: an energy tank. The program counts the energy that the brake has taken away and allows active actions only as long as the tank is not empty.`,
  );
  const te = N.energy.t.filter((t) => t <= 0.2001);
  lines(s, te.map((t) => Math.round(1000 * t)), [['40 ms late', N.energy['0.04'].E, 'a'], ['20 ms late', N.energy['0.02'].E, 'p'], ['no delay', N.energy['0'].E, 's']], 5.7, 1.35, 7.03, 4.9, {
    title: 'Energy of hand and springs (joule)',
    xt: 'Time (milliseconds)',
    xu: 50,
    xf: '0',
    x1: 200,
    lo: 0,
    hi: 6,
    unit: 1,
    alt: 'Line chart: without delay the energy falls from 1.4 to 0.3 joules in 0.2 seconds, with 20 ms delay it stays near 1.4, with 40 ms it grows to 5.7 joules',
  });
  src(s, 'Own simulation: 5 kg, spring 2,000 N/m, brake 60 Ns/m, surface 50,000 N/m', 5.7, 6.4, 7);

  s = D.deep(
    'B2.G15',
    'Text left',
    'A computer works in steps',
    [
      'A program reads the position, calculates, and holds its force until the next step. In between it knows nothing. This is a small delay, too.',
      'Colgate and Schenkel calculated when a virtual wall stays passive: the **real** friction b of the device must be large enough.',
      'With 1 ms and 10 Ns/m of real friction: below 20,000 N/m.',
      'With 0.1 s it would be below 200 N/m.',
    ],
    `SAMPLED SPRING
b: real, physical damping of the device (not the one of the program). k: stiffness of the virtual wall, T: time between two steps, d: damping that the program calculates. The original paper writes K, B and T. The condition is necessary and sufficient for a virtual wall with spring and damper of this kind (speed from the difference of two positions).

NUMBERS with d = 0: k < 2 b / T. b = 5, 10, 20 Ns/m and T = 1 ms: 10,000, 20,000, 40,000 N/m.

PASSIVE IS STRICTER THAN STABLE: a robot that is not quite passive can still be stable at the surfaces that it really meets. In B2.G16 we calculate stability for one mass and get larger values.

STRANGE BUT TRUE: more virtual damping can make it worse. The term |d| stands on the wrong side.

WHERE IT MATTERS: devices for force feedback with little friction, stiff virtual walls, and every idea to close a contact loop with a slow network.`,
  );
  formula(s, Q + 'colgate', ['b: real friction of the device', 'k: stiffness of the virtual wall', 'T: time step. d: virtual brake'], 5.7, 1.35, 7.03, 1.5, { fs: 26, split: 3.6, size: 15 });
  bar(s, ['1,000 steps per second', '100 steps per second', '10 steps per second'], [['Stiffness', [20000, 2000, 200], 't']], 5.7, 3.05, 7.03, 3.05, {
    title: 'Passive below this stiffness (N/m), b = 10 Ns/m, d = 0',
    cf: 15.5,
    df: 16,
    hi: 25000,
    gap: 50,
    alt: 'Bar chart: 20,000 newtons per metre with 1,000 steps per second, 2,000 with 100, 200 with 10',
  });
  src(s, 'Condition: ' + H.cites('colgate1997', 'colgate1994') + '. Values: own calculation', 5.7, 6.3, 7);

  // ---------------------------------------------------------------- G16
  s = D.deep(
    'B2.G16',
    'Text left',
    'Where does 1.57 come from?',
    [
      'This item calculates how strongly a program may correct when its measurement is late.',
      'The simplest loop: the speed is K times the error, but the error is τ seconds old.',
      'At the limit the loop swings for ever, like a sine. A sine that is followed by its own past, a quarter of a period late, keeps itself going.',
      'So τ is a quarter period, and K τ = π/2 = **1.57**. Our ideal force loop hammers above 39,000 N/m.',
    ],
    `THE IDEAL LOOP
Try e = sin(ωt): ė = ω cos(ωt), and −K sin(ωt − ωτ) must be the same. This needs ωτ = π/2 and K = ω. So K τ = π/2.

IN THE LANGUAGE OF A2: the integrator turns the phase by −90°, the delay by −ωτ. At −180° the strength of the open loop must be below 1.

FOR OUR FORCE LOOP: K = 0.002 m/s per N × stiffness of the surface. τ = 0.02 s. Limit K = 78.5 per second, that is 39,270 N/m. The frequency at the limit is 12.5 per second. In our simulation above the limit (50,000 N/m) the tool hits the surface 12.2 times per second.

NO OVERSHOOT is a stronger demand: for K τ < 1/e = 0.37 the error goes to zero without swinging. A good practical value for this loop is about 0.5 (overshoot 5%).

WHAT THIS LOOP ASSUMES: the arm has the ordered speed at once; the surface is a pure spring; contact is never lost; everything is linear; no other delay. None of this is exact for a real arm. The next slide drops the first one.`,
  );
  formula(s, Q + 'delay1', null, 5.7, 1.35, 7.03, 1.1, { fs: 21 });
  lines(s, N.delay.t, [['20,000 N/m: Kτ = 0.8', N.delay['20000'].F, 'p'], ['50,000 N/m: Kτ = 2.0', N.delay['50000'].F, 'a']], 5.7, 2.6, 7.03, 3.55, {
    title: 'Force (N) in our ideal loop, measurement 20 ms late',
    xt: 'Time (s)',
    xu: 0.2,
    xf: '0.0',
    x1: 0.8,
    lo: 0,
    hi: 40,
    unit: 10,
    alt: 'Line chart: with K tau 0.8 the force settles at 15 newtons, with K tau 2.0 it swings between 0 and 38 newtons',
  });
  src(s, 'Own simulation. Theory: ' + D.cite('astrom2021') + '. History of force control: ' + D.cite('whitney1987'), 5.7, 6.3, 7);

  s = D.deep(
    'B2.G16',
    'Text left',
    'A real arm needs time to follow',
    [
      'An arm does not have its new speed at once. Let it follow with a time constant T: after T it has reached 63% of the ordered change.',
      'Now the limit is lower. For T = 50 ms the product is **1.06**, a third less than 1.57. The surface may have 26,500 N/m instead of 39,300.',
      'For very slow arms the product goes towards 1.',
      'So calculate the limit of **your** loop, for the hardest surface, and test it in a simulator.',
    ],
    `WITH A LAG
Open loop: K e^(−sτ) / (s (1 + T s)). Phase −180° when ωτ + arctan(ωT) = 90°, so tan(ωτ) = 1/(ωT). Amount 1: K = ω √(1 + ω²T²) = ω / sin(ωτ).

T = 20 ms: K = 56.7 per second, product 1.14, surface 28,400 N/m, 6.8 hits per second at the limit.
T = 50 ms: 53.1, 1.06, 26,500, 4.7 per second.
T = 100 ms: 51.6, 1.03, 25,800, 3.4 per second.
We checked each value with a simulation at 95% (calm) and 105% (grows) of the limit.

THE FREQUENCY changes a lot although the limit does not: the slower arm hammers more slowly.

A MASS WITH A SPRING CONTROLLER is another kind of loop again. There the brake matters, and there is no simple product rule. Third slide of this item.

OTHER REAL EFFECTS: elastic gears and a sensor that sits on a soft plate have their own frequencies, and they lower the limit (Eppinger and Seering, 1992). Friction can hide the problem in a slow test.

HOW TO FIND YOUR VALUE: calculate it, then test it in a simulator, on the HARDEST surface that the robot will ever touch. A program that is calm on foam says nothing about steel. Example: a third of our strength, 0.002 / 3, on a surface of 150,000 N/m gives 0.00067 × 150,000 × 0.02 = 2.0: it hammers. Do not look for the limit on a real arm. There, use the procedure of the maker.`,
  );
  formula(s, Q + 'delay2', ['τ: delay. T: lag of the arm', 'ω: swinging at the limit'], 5.7, 1.35, 7.03, 1.35, { fs: 20, split: 4.3, size: 15 });
  lines(s, N.delay.map.lag_ms, [['Limit', N.delay.map.k.map((v) => +(v / 1000).toFixed(2)), 't']], 5.7, 2.85, 7.03, 3.3, {
    title: 'Stiffest surface without hammering (thousand N/m)',
    xt: 'Lag T of the arm (milliseconds), delay 20 ms',
    xu: 20,
    xf: '0',
    lo: 0,
    hi: 40,
    unit: 10,
    alt: 'Line chart: the largest surface stiffness falls from 39 thousand newtons per metre without lag to 28 with 20 ms and 26 with 100 ms',
  });
  src(s, 'Own calculation for the force loop of B2.3, checked by simulation. ' + D.cite('eppinger1992'), 5.7, 6.3, 7);

  s = D.deep(
    'B2.G16',
    'Title only',
    'Four loops, four limits',
    null,
    `FOUR LOOPS
1 FORCE ON A HARD SURFACE: from the last two slides. The strength contains the stiffness of the surface.

2 PERSON WITH A LATE PICTURE: our simple model (speed = 2 per second times the error, reaction 0.15 s). It has no lag, so the ideal rule holds: 1.57 / 0.15 = 10 per second without extra delay, 1.57 / 0.75 = 2.1 with 0.6 s. Real people predict, change their strategy and get tired. Do not use this number for people.

3 CAMERA: 30 pictures per second, each used three pictures later, the arm follows at once. The rule for steps: 0 < g < 2 sin(π / (2(2n + 1))), with n the number of pictures of delay and g the share of the error that is corrected with each picture. n = 0: 2. n = 1: 1. n = 3: 0.445. Times 30 pictures per second: 13.4 per second. The continuous rule with 0.12 s gives 13.1.

4 VIRTUAL SPRING CALCULATED TOO SLOWLY: 5 kg in free air, brake with ζ = 0.7, forces calculated from values that are one step old and held for one step. We searched the border with the eigenvalues of the step matrix: 1,000 steps per second: 1.2 million N/m. 100: 12,250. 20: 490. These are borders, no good settings: at the border the hand swings for ever. It grows with the square of the number of steps. This is the loop "network closes the spring itself" of B2.3.

THE COMMON PART: later and stronger is worse. The number is another one each time.

EXERCISE: a person reacts after 0.15 s, the picture comes 0.25 s late, and he or she corrects with 5 per second. Does the hand swing in our simple model? 5 × 0.40 = 2.0, more than 1.57: yes, more and more. Below which strength does it become calm? 1.57 / 0.40 = 3.9 per second.`,
  );
  D.table(
    s,
    [
      ['Loop', 'What is late', 'Limit of our model', 'What the limit depends on'],
      ['**Force on a surface,** ideal arm', 'force, 20 ms', '39,300 N/m', 'stiffness of the surface, delay'],
      ['**The same, arm needs 50 ms**', 'force, 20 ms', '26,500 N/m', 'also the lag of the arm'],
      ['**Person,** simple model', 'eyes and picture, 0.75 s', '2.1 per second', 'practice, attention'],
      ['**Camera,** 30 pictures per second', 'picture, 3 steps', '13.4 per second', 'delay and number of pictures'],
      ['**Virtual spring,** 5 kg, 20 steps per second', 'position, 1 step', '490 N/m', 'mass, brake, time step'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 2.7, 2.2, 3.03], fs: 16, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  formula(s, Q + 'delay3', ['g: share corrected per picture', 'n: how many pictures late'], 0.6, 5.25, 7.3, 1.05, { fs: 21, split: 3.6, size: 15 });
  D.txt(s, 'Last row with 1,000 steps per second: more than a million N/m.', { x: 8.2, y: 5.25, w: 4.5, h: 1.05, fontSize: 16.5, valign: 'middle' });
  src(s, 'Own calculations with simple models. No real robot was measured', 0.6, 6.5, 12);

  // ---------------------------------------------------------------- G17
  s = D.deep(
    'B2.G17',
    'Text left',
    'Two diagrams, one behaviour',
    [
      'This item shows the two ways to a soft arm as block diagrams, and when each one is the better choice.',
      '**Impedance:** position in, force out. The inner loop controls torque.',
      '**Admittance:** force in, movement out. The program calculates how a virtual mass with a brake **would** move, and the arm follows.',
      'With M = 5 kg and D = 150 Ns/m, a push of 30 N gives 0.2 m/s in the end.',
    ],
    `BLOCK DIAGRAMS
ADMITTANCE LAW: M_v dv/dt + D_v v = F_ext. F_ext is the measured force ON the hand, without the weight of the tool. If the sensor shows the force of the hand on its surroundings, change the sign first.

For hand guiding there is no spring: the arm stays where you leave it. With a spring K_v it returns to a path.

WHICH ONE?
Impedance is good at stiff surfaces, because it answers with a force, and the torque loop in the joints is quick. In free air friction disturbs it.
Admittance is good in free air and with heavy tools, because the inner position loop removes friction. At stiff surfaces it is the difficult one.
Christian Ott and others (2010) showed how to switch between the two and get the better side of each.

SERIES ELASTIC ACTUATORS (A4.5): a real spring behind the gear. The motor measures its stretch and controls the force. A third way, and a robust one, because the spring is really there. Vanderborght and others (2013) give an overview of motors with real springs.`,
  );
  {
    const row = (y, t, list, c) => {
      D.card(s, 5.7, y, 7.03, 1.75);
      D.txt(s, t, { x: 5.95, y: y + 0.08, w: 6.5, h: 0.4, fontSize: 16.5, bold: true, color: c, valign: 'middle' });
      list.forEach((r, i) => {
        const x = 5.95 + i * 2.27;
        box(s, r[0], r[1], x, y + 0.6, 1.95, 0.95, i === 1 ? c : X.G, { fs: 15.5, fs2: 14 });
        if (i < 2) D.line(s, x + 1.97, y + 1.07, x + 2.24, y + 1.07, { arrow: true, w: 2.5 });
      });
    };
    row(1.35, 'Impedance', [['Hand moved', 'e, v measured'], ['Spring, brake', 'F cmd = −K e − D v'], ['Motors', 'τ = Jᵀ F cmd']], X.T);
    row(3.25, 'Admittance', [['Force sensor', 'F ext measured'], ['Virtual mass', 'speed v'], ['Position loop', 'arm follows v']], X.S);
  }
  formula(s, Q + 'adm', ['Mᵥ: virtual mass. Dᵥ: virtual brake'], 5.7, 5.15, 7.03, 1.0, { fs: 20, split: 3.6, size: 15 });
  src(s, H.cites('ott2010', 'keemink2018', 'vanderborght2013'), 5.7, 6.3, 7);

  s = D.deep(
    'B2.G17',
    'Text left',
    'How stiff may the surface be?',
    [
      'An admittance controller measures a force, calculates a speed, and the arm follows with a small lag T.',
      'On a stiff surface this is the hammering loop of B2.3 again. The limit follows from the two virtual numbers and the lag.',
      'With 5 kg, 150 Ns/m and 20 ms: **12,000 N/m**. Steel is stiffer.',
      'A stronger brake helps, but then the arm feels heavy in the hand. Or put rubber on the tool.',
    ],
    `LIMIT FOR ADMITTANCE CONTROL
THE MODEL: the surface is a spring k. F_ext = −k x while in contact. M_v v̇_cmd + D_v v_cmd = F_ext. The arm: T v̇ + v = v_cmd. Put together, this gives the polynomial
M_v T s³ + (M_v + D_v T) s² + D_v s + k = 0.
By the criterion of Routh and Hurwitz it is stable if (M_v + D_v T) D_v > M_v T k. This is the formula on the slide.

NUMBERS for M_v = 5 kg, T = 20 ms: D_v = 50, 100, 150, 300, 600 Ns/m give 3,000, 7,000, 12,000, 33,000, 102,000 N/m.

AN IDEAL VIRTUAL SPRING with the same mass is stable for every k in the same calculation, because it has no lag. With a lag in its torque loop it would have a limit, too, but the torque loop of a good arm is much faster than a position loop.

WHAT IT COSTS: D_v = 600 Ns/m means: 30 N give 0.05 m/s. A person who leads this arm works hard. Therefore good programs change D_v: high near contact, low in free air.

SMALLER VIRTUAL MASS? The limit grows again for a small M_v, D_v²/M_v + D_v/T, but noise of the force sensor then shakes the arm.`,
  );
  bar(s, ['50', '100', '150', '300', '600'], [['Stiffness', [3, 7, 12, 33, 102], 's']], 5.7, 1.35, 7.03, 3.55, {
    dir: 'col',
    title: 'Stiffest surface without hammering (thousand N/m)',
    xt: 'Virtual brake Dᵥ (Ns/m), Mᵥ = 5 kg, lag 20 ms',
    cf: 15,
    df: 16,
    hi: 120,
    alt: 'Column chart: 3, 7, 12, 33 and 102 thousand newtons per metre for a virtual brake of 50, 100, 150, 300 and 600 newton seconds per metre',
  });
  formula(s, Q + 'admlim', ['T: lag of the position loop', 'k: stiffness of the surface'], 5.7, 5.05, 7.03, 1.15, { fs: 21, split: 3.8, size: 15 });
  src(s, 'Own calculation (Routh–Hurwitz), one direction, no other delay', 5.7, 6.35, 7);

  // ---------------------------------------------------------------- G18
  s = D.deep(
    'B2.G18',
    'Text left',
    'Seven joints, six numbers: one is free',
    [
      'This item shows how an arm moves its elbow while its hand holds still.',
      'A hand has six numbers: three for the place, three for the direction. An arm with seven joints has one number left. All joint movements that do **not** move the hand form the **null space** (A2.3).',
      'With torque control, add a second torque τ₀ for the elbow. The matrix N removes everything from it that would push the hand.',
    ],
    `REDUNDANCY WITH TORQUES
First part: the task of the hand, for example the virtual spring. Second part: a torque τ₀ for a second task of the joints, such as "stay near the middle of your range", "keep the elbow up", or the push of a person at the elbow.

THE DIMENSION: 7 joints − 6 directions = 1. If only the position of the hand counts and not its direction, 7 − 3 = 4 are free.

WHY A MATRIX AND NOT "MOVE ONLY JOINT 3"? The free movement uses several joints at the same time, and which ones changes with the posture. In A2.G6 the matrix I − J⁺J did this for SPEEDS. For torques we need the transposed form, and there is a choice. Next slide.

THE ANIMATION comes from part 1 (B2.1). The arm is the Franka arm.

WHAT TO DO WITH THE FREE NUMBER: avoid joint limits, avoid obstacles, stay away from singularities, use less torque, make the hand light in one direction (B2.G14).`,
  );
  await D.fit(s, G + 'B2_part1_slide10_topic1_seven.gif', 5.7, 1.35, 7.03, 3.55, 'Animation: an arm with seven joints moves its elbow from side to side while its hand holds still');
  formula(s, Q + 'null', ['Jᵀ F cmd: task of the hand', 'τ₀: second task, the elbow', 'N: lets only the free part through'], 5.7, 5.05, 7.03, 1.25, { fs: 25, split: 3.5, size: 15 });
  src(s, H.cites('khatib1987', 'dietrich2015') + '. Animation: ' + D.cite('menagerie'), 5.7, 6.45, 7);

  s = D.deep(
    'B2.G18',
    'Text left',
    'Two filters for the second torque',
    [
      '**Static:** uses only J. At rest the second torque produces no force at the hand. But the arm has mass: the joints start to move, and the hand is pulled along.',
      '**Dynamically consistent:** uses also the mass matrix M. The second torque then never accelerates the hand, at rest or in motion.',
      'Our test: 10 Nm at joint 1, arm at rest. Static: the hand accelerates with **0.2 m/s²**. Consistent: **0**.',
    ],
    `STATIC AND DYNAMICALLY CONSISTENT
STATIC: N = I − J^T (J^T)⁺. For every τ₀, the torque N τ₀ is "orthogonal" to the row space of J in the plain geometric sense: it cannot be balanced by, or replace, a force at the hand when nothing moves.

DYNAMICALLY CONSISTENT: J-bar = M⁻¹ J^T Λ is the inverse of J that is weighted with the mass matrix. N = I − J^T J-bar^T. The acceleration of the hand caused by N τ₀ is J M⁻¹ N τ₀ = J M⁻¹ τ₀ − J M⁻¹ J^T J-bar^T τ₀ = J M⁻¹ τ₀ − Λ⁻¹ Λ J M⁻¹ τ₀ = 0. This holds in every moment, also in motion. Weighting with M is the usual way to get it. Dietrich and others (2015) show that there are more weightings with this property.

BOTH ARE PROJECTIONS: N N = N.

NUMBERS: Franka arm at (0.45, 0, 0.56) m, 6 × 7 Jacobian, second torque 10 Nm at joint 1. Static: 0.205 m/s² at the hand. Consistent: 0.000.

THE COST: M and its inverse in each step. For seven joints this is no problem for a computer of today, but the masses in the model must be right.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.15);
  D.eq(s, Q + 'nstat', 5.95, 1.35, { fs: 23, w: 6.5, h: 1.15 });
  D.card(s, 5.7, 2.65, 7.03, 1.15);
  D.eq(s, Q + 'ndyn', 5.95, 2.65, { fs: 22, w: 6.5, h: 1.15 });
  big(s, 5.7, 4.0, 3.43, '0.2 m/s²', 'hand, static filter', X.A, 1.35);
  big(s, 9.3, 4.0, 3.43, '0.0 m/s²', 'hand, consistent filter', X.S, 1.35);
  D.txt(s, '⁺: pseudo-inverse. Λ: B2.G14. J with a bar: inverse of J, weighted with the masses.', { x: 5.7, y: 5.5, w: 7.03, h: 0.7, fontSize: 16 });
  src(s, H.cites('khatib1987', 'dietrich2015') + '. Values: own calculation, model of the Franka arm', 5.7, 6.35, 7);

  s = D.deep(
    'B2.G18',
    'Text left',
    'In motion, one more term decides',
    [
      'Now the elbow swings quickly, 12 cm from one side to the other. A soft spring of 400 N/m holds the hand.',
      '**No filter:** the hand is off by up to 53 mm.',
      '**Static or consistent:** both about 9 mm. The better formula does not help here.',
      'The reason: while the arm moves, J changes, and this accelerates the hand as well. With a term that corrects it: **0.04 mm**.',
    ],
    `THE TEST IN MOTION
SIMULATION in MuJoCo, Franka arm, step 1 ms, gravity and Coriolis forces compensated with the exact model. Hand: spring 400 N/m with a brake. The elbow (the origin of link 4) follows a sine, about 12 cm from the one end to the other.

ẍ = J q̈ + J-dot q-dot. Even with J q̈ = 0 the hand accelerates by J-dot q-dot when the joints move. The term to add is −Λ J-dot q-dot, as a force at the hand.

RESULTS: largest error of the hand: none 53 mm, static 8.8, consistent 8.7, consistent with the correction 0.04 mm.

WHAT WE LEARN FROM IT: the dynamically consistent filter does its work in every moment: the second TORQUE adds nothing to the acceleration of the hand. But the SPEED of the joints does, through J-dot q-dot, and no filter for torques can remove that. In quick movements this part is the larger one. For slow movements all of it is small. Others also found that the simple static filter can do well on a real robot, where the model is not exact (Dietrich, Ott, Albu-Schäffer, 2015).

THE ORDER MATTERS: the hand comes first, always. If the second task is "do not hit the person", it must not be the second. Strict and soft orders for many tasks: lecture B4.`,
  );
  bar(s, ['No filter', 'Static filter', 'Dynamically consistent', 'Consistent, with the term for J'], [['Error', [53.4, 8.8, 8.7, 0.04], 't']], 5.7, 1.35, 7.03, 3.9, {
    title: 'Largest error of the hand (mm) while the elbow swings',
    fmt: '0.0#',
    cf: 15,
    df: 16,
    hi: 63,
    gap: 50,
    alt: 'Bar chart: 53 millimetres without a filter, 8.8 with the static filter, 8.7 with the dynamically consistent one, 0.04 with the term for the changing Jacobian',
  });
  key(s, 'Hand first, elbow second. With many tasks, feet and balance this becomes whole-body control: lecture B4.', 5.7, 5.4, 7.03, 0.85, 17);
  src(s, 'Own simulation, exact model: ' + D.cite('menagerie') + '. Comparison on real robots: ' + D.cite('dietrich2015'), 5.7, 6.4, 7);

  // ---------------------------------------------------------------- G19
  s = D.deep(
    'B2.G19',
    'Text left',
    'Directions as a matrix',
    [
      'This item writes “soft in one direction, stiff in the others” as an equation.',
      'Choose a frame at the contact, with z along the normal of the surface. The matrix **S** has a 1 for each direction with force control and a 0 for each direction with position control.',
      'For wiping only z gets a 1. The two controllers then work side by side.',
      'If the surface is tilted, turn the frame and leave S as it is.',
    ],
    `HYBRID CONTROL
S selects the parts of the ordered force: F_cmd = S F_force + (I − S) F_motion. The order of the six numbers here: force x, y, z, then torque x, y, z. For wiping, z is force controlled.

MASON'S IDEA: at each contact there are natural constraints, given by the world (the table does not let the tool go down, there is no force along a smooth surface), and artificial constraints, chosen by you (the way along the table, the force down). Every direction has exactly one of each.

IN THE PROGRAM z points into the table, so F_want = 15 presses. The program covers the three forces only.

ON A TILTED TABLE: R turns the task frame into the base frame. In the base frame the selection is R S R^T for forces and the same for torques.

FORCE PART: F_force = F_wanted + K_f × (F_wanted − F_measured) or its integral. F_measured is the force of the hand on the table: with a sensor that shows the force on the hand, change the sign.

RAIBERT AND CRAIG used two separate loops in joint space. The version with the forces of the hand is Khatib's (1987).

A SIMPLER WAY WITH THE SPRING: choose K = 0 along z and add the wanted force. This is impedance control with an ordered force. No force is measured, so friction stays as an error. In our program the force part also corrects: without contact it orders 15 + 0.5 × 15 = 22.5 N, the simple way 15 N. At the wanted force both give the same.`,
  );
  formula(s, Q + 'hybrid', null, 5.7, 1.35, 7.03, 0.95, { fs: 23 });
  formula(s, Q + 'sel', ['x, y, z, and turning about x, y, z'], 5.7, 2.45, 7.03, 0.95, { fs: 22, split: 3.9, size: 15 });
  D.code(
    s,
    `S = np.diag([0, 0, 1])            # force along z
Rt = task_frame                   # along, across, z
f_pos = Rt.T @ (-K @ e - D @ v)   # in the task frame
f_z = F_want + 0.5 * (F_want - F_meas)
f_force = np.array([0, 0, f_z])
P = np.eye(3) - S
f = Rt @ (S @ f_force + P @ f_pos)`,
    5.7,
    3.6,
    7.03,
    2.35,
    14.5,
  );
  src(s, H.cites('mason1981', 'raibert1981', 'khatib1987'), 5.7, 6.1, 7);

  s = D.deep(
    'B2.G19',
    'Title only',
    'Four traps of hybrid control',
    null,
    `FOUR TRAPS
1 WRONG FRAME: the surface is tilted by 5° against the frame. Force control then also pushes sideways: 15 N × sin 5° = 1.3 N, and the spring along the surface gets a part into the table: with 800 N/m and 5 mm of error 4 N × sin 5° = 0.35 N. Remedy: estimate the normal from the measured force, or make the "stiff" directions not too stiff.

2 FRICTION: the sensor sees the normal force and the friction together. At a coefficient of friction of 0.5 the force is tilted by 27°. Use only the part along the normal, and do not take the direction of the measured force for the normal when the tool slides.

3 NO CONTACT: S does not know whether there is a contact. Without one, the force part runs away. The program needs a state machine: approach, contact, work, lost contact. Changing S suddenly makes a jump of the force.

4 "ORTHOGONAL" IS NOT WHAT IT SEEMS: force and speed have different units, and each list is mixed in itself: newtons with newton metres, metres per second with radians per second. An argument that uses the dot product of two wrenches changes its result when you choose another origin or another unit of length. Joseph Duffy published this criticism in 1990. In a good contact frame with one normal the simple matrix S works. For complicated contacts use the power: an ideal contact force without friction does no work on an allowed movement, F^T v = 0. This does not depend on the units. Friction does take power.`,
  );
  [
    ['The frame is wrong', 'A surface tilted by 5° turns 15 N of pressing into 1.3 N sideways.', 'Estimate the normal while working', X.S],
    ['Friction', 'The sensor feels normal force and friction together: up to 27° tilted at a coefficient of friction of 0.5.', 'Use only the part along the normal', X.P],
    ['No contact', 'The matrix S does not know whether the tool touches anything.', 'State machine and three limits', X.A],
    ['Mixed units', 'N and Nm, m/s and rad/s: a dot product of two wrenches depends on the unit of length.', 'Use the power F · v instead', X.T],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.24;
    D.card(s, 0.6, y, 12.13, 1.1);
    D.dot(s, 0.85, y + 0.23, 0.64, r[3], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: 1.8, y, w: 2.9, h: 1.1, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 4.75, y, w: 4.75, h: 1.1, fontSize: 16.5, valign: 'middle' });
    D.txt(s, r[2], { x: 9.75, y, w: 2.85, h: 1.1, fontSize: 16.5, bold: true, valign: 'middle' });
  });
  src(s, 'Own calculation. Mixed units: ' + D.cite('duffy1990'), 0.6, 6.45, 12);

  // ---------------------------------------------------------------- G20
  s = D.deep(
    'B2.G20',
    'Text left',
    'The program of a leader and a follower',
    [
      'This item has the program of a teleoperation, and shows what happens when the force comes back.',
      'The loop has five jobs: read, limit, send, look, store.',
      'The limit of the **step** is important. If the cable is loose for a second, the follower must not jump to the new place.',
      'The leader, the limited command and the real follower are three different things. Store all three, each with its **own time**, from one clock.',
    ],
    `THE PROGRAM
RATE: 50 Hz is an example. The ALOHA system also recorded 50 times per second.

LIMIT OF THE STEP: 0.05 rad per step at 50 steps per second is 2.5 rad/s, a quick movement for a small arm.

START: before the loop, move the follower slowly to the place of the leader. Otherwise the first step is a jump.

DIFFERENT SIZES: if leader and follower have the same order of joints but other lengths, equal angles give another place of the hand. For the person this is fine, because the eyes close the loop.

GRIPPER: scale the opening of the leader's handle to the opening of the gripper.

STOP: a foot switch or a button that must be held. When the loop ends, the follower does not stop by itself: call the stop function of the arm. If the connection is lost, the arm must stop by its own time limit. This belongs to the controller of the arm, not into your loop.

THIS IS A SKETCH OF A PROGRAM. The names of the functions depend on your arm.

WHAT IS THE ACTION FOR THE TRAINING? In ALOHA the angles of the leader. The limited command is what the follower was told. In calm movements both are equal. If the limit was active, look at the example before you use it.

CLOCK: time.monotonic() never jumps back. All times must come from the same clock (A3.6). A measurement gets the time when it was measured, the picture the time of its exposure and not of its storage. The command gets the time when it is sent. Better still is the time that the interface of the arm gives back, if it does so. Without this time nobody can say later how late the follower was.

SAFETY: the follower moves where somebody else decides. Nobody may be within its reach, and a low speed alone protects nobody. Before anybody touches the arm: arm down on a support, power disconnected, checked (A5.7).`,
  );
  D.code(
    s,
    `last = follower.read().q         # start here
while pedal.pressed():
    lead = leader.read()         # angles + time
    q = np.clip(lead.q, Q_MIN, Q_MAX)
    q = np.clip(q, last - 0.05, last + 0.05)
    sent = time.monotonic()      # its time
    follower.write(q)
    log(leader=lead,             # what was wanted
        command=(sent, q),       # what was ordered
        state=follower.read(),   # what happened
        picture=camera.latest()) # with its own time
    last = q
    clock.tick(50)               # 50 per second
follower.stop()                  # let go: stop`,
    5.7,
    1.35,
    7.03,
    4.3,
    15,
  );
  src(s, 'Own example. Recording the leader as the action: ' + D.cite('zhao2023'), 5.7, 5.8, 7);

  s = D.deep(
    'B2.G20',
    'Text left',
    'Send the force back, and both arms swing',
    [
      'Now the leader has motors. The follower sends the force of its spring back, so that the person feels the wall.',
      'Without delay this works. With **20 ms** in each direction both arms swing at the wall: the leader by 31 mm, the follower by 24 mm from end to end.',
      'The line with a delay is not passive: it gives back more energy than it received (B2.G15).',
      'The calm line in the chart uses waves: next slide.',
    ],
    `DIRECT FORCE FEEDBACK
THE MODEL, one direction: leader and follower 0.5 kg each. The follower hangs on a spring of 1,000 N/m and a brake of 40 Ns/m that pull it to the (late) position of the leader. The same force goes back, late as well. The person is a spring of 300 N/m with a brake that moves 80 mm to the right. The wall is at 50 mm, 5,000 N/m.

DIRECT, delay in each direction: 0 ms calm. 20 ms: the leader swings by 31 mm and the follower by 24 mm, from end to end, in the last second of a run of 4 s. In a run of 8 s they still swing in the same way. 50 ms: 239 and 211 mm. 100 ms: the calculation leaves the range.
WAVES with b = 20 Ns/m: calm for 0, 20, 50, 100 and 200 ms.

HISTORY: Anderson and Spong showed in 1989 how to make the line passive, Niemeyer and Slotine introduced the name wave variables in 1991.

THE PERSON HELPS OR HURTS: a firm grip damps the swinging, a loose one does not. The passive person of the theory is a good assumption for slow movements only.`,
  );
  lines(s, N.bilateral.t.slice(0, 251), [['Leader, direct, 20 ms', N.bilateral['direct_0.02'].leader.slice(0, 251), 'a'], ['Follower, direct, 20 ms', N.bilateral['direct_0.02'].follower.slice(0, 251), 'p'], ['Leader, with waves, 50 ms', N.bilateral['wave_0.05'].leader.slice(0, 251), 's']], 5.7, 1.35, 7.03, 4.85, {
    title: 'Position (mm), wall at 50 mm',
    xt: 'Time (s)',
    xu: 0.5,
    xf: '0.0',
    x1: 2.5,
    lo: 0,
    hi: 80,
    unit: 10,
    alt: 'Line chart: with direct feedback and 20 ms delay leader and follower swing around the wall at 50 mm; with waves and 50 ms delay the leader comes to rest at 66 mm',
  });
  src(s, 'Own simulation, one direction. ' + H.cites('anderson1989', 'niemeyer1991'), 5.7, 6.35, 7);

  s = D.deep(
    'B2.G20',
    'Text left',
    'Send waves instead of force and speed',
    [
      'The idea: do not send speed and force. Send two mixtures of them, the waves **u** and **w**.',
      'The power is then “wave out minus wave back”. A delay only stores a wave for a while. It cannot make energy.',
      'But a wall far away feels **softer**. The line itself acts like a spring with the stiffness b/τ.',
      'You cannot have both: calm with every delay, and a true feeling.',
    ],
    `WAVE VARIABLES
u goes from the leader to the follower, w comes back. b is the wave impedance, a number that you choose, in Ns/m. The power that goes INTO the line at one end is F x-dot = ½u² − ½w².

WHY PASSIVE? Energy in the line = ½ ∫ (u² + w²) over the time of the delay, never negative, whatever τ is. It must be constant, or the program has to correct for changes.

THE SPRING OF THE LINE: for slow movements a line with delay τ behaves like a spring b/τ (and a mass b τ). b = 20 Ns/m, τ = 50 ms: 400 N/m. This spring sits in a row with the coupling and the wall.

CHART: force that the hand of the person feels at the end, same movement of the person each time. 0 ms 6.6 N, 20 ms 5.4, 50 ms 4.3, 100 ms 3.1, 200 ms 2.1 N.

LARGER b makes the contact stiffer and free movement heavier: the hand feels a brake of about b.

TRANSPARENCY: Dale Lawrence (1993) called it transparent if the person feels exactly the remote world, and showed that transparency and stability with a delay contradict each other. Survey: Hokayem and Spong (2006).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.15);
  D.eq(s, Q + 'wave', 5.95, 1.35, { fs: 20, w: 6.5, h: 1.15 });
  D.card(s, 5.7, 2.62, 3.45, 0.9);
  D.eq(s, Q + 'wavep', 5.85, 2.62, { fs: 18, w: 3.15, h: 0.9 });
  D.card(s, 9.28, 2.62, 3.45, 0.9);
  D.eq(s, Q + 'waves', 9.4, 2.62, { fs: 15.5, w: 3.2, h: 0.9 });
  bar(s, ['0', '20', '50', '100', '200'], [['Force', ['0.0', '0.02', '0.05', '0.1', '0.2'].map((k) => N.bilateral['wave_' + k].end_hand), 's']], 5.7, 3.65, 7.03, 2.6, {
    dir: 'col',
    title: 'Force that the person feels at the same wall (N)',
    xt: 'Delay in each direction (ms)',
    fmt: '0.0',
    cf: 15,
    df: 15,
    hi: 8.5,
    alt: 'Column chart: 6.6 newtons without delay, 5.4 with 20 ms, 4.3 with 50 ms, 3.1 with 100 ms, 2.1 with 200 ms',
  });
  src(s, 'Own simulation. ' + H.cites('niemeyer1991', 'lawrence1993', 'hokayem2006'), 5.7, 6.4, 7);

  // ---------------------------------------------------------------- G21
  s = D.deep(
    'B2.G21',
    'Text left',
    'The matrix of one point',
    [
      'This item has the equations behind “four points lead the camera home”.',
      'One point at (x, y) in the picture, at the depth Z. The matrix says how fast it moves there when the camera moves.',
      'The first three columns belong to shifting and contain **Z**: a far point hardly moves. The last three belong to turning.',
      'Four points give a matrix L with 8 rows.',
    ],
    `INTERACTION MATRIX
x = X/Z, y = Y/Z: coordinates in the picture, without a unit (pixel minus middle, divided by the focal length in pixels, C3.1). Camera frame: z forward, x right, y down. v = (v_x, v_y, v_z, ω_x, ω_y, ω_z): speed of the camera in its own frame.

DERIVATION: a fixed point has the speed −v − ω × P in the camera frame. Differentiate x = X/Z and put it in.

READ THE COLUMNS
v_x: all points move left (minus), the near ones faster.
v_z: points move away from the middle: x/Z, y/Z.
ω_y: about −1 near the middle: looks like v_x with 1/Z. This is the difficult pair of the main slide.
ω_z: (y, −x), a circle.

CONDITION NUMBER of L for four corners of a square: 20 cm at 50 cm distance: 64. 4 cm at 1 m: 5,002. A large number means: small errors in the picture become large errors of the movement.

DEPTH: Z has to be estimated, from the size of the object, from a depth camera, or the value at the goal is used.

FROM CAMERA TO JOINTS: joint speeds = J_camera⁺ v, with the Jacobian of the camera point in the camera frame.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.75);
  D.eq(s, Q + 'lmat', 5.85, 1.35, { fs: 19, w: 6.75, h: 1.75 });
  D.table(
    s,
    [
      ['Camera', 'Point in the picture', 'Depends on Z?'],
      ['shifts right', 'moves left', 'yes'],
      ['moves forward', 'moves outwards', 'yes'],
      ['turns right', 'moves left, too', 'no'],
      ['turns about its axis', 'goes in a circle', 'no'],
    ],
    { x: 5.7, y: 3.3, w: 7.03, colW: [2.4, 2.75, 1.88], fs: 16, rowH: [0.45, 0.46, 0.46, 0.46, 0.46] },
  );
  D.txt(s, 'Near the middle, “shift right” and “turn right” look alike.', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 16 });
  src(s, D.cite('chaumette2006'), 5.7, 6.45, 7);

  s = D.deep(
    'B2.G21',
    'Text left',
    'When does it arrive?',
    [
      'With a perfect L, an error that the camera **can** remove shrinks to 37% in every 1/λ seconds.',
      'The program has only an estimate: the depth is guessed, the camera is crooked. Near the goal it still arrives, if L̂⁺ L, a 6 × 6 matrix, does not turn the movement around.',
      '**No promise from far away:** eight errors, only six movements. The camera can stop at a wrong place.',
    ],
    `CONVERGENCE
e = s − s*, eight numbers. ė = L v = −λ L L̂⁺ e. For four points L L̂⁺ is an 8 × 8 matrix of rank 6. With the perfect matrix it is a projector: it keeps the six-dimensional part that a movement of the camera can change, and removes the rest.

THE TEST NEAR THE GOAL: describe the small error of the camera itself by six numbers ξ. Then e = L ξ and ξ-dot = −λ L̂⁺ L ξ. The loop arrives if all eigenvalues of the 6 × 6 matrix L̂⁺ L have a positive real part. This is a statement for small errors, without delay.

LOCAL MINIMA: e ≠ 0, but L̂⁺ e = 0. The camera stops with a wrong picture. Chaumette (1998) gives an example.

THREE POINTS: L is 6 × 6, no local minimum of this kind, but the matrix becomes singular on a cylinder through the three points, and up to four places give the same picture. So three points can work, but a fourth one is safer. At our place three of the four points still give rank 6, with a condition number of 79 instead of 64.

OUR TEST OF THE DEPTH: start 40 cm away, goal height 50 cm, points between 0.49 and 0.74 m away during the runs. λ = 1 per second, steps of 5 ms, end when the length of e is below 0.00001. The program used the same constant depth for all points: 0.2, 1 and 2 m. It arrived each time. With 0.2 m it was slower: 29 s instead of 12 s of simulated time until the same small rest. A too small Z makes the steps too small. A too large Z makes them larger and, together with a delay, can make the loop swing.

A CHECK FOR YOUR PROGRAM: plot ln |e| over time. Near the goal it is close to a straight line, because the slowest part is left. A line that waves or rises shows a delay or a wrong matrix.`,
  );
  formula(s, Q + 'vsconv', ['L: true matrix', 'L̂: what the program uses', 'λ: strength, per second'], 5.7, 1.35, 7.03, 1.3, { fs: 25, split: 3.7, size: 15 });
  D.table(
    s,
    [
      ['Depth used by the program', 'Arrives?', 'Time'],
      ['the true one', 'yes', '12 s'],
      ['0.2 m (too small)', 'yes', '29 s'],
      ['1.0 m', 'yes', '12 s'],
      ['2.0 m (too large)', 'yes', '12 s'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [3.5, 1.7, 1.83], fs: 16.5, rowH: [0.46, 0.48, 0.48, 0.48, 0.48] },
  );
  D.txt(s, 'The points are really between 0.5 and 0.7 m away.', { x: 5.7, y: 5.5, w: 7.03, h: 0.45, fontSize: 16 });
  src(s, 'Own simulation, until the same small error is left. ' + H.cites('chaumette2006', 'chaumette1998'), 5.7, 6.35, 7);

  s = D.deep(
    'B2.G21',
    'Text left',
    'How far does the camera fly away?',
    [
      'The camera is only turned by θ. Every point goes on a straight line to its goal. In the middle of the way the points form a smaller square, by the factor cos(θ/2).',
      'A smaller picture means a larger distance. This gives the formula.',
      'At 180° the square would become a single point. In our calculation the camera flies up without end.',
      'With the mean of two matrices, now and goal, the camera turns and stays at its height.',
    ],
    `THE RETREAT IN NUMBERS
A corner at angle φ goes on a straight line to the angle φ + θ, same distance r from the middle. The nearest point of this line to the middle is r cos(θ/2). For a flat object seen straight from above, the size in the picture is proportional to 1/Z.

SIMULATION with small steps: 51.8, 57.8, 70.8, 100.3, 194.6, 388.8 cm for 30, 60, 90, 120, 150, 165 degrees. FORMULA: 51.8, 57.7, 70.7, 100, 193, 383 cm. The rest is the exponential way in finite steps.

WHICH MATRIX? L of now: straight lines in the picture, retreat. L of the goal, constant: with a turn of 165° the camera dives towards the plate. After 0.32 s it is nearer than 1 cm, and there we end the calculation. A real robot could hit the plate, so a program needs a limit for the distance. Mean of both (Malis): height stays at 50.0 cm in this test. This is a result for this example, not a general proof.

OTHER WAYS: Corke and Hutchinson (2001) control z and the turn about z separately. Or plan a series of goal pictures. Or use the next slide.

A SQUARE LOOKS THE SAME after 90°. The points must be recognised (here by colour), or the shortest turn is taken by mistake.`,
  );
  formula(s, Q + 'vsfar', ['Z*: distance at the goal', 'θ: turn that is missing'], 5.7, 1.35, 7.03, 1.35, { fs: 24, split: 3.6, size: 15 });
  bar(s, ['30°', '60°', '90°', '120°', '150°', '165°'], [['Distance', [52, 58, 71, 100, 193, 383], 'a']], 5.7, 2.85, 7.03, 3.35, {
    dir: 'col',
    title: 'Largest distance of the camera (cm), start and goal at 50 cm',
    xt: 'Turn between start and goal',
    cf: 15,
    df: 16,
    hi: 440,
    alt: 'Column chart: 52, 58, 71, 100, 193 and 383 centimetres for a turn of 30, 60, 90, 120, 150 and 165 degrees',
  });
  src(s, 'Own calculation. ' + H.cites('chaumette1998', 'corke2001', 'chaumette2007'), 5.7, 6.35, 7);

  s = D.deep(
    'B2.G21',
    'Text left',
    'In metres, or half and half',
    [
      '**Position-based:** calculate where the camera is, seen from the goal: a shift t and a turn θ about the axis û. Move against both.',
      'The camera goes straight home. But an error of the measured pose stays.',
      '**2½D:** take the turn from the pose, and the shift from the picture. The camera does not fly away, and one point is held in view.',
    ],
    `POSITION-BASED AND MIXED
t and R: pose of the camera now, given in the frame of the goal camera. v = −λ R^T t brings the shift home on a straight line, ω = −λ θ û turns back about a fixed axis. Both parts shrink as e^(−λt).

WHERE DOES THE POSE COME FROM? From four or more known points (PnP, C3.G6), a printed mark, a depth camera, or a network. Its error goes directly into the final place of the hand: a pose that is 3 mm wrong leaves 3 mm, unless hand and object are measured with the same camera in the same way.

2½D VISUAL SERVOING (Malis, Chaumette, Boudet, 1999): the matrix between the two pictures (homography) gives the turn and the ratio of the distances. The controlled numbers are (x, y, log Z/Z*, θû). No 3D model of the object is needed.

HOW TO CHOOSE
Object model and good camera calibration: position-based.
Taught goal picture, small distances: image-based.
Large turns: 2½D or separate control of the turn.

THE SAME QUESTION for learned programs: some predict a pose and leave the way to a planner, others predict the next small movement from the picture.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, Q + 'pbvs', 5.95, 1.35, { fs: 23, w: 6.5, h: 1.0 });
  D.table(
    s,
    [
      ['', 'In metres', 'In pixels', '2½D'],
      ['**Way of the camera**', 'straight', 'curved, can retreat', 'nearly straight'],
      ['**Points stay in view**', 'not sure', 'mostly', 'one point, yes'],
      ['**Model of the object**', 'needed', 'no, rough depth', 'no'],
      ['**Crooked camera**', 'leaves an error', 'no error at the end', 'hardly any error'],
    ],
    { x: 5.7, y: 2.6, w: 7.03, colW: [2.05, 1.5, 1.85, 1.63], fs: 15, rowH: [0.44, 0.68, 0.62, 0.68, 0.68] },
  );
  src(s, H.cites('chaumette2006', 'chaumette2007', 'malis1999'), 5.7, 6.0, 7);

  // ---------------------------------------------------------------- G22
  s = D.deep(
    'B2.G22',
    'Text left',
    'Two arms: the force inside the box',
    [
      'This item separates the force that moves a box from the force that squeezes it.',
      'Each hand that holds firmly gives six numbers, together twelve. The box can move in six ways. So six numbers are left for squeezing, pulling, bending and twisting: the **internal** forces.',
      'In one direction: the sum moves, half the difference squeezes.',
      'The table: 1.5 kg, 2 m/s² to the right, squeeze 20 N.',
    ],
    `GRASP MATRIX
w: wrench on the object, f: list of all forces of the hands on the object, G: grasp matrix (6 × 12). This counts hands that hold the object firmly: each one can give three forces and three torques.

OTHER CONTACTS, OTHER NUMBERS: two fingertips that touch in one point each give only three forces, no torques. Then G is 6 × 6 with rank 5: turning about the line through both points cannot be controlled, and one internal force is left, the squeeze along this line.

THE FORMULA DOES NOT KNOW WHAT IS POSSIBLE: a flat hand cannot pull, and the force along the surface is at most the coefficient of friction × the normal force (the force at a right angle to the surface). Check each contact after the calculation. It adds up the forces and moves the torques to the middle of the object. G⁺ gives the smallest forces for a wanted motion, the internal part lies in the null space of G: it changes nothing in the motion.

COMPARE WITH B2.G18: there the null space of J contained movements that the hand does not see. Here the null space of G contains forces that the object's motion does not see. The mathematics is the same.

THE EXAMPLE, positive to the right: w = 1.5 kg × 2 m/s² = 3 N. f_int = 20 N. f₁ = w/2 + f_int = 21.5 N (left hand, pushes right). f₂ = w/2 − f_int = −18.5 N (right hand, pushes left).

FLAT HANDS CAN ONLY PUSH: f₁ > 0 and f₂ < 0, so f_int must be larger than |w|/2. And friction needs enough of both to carry the weight.

CONTROLLER: position or impedance control for the middle of the object, a second impedance or a force controller for f_int. Caccavale and others (2008) did this with two arms in all six directions.

A DETAIL: which part of f is called "internal" depends on the choice of the inverse of G when forces and torques are mixed. Several definitions exist.

FINGERS are the same problem with more contacts: lecture B3.`,
  );
  formula(s, Q + 'grasp', null, 5.7, 1.35, 7.03, 1.1, { fs: 19 });
  formula(s, Q + 'grasp1', null, 5.7, 2.6, 7.03, 1.25, { fs: 20 });
  D.table(
    s,
    [
      ['Force on the box (to the right: +)', 'Left hand', 'Right hand', 'Sum'],
      ['Move with 2 m/s²', '+1.5 N', '+1.5 N', '+3 N'],
      ['Squeeze', '+20 N', '−20 N', '0'],
      ['**Together**', '**+21.5 N**', '**−18.5 N**', '**+3 N**'],
    ],
    { x: 5.7, y: 4.05, w: 7.03, colW: [3.13, 1.3, 1.4, 1.2], fs: 15.5, rowH: [0.5, 0.48, 0.48, 0.48] },
  );
  src(s, 'Own example. Method: ' + H.cites('caccavale2008', 'smith2012dual'), 5.7, 6.25, 7);

  // ---------------------------------------------------------------- G23
  s = D.deep(
    'B2.G23',
    'Text left',
    'Patterns of the hand: principal components',
    [
      'This item shows how two numbers can describe a hand with 24 joints.',
      'Collect many postures. Subtract the mean posture q̄. Find the pattern s₁ along which the postures differ most, then s₂, and so on.',
      'We did it with **five** postures of our hand model. The first two patterns explain 93% of the variance. The angles are then wrong by 5.3° on average, instead of 19.5°.',
      'Five postures only show the method.',
    ],
    `PRINCIPAL COMPONENT ANALYSIS
Put the postures as rows into a matrix X, subtract the mean, take the singular value decomposition X = U S V^T. The rows of V^T are the patterns, S² divided by its sum is the share of the variance.

OUR DATA: five postures of the Shadow Hand model, set by hand for the pictures of this lecture: open, power, pinch, tripod, hook. 24 angles. Shares: 67.2, 25.5, 4.5 and 2.8%. Four components explain five postures exactly, whatever they are. So this is an example of the method and no result about hands.

THE STUDY by Santello and others (1998) had real people, 15 angles and many objects: more than 80% with two components.

"WRONG ON AVERAGE" means the root mean square over all angles and postures.

LIMITS
The method is linear: joint angles that depend on each other in a curve need more components. An autoencoder can learn the curve.
Large angles count most. A small angle of the fingertip can decide whether the grasp holds.
Variance is not success: the share that is left out can contain the contact.
Force: a real hand closes further than the object allows, and the fingers stop at contact. This is the virtual spring again.`,
  );
  formula(s, Q + 'pca', ['q̄: mean posture. s: patterns', 'a₁, a₂: the two knobs'], 5.7, 1.35, 7.03, 1.15, { fs: 25, split: 3.7, size: 15 });
  bar(s, ['Pattern 1', 'Pattern 2', 'Pattern 3', 'Pattern 4'], [['Share', [67.2, 25.5, 4.5, 2.8], 't']], 5.7, 2.65, 7.03, 3.5, {
    dir: 'col',
    title: 'Share of the variance (%), five postures of our hand model',
    fmt: '0.0',
    cf: 16,
    df: 17,
    hi: 78,
    gap: 60,
    alt: 'Column chart: 67.2, 25.5, 4.5 and 2.8 per cent for the first four patterns',
  });
  src(s, 'Own calculation, postures set by hand. Study with people: ' + D.cite('santello1998'), 5.7, 6.3, 7);

  // ---------------------------------------------------------------- G24
  s = D.deep(
    'B2.G24',
    'Text left',
    'Where do the limits for contact with people stand?',
    [
      'This item says where the rules for robots that touch people stand today.',
      '**2016:** ISO/TS 15066, for work beside a robot.',
      '**2025:** the limits stand in ISO 10218-2, Annex M. They did not change, reports a paper that compared the texts.',
      'The risk assessment looks at the **whole job**: arm, tool, part, place.',
    ],
    `THE STATE OF THE STANDARD (December 2026)
ISO 10218-1:2025 is about the robot itself, ISO 10218-2:2025 about the application: robot, tool, part, fence, people. We did not read these paid texts. We say only what papers that everybody can read report about them, and we print no values of the standard. Zanella and others (2026): the limits of ISO/TS 15066 stand unchanged in Annex M of part 2. Hartmann and others (2026) describe the other changes. The public table of contents calls the annex informative (E3.G2). In the catalogue of ISO the old specification still stands as published, with the note "to be revised" (search result of December 2026).

TWO CASES (Zanella and others)
Short: under half a second (transient). The limits for force and pressure are two times as high. But not for skull, forehead and face: there the higher limit does not exist. Plan the work so that no part of the robot comes near a head.
Lasting: longer (quasi-static). The lower limit counts. A trapped hand belongs here. It cannot move away, and the motor goes on pressing. A short hit can also turn into a lasting push.

THERE ARE TWO LIMITS for each part of the body: a force and a pressure. A sharp edge reaches the pressure limit long before the force limit. This is why tools for shared work have large, round, soft surfaces.

HOW IS IT CHECKED? With an instrument in place of the person: a spring and a soft layer that behave like the part of the body. It measures force and pressure (guideline of the IFA). If a value is too high, more protection is needed, for example a lower speed that is monitored, and a new measurement. This is work for trained people. Nobody puts a hand or an arm in the way.

A SMALL FORCE ALONE PROTECTS NOBODY: tool, part, edges and the place where a hand can be trapped count as well. Lecture E3 has more.

THE SPRING OF B2.3 IS NO SAFETY FUNCTION. A program error can switch it off. Safety needs parts of the controller that are built and tested for it.`,
  );
  for (const [i, r] of [
    ['Trapped', 'The hand is between tool and table and cannot move away.', 'The motor goes on pressing: the lower limit counts', X.A, md.MdPanTool],
    ['Short hit', 'Less than half a second, and the hand can move away.', 'Twice the value, but **not** for face, skull and forehead', X.S, md.MdSpeed],
  ].entries()) {
    const y = 1.35 + i * 1.75;
    D.card(s, 5.7, y, 7.03, 1.6);
    D.dot(s, 5.95, y + 0.36, 0.88, r[3], '');
    await D.icon(s, r[4], 6.13, y + 0.54, 0.52, 'FFFFFF', r[0]);
    D.txt(s, ['**' + r[0] + '**', r[1], r[2]], { x: 7.1, y: y + 0.08, w: 5.45, h: 1.45, fontSize: 16, valign: 'middle', paraSpaceAfter: 3 });
  }
  key(s, 'Two limits: force **and** pressure. A sharp edge breaks the second one first.', 5.7, 4.95, 7.03, 0.9, 17);
  src(s, H.cites('zanella2026', 'hartmann2026', 'ifa2022_cobots') + ', about ' + H.cites('iso15066-2016', 'iso10218-2-2025'), 5.7, 6.05, 7);

  s = D.deep(
    'B2.G24',
    'Text left',
    'One example: how fast may the hand be?',
    [
      'A robot hits a person’s hand that is free to move. The model: two masses with a spring between them, like “The first touch is a hit”.',
      '**We invented all values. They are not the limits of the standard:** 80 N for a trapped hand, so 160 N for a short hit, a hand of 0.6 kg with 75 N/mm, a robot of 5 kg.',
      'v = 160 / 200.4, rounded down **0.79 m/s**: the speed of robot and hand towards each other.',
      'If the hand is trapped, the same model gives only **0.13 m/s**, without the push of the motors. This looks at the force only and shows for no job that it is safe.',
    ],
    `THE CALCULATION
μ = 1 / (1/0.6 + 1/5) = 0.536 kg. √(μ k) = √(0.5357 × 75,000) = 200.4 Ns/m. v = 160 / 200.4 = 0.798 m/s. An allowed value is rounded DOWN: 0.79 m/s. 75 N/mm = 75,000 N/m.

INVENTED EXAMPLE VALUES: the 80 N, the 0.6 kg and the 5 kg are made up for this calculation. 75 N/mm is the stiffness of one of the instruments that are used for measuring at the hand (IFA). Nobody may use these numbers for a real robot.

THE SPEED is the closing speed: how fast robot and hand come nearer to each other. If the robot moves with 0.5 m/s and the hand comes towards it with 0.5 m/s, it is 1 m/s, and the model gives 200 N, not 100 N.

THE LIGHT PARTNER DECIDES: with a robot mass of 2, 5, 10, 20 kg the speed is 0.85, 0.79, 0.77, 0.76 m/s.

IF THE HAND IS TRAPPED it cannot move away, so it counts like a very heavy body, and the lower limit counts: 80 / √(5 × 75,000) = 0.13 m/s. The motors that go on pressing are not even in this number. And now the mass of the robot matters fully.

WHICH ROBOT MASS? The old specification uses half of the moving mass of the arm plus the load. Zanella and others call the mass of B2.G14 more exact: 3 to 8 kg for the Franka arm, depending on the direction.

WHY SLOWER IN PRACTICE?
The pressure limit: a small contact area reaches it much earlier.
The hand can be trapped.
A face can be in the way: there is no higher limit for a short hit.
A stop needs time.

The limits of the standard go back to a study about the start of pain with 100 healthy adults (Zanella and others). They are no limits for injury, and people differ.`,
  );
  formula(s, Q + 'iso', null, 5.7, 1.35, 7.03, 1.3, { fs: 21 });
  bar(s, ['0.25 m/s', '0.5 m/s', '0.75 m/s', '1.0 m/s'], [['Force', [50, 100, 150, 200], 'a']], 5.7, 2.8, 7.03, 3.15, {
    dir: 'col',
    title: 'Largest force on a free hand (N), invented example, robot 5 kg',
    xt: 'Speed of robot and hand towards each other',
    cf: 15.5,
    df: 17,
    hi: 235,
    gap: 60,
    alt: 'Column chart: 50 newtons at a closing speed of 0.25 metres per second, 100 at 0.5, 150 at 0.75, 200 at 1.0',
  });
  src(s, 'Invented values, own calculation, no replacement for a risk assessment. Model: ' + D.cite('zanella2026'), 5.7, 6.15, 7);

  // ---------------------------------------------------------------- G25
  s = D.deep(
    'B2.G25',
    'Text left',
    'The interval around a success rate',
    [
      'This item helps you to read the tables of papers about robots.',
      'k successes in n attempts. The rate is p̂ = k/n. The interval says which true rates fit to this result.',
      'The simple formula is good for many attempts and middle rates. With 10 of 10 it says “100% ± 0”, which is wrong.',
      'The formula of Wilson works there, too: 10 of 10 fits to every true rate from **72%** to 100%.',
    ],
    `INTERVALS FOR A RATE
THE MODEL: every attempt succeeds with the same probability, and the attempts are independent. In robot tests both are often wrong: 45 attempts can be 9 scenes with 5 repetitions each, and a program trained once with bad luck fails everywhere. Then the true uncertainty is larger than the interval.

WILSON: solve |p̂ − p| = z √(p(1 − p)/n) for p. The middle is pulled towards 50%. Brown, Cai and DasGupta (2001) compared the methods and recommend this one (or the one of Jeffreys) for small n.

VALUES (95%): 7/10: 40 to 89%. 70/100: 60 to 78%. 700/1,000: 67 to 73%. 10/10: 72 to 100%. 21/25: 65 to 94%.

95% MEANS: of many intervals that are made in this way, about 95 of 100 contain the true rate.

NO FAILURE IN n ATTEMPTS: with 95% confidence the failure rate is below about 3/n. To support 99% you need 299 attempts without a failure, for 99.9% 2,995, for 99.99% 29,956.`,
  );
  formula(s, Q + 'rate', ['simple formula'], 5.7, 1.35, 7.03, 1.0, { fs: 21, split: 4.6, size: 15 });
  D.card(s, 5.7, 2.47, 7.03, 1.35);
  D.eq(s, Q + 'wilson', 5.9, 2.47, { fs: 19, w: 6.6, h: 1.35 });
  D.table(
    s,
    [
      ['Result', 'Rate', 'Interval (95%, Wilson)'],
      ['7 of 10', '70%', '40% to 89%'],
      ['10 of 10', '100%', '72% to 100%'],
      ['21 of 25', '84%', '65% to 94%'],
      ['700 of 1,000', '70%', '67% to 73%'],
    ],
    { x: 5.7, y: 4.0, w: 7.03, colW: [2.2, 1.6, 3.23], fs: 16, rowH: [0.44, 0.43, 0.43, 0.43, 0.43] },
  );
  src(s, 'Own calculation. Method: ' + D.cite('brown2001interval'), 5.7, 6.4, 7);

  s = D.deep(
    'B2.G25',
    'Text left',
    'Is robot A better than robot B?',
    [
      '8 of 10 against 6 of 10: suppose both robots are equal and share these 14 successes by chance. Then **63%** of all ways give such a difference or a larger one.',
      '80 of 100 against 60 of 100: 0.3%. Chance alone hardly explains this.',
      'To see a difference between 70% and 80%, each robot needs more than **300** attempts.',
      'Test both in the **same** scenes, in random order, and fix the rules before the test.',
    ],
    `COMPARING TWO ROBOTS
THE TEST: Fisher's exact test, two-sided, for independent attempts. 8/10 against 6/10: p = 0.63. 80/100 against 60/100: p = 0.003. The test keeps the total number of successes fixed (14 of 20) and asks: if they were shared out by chance, how often would the difference be at least as large? The p-value is not the probability that the robots are equal, and 1 − p is not the probability that A is better.

A PUBLISHED TABLE as an exercise: RoboShadow (December 2026), 45 layouts (nine tasks, five layouts each) on a real table with two arms. 21, 20, 12, 5, 4 and 4 successes for six programs. All programs saw the same layouts, so Fisher's test is the wrong one. The right one (McNemar) counts only the layouts where one program succeeded and the other one failed. From the totals we do not know them, but we can calculate the range. 21 against 12: p between 0.004 and 0.16, depending on the overlap. The totals alone cannot decide this. 21 against 4: p below 0.001 in every case, clear. 21 against 20: no difference can be seen. And five layouts of one task are not independent: the true uncertainty is larger.

HOW MANY ATTEMPTS? Calculated for Fisher's test and independent attempts, with 5% error of the first kind and 80% power: 311 for each robot for 70 against 80%, 102 for 50 against 70%, 466 for 90 against 95%. The usual approximate formula gives a little less: 291, 91 and 432 (D2.G23).

A GOOD REPORT NAMES: what counts as success, number of attempts, how the scenes were chosen, who placed the objects, whether a person helped, how many versions were tried before, and the failures.

IN SIMULATION many attempts are cheap. Then the interval is small, and the open question is another one: is the simulation like reality?`,
  );
  D.table(
    s,
    [
      ['A', 'B', 'Chance alone (p)', 'What you may say'],
      ['8 of 10', '6 of 10', '0.63', 'nothing yet'],
      ['16 of 20', '12 of 20', '0.30', 'nothing yet'],
      ['40 of 50', '30 of 50', '0.05', 'perhaps, test again'],
      ['80 of 100', '60 of 100', '0.003', 'hardly by chance'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.35, 1.35, 1.78, 2.55], fs: 15.5, rowH: [0.5, 0.52, 0.52, 0.52, 0.52] },
  );
  bar(s, ['50% and 70%', '70% and 80%', '90% and 95%'], [['Attempts', [102, 311, 466], 't']], 5.7, 4.1, 7.03, 2.2, { title: 'Attempts for each robot to see the difference', cf: 15, df: 16, hi: 520, gap: 45, alt: 'Bar chart: 102 attempts for 50 against 70 per cent, 311 for 70 against 80, 466 for 90 against 95' });
  src(s, 'Own calculation, independent attempts (Fisher; 5% error, 80% power). In the notes: ' + D.cite('zhang2026roboshadow'), 5.7, 6.45, 7);

  await D.save(path.join(__dirname, '../decks/B2_2_What_Changes_at_Contact.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
