// A4, part 2: "Strong and gentle"
//   node A4/A4_part2_deck.js      builds decks/A4_2_Strong_and_Gentle.pptx
// Numbers and charts: A4_part2_numbers.py (writes A4_part2_numbers.json). Pictures: see the "made by" comments and README.md.
const fs = require('fs'),
  path = require('path');
const NAME = 'Strong and gentle';
const H = require('../lib/head.js')('A4', NAME, 2, 'A4_part2_title_picture.jpg');
const { D, pres, X, A, G, S, opener, cites, src, lines, big, HX } = H;
const Q = JSON.parse(fs.readFileSync(path.join(__dirname, 'A4_part2_numbers.json'), 'utf8'));
const bars = (s, title, labels, values, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, Array.isArray(values[0]) ? values.map((v, i) => ({ name: o.names[i], labels, values: v })) : [{ name: title, labels, values }], {
    x, y, w, h,
    barDir: o.dir || 'bar',
    chartColors: o.cols || [o.col || HX.s],
    barGapWidthPct: 45,
    ...D.chartFonts,
    catAxisLabelFontSize: o.fs || 16,
    catAxisLabelColor: X.INK,
    ...((o.dir || 'bar') === 'bar' ? { catAxisOrientation: 'maxMin' } : {}),
    valAxisHidden: true,
    valGridLine: { style: 'none' },
    valAxisMinVal: 0,
    valAxisMaxVal: o.hi || Math.max(...values.flat()) * 1.16,
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || 'General',
    dataLabelFontSize: o.lfs || 16,
    dataLabelFontBold: true,
    showLegend: !!o.names,
    ...(o.names ? { legendPos: 'b', legendFontSize: 14, legendColor: X.INK } : {}),
    showTitle: true,
    title,
    titleFontSize: 15,
    titleColor: X.INK,
    ...(o.xt ? { showCatAxisTitle: true, catAxisTitle: o.xt, catAxisTitleFontSize: 13, catAxisTitleColor: X.G } : {}),
    altText: o.alt,
    objectName: title,
  });
// one formula and its words in a card, in the right column of the layout "Text left"
const formula = (s, eq, text, y, h, o = {}) => {
  D.card(s, 5.7, y, 7.03, h);
  const k = text ? o.split || 3.0 : 7.03;
  D.eq(s, 'A4_part2_eq_' + eq, 5.8, y, { fs: o.eq || 24, w: k - 0.2, h });
  if (text) D.txt(s, text, { x: 5.7 + k + 0.1, y, w: 7.03 - k - 0.3, h, fontSize: o.fs || 15.5, valign: 'middle', paraSpaceAfter: 4 });
};
const key = (s, text, y, h, fs = 18) => {
  D.card(s, 5.7, y, 7.03, h);
  D.txt(s, text, { x: 5.95, y, w: 6.55, h, fontSize: fs, valign: 'middle' });
};
// a row of cards with a large number: [title, number, words, colour]
const cards = (s, list, y, h, o = {}) => {
  const n = list.length,
    w = (12.13 - 0.24 * (n - 1)) / n;
  list.forEach((r, i) => {
    const x = 0.6 + i * (w + 0.24);
    D.card(s, x, y, w, h);
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.14, w: w - 0.5, h: 0.42, fontSize: o.f0 || 19, bold: true });
    D.txt(s, r[1], { x: x + 0.25, y: y + 0.6, w: w - 0.5, h: 0.85, fontSize: o.f1 || 42, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.25, y: y + 1.52, w: w - 0.5, h: h - 1.62, fontSize: o.f2 || 17 });
  });
};

// a number and its unit stay on one line
const nb = (t) =>
  typeof t === 'string'
    ? t.replace(/(\d) (?=(?:A|V|W|Nm|N|m|mm|cm|kg|g|s|ms|Hz|bar|kPa|rad|°C|m\/s|kJ|%)(?![\w]))/g, '$1\u00a0')
    : Array.isArray(t)
      ? t.map(nb)
      : t;
for (const k of ['slide', 'deep', 'txt']) {
  const f = D[k];
  D[k] = (...a) => f(...a.map(nb));
}
const table = D.table;
D.table = (s, rows, o) => table(s, nb(rows), o);

(async () => {
  let s;
  // ════════════════════════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    [
      'Introduction to Robotics, lecture A4, part 2',
      'Soft joints, muscles of oil and air, hands, and clever bars',
      'Adana Alparslan Türkeş Science and Technology University',
    ],
    `WELCOME (2 min)
The picture shows a robot hand that holds an egg. It was rendered from the 3D model of a real product, the Shadow Hand. The teal parts are the fingertips.

Ask: "What is more difficult for a robot: to lift 100 kilograms or to hold an egg?" Let the class vote, and vote again at the end.

HOW A4 IS DIVIDED
Part 1 was about force: motors, drivers, gears, and one complete calculation (A4.1 to A4.4).
Part 2, this deck: what a robot needs so that it can touch things without breaking them, or itself (A4.5 to A4.8).

TWO LAYERS
The main slides need only school maths and four words from part 1: force, torque, current, gear. The violet buttons lead to "Go deeper" at the end: impact, series elastic joints, hydraulics, slip control, closed linkages, parallel robots. In class, use them only when somebody asks.

Every topic is its own PowerPoint section and can be hidden or moved. The exercise belongs to A4.7.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for today',
    null,
    `QUESTIONS (2 min)
Total: about 175 minutes. Opening 14, A4.5 32, A4.6 28, A4.7 38, A4.8 36, exercise and take-home sentences 14, the quiz 12. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the opening, A4.5 and A4.6 (about 75 minutes), then A4.7, A4.8, the exercise and the quiz (about 100 minutes).

SHORT VERSION (about 80 minutes): the opening; in A4.5 the three feet, the spring and the table; in A4.6 the finger without a joint and the last table; A4.7 without the hands and the cases; in A4.8 the counting and the leg; the exercise.

LINKS: A4.5 needs the slide on the heavy rotor from part 1 (A4.3). A4.7 prepares lecture D1, where we ask WHERE to grasp. Today we ask with what, and how hard.`,
  );
  H.roadmap(s, [
    ['A4.5', 'Can a motor feel?', 'Hard and soft landings, small gears, a spring inside the joint', '32 min', X.A],
    ['A4.6', 'What if the muscle has no motor?', 'Oil, air, and fingers made of rubber', '28 min', X.S],
    ['A4.7', 'How does a robot hold an egg?', 'Friction, suction, hands, and a reflex', '38 min', X.T],
    ['A4.8', 'How many motors does a machine need?', 'Bars and pins, counted. A leg that walks with one motor', '36 min', X.G],
  ]);
  D.txt(s, '**This week in simulation:** a hand lifts a paper cup, an egg, wood, glass and steel. Find one rule for all five.', { x: 0.6, y: 5.8, w: 12.1, h: 0.5, fontSize: 17 });

  D.courseMap(
    'A4',
    `COURSE MAP (1 min)
Part 2 closes A4. The soft joint returns when an arm works by force (B2.3) and when a robot walks. Grippers return in grasping (D1), touch and contact get their own lecture (B3). The six legs return as the delta robot in B2.

What the reader needs from before: gear and reflected inertia (A4.3), the encoder (A3), springs and friction from school. Everything is repeated in one sentence when it is used.`,
  );

  // animation made by A4/A4_part2_more_figures.py, part "springs"
  s = D.slide(
    'Text left',
    'One millimetre too far',
    [
      'A robot shall put its finger on a table. The table is **1 millimetre higher** than in the plan of the robot, so the finger is pressed against it.',
      'How strong is the push? That depends on the **stiffness**: how many newtons are needed to bend something by one millimetre.',
      'A thick steel spring is stiff. A thin wire spring is soft. A robot arm is a spring too, only a very stiff one.',
    ],
    `STIFFNESS (4 min)
Let the animation run twice. The three hands move down by the same millimetre (drawn much larger than it is). Only the springs are different.

The formula of a spring: force = stiffness x distance. Read it with the numbers: 300 N/mm x 1 mm = 300 N. 3 N/mm x 1 mm = 3 N.

DEMONSTRATION: press a ball pen on the table, first on its hard end, then on the spring button. The button gives way, and the force stays small.

Newton, a reminder from part 1: 1 N is about the weight of 100 g.

Ask: "Is an error of one millimetre realistic?" Yes. An object is rarely exactly where it was yesterday, and a camera is not perfect either.`,
  );
  await H.fig(s, G + 'A4_part2_intro_springs.gif', 'Animation: three springs of different stiffness are pressed by one millimetre; the hard one pushes with 300 newtons, the medium one with 3, the soft one with 0.3');
  formula(s, 'kx', ['**F** force, **k** stiffness, **x** how far it is pressed', 'The same millimetre, three very different forces.'], 5.1, 1.45, { eq: 28, split: 2.7 });

  s = D.slide(
    'Text top',
    'The same mistake, three robots',
    ['Three robots make the same mistake of one millimetre. The numbers are typical sizes, not measurements of a certain product.'],
    `THREE ROBOTS (3 min)
STIFF ARM: 300 newtons. That is the weight of a child of 30 kg. The table gets a dent.
ARM WITH A SPRING IN THE JOINT: 3 newtons. A light touch.
SOFT FINGER: 0.3 newtons, like a letter that lies on the table.

WHY ARE MOST FACTORY ROBOTS STIFF? Because stiff is precise. A soft arm hangs down under its own weight and lands somewhere near the target. Welding and milling need stiffness, touching needs softness.

HUMANS CAN DO BOTH. Demonstration: hold out your arm, a neighbour presses on the hand. First relax, then tense all the muscles. The same arm is much stiffer now. A robot can do something similar with software, this is called impedance control (B2.3).

Ask: "What else could we change instead of the stiffness?" The error: better sensors, a better map. Both ways are used. This lecture is about the softness.`,
  );
  cards(
    s,
    [
      ['Stiff factory arm', '300 N', 'like a child of 30 kg standing on the table', X.A],
      ['Arm with a spring in the joint', '3 N', 'like three bars of chocolate', X.T],
      ['Soft rubber finger', '0.3 N', 'like a letter', X.S],
    ],
    1.95,
    2.9,
    { f1: 46, f2: 18 },
  );
  D.txt(s, 'Two ways out: make the **error** smaller, with better sensors. Or make the **stiffness** smaller. Today is about the second way.', { x: 0.6, y: 5.2, w: 12.1, h: 0.9, fontSize: 20 });

  // picture made by A4/A4_part2_more_figures.py, part "things"
  s = D.slide(
    'Text top',
    'Five things for one hand',
    ['These five things stay with us today. One robot hand shall lift them all, without a drop and without a crack. In the exercise you try three rules for its force.'],
    `THE RUNNING EXAMPLE (2 min)
Introduce the five things once, and well. The same masses and limits stand in the slides, in the exercise and in the book.

The values are invented, but plausible. "Breaks above" means the force of each finger, not the weight. With exactly this force the thing is still fine.

A surprise for many: an egg stands much more than a paper cup. Its shell is a dome. A thin cup folds.

Ask for a guess and write it on the board: "Is there one force that is right for all five?" We answer it after the exercise.`,
  );
  await D.fit(s, A + 'A4_part2_intro_things.png', 0.6, 2.05, 12.13, 3.74, 'Five objects with their mass and the force above which they break: paper cup 200 grams and 5 newtons, egg 60 grams and 25, wooden block 800 grams and 300, glass bottle 500 grams and 60, steel block 3 kilograms and 2000 newtons');
  D.txt(s, 'The question of today: **how hard should the hand press?**', { x: 0.6, y: 5.98, w: 12.1, h: 0.5, fontSize: 20 });
  src(s, 'Masses and limits as in the exercise. Invented, but plausible.');

  // ════════════════════════════════════════════════ A4.5
  D.section('A4.5 Joints that feel', 'A4.5');

  // animation made by A4/A4_part2_title_picture_and_opener_animations.py
  s = opener(
    'A4.5',
    'Can a motor feel?',
    ['A robot dog lands on hard ground, many times per minute. Its joints must be strong, and they must give way at the right moment.'],
    'About 32 minutes',
    `Transition slide (1 min).
The jumping dog is a 3D model of the Unitree Go2, moved by hand for this slide. It is not a physics simulation.

Ask: "What do you do with your knees when you jump from a wall?" You bend them. If you land with stiff legs, it hurts. A robot with stiff joints would damage its gears.`,
  );
  await D.fit(s, G + 'A4_part2_slide04_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot dog crouches, jumps and lands');

  // picture made by A4/A4_part2_animations_compliance_hydraulics_air.py, part "impact"
  s = D.slide(
    'Text left',
    'Which foot hits the floor hardest?',
    [
      'A foot of a robot moves down with 1 metre per second. The floor is a little higher than expected. In the first thousandths of a second no program can react.',
      'Behind each foot turns the small rotor of a motor. A gear makes it feel heavier, by the ratio times itself (A4.3). Behind 100 : 1 it feels like **50 kg**, behind 6 : 1 like **0.2 kg**.',
      'The third foot has the large gear and a spring in between.',
    ],
    `THE QUESTION (3 min)
Repeat the idea of part 1 in one sentence: behind a gear, the rotor of a motor feels heavier, by the ratio multiplied by itself. Here 100 x 100 against 6 x 6, that is 278 times. The rotor is the one of the delivery robot, felt at the end of a lever of 10 cm.

Let everybody write down an order, from the hardest to the softest hit. Then vote. Many people put the third foot in the middle, because 50 kg are still behind it.

Do not explain yet. The next slide shows the result.`,
  );
  await H.fig(s, A + 'A4_part2_topic5_feet.png', 'Three feet above the floor: with a gear of 100 to 1 and 50 kilograms behind the foot, with a gear of 6 to 1 and 0.2 kilograms, and with a gear of 100 to 1 and a spring');
  key(s, '**Predict first.** Write down an order: hardest hit, second, softest. How many times harder is the first than the last?', 3.95, 1.5, 20);

  // animation made by A4/A4_part2_animations_compliance_hydraulics_air.py, part "impact"
  s = D.slide(
    'Text left',
    'Light parts first, heavy parts behind a spring',
    [
      '**Large gear, stiff:** all 50 kg hit the floor.',
      '**Small gear:** hardly any mass is behind the foot. The hit is almost eight times smaller.',
      '**Large gear and spring:** the light foot stops alone. The heavy rotor comes later, and the spring catches it gently.',
      'A car does the same: tyre, spring, and only then the heavy body.',
    ],
    `THE RESULT (4 min)
Our own simulation of a foot of 0.5 kg, a floor with a rubber sole of 400 newtons per millimetre, the rotor of part 1 and a spring of 5 newtons per millimetre. After 3 milliseconds the controller notices the contact and brakes with full motor torque.

The damping of floor and sole is 8 percent of the critical damping for each foot. With one and the same damper of 72 N s/m for all three, the forces are 3,922, 475 and 416 N: the same order.

Highest forces: 3,600 N, 469 N, 416 N. The largest hit is 7.7 times the second one and 8.7 times the third.

Point at the curves. Orange: high and long, the motor cannot stop its own rotor. Teal: short. Violet: a short first hit from the light foot, then a gentle push of the spring of at most 155 N, while the motor comes to rest.

Ask: "What would help the first foot without new hardware?" Move more slowly. At half the speed the hit is about half (1,630 N). Robots near people are slowed down for this reason, and it costs time.

LINK TO LEARNING: when a program learns to walk, it often gets minus points for hard contacts, so it learns to put the feet down softly. But the first milliseconds belong to the mechanics.`,
  );
  await H.fig(s, G + 'A4_part2_slide05_topic5_impact.gif', 'Animation: three feet hit the floor; the stiff one with the large gear makes 3600 newtons, the one with a small gear 469, the one with a spring 416');
  big(s, 5.7, 5.22, 2.25, '3,600 N', 'large gear, stiff', X.A, 1.2);
  big(s, 8.09, 5.22, 2.25, '469 N', 'small gear', X.S, 1.2);
  big(s, 10.48, 5.22, 2.25, '416 N', 'large gear and spring', X.T, 1.2);
  src(s, 'Own simulation: foot 0.5 kg, floor with sole 400 N/mm, spring 5 N/mm.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A4.G11', 'The hit, calculated');

  // picture made by A4/A4_part2_more_figures.py, part "ring"
  s = D.slide(
    'Text left',
    'A small gear needs a strong motor',
    [
      'A small gear saves the foot, but it also multiplies the torque less. So the motor itself must be stronger.',
      'The torque is made in a thin ring of copper and magnets. Make this ring **wider**: the weight stays the same, but the force acts further outside.',
      'A wide, flat motor with a small gear is called a **quasi-direct drive**. Many robot dogs are built like this.',
    ],
    `WIDE MOTORS (3 min)
Both rings in the picture have the same thickness and the same weight: 40 x 60 = 80 x 30. The push on each square centimetre is the same. The second ring has twice the lever, so it makes twice the torque. 1 Nm and 2 Nm are an example.

It is the door of part 1 again: the same force, further from the axis.

"Quasi" means "almost". A direct drive has no gear at all. Here one small gear stage stays.

WHAT IT COSTS: to hold a load without moving, the motor needs more current than a motor with a large gear, and current makes heat (A4.1). That is why robot dogs like to stand with nearly straight legs.

Ask: "Why is a wide motor bad for a finger?" There is no room. Hands use thin motors with large gears, or strings.

Examples: the Cheetah robots of MIT and Solo, both on the next slide. The robot dog ANYmal took the other way, with springs.`,
  );
  await H.fig(s, A + 'A4_part2_topic5_ring.png', 'Two rings of coils with the same weight: a narrow long one with 1 newton metre and a wide flat one with 2 newton metres', {
    key: 'Twice the radius, the same copper: **twice the torque**.',
    src: `Own drawing, thin rings compared. Idea and measured data: ${cites('wensing2017')}.`,
  });
  D.deeper(s, 'A4.G12', 'Why a wide motor');

  // picture made by A4/A4_part1_pictures_chart_data_and_recording.py, part "png"
  s = D.slide(
    'Text left',
    'Two joints that were built this way',
    [
      'At MIT a group built the **Cheetah** robots. For the second one they made their own wide motor, with the gear inside.',
      'A group of several universities built **Solo**, a small robot dog that anybody may copy. Its motor comes from model aircraft, most parts from a 3D printer.',
      'Solo weighs 2.2 kg. Its hips stand 24 cm above the floor, and in a jump they reached 65 cm.',
    ],
    `TWO EXAMPLES (3 min)
MIT CHEETAH: The first one had a motor from a catalogue. The second one: gear 5.8 : 1, one planetary stage inside the motor. In running, the foot is on the ground for less than a tenth of a second, and the legs push with more than 450 N. The motor of the second Cheetah reaches about 27 Nm for each kilogram when its iron is magnetically saturated, the catalogue motor of the first one 9. Both values are for the motor alone, without gear and housing. Saturated means: from here on, each additional ampere brings less and less torque. The later Mini Cheetah was the robot that could do a backflip.

SOLO: gear 9 : 1 with two toothed belts, 150 g for the whole joint, 2.7 Nm at 12 A. All plans are open.

The picture is our own drawing from part 1: the wide cup with magnets, the coils, and the small gear that fits inside.

Compare with the servo of the TurtleBot3 from part 1: 57 g and 1.4 Nm. For each kilogram that is even more torque. But nobody can push this servo by hand, because its gear ratio is above 250.

Ask: "Why is an open plan good for research?" Everybody can repeat the experiment.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.5);
  await D.fit(s, A + 'A4_part1_slide12_topic1_act.png', 6.0, 1.45, 6.4, 2.3, 'Exploded view of a flat motor with a small planetary gear');
  D.table(
    s,
    [
      ['', 'MIT Cheetah 2', 'Solo'],
      ['**Gear**', '5.8 : 1, planets', '9 : 1, toothed belts'],
      ['**Motor**', 'own design, very wide', 'from model aircraft'],
      ['**Remarkable**', 'pushes with more than 450 N', 'one joint weighs 150 g'],
    ],
    { x: 5.7, y: 4.05, w: 7.03, colW: [1.63, 2.8, 2.6], fs: 17, rowH: [0.48, 0.58, 0.58, 0.58] },
  );
  src(s, `Sources: ${cites('wensing2017', 'grimminger2020')}. Own drawing.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The current tells how hard you push',
    [
      'Current makes torque (A4.1). This also works backwards.',
      'Push against a leg that shall hold still. The motor needs **more current** to resist, and the driver measures this current all the time.',
      'Solo needs 1 ampere for 0.225 Nm at the joint. So 4 amperes hold **0.9 Nm**. At the end of a leg of 10 cm this is a push of 9 newtons.',
    ],
    `THE MOTOR AS A SENSOR (3 min)
Do the calculation of Solo with the class. Torque constant of the motor K = 0.025 Nm/A, gear G = 9: 0.025 x 9 = 0.225 Nm for each ampere at the joint. 4 A x 0.225 = 0.9 Nm. In the other direction: 0.45 Nm need 2 A.

DEMONSTRATION: hold your arm out and let somebody put a book on your hand. You feel the weight with the effort of the muscles, although your eyes are closed.

FROM TORQUE TO FORCE: divide by the lever. 0.9 Nm / 0.1 m = 9 N, for a push at a right angle to the leg. The current also carries the weight of the leg and its own movement. A robot calculates these parts and subtracts them.

The authors of Solo write that the current alone is enough to control the torque of the leg. The robot has no force sensor in its joints. For the exact moment of contact it has a small switch in the foot.

Ask: "What must be true, so that the current shows the push at all?" The push must arrive at the motor. Between them lies the gear. Next slide.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.6);
  D.eq(s, 'A4_part2_eq_joint', 5.85, 1.35, { fs: 34, w: 6.7, h: 1.6 });
  H.rows(
    s,
    [
      ['K', 'torque constant. Solo: 0.025 Nm per ampere', X.INK],
      ['I', 'current that the driver measures', 'B9770E'],
      ['G', 'gear ratio. Solo: 9', X.INK],
    ],
    5.7, 3.12, 7.03, 0.6, 0.1, 0.95, { f1: 22, f2: 17 },
  );
  key(s, 'The motor is a muscle and **a sensor** at the same time.', 5.3, 0.95, 20);
  src(s, `Values of Solo: ${cites('grimminger2020')}. Friction and weight of the leg not included.`, 5.7, 6.45, 7.03);

  s = D.slide(
    'Text left',
    'Friction hides a light push',
    [
      'Between your hand and the motor lies the gear, and gears have **friction**.',
      'In the chart somebody pushes and pulls at a joint. With a small gear the current follows the hand closely.',
      'With a large gear the friction holds a light push. The current does not change until the push reaches 4 Nm. When the hand lets go, it still shows a wrong value.',
    ],
    `FRICTION IN THE GEAR (3 min)
Our own small simulation with a simple friction model. Friction as seen at the joint: 0.3 Nm for the small gear, 4 Nm for the large one. These numbers are assumptions, the shape of the curves is typical.

Read the chart: at 2 seconds the real push goes through zero. The orange curve still shows 4 Nm.

DEMONSTRATION: push a bicycle slowly, while a friend holds the wheel. He feels you at once. Then pull the brake: he feels nothing until you push hard.

SO, FOR A LARGE GEAR: put the torque sensor behind the gear, on the side of the arm. The sensor sees the push before the friction does. The light arms of the German research centre DLR work like this. We saw such sensors in A3.7.

LINK TO LEARNING: in many research set-ups a person moves a small arm by hand, and a second arm copies the movement. The small arm must be easy to push, or the recorded examples are bad.`,
  );
  lines(
    s,
    Q.feel.t,
    [
      ['Real push', Q.feel.real, 'i'],
      ['Shown by the current, small gear', Q.feel.g6, 's'],
      ['Shown by the current, large gear', Q.feel.g100, 'a'],
    ],
    5.7, 1.35, 7.03, 4.05,
    { title: 'Torque at the joint (Nm)', xt: 'Time (s)', xu: 1, xf: '0', x1: 4, lo: -15, hi: 15, unit: 5, alt: 'Line chart: a real push of up to 12.5 newton metres back and forth; the small gear follows closely, the large gear reacts late; on the way up it shows 4 newton metres less, on the way back 4 more' },
  );
  key(s, 'Small gear: **the current shows the push.** Large gear: put a sensor behind the gear, or a spring.', 5.5, 0.95);
  src(s, `Own simulation. Torque sensors behind the gear: ${cites('albu2007')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'A4.G13', 'Feeling through a gear');

  // animation made by A4/A4_part2_animations_compliance_hydraulics_air.py, part "sea"
  s = D.slide(
    'Text left',
    'Put a spring in the joint, on purpose',
    [
      'The second idea sounds strange: build a **spring** between the gear and the arm. The motor winds it up, and the spring moves the arm. This is called a **series elastic actuator**.',
      'The arm in the animation lies on a block. The motor turns on, the arm cannot follow, and the spring is bent.',
      'A hit from outside bends the spring first. The gear has time to give way.',
    ],
    `THE SPRING IN THE JOINT (3 min)
Let the animation run twice. First look only at the orange disc and the black arm. While the arm moves freely, both turn together. On the block the arm stops, the motor turns 24 degrees further, and the two springs are bent.

"Actuator" is the general word for everything that moves a robot: motor, muscle, cylinder.

HISTORY: published in 1995 by Gill Pratt and Matthew Williamson at MIT, under the title "Series elastic actuators". The walking robot ANYmal of ETH Zurich has such a spring in each of its twelve joints.

BODY COMPARISON: the Achilles tendon is a spring between muscle and foot. Jump ten times on the spot without a pause, then ten times with a pause in the crouch. The second way is harder, because the tendon cannot give its energy back.`,
  );
  await H.fig(s, G + 'A4_part2_slide08_topic5_sea.gif', 'Animation: a motor turns an arm through two springs; when the arm lies on a block, the springs bend and two angle sensors show the difference', {
    key: 'Factory builders avoid soft joints. Here the softness is **wanted**.',
    src: `Idea: ${cites('pratt1995')}. Used in ANYmal: ${cites('hutter2016')}.`,
  });

  s = D.slide(
    'Text left',
    'The spring measures the torque',
    [
      'Measure the angle on both sides of the spring. The difference tells **how far the spring is bent**.',
      'A spring that is bent by twice the angle pushes with twice the torque. So two cheap angle sensors and one spring measure the torque.',
      'To control the torque, the motor turns until the spring is bent by the right angle. That is easy.',
    ],
    `A TORQUE SENSOR MADE OF A SPRING (3 min)
Calculate with the class. The stiffness of a joint is given in Nm per radian. 1 radian is about 57 degrees.
BOTH angles are measured behind the gear, at the two ends of the spring. The motor itself turns much more: with a gear of 100 it makes 100 x 24 degrees.
Motor side 24 degrees, arm side 0 degrees: difference 24 degrees = 0.42 rad. 40 Nm/rad x 0.42 rad = 16.8 Nm. The animation shows 17.

WHY IS THIS EASIER THAN A STIFF JOINT? An angle sensor has small steps. With 4,096 steps per turn, one step is 0.09 degrees. Behind our spring this is 0.06 Nm. In a stiff joint of 10,000 Nm/rad the same step would be 15 Nm: the measurement would be useless.

So a soft spring turns the difficult problem "exact force" into the easy problem "exact angle".

Ask: "What do we lose?" The arm swings. Next slide.`,
  );
  formula(s, 'sea', null, 1.35, 1.5, { eq: 30 });
  D.txt(s, '**T** torque in the spring, **k** its stiffness, **θ** the two angles behind the gear', { x: 5.7, y: 2.92, w: 7.03, h: 0.4, fontSize: 16, align: 'center' });
  D.table(
    s,
    [
      ['Example', ''],
      ['Angle at the gear side', '24°'],
      ['Angle of the arm', '0°'],
      ['The spring is bent by', '24° / 57.3° = 0.42 radian'],
      ['Stiffness of the spring', '40 Nm for each radian'],
      ['**Torque**', '**40 × 0.42 = 17 Nm**'],
    ],
    { x: 5.7, y: 3.45, w: 7.03, colW: [3.6, 3.43], fs: 17.5, rowH: 0.48 },
  );
  D.deeper(s, 'A4.G14', 'Controlling with a spring');

  s = D.slide(
    'Text left',
    'A joint with a spring swings',
    [
      'Both joints get the same order: turn by 30 degrees. The stiff joint is there after a tenth of a second.',
      'The joint with the spring goes too far and swings back and forth, like a weight on a rubber band. After one second it still swings.',
      'A good program can calm the swinging. But quick orders stay difficult, because **the spring passes slow movements on and weakens quick ones**.',
    ],
    `WHAT THE SPRING COSTS (3 min)
Our own simulation. The motor side follows the order within about a tenth of a second and without a swing. The arm hangs on a spring and swings 3.5 times per second, with little friction. It reaches 47 degrees instead of 30, and needs 1.2 seconds until it stays within 1 degree. The stiff joint needs 0.12 seconds.

Ask: "Who remembers this from lecture A3?" A spring is a low-pass filter (A3.3): slow changes pass, quick ones do not. Good against hits, which are quick. Bad for quick orders.

DEMONSTRATION: a pen on a rubber band. Move your hand slowly: the pen follows. Move it quickly: the pen stays where it is or swings wildly.

A NICE RECIPE for those who know the frequency: send the order in two parts, the second one half a swing later. It cancels the swing of the first one. Crane drivers do it by feeling. A4.G14 calculates it.`,
  );
  lines(
    s,
    Q.step.t,
    [
      ['Stiff joint', Q.step.stiff, 'a'],
      ['Joint with a spring', Q.step.sea, 't'],
      ['Order', Q.step.t.map(() => 30), 'g'],
    ],
    5.7, 1.35, 7.03, 4.15,
    { title: 'Angle of the arm (degrees)', xt: 'Time (s)', xu: 0.2, x1: 1.4, lo: 0, hi: 50, unit: 10, alt: 'Line chart: the stiff joint reaches 30 degrees after 0.1 seconds, the elastic joint goes to 47 degrees and swings for more than a second' },
  );
  key(s, '**Soft spring:** softer hits, and it feels a light touch. **Hard spring:** quick and exact.', 5.6, 0.85);
  src(s, 'Own simulation, without any correction for the spring.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A4.G14', 'Controlling with a spring');

  s = D.slide(
    'Title only',
    'Three ways to a joint that feels',
    null,
    `SUMMARY OF A4.5 (3 min)
Cover the last row and ask which robots belong to which column.

A fourth column is missing: the ordinary factory arm. Stiff, exact, without any feeling for the outside. For welding cars it is the right choice.

QUESTION FOR THE CLASS: "You build a robot that washes the back of an old person. Which column?" There are good arguments for each of the three. The order of the questions is important: How bad is a hit? How exact must it be? How long must it hold a load?

LINK TO LEARNING: a simulator treats a motor as a perfect source of torque. For a small gear this is nearly true. For the joints of ANYmal, with gear and spring, it is not. Hwangbo and colleagues (2019) let a neural network learn the behaviour of the joint first, and used it inside the simulator.`,
  );
  D.table(
    s,
    [
      ['', 'Small gear', 'Spring in the joint', 'Large gear, torque sensor'],
      ['**It feels with**', 'the motor current', 'the bend of the spring', 'a sensor behind the gear'],
      ['**A hard hit**', 'little mass behind it', 'the spring softens it', 'dangerous for the gear'],
      ['**Exact position**', 'medium', 'low, it swings', 'high'],
      ['**Holding a load**', 'needs much current', 'easy, with a large gear', 'easy'],
      ['**Example**', 'robot dogs like Solo', 'ANYmal', 'arms that work with people'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.43, 3.1, 3.2, 3.4], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, 'There is no winner. Ask first: **how bad is a hit, how exact must it be, how long must it hold?**', { x: 0.6, y: 5.6, w: 12.1, h: 0.6, fontSize: 19 });
  src(s, `Examples: ${cites('grimminger2020', 'hutter2016', 'albu2007')}.`);

  // ════════════════════════════════════════════════ A4.6
  D.section('A4.6 Oil, air and rubber', 'A4.6');

  // animation made by A4/A4_part2_title_picture_and_opener_animations.py
  s = opener(
    'A4.6',
    'What if the muscle has no motor?',
    ['Excavators move with oil. Factory machines hiss with air. And some robots have no bones at all.'],
    'About 28 minutes',
    `Transition slide (1 min).
The arm on the slide has no joints and no bones, like the arm of an octopus or the trunk of an elephant. Drawn for this course.

Ask: "How many joints does the arm of an octopus have?" None, or infinitely many: it can bend at every place.`,
  );
  await D.fit(s, G + 'A4_part2_slide11_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a soft arm with suckers bends, curls and stretches');

  // animation made by A4/A4_part2_animations_compliance_hydraulics_air.py, part "hyd"
  s = D.slide(
    'Text left',
    'Oil: a lever made of liquid',
    [
      '**Pressure** is a force that is spread over an area. Press on a small piston, and the pressure is the same everywhere in the oil.',
      'Under a large piston it pushes on a larger area, so the force is larger. The large piston moves less far. It is a gear without teeth.',
      'Muscles of oil are called **hydraulic**. The pump can stand far away, only a hose goes to the joint.',
    ],
    `HYDRAULICS (3 min)
The animation: the areas are 1 to 6. 100 N on the left hold 600 N on the right. The left piston moves six times as far.

DEMONSTRATION: two syringes of different size, connected by a tube full of water. Two students push against each other. The one with the small syringe wins.

EVERYDAY: the brake of a car. Your foot moves the small piston, and the large ones press on the brake discs.

WHY DOES OIL NOT GIVE WAY? A liquid can hardly be squeezed. Close the valve, and the cylinder stands still under its load without using energy. An electric motor needs current to hold, or a brake.

Ask: "What do we pay for the larger force?" The way. As with every gear.`,
  );
  await H.fig(s, G + 'A4_part2_slide12_topic6_hyd.gif', 'Animation: a small piston goes down a long way, a large one goes up a little, with six times the force');
  formula(s, 'press', ['**F** force, **p** pressure, **A** area of the piston', 'Six times the area, six times the force.'], 5.1, 1.45, { eq: 28, split: 2.7 });

  // picture made by A4/A4_part2_more_figures.py, part "van"
  s = D.slide(
    'Text left',
    'What 200 bar means',
    [
      'Pressure is measured in **bar**. At 1 bar every square centimetre is pushed with 10 newtons, the weight of a bottle of water of 1 litre.',
      'At 200 bar every square centimetre is pushed with 2,000 newtons.',
      'A piston 4 centimetres wide has a radius of 2, so its area is π × 2 × 2 = 12.6 square centimetres. It pushes with about 25,000 newtons. That is a loaded van.',
    ],
    `200 BAR (3 min)
Calculate with the class. The piston is 4 cm wide, so its radius is 2 cm. Area = 3.14 x 2 cm x 2 cm = 12.57 cm2. Force = 12.57 x 2,000 N = 25,100 N. Divided by 9.81: 2,560 kg, about 2.5 tonnes.

200 bar is a common pressure for hydraulic machines. A bicycle tyre has about 4 to 8 bar.

In units of physics: 1 bar = 100,000 pascals, 200 bar = 20 million pascals.

SAFETY, seriously: a thin jet of oil at this pressure goes through the skin. Never look for a leak with the hand.

Ask: "Which electric motor from part 1 could do the same?" With a large gear and a screw it is possible, but the drive becomes much larger than this cylinder.`,
  );
  await H.fig(s, A + 'A4_part2_topic6_van.png', 'A cylinder with a piston 40 millimetres wide lifts a van of 2.5 tonnes with oil at 200 bar', {
    key: '12.6 × 2,000 N ≈ **25,000 N**, from a piston as wide as a table tennis ball.',
  });
  D.deeper(s, 'A4.G15', 'Oil and air in numbers');

  s = D.slide(
    'Title only',
    'Why did the jumping robot leave the oil?',
    null,
    `ATLAS (3 min)
For years the hydraulic Atlas of Boston Dynamics was the best-known walking robot: parkour, somersaults, dancing. In April 2024 the company showed a last video of it and then presented a new Atlas that is completely electric.

Show both videos if the internet works. The titles are "Farewell to HD Atlas" and "All New Atlas". In the first one you see oil squirt out at some places. The company shows its own failures.

THE VALVE: the pump of a hydraulic robot makes one pressure for all joints. A valve in front of each joint lets through only what this joint needs. The rest becomes heat. A4.G15 calculates an example: a joint that needs 50 of 200 bar uses a quarter of the energy.

The company writes that the electric version is stronger and moves in a wider range than the earlier ones.

WHERE OIL STAYS: excavators, presses, many aircraft. There the force is counted in tonnes.

Ask: "Which argument convinces a customer, and which one an engineer?" Customer: clean and quiet. Engineer: energy, simpler control.`,
  );
  D.table(
    s,
    [
      ['', 'Joints with oil', 'Electric joints'],
      ['**Strength**', 'very strong for their size', 'strong, with magnets and gears of today'],
      ['**Energy**', 'one pump makes the pressure for all joints. Valves turn the rest into heat', 'each motor takes only what it needs'],
      ['**Daily life**', 'loud, hoses, and sometimes oil on the floor', 'quiet and clean'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.13, 5.0, 5.0], fs: 19, rowH: [0.5, 0.75, 0.95, 0.75] },
  );
  D.card(s, 0.6, 4.65, 12.13, 1.3);
  D.txt(s, ['**April 2024:** Boston Dynamics retires its hydraulic Atlas, a robot that could do somersaults, and shows an electric one.', 'Oil stays where force is counted in tonnes: excavators, presses, aircraft.'], { x: 0.85, y: 4.65, w: 11.6, h: 1.3, fontSize: 19, valign: 'middle', paraSpaceAfter: 5 });
  src(s, `Source: ${cites('atlas2024')}.`);

  // animation made by A4/A4_part2_animations_compliance_hydraulics_air.py, part "air"
  s = D.slide(
    'Text left',
    'Air: quick, cheap and springy',
    [
      'Many factories have pipes with air at about 6 bar. A cylinder with a valve costs little and moves quickly from one end to the other. Muscles of air are called **pneumatic**.',
      'But air can be squeezed. Put a weight on the piston, and it sinks and swings. **Air in a cylinder is a spring.** Oil hardly moves.',
      'So air is good for “open” and “closed”, and bad for “stop exactly in the middle”.',
    ],
    `PNEUMATICS (3 min)
PRESSURE is given here as “more than the air of the room”. 6 bar in the pipe means 7 bar in absolute terms.

Our own simulation: a cylinder of 20 mm diameter with 6 bar holds 188 N in balance (6 x 10 N x 3.14 cm2). The column of air is 10 cm high and closed. A weight of 60 N is added, then another one. The air piston swings. The dashed lines show where it comes to rest: 18 mm lower, with the second weight 30 mm lower. In the first swing it goes further. How quickly the swinging ends depends on the friction, which we assumed. With oil it would be about one hundredth of a millimetre for each weight.

DEMONSTRATION: a bicycle pump. Close the opening with the thumb and push: it bounces back. With water inside it does not move.

COMPRESSED AIR IS EXPENSIVE ENERGY. The compressor becomes warm, and this heat is lost. Even an ideal machine gets less than half of the work back in a simple cylinder (A4.G15). Leaks come on top.

Ask: "Which machine in daily life moves with air?" The doors of many buses. The hiss is the air that leaves the cylinder.`,
  );
  await H.fig(s, G + 'A4_part2_slide14_topic6_air.gif', 'Animation: weights are put on an oil cylinder and on an air cylinder; the oil stays, the air swings and comes to rest 18 and then 30 millimetres lower', {
    key: 'A piston 2 cm wide at 6 bar holds 188 newtons. That is a weight of **19 kg**.',
    src: 'Own simulation: closed cylinders, an air column of 10 cm.',
  });
  D.deeper(s, 'A4.G15', 'Oil and air in numbers');

  // animation made by A4/A4_part2_animations_compliance_hydraulics_air.py, part "mus"
  s = D.slide(
    'Text left',
    'A muscle made of rubber and string',
    [
      'Take a rubber tube and put a net of strings around it. Close both ends and blow air in.',
      'The tube wants to become thicker. The strings cannot stretch, so the net can only become thicker if it becomes **shorter**. The muscle pulls.',
      'It can only pull, never push. So something must pull back: a spring, the load, or a second muscle, like the biceps and the triceps in our arm.',
    ],
    `ARTIFICIAL MUSCLE (3 min)
It is known as the McKibben muscle. Joseph McKibben, a physicist, built it in the 1950s for his daughter, whose hands were paralysed by polio.

DEMONSTRATION: a braided sleeve for cables from a hardware shop. Push the ends together: thicker and shorter. Pull: thin and long. The finger trap, a toy, works in the same way.

The right side of the animation: one muscle gets air and pulls, the other one lets go. If both get air at once, the joint becomes stiff. You can feel this in your own arm: tense both muscles, and nobody can move your elbow easily.

Ask: "What brings the joint back if there is only one muscle?" A spring or the weight of the load. With two muscles the joint can pull in both directions and change its stiffness.`,
  );
  await H.fig(s, G + 'A4_part2_slide15_topic6_mus.gif', 'Animation: a braided tube becomes thicker and shorter when air comes in and lifts a load; two such muscles move a joint', {
    key: 'Pressure in the tube becomes **pull along the strings**.',
    src: `${cites('chou1996', 'mckibben_page')}. Own drawing.`,
  });
  D.deeper(s, 'A4.G16', 'The braided muscle');

  s = D.slide(
    'Text left',
    'How hard does it pull?',
    [
      'A muscle that is 2 centimetres wide pulls with 1,500 newtons, the weight of two adults. A cylinder of the same width and pressure makes 188.',
      'The strength changes with the length. The muscle is strongest at its full length. After about a third of its length the force is gone.',
      'It is hard to control: the force depends on pressure **and** length, and rubber changes with time.',
    ],
    `THE FORCE OF THE MUSCLE (3 min)
The curves come from the simple textbook theory for an ideal net (A4.G16), with an angle of the net that gives 1,500 N at 6 bar. The maker Festo gives 1,500 N as the theoretical force of its size 20 at 6 bar, the highest pressure allowed for it, and lets it become shorter by at most 25 percent. The simple theory says that the force is zero at 36 percent.

Read three values from the orange curve: 1,500 N at 0, 1,020 N at 10 percent, 590 N at 20 percent.

Why so much more than a cylinder? The strings work like a flat wedge: a small shortening goes with a large growth of the volume.

COMPARISON WITH OUR BODY: a fibre of a real muscle is strongest at a middle length. If it is stretched further or is already short, it becomes weaker.

LINK TO LEARNING: this muscle is a good example for a model that is learned from data. The physics is known only roughly, but one can record thousands of values of pressure, length and force in an hour.`,
  );
  lines(
    s,
    Q.mus.e,
    [
      ['6 bar', Q.mus['6'], 'a'],
      ['4 bar', Q.mus['4'], 'p'],
      ['2 bar', Q.mus['2'], 's'],
    ],
    5.7, 1.35, 7.03, 4.15,
    { title: 'Pull of the muscle (N)', xt: 'How much shorter it is (% of its length)', xu: 10, xf: '0', x1: 40, lo: 0, hi: 1600, unit: 400, fmt: '#,##0', alt: 'Line chart: at 6 bar the pull falls from 1500 newtons to zero at 36 percent shortening; at 4 and 2 bar it starts at 1000 and 500 newtons' },
  );
  key(s, 'Very strong for its weight, but **every length has another strength**.', 5.6, 0.85);
  src(s, `Simple theory. 1,500 N at 6 bar and at most 25% shorter: ${cites('festo_dmsp')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'A4.G16', 'The braided muscle');

  // animation made by A4/A4_part2_animations_grippers_and_linkages.py, part "soft"
  s = D.slide(
    'Text left',
    'A finger without a joint',
    [
      'Cast a finger from soft rubber, with small air chambers along its back. The front side cannot stretch. Blow air in: the back becomes longer than the front, and **the finger bends**.',
      'It touches the tomato and stops there. Nobody had to measure the tomato or to calculate the shape. The soft material finds it.',
      'There is no joint, no bearing and no gear. One hose is enough.',
    ],
    `SOFT GRIPPER (3 min)
The animation is a drawing with a simple model (the same bend everywhere), not a simulation of the rubber.

The principle became known around 2011 from the group of George Whitesides at Harvard, under the name PneuNet. In the first paper such a gripper holds an uncooked egg. The recipes are public: silicone and a 3D printed mould.

DEMONSTRATION: a rubber glove. Blow it up: the fingers stand straight, because all sides stretch equally. Put a strip of tape along one side of a finger and blow again: this finger bends.

THE IDEA BEHIND IT has a name, morphological computation: the body does a part of the work that a program would have to do.

LIMITS: a soft finger is weak and cannot place a thing exactly. And how does the robot know what the finger is doing? It has no encoder. People put cameras or stretchable sensors inside.`,
  );
  await H.fig(s, G + 'A4_part2_slide16_topic6_soft.gif', 'Animation: two soft fingers with air chambers bend around a tomato and lift it', {
    key: 'It fits itself to many shapes. But it is **weak**, and it cannot place a thing exactly.',
    src: `${cites('ilievski2011', 'softrobotics_toolkit', 'rus2015')}. Own drawing.`,
  });

  // picture made by A4/A4_part2_more_figures.py, part "strange"
  s = D.slide(
    'Title only',
    'Stranger muscles from the laboratory',
    null,
    `OTHER MUSCLES (3 min)
A short tour. Nothing to learn by heart. The movements in the drawings are larger than in reality.

MEMORY METAL: a wire of nickel and titanium. Bend it when it is cold, warm it up, and it goes back to its old shape. Strong and silent, but it must cool down before the next movement. DEMONSTRATION: such a wire and hot water, a few euros, very impressive.

PIEZO CRYSTAL: grows a little when a voltage is applied, very quickly and exactly. Used in microscopes and in very small flying robots.

ELECTRIC RUBBER: a sheet of rubber between two soft electrodes. They attract each other and squeeze it flat, so it becomes wider. It needs a few hundred to several thousand volts.

MAGNETIC RUBBER: rubber with magnetic powder, moved by a field from outside.

And one more for the discussion: in 2016 a group showed a swimming ray of 16 millimetres, driven by living heart cells of rats and steered with light.

Ask: "Which one would you take for the wing of a robot bee?" Piezo: quick enough.`,
  );
  await D.fit(s, A + 'A4_part2_topic6_strange.png', 0.6, 1.3, 12.13, 4.66, 'Four drawings, each before and after: a wire that becomes shorter when warm, a crystal that grows under a voltage, a rubber sheet squeezed flat by two charged layers, a magnetic strip that bends near a magnet');
  D.txt(s, 'Strong, quick, exact, soft and with a large movement: **no muscle is good at everything.**', { x: 0.6, y: 6.08, w: 12.1, h: 0.5, fontSize: 19 });
  src(s, `Values: ${cites('shi2021')}. The movements are drawn larger than they are.`);

  s = D.slide(
    'Title only',
    'Which muscle for which robot?',
    null,
    `SUMMARY OF A4.6 (3 min)
Read the first row and let the class complete the others before you show them.

Most robots of this course are electric: electricity is everywhere, a battery fits into the robot, and a motor is easy to control. The others live where an electric motor has a problem: tonnes of force, sterile kitchens, the inside of the body.

QUESTION: "A robot must work in a room with a gas that can explode." Air can help, because the motor and its current stay away from the gripper. That alone is not enough. Valves and sensors are electric, and rubbing parts, hot surfaces and static electricity can also light the gas. In such rooms every part of the machine must be approved for them.

BRIDGE TO A4.7: with which muscle would you build a hand? It needs strength, many joints, little weight and softness, all in a space of a few cubic centimetres.`,
  );
  D.table(
    s,
    [
      ['Muscle', 'Good at', 'Bad at', 'Typical place'],
      ['**Electric motor**', 'exact, easy to control', 'a soft touch (see A4.5)', 'most robots'],
      ['**Oil**', 'by far the strongest', 'pump, hoses, leaks, energy', 'excavators, presses'],
      ['**Air**', 'quick, cheap, springy', 'stopping in the middle', 'factory grippers, bus doors'],
      ['**Soft rubber**', 'gentle, fits to many shapes', 'weak and not exact', 'research, fruit and eggs'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.33, 3.3, 3.6, 2.9], fs: 18.5, rowH: [0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, '**Begin with electric.** Take another muscle when the electric motor meets a hard limit: tonnes of force, no room at the joint, soft fruit.', { x: 0.6, y: 5.2, w: 12.1, h: 0.85, fontSize: 19 });

  // ════════════════════════════════════════════════ A4.7
  D.section('A4.7 Grippers and hands', 'A4.7');

  // animation made by A4/A4_part2_title_picture_and_opener_animations.py
  s = opener(
    'A4.7',
    'How does a robot hold an egg?',
    ['Holding looks so simple. Two fingers, a little pressure. But how much is a little?'],
    'About 38 minutes',
    `Transition slide (1 min).
Paper, rock, scissors. The hand is a 3D model of the Shadow Hand. Play one round against it. It always starts with paper.

Ask: "How many things have you gripped today before this lecture?" Phone, door handle, cup, zip, pen, key. Hardly anybody remembers. Holding needs no attention, and that makes it hard to explain to a robot.`,
  );
  await D.fit(s, G + 'A4_part2_slide19_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot hand shows paper, rock and scissors');

  // picture made by A4/A4_part2_animations_grippers_and_linkages.py, part "fric"
  s = D.slide(
    'Text left',
    'Only friction holds the block',
    [
      'Two fingers press from the left and from the right. But the weight pulls down. What holds the block? Only the **friction** between finger and surface.',
      'Friction can grow up to a share of the pressing force. This share is called **μ**, say “mu”. For rubber on wood it is about 0.5: press with 10 newtons, and each finger holds at most 5.',
      'On oily metal μ can be 0.1 or less.',
    ],
    `FRICTION (3 min)
Point at the arrows. Orange: the fingers press, left and right cancel each other. Teal: friction, one arrow at each finger, upwards. Black: the weight.

DEMONSTRATION: hold a book between two flat hands. Press less and less. At one moment it slides down. The moment before, the friction was at its limit.

DEMONSTRATION: hold a full glass of water. Then wet the fingers and the glass. Everybody presses harder without thinking about it.

The friction is never larger than mu times the pressing force. If less is needed, it is less. When the hand stands still and nothing slips, the two teal arrows together are as large as the weight. When the hand speeds up, they are a little larger.

Ask: "The fingers press twice as hard. Is the block now held with twice the force upwards?" No. It could be. There is now a reserve.`,
  );
  await H.fig(s, A + 'A4_part2_slide20_topic7_fric.png', 'A block between two fingers with the forces: pressing from both sides, friction upwards at both fingers, weight downwards', {
    key: 'The largest friction of one finger is **μ times the pressing force**. There are two fingers.',
  });

  s = D.slide(
    'Text left',
    'How hard must you press?',
    [
      'The friction of both fingers must carry the weight, and a little more while the hand speeds up.',
      '**Possible:** two fingers, each at most μ times F. **Needed:** mass times gravity, and with an acceleration a it is mass times (g + a).',
      'The steel block of 3 kg, steel on rubber with μ = 0.3, lifted with 2 m/s²: **each finger must press with at least 59.1 newtons**. That is twice the weight of the block.',
    ],
    `THE GRIP FORMULA (4 min)
Derive it on the board, in three lines:
Needed upwards: enough to carry the weight and to speed up, m x g + m x a = m (g + a).
Possible: the friction of each finger is at most mu x F, two fingers together at most 2 x mu x F.
So 2 x mu x F must be at least m (g + a), and F at least m (g + a) / (2 mu). With a larger F the friction does not grow. There is only more reserve.

Steel block: 3 x (9.81 + 2) / (2 x 0.3) = 35.43 / 0.6 = 59.05 N, so at least 59.1 N. A smallest force is always rounded up. The weight is 29.4 N.
Then let the students calculate the paper cup, 0.2 kg and mu 0.4: 0.2 x 11.81 / 0.8 = 2.9525 N, so at least 3.0 N. It breaks above 5 N. And the wooden block, 0.8 kg and mu 0.5: 9.448 N, so at least 9.5 N.

"Speeding up": in a lift that starts upwards you feel heavier for a moment. The block does the same.

A SMALL SURPRISE: a light but slippery thing may need more force than a heavy, rough one.

SAFETY FACTOR: in practice one presses harder than the formula says. The maker of the gripper two slides later uses 2.4 in an example of the manual, and leaves the choice to the user. More safety against slipping means less distance to breaking. The exercise shows this.

THE CATCH: the robot must know the mass and the friction. A camera sees neither of them.`,
  );
  formula(s, 'grip', null, 1.35, 1.6, { eq: 30 });
  D.table(
    s,
    [
      ['', '', 'Steel block'],
      ['**F**', 'force of each finger', '**59.1 N**'],
      ['**m**', 'mass', '3 kg'],
      ['**g**', 'gravity', '9.81 m/s²'],
      ['**a**', 'acceleration upwards', '2 m/s²'],
      ['**μ**', 'friction coefficient', '0.3'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [0.9, 3.73, 2.4], fs: 17.5, rowH: 0.47 },
  );
  D.txt(s, 'Try it: the paper cup, 0.2 kg and μ = 0.4.', { x: 5.7, y: 6.12, w: 7.03, h: 0.4, fontSize: 17 });
  D.deeper(s, 'A4.G17', 'Friction in detail');

  s = D.slide(
    'Text left',
    'A quick lift needs a stronger grip',
    [
      'The same steel block, held still and lifted in two ways. The quicker the hand starts, the heavier the block feels, and the harder the fingers must press.',
      'With strong things this costs only force. With the paper cup it is dangerous: at 8 m/s² it needs 4.5 newtons, and it breaks above 5.',
      'So a careful robot is slow at the start. After that it may be quick.',
    ],
    `HURRY COSTS FORCE (3 min)
Values of the formula, rounded up to 0.1 N: steel block with 0, 2 and 8 m/s2: 49.1, 59.1 and 89.1 N. Paper cup: 2.5, 3.0 and 4.5 N.

8 m/s2 is quick: from zero to 1 m/s in an eighth of a second.

It is the acceleration that counts, not the speed. At a constant speed the block feels as heavy as at rest. The same is true when the hand stops: moving up and braking makes the block lighter, moving down and braking makes it heavier.

DEMONSTRATION: a cup of water on the palm of the hand. Lift it slowly, then with a jerk (above a sink).

Ask: "A warehouse wants more parcels per hour. What happens to the grippers?" Quicker starts, more force or better friction, or more dropped parcels.`,
  );
  bars(s, 'Smallest force of each finger for the steel block (N)', ['held still', 'lifted with 2 m/s²', 'lifted with 8 m/s²'], [49.1, 59.1, 89.1], 5.7, 1.35, 7.03, 3.3, { col: HX.a, fmt: '0.0', alt: 'Bars: 49.1 newtons when held still, 59.1 when lifted with 2 metres per second squared, 89.1 with 8' });
  key(s, 'It is the **start** that counts. At a constant speed the block feels as heavy as at rest.', 4.85, 1.2);
  src(s, 'Calculated with the formula of the slide before, 3 kg and μ = 0.3.', 5.7, 6.45, 7.03);

  // animation made by A4/A4_part2_animations_3d_and_recording.py, part "gr"
  s = D.slide(
    'Text left',
    'Two fingers do most of the work',
    [
      'The **parallel gripper** has two flat fingers and one motor. You will meet it in factories and in many research papers.',
      'You tell it how wide and how hard. It tells you where it stopped. If the fingertips stop at 42 mm, they hold a hard thing that is 42 mm wide. If they close completely, you missed it.',
      'It cannot turn a screw between its fingers. Many jobs do not need that.',
    ],
    `PARALLEL GRIPPER (3 min)
The animation is a simulation with the 3D model of the Robotiq 2F-85. A set of bars keeps the fingertips parallel. We count such bars in A4.8.

THE WIDTH IS ONLY TRUE for a hard thing between the fingertips. A soft thing is pressed together. And this gripper can do more than we use here: its maker calls it adaptive, because the fingers can also close around a thing. Then the opening does not tell the width.

Values from the manual: opening 85 mm, force 20 to 235 N, speed 20 to 150 mm/s, 925 g, objects up to 5 kg with a friction grip.

THE SMALLEST FORCE IS 20 N. Look at our five things: the paper cup breaks above 5 N. No program can change this. Read the smallest value of a data sheet too, not only the largest.

WHY IS IT POPULAR IN ROBOT LEARNING? One number moves the whole hand. A program that learns to move an arm with such a gripper often gives out seven numbers: three for the position, three for the orientation, one for the gripper. A hand with 20 motors adds 20 numbers instead of one, and needs much more training data.

Ask: "Which things in your kitchen can you NOT pick up with two flat fingers?" A plate that lies flat, a sheet of paper, a wet piece of soap.`,
  );
  D.card(s, 5.7, 1.35, 4.2, 4.35);
  await D.fit(s, G + 'A4_part2_slide21_topic7_gr.gif', 5.75, 1.4, 4.1, 4.25, 'Animation: a two-finger gripper closes on a box');
  [
    ['85 mm', 'widest opening', X.S],
    ['20 to 235 N', 'force, you choose', X.A],
    ['925 g', 'and it carries 5 kg', X.INK],
  ].forEach((r, i) => big(s, 10.1, 1.35 + i * 1.485, 2.63, r[0], r[1], r[2], 1.38));
  D.txt(s, '**Its smallest force is 20 newtons.** Our paper cup breaks above 5.', { x: 5.7, y: 5.87, w: 7.03, h: 0.42, fontSize: 17 });
  src(s, `Values: ${cites('robotiq_manual')}. 3D model: ${cites('menagerie')}.`, 5.7, 6.45, 7.03);

  // animation made by A4/A4_part2_animations_grippers_and_linkages.py, part "suc"
  s = D.slide(
    'Text left',
    'Suction: the air of the room does the work',
    [
      'A suction cup does not pull. It takes air away on one side, and **the air of the room presses from the other side**.',
      'The cup touches only the top. Parcels often stand so close together that no finger fits between them.',
      'But the surface must be closed and smooth. A net of oranges or a woollen jumper lets new air in, and nothing holds.',
    ],
    `SUCTION (3 min)
The air of the room presses with about 1 bar, 10 N on every square centimetre, on everything. We do not notice it, because it presses from all sides.

Calculate: a cup of 40 mm has 12.6 cm2. The pump takes away 0.6 bar, that is 6 N on each cm2: 12.57 x 6 = 75 N. In theory that is 7.7 kg. In practice one divides by 2 to 4, because the arm speeds up and the cup does not seal perfectly.

MAXIMUM: 1 bar. More than all the air cannot be taken away. In space suction does not work at all.

DEMONSTRATION: a glass, a postcard, water. Fill the glass, put the card on top, turn it round, take the hand away. The card stays. Practise it above a sink.

A SENSOR FOR FREE: the pressure in the hose tells the robot whether the cup has closed. If not, it can try again without looking.

LINK TO LEARNING: the program Dex-Net 3.0 from Berkeley learned from pictures of 3D models where a suction cup will hold. It looks for a flat, closed spot. More in D1.`,
  );
  await H.fig(s, G + 'A4_part2_slide22_topic7_suc.gif', 'Animation: a suction cup lifts a box with a smooth surface; on a rough surface air leaks in and the box stays');
  formula(s, 'suc', ['**Δp** pressure that is taken away, **A** area of the cup', 'Cup of 4 cm, 0.6 bar: **75 N**. In practice plan with half or less.'], 5.1, 1.4, { eq: 26, split: 2.5 });
  D.deeper(s, 'A4.G17', 'Suction in detail');

  // animation made by A4/A4_part2_animations_grippers_and_linkages.py, part "und"
  s = D.slide(
    'Text left',
    'Fewer motors than joints',
    [
      'This finger has three joints, one cable and **one motor**. How does the motor know which joint to bend? It does not. The touch of the object stops one joint after the other.',
      'The first joint turns until the finger touches something. Then the next joint continues. The finger wraps itself around the ball, the box or the pen.',
      'It can move in three ways, but it has one motor. This is called **underactuated**. The program is one word, “close”.',
    ],
    `UNDERACTUATED HANDS (3 min)
The animation is calculated: each joint turns until its own link, or a link further out, touches something. Then the next joint continues. At the box and the pen, the finger also touches the grey post behind the object. The angles below are different for every object. The motor did the same every time.

DEMONSTRATION: hold your ring finger and try to bend only its last joint. It does not work alone. Two joints of the finger share one tendon.

Hands of this kind: the Yale OpenHand (open plans, to print), the SDM hand of Aaron Dollar and Robert Howe (2010), the iHY hand.

THE EXACT MEANING: underactuated means fewer motors than independent movements (degrees of freedom), not fewer than joints. The four bars of A4.8 have four pins, but one movement and one motor: they are not underactuated.

HOW DOES THE FORCE GO TO ALL LINKS? One cable runs over a small wheel at each joint. When one link is blocked, the cable pulls the next one. The sizes of the wheels decide how the force is divided, A4.G19 calculates it.

WHAT IT COSTS: nobody can order an exact shape of the finger. For holding this is fine. For writing with a pen it is not.

Compare with the soft finger of A4.6: the same idea with infinitely many joints.`,
  );
  await H.fig(s, G + 'A4_part2_slide23_topic7_und.gif', 'Animation: the same finger with one motor closes around a ball, a box and a thin pen; its joints end at different angles', {
    key: 'One command, many shapes. But the program cannot order **one exact shape**.',
    src: `${cites('dollar2010', 'odhner2014', 'ma2017')}. Own drawing.`,
  });
  D.deeper(s, 'A4.G19', 'Forces in such a finger');

  // picture made by A4/A4_part2_animations_3d_and_recording.py, part "shp"
  s = D.slide(
    'Text left',
    'Hands like ours',
    [
      'We tie shoes and find a key in a pocket. Some robot hands try to copy our hand.',
      'The 20 motors of this hand sit in the forearm and pull on strings. Many of our own finger muscles do the same.',
      'The hardware exists. Using it is an **open problem**: many contacts open and close, and the fingers hide the object from the camera.',
    ],
    `DEXTEROUS HANDS (3 min)
Values from the product page of the Shadow Dexterous Hand: 24 joints, 20 of them driven independently, force sensors in the tendons, 4.3 kg. A human hand, without the forearm, is about 0.6 percent of the body, that is 0.4 kg for a person of 70 kg. So the two weights cannot be compared directly.

DEMONSTRATION: tape the thumb to the palm and try to open a bottle or to button a shirt. The thumb is the partner of all the other fingers.

A MILESTONE, as a video if the internet works: OpenAI, 2019, a Shadow Hand turns the sides of a Rubik's cube. The movement of the fingers was learned in simulation, with thousands of random variations of friction, mass and size. Often the cube fell down. Which side to turn next was not learned: an ordinary program solved the puzzle.

The contact between fingers and object gets its own lecture, B3. Learning in simulation comes in D2.

Ask: "Does a robot for a warehouse need such a hand?" Hardly. The next slides help to choose.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.95);
  await D.fit(s, A + 'A4_part2_slide24_topic7_hand.png', 6.0, 1.5, 2.6, 4.65, 'Robot hand with forearm, fingertips in colour');
  [
    ['Fingertips', 'a place for the sense of touch', X.S, 1.7],
    ['24 joints', 'four fingers, a thumb and the wrist', X.INK, 2.85],
    ['20 motors', 'in the forearm, with strings to the fingers', X.A, 4.0],
    ['4.3 kg', 'with the forearm. Our hand alone: about 0.4 kg', X.INK, 5.15],
  ].forEach((r) => {
    D.txt(s, r[0], { x: 9.0, y: r[3], w: 3.5, h: 0.42, fontSize: 23, bold: true, color: r[2] });
    D.txt(s, r[1], { x: 9.0, y: r[3] + 0.44, w: 3.5, h: 0.6, fontSize: 16 });
  });
  src(s, `Values: ${cites('shadow_hand', 'deleva1996')}. 3D model: ${cites('menagerie')}.`, 5.7, 6.45, 7.03);

  // animation made by A4/A4_part2_more_figures.py, part "slip"
  s = D.slide(
    'Text left',
    'The reflex: press harder when it slips',
    [
      'You lift a cup and do not know whether it is full. You press gently. If the cup begins to slip, your skin feels it, and your hand presses harder. This takes about a tenth of a second. You do not have to think.',
      'A robot can do the same: **touch gently, lift, feel the slip, press harder.** Again, until nothing moves.',
      'It needs no table of masses. It needs a sensor for slip.',
    ],
    `SLIP REFLEX (3 min)
The animation shows a calculation of our third rule for the steel block with GAIN 10,000, in slow motion. It ends with 9 mm of slip and 92 N. In the Webots exercise it is 9 mm and 91 N. At first the block stands on the table: the fingers slide up along it until their friction carries the weight. The dashed line is the 59.1 N from the formula. The robot does not know this number. It keeps adding force while the block slips. Soon after the force has passed the line, the slip stops.

Why does the force end above the line? The block is already falling behind and must catch up with the hand.

OUR BODY: Roland Johansson and Göran Westling measured in 1987 that people react to a small slip after 74 milliseconds on average. They press only a little harder than necessary.

DEMONSTRATION: give a student a cup that is not transparent, first empty, then full of water. Watch the hand at the first lift.

HOW A ROBOT FEELS SLIP: a camera behind the soft skin of the fingertip, or a sensor for vibration (A3.7). More in B3.

Ask: "Which of our five things will be the problem?" The heavy one: it needs the largest force in the shortest time.`,
  );
  await H.fig(s, G + 'A4_part2_topic7_slip.gif', 'Animation: a hand lifts a steel block; the block slips, the force of the fingers grows until it passes 59.1 newtons, and the slip stops', {
    key: 'The robot **does not know** the 59.1 newtons. It finds a force that is large enough.',
    src: `Own calculation, GAIN 10,000. Reaction of people: ${cites('johansson1987', 'johansson2009')}.`,
  });
  D.deeper(s, 'A4.G18', 'The slip reflex');

  s = D.slide(
    'Text left',
    'The reflex in one line of code',
    [
      'The exercise calls this function 250 times per second.',
      '**First part:** never less than before, at least START.',
      '**Second part:** add force for every bit of slip. GAIN tells how much: with 10,000, one millimetre of slip adds 10 newtons.',
      'Without slip it stays the same.',
    ],
    `THE CODE (3 min)
This is the real line from the exercise, controllers/grip/grip.py. Read it word by word.

slip_speed is measured in metres per second. Multiplied by 0.004 seconds it gives the metres of slip since the last call. GAIN has the unit newton per metre.

One call as an example: the block slips with 0.1 m/s. In 4 milliseconds that is 0.4 mm. With GAIN 10,000 the force grows by 4 N.

Why "max"? The force starts with START. After that the old force counts. It never falls, otherwise the hand would open and close all the time.

The exercise asks for a good GAIN: 1,000, 3,000 or 10,000. Do not tell the answer here.

IN REALITY the measurement is noisy and comes late. Then a large GAIN makes the hand press much too hard. A4.G18 shows how much a delay of 20 milliseconds destroys.

Ask: "Which kind of controller is this?" It adds up the slip: an integrator that can only grow.`,
  );
  D.code(s, 'def grip_force(force, slip_speed, mass, friction):\n    return max(force, START) + GAIN * slip_speed * 0.004', 5.7, 1.35, 7.03, 1.25, 14);
  D.table(
    s,
    [
      ['In the program', 'What it is'],
      ['**force**', 'the force until now, in newtons'],
      ['**START**', '1 newton: a very gentle touch'],
      ['**slip_speed**', 'how fast the thing slides, in metres per second'],
      ['**0.004**', 'seconds between two calls'],
      ['**GAIN**', 'newtons more for each metre of slip'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [2.0, 5.03], fs: 17, rowH: 0.48 },
  );
  D.txt(s, 'You choose the GAIN in the exercise. Too small: heavy things fall.', { x: 5.7, y: 5.95, w: 7.03, h: 0.45, fontSize: 18 });
  D.deeper(s, 'A4.G18', 'The slip reflex');

  s = D.slide(
    'Title only',
    'Which hand for which object?',
    null,
    `CHOOSING (3 min)
Cover the last three columns and vote for every object.

Discuss the interesting ones.
EGG with two flat fingers: possible, if the smallest force of the gripper is below 25 N and the pads are soft.
EGG with suction: yes, with a soft cup and little vacuum.
T-SHIRT with suction: the air goes through the cloth. Two fingers can pinch a fold.
COIN on a table: two flat fingers cannot get under it. Suction can. People use a fingernail, or push it to the edge of the table. Using the surroundings in this way is a topic of B3.
GRAPES: suction finds no closed surface, two hard fingers squash them.

The hand with 20 motors is missing in the table. In theory it can do all of this. In practice no program can use it as safely as the simple tools yet.

IN WAREHOUSES some robots carry two tools, suction and fingers. A program decides which one is better for the thing in front of it.`,
  );
  D.table(
    s,
    [
      ['', 'Two flat fingers', 'Suction', 'Soft fingers'],
      ['**Parcel in a heap**', 'often no room', '**yes**', 'too weak'],
      ['**Egg**', 'if gentle enough', '**yes**, soft cup', '**yes**'],
      ['**T-shirt**', '**yes**, pinch a fold', 'air goes through', 'with luck'],
      ['**Coin on a table**', 'cannot get under it', '**yes**', 'no'],
      ['**Bunch of grapes**', 'squashes them', 'air goes through', '**yes**'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.13, 3.0, 3.0, 3.0], fs: 18.5, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, '**There is no best hand.** Begin with the object: its weight, its surface, and what may break.', { x: 0.6, y: 5.5, w: 12.1, h: 0.6, fontSize: 20 });

  s = D.slide(
    'Title only',
    'What would you build?',
    null,
    `FOUR CASES (6 min)
Groups of three or four students, three minutes, one case per group. Then one sentence each: which hand, which muscle, and what is the greatest risk?

STRAWBERRIES: soft fingers driven by air, or a tool that does not touch the berry, holds the stem and cuts it. Risks: leaves hide the fruit, and it bruises easily.

PARCELS: suction with several cups, so that one leaking cup does no harm. Risks: open, wet or wrapped parcels, bags.

PHONE SCREWS: an electric screwdriver with a magnet or suction at its tip and a force sensor. No hand at all. Risk: the first turn of the thread. Such contacts are a topic of B3.

LAUNDRY IN A HOSPITAL: two arms and flat fingers with soft pads. Not solved well. Risk: a cloth has no fixed shape, so it cannot be described with a few numbers. And there are things in the pockets.

THE GENERAL RULE: do not begin with the hand. Begin with the object, its weight, its surface, what may break, and how many per hour.`,
  );
  [
    ['Strawberries', 'Ripe, soft, hidden behind leaves. They must look perfect in the shop', X.A],
    ['Parcels', 'From 50 g to 30 kg, every shape. 1,000 per hour, from a heap', X.S],
    ['Screws in a phone', '1.2 mm thick. The hole is where the drawing says. 24 hours a day', X.T],
    ['Laundry in a hospital', 'Wet or dry, sheets and socks. Folded and sorted at the end', X.P],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.4 + Math.floor(i / 2) * 2.05;
    D.card(s, x, y, 5.95, 1.85);
    s.addShape(S.rect, { x, y: y + 0.2, w: 0.09, h: 1.45, fill: { color: r[2] }, line: { type: 'none' }, objectName: 'Marker' });
    D.txt(s, r[0], { x: x + 0.35, y: y + 0.18, w: 5.3, h: 0.45, fontSize: 23, bold: true });
    D.txt(s, r[1], { x: x + 0.35, y: y + 0.7, w: 5.3, h: 1.0, fontSize: 18 });
  });
  D.txt(s, 'Choose one. **Which hand, which muscle, and what can go wrong?**', { x: 0.6, y: 5.65, w: 12.1, h: 0.6, fontSize: 21 });

  // ════════════════════════════════════════════════ A4.8
  D.section('A4.8 Linkages', 'A4.8');

  // animation made by A4/A4_part2_title_picture_and_opener_animations.py
  s = opener(
    'A4.8',
    'How many motors does a machine need?',
    ['This machine walks with one motor and without a computer. The lengths of its bars contain the whole program.'],
    'About 36 minutes',
    `Transition slide (1 min).
Four legs, each made of three moving bars, all driven by the same crank. Drawn for this course. The animation shows the geometry only: no weight, no slipping, no falling over. The leg was found by a search program, we will see how.

Show a video of Theo Jansen's Strandbeest if the internet works: large animals made of plastic tubes that walk along the beach, driven by the wind.

Ask: "Where is the program of this machine?" In the lengths of the bars.`,
  );
  await D.fit(s, G + 'A4_part2_slide28_topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a machine with four legs walks; each leg is moved by a turning crank');

  // animation made by A4/A4_part2_animations_grippers_and_linkages.py, part "cnt"
  s = D.slide(
    'Text left',
    'Three, four, five bars',
    [
      '**Three bars** with a pin at each corner: a frame. Push as you like, nothing moves. Bridges and roofs are full of triangles.',
      '**Four bars** move in one way. Turn one bar, and the others follow. One motor is enough.',
      '**Five bars** move in two ways. With one motor the machine would be loose. It needs two.',
      'Machines made of bars and pins are called **linkages**.',
    ],
    `COUNTING (3 min)
DEMONSTRATION: strips of cardboard and paper fasteners, or straws and pins. Three, four, five. Everybody understands it with their own fingers in one minute.

The number of independent movements is called the degrees of freedom. We used the word for arms in A2: how many numbers do I need to know where everything is?

FOUR BARS, EXACTLY: one movement does not mean that one angle tells everything. The same four bars can be put together in two ways, and for the same angle of the first bar the others then stand differently (A4.G21). A machine stays in the way in which it was built, as long as its bars do not all come to lie on one line. And at the two ends of a swing, a push on the swinging bar cannot turn the crank.

Ask at the four bars: "How can I make this stiff?" Add one diagonal. It becomes two triangles.

FEWER MOTORS than movements: something hangs loosely. The finger with one motor in A4.7 used this on purpose.
MORE MOTORS than movements: they can work against each other. An example from daily life: a table with four legs on an uneven floor. Three legs stand, the fourth one makes it wobble.

EXAMPLES: pliers and windscreen wipers have four bars, some drawing robots five.`,
  );
  await H.fig(s, G + 'A4_part2_slide29_topic8_cnt.gif', 'Animation: three bars do not move, four bars move in one way, five bars in two ways', {
    key: 'The number of independent movements is the number of **degrees of freedom**. As a rule, a machine needs as many motors.',
  });

  // animation made by A4/A4_part2_more_figures.py, part "pin"
  s = D.slide(
    'Text left',
    'What a pin takes away',
    [
      'A loose bar on a table can do **three** things: move left and right, move up and down, and turn.',
      'Put a pin through one end and into the table. This end cannot move away any more. The bar can only turn.',
      'So one pin takes away **two** of the three movements. It is the same when the pin connects two bars: they can only turn against each other.',
    ],
    `ONE PIN (3 min)
DEMONSTRATION: a ruler on the table. Move it left and right, up and down, turn it. Then press one finger on its end and try again.

Say the sentence together: "Three for each moving bar, minus two for each pin." This is the whole formula of the next slide.

A bar on a table is a flat problem. In space a loose body has six movements: three directions and three turns. A hinge takes away five of them.

Ask: "And a glued joint?" It takes away all three. Then the two bars are one bar.

A SLIDER, for example a drawer, also takes away two movements. It leaves one: along the rail.`,
  );
  await H.fig(s, G + 'A4_part2_topic8_pin.gif', 'Animation: a free bar moves left and right, up and down, and turns; the same bar with a pin at one end can only turn', {
    key: '**Three** for each moving bar, **minus two** for each pin.',
  });

  s = D.slide(
    'Text left',
    'A formula that counts for you',
    [
      'Write the sentence of the last slide as a formula. One of the bars is the ground. It does not move, so we count one bar less.',
      'Three bars: 3 × 2 − 2 × 3 = 0. Nothing moves, and that is right.',
      'The formula only counts. It does not know the lengths of the bars. In rare cases, when lengths fit exactly, a machine moves although the formula says no.',
    ],
    `THE COUNTING FORMULA (4 min)
M = 3 (n - 1) - 2 j. n is the number of bodies INCLUDING the ground, j the number of pins or sliders.

The most frequent mistake: forgetting that the ground is a body too. The second one: a pin where three bars meet counts twice, because it connects two pairs.

Do the three examples together, then the door: 2 bodies, 1 hinge, 3 x 1 - 2 = 1.

HISTORY: formulas of this kind come from the second half of the 19th century. The best known names are Chebyshev, Gruebler and Kutzbach.

IN SPACE: six for each moving body, minus five for each hinge. For an arm with six hinges in a row: 6 x 6 - 5 x 6 = 6. So for an arm you can simply count the joints.

WHEN IT FAILS: A4.G20 shows a frame with three equal, parallel bars. Formula: 0. Reality: it moves.

FOR SOFTWARE PEOPLE: it is the number of unknowns minus the number of equations. The same count as in a system of linear equations, and with the same warning: only if the equations are independent.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A4_part2_eq_gru', 5.95, 1.35, { fs: 32, w: 6.5, h: 1.35 });
  D.txt(s, '**M** movements, **n** bars with the ground, **j** pins', { x: 5.7, y: 2.78, w: 7.03, h: 0.4, fontSize: 17, align: 'center' });
  [
    ['Three bars, 3 pins', 'A4_part2_eq_g3'],
    ['Four bars, 4 pins', 'A4_part2_eq_g4'],
    ['Five bars, 5 pins', 'A4_part2_eq_g5'],
  ].forEach((r, i) => {
    const y = 3.35 + i * 0.95;
    D.card(s, 5.7, y, 7.03, 0.82);
    D.txt(s, r[0], { x: 5.95, y, w: 3.0, h: 0.82, fontSize: 18, bold: true, valign: 'middle' });
    D.eq(s, r[1], 8.8, y, { fs: 21, w: 3.8, h: 0.82 });
  });
  src(s, `History of the formula and its limits: ${cites('gogu2005')}.`, 5.7, 6.45, 7.03);
  D.deeper(s, 'A4.G20', 'When counting fails');

  // animation made by A4/A4_part2_animations_grippers_and_linkages.py, part "four"
  s = D.slide(
    'Text left',
    'Turning becomes swinging',
    [
      'Take four bars. Hold the longest one and turn the shortest one. The bar on the other side swings back and forth. Windscreen wipers work like this.',
      'Now hold the shortest bar instead. The bars are the same, but now two of them turn all the way round.',
      'Not every set of four bars can do this. If the shortest and the longest bar together are **shorter than the other two together**, the shortest one can turn all the way.',
    ],
    `FOUR BARS (3 min)
The four bars in the animation measure 78, 236, 196 and 252 millimetres. Test: 78 + 252 = 330. The other two: 236 + 196 = 432. 330 is smaller, so the shortest bar can turn completely. The rule is called Grashof's condition. If both sums are exactly equal, a full turn is possible too, for example with a parallelogram. But then all bars lie on one line at some moment, and the machine can fold the wrong way there. So designers stay away from this case.

In the left picture the violet bar swings by 49 degrees while the orange one makes a full turn.

WHERE TO FIND FOUR BARS: windscreen wipers, locking pliers, the hinge of a car bonnet, the pedal of an old sewing machine. And a person on a bicycle: crank, lower leg, upper leg and frame.

NAMES, for those who want to search: crank (turns all the way), rocker (swings), coupler (the bar between them).

Ask: "Which bar must the motor turn in a wiper?" The shortest one. The motor turns always in the same direction, and the wiper still goes back and forth.`,
  );
  await H.fig(s, G + 'A4_part2_slide31_topic8_four.gif', 'Animation: four bars with the long bar fixed, one bar turns and the other swings; with the short bar fixed, two bars turn all the way round', {
    key: 'In the picture: 78 + 252 = 330 mm. The other two: 236 + 196 = 432 mm. **It can turn.**',
  });
  D.deeper(s, 'A4.G21', 'A closed loop, calculated');

  // picture made by A4/A4_part2_more_figures.py, part "curves"
  s = D.slide(
    'Text left',
    'One point, many paths',
    [
      'Fix a plate to the bar in the middle and mark three points on it. While the crank turns, each point draws its own path. None of them is a circle.',
      'The machine and its one motor stay the same. Only the place of the point changes.',
      'So an engineer can look for a point whose path fits the job: around an obstacle, along a line, or like a foot that walks.',
    ],
    `COUPLER CURVES (3 min)
The four bars are the same as on the slide before. The points A, B and C are fixed to the green bar.

DEMONSTRATION: the cardboard model again. Make a hole in the middle bar, put a pencil through it and turn the crank.

HISTORY: in 1951 Hrones and Nelson published a printed atlas with about 7,000 such curves. Engineers turned the pages until they found one that fitted. Today a program does the search. The next two slides show one.

Ask: "Which of the three paths would suit a foot?" C: it has a rather flat side below. But a real foot needs a flatter one.`,
  );
  await H.fig(s, A + 'A4_part2_topic8_curves.png', 'Four bars with a plate on the middle bar; three points on the plate draw three different closed curves', {
    key: '**One motor**, and the path is built into the bars.',
    src: `An atlas of about 7,000 such curves: ${cites('hrones1951', 'mallik2021')}. Own calculation.`,
  });

  // animation made by A4/A4_part2_animations_grippers_and_linkages.py, part "cheb"
  s = D.slide(
    'Text left',
    'A program found this leg',
    [
      'A foot should move straight back while it is on the ground. Then it should lift and come forward.',
      'This leg does it with one motor. Its foot is close to the ground during **half of each turn**. A second leg, half a turn later, takes over when the first one lifts.',
      'No engineer drew these lengths. A program searched for them. You see the result here and in the walking machine of this topic.',
    ],
    `THE LEG (3 min)
Watch one turn. The crank turns evenly. The dots are equal times: close together means slow, far apart means fast. On the ground the foot is slow and moves nearly evenly. In the air it is fast.

Calculated for the leg of the animation: 50 percent of the turn within 3.5 percent of the step length above the lowest point. This is what “on the ground” means here. With two legs, half a turn apart, a foot is there 99 percent of the time. The machine moves up and down by about 3.5 percent of the step length. All this is geometry. We did not calculate forces, slipping or balance.

The foot is not perfect: its speed on the ground changes by about a quarter. It slides a little.

WHAT CAN THIS LEG NOT DO? Climb a stair, turn, step over a stone. The path never changes. Many robot dogs have three motors in each leg. Such a foot can go to any point within its reach. Solo from A4.4 has two in each leg, so its foot moves in a plane. Freedom costs motors, and motors need a program.

Theo Jansen found the lengths for his beach animals in 1990 with a search program too, on an Atari computer. The result was thirteen numbers.`,
  );
  await H.fig(s, G + 'A4_part2_slide32_topic8_cheb.gif', 'Animation: a leg made of a crank, a rocker and a triangle; its foot moves on a path that is flat on the ground', {
    key: 'The search ran **once**. After that the bars need no computer.',
    src: `Own search and drawing. The beach animals of Theo Jansen: ${cites('strandbeest', 'jansen_icra2023')}.`,
  });

  s = D.slide(
    'Text left',
    'How the program found it',
    [
      '**1.** It threw dice for the lengths, 60,000 times, and gave each leg a score: how long is the foot on the ground, how evenly does it move?',
      '**2.** Only one leg in nine passed the test for a usable path. The best one had its foot on the ground for 29% of the turn.',
      '**3.** It kept the best 40 legs, changed them a little, and kept every change that was better. After 20,000 changes: 50%.',
    ],
    `DESIGN BY SEARCH (3 min)
This search was really done for the slide. The short Python program is in the folder extra of this week's zip file. It needs about two seconds. 6,552 of the 60,000 random legs passed all conditions: the step is long enough, the foot lifts, and its lowest point is well below all pins. 6,432 of them had a score above zero.

Read the chart: it shows the ground contact of the leg with the best score. The score also counts how evenly the foot moves, so the curve may fall a little when a leg with a better score takes over. During the random part the best leg gets better in steps, and more and more rarely. With the small changes it climbs quickly, and then flattens out.

THIS METHOD NEEDS NO DERIVATIVES. The students know the idea from choosing the settings of a neural network: random search first, then small changes of the best ones. The same family of methods is called evolution strategies.

A WARNING that is true for learning too: the program finds what the score rewards. If the score forgets that the foot has to lift, it finds a leg that drags its foot.

TRY IT: change the score in extra/leg_search.py. Can you find a leg that lifts its foot higher?`,
  );
  lines(s, Q.search.n.map((v) => v / 1000), [['share', Q.search.share, 's']], 5.7, 1.35, 7.03, 4.1, {
    title: 'Foot on the ground, best leg so far (% of the turn)', xt: 'Legs that were tried (thousands)', xu: 20, xf: '0', x1: 80, lo: 0, hi: 60, unit: 10, leg: false,
    alt: 'Line chart: the best random leg reaches 29 percent after 60000 tries; with small changes the share climbs to 50 percent after 80000',
  });
  key(s, 'First 60,000 **random** legs, then 20,000 **small changes** of the best ones.', 5.55, 0.85);
  src(s, 'Own calculation, extra/leg_search.py in the exercise.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A4.G22', 'Searching for a leg');

  // animation made by A4/A4_part2_animations_3d_and_recording.py, part "stew"
  s = D.slide(
    'Text left',
    'Six legs instead of one long arm',
    [
      'A robot arm is a chain. The first joint carries all the others, and small errors add up on the way to the hand.',
      'The opposite is a **parallel robot**: six legs reach directly from the ground to one plate. They share the load. When they change their lengths, the plate moves and tilts.',
      'It is stiff and quick, but it cannot reach far. Flight simulators stand on such legs.',
    ],
    `PARALLEL ROBOTS (3 min)
The six bars on the right show the lengths of the six legs. Six numbers, one position of the plate.

COUNT, for the ambitious: 14 bodies with the ground, so 13 moving ones, 6 x 13 = 78. Each leg takes away 5 + 4 + 3 = 12 with its slider and two joints, 6 x 12 = 72. 78 - 72 = 6.

A SURPRISE for those who remember A2: here the difficulties change sides. From the position to the lengths is easy: six distances. From the lengths to the position is hard: up to 40 solutions. For an arm it is the other way round (A2.3).

HISTORY: Eric Gough at the tyre company Dunlop had such a machine for testing tyres in 1954. D. Stewart proposed one for flight simulators in 1965. Both names are in use.

ANOTHER PARALLEL ROBOT that many have seen: the delta robot, the "spider" above a conveyor belt. Three motors above, light arms. It comes back in B2.`,
  );
  await H.fig(s, G + 'A4_part2_slide33_topic8_stew.gif', 'Animation: a plate with a box stands on six legs that change their length', {
    key: '**Chain:** reaches far. **Six legs:** stiff and quick.',
    src: `History: ${cites('stewart1965', 'bonev2003')}. Own drawing.`,
  });
  D.deeper(s, 'A4.G23', 'Parallel robots');

  s = D.slide(
    'Title only',
    'Bars that hide in your robot',
    null,
    `WHERE LINKAGES HIDE (3 min)
Ask for each row: "How many movements?" Mostly one. That is the purpose: one motor, one exact path.

GRIPPER: go back to the animation in A4.7. As long as only the fingertips touch, each finger works like a parallelogram, so the pad does not turn while it moves. Around a thing (the maker also names this grip) this simple picture is not enough.

KNEE OF A ROBOT DOG: in many robot dogs the motor for the knee sits near the hip and pushes a thin bar along the thigh. So the lower leg stays light. Remember the feet of A4.5: the lighter the foot, the softer the landing.

ANKLE OF A HUMANOID: two motors in the lower leg push two bars. Together they move the foot up and down. Against each other they tilt it to the side.

DESK LAMP: two parallelograms keep the lamp level, springs carry the weight. Some robot arms copy this to save energy.

A HINT FOR SIMULATION: the usual robot files of ROS (URDF) can describe chains and trees, but no closed loops. A gripper or an ankle like this needs a trick or another format (A4.G24). Knowing this can save a day.`,
  );
  D.table(
    s,
    [
      ['Where', 'What the bars do', 'Why not one more motor?'],
      ['**Two-finger gripper**', 'keep the fingertips parallel', 'one motor is lighter than three'],
      ['**Knee of a robot dog**', 'bring the force to the lower leg', 'a light leg lands softly'],
      ['**Ankle of a humanoid**', 'two motors move the foot in two directions', 'both motors share every hard step'],
      ['**Desk lamp**', 'keep it level, springs carry the weight', 'holding needs no energy'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 4.93, 4.0], fs: 19, rowH: [0.52, 0.78, 0.78, 0.78, 0.78] },
  );
  D.txt(s, 'In simulation, closed loops of bars need special care. The usual robot files (URDF) **cannot describe them**.', { x: 0.6, y: 5.5, w: 12.1, h: 0.6, fontSize: 19 });
  src(s, `Legs moved through loops, and the limits of the file formats: ${cites('chignoli2024')}.`);
  D.deeper(s, 'A4.G24', 'Loops in robot files');

  // picture made by A4/A4_part2_animations_grippers_and_linkages.py, part "six"
  s = D.slide(
    'Title only',
    'Count yourself: how many movements?',
    null,
    `COUNT YOURSELF (4 min)
Give the class three minutes in pairs. Then let them vote with their fingers: 0, 1, 2 or 3.

Two ways are allowed: imagine it, or use the formula. Best: both.

Hints, if they get stuck:
The ground is a body too. In the piston (d) the guide belongs to the ground.
A slider counts like a pin: it takes away two movements.
In the lifting table (e) the slots on the right let the pins slide. A pin in a slot takes away only one movement.
In the roof truss (c) think of triangles before you use the formula.

The answers are on the next slide.`,
  );
  await D.fit(s, A + 'A4_part2_slide35_topic8_six.png', 0.6, 1.3, 9.0, 5.3, 'Six drawings: a door, a desk lamp, a roof truss, a piston with a crank, a lifting table with crossed bars, a drawing robot with five bars');
  D.card(s, 9.95, 1.35, 2.78, 4.75);
  D.txt(s, ['**0, 1, 2 or 3?**', 'Three for each moving bar.', 'Minus two for each pin or slider. Where 3 bars meet: 2 pins.', 'The ground is a bar too.', 'A pin in a slot: only minus one.'], { x: 10.15, y: 1.5, w: 2.42, h: 4.45, fontSize: 18, paraSpaceAfter: 10 });

  s = D.slide(
    'Title only',
    'The answers: 1, 3, 0, 1, 1, 2',
    null,
    `THE ANSWERS (3 min)
a) Door: ground and door, one hinge. 3 x 1 - 2 x 1 = 1.
b) Desk lamp: foot, two bars, lampshade, three pins. 3 x 3 - 2 x 3 = 3. It is a small robot arm with three joints.
c) Roof truss: only triangles, so nothing moves. With the formula: 7 bars. At a corner where k bars meet, count k - 1 pins: 1 + 2 + 3 + 2 + 1 = 9. 3 x 6 - 2 x 9 = 0.
d) Piston and crank: ground, crank, rod, piston; three pins and one slider. 3 x 3 - 2 x 4 = 1. It is a machine with four bodies, like the four bars.
e) Lifting table: ground, two crossed bars, table top. Three pins (the crossing and the two on the left) and two pins in slots. 3 x 3 - 2 x 3 - 1 x 2 = 1.
f) Drawing robot: five bars, five pins. 3 x 4 - 2 x 5 = 2. Two motors in the upper corners, and the pen can reach every point of an area.

Ask: "Which of the six is an example of a machine with fewer motors than movements, if you use it as it is?" The desk lamp: no motor at all. Friction or springs hold it.`,
  );
  D.table(
    s,
    [
      ['Machine', 'Count', 'Movements', 'So it needs'],
      ['**a**  Door', '3 × 1 − 2 × 1', '**1**', 'one motor'],
      ['**b**  Desk lamp', '3 × 3 − 2 × 3', '**3**', 'three motors, like a small arm'],
      ['**c**  Roof truss', '3 × 6 − 2 × 9', '**0**', 'none, it stands'],
      ['**d**  Piston and crank', '3 × 3 − 2 × 4', '**1**', 'one motor'],
      ['**e**  Lifting table', '3 × 3 − 2 × 3 − 1 × 2', '**1**', 'one motor'],
      ['**f**  Drawing robot', '3 × 4 − 2 × 5', '**2**', 'two motors'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.4, 3.5, 1.83, 3.4], fs: 19, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'In the roof, a corner where three bars meet counts as two pins, and one where four bars meet as three.', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 18 });

  // ════════════════════════════════════════════════ EXERCISE
  D.section('Exercise and wrap-up', 'A4');

  // picture: one frame of the recording of the exercise, made by A4/A4_part2_more_figures.py, part "scene"
  s = D.slide(
    'Text left',
    'This week in simulation: the gentle grip',
    [
      'A hand lifts our five things, one after the other. Too little force: the thing slips. Too much: it breaks and turns red.',
      '**1.** Unzip **A4_2_gentle_grip.zip** and open **worlds/gentle_grip.wbt** in Webots.',
      '**2.** The first run starts by itself. Every thing is pressed with 10 newtons. Which ones survive? A **control panel** opens in your browser.',
      '**3.** Try the other two rules: the formula, and the reflex.',
      'Nothing is collected and nothing is graded.',
    ],
    `THE EXERCISE (2 min)
Three rules can be chosen:
constant: every thing gets the same FORCE.
formula: the robot reads mass and friction from a table and uses the formula of A4.7, multiplied by SAFETY.
reflex: the robot knows nothing about the thing. It starts with 1 newton and adds force while it slips.

A pencil exercise before you open the world: calculate the smallest force for the cup and for the steel block, with an acceleration of 2 m/s2. Is there one force that is right for both?

The values stand in the control panel (next slide) and at the top of controllers/grip/grip.py. Nothing is downloaded.

What the simulation leaves out: the slip is measured without noise and without delay. A thing “breaks” as soon as the ordered force is larger than its limit. The program cuts every force to 400 N, so the steel block cannot break here. All five things are boxes of the same size for the contact, also the egg and the bottle; only the picture is different. Masses and friction are plausible, but not measured.`,
  );
  await H.fig(s, A + 'A4_part2_exercise_scene.png', 'The simulated hand above five things on blocks: paper cup, egg, wooden block, glass bottle, steel block');
  D.code(s, 'RULE = "constant"    # or "formula" or "reflex"\nFORCE = 10.0         # newton, for "constant"\nSAFETY = 1.5         # for "formula"\nGAIN = 3000.0        # for "reflex"\nACCELERATION = 2.0   # m/s^2, of the hand', 5.7, 4.2, 7.03, 2.2, 15);

  // picture: A4_panel_pictures.py, part2
  s = D.slide(
    'Text left wide',
    'The control panel: choose a rule',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the rule and the numbers for you.',
      'It draws force and slip over time. Each run puts one mark for each thing on a map, at its largest force. After some runs you see **the window of each thing**.',
      'Under **Your own values** you can change everything yourself. The same names stand at the top of **grip.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser. "Fast" at the top runs the simulation faster than real time; in real time one run takes 20 to 23 seconds.

THE MAP: a green dot is fine, an open ring was dropped, a red cross is broken. The red lines are the limits: right of the line the thing breaks. The force is the one that the program orders. The left end of each window is not drawn: the students find it with their runs. The marks of the reflex are a little below the line of the thing: there it also counts how quickly the force came.

LESS_FRICTION is for experiment 3: the real things have 20 percent less friction than the table of the robot says. The robot does not know this.

Whoever prefers the program changes the values there, saves the file, and loads the world again. The panel never changes the file.`,
  );
  D.table(
    s,
    [
      ['In grip.py', 'Start value', 'What it is'],
      ['**RULE**', 'constant', 'or formula, or reflex'],
      ['**FORCE**', '10 N', 'for the rule constant'],
      ['**SAFETY**', '1.5', 'for the rule formula'],
      ['**GAIN**', '3,000 N/m', 'for the rule reflex'],
      ['**ACCELERATION**', '2 m/s²', 'of the hand, upwards'],
    ],
    { x: 0.6, y: 3.95, w: 6.1, colW: [1.9, 1.4, 2.8], fs: 14.5, rowH: 0.42 },
  );
  await D.fit(s, A + 'A4_part2_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks how many of the five things survive with 10 newtons, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `EXPERIMENTS, PREDICTION (2 min)
The numbers are the same in the README, in the control panel and here.

Write a number from 0 to 5 behind each line before you run it: how many things survive? A wrong prediction is the best moment to learn something.

If there is time in class, run experiment 1 and 3 together and leave the others as homework.

EXPERIMENT 3: first the table of the robot is right. Then the real things have 20 percent less friction (LESS_FRICTION = 0.2), and the robot still calculates with its table.

THE DELIVERED VALUES: RULE "constant", FORCE 10, SAFETY 1.5, START 1, GAIN 3000, ACCELERATION 2, LESS_FRICTION 0. The buttons of the panel start from them each time. Whoever edits grip.py must put the changes of the last experiment back first, above all LESS_FRICTION after experiment 3 and ACCELERATION after experiment 4.

The panel has one more task, number 7: the reflex feels the slip 48 milliseconds late (A4.G18).

The next slide shows what we measured. Do not show it before the class has written down its numbers.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Change', 'Think first'],
      ['**1**', 'nothing: FORCE 10', 'Which things survive?'],
      ['**2**', 'FORCE 4, then 70', 'Can one force lift all five?'],
      ['**3**', 'RULE "formula", SAFETY 1.0. Then 20% less friction, with SAFETY 1.0, 1.5, 2.0', 'Is the exact force enough? What if the table is wrong?'],
      ['**4**', 'RULE "constant", FORCE 10, ACCELERATION 8', 'How many survive a quick start?'],
      ['**5**', 'RULE "reflex", GAIN 1000, 3000, 10000', 'Can it work without mass and friction?'],
      ['**6**', 'RULE "reflex", GAIN 3000, ACCELERATION 8', 'And how many with the reflex?'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.53, 5.9, 4.7], fs: 18, rowH: [0.48, 0.62, 0.62, 0.68, 0.62, 0.68, 0.62] },
  );
  D.txt(s, 'Each line starts again from the **delivered values**. Write down **how many of the five things** will survive.', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 19 });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
All values were measured with the exercise in Webots R2027a, and measured again in December 2026.

1. FORCE 10: the cup breaks, the steel falls. 3 of 5.
2. FORCE 4: wood, bottle and steel fall. 2 of 5. FORCE 70: cup, egg and bottle break. 2 of 5.
3. SAFETY 1.0: 5 of 5, with 2.95 N for the cup and 59.1 N for the steel (the program orders 2.9525 and 59.05 N and prints rounded numbers). Here exactly the calculated force is enough. But with 20 percent less friction than in the table, the same force loses all five. SAFETY 1.5 then saves all: 4.4 N for the cup, 88.6 N for the steel. SAFETY 2.0: the cup gets 5.9 N and breaks, 4 of 5. So the factor is for the errors of the table, not for the formula.
4. ACCELERATION 8 with 10 N: wood, bottle and steel fall, the cup breaks. 1 of 5.
5. GAIN 1000: the steel falls, the wood slips 14 mm. 3000: the steel falls, the wood slips 5 mm. 10000: 5 of 5, the wood slips 1 mm, the steel 9 mm, and 91 N hold it.
6. GAIN 3000 with ACCELERATION 8: the cup breaks, the steel falls. 3 of 5.

WHICH RULE IS BEST? The formula, if mass and friction are known well. The reflex, if they are not. A good robot uses both: a first guess from the camera, and the reflex for the rest.

Ask at the start of the next lecture: "Which was the last thing that you could not save?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Survive', 'What happened'],
      ['**1**  FORCE 10', '3 of 5', 'cup broken, steel dropped'],
      ['**2**  FORCE 4, 70', '2 of 5, 2 of 5', 'the heavy ones fall, or the weak ones break'],
      ['**3**  SAFETY 1.0', '**5** of 5', 'exactly the calculated force is enough'],
      ['**3**  20% less friction, SAFETY 1.0, 1.5, 2.0', '0, **5**, 4 of 5', 'at 1.0 everything slips, at 2.0 the cup breaks'],
      ['**4**  FORCE 10, quick', '1 of 5', 'only the egg is left'],
      ['**5**  GAIN 1000, 3000, 10000', '4, 4, **5** of 5', 'with a small GAIN the steel falls'],
      ['**6**  GAIN 3000, quick', '3 of 5', 'cup broken, steel dropped'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.0, 2.13, 5.0], fs: 17.5, rowH: [0.46, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  D.txt(s, '**The reflex did it without knowing mass or friction.** But its GAIN had to be right, and the hand had to be patient.', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 19 });
  src(s, 'Measured with the exercise in Webots R2027a, December 2026.');

  // picture made by A4/A4_part2_more_figures.py, part "windows"
  s = D.slide(
    'Text top',
    'Five things, five windows',
    ['Each thing has a window: left of the bar it **slips**, right of the bar it **breaks**. The window of the paper cup is the smallest: from 3 to 5 newtons.'],
    `THE WINDOWS (3 min)
This is the answer to the question of the opening: is there one force for all five?

Read the axis first. Each line is about three times the line before: 1, 3, 10, 30, 100 and so on. On a normal axis the cup would be a dot.

Left end of each bar: the formula of A4.7 with an acceleration of 2 m/s2. Paper cup 2.953 N, egg 0.886, wood 9.448, bottle 8.436, steel 59.05. In the picture they are rounded up to 0.1 N. These are the limits of the formula. In the simulation exactly this force is enough. With 20 percent less friction it is too little (experiment 3), so stay above it. (A thing counts as dropped only after 25 mm of slip. So a force a little below the left end can still pass in the exercise.) Right end: the limit of the exercise: 5, 25, 300, 60, 2,000 N. A thing breaks above it.

THE PROOF: the cup allows at most 5 N, the steel needs at least 59.1 N. No number is both. It does not help to try longer.

Ask: "Which things could share one force?" Egg, wood and bottle: from 9.5 to 25 N. That is why 10 N saved three things.

LINK TO MACHINE LEARNING: it is like sorting data with one threshold when no threshold separates them. More training does not help. You need another piece of information: here the mass, or the feeling of slip.`,
  );
  await D.fit(s, A + 'A4_part2_topic7_windows.png', 1.2, 2.0, 10.9, 4.0, 'Bars on a logarithmic axis: paper cup holds from 3 to 5 newtons, egg 0.9 to 25, wooden block 9.5 to 300, glass bottle 8.5 to 60, steel block 59.1 to 2000');
  D.txt(s, 'The windows of cup and steel do not touch: **no single force can hold all five.** The robot must know the thing, or feel it.', { x: 0.6, y: 6.1, w: 12.1, h: 0.5, fontSize: 17.5 });
  src(s, 'Left ends: formula of A4.7 with 2 m/s². Right ends: values of the exercise.');

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask four students to say the sentences in their own words.

The sentence above all others: a robot does not have to know everything if it can give way and feel in time.

Vote again: "What is more difficult: to lift 100 kilograms or to hold an egg?"

THIS CLOSES A4. NEXT, A5: what does the inside look like? Structure, materials, batteries, and how a robot survives rain, dust and its own weight.`,
  );
  H.takeaway(
    s,
    [
      ['A4.5', 'A small gear or a spring in the joint makes a hit softer. Both also let the robot feel how hard it pushes.', X.A],
      ['A4.6', 'Oil is strong, air is springy, rubber is gentle. Begin with electric motors, and know why you leave them.', X.S],
      ['A4.7', 'Only friction holds the thing. Too little force and it falls, too much and it breaks. Feeling the slip replaces a table of masses.', X.T],
      ['A4.8', 'Three for each moving bar, minus two for each pin: so many movements. As a rule, a machine needs as many motors.', X.G],
    ],
    1.1,
    1.25,
  );

  H.quiz(
    [
      {
        name: 'joints and muscles',
        ask: [
          'A gear of 100 : 1 is replaced by one of 6 : 1. How many times lighter does the rotor feel?',
          'Why does the current of a motor with a large gear not show a light push?',
          'A joint has a spring of 50 Nm for each radian. The two sides differ by 0.1 radian. How large is the torque?',
          'Why is it hard to stop an air cylinder exactly in the middle?',
        ],
      },
      {
        name: 'hands and bars',
        ask: [
          'A suction cup is 4 cm wide. The pump takes away 0.5 bar. How much can it hold in theory?',
          'A box of 0.5 kg has a friction of μ = 0.25. How hard must each of two fingers press when it is held still?',
          'A flat machine has 6 bars, counted with the ground, and 7 pins. How many independent movements does it have, and how many motors does it normally need?',
          'Why does a parcel robot often use suction and not fingers?',
        ],
      },
    ],
    [
      '(100 / 6)² = about **278 times** lighter.',
      'The friction of the gear holds the light push back. It does not arrive at the motor.',
      '50 × 0.1 = **5 Nm**.',
      'Air can be squeezed. The piston stands on a spring and moves when the load changes.',
      '12.6 cm² × 5 N/cm² = **63 N**, a weight of 6.4 kg. In practice half of it or less.',
      '0.5 × 9.81 / (2 × 0.25) = **9.8 N**, and more when the hand speeds up.',
      '3 × (6 − 1) − 2 × 7 = 1. **One movement, one motor.**',
      'Suction needs only the upper side. Between parcels there is often no room for fingers.',
    ],
    `ANSWERS (4 min)
1. The rotor counts with the square of the ratio: (100 / 6) x (100 / 6) = 278.
2. The friction of the gear, seen at the joint, is larger than the light push. The motor does not turn and needs no other current.
3. Torque = stiffness x angle = 50 x 0.1 = 5 Nm.
4. Air can be squeezed. The piston behaves like a weight on a spring: it swings, and it moves when the load changes.
5. Area = 3.14 x 2 cm x 2 cm = 12.6 cm2. 0.5 bar means 5 N per cm2: 63 N. Divided by 9.81: 6.4 kg. In practice one divides by 2 to 4.
6. F = m x g / (2 mu) = 4.9 / 0.5 = 9.8 N when it is held still. With an acceleration of 2 m/s2: 11.8 N.
7. M = 3 x 5 - 14 = 1. One movement, so one motor. This holds for a flat machine without special lengths (A4.G20).
8. A cup touches only the upper side. Fingers need room at two sides, and the parcels stand close together.`,
  );

  D.terms(
    [
      ['Stiffness', 'How many newtons are needed to bend something by one millimetre. For a joint: newton metres for each radian.', 'A4.5'],
      ['Quasi-direct drive', 'A wide, strong motor with a small gear, about 5 to 10, and little friction. The joint is easy to push.', 'A4.5'],
      ['Series elastic actuator', 'A joint with a spring between gear and arm. The bend of the spring shows the torque.', 'A4.5'],
      ['Actuator', 'General word for everything that moves a robot: motor, cylinder, muscle.', 'A4.5'],
      ['Friction', 'The force that works against sliding. It can hold things, and it can hide a light push in a gear.', 'A4.5'],
      ['Pressure', 'Force spread over an area. 1 bar is 10 newtons on each square centimetre.', 'A4.6'],
      ['Hydraulic', 'Moved by oil under pressure.', 'A4.6'],
      ['Pneumatic', 'Moved by compressed air.', 'A4.6'],
      ['Artificial muscle', 'A rubber tube in a net of strings. With air inside it becomes thicker and shorter, and it pulls.', 'A4.6'],
      ['Soft robot', 'A robot, or a part of it, made of soft material. It bends instead of having joints.', 'A4.6'],
      ['Friction coefficient μ', 'The largest friction as a share of the pressing force. Often 0.3 to 0.5, on oily metal 0.1 or less.', 'A4.7'],
      ['Safety factor', 'How many times more force one uses than the formula asks for.', 'A4.7'],
      ['Parallel gripper', 'A hand with two flat fingers that stay parallel. One motor.', 'A4.7'],
      ['Suction cup', 'Takes air away on one side. The air of the room presses the object against the cup.', 'A4.7'],
      ['Underactuated', 'With fewer motors than independent movements. In a hand, touch stops the joints one after the other.', 'A4.7'],
      ['Slip reflex', 'Pressing harder as soon as the object begins to slide.', 'A4.7'],
      ['Linkage', 'A machine made of bars that are connected by pins.', 'A4.8'],
      ['Degrees of freedom', 'The number of independent movements. As a rule, a machine needs as many motors.', 'A4.8'],
      ['Crank', 'A bar that turns all the way round.', 'A4.8'],
      ['Four-bar linkage', 'Four bars and four pins. It has one movement and can turn a rotation into a swing.', 'A4.8'],
      ['Parallel robot', 'A robot whose plate is moved by several legs at once, not by one chain of joints.', 'A4.8'],
      ['Search', 'Here: a program tries many designs, gives each one a score, and keeps the best ones.', 'A4.8'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'Joints that feel', ids: ['wensing2017', 'grimminger2020', 'katz2019', 'pratt1995', 'hutter2016', 'albu2007', 'hwangbo2019'] },
      { head: 'Oil, air and rubber', ids: ['atlas2024', 'chou1996', 'festo_dmsp', 'mckibben_page', 'gordon1966', 'ilievski2011', 'softrobotics_toolkit', 'rus2015', 'shi2021', 'park2016'] },
      { head: 'Hands', ids: ['robotiq_manual', 'shadow_hand', 'deleva1996', 'johansson1987', 'johansson2009', 'dollar2010', 'odhner2014', 'ma2017', 'openai2019', 'mahler2018'] },
      { head: 'Bars and legs', ids: ['gogu2005', 'hrones1951', 'mallik2021', 'strandbeest', 'jansen_icra2023', 'stewart1965', 'bonev2003', 'chignoli2024'] },
      { head: 'Go deeper', ids: ['robinson1999', 'singer1990', 'vanderborght2013', 'gholizadeh2011', 'birglen2008', 'raghavan1993stewart', 'dietmaier1998', 'fichter1986', 'gosselin1990', 'merlet2016'] },
      {
        head: 'Made for this course',
        lines: [
          'All drawings, animations and charts. The search for the leg',
          'The five things and their values are invented, but plausible',
          '3D models of Go2, 2F-85 and Shadow Hand: MuJoCo Menagerie',
          'Exercise world: Webots R2027a, Cyberbotics',
        ],
      },
      { head: 'To read next', ids: [['lynch2017', 'Free PDF. Chapter 2 counts movements, chapter 7 treats closed chains'], ['openhand_page', 'Hands to print and build']] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or on the page of the maker.

Figures and animations were drawn, simulated or rendered for this course. The 3D models of the robot dog Go2, the gripper 2F-85 and the Shadow Hand come from the MuJoCo Menagerie, each with its own open licence.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A4.G11', 'The hit, calculated', 'Mass, stiffness and speed. One number for a leg'],
      ['A4.G12', 'Why a wide motor', 'Scaling with the radius, and what was measured'],
      ['A4.G13', 'Feeling a push through a gear', 'Friction in the measurement, three ways out'],
      ['A4.G14', 'Controlling a joint with a spring', 'Own frequency, two-step orders, limits, stiffness'],
      ['A4.G15', 'Oil and air in numbers', 'Stiffness of a column, valves, the compressor'],
      ['A4.G16', 'The braided muscle', 'Force from geometry, two muscles on one joint'],
      ['A4.G17', 'Friction and suction in detail', 'Safety factor, cups that move to the side'],
      ['A4.G18', 'The slip reflex as a controller', 'An integrator, and what a delay does'],
      ['A4.G19', 'Forces in a finger with one motor', 'Two pulleys divide the force'],
      ['A4.G20', 'Counting movements, and when it fails', 'In space, parallel bars, rank'],
      ['A4.G21', 'A closed loop of four bars, calculated', 'Loop equations, Newton, dead points'],
      ['A4.G22', 'Searching for a leg', 'The score, and three stages of the search'],
      ['A4.G23', 'Parallel robots and their dangerous positions', 'Lengths, pose, singular positions'],
      ['A4.G24', 'Loops in robot files', 'URDF, SDF, MJCF'],
    ],
    `GO DEEPER
Fourteen items for readers who design or simulate joints, hands and mechanisms. They need derivatives, vectors and, for A4.G23, matrices (A0, A2). Part 1 ended with A4.G10.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.`,
  );

  // ──────────────── G11
  s = D.deep(
    'A4.G11',
    'Text left',
    'Which mass hits the floor?',
    [
      'This item calculates the force of a hit from mass, stiffness and speed.',
      'The foot stops first. Body and foot come closer, and this **turns the rotor**. Behind the gear it resists like a mass between body and foot.',
      'So the floor feels the foot, and rotor and body together. A light rotor lets the body follow late. A heavy one passes the hit on to the body.',
    ],
    `EFFECTIVE MASS
One-dimensional model: foot mass m_foot, rotor inertia J seen at the foot as G^2 J / r^2, body mass m_body. The rotor turns only when foot and body move against each other. In the drawing this is a wheel on a toothed bar. In energy, with the speeds v_f and v_b:
E = 1/2 m_foot v_f^2 + 1/2 m_body v_b^2 + 1/2 m_rotor (v_f - v_b)^2.
Push on the foot. The body gets the share a_b = m_rotor / (m_rotor + m_body) x a_f of its acceleration. So the push must move m_hit = m_foot + m_rotor m_body / (m_rotor + m_body).
The leg itself has no mass here, and the wheel has no friction.

Numbers of the lecture: J = 5e-5 kg m2, lever r = 0.1 m. G = 100: 50 kg. G = 6: 0.18 kg. Foot 0.5 kg.

With a body of 20 kg:
G = 6: 0.5 + 0.18 x 20 / 20.18 = 0.68 kg.
G = 100: 0.5 + 50 x 20 / 70 = 14.8 kg.
If the joint were locked: 20.5 kg.

The simulation of the main slide leaves the body out (as if it were very heavy), so there the first foot has 50.5 kg.

In more dimensions the effective mass becomes a matrix, the operational space inertia: the inverse of J M^-1 J^T, with the reflected rotors in M.`,
  );
  await H.fig(s, A + 'A4_part2_G11_hit.png', 'Model of a leg: body, motor, rotor, joint with a spring, foot, and floor as a spring; the leg moves down with speed v');
  formula(s, 'g11hit', null, 4.9, 1.0, { eq: 20 });
  D.eq(s, 'A4_part2_eq_g11rot', 5.8, 5.95, { fs: 18, w: 2.6, h: 0.75 });
  D.txt(s, '**G** gear ratio, **J** inertia of the rotor, **r** lever', { x: 8.5, y: 5.95, w: 4.2, h: 0.75, fontSize: 15, valign: 'middle' });

  s = D.deep(
    'A4.G11',
    'Text left',
    'The largest force of the hit',
    [
      'The floor and the rubber sole are a spring with stiffness k. At the deepest point all the energy of movement is in this spring. That gives the largest force.',
      'It grows with the speed, and only with the **square root** of mass and stiffness.',
      'With damping and the brake of the motor, the simulation gives less than the formula.',
    ],
    `PEAK FORCE
Energy: 1/2 m v^2 = 1/2 k x^2 and F = k x, so F = v sqrt(k m).

k = 4e5 N/m, v = 1 m/s:
50.5 kg: 4,494 N. 0.68 kg: 522 N. 0.5 kg: 447 N.
Simulation: 3,600, 469, 416 N. Its assumptions: the body is very heavy; floor and sole have a damping of 8 percent of the critical one for each foot (719, 83 and 72 N s/m); the spring of the joint has a damper of 60 N s/m; after 3 ms the motor brakes with 800 N (gear 100) or 48 N (gear 6) at the foot, until the rotor stands still. With the same damper of 72 N s/m for all three: 3,922, 475 and 416 N.

The peak comes after a quarter of a swing: pi/2 sqrt(m/k) = 17.6 ms, 2.0 ms and 1.8 ms. In the simulation 13.2, 1.7 and 1.6 ms. So for the light feet the peak is over before any controller reacts.

HOW SOFT MUST THE SPRING OF THE JOINT BE? Simulated peak at the floor for a spring of 2, 5, 20 and 100 N/mm: 416, 416, 487 and 1,428 N. Below about 10 N/mm the foot hits alone. A stiffer spring couples the rotor again.`,
  );
  formula(s, 'g11peak', null, 1.35, 1.35, { eq: 25 });
  D.table(
    s,
    [
      ['Foot', 'Mass', 'Formula', 'Simulation'],
      ['Gear 100', '50.5 kg', '4,494 N', '3,600 N'],
      ['Gear 6', '0.68 kg', '522 N', '469 N'],
      ['Gear 100, spring', '0.5 kg', '447 N', '416 N'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.23, 1.5, 1.6, 1.7], fs: 17, rowH: 0.54 },
  );
  key(s, 'A spring helps only if it is soft enough: with 20 instead of 5 N/mm the third foot makes 487 N, with 100 N/mm 1,428 N.', 5.3, 1.1, 16.5);
  src(s, '**m** mass that hits, **v** speed (1 m/s), **k** stiffness of floor and sole (400 N/mm). Own calculation.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G11',
    'Text left',
    'One number for a leg',
    [
      'How much of a hit does a leg soften by its construction? Compare the mass that hits with the mass that would hit if the joint were locked.',
      'The **impact mitigation factor** ξ is 0 for a locked joint. It comes close to 1 when hardly any mass stands behind the foot.',
      'With our rotor, a gear of 6 gives 0.97 and a gear of 100 gives 0.28.',
    ],
    `IMPACT MITIGATION FACTOR
Definition for one direction: xi = 1 - m_hit / m_locked, with m_locked = m_foot + m_body. Wensing and colleagues (2017) define it with determinants for more directions.

Our model, body 20 kg, foot 0.5 kg: gear 6: 0.97, 20: 0.89, 50: 0.60, 100: 0.28.

The authors compare the MIT Cheetah with springs in series and without. Without extra springs, the construction already reaches about 90 percent of the value that ideal springs would give.

Even without any rotor the foot itself hits the floor: 1 - 0.5 / 20.5 = 0.98 is the best possible value here.

The factor describes only the inertia. Friction in the gear makes a real leg worse. And it says nothing about how much force the leg can make: a gear of 1 has a perfect factor and hardly any torque.`,
  );
  lines(s, Q.imf.g, [['xi', Q.imf.xi, 's']], 5.7, 1.35, 7.03, 3.75, { title: 'Impact mitigation factor ξ', xt: 'Gear ratio', xu: 20, xf: '0', x1: 140, lo: 0, hi: 1, unit: 0.2, fmt: '0.0', leg: false, alt: 'Line chart: the factor falls from almost 1 for small gears to 0.6 at a gear of 50 and 0.28 at 100' });
  formula(s, 'g11imf', ['The share of the hit that the joint softens'], 5.25, 1.2, { eq: 21, split: 3.6, fs: 16 });
  src(s, `Definition: ${cites('wensing2017')}. Own model: body 20 kg, foot 0.5 kg.`, 5.7, 6.55, 7.03);

  // ──────────────── G12
  s = D.deep(
    'A4.G12',
    'Text left',
    'Torque per kilogram grows with the radius',
    [
      'This item shows why a wide motor needs less gear.',
      'Think of the active part of a motor as a ring: radius r, length l, thickness t, density ρ. Between rotor and stator acts a push per area, s. It is limited by the magnets and by the heat.',
      'Divide torque by mass: the length falls out, **the radius stays**.',
    ],
    `DERIVATION
Mass of a thin ring: m = 2 pi r l t rho. Force on the surface: 2 pi r l s. Torque: 2 pi r^2 l s. So T / m = s r / (t rho).

This holds as long as the thickness t stays the same when the radius grows. A larger motor needs more poles for this, otherwise the iron ring must become thicker.

A frequent wrong argument is "torque grows with r squared times l, so wide is better". A full cylinder of the same material has a mass that grows with r squared times l too. The advantage exists because only a thin ring is active.

A longer motor has more torque and more mass in the same proportion. Length does not improve the ratio.`,
  );
  await H.fig(s, A + 'A4_part2_G12_ring.png', 'The active ring of a motor seen from the end and from the side, with radius r, thickness t, length l and the push per area s');
  D.card(s, 5.7, 4.9, 7.03, 1.4);
  D.eq(s, 'A4_part2_eq_g12', 5.8, 4.9, { fs: 17, w: 6.8, h: 1.4 });

  s = D.deep(
    'A4.G12',
    'Text left',
    'The same torque at the joint, a simpler gear',
    [
      'Take motors of the same mass and choose the gear so that the joint gets the same torque. A larger radius needs a smaller gear.',
      'In the ideal case the rotor feels equally heavy at the joint. But a small gear has fewer stages, less friction and less mass.',
      'Measured motors gain a bit less than the rule says: about with r to the power 0.8.',
    ],
    `SCALING, SECOND STEP
Rotor inertia of a ring: J = m r^2. Torque T proportional to m r. For a fixed joint torque: G = T_joint / T, proportional to 1/r at the same mass. Felt inertia: G^2 J, proportional to (1/r^2)(m r^2) = constant.

So the ideal rule says that the felt rotor does not change with the radius. The advantage of the wide motor is the simple gear: one stage, little friction, easy to push from outside, and no heavy gearbox.

VALUES of the paper for the second MIT Cheetah: gear 5.8 : 1, one stage. Its own motor reaches about 27 Nm per kilogram at magnetic saturation, the catalogue motor of the first Cheetah 9. Both for the motor alone, without gear and housing. Saturation is not a hard end: with more current the torque still grows, but less and less for each ampere. A motor cannot hold this torque for long, because of the heat. Without any gear, the motor would need a diameter of about 76 cm. The space in the leg allowed about 12.5 cm.
Rotor 3.03e-4 kg m2 x 5.8^2 = 0.0102 kg m2 at the joint.

Catalogue data in the same paper: torque per mass grows with r^0.8.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'A4_part2_eq_g12n', 5.8, 1.35, { fs: 20, w: 6.8, h: 1.45 });
  D.table(
    s,
    [
      ['MIT Cheetah 2', ''],
      ['Gear', '5.8 : 1, one stage'],
      ['Torque per kg, iron saturated', '27 Nm, catalogue motor 9 Nm'],
      ['Diameter without any gear', 'about 76 cm'],
      ['Space in the leg', 'about 12.5 cm'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [3.73, 3.3], fs: 16.5, rowH: 0.52 },
  );
  src(s, `Values: ${cites('wensing2017')}.`, 5.7, 6.45, 7.03);

  // ──────────────── G13
  s = D.deep(
    'A4.G13',
    'Text left',
    'What the current really shows',
    [
      'This item shows how friction changes the measured torque, and what helps.',
      'The motor torque behind the gear balances the push from outside, except for a part that friction carries. This part can have any size up to the largest friction.',
      'So one current belongs to a whole band of pushes. The chart shows the measured value over the real one: a loop instead of a line.',
    ],
    `FRICTION BAND
At rest: | K I G - T_outside | <= T_friction. Every value inside this band is possible. When the joint moves slowly, the friction has its full size, and the sign follows the direction: K I G = T_outside + T_friction or - T_friction. Gravity and acceleration must be subtracted before.

The chart uses the data of the main slide: a push that goes back and forth, friction at the joint 0.3 Nm (small gear) and 4 Nm (large gear). The model is a "play" element: the output follows only when the difference is larger than the friction. A real gear has Coulomb friction, viscous friction, friction that depends on the load, and the Stribeck effect.

Width of the loop: twice the friction. With the large gear a measured value of 4 Nm can mean every real push from 0 to 8 Nm.

Friction in the motor bearings is multiplied by the gear ratio when it is seen at the joint. So large gears are worse twice.`,
  );
  s.addChart(
    pres.charts.SCATTER,
    [
      { name: 'x', values: Q.feel.real },
      { name: 'Small gear, friction 0.3 Nm', values: Q.feel.g6 },
      { name: 'Large gear, friction 4 Nm', values: Q.feel.g100 },
    ],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 3.9, chartColors: [HX.s, HX.a], lineSize: 3, lineDataSymbol: 'none', ...D.chartFonts,
      catAxisLabelFontSize: 13, valAxisLabelFontSize: 13, catAxisMinVal: -15, catAxisMaxVal: 15, catAxisMajorUnit: 5, catAxisLabelFormatCode: '0', catAxisLabelPos: 'low',
      valAxisMinVal: -15, valAxisMaxVal: 15, valAxisMajorUnit: 5, catAxisCrossesAt: -15, valAxisCrossesAt: -15, showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK,
      showCatAxisTitle: true, catAxisTitle: 'Real push (Nm)', catAxisTitleFontSize: 13, catAxisTitleColor: X.G, showTitle: true, title: 'Torque shown by the current (Nm)', titleFontSize: 15, titleColor: X.INK,
      altText: 'Chart: the small gear gives a narrow loop close to a straight line, the large gear a wide loop, 8 newton metres broad', objectName: 'Torque shown by the current',
    },
  );
  formula(s, 'g13', null, 5.4, 0.95, { eq: 22 });
  src(s, '**K** torque constant, **I** current, **G** gear ratio. Own calculation.', 5.7, 6.5, 7.03);

  s = D.deep(
    'A4.G13',
    'Title only',
    'Three ways out',
    null,
    `THREE WAYS
SMALL GEAR: least friction, no extra sensor. The leg of Solo controls its torque with the current alone.

SENSOR BEHIND THE GEAR: the DLR lightweight robots measure the torque with strain gauges on the output side of the strain wave gear. The controller can then also compensate the friction: it raises the motor torque until the sensor shows the wanted value. The bandwidth of this loop is limited by the elasticity between motor and sensor.

MODEL OF THE FRICTION: learn or identify the friction as a function of speed, load and temperature, and subtract it. A momentum observer then estimates the outside torque without measuring acceleration, see A3.G4. The rest of the unknown friction becomes the threshold for collision detection.

At standstill the third way is weakest: static friction can take every value between plus and minus its maximum, so a model cannot know it.

Another trick: a small, quick vibration of the motor (dither) keeps the gear moving and makes the static friction smaller. It costs energy and makes noise.`,
  );
  D.table(
    s,
    [
      ['Way', 'What it needs', 'What stays difficult'],
      ['**Small gear**', 'a strong, wide motor', 'holding a load costs current'],
      ['**Torque sensor behind the gear**', 'strain gauges in every joint', 'price, and hits go through sensor and gear'],
      ['**Model of the friction**', 'measurements, and new ones when it is warm', 'at rest the friction is unknown'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.9, 3.9, 4.33], fs: 18, rowH: [0.5, 0.85, 0.85, 0.85] },
  );
  D.txt(s, 'The third way is the cheapest. Many robots use it to notice a collision. For a light touch it is too rough. A3.G4 explains the observer behind it.', { x: 0.6, y: 4.85, w: 12.1, h: 0.95, fontSize: 18.5 });
  src(s, `Examples: ${cites('grimminger2020', 'albu2007')}.`);

  // ──────────────── G14
  s = D.deep(
    'A4.G14',
    'Text left',
    'The arm swings with its own frequency',
    [
      'This item explains the swinging, a way to stop it, and the limits of the spring.',
      'The spring pulls the arm towards the motor. The larger the inertia of the arm, the more slowly it follows.',
      'Both angles count behind the gear. Hold the motor still, and the arm swings with the frequency f. Our example: 40 Nm/rad and an arm of 0.083 kg m² give **3.5 swings per second**.',
    ],
    `OWN FREQUENCY
Equation of the arm: J_arm x acceleration = k (theta_motor - theta_arm) - T_load. theta_motor is the angle of the motor side behind the gear, that is the angle of the rotor divided by G.
f = 1/(2 pi) x sqrt(40 / 0.083) = 3.5 Hz. In the simulation the damping ratio is 0.12.

An overshoot of 47 instead of 30 degrees: for a pure step and a damping ratio z, the overshoot is exp(-pi z / sqrt(1 - z^2)) = 68 percent. The simulated motor needs a short time for its own movement, so the overshoot is smaller: 56 percent.

When the arm carries a load, the inertia grows and the frequency falls. So one fixed correction fits only one load.

With the torque of the spring as output, the arm has two states more than a stiff joint. A common choice of control: an inner loop for the torque (or for the bend of the spring) and an outer loop for the position or the impedance.`,
  );
  await H.fig(s, A + 'A4_part2_G14_sea.png', 'Model: rotor and arm as two masses with a spring between them, load on the arm');
  D.card(s, 5.7, 3.95, 7.03, 1.05);
  D.eq(s, 'A4_part2_eq_g14ode', 5.8, 3.95, { fs: 20, w: 6.8, h: 1.05 });
  formula(s, 'g14f', ['**k** stiffness of the spring', '**J** inertia of the arm, in kg m²'], 5.15, 1.3, { eq: 21, split: 3.2, fs: 16 });

  s = D.deep(
    'A4.G14',
    'Text left',
    'An order in two parts cancels the swing',
    [
      'Send the order in two parts. The second part comes half a swing later and starts a swing in the opposite direction. The two cancel each other.',
      'For our arm: 59% now, the rest after 0.14 seconds. The arm is there after 0.19 seconds, without a swing.',
      'This is **input shaping**. It must know the frequency. If the arm is slower than believed, a part of the swing comes back.',
    ],
    `INPUT SHAPING (ZERO VIBRATION SHAPER)
q = exp(-pi z / sqrt(1 - z^2)), z damping ratio. First part A1 = 1 / (1 + q), second part A2 = q / (1 + q), time between them half a damped period: t2 = pi / (w sqrt(1 - z^2)).
Here z = 0.12, w = 22 rad/s: q = 0.684, A1 = 0.594, A2 = 0.406, t2 = 0.144 s.

Results of the simulation: largest angle 30.0 degrees, within 1 degree after 0.19 s. Without shaping: 46.7 degrees and 1.2 s. The model: a motor side that follows the order quickly (45 rad/s, no swing), and an arm on a spring.
With a real frequency 25 percent lower than believed: 37 degrees.

Shapers with three or more steps are less sensitive to a wrong frequency, but slower. Singer and Seering (1990) introduced the method.

It works only for orders. A push from outside still makes the arm swing. For that one needs feedback.`,
  );
  lines(
    s,
    Q.step.t,
    [
      ['One order', Q.step.sea, 't'],
      ['Two parts', Q.step.shaped, 's'],
      ['Two parts, frequency 25% wrong', Q.step.wrong, 'p'],
    ],
    5.7, 1.35, 7.03, 3.85,
    { title: 'Angle of the arm (degrees)', xt: 'Time (s)', xu: 0.2, x1: 1.4, lo: 0, hi: 50, unit: 10, alt: 'Line chart: one order swings up to 47 degrees; an order in two parts reaches 30 degrees without overshoot; with a wrong frequency it reaches 37 degrees' },
  );
  D.card(s, 5.7, 5.35, 7.03, 1.05);
  D.eq(s, 'A4_part2_eq_g14zv', 5.8, 5.35, { fs: 15, w: 6.8, h: 1.05 });
  src(s, `${cites('singer1990')}. ζ damping, ω = 2πf. Own simulation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G14',
    'Text left',
    'A soft spring cannot push quickly',
    [
      'Hold the arm still and order a torque that goes up and down. The rotor must move to bend the spring. At high frequencies its own inertia uses up the motor torque.',
      'A soft spring needs a large movement, so the limit comes early. With 40 Nm/rad, the 80 Nm of our gear motor shrink to 7 Nm at 5 swings per second.',
      'With 400 Nm/rad the limit is about three times higher. This is the **ideal** limit. A real joint reaches less.',
    ],
    `LARGE FORCE BANDWIDTH
Link held. Rotor behind the gear: G^2 J = 0.5 kg m2 (gear 100, rotor of part 1). Torque in the spring for a motor torque T_motor: T_motor / |1 - (f/f0)^2|, with f0 = 1/(2 pi) sqrt(k / (G^2 J)): 1.4 Hz for 40 Nm/rad, 4.5 Hz for 400 Nm/rad.

Near f0 the formula gives very large values, because the rotor swings on the spring. We cut the curve at 80 Nm, as the largest torque that we allow the gear. Damping is left out.

OTHER LIMITS come on top and are not in the chart. 80 Nm bend a spring of 40 Nm/rad by 2 radians, 115 degrees: no real spring in a joint can do this. And 7 Nm at 5 Hz need 5.5 rad/s behind the gear, that is 555 rad/s at the motor, more than the 480 rad/s that our motor from part 1 reaches at 24 V. So the soft spring is worse than the chart says.

Values at 5 Hz: 7 Nm with the soft spring, the full 80 Nm with the stiff one (it falls below 80 above 6.4 Hz).

For small torques the picture is better: the controller can reach a higher frequency, because the motor is far from its limit. Data sheets give both, the small and the large force bandwidth. Robinson and colleagues (1999) explain how to choose the spring: soft enough for a sensitive measurement and soft hits, stiff enough for the quickest large force that the robot needs.`,
  );
  lines(
    s,
    Q.bw.f,
    [
      ['Spring 40 Nm/rad', Q.bw.k40, 't'],
      ['Spring 400 Nm/rad', Q.bw.k400, 's'],
    ],
    5.7, 1.35, 7.03, 3.85,
    { title: 'Largest torque in the spring (Nm)', xt: 'Changes of the torque per second (Hz)', xu: 2, xf: '0', x0: 0, x1: 16, lo: 0, hi: 100, unit: 20, alt: 'Line chart: with a spring of 40 newton metres per radian the largest torque falls from 80 to 7 at 5 hertz; with 400 it stays at 80 up to 6 hertz' },
  );
  D.card(s, 5.7, 5.35, 7.03, 1.05);
  D.eq(s, 'A4_part2_eq_g14bw', 5.8, 5.35, { fs: 17, w: 6.8, h: 1.05 });
  src(s, `Only the inertia counts here. Arm held, no damping, cut at 80 Nm. More: ${cites('robinson1999')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G14',
    'Text left',
    'Joints that change their stiffness',
    [
      'Can a joint be soft in one moment and stiff in the next? Our body does it with two muscles that pull against each other.',
      'Two air muscles can do the same. Twice the pressure in **both** keeps the angle and doubles the stiffness.',
      'Electric joints can do it with two motors and springs that become harder when they are bent, or with a lever whose length changes. Such joints are heavy and complicated.',
    ],
    `VARIABLE STIFFNESS
Calculated with the muscle model of A4.G16: two muscles of 200 mm on a pulley of 30 mm radius, both 15 percent shorter than at rest in the middle position.
3 and 3 bar: 0 degrees, 19.5 Nm/rad. 6 and 6 bar: 0 degrees, 38.9 Nm/rad.
The angle stays only when both pressures grow by the same factor and the joint carries no load. One more bar in both is not enough: from 6 and 4 to 7 and 5 bar the ratio changes, and so does the angle. "Doubles" is the result of the simple model. A real muscle has friction and a stiff net.

With two electric motors that pull against each other, the springs must be nonlinear. Two linear springs against each other always give the same stiffness, whatever the tension is.

The review of Vanderborght and colleagues (2013) sorts the designs: two motors against each other, one motor for the position and a small one for the stiffness, and mechanisms that change the length of a leaf spring or a lever.

An alternative without extra hardware is impedance control (B2.3): the software imitates a spring. It works as fast as the control loop. A real spring works from the first microsecond of a hit.`,
  );
  await H.fig(s, A + 'A4_part2_G14_twist.png', 'Two muscles on a joint: with 3 bar in both the arm is soft, with 6 bar in both it is twice as stiff at the same angle', {
    key: 'The **ratio** of the pressures sets the angle, their **sum** roughly the stiffness.',
    src: `Own calculation. Overview of such joints: ${cites('vanderborght2013')}.`,
  });

  // ──────────────── G15
  s = D.deep(
    'A4.G15',
    'Text left',
    'Oil and air as springs',
    [
      'This item compares oil and air with numbers.',
      'A closed column of a fluid is a spring. Its stiffness grows with the area and falls with the height of the column.',
      'For oil the **bulk modulus** B says how hard it is to squeeze, about 2 GPa. For air its place is taken by the pressure itself, times 1.4 when it is squeezed quickly.',
    ],
    `STIFFNESS OF A COLUMN
Area of a 20 mm piston: 3.14 cm2, height 10 cm.
Oil: 2.0e9 x 3.14e-4 / 0.1 = 6.3e6 N/m = 6,283 N/mm.
Air at 6 bar over the pressure of the room, so 7 bar absolute: 1.4 x 7e5 x 3.14e-4 / 0.1 = 3,079 N/m = 3.1 N/mm. Ratio about 2,000.

Use the ABSOLUTE pressure for air: gauge pressure plus 1 bar.

For large movements the air spring is not linear. With an exponent of 1.2 (between slow, 1.0, and quick, 1.4) the piston sinks 18 mm under 60 N and 30 mm under 120 N, as in the animation.

BULK MODULUS: measured values for a mineral oil at 20 degrees and 500 bar are 1.88 to 2.41 GPa, depending on how it is measured. A small amount of air bubbles makes the oil much softer at low pressure. Hoses stretch too, and in a real machine they are often softer than the oil.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.4);
  D.eq(s, 'A4_part2_eq_g15k', 5.8, 1.35, { fs: 23, w: 6.8, h: 1.4 });
  D.table(
    s,
    [
      ['Piston 20 mm, column 10 cm', 'Oil', 'Air, 7 bar absolute'],
      ['Stiffness', '6,300 N/mm', '3.1 N/mm'],
      ['Sinks under 60 N', '0.01 mm', '18 mm'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [3.43, 1.8, 1.8], fs: 17, rowH: 0.55 },
  );
  key(s, 'For small steps oil is about **2,000 times** stiffer. Air bubbles in the oil spoil this.', 4.95, 1.1, 17);
  src(s, `**A** area, **h** height, **p** absolute pressure (pipe + 1 bar), **n** 1.4 quick, 1 slow. **B**: ${cites('gholizadeh2011')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A4.G15',
    'Text left',
    'Why valves become hot',
    [
      'One pump feeds all joints of a robot. Its pressure must be high enough for the joint that needs most.',
      'A joint with little load needs less. The valve in front of it lets the pressure fall, and the lost pressure becomes heat.',
      'Our example needs 50 of 200 bar, so three quarters of the energy heat the oil.',
    ],
    `VALVE LOSS
Power in a fluid = pressure x flow. The same flow goes through the valve and into the joint. Useful share = p_joint / p_pump = 50 / 200 = 25 percent. The rest, 150 bar x flow, becomes heat in the valve.

At rest, a hydraulic joint needs no flow and so ideally no energy. An electric motor needs current to hold. So oil is good at holding and bad at moving many joints with different loads.

Ways out: a pump that adapts its pressure to the largest need (load sensing), valves that open and close quickly, or one small pump with its own motor for each joint. The last one is called electro-hydraulic actuation.`,
  );
  await H.fig(s, A + 'A4_part2_G15_valve.png', 'A pump with 200 bar, a valve that heats the oil and a joint that needs 50 bar; 25 percent of the power are useful');
  formula(s, 'g15v', ['The same flow, less pressure'], 4.4, 1.3, { eq: 21, split: 3.9, fs: 16.5 });

  s = D.deep(
    'A4.G15',
    'Text left',
    'Compressed air is expensive energy',
    [
      'Take 1 cubic metre of air from the room and press it to 6 bar. Even an ideal compressor that is cooled perfectly needs 195 kJ.',
      'A simple cylinder uses only the push of the pipe. It gives back 86 kJ. Then the air leaves with a hiss, still under pressure.',
      'So at best **44%** become work. Real compressors and leaks make it worse.',
    ],
    `COMPRESSOR
Room 1 bar absolute, pipe 7 bar absolute.
Ideal work with constant temperature: p V ln(7) = 1e5 x 1 x 1.946 = 194.6 kJ for 1 m3 of room air.
In the pipe this air has the volume 1/7 m3. In the cylinder it pushes with 6 bar over the room: 6e5 / 7 = 85.7 kJ. Share: 44 percent.

If the air could expand in the cylinder until it has the pressure of the room, it would give back more. Then the force would fall during the stroke, and the air would become very cold.

This is an upper limit for a simple cylinder. A real compressor heats the air more than the ideal one, pipes leak, and the pressure falls on the way.

SO WHY AIR AT ALL? Cheap cylinders, no heat in the gripper, a soft touch. For a gripper that closes once in ten seconds the energy hardly matters.`,
  );
  bars(s, 'Energy for 1 m³ of air from the room, ideal (kJ)', ['into the compressor', 'out of the cylinder'], [195, 86], 5.7, 1.35, 7.03, 2.9, { col: HX.s, fmt: '0', alt: 'Bars: 195 kilojoules go into the compressor, 86 come out of the cylinder' });
  key(s, 'The force is cheap, the energy is not. Air fits **short, rare movements**.', 4.5, 1.1);
  src(s, 'Own calculation: 6 bar over the room, constant temperature in the compressor, no leaks.', 5.7, 6.45, 7.03);

  // ──────────────── G16
  s = D.deep(
    'A4.G16',
    'Text left',
    'The force comes from the angle of the strings',
    [
      'This item calculates the pull of the air muscle and shows how two of them move a joint.',
      'Cut the net open and lay it flat. Each thread is the diagonal of a rectangle and keeps its length. Shorter means wider, and the angle α grows.',
      'The air wants the largest volume. That is reached at **54.7°**. There the pull is zero.',
    ],
    `DERIVATION
Virtual work: F dL = -p dV. The thread has the length b and goes n times around: L = b cos(alpha), D = b sin(alpha) / (n pi). Volume of the cylinder: pi D^2 L / 4, proportional to sin^2(alpha) cos(alpha). Its maximum: tan^2(alpha) = 2, alpha = 54.7 degrees.

Result with the shortening e = (L0 - L) / L0:
F = p pi r0^2 [ 3 cos^2(a0) / sin^2(a0) x (1 - e)^2 - 1 / sin^2(a0) ].

The angle at rest is chosen so that the pull is about 1,500 N, as in the data sheet: a0 = 25.24 degrees, cos^2(a0) = 9/11. It is not a measured angle of a Festo muscle. Then the bracket is 13.5 (1 - e)^2 - 5.5.
With r0 = 10 mm, p = 6 bar: 1,508 N at e = 0, zero at e = 36.2 percent. A piston of the same diameter: 188 N, eight times less.

The theory leaves out: the rubber itself, which needs some pressure before it moves, the friction between the threads (hysteresis), and the round ends. Chou and Hannaford (1996) measured these effects. A practical correction multiplies the shortening by a factor above 1.`,
  );
  await H.fig(s, A + 'A4_part2_G16_braid.png', 'The net of the muscle cut open and laid flat: at rest the thread has an angle of 25 degrees, fully short 55 degrees');
  D.card(s, 5.7, 4.9, 7.03, 1.1);
  D.eq(s, 'A4_part2_eq_g16', 5.8, 4.9, { fs: 17, w: 6.8, h: 1.1 });
  D.txt(s, '**p** pressure, **r₀** radius and **α₀** angle at rest, **ε** how much shorter (0 to 1)', { x: 5.7, y: 6.05, w: 7.03, h: 0.35, fontSize: 14.5, align: 'center' });
  src(s, `Simple theory of an ideal net: ${cites('chou1996')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G16',
    'Text left',
    'Two muscles set angle and stiffness',
    [
      'Two muscles pull on one wheel from both sides. The joint stops where the two torques are equal.',
      'Turn the wheel a little: one muscle becomes longer and stronger, the other one shorter and weaker. Together they pull it back. That is the **stiffness** of the joint.',
      'Two pressures, two results: angle and stiffness.',
    ],
    `ANTAGONISTIC PAIR
Muscles of 200 mm length, pulley 30 mm, both 15 percent shorter than at rest in the middle position. Calculated with the simple theory:

3 and 3 bar: 0 degrees, 19.5 Nm/rad.
6 and 6 bar: 0 degrees, 38.9 Nm/rad.
4 and 2 bar: 23.9 degrees, 19.0 Nm/rad.
6 and 4 bar: 14.2 degrees, 32.2 Nm/rad.

This holds without a load at the joint, for the ideal muscle and a round wheel. The angle depends on the RATIO of the pressures: 6 : 4 gives a smaller angle than 4 : 2, although the difference is the same. The stiffness grows roughly with the sum: 6 bar together give 19, 10 bar 32, 12 bar 39 Nm/rad.

At the end of the movement one muscle is long and strong, the other one short and weak: the joint has a natural stop.

CONTROL: a valve needs time to fill a muscle, usually some tenths of a second for large ones. A controller uses an angle sensor and two pressure sensors.`,
  );
  D.table(
    s,
    [
      ['Muscle 1', 'Muscle 2', 'Angle', 'Stiffness'],
      ['3 bar', '3 bar', '0°', '19.5 Nm/rad'],
      ['6 bar', '6 bar', '0°', '38.9 Nm/rad'],
      ['4 bar', '2 bar', '24°', '19.0 Nm/rad'],
      ['6 bar', '4 bar', '14°', '32.2 Nm/rad'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.7, 1.7, 1.4, 2.23], fs: 18, rowH: 0.58 },
  );
  key(s, 'Without a load the **ratio** of the pressures sets the angle. Their **sum** sets the stiffness, roughly.', 4.55, 1.2);
  src(s, 'Own calculation: muscles of 200 mm, wheel of 30 mm radius, 15% shorter in the middle.', 5.7, 6.45, 7.03);

  // ──────────────── G17
  s = D.deep(
    'A4.G17',
    'Text left',
    'How much safety is enough?',
    [
      'This item adds a safety factor to the grip and shows what happens when a suction cup moves to the side.',
      'The formula gives the smallest force. The real friction changes with dust and moisture, so one multiplies by a **safety factor S**.',
      'For the paper cup there is little room: at S = 1.7 it breaks.',
    ],
    `SAFETY FACTOR
F = S m (g + a) / (2 mu).
Cup: 2.9525 N x 1.5 = 4.43 N, x 2.4 = 7.09 N. It breaks above 5 N, so S may be at most 5 / 2.9525 = 1.693. With 1.69 it is 4.99 N, with 1.7 it is 5.02 N.
Steel: 59.05 N x 1.5 = 88.6 N, x 2.4 = 141.7 N. It breaks above 2,000 N.
In the table the values are rounded up.

ONE FACTOR FOR ALL FIVE? The forces are different for each thing, but the factor can be the same. If the real friction may be 20 percent smaller than in the table, S must be at least 1 / 0.8 = 1.25. The cup allows at most 1.69. The other four allow more than 7. Experiment 3 shows it: 1.5 saves all five. A larger error of the table than 41 percent cannot be covered for the cup by any factor.

Robotiq uses S = 2.4 in an example of the manual of the 2F-85 and leaves the choice to the builder of the robot cell. With mu = 0.3 this means: each finger presses with four times the weight, 2.4 / (2 x 0.3), when the thing is held still. Lifted with 2 m/s2 it is 4.8 times.

MORE THAN FRICTION: two flat fingers also have to stop the object from turning, when they do not hold it above its centre of mass. A soft pad with a large contact area can hold a small torque. Which contact points are enough to hold an object in every direction is the question of force closure, it belongs to D1.`,
  );
  formula(s, 'g17s', null, 1.35, 1.3, { eq: 24 });
  D.table(
    s,
    [
      ['Safety factor', 'Paper cup', 'Steel block'],
      ['1.0', '3.0 N', '59.1 N'],
      ['1.5', '4.5 N', '88.6 N'],
      ['2.4', '[[a|7.1 N, breaks]]', '141.8 N'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.23, 2.5, 2.3], fs: 18, rowH: 0.58 },
  );
  key(s, 'If the friction may be 20% smaller, **one factor from 1.25 to 1.69** fits all five things.', 5.45, 0.95, 17);
  src(s, `S = 2.4 as in an example of ${cites('robotiq_manual')}. Lifted with 2 m/s².`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A4.G17',
    'Text left',
    'A cup that moves to the side',
    [
      'Straight up, the suction force carries the weight and the acceleration.',
      'To the side, only the friction at the lip pulls the box along. This friction needs a pressing force that is left after the weight is carried.',
      'So the same acceleration is more expensive to the side. Our cup of 75 N may lift the box, but not swing it with 2 m/s².',
    ],
    `SUCTION WITH ACCELERATION
Straight up: dp A >= S m (g + a).
To the side: pressing force between lip and box N = dp A - m g. Friction: mu N >= m a. So dp A >= m (g + a / mu), with safety S.

Example: box of 3 kg, S = 2, mu = 0.5, a = 2 m/s2.
Up: 2 x 3 x 11.81 = 70.9 N. To the side: 2 x 3 x (9.81 + 4) = 82.9 N. The cup of the main slide holds 75.4 N.
With 1 m/s2 to the side: 70.9 N, that works.

If the cup holds the box at its vertical side, the weight itself must be carried by friction: dp A >= S m g / mu. With mu = 0.5 that is twice as much as from above.

Also check the tilting: when the box is large, the force acts far below the lip and tries to peel the cup off. Several cups with some distance help.`,
  );
  await H.fig(s, A + 'A4_part2_G17_cups.png', 'Two suction cups with a box: one lifts straight up, the other one moves to the side and needs friction at the lip');
  D.card(s, 5.7, 4.45, 7.03, 0.95);
  D.eq(s, 'A4_part2_eq_g17c', 5.8, 4.45, { fs: 20, w: 6.8, h: 0.95 });
  D.txt(s, 'Box of 3 kg, S = 2, μ = 0.5, 2 m/s². Up: 71 N. To the side: **83 N**, more than our cup has.', { x: 5.7, y: 5.55, w: 7.03, h: 0.75, fontSize: 17 });
  src(s, 'Formula for the movement to the side. Straight up: Δp A ≥ S m (g + a).', 5.7, 6.45, 7.03);

  // ──────────────── G18
  s = D.deep(
    'A4.G18',
    'Text left',
    'The reflex adds up the slip',
    [
      'This item looks at the reflex as a controller.',
      'At every step the rule adds GAIN times the new slip. So the force grows with the **slip added up so far**. It is an integrator that never goes back.',
      'The thing must slip a certain distance before the force is large enough. For the steel block, with a GAIN of 10,000: at least 5.8 mm.',
    ],
    `INTEGRATOR
One step lasts 0.004 s: the program adds GAIN x slip speed x 0.004 s. Example: GAIN 10,000 N/m and a slip speed of 0.1 m/s give 1,000 N/s x 0.004 s = 4 N more in one step.
F(t) = F0 + GAIN x integral of the counted slip speed = F0 + GAIN x counted slip.
WHAT COUNTS AS SLIP: the program adds only movement downwards, and only when it is faster than 2 mm/s. The table of the exercise prints something else, the largest distance from the start. So the two numbers may differ a little from F = 1 N + 10,000 N/m x slip: for the 9 mm of the steel block this gives 91 N.
Slip that is needed: (F_need - F0) / GAIN. Steel block: F_need = 59.05 N, F0 = 1 N: 58 mm for GAIN 1,000, 19 mm for 3,000, 5.8 mm for 10,000.

The real slip is larger. The block stands on the table until the friction carries its weight. At this moment the hand is already moving upwards. The fingers must speed the block up to the speed of the hand, and the force keeps growing during this time. Webots: 9 mm and 91 N with GAIN 10,000. Our own calculation without Webots: 9 mm and 92 N.

In the exercise a thing counts as dropped after 25 mm. We chose this limit. So with GAIN 3,000 the steel block should be saved according to the simple formula, but it is not.

Slower lifting helps a little: the needed force is smaller, and the block is more easily caught.

A better rule for slippery, heavy things: a first guess of the force from the size or from a camera, and the reflex on top.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'A4_part2_eq_g18', 5.8, 1.35, { fs: 20, w: 6.8, h: 1.25 });
  D.table(
    s,
    [
      ['GAIN', 'At least', 'Webots', 'Result'],
      ['1,000 N/m', '58 mm', '25 mm +', 'dropped'],
      ['3,000 N/m', '19 mm', '25 mm +', 'dropped'],
      ['10,000 N/m', '5.8 mm', '9 mm', 'held with 91 N'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [1.8, 1.5, 1.6, 2.13], fs: 17, rowH: 0.56 },
  );
  key(s, 'The block has to be **caught**, not only held. So the real slip is larger than the simple formula says.', 5.3, 1.05, 17);
  src(s, '**F₀** START, **gₛ** GAIN, **v** counted slip speed. Steel block, lifted with 2 m/s². Dropped: from 25 mm on.', 5.7, 6.5, 7.03);

  s = D.deep(
    'A4.G18',
    'Text left',
    'A late signal destroys the reflex',
    [
      'In the exercise the slip is known at once. A camera in a fingertip or a slow program adds a delay.',
      'With a delay the force keeps growing although the slip has already stopped. The weak things break.',
      'A delay of 20 ms leaves four of five things at best, 48 ms only three. The cup breaks each time. **None of the seven GAINs that we tried repairs this.**',
    ],
    `DELAY
Own simulation of the block between two fingers, the same rule, acceleration 2 m/s2, seven values of GAIN from 1,000 to 30,000. The same 28 runs in Webots gave the same result (fine, broken or dropped) in all 140 cases. Where the thing stayed in the hand, the largest forces differ by 2.2% at most. Where it was dropped they differ more, up to 15%, because the slip ends in the middle of a quick change. The slip speed reaches the rule with a delay of a whole number of calls: 5 calls of 4 ms are 20 ms, 12 calls are 48 ms, 25 calls are 100 ms.

Things that survive, best GAIN: 0 ms: 5. 20 ms: 4. 48 ms: 3. 100 ms: 2.

Example, paper cup with GAIN 10,000: 4.3 N without delay, 17 N with 20 ms, 50 N with 48 ms. It breaks above 5 N.

WHY DO PEOPLE MANAGE WITH 74 MS? They do not start from nothing. The first guess from the eyes and from experience is already close, and the skin feels tiny slips at the edge of the contact before the whole object moves. The reflex corrects only a small error.

HOMEWORK: this is number 7 of the exercise. A list keeps the last 12 values of slip_speed, and the rule uses the oldest one (12 x 4 ms = 48 ms). Each thing begins with a new list.

A GAIN above 30,000 does not help either. Even without a delay the cup breaks with 50,000, because one step then adds too much.`,
  );
  bars(s, 'Things that survive, of five', ['1,000', '3,000', '5,000', '10,000'], [[0, 2, 3, 4].map((i) => Q.delay['0'][i]), [0, 2, 3, 4].map((i) => Q.delay['20'][i]), [0, 2, 3, 4].map((i) => Q.delay['48'][i])], 5.7, 1.35, 7.03, 3.85, {
    dir: 'col', cols: [HX.s, HX.p, HX.a], names: ['no delay', '20 ms late', '48 ms late'], hi: 5.8, fmt: '0', fs: 14, lfs: 14, xt: 'GAIN (N/m)',
    alt: 'Columns: without delay 4 or 5 things survive, with 20 milliseconds 3 or 4, with 48 milliseconds 1 or 3',
  });
  key(s, 'People react after 74 ms. They manage because their **first guess** is already good.', 5.35, 1.0, 17);
  src(s, `Own calculation, lifted with 2 m/s². Reaction time: ${cites('johansson1987')}.`, 5.7, 6.5, 7.03);

  // ──────────────── G19
  s = D.deep(
    'A4.G19',
    'Text left',
    'Two wheels divide the force',
    [
      'This item calculates how hard each link of a finger presses when one string pulls.',
      'The string runs over a wheel at each joint. The force of the string times the radius of the wheel is the torque at this joint.',
      'Each link is in balance: the torque of the string equals the torque of the contact forces.',
    ],
    `TWO LINKS
Joint 2: T r2 = F2 d2.
Joint 1: the string gives T r1. Against it work F1 d1 and the force F2 of the outer link with its lever around joint 1: d2 + L1 cos(theta2), for a contact force at a right angle to the outer link.

Numbers: T = 40 N, L1 = 50 mm, d1 = 25 mm, d2 = 20 mm, r1 = 10 mm, joint 2 bent by 60 degrees.
r2 = 3 mm: F2 = 40 x 3 / 20 = 6 N. F1 = (400 - 6 x 45) / 25 = 5.2 N.
r2 = 5 mm: F2 = 10 N. F1 = (400 - 10 x 45) / 25 = -2 N. A finger can only press, so link 1 leaves the object.

Friction, the springs that open the finger, and the weight are left out. Birglen, Laliberte and Gosselin (2008) treat the general case with more links.`,
  );
  await H.fig(s, A + 'A4_part2_G19_finger.png', 'A finger with two links; a string runs over a wheel at each joint; contact forces F1 and F2 press on the links');
  D.card(s, 5.7, 5.1, 7.03, 1.15);
  D.eq(s, 'A4_part2_eq_g19', 5.8, 5.1, { fs: 17, w: 6.8, h: 1.15 });
  src(s, `θ₂ bend of joint 2. General theory: ${cites('birglen2008')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A4.G19',
    'Text left',
    'The outer wheel must be small',
    [
      'A larger wheel at the outer joint gives the tip more force and takes it away from the inner link.',
      'Above a ratio of **0.44** the force of the inner link would be negative. The finger loses contact there, rolls the object out, or closes in another position.',
      'With a ratio of about 0.29 both links press equally hard.',
    ],
    `CHOOSING THE WHEELS
The chart holds for the position of the slide before (joint 2 bent by 60 degrees, contacts at 25 and 20 mm).

F1 = 0 when r2 / r1 = d2 / (d2 + L1 cos(theta2)) = 20 / 45 = 0.44.
F1 = F2 at r2 / r1 = 0.286.

The limit depends on the bend of the finger and on the contact points. A straight finger has cos = 1 and the limit 20 / 70 = 0.29. So a designer checks all the positions in which the finger shall hold something, and all objects.

The order in which the joints move when the finger closes in the air is decided by the springs that open it: the inner joint gets the softer spring, so it moves first.`,
  );
  lines(
    s,
    Q.pulley.q,
    [
      ['Inner link, F₁', Q.pulley.f1, 'a'],
      ['Outer link, F₂', Q.pulley.f2, 's'],
    ],
    5.7, 1.35, 7.03, 3.9,
    { title: 'Force on the object (N)', xt: 'Radius of the outer wheel divided by the inner one', xu: 0.1, x0: 0.1, x1: 0.7, lo: -10, hi: 15, unit: 5, alt: 'Line chart: the force of the inner link falls from 12 newtons and becomes negative at a ratio of 0.44, the force of the outer link grows with the ratio' },
  );
  key(s, 'One motor, but the designer decides **beforehand** how the force is divided.', 5.4, 0.95, 17);
  src(s, 'String 40 N, joint 2 bent by 60°, values of the slide before.', 5.7, 6.5, 7.03);

  // ──────────────── G20
  s = D.deep(
    'A4.G20',
    'Text left',
    'Counting in space',
    [
      'This item extends the counting to three dimensions and shows when it is wrong.',
      'In space a free body has six movements. A joint that leaves f movements takes away 6 − f.',
      'The robot with six legs: ground, plate and two parts for each leg are 14 bodies. Each leg has a slider, a universal joint and a ball joint. Result: **6 movements**, six motors.',
    ],
    `SPATIAL FORMULA
M = 6 (n - 1) - sum (6 - f_i).
Hinge or slider: f = 1, takes 5. Universal joint: f = 2, takes 4. Ball joint: f = 3, takes 3.

Six legs: n = 1 + 1 + 6 x 2 = 14. 6 x 13 = 78. Each leg 5 + 4 + 3 = 12, together 72. M = 6.

With two ball joints in each leg: each leg takes 5 + 3 + 3 = 11, M = 78 - 66 = 12. Six of these movements are the legs turning about their own axis. They do not move the plate and do no harm.

Open chain with N hinges: n = N + 1, M = 6 N - 5 N = N. That is why one can simply count the joints of an arm.

A flat machine counted with the formula for space gives nonsense: four bars with four parallel hinges: 6 x 3 - 5 x 4 = -2. In reality it moves. The parallel axes make some of the conditions dependent. This is the topic of the next slide.`,
  );
  formula(s, 'g20', null, 1.35, 1.5, { eq: 23 });
  D.table(
    s,
    [
      ['Joint', 'Leaves', 'Takes away'],
      ['Hinge, slider', '1', '5'],
      ['Universal joint', '2', '4'],
      ['Ball joint', '3', '3'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [3.43, 1.8, 1.8], fs: 17.5, rowH: 0.52 },
  );
  formula(s, 'g20s', ['six legs with slider, universal joint and ball joint'], 5.4, 1.0, { eq: 20, split: 4.2, fs: 15.5 });

  // animation made by A4/A4_part2_go_deeper_figures.py, part "third"
  s = D.deep(
    'A4.G20',
    'Text left',
    'When the formula says 0, and it moves',
    [
      'Three equal, parallel bars carry a beam. The formula counts five bodies and six pins: 3 × 4 − 2 × 6 = 0. But the frame moves.',
      'Two of the bars force the beam to stay parallel. The third bar wants the same thing. Its condition is not new.',
      'Set the ground pin of the middle bar 10 cm beside its place. Now its condition is new, and the frame is locked.',
    ],
    `DEPENDENT CONDITIONS
Bars of 1 m, distances of 1 m. In the exact parallelogram all three bars turn by the same angle. In the second frame the ground pin of the middle bar is 10 cm beside its place, and the bar is 100.5 cm long, so that it still reaches the beam.

A door with three hinges is the same case: with two hinges the door already turns. The third one is allowed only because all axes lie on one line. If a hinge is mounted badly, the door gets stuck.

IN PRACTICE: machines with such extra conditions are stiff and strong, but they need exact parts. Otherwise they are under stress all the time or do not fit together. Trains use the case: the coupling rod of a steam locomotive connects three wheels.

IN SIMULATION: a solver sees redundant constraints. Some solvers fail, others spread the force in an arbitrary way between the bars.

Gogu (2005) collects many mechanisms for which the quick formulas are wrong.`,
  );
  await H.fig(s, G + 'A4_part2_G20_third.gif', 'Animation: a beam on three equal parallel bars swings; with one pin 10 centimetres beside, the frame is locked', {
    key: 'The formula only counts. **Exact lengths** can make conditions superfluous.',
    src: `${cites('gogu2005')}. Own calculation.`,
  });

  s = D.deep(
    'A4.G20',
    'Text left',
    'The sure way: count independent equations',
    [
      'Write down how fast every body moves and turns. Every pin gives two equations: both bars have the same speed there.',
      'Then ask how many of these equations are **independent**. That is the rank of the matrix A.',
      'The parallelogram has 6 unknown speeds and 6 equations. Only 5 are independent, so 1 movement stays.',
    ],
    `RANK OF THE CONSTRAINTS
Unknowns: beam (vx, vy, turning speed) and the turning speeds of three bars: 6. Equations: at each of the three upper pins, the end of the bar and the point of the beam have the same speed: 2 each, together 6.
Rank for the exact parallelogram: 5. Movements: 6 - 5 = 1.
With one ground pin 10 cm beside its place, and a bar of 100.5 cm that fits there: rank 6. Movements: 0.

In a program: numpy.linalg.matrix_rank, or better the singular values. A very small singular value means "almost dependent": the machine is wobbly or needs very exact parts.

A WARNING: the rank describes the movements at this instant. A frame can have a movement for an infinitely small step and still be locked for a finite one. For the exact parallelogram the movement is a real one, all positions have rank 5.

FOR SOFTWARE PEOPLE: this is the rule "unknowns minus rank" from linear algebra.`,
  );
  formula(s, 'g20r', null, 1.35, 1.3, { eq: 24 });
  D.table(
    s,
    [
      ['', 'Exact', 'One pin 10 cm beside'],
      ['Unknown speeds', '6', '6'],
      ['Equations', '6', '6'],
      ['Independent equations (rank)', '**5**', '**6**'],
      ['Movements', '**1**', '**0**'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [3.33, 1.4, 2.3], fs: 17, rowH: 0.54 },
  );
  src(s, 'Own calculation, bars of 1 m, upright. A is the matrix of the equations of all pins.', 5.7, 6.45, 7.03);

  // ──────────────── G21
  s = D.deep(
    'A4.G21',
    'Text left',
    'Walk around the loop',
    [
      'This item calculates the position of all bars from the angle of the crank.',
      'Go from the left ground pin over a and b to the upper right pin. Or go over d and c. Both ways end at the **same point**. That gives two equations, one for x and one for y.',
      'The crank angle φ is known. The unknown angles are β and ψ.',
    ],
    `LOOP EQUATIONS
x: a cos(phi) + b cos(beta) = d + c cos(psi)
y: a sin(phi) + b sin(beta) = c sin(psi)

Two equations, two unknowns. For four bars there is a closed solution: the upper right pin is an intersection of two circles, around the end of the crank (radius b) and around the right ground pin (radius c). Two intersections: the open and the crossed way to build the same machine. For phi = 0 they are beta = +54.6 and -54.6 degrees. Our machine cannot jump from one to the other while it moves.

Test of Grashof: if shortest + longest < sum of the other two, the shortest bar can turn completely against the others. Here 78 + 252 = 330 < 432. Which bars turn as seen from the ground depends on the bar that is fixed: if the bar opposite the shortest one is fixed, both neighbours of the ground only swing. If both sums are equal, for example in a parallelogram with 1, 2, 1, 2, a full turn is possible too. But then all bars lie on one line at some moment, and there the machine can change from one way of assembly to the other.

For larger linkages there is no simple closed formula. Then one solves the equations step by step, next slide.`,
  );
  await H.fig(s, A + 'A4_part2_G21_loop.png', 'Four bars with the lengths a, b, c and d and the angles phi, beta and psi');
  D.card(s, 5.7, 4.9, 7.03, 1.1);
  D.eq(s, 'A4_part2_eq_g21a', 5.8, 4.9, { fs: 17, w: 6.8, h: 1.1 });
  D.txt(s, 'The shortest bar can turn fully if shortest + longest < the other two together.', { x: 5.7, y: 6.05, w: 7.03, h: 0.4, fontSize: 15, align: 'center' });

  s = D.deep(
    'A4.G21',
    'Text left',
    'Close the gap step by step',
    [
      'Start with a rough guess for β and ψ. The two ways around the loop end at different points: there is a **gap**.',
      'Ask how the gap changes when each angle changes a little. Solve two linear equations for a better guess. This is **Newton’s method**.',
      'After three steps the gap is smaller than a thousandth of a millimetre.',
    ],
    `NEWTON
Crank at 60 degrees, first guess beta = 0.5 rad and psi = 2 rad.
Gap after each step: 75.7, 11.4, 0.32, 0.0003 mm.
The first value belongs to the guess, the last one to step 3.

Each step solves J x change = -gap, with J the 2 x 2 matrix of derivatives. Close to the solution the number of correct digits doubles in each step.

For the next crank angle start from the last solution. Then one or two steps are enough, and the machine does not jump to the crossed solution.

A physics simulator does the same in another form: it closes the loop with constraint forces and corrects the remaining gap in every time step.

J cannot be inverted when the middle bar and the swinging bar lie on one line. Our machine never gets there. This is NOT the dead point of the next slide. There this J is fine, but the crank cannot be driven from the other side.`,
  );
  D.table(
    s,
    [
      ['Step', 'Gap'],
      ['0, the guess', '75.7 mm'],
      ['1', '11.4 mm'],
      ['2', '0.32 mm'],
      ['3', '0.0003 mm'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.5, 3.53], fs: 19, rowH: 0.62 },
  );
  key(s, 'For the next crank angle, start from the **last solution**. One or two steps are then enough.', 4.75, 1.2);
  src(s, 'Own calculation: bars of 78, 236, 196 and 252 mm, crank at 60°.', 5.7, 6.45, 7.03);

  s = D.deep(
    'A4.G21',
    'Text left',
    'Dead points',
    [
      'In two positions the crank and the middle bar lie on one line. The swinging bar has reached its end.',
      'A motor at the crank has no problem there. But if you drive the machine from the **swinging** bar, its push goes exactly through the crank pin. There is no lever, so nothing turns.',
      'A cyclist knows this from the highest and the lowest pedal.',
    ],
    `DEAD POINTS
Bars 78, 236, 196, 252 mm. The violet bar swings between 91.9 and 141.2 degrees, 49 degrees together. The ends belong to the crank angles 38.6 degrees (crank and middle bar stretched) and 231.1 degrees (folded). They follow from the cosine rule for the triangle with the sides 252, 196 and 236 + 78 or 236 - 78 mm.

The TRANSMISSION ANGLE between middle bar and driven bar tells how well the force arrives. 90 degrees is best. Designers keep it above about 40 degrees. Here the smallest value is 46 degrees.

A flywheel helps an engine over the dead points: piston and crank have two of them in each turn.

Dead points can be useful. Locking pliers and the folding legs of a table stop close to one: a large force from outside cannot open them.

In the language of A2 this is a singular position. The speed of the violet bar is zero although the crank turns: d psi / d phi = 0. Seen from the violet bar, this ratio cannot be inverted. Parallel robots have the same problem (A4.G23).`,
  );
  await H.fig(s, A + 'A4_part2_G21_dead.png', 'The four bars at the two dead points: crank and middle bar lie on one line', {
    key: 'Locking pliers use a dead point: a push from outside **cannot open them**.',
    src: 'Own calculation.',
  });

  // ──────────────── G22
  s = D.deep(
    'A4.G22',
    'Text left',
    'The score decides what the search finds',
    [
      'This item shows the details of the search for the walking leg.',
      'Six numbers describe a leg: three lengths, the angle of the ground pin, and the place of the foot.',
      'First come strict conditions. A leg that fails gets no score. Then the score rewards **ground contact** and punishes **uneven speed** and size.',
    ],
    `THE SCORE
Conditions: the crank can turn completely, with a small reserve; the step is at least 1.6 cranks long; the foot lifts by at least a fifth of the step and by less than a whole step; the lowest point of the foot is at least 2.6 cranks below the crank pin, and at least 1 crank below the lowest point that any pin reaches; (in the air the foot may come higher) exactly one stretch of ground contact per turn; the foot moves the wrong way for at most 12 percent of the contact. The path is checked at 120 crank angles.

Ground contact: the foot is within 3.5 percent of the step length above its lowest point.

Score = 1.6 x min(share, 0.54) - 0.35 x s / |v| - size. v is the mean speed of the foot along the ground during contact, s the standard deviation of this speed. Size = 0.02 x (the sum of the three lengths - 9), if they are together longer than 9 cranks, otherwise 0.

Why "min(share, 0.54)"? Two legs half a turn apart need a little more than half. More contact brings no advantage, so the search should not pay for it with a worse speed.

The crank has the length 1. All other lengths are multiples of it.

LINK: in reinforcement learning such a score is called reward. The same care is needed there.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'A4_part2_eq_g22', 5.8, 1.35, { fs: 15, w: 6.8, h: 1.25 });
  D.table(
    s,
    [
      ['Strict condition', 'Otherwise'],
      ['The crank turns completely', 'the motor gets stuck'],
      ['The step is long enough', 'it stamps its foot'],
      ['The foot lifts', 'it drags its foot'],
      ['On the ground the foot is far below the pins', 'the bars hit the ground'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [3.53, 3.5], fs: 16, rowH: 0.56 },
  );
  src(s, 'share: part of the turn with the foot on the ground. Program: extra/leg_search.py.', 5.7, 6.45, 7.03);

  // picture made by A4/A4_part2_go_deeper_figures.py, part "legs"
  s = D.deep(
    'A4.G22',
    'Title only',
    'Three stages of the search',
    null,
    `THREE STAGES
Left: the best of 60,000 random legs, 29 percent on the ground. Middle: after 2,000 small changes, 42 percent. This leg is a mirror image: the search keeps 40 legs, and the best one can come from another family. Right: after 20,000 changes, 50 percent.

The crank has the length 1. Six numbers are free: the middle side, the swinging bar, distance and angle of the second ground pin, and two numbers for the place of the foot. A seventh choice, plus or minus, says how the bars are assembled.

The method: choose one of the 40 legs at random, change its six continuous numbers with random steps, keep the new leg if its score is better. The steps become smaller with time: normal distribution, standard deviation 0.12 x 0.9998^i + 0.003 in step i. Start value of the random numbers: 1.

6,552 of the 60,000 random legs met all conditions, one in 9.2. 6,432 of them had a score above zero and stayed in the list.

RESULT: crank 1, middle side 3.054, swinging bar 1.309, distance of the ground pins 2.926 at an angle of -0.331 rad, foot at 3.373 along and 4.329 across the middle side.
Step length 4.23 cranks, lift 0.87. Speed on the ground: the spread is 26 percent of the mean.

It is the best leg of this run, not the best possible one. The search ended because its 20,000 tries were used up. A middle side that is only 0.0001 shorter already gives a slightly better score. Another random start gives another leg, sometimes a better one. That is typical for searches without derivatives. More: evolution strategies, CMA-ES.`,
  );
  await D.fit(s, A + 'A4_part2_G22_legs.png', 0.6, 1.35, 12.13, 4.67, 'Three legs with the path of the foot: the best random leg with 29 percent ground contact, a leg after 2000 changes with 42 percent, the final leg with 50 percent');
  D.txt(s, 'Teal: the foot is on the ground. Orange: it is in the air. The best leg may come from **another family** than the first one.', { x: 0.6, y: 6.12, w: 12.1, h: 0.5, fontSize: 17 });

  // ──────────────── G23
  s = D.deep(
    'A4.G23',
    'Text left',
    'From the pose to the lengths: easy',
    [
      'This item calculates a robot with six legs, and shows positions in which it loses its strength.',
      'The pose of the plate is known: position p and rotation R. Then the upper ball of each leg is at p + R bᵢ.',
      'The leg length is the distance to the lower ball aᵢ. Six legs, six independent calculations.',
    ],
    `INVERSE KINEMATICS
L_i = | p + R b_i - a_i |, i = 1..6.

Example of our platform: lower balls on a circle of 300 mm, upper ones on 170 mm. Pose x = 30 mm, y = -20 mm, z = 360 mm, tilted by 0.10 and -0.05 rad and turned by 0.15 rad: the six lengths follow directly.

Compare with an arm (A2.3): there the angles for a wanted pose are the difficult direction.

In the controller this formula runs in every cycle: wanted pose, six lengths, six position controllers. The limits are checked at the same time: shortest and longest leg, largest angle of the balls, legs that touch each other.

The delta robot has the same simple direction. Its calculation is in B2.G2.`,
  );
  await H.fig(s, A + 'A4_part2_G23_vectors.png', 'One leg of the platform with the vectors: p to the plate, a to the lower ball, R b to the upper ball, L the length of the leg');
  formula(s, 'g23i', null, 4.95, 1.2, { eq: 24 });
  src(s, `Overview: ${cites('merlet2016')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A4.G23',
    'Text left',
    'From the lengths to the pose: hard',
    [
      'Six lengths are known, the pose is wanted. All six equations contain all six unknowns.',
      'In general there are up to **40 solutions**. For some platforms all of them are real positions.',
      'A robot does not search all of them. It starts from the last known pose and closes the gap with Newton’s method.',
    ],
    `FORWARD KINEMATICS
Raghavan (1993) found 40 solutions for the general platform, complex ones included. Dietmaier (1998) gave an example in which all 40 are real.

Newton for our example, started in the middle position: largest error of a leg length 45 mm at the start, 5 mm after one step, 0.026 mm after two. After four or five steps the error is only rounding.

The program calculates the derivatives numerically, for the three positions and the three angles of rotation (roll, pitch, yaw). The matrix J of the next slide is closely related, but its columns for turning belong to the angular velocity, not to the speeds of these three angles. Mix the two, and Newton still works, only more slowly: 0.28 instead of 0.026 mm after two steps.

WHAT CAN GO WRONG: a start far away can lead to a wrong solution. After switching on, the robot does not know its pose. It moves to a known position first, or it has an extra sensor on the plate.

A small neural network can give a good start value, and Newton then makes it exact. That is a sensible division of work: learned guess, exact correction.`,
  );
  D.table(
    s,
    [
      ['Step', 'Largest error of a leg'],
      ['0, plate in the middle', '45 mm'],
      ['1', '5 mm'],
      ['2', '0.026 mm'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.6, 3.43], fs: 18.5, rowH: 0.62 },
  );
  key(s, 'For an arm it is the other way round: angles to pose is easy, **pose to angles is hard** (A2.3).', 4.15, 1.2);
  src(s, `Number of solutions: ${cites('raghavan1993stewart', 'dietmaier1998')}. Own example.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A4.G23',
    'Text left',
    'Where the plate becomes loose',
    [
      'A matrix J connects the speed of the plate with the speeds of the six legs. The same matrix connects the forces.',
      'If J loses its rank, the plate can move a little although **no leg changes its length**. The motors cannot stop it.',
      'Our platform gets there when the plate is turned by 90° about the vertical axis. The chart shows how it becomes weaker on the way.',
    ],
    `JACOBIAN AND SINGULAR POSITIONS
Row i of J: the direction u_i of the leg and the moment of this direction (R b_i) x u_i.
Leg speeds = J x (v, omega). Force and torque on the plate = J^T x leg forces.

The chart shows the smallest singular value of J. The columns for turning are divided by the radius of the plate (170 mm), so that all numbers have the same unit. Values: 0.72 at 0 degrees, 0.67 at 30, 0.40 at 60, 0.00 at 90. At 90 degrees the loose movement is a mixture of up and down and a turn about the vertical axis. The calculation shows only that this movement is possible for an instant.

The plate stays at the same height here (335 mm), so the legs must become up to 536 mm long at 90 degrees. The legs in the animation are too short for this. A real platform often has such a limit before it reaches the singular position.

Near a singular position the legs need very large forces to hold a small load. Gosselin and Angeles (1990) sort the singular positions of machines with loops into three kinds. First kind: the plate loses a movement (a stretched arm has this kind too). Second kind: it gains one that nobody controls. Third kind: both at once, which needs special lengths. The second kind does not exist in simple chains, and it is the dangerous one here.

Designers keep the whole working space away from these positions and check it with a calculation like this one.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.15);
  D.eq(s, 'A4_part2_eq_g23j', 5.8, 1.35, { fs: 16, w: 6.8, h: 1.15 });
  lines(s, Q.stew.yaw, [['smallest singular value', Q.stew.smin, 'a']], 5.7, 2.65, 7.03, 3.2, { title: 'Smallest singular value of J', xt: 'Turn of the plate (degrees)', xu: 15, xf: '0', x1: 90, lo: 0, hi: 0.8, unit: 0.2, fmt: '0.0', leg: false, alt: 'Line chart: the smallest singular value falls from 0.72 without a turn to 0.40 at 60 degrees and zero at 90 degrees' });
  D.txt(s, '**uᵢ** direction of leg i, **v** speed and **ω** turning speed of the plate', { x: 5.7, y: 5.95, w: 7.03, h: 0.4, fontSize: 14.5, align: 'center' });
  src(s, `Kinds of singular positions: ${cites('gosselin1990')}. More: ${cites('fichter1986')}.`, 5.7, 6.45, 7.03);

  // picture made by A4/A4_part2_go_deeper_figures.py, part "toggle"
  s = D.deep(
    'A4.G23',
    'Title only',
    'The same danger with only two bars',
    null,
    `TWO BARS
Two equal bars carry a load W. Each bar makes the angle alpha with the horizontal. Balance in the vertical direction: 2 f sin(alpha) = W, so f = W / (2 sin(alpha)).
W = 10 N: 60 degrees 5.8 N, 30 degrees 10 N, 10 degrees 28.8 N, 5 degrees 57 N, 2 degrees 143 N. At 0 degrees no force of the bars can carry the load.

It is the flat picture of the platform turned by 90 degrees. All leg directions lie in a special arrangement, and a force in one direction finds no support.

The other side of the coin: such a pair of bars is a machine with a very large ratio. Push the middle pin down with a small force, and the ends are pressed apart with a large one. Presses and stone crushers use this toggle.

For a robot with five bars (drawing robot, some legs) the position with both lower bars in one line is the same case. A robot should stay away from it.`,
  );
  await D.fit(s, A + 'A4_part2_G23_toggle.png', 0.6, 1.4, 12.13, 2.94, 'Two bars carry 10 newtons at angles of 60, 30, 10 and 2 degrees; the force in each bar grows from 5.8 to 143 newtons');
  D.card(s, 0.6, 4.6, 12.13, 1.45);
  D.eq(s, 'A4_part2_eq_g23t', 0.8, 4.6, { fs: 26, w: 3.2, h: 1.45 });
  D.txt(s, ['The flatter the bars, the larger the force for the same load. In one line they carry nothing.', '**Keep the robot away from such positions.** Presses use them on purpose.'], { x: 4.3, y: 4.6, w: 8.2, h: 1.45, fontSize: 18, valign: 'middle', paraSpaceAfter: 5 });
  src(s, '**f** force in each bar, **W** load, **α** angle between bar and ground. Own calculation.', 0.6, 6.35);

  // ──────────────── G24
  s = D.deep(
    'A4.G24',
    'Title only',
    'Which robot file can describe a loop?',
    null,
    `ROBOT FILES
This item helps when a gripper or an ankle with closed bars must go into a simulator.

URDF: every link except the first one has exactly one parent, so the file is a tree. Grippers are often described with the mimic tag: a joint copies the angle of another one with a factor. For a parallelogram the angles are equal, so the picture is right. The forces are not: the bars carry nothing.

SDF: the format of Gazebo. A link may be the child of several joints. Whether the loop works depends on the physics engine.

MJCF: the format of MuJoCo. The bodies form a tree, and the loop is closed with an equality constraint. "connect" holds one point of two bodies together. In space this is a ball joint: it leaves three turns. In a flat linkage the other hinges already allow only one direction of turning, so together it acts like a pin. The constraint is slightly soft and needs a good solver setting. The gripper in A4.7 is described like this.

Chignoli and colleagues (2024) propose URDF+, an extension for loops, because many new legged robots move their knees and ankles through bars.

PRACTICAL ADVICE: for learning to walk, first use the simple tree with a motor directly at the ankle. Add the real bars when the policy does not work on the robot. The torque limits of the two motors change with the angle of the foot.`,
  );
  D.table(
    s,
    [
      ['Format', 'Closed loops', 'What people do'],
      ['**URDF**, used by ROS', 'no, only trees', 'a joint copies the angle of another one (mimic)'],
      ['**SDF**, used by Gazebo', 'yes', 'a body may be the child of two joints'],
      ['**MJCF**, used by MuJoCo', 'with a condition', 'a tree, and an extra rule that holds two points together'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.8, 2.8, 5.53], fs: 18.5, rowH: [0.52, 0.8, 0.8, 0.8] },
  );
  D.txt(s, ['This item tells you which file to choose when your robot has bars in a loop.', 'With a copied angle the **picture** is right, but the **forces** are wrong: the bars carry nothing. For learning and for hits this matters.'], { x: 0.6, y: 4.6, w: 12.1, h: 1.4, fontSize: 18.5, paraSpaceAfter: 6 });
  src(s, `${cites('chignoli2024')}.`);

  await D.save('decks/A4_2_Strong_and_Gentle.pptx');
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
