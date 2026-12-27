// Deck B2_1 "What can an arm do?": node B2/B2_part1_deck.js -> decks/B2_1_What_Can_an_Arm_Do.pptx
// Numbers: B2_part1_numbers_all.py. Pictures: B2_part1_figures_3d.py, B2_part1_figures_2d.py and the older scripts B2_part1_*.py
const fs = require('fs'),
  path = require('path');
const NAME = 'What can an arm do?';
const H = require('../lib/head.js')('B2', NAME, 1, 'B2_part1_title_picture.jpg');
const { D, pres, X, A, G, S, md, src, opener, cap, lines, big, box, rows, fig, formula, HX } = H;
const N = JSON.parse(fs.readFileSync(path.join(__dirname, 'B2_part1_numbers_all.json'), 'utf8'));
const P = 'B2_part1_';
const f1 = (x) => +x.toFixed(1);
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
      valAxisMinVal: 0,
      valAxisMaxVal: o.hi,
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
    ['Introduction to Robotics, lecture B2, part 1', 'Arm types, motion planning, pick and place, factories', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
Three arms. The dark one in front is a light arm with six joints and a gripper (UR5e). The white one has seven joints (Franka). The orange one is a drawing of a classic factory arm.

Ask: "Which of these three could lift you?" Only the orange one. "Which one could you put on your kitchen table?" The other two: about 20 kilograms each.

HOW B2 IS DIVIDED
Part 1, this deck: moving through free air. Which arm (B2.1), which way (B2.2), a complete job from end to end (B2.4), and the factory around it (B2.6).
Part 2: touching. Force, teaching by hand, looking while moving, two arms, many fingers (B2.3, B2.5, B2.7, B2.8).

TWO LAYERS: the main slides need only school mathematics. The slides "Go deeper" at the end have the formulas, the limits and the literature. Links lead there and back.

SHORT VERSION (about 2 hours): B2.1 without the workspaces, the seven axes and "Your turn"; B2.2 up to "The same question, one hundred answers", then padding and "No plan found"; from B2.4 the eight steps, the chain of three, the five positions, "Small failures multiply" and the second attempt; from B2.6 the work cell, the handshake and the takt time.

From lecture A2 we use: frames and poses, forward and inverse kinematics, singularities. The words are explained again in one sentence when they appear.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 1',
    null,
    `QUESTIONS OF TODAY (2 min)
TWO SESSIONS: first B2.1 and B2.2 (about 105 minutes with the start), then B2.4, B2.6, exercise and quiz (about 95 minutes). The short version is in the notes of the first slide.

ONE EXAMPLE runs through the whole lecture: an arm brings a small block from a table into a box. First we choose the arm, then it has to pass a wall, then it does the complete job, and at the end it does the job 9,000 times in one shift.

THE MAIN IDEA: moving an arm through free air works well today, if the world is known. Most difficulties come from the words "if the world is known". Watch for them in every topic.`,
  );
  H.roadmap(s, [
    ['B2.1', 'Which arm for which job?', 'Six builds, payload, reach and precision', '45 min', X.A],
    ['B2.2', 'How does the arm get past an obstacle?', 'Motion planning with random trees, and MoveIt 2', '50 min', X.T],
    ['B2.4', 'How does one block get into one box?', 'A complete job in eight steps, and what to do when a step fails', '45 min', X.S],
    ['B2.6', 'What does a factory want?', 'Work cells, control computers, teaching, takt time', '30 min', X.G],
  ]);
  D.txt(s, '**This week in simulation:** a small arm has to bring six parts around a post. Guess before you open it: how many parts arrive in the first run?', { x: 0.6, y: 5.8, w: 12.1, h: 0.7, fontSize: 18 });

  s = D.slide(
    'Text top',
    'Arms do three kinds of work',
    ['Nearly every arm job belongs to one of three groups. The group tells you what has to be right: the **end** of the movement, the **whole way**, or the **force**.'],
    `THREE KINDS OF WORK (3 min)
Ask the students for arm jobs that they have seen, and sort them together. Packing chocolate: bring. Laser cutting: follow. Screwing a lid on a bottle: press. Painting a car: follow. Loading a machine: bring. Polishing a tap: press. Cooking pancakes: all three.

WHY THE GROUPS MATTER
Bring: the way of the hand is free, as long as it hits nothing. This freedom is what a planner uses. Today.
Follow: the path itself is the product. A weld seam 2 mm beside the joint can make the part useless.
Press: a correct position is not enough. If the surface is 1 mm higher than expected, a stiff arm pushes with a very large force. This is part 2.

LINK TO AI: learned robot programs work mostly on the first and the third group, in scenes that change. For the second group, exact programs do well.`,
  );
  for (const [i, r] of [
    ['Bring', 'Only the end counts. The way is free.', ['Pick, pack, stack', 'Load a machine', 'Hand a tool to a person'], X.A, md.MdOpenWith, 'Today: B2.2 and B2.4'],
    ['Follow', 'The way itself is the product.', ['Weld, glue, paint', 'Cut with a laser or water', 'Scan a surface'], X.S, md.MdTimeline, 'Today: B2.2'],
    ['Press', 'The force has to be right.', ['Screw, plug, insert', 'Grind, polish, wipe', 'Knead dough'], X.T, md.MdBackHand, 'Part 2: B2.3'],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 2.45, 3.89, 4.1);
    D.dot(s, x + 0.25, 2.7, 0.8, r[3], '');
    await D.icon(s, r[4], x + 0.38, 2.83, 0.54, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.25, y: 2.7, w: 2.5, h: 0.8, fontSize: 24, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 3.7, w: 3.4, h: 0.7, fontSize: 17, color: X.G });
    D.txt(s, r[2].map((q) => '- ' + q), { x: x + 0.25, y: 4.5, w: 3.45, h: 1.4, fontSize: 17, paraSpaceAfter: 6 });
    D.txt(s, r[5], { x: x + 0.25, y: 6.05, w: 3.4, h: 0.35, fontSize: 14, bold: true, color: X.G });
  }

  s = D.slide(
    'Text left',
    'More than five million arms are at work',
    [
      'The International Federation of Robotics counts industrial robots every year. In 2025, companies installed 603,000 new ones.',
      'China took **59%** of them, about nine times as many as the United States (38,400).',
      'Many of these arms repeat one movement at one place for a long time. A factory does not ask how clever they are. It asks how rarely they fail.',
    ],
    `NUMBERS (2 min)
Source: International Federation of Robotics, World Robotics 2026. Values for 2025: 603,307 installations worldwide, 354,226 in China, 38,428 in the United States, 5,079,078 robots in use at the end of the year (+9%). Electronics 142,235, car industry 138,429, together 280,664 of 603,307 = 47%.

Ask before you show the slide: "Which country installs the most robots? How many times more than the United States?" 354,226 / 38,428 = 9.2.

The statistics count industrial robots in the sense of the ISO definition: at least three axes that can be programmed. Vacuum cleaners and drones are not in it.

"Many of these arms repeat one movement" is our description of a typical use. It is not a number from the report.

The picture is a drawing made for this course, not a photo of a real factory.`,
  );
  await D.fit(s, A + P + 'topic0_row.jpg', 5.7, 1.35, 7.03, 3.6, 'Drawing: two rows of orange and yellow factory arms work on white car bodies on a line');
  big(s, 5.7, 5.08, 2.25, '5.08 M', 'in use at the end of 2025', X.A, 1.42);
  big(s, 8.09, 5.08, 2.25, '603,000', 'installed in 2025', X.S, 1.42);
  big(s, 10.48, 5.08, 2.25, '47%', 'of these went to electronics and cars', X.T, 1.42);
  src(s, 'Source: ' + D.cite('ifr2026industrial'), 5.7, 6.58, 7);

  D.courseMap(
    'B2',
    `COURSE MAP (1 min)
We come from A2 (kinematics), A3 (sensors), A4 (motors and grippers) and A5 (mechanics, and the file that describes a robot). Today these parts work together in one machine.

What comes later: C1 is about ROS 2, the software under MoveIt 2. C5 explains motion planning in general, D1 explains how a robot sees objects and chooses a grasp, D2 and D3 are about learned movements, E3 about safety.`,
  );

  // ════════════════════════════════════════════════ B2.1
  D.section('B2.1 Arm types', 'B2.1');
  s = opener(
    'B2.1',
    'Which arm for which job?',
    ['Six joints or four? Standing on the floor or hanging from the ceiling? The build of an arm decides what it does well.'],
    'About 45 minutes',
    `OPENER (1 min)
The animation shows a delta robot. Its three motors sit at the top and do not move with the hand. Only thin rods and a small plate move.

Ask: "What is this machine good at, and what can it not do?" It is very fast. It cannot lift much, it cannot reach around anything, and in this simple form it cannot tilt the hand.`,
  );
  await D.fit(s, G + P + 'slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a delta robot moves its small plate along a curve, the three motors stay at the top');

  s = D.slide(
    'Text left',
    'An arm is a chain of joints',
    [
      'A robot arm is a chain. Each **joint** of this arm has a motor that turns. A stiff part between two joints is a **link**.',
      'The chain begins at the **base**, which is screwed to the floor or a table. It ends at the **flange**, where you fix a tool: a gripper, a welding torch, a screwdriver.',
      'The last three joints are close together. They are called the **wrist**, as in your own arm.',
      'The **reach** is the largest distance from the base that the arm can work at. For this arm: 85 cm.',
    ],
    `PARTS OF AN ARM (3 min)
DEMONSTRATION: compare with your own arm. Shoulder, elbow, wrist. The upper arm and the forearm are links.

The arm in the picture is the UR5e with a two-finger gripper (Robotiq 2F-85). It is our example for the whole lecture. The same arm was used in lecture A2.

Joint 1 turns the whole arm around a vertical axis. Joints 2 and 3 are shoulder and elbow. Joints 4, 5 and 6 turn the hand.

In this course "hand" means the end of the arm with its tool.`,
  );
  await fig(s, A + P + 'topic1_parts.jpg', 'Arm with six numbered joints. Labels: base, link (upper arm), link (forearm), wrist with joints 4, 5 and 6, flange, gripper');
  src(s, 'Arm: ' + H.cites('ur5e_data') + '. Model: ' + D.cite('menagerie'), 5.7, 6.5, 7);

  s = D.slide(
    'Text left',
    'A hand needs six numbers',
    [
      'Three numbers say **where** the hand is: forward, sideways, up.',
      'Three more say **how it is turned**. Place and direction together are called the pose (lecture A2).',
      'Every joint of the arm can change one thing. So an arm that has to reach any pose needs **at least six joints**.',
      'With fewer joints, the hand cannot have every combination of the six numbers. That is fine for many jobs, and it makes the arm simpler, lighter and cheaper.',
    ],
    `SIX NUMBERS (3 min)
The animation changes one number after the other. First the hand moves along x, y and z without turning. Then it turns about x, y and z, and the point between the fingers stays where it is.

QUESTION: "Look at the joints while only one number changes. How many joints move?" Usually several at once. This is why inverse kinematics is needed: from the pose of the hand to the angles of the joints (A2.3).

EXAMPLE FOR FEWER JOINTS: a part lies flat on a table. Its place needs two numbers, its height one, its direction on the table one. Four joints are enough.

WHY "CANNOT HAVE EVERY COMBINATION" and not "some numbers are fixed": think of one link that turns about one joint. The end moves forward AND sideways, but only along a circle. Both numbers change, and they are tied to each other.

AND THE OTHER WAY ROUND: six joints are necessary, but not enough at every place. In a singularity (A2.3) six joints lose one direction.

The words "degrees of freedom" mean the same count: the hand has six, a flat part on a table has three.`,
  );
  await fig(s, G + P + 'topic1_six.gif', 'Animation: an arm moves its gripper along x, y and z and then turns it about x, y and z, a panel shows which of the six numbers changes', {
    key: 'Place: **3 numbers**. Direction: **3 numbers**. Together: **6 joints**.',
  });

  s = D.slide(
    'Title only',
    'Three arms made of turning joints',
    null,
    `CHAINS (2 min)
Let the animation run and ask for each arm: "How many joints does it have?" 6, 7, 6.

The left arm is our own drawing. The middle one is a Franka arm, the right one a UR5e. They are not drawn to scale.

A COBOT is no new build. It is an arm made to share a space with people. Most cobots have six or seven turning joints. We come back to it at the end of this topic.`,
  );
  D.img(s, G + P + 'topic1_chains.gif', 0.6, 1.3, 12.13, 3.82, 'Animation: three arms move side by side: a factory arm with six axes, an arm with seven axes, a light cobot');
  [
    ['The standard in factories. Six is the smallest number of joints for every pose of the hand.', 'Welding, painting, loading'],
    ['One joint more than necessary. The elbow can move while the hand rests.', 'Reaching into narrow places'],
    ['A light arm with six or seven joints, made to share a space with people.', 'Small companies, laboratories'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.063;
    D.txt(s, [r[0], `[[s|${r[1]}]]`], { x: x + 0.12, y: 5.25, w: 3.78, h: 1.4, fontSize: 17, paraSpaceAfter: 4 });
  });

  s = D.slide(
    'Title only',
    'Three special builds',
    null,
    `SPECIAL BUILDS (2 min)
Ask again: "How many joints? Which of them turn, which slide?" SCARA: three turn, one slides. Delta: three driven joints at the top, many passive ones. Gantry: three slide.

A QUESTION THAT WORKS WELL: "Which of these machines is a 3D printer?" The gantry. There are delta printers, too.

Many delta robots and gantries have one more joint that turns the tool about the vertical axis. It is left out in the drawing.

The three machines are drawn at the same size. In reality, a gantry can be as long as a factory hall.`,
  );
  D.img(s, G + P + 'topic1_others.gif', 0.6, 1.3, 12.13, 3.82, 'Animation: a SCARA arm, a delta robot and a gantry move side by side');
  [
    ['Two links move flat like folding doors. A rod goes straight down.', 'Pressing small parts together'],
    ['Three light legs hold one small plate. The motors stay at the top.', 'Very fast picking from a belt'],
    ['Three straight axes on a frame. It can be as large as a hall.', '3D printing, large cutting machines'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.063;
    D.txt(s, [r[0], `[[s|${r[1]}]]`], { x: x + 0.12, y: 5.25, w: 3.78, h: 1.1, fontSize: 17, paraSpaceAfter: 4 });
  });
  D.deeper(s, 'B2.G1', 'Builds and wrists');

  s = D.slide(
    'Text top',
    'Every build reaches a different space',
    ['All points that the hand can reach form the **workspace**. A data sheet gives one number for it, the reach. The shape tells you more. Look at the holes: this jointed arm does not reach the places close to its own base.'],
    `WORKSPACE (3 min)
The four pictures are drawn schematically from simple shapes with typical proportions. They show no product. Only for the delta did we test point by point whether the legs can reach it. The real edge of an arm also depends on the limits of its joints, on the tool, and on the direction in which the hand has to point.

Six or seven axes: seen from the side, a thick shell. The hole in the middle is the space of the robot itself and of the folded arm. How large it is depends on the height and on the direction of the hand.
SCARA: seen from above, a ring with a gap behind the robot. The gap comes from the joint limits.
Delta: from the side, a flat bowl. Wide in the middle, narrow at the bottom.
Gantry: a box without a hole.

QUESTION: "You want to serve a round table with the robot in the middle. Which one?" SCARA or six axes. "And a row of 30 boxes, one metre apart?" None of the four alone. Put the arm on a rail, or use a gantry.

PRACTICAL ADVICE: at the edge of the workspace the arm is stretched, and a stretched arm is close to a singularity (A2.3). Plan the job for the middle of the shell.`,
  );
  await D.fit(s, A + P + 'slide07_topic1_ws.png', 1.35, 2.35, 10.6, 4.35, 'Four workspaces, drawn schematically: a thick shell for six or seven axes, a ring for the SCARA, a flat bowl for the delta, a box for the gantry');

  s = D.slide(
    'Text left',
    'SCARA: soft sideways, stiff downwards',
    [
      'Push a SCARA arm from the **side**: it gives way a little, because only the motors hold it.',
      'Push it from **above**: it does not move, because its bearings carry the force.',
      'That helps when you press a pin into a hole. The pin slides sideways into the right place and is then pushed in firmly.',
      'Gravity does not pull on the two large joints. So the motors can be small, and the arm is fast and exact.',
    ],
    `SCARA (3 min)
The letters mean Selective Compliance Assembly Robot Arm. Compliance is the technical word for "giving way". Selective: only in some directions. Hiroshi Makino at the University of Yamanashi in Japan built the first prototype in 1978. Companies have sold such arms since 1981.

DEMONSTRATION: a door. Push it sideways with a finger, it moves. Now press on its top edge: it does not move, because the hinges carry it. A SCARA is two doors in a row.

QUESTION: "Which joints must work against gravity here, and which in a six-axis arm?" In the SCARA only the light rod with the tool. In a six-axis arm, shoulder and elbow hold everything, all the time.

LOOK FORWARD: in part 2 we do the same in software. An arm with force control can be made soft in one direction and stiff in the other.

The robot in this week's exercise is a SCARA, because two joints fit on a flat map.`,
  );
  D.card(s, 5.7, 1.35, 3.5, 5.1);
  await D.fit(s, A + P + 'slide08_topic1_scara.png', 5.9, 1.5, 3.1, 4.8, 'SCARA robot: a dark column, two horizontal links and a vertical rod with a violet tool above an orange block');
  for (const [i, r] of [
    ['Sideways', 'soft: only the motors hold it', X.S, md.MdSwapHoriz],
    ['Down', 'stiff: the bearings hold it', X.A, md.MdArrowDownward],
    ['Tilt', 'not possible with this build', X.G, md.MdBlock],
  ].entries()) {
    const y = 1.35 + i * 1.75;
    D.card(s, 9.4, y, 3.33, 1.6);
    D.dot(s, 9.62, y + 0.42, 0.76, r[2], '');
    await D.icon(s, r[3], 9.75, y + 0.55, 0.5, 'FFFFFF', r[0]);
    D.txt(s, ['**' + r[0] + '**', r[1]], { x: 10.6, y: y + 0.08, w: 2.0, h: 1.44, fontSize: 16.5, valign: 'middle', paraSpaceAfter: 3 });
  }
  src(s, 'Inventor and history: ' + D.cite('makino2014'), 5.7, 6.55, 7);

  s = D.slide(
    'Text left',
    'Delta: leave the motors at the top',
    [
      'In most arms, the first motor carries the second one, the second carries the third, and so on.',
      'A delta robot leaves its three large motors on the frame. Only thin rods and a small plate move.',
      'A common test: 25 mm up, 305 mm across, 25 mm down, and back. One maker gives **0.30 seconds** for it, with a load of 0.1 kg.',
      'You find delta robots where many light things pass by: biscuits, pills, chocolates.',
    ],
    `DELTA (3 min)
The animation shows the test cycle at one tenth of the real speed. The rods follow from the inverse kinematics of a delta robot, so you see what the machine really has to do.

The number 0.30 s comes from the data sheet of the ABB IRB 360 (type 1/1130) for 0.1 kg. 60 / 0.30 = 200 cycles per minute. With 1 kg it needs 0.36 s.

HOW HARD IS THAT? One way takes 0.15 s. With a smooth start and stop, the largest acceleration is about eight times gravity. The calculation is in B2.G2. This is why the moving part must be light: half the mass needs half the force.

DEMONSTRATION: hold a pen and move it quickly left and right by 30 cm. Then do the same with a full bottle of water.

QUESTION: "Why is the delta robot not used everywhere?" It needs a frame above the work, its space is flat, it cannot reach into a shelf, and its payload is small.

It was invented by Reymond Clavel at EPFL in Lausanne.`,
  );
  await D.fit(s, G + P + 'slide09_topic1_delta.gif', 5.7, 1.35, 7.03, 3.65, 'Animation: a delta robot carries out the test cycle 25, 305, 25 millimetres, shown ten times slower');
  big(s, 5.7, 5.12, 3.43, '0.15 s', 'for 305 mm, one way', X.A, 1.2);
  big(s, 9.3, 5.12, 3.43, '8 g', 'largest acceleration, own calculation', X.S, 1.2);
  src(s, 'Cycle time: ' + D.cite('abb_irb360') + '. Build: ' + D.cite('rey1999'), 5.7, 6.4, 7);
  D.deeper(s, 'B2.G2', 'The delta in equations');

  s = D.slide(
    'Text left',
    'With seven joints, the elbow is free',
    [
      'Put your hand flat on the table. Now move your elbow **without moving the hand**. You can, because your arm has more joints than the hand needs.',
      'The arm in the animation does the same. Its elbow swings by 29 cm.',
      'The free joint helps to avoid an obstacle, a joint limit or a singularity.',
      'It also costs something: one more motor, and the program has to choose one of many elbow positions.',
    ],
    `SEVEN JOINTS (3 min)
Start with the demonstration, before the slide text: everybody puts a hand flat on the table and moves the elbow.

Words: an arm with more joints than needed is called redundant. The movement of the joints that does not move the hand was called the null space in lecture A2 (A2.3 and A2.G6).

COMPUTED with the kinematics of the Franka arm. The elbow travels 29 cm from one end to the other. The hand moves less than a hundredth of a millimetre.

WHO DECIDES WHERE THE ELBOW GOES? A second wish: "Reach the point AND stay away from the joint limits." People do this without thinking: you eat soup with a low elbow in a crowded cafeteria.

LINK TO MACHINE LEARNING: one input with many correct outputs is a trap for a network that is trained to make the mean squared error small. Such a network learns the average of the answers, and the average of two correct elbows can be a wrong one. Lecture D2 comes back to this.`,
  );
  await D.fit(s, G + P + 'slide10_topic1_seven.gif', 5.7, 1.35, 7.03, 3.55, 'Animation: the hand of a seven-axis arm stays still while the elbow swings aside, bars show how all seven joints move');
  big(s, 5.7, 5.12, 2.25, '7', 'joints of the arm', X.INK, 1.25);
  big(s, 8.09, 5.12, 2.25, '− 6', 'numbers for the hand', X.A, 1.25);
  big(s, 10.48, 5.12, 2.25, '= 1', 'freedom for the elbow', X.S, 1.25);
  src(s, 'Calculated with a model of the Franka arm: ' + D.cite('menagerie'), 5.7, 6.5, 7);

  s = D.slide(
    'Text left',
    'The same 5 kg are heavier far out',
    [
      'Hold a full bottle close to your body. Then stretch your arm to the side. The bottle weighs the same, and your shoulder works much harder.',
      'What the shoulder feels is the **torque**: force times the length of the lever. It is measured in newton metres (Nm).',
      'The arm itself has weight, too. Stretched out, this arm needs 43 Nm for itself and 39 Nm for a load of 5 kg.',
    ],
    `PAYLOAD, THE LEVER (3 min)
DEMONSTRATION first: a full bottle, bent arm, stretched arm. After 30 seconds everybody knows what torque is.

The animation is calculated with the masses of the UR5e model, for a slow movement. The load hangs 6 cm below the flange.

READ TWO POINTS: at 30 cm the shoulder holds 14 Nm, at 80 cm it holds 83 Nm (43.3 for the arm and 39.2 for the load; with all digits 82.6). At 30 cm the folded arm even pulls a little to the other side, therefore the −1.

THE EQUATION is for the load alone: 5 kg × 9.81 m/s² × 0.80 m = 39 Nm.

The 150 Nm are the largest torque of this joint that the maker publishes. The maker warns on the same page that a program cannot use the full value. So the distance between 83 and 150 is no reserve that you may plan with: starting, stopping and friction need torque, too. B2.G3 calculates a quick start.

QUESTION: "Why do many large factory arms have a counterweight or a spring at the shoulder?" It carries a part of the arm's own weight, so the motor does not have to.`,
  );
  await fig(s, G + P + 'topic1_stretch.gif', 'Animation: an arm moves a 5 kg cube from 30 to 80 centimetres; the torque at the shoulder grows from 14 to 83 newton metres, the published maximum is 150');
  formula(s, P + 'eq_tau', ['[[s|m]]: load, g: 9.81 m/s²', '[[t|r]]: distance to the shoulder'], 5.7, 5.12, 7.03, 0.95, { fs: 17, split: 4.35, size: 14.5 });
  src(s, 'Own calculation with the model of the UR5e, rounded. Maximum: ' + D.cite('ur_torques'), 5.7, 6.2, 7);
  D.deeper(s, 'B2.G3', 'Payload in detail');

  s = D.slide(
    'Text left',
    'Payload has small print',
    [
      'The data sheet of our arm says: **payload 5 kg**.',
      '**The gripper counts.** It is a part of the load.',
      '**The distance counts.** A long box has its weight far from the flange. The farther out, the fewer kilograms.',
      '**Speed counts.** A quick start or stop needs torque as well.',
    ],
    `PAYLOAD, SMALL PRINT (3 min)
CALCULATE TOGETHER: payload 5 kg. The gripper of our example weighs about 1 kg. What is left for the part? 4 kg.

EXAMPLE FOR THE DISTANCE: a 5 kg cube of steel has an edge of 8.6 cm. Its centre is close to the flange. A wide box of 5 kg whose centre is 40 cm away from the flange pulls with an extra 20 Nm on the wrist. For the wrist joints of this arm the maker publishes 28 Nm at most, and not all of it can be used.

SPEED: an arm that is within its limits at half speed can stop with an error at full speed. The first thing to try is a lower acceleration, not a lower speed.

QUESTION: "The part weighs 4.5 kg. Which arm do you buy?" Not the 5 kg one. 4.5 + 1 = 5.5 kg.

The weight of 1 kg for the gripper is a rounded example.`,
  );
  {
    const y0 = 1.35;
    D.card(s, 5.7, y0, 7.03, 3.1);
    D.txt(s, 'What is left for the part?', { x: 5.95, y: y0 + 0.12, w: 6.5, h: 0.45, fontSize: 18, bold: true, valign: 'middle' });
    const u = 6.4 / 5;
    s.addShape(S.rect, { x: 6.0, y: y0 + 0.85, w: 5 * u, h: 0.62, fill: { color: X.G }, line: { type: 'none' }, objectName: 'Payload' });
    D.txt(s, 'Payload of the arm: 5 kg', { x: 6.15, y: y0 + 0.85, w: 5, h: 0.62, fontSize: 17, bold: true, color: X.W, valign: 'middle' });
    s.addShape(S.rect, { x: 6.0, y: y0 + 1.75, w: u, h: 0.62, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Gripper' });
    D.txt(s, 'Gripper 1 kg', { x: 6.0, y: y0 + 1.75, w: u, h: 0.62, fontSize: 14, bold: true, color: X.W, valign: 'middle', align: 'center' });
    s.addShape(S.rect, { x: 6.0 + u, y: y0 + 1.75, w: 4 * u, h: 0.62, fill: { color: X.S }, line: { type: 'none' }, objectName: 'Part' });
    D.txt(s, 'Part: 4 kg at most', { x: 6.2 + u, y: y0 + 1.75, w: 4, h: 0.62, fontSize: 17, bold: true, color: X.W, valign: 'middle' });
    D.txt(s, 'Close to the flange, slow start and stop.', { x: 5.95, y: y0 + 2.52, w: 6.5, h: 0.4, fontSize: 15, color: X.G });
  }
  key(s, 'Before you choose an arm, ask for the weight of the part, the weight of the gripper, and their distance from the flange.', 5.7, 4.65, 7.03, 1.45);
  src(s, 'Payload: ' + D.cite('ur5e_data') + '. Gripper: a rounded example', 5.7, 6.2, 7);

  s = D.slide(
    'Text top',
    'Three ways to give the arm a point',
    ['**Repeatability** says how well an arm comes back to a stored point. **Accuracy** says how well it finds a point that is only given in numbers. The second is usually worse (A2.2).'],
    `REPEATABILITY AND ACCURACY (4 min)
Repeatability: drive the arm to a point by hand, store the joint angles, go away, come back many times. The scatter is a few hundredths of a millimetre, because the same small errors happen every time.

Accuracy: ask for x = 500.0 mm, y = 200.0 mm. The controller computes joint angles with its model of the arm. The model is never perfect: a link is a little longer than in the drawing, a joint zero is wrong by a hundredth of a degree, the arm bends under the load.

A MEASURED EXAMPLE: Slamani and others measured a factory arm (ABB IRB 1600) in 2012. It came back to a point within 0.037 mm. Along straight lines it was wrong by up to 0.65 mm. The two values come from two different tests, so do not read a fixed factor into them. The message is the size: hundredths of a millimetre against tenths.

QUICK CALCULATION: 0.02 degrees = 0.00035 rad, at 0.85 m that is 0.3 mm, from one single joint.

QUESTION FOR AI STUDENTS: "A network looks at a camera picture 30 times per second and corrects the hand. Which of the two numbers matters now?" Neither very much. The camera corrects the errors of the arm. This is one reason why cheap arms are good enough for much of robot learning. It is also the idea of visual servoing (B2.7).`,
  );
  cols3(s, [
    ['Show it the point', 'You move the arm to the part and press “store”. This needs **repeatability**.', '0.04 mm', 'measured on a factory arm', X.S],
    ['Calculate the point', 'A drawing or a camera gives x, y, z. This needs **accuracy**.', '0.65 mm', 'the same arm, along straight lines', X.A],
    ['Look while moving', 'A camera sees hand and part. The arm corrects until they meet.', 'camera', 'its errors count now', X.T],
  ], 2.5, 3.65, { th: 1.3 });
  src(s, 'Measured on an ABB IRB 1600: ' + D.cite('slamani2012'), 0.6, 6.27, 12);
  D.deeper(s, 'B2.G4', 'How to measure both');

  s = D.slide(
    'Title only',
    'Five real arms and their numbers',
    null,
    `DATA SHEETS (4 min)
Values from the data sheets of the makers, read in December 2026. The KUKA values come from the robot library of RoboDK.

LET THE STUDENTS FIND PATTERNS, two minutes in pairs:
1. Repeatability and size: the SCARA has the smallest value. It also has the shortest and simplest chain. The table says nothing about accuracy: that number is usually not on the data sheet.
2. The Franka arm comes back to a point less exactly than the UR5e. Is it a worse robot? No. It has a torque sensor in each of its seven axes and accepts commands 1000 times per second. It is made for touching and for research. Read the numbers together with the job.
3. Payload divided by the arm's own weight is about one fifth. B2.G3 has the numbers.

WHAT IS NOT IN THE TABLE: speed under load, noise, price, service, spare parts after ten years, and how good the software is. For a company the last three often decide.

QUESTION: "Which one would you buy for a student laboratory?" There is no single right answer. Safety near people, a good interface for programmers and a good simulation model are strong arguments.

For the delta robot, the reach is the radius of its round working area. It is sold in several sizes.`,
  );
  D.table(
    s,
    [
      ['Arm', 'Payload and reach', 'Repeatability', 'Made for'],
      ['**Universal Robots UR5e**, cobot', '5 kg, 850 mm', '0.03 mm', 'Loading, packing, screws'],
      ['**Franka Research 3**, seven joints', '3 kg, 855 mm', '0.1 mm', 'Research, tasks with contact'],
      ['**FANUC SR-6iA**, SCARA', '6 kg, 650 mm', '0.01 mm', 'Fast assembly on a table'],
      ['**ABB IRB 360**, delta', '1 to 8 kg, 565 to 800 mm', '0.1 mm', 'Picking from a belt'],
      ['**KUKA KR 210**, six axes', '210 kg, 2696 mm', '0.06 mm', 'Car bodies, spot welding'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.3, 2.9, 2.0, 2.93], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '**Read the numbers together with the job.** The Franka arm repeats a point less exactly than the UR5e, but it measures the torque in every joint. That helps when it has to touch things.', { x: 0.6, y: 5.25, w: 12.1, h: 0.8, fontSize: 18 });
  src(s, 'Data sheets, read in December 2026: ' + H.cites('ur5e_data', 'fr3_datasheet', 'fanuc_sr6ia', 'abb_irb360', 'robodk_kr210'), 0.6, 6.3, 12);

  s = D.slide(
    'Text left',
    'Safe is the job, never the arm alone',
    [
      'A **cobot** (collaborative robot) is an arm made to share a space with people. Often it is light and round and can stop at a contact.',
      'With a knife in its hand, this is not enough.',
      'So the safety standard ISO 10218 (edition 2025) speaks of collaborative **applications**. Somebody has to check the risks of the whole job: the **risk assessment**.',
      'Without people near it, a classic arm is often better.',
    ],
    `COBOT (3 min)
Ask first: "Is this arm safe?" while pointing at any cobot picture. The right answer: "With which tool, which part, which speed, and who stands where?"

WHAT THE STANDARD MEANS by a collaborative application: person and robot share a space while the robot works, and measures against the risks were chosen and tested. Two examples of such measures: (1) the arm limits its force, so that a contact does no harm; (2) sensors watch the distance, and the arm slows down or stops before a contact. In the second case the arm can be a large, ordinary one.

THE TWO BOXES are examples of what a risk assessment may find, not a rule. "Perhaps no fence" still means: checked, measured, written down. "More protection" can be a fence, a light curtain, a scanner, or a lower speed.

What makes the machine itself gentle: low moving mass (about 20 kg instead of 1000), limited force, measured joint torques, round covers without gaps for fingers, a fast stop. All this reduces the harm of a contact. It cannot make a knife round.

STANDARD: part 1 of ISO 10218 is about the robot, part 2 about the application and the cell. Both have a new edition of 2025. The former document ISO/TS 15066 on contact with people is now part of it. Lecture E3 looks at the standards.

QUESTION: "A cobot carries a glass bottle over a workbench where a person works. Which risks remain?" The bottle falls, the bottle breaks, a finger is caught between bottle and table.

IN PRACTICE many cobots stand behind a scanner that slows them down when a person comes near.`,
  );
  for (const [i, r] of [
    ['Perhaps no fence', ['Soft gripper, light carton', 'Slow near the person', 'Forces were measured'], X.OK, md.MdCheckCircle],
    ['More protection', ['Knife, needle, hot metal', 'Heavy or sharp part', 'Full speed'], X.A, md.MdFence],
  ].entries()) {
    const x = 5.7 + i * 3.6;
    D.card(s, x, 1.35, 3.43, 3.3);
    D.dot(s, x + 0.25, 1.6, 0.8, r[2], '');
    await D.icon(s, r[3], x + 0.38, 1.73, 0.54, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.2, y: 1.6, w: 2.1, h: 0.8, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[1].map((q) => '- ' + q), { x: x + 0.25, y: 2.65, w: 3.0, h: 1.9, fontSize: 17, paraSpaceAfter: 9 });
  }
  key(s, 'Two examples. The same arm can stand in both boxes: arm, tool, part, speed and place decide.', 5.7, 4.85, 7.03, 1.4);
  src(s, 'ISO 10218-1 and ISO 10218-2 (2025); ' + D.cite('hartmann2026'), 5.7, 6.45, 7);

  s = D.slide(
    'Title only',
    'Your turn: which arm would you send?',
    null,
    `EXERCISE IN PAIRS (5 min)
Three minutes in pairs, then collect. Accept every answer that is justified with a number: weight, reach, speed or direction.

If students work alone, tell them to write down four answers before they look at the next slide.

OPTIONAL FIFTH JOB: "Paint the hull of a ship." A gantry, an arm on a vehicle, or a drone.`,
  );
  for (const [i, r] of [
    ['1', 'Biscuits', '120 per minute, 20 g each, lying flat on a belt', X.A, md.MdCookie],
    ['2', 'Plugs', 'Press small plugs into a circuit board, 0.05 mm, always from above', X.S, md.MdPower],
    ['3', 'Car doors', '30 kg, take them from a rack and hold them against the car', X.T, md.MdDirectionsCar],
    ['4', 'Dishes', 'Empty a dishwasher in a cafeteria while people walk past', X.OK, md.MdRestaurant],
  ].entries()) {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.35 + Math.floor(i / 2) * 2.12;
    D.card(s, x, y, 5.95, 1.95);
    D.dot(s, x + 0.3, y + 0.47, 1.0, r[3], '');
    await D.icon(s, r[4], x + 0.47, y + 0.64, 0.66, 'FFFFFF', r[1]);
    D.txt(s, r[0] + '  ' + r[1], { x: x + 1.6, y: y + 0.25, w: 4.1, h: 0.5, fontSize: 22, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 1.6, y: y + 0.8, w: 4.1, h: 0.95, fontSize: 17 });
  }
  D.txt(s, '**Give one number as a reason:** weight, reach, speed, precision, or the directions that the hand needs. Which of the four jobs is still difficult today? Write your answers down. Ours are on the next slide.', { x: 0.6, y: 5.75, w: 12.1, h: 0.85, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Our four answers',
    null,
    `ANSWERS (2 min)
1 BISCUITS: a delta robot makes up to 200 test cycles per minute with very light parts, and the job is only from above. On paper one robot is enough. In practice you take two, because biscuits do not arrive evenly.
2 PLUGS: SCARA. Stiff downwards, soft sideways, comes back within 0.01 mm. This makes it a good candidate, not yet a solution: 0.01 mm is repeatability. Whether the plug goes in also depends on how exactly the board lies there, how much the plugs differ, and how well the points were taught or calibrated. Add up these errors, then test.
3 CAR DOORS: a large six-axis arm. 30 kg plus gripper is far too much for a cobot with 5 kg.
4 DISHES: a light arm with six or seven joints, slow, with a soft gripper. The seventh joint helps to reach into the machine. The plates differ, they are wet, people walk past, and the place was not made for robots.

Jobs 1 to 3 are done by robots in many factories. Job 4 is a subject of research and of young companies.`,
  );
  D.table(
    s,
    [
      ['Job', 'Our choice', 'The number that decides'],
      ['**1  Biscuits**', 'Delta', '120 per minute. A delta robot makes up to 200 test cycles per minute with very light parts'],
      ['**2  Plugs**', 'SCARA', '0.05 mm, only from above. It repeats a point within 0.01 mm and is stiff downwards. A first choice, to be tested'],
      ['**3  Car doors**', 'Large six-axis arm', '30 kg plus gripper, in every direction'],
      ['**4  Dishes**', 'Light arm with six or seven joints', 'Many directions, slow because of the people. **This is the difficult one:** wet plates, always different'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 3.4, 6.63], fs: 17, rowH: [0.48, 0.85, 0.85, 0.85, 1.05] },
  );
  D.txt(s, 'The first three jobs are the same every time. The fourth one changes with every plate. This difference returns in every topic of today.', { x: 0.6, y: 5.75, w: 12.1, h: 0.85, fontSize: 18 });

  // ════════════════════════════════════════════════ B2.2
  D.section('B2.2 Motion planning with MoveIt 2', 'B2.2');
  s = opener(
    'B2.2',
    'Past the wall, but how?',
    ['The arm knows where it is and where it has to go. A wall stands in between. A program has to find a way for six joints at the same time, before anything moves.'],
    'About 50 minutes',
    `OPENER (1 min)
The dotted line is the way of the gripper. A program found it in a few milliseconds.

Ask: "Why does the arm not go straight?" The gripper could pass in several ways, but the elbow and the forearm must pass too. The whole body has to fit through, and this makes arms difficult.

FOR THE STUDENTS: this is the search problem from your algorithms course, in a space with six dimensions, where nobody gives you the graph. Lecture C5 treats planning in general. Here we want to understand what the software for arms does.`,
  );
  await D.fit(s, G + P + 'slide16_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a six-axis arm moves around a wall with a shelf, a dotted line shows the way of its gripper');

  s = D.slide(
    'Text left',
    'The goal is right, the way is wrong',
    [
      'Inverse kinematics (A2.3) gives the joint angles that belong to a pose of the hand. The simplest idea: turn every joint evenly from the start to the goal.',
      'On the left, the arm hits the wall. Start and goal were correct, but the program never looked at the positions in between.',
      'On the right, a **planner** first searched a way in a model and tested every step of it. Then the arm moved.',
    ],
    `WHY PLAN? (3 min)
Let it run once without words. Ask: "Which joint is guilty?" No single joint. All of them turned as ordered.

BOTH SIDES: same arm (UR5e with a two-finger gripper), same start, same goal. The path on the right was found by the method that we see in a few minutes (RRT-Connect, written for this course in Python, contact tests by the physics engine MuJoCo). The planner sees the arm as capsules and the gripper as one box around the open fingers. Afterwards we tested the finished path once more with the drawn gripper: no contact.

HOW MANY TESTS? In 100 runs the planner needed ${N.checks[0]} contact tests on average (median), at least ${N.checks[1]}, at most ${N.checks[2]}.

A COMMON MISTAKE with a real arm: people send joint angles directly to the controller, because it worked for the first five targets. The sixth target is behind something. Many arms do not feel the table before they hit it.`,
  );
  await fig(s, G + P + 'slide17_topic2_plan2.gif', 'Animation: on the left the arm turns every joint directly to the goal and hits a wall, on the right a planned path leads around it', {
    key: 'The whole arm has to fit through: shoulder, elbow, forearm, wrist and gripper.',
    src: 'Simulated for this course: UR5e with a two-finger gripper, same start and goal on both sides',
  });

  s = D.slide(
    'Text top',
    'The planner sees a world of simple shapes',
    ['A planner works with a model of the world, the **planning scene**. It contains boxes, balls and cylinders, a little larger than the real things. Simple shapes are fast to test, and a little too large is safer than a little too small.'],
    `PLANNING SCENE (3 min)
LEFT: the world. RIGHT: the same world in the model.

Compare the plant. In reality there is space between the leaves. In the model it is one block. The planner will never push the arm between the leaves. Is that good? Nearly always.

Compare the cup: the handle is gone. If you want to GRASP the handle, this model is useless. Then you need the exact shape, but only for this one object.

NUMBERS: the detailed surface of this arm has about 187,000 triangles. The simple model of the picture has 27 shapes: 23 for the arm with its gripper, and 4 for the wall, the shelf, the cup and the plant. The floor is one more. (The planner of the other slides uses an even simpler model: 13 shapes, because one box stands for the whole gripper.)`,
  );
  await D.fit(s, A + P + 'slide19_topic2_scene_true.jpg', 0.6, 2.35, 4.55, 3.85, 'A robot arm at a wall with a shelf, a cup and a plant');
  await D.fit(s, A + P + 'slide19_topic2_scene_model.jpg', 5.3, 2.35, 4.55, 3.85, 'The same scene in the model: the arm made of capsules, wall, cup and plant as violet boxes');
  cap(s, 'What we see', 0.6, 6.25, 4.5, 0.35);
  cap(s, 'What the planner sees', 5.3, 6.25, 4.5, 0.35);
  big(s, 10.05, 2.35, 2.68, '187,000', 'triangles in the surface of this arm', X.G, 1.5);
  big(s, 10.05, 4.02, 2.68, '27', 'simple shapes in the model, arm and world together', X.T, 1.7);

  s = D.slide(
    'Title only',
    'Tell the planner what has changed',
    null,
    `KEEPING THE MODEL TRUE (3 min)
HOW OBJECTS GET INTO THE SCENE
1 By hand: "a box, 60 × 80 × 75 cm, at this place". Good for tables, walls, machines.
2 From a depth camera. The space is divided into small cubes. Every cube that contains a measured point is blocked. In MoveIt this map is called OctoMap. It is handy for unknown things.

UNKNOWN SPACE: a camera sees only the front of a thing. What is behind it? You have to decide whether unknown means free. For a robot near people: no.

OBJECT IN THE HAND: when the hand grips a broom, the broom becomes a part of the robot. If you forget this step, the arm avoids the wall and the broom does not. In MoveIt this is called an attached object.

ASK: "What happens if somebody puts a chair next to the robot after the planning, but before the movement?" The arm hits the chair. The plan was made for the world of a moment ago.`,
  );
  for (const [i, r] of [
    ['A fixed thing', 'Table and wall are measured once and entered as boxes.', 'Wrong by 2 cm? Then the arm is wrong by 2 cm, too.', X.S, md.MdTableRestaurant],
    ['A new thing', 'A depth camera fills small cubes wherever it sees a surface.', 'It cannot see behind things. Unknown space should count as blocked.', X.T, md.MdOutlineVideocam],
    ['A thing in the hand', 'From the moment of the grip it is a part of the arm.', 'If you forget this, the arm avoids the wall, but the broom in its hand hits it.', X.A, md.MdOutlineBackHand],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.4, 3.89, 3.85);
    D.dot(s, x + 0.25, 1.65, 0.8, r[3], '');
    await D.icon(s, r[4], x + 0.4, 1.8, 0.5, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.22, y: 1.65, w: 2.6, h: 0.8, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, [r[1], `[[g|${r[2]}]]`], { x: x + 0.25, y: 2.65, w: 3.45, h: 2.5, fontSize: 18, paraSpaceAfter: 8 });
  }
  key(s, 'The planner only knows its model. If the model is wrong, a perfect plan ends in a collision.', 0.6, 5.5, 12.13, 0.85, 19);
  src(s, 'MoveIt documentation (planning scene monitor); map of small cubes: ' + D.cite('hornung2013'), 0.6, 6.5, 12);

  s = D.slide(
    'Text left',
    'Does it touch? First roughly, then exactly',
    [
      'The planner asks again and again: “Does the arm touch anything in this position?” Two steps make the answer fast.',
      '**1. Roughly.** Put a box around every part. If two boxes do not overlap, the parts inside cannot touch. Most pairs are finished here.',
      '**2. Exactly.** Compare the real shapes, but only for the few pairs that are left.',
      'Here 54 pairs are compared roughly. Mostly about five need the second step.',
    ],
    `COLLISION CHECKING (3 min)
Vocabulary: a contact that nobody wants is a collision. The rough test is called broad phase, the exact test narrow phase. MoveIt 2 uses the library FCL for both.

IN THE ANIMATION: the arm drives towards the wall. Orange boxes overlap with another box. Until the last picture the exact test says "no contact", although boxes overlap. In the last picture the arm really touches.

NUMBERS: 13 simple shapes (10 of the arm with its tool, 3 of the scene). Every shape with every other makes 78 pairs. 24 of them need no test, for example neighbours. For 3000 random arm positions, 5.0 pairs of 54 were left after the rough step on average.

SPEED: one test of the whole arm took less than 0.01 ms on our computer. Planning one path took about ${N.ms_here[0]} ms (median of 100 runs).

LINK TO AI: graphics cards can test thousands of arm positions at the same time. Newer planners use this (for example cuRobo).`,
  );
  await fig(s, G + P + 'topic2_rough.gif', 'Animation: an arm moves towards a wall, every part has a box around it; boxes that overlap are orange; in the last picture the exact test reports contact', {
    key: 'Most of the work is saved by asking a **cheap question first**.',
    src: 'Calculated for this course. Method: ' + D.cite('pan2012'),
  });
  D.deeper(s, 'B2.G5', 'Collision checking');

  s = D.slide(
    'Text left',
    'Some pairs are allowed to touch',
    [
      'Two neighbouring links always touch. So the software has a list of allowed pairs.',
      'The fingers **must** touch the block when they grip it. In this moment, and only then, the program allows the pair “fingers and block”.',
      'If you forget this, the planner refuses the last centimetre: “goal in collision”.',
    ],
    `ALLOWED PAIRS (2 min)
The list is called the allowed collision matrix.

Read the row "fingers and block" aloud: forbidden while moving, allowed while gripping. Forgetting this is one of the most common beginner's mistakes in MoveIt: the last centimetre is refused, because the block is an obstacle. Then people look for the mistake in the inverse kinematics.

QUESTION: "Which pairs are allowed when the arm puts the block on a shelf?" Block and shelf, in addition to fingers and block.

THE LAST ROW: the block stands on the table and touches it. When the hand lifts the block, the program has to allow this contact for a moment.`,
  );
  D.table(
    s,
    [
      ['Pair', 'While moving', 'While gripping'],
      ['Upper arm and forearm', 'no test', 'no test'],
      ['Forearm and base', 'forbidden', 'forbidden'],
      ['Hand and wall', 'forbidden', 'forbidden'],
      ['**Fingers and block**', '[[a|forbidden]]', '[[k|allowed]]'],
      ['Held block and table', 'forbidden', 'allowed'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.7, 2.2, 2.13], fs: 17, rowH: [0.48, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, 'Before you search for a mistake in your mathematics, look at this list.', 5.7, 5.4, 7.03, 0.8);
  src(s, 'MoveIt documentation (planning scene)', 5.7, 6.4, 7);

  s = D.slide(
    'Text left',
    'The whole arm becomes one point',
    [
      'Draw a map with one axis for every joint. Here: shoulder angle to the right, elbow angle up.',
      'Now the position of the **whole arm** is one point on this map. When the arm moves, the point moves.',
      'Every point where the arm would touch the post is red. The round post has become a long, strange shape.',
      'Planning is now an ordinary task: **find a line from start to goal that avoids the red area.**',
    ],
    `THE JOINT MAP (4 min)
This is the most important picture of the topic. Give it time.

First look at the left side alone: shoulder turns, elbow turns. Then the point on the right. Ask: "The shoulder turns further to the left, the elbow stays. Where does the point go?" Straight to the right. "Now only the elbow stretches. And now?" Straight up. Let a student come to the front and show it with a finger.

Then ask: "Why is the red shape not round, although the post is round?" It is no picture of the post. It is a list of all arm positions that touch it: near the hand, near the elbow, from the left and from the right. In this example only the forearm can touch the post, the upper arm is too short.

The technical name is configuration space. Tomás Lozano-Pérez made the idea known around 1979 to 1983.

Every topic with a joint map in later lectures (C5) uses the same idea.

THIS WEEK'S EXERCISE shows exactly this map, live, for a small arm with two joints.`,
  );
  await fig(s, G + P + 'slide21_topic2_cspace.gif', 'Animation: a two-joint arm next to a post, and the same arm as one point on a map of its two joint angles, where the post is a long red shape', {
    key: 'A complicated body in a simple room becomes **a simple point in a complicated room**.',
    src: 'Idea: ' + D.cite('lozanoperez1983'),
  });

  s = D.slide(
    'Text left',
    'For six joints the map is too large to draw',
    [
      'With two joints and steps of 1°, the map has 360 × 360 fields.',
      'Every further joint multiplies the number by 360. With six joints, a computer that tests a million fields per second would need **69 years**.',
      'So no planner for arms draws the whole map. It only asks about single points.',
      'Which points? One good answer is: random ones. The next slide shows how.',
    ],
    `THE SIZE OF THE MAP (2 min)
CALCULATE TOGETHER: 360² = 129,600. 360⁶ = 2.18 × 10¹⁵. At one microsecond per field: 2.18 × 10⁹ seconds = 69 years.

This growth has a name: the curse of dimensionality. AI students know it from machine learning, where data become thin in many dimensions.

ASK: "Would steps of 5 degrees help?" 72⁶ = 1.4 × 10¹¹ fields, 39 hours at one microsecond each. Better, still useless, and thin objects slip through.

The exercise has only two joints. Its planner can test the whole map, in steps of 5 degrees: 69 × 61 = 4,209 points. That works for two joints, and it is a good comparison with the next slide.`,
  );
  {
    const L = [['2 joints', 129600, '130,000 fields', '0.1 seconds', X.S, 0.42], ['3 joints', 0, '47 million', '47 seconds', X.S, 0.63], ['4 joints', 0, '17 billion', '4.7 hours', X.T, 0.84], ['6 joints', 0, '2.2 million billion', '69 years', X.A, 1.26]];
    D.txt(s, 'Fields of the map in steps of 1°, and the time at one million tests per second', { x: 5.7, y: 1.35, w: 7.03, h: 0.4, fontSize: 16, bold: true });
    L.forEach((r, i) => {
      const y = 1.95 + i * 1.12;
      D.card(s, 5.7, y, 7.03, 1.0);
      D.txt(s, r[0], { x: 5.95, y, w: 1.4, h: 1.0, fontSize: 19, bold: true, valign: 'middle' });
      D.txt(s, r[2], { x: 7.4, y, w: 2.75, h: 1.0, fontSize: 19, valign: 'middle' });
      D.txt(s, r[3], { x: 10.2, y, w: 2.4, h: 1.0, fontSize: 24, bold: true, color: r[4], valign: 'middle', align: 'right' });
    });
  }

  s = D.slide(
    'Text left',
    'Two trees that grow towards each other',
    [
      '**1.** Choose a random point on the map.',
      '**2.** From the nearest point of the first tree, take one short step towards it. No contact? Keep the step.',
      '**3.** Let the other tree grow towards this new point as far as it can.',
      '**4.** Change the roles and repeat, until the trees meet.',
      'One tree starts at the start, the other at the goal. The program never sees the red area. It only gets a yes or no for every step.',
    ],
    `RANDOM TREES (4 min)
The name is RRT-Connect: rapidly exploring random trees, connected (Kuffner and LaValle, 2000). It is a usual choice in MoveIt 2. More about this family: B2.G7 here and lecture C5.

DEMONSTRATION: two students at two corners of the board, each with a marker. A third student closes the eyes and taps a random point. The first one draws a short line from the nearest point of the own drawing towards the tapped point. The second one draws towards the end of this line, step by step. Then they change roles. After a few taps the drawings meet.

IN THE ANIMATION: ${N.trees.random_points} random points, ${N.trees.growth_steps} attempts to grow a branch, ${N.trees.points_in_trees[0] + N.trees.points_in_trees[1]} points in both trees. The yellow path has ${N.trees.path} points. After cutting corners ${N.trees.short} are left. We chose a short run for the film: in 100 runs, the middle value was ${N.trees.median_random_points} random points.

QUESTION: "Is this machine learning?" No, nothing is learned. But the combination exists: a network that suggests better points than pure chance.`,
  );
  await D.fit(s, G + P + 'topic2_trees.gif', 5.7, 1.35, 7.03, 3.55, 'Animation: a teal tree grows from the start, a violet tree from the goal, around the red area of the joint map until they meet; then the corners of the path are cut');
  big(s, 5.7, 5.08, 2.25, String(N.trees.random_points), 'random points in this run', X.T, 1.25);
  big(s, 8.09, 5.08, 2.25, String(N.trees.points_in_trees[0] + N.trees.points_in_trees[1]), 'points in both trees', X.S, 1.25);
  big(s, 10.48, 5.08, 2.25, `${N.trees.path} → ${N.trees.short}`, 'path points after cutting corners', X.OK, 1.25);
  src(s, 'Method (RRT-Connect): ' + D.cite('kuffner2000') + '. Animation: own program', 5.7, 6.45, 7);
  D.deeper(s, 'B2.G7', 'Random trees in numbers');

  s = D.slide(
    'Title only',
    'Strengths and limits of random trees',
    null,
    `STRENGTHS AND LIMITS (2 min)
STRONG: six or seven joints are no problem. The method needs only a yes-or-no test. It is fast.

LIMIT: a narrow gap, for example a peg that has to go into a hole. The chance to hit the gap by luck is tiny. A straight, slow movement at the end is the better tool for it.

THE LAST POINT is important for people who come from software: "not found" is no proof. If there is no way, the planner does not notice it. It searches until its time is over.

QUESTION: "The planner searched for 5 seconds and found nothing. What do you know now?" Only this: in 5 seconds it found nothing.`,
  );
  [
    ['Strengths', ['Works with six, seven or more joints', 'Needs only the answer yes or no', 'Often ready after some hundred tests'], X.OK],
    ['Limits', ['Narrow gaps: a random point rarely falls into them', 'Every run gives another path', 'It cannot say “there is no way”. It only runs out of time'], X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.4, 5.95, 3.4);
    D.card(s, x, 1.4, 0.12, 3.4, { fill: r[2], r: 0.02 });
    D.txt(s, r[0], { x: x + 0.4, y: 1.6, w: 5.2, h: 0.5, fontSize: 24, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1].map((q) => '- ' + q), { x: x + 0.4, y: 2.3, w: 5.3, h: 2.4, fontSize: 19, paraSpaceAfter: 10 });
  });
  key(s, ['**“Not found” does not mean “impossible”.**', 'Give the planner more time, or a point in between, and it may find the way.'], 0.6, 5.1, 12.13, 1.25, 19);

  s = D.slide(
    'Text left',
    'From a found path to a good movement',
    [
      'The first path of a random planner has many needless corners. Three more steps make it useful.',
      '**Cut corners.** Take two points of the path and test the straight line between them. Free? Then drop everything in between.',
      '**Round the corners,** so that the arm does not stop at each of them.',
      '**Add the times:** as fast as possible, but no joint above its limit.',
    ],
    `AFTER THE PLANNER (3 min)
Own simulation at the wall, 100 runs, middle values (median). The arm keeps a distance of 1 cm in the model.

If the arm stops at every point of the first path: ${N.seconds_raw_short_rounded[0]} s. After cutting corners: ${N.seconds_raw_short_rounded[1]} s. With rounded corners and the fastest allowed speeds: ${N.seconds_raw_short_rounded[2]} s. The limits: 180 degrees per second (data sheet) and 450 degrees per second squared (our assumption).

These steps cost some hundredths of a second of computing time. For a robot that does the same movement 5,000 times a day, ${f1(N.seconds_raw_short_rounded[0] - N.seconds_raw_short_rounded[2])} seconds each time are more than six hours.

EVERY STEP CHANGES THE PATH, so every step tests the new path for contacts. Rounding a corner cuts it off, and an arm that was free before can touch now. In our program a curve that is not free is made smaller. If no size is free, the corner stays, and the arm stops there. This happened in ${N.runs_with_a_stop_at_a_corner} of the 100 runs.

IN MOVEIT 2 these steps run automatically after the planner. If the arm moves with stops and jerks, look here first.

THE FIRST RUN ON A REAL ARM: test the program in simulation. Then use the slow mode of the robot, follow the rules of your laboratory, and keep everybody out of the reach of the arm. A low speed alone protects nobody: a hand can be caught at any speed. B2.6 shows the devices that are made for protection.

BEFORE ANYBODY TOUCHES OR REPAIRS THE ARM: the arm lies down on a support, its power is disconnected, and somebody has checked it (A5.7). An emergency stop is not enough. It is an additional measure and replaces no other protection.

QUESTION: "Is the path now the best one?" No. It is a good path near the first path. If the first one went over the wall and the best one goes past its side, cutting corners will not find it.`,
  );
  bar(s, ['As found, stop at every point', 'Corners cut, stop at every point', 'Corners cut and rounded'], [['Seconds', N.seconds_raw_short_rounded.map(f1), 't']], 5.7, 1.35, 7.03, 3.6, {
    title: 'Time for the same job in seconds',
    hi: 8,
    cf: 15,
    df: 18,
    fmt: '0.0',
    alt: `Bar chart: ${f1(N.seconds_raw_short_rounded[0])} s for the path as found, ${f1(N.seconds_raw_short_rounded[1])} s with corners cut, ${f1(N.seconds_raw_short_rounded[2])} s with corners cut and rounded`,
  });
  key(s, ['**A new program: first in simulation, then slowly on the arm.**', 'Nobody within reach, one hand at the stop button.'], 5.7, 5.1, 7.03, 1.2, 17);
  src(s, 'Own simulation, middle value of 100 runs. Method: ' + H.cites('geraerts2007', 'kunz2012'), 5.7, 6.45, 7);

  s = D.slide(
    'Text left',
    'The same question, one hundred answers',
    [
      'We asked the planner the same question 100 times: same arm, same wall, same start, same goal. Every line is the way of the gripper in one answer.',
      `It found a way every time, and every time another one. The movements take from **${N.seconds_final_min_max[0].toFixed(1)} to ${N.seconds_final_min_max[1].toFixed(1)} seconds**.`,
      '**Same job all day?** Plan several times, take the best path, look at it and store it.',
      '**New scene every time?** Plan every time, and accept that some paths look strange.',
    ],
    `RANDOMNESS (3 min)
Own simulation, 100 runs with 100 different random seeds. All 100 found a path. Middle time of the finished movement ${N.seconds_raw_short_rounded[2]} s, shortest ${N.seconds_final_min_max[0]} s, longest ${N.seconds_final_min_max[1]} s.

QUESTION: "Your robot works perfectly in the morning. In the afternoon it waves its elbow in front of your face. What happened?" Nothing broke. The planner used other random numbers.

THREE WAYS TO DEAL WITH IT
1 Plan several times and take the fastest. In our program ten runs (search, cut the corners, round them, test) take about half a second on a laptop. Adding the times takes 0.1 s more with a compiled program, and about 9 s in plain Python.
2 Store good paths and use them again, if start, goal and world are the same.
3 Use a planner without chance for simple movements (two slides further).

HOW TO TEST SOFTWARE THAT USES CHANCE? Fix the random seed for a repeatable test, and run many seeds for a statistical one. The same discipline as in machine learning: never report one run.`,
  );
  await fig(s, A + P + 'topic2_runs.jpg', 'An arm at a wall with a shelf and 100 different violet paths of the gripper from start to goal; the fastest is green, the slowest orange', {
    src: 'Own simulation: 100 runs with different random numbers',
  });

  s = D.slide(
    'Text left',
    'Joint move or straight move?',
    [
      '**Joint move** (MoveJ, PTP): every joint turns evenly. The hand flies on a curve.',
      '**Straight move** (MoveL, LIN): the hand follows a line. The joints have to do whatever this needs.',
      `Both hands pass the base and need 5 seconds. On the line, one joint must turn with ${N.line_or_joint['0.2'].line}° per second. In the joint move, ${N.line_or_joint['0.2'].joint}° are enough.`,
      'Use joint moves for long ways through free air, and straight moves where the line matters.',
    ],
    `STRAIGHT OR JOINT MOVE (4 min)
Calculated for the UR5e. Both movements have the same start, the same goal, the same 5 seconds and the same soft start and stop. The line passes the base at a distance of 20 cm.

The joint move leaves the line by up to ${N.line_or_joint['0.2'].beside_cm} cm. If somebody stands there, this matters.

NAMES: MoveJ and MoveL (Universal Robots, ABB), PTP and LIN (KUKA, Pilz). Every teach pendant has these two commands.

DEMONSTRATION: draw a line on the board with a stretched arm, moving only the shoulder. It becomes an arc. That is a joint move. Now draw it really straight: elbow and wrist must work.

A TYPICAL FAULT IN THE LAB: a program runs with joint moves around the table. Somebody changes one of them to a straight move, because it looks nicer. The line leads close to a singularity (A2.3), one joint would have to turn too fast, and the robot stops with an error in the middle of the way.

QUESTION: "Pull a peg out of a hole. Which one?" Straight.`,
  );
  await fig(s, G + P + 'topic2_line.gif', 'Animation, two arms from above: on the left the hand follows a straight line past the base and one joint has to turn fast, on the right the hand flies on a wide curve and all joints turn slowly', {
    key: `The curve leaves the line by up to **${N.line_or_joint['0.2'].beside_cm} cm**. Keep this space free.`,
    src: 'Calculated with the model of the UR5e. The full bar means 180° per second, the limit of the joints',
  });
  D.deeper(s, 'B2.G6', 'Joint space or hand space');

  s = D.slide(
    'Text left',
    'Keep a distance, but not too much',
    [
      'The camera is wrong by some millimetres, the arm bends, and the planner tests only single positions. So the model gets a safety distance around the arm, the **padding**.',
      `**0 cm:** ${N.padding[0].touch} of 100 finished paths touched the shelf board, always between two tested positions.`,
      `**1 cm:** none of the 100 touched it. ${N.padding[2].nearer_than_padding} came nearer than 1 cm for a moment.`,
      '**3 cm:** the search does not even start. At the goal, the forearm is only 2.6 cm away from the shelf board, so the goal itself is refused.',
    ],
    `PADDING (3 min)
Own simulation, 100 runs for every value for which the goal is free. During the search the planner tested positions at most 0.05 radian (3 degrees) apart, and 0.01 radian while it cut and rounded the corners. Afterwards we tested the finished paths once more in steps of 0.002 radian.

${N.padding.map((p) => `${f1(p.cm)} cm: ${p.goal_free ? `${p.found} of 100 plans found, ${p.touch} finished paths touch, ${p.nearer_than_padding} come nearer than the padding, smallest distance ${f1(p.smallest_distance_mm)} mm, median time ${p.seconds} s` : 'the goal is refused, no search'}`).join('\n')}

Without padding the arm was up to about ${Math.round(-N.padding[0].smallest_distance_mm)} mm inside the board. All ${N.padding[0].touch} contacts were at the shelf board, ${N.padding[0].touching_part.gripper} of them with the box that stands for the gripper. The drawn gripper is a little smaller than its box: it touched in ${N.padding[0].touch_drawn_gripper} runs.

WHY CAN A PATH COME NEARER THAN 1 CM, although 1 cm was asked for? The planner tests single positions, and between two of them nobody looks. The padding pays for this gap. And "none of 100" is no proof that it never happens. By the rule of three (B2.G9) up to 3% are still possible.

WHERE DO THE CONTACTS COME FROM? Without padding, ${N.padding[0].touch_as_found} of the 100 paths touched as the planner found them, ${N.padding[0].touch_after_cutting} after cutting the corners, ${N.padding[0].touch} at the end. A cut corner goes as close to the board as the test allows. So test again after every change of the path.

HOW LARGE SHOULD IT BE? Add up your errors: camera 3 mm, position of the table 5 mm, bending 2 mm, and what may happen between two tests.

THE SAME EFFECT IN THE EXERCISE: with MARGIN = 0.02 the arm passes the post well. With 0.05 its planner finds no way: when the arm turns past the post, its upper arm cannot be farther away than 43 mm.

THE GOAL: the forearm passes under the edge of the shelf board, 2.6 cm away. The upright board is 6.6 cm away. With 3 cm and with 5 cm of padding no search was made, because the goal was refused.

A USEFUL TRICK: large padding for the long way, small padding for the last centimetres.

QUESTION: "A robot refuses to put a cup into a cupboard. The opening is 9 cm wide, the cup 7 cm. What do you check first?" (9 − 7) / 2 = 1 cm on each side. With 1 cm of padding or more it is impossible.`,
  );
  await fig(s, A + P + 'topic2_padding.png', 'Three drawings of a part of the arm under the edge of a shelf board: without padding it touches, with 1 cm a gap stays, with 3 cm the padding reaches into the board and the goal is refused', {
    cap: 'Arm (grey), padding (coloured), shelf board (brown), from the side.',
    key: 'Choose the padding as large as **your errors**, and check that the goal still fits.',
    src: 'Own simulation: 100 runs for each value with a free goal',
  });

  s = D.slide(
    'Title only',
    'What MoveIt 2 does for you',
    null,
    `MOVEIT 2 (4 min)
MoveIt 2 is a widely used open-source program for arm motion in ROS 2. You tell it "hand to this pose". It returns a movement with times. Now every box is known:

1 Goal: a pose of the hand, or joint angles.
2 Inverse kinematics: which joint angles reach this pose? Often several answers. Those that touch something are thrown away.
3 Planner: finds a way. You can choose the planner. The standard library is OMPL.
4 Time: adds times so that no joint is faster or accelerates harder than allowed.
5 Controller: the driver of the robot follows the movement, some hundred times per second.

THE BOX BELOW is the most important one: the planning scene. Inverse kinematics and planner ask it the same question: "Would the robot touch anything in this position?"

WHAT COMES FROM YOU: the robot model (URDF, lecture A5), a small file with extra information (which joints form the group "arm", which links may touch), the objects in the scene, and the goal.

QUESTION: "Does MoveIt see the world?" Only what you, or a camera program, put into the scene.`,
  );
  [
    ['Goal', 'hand to this pose', X.A],
    ['Which angles?', 'inverse kinematics', X.T],
    ['Which way?', 'planner', X.T],
    ['How fast?', 'times for every point', X.T],
    ['Move', 'controller of the arm', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 2.49;
    box(s, r[0], r[1], x, 1.5, 2.17, 1.15, r[2], { fs: 19, fs2: 14 });
    if (i < 4) D.line(s, x + 2.19, 2.07, x + 2.47, 2.07, { arrow: true, w: 2.5 });
  });
  D.card(s, 3.09, 3.5, 7.15, 1.3, { fill: X.DK });
  D.txt(s, ['**Planning scene**', 'the arm now, all objects, and what may touch what'], { x: 3.3, y: 3.5, w: 6.75, h: 1.3, fontSize: 18, color: X.W, align: 'center', valign: 'middle', paraSpaceAfter: 3 });
  [4.17, 6.66].forEach((x) => D.line(s, x, 2.7, x, 3.45, { both: true, arrow: true, w: 2, color: X.S }));
  D.txt(s, 'Do I touch anything?', { x: 6.85, y: 2.88, w: 2.6, h: 0.4, fontSize: 14.5, italic: true, color: X.S, valign: 'middle' });
  box(s, 'Robot model', 'links, joints, shapes', 0.6, 3.6, 2.1, 1.1, X.S, { fs: 16, fs2: 14 });
  D.line(s, 2.72, 4.15, 3.06, 4.15, { arrow: true, w: 2.5 });
  box(s, 'Sensors', 'new objects, joint angles', 10.63, 3.6, 2.1, 1.1, X.S, { fs: 16, fs2: 14 });
  D.line(s, 10.6, 4.15, 10.27, 4.15, { arrow: true, w: 2.5 });
  D.txt(
    s,
    [
      '**You give** the robot model, the objects and the goal. **You get** a movement: joint angles for every moment.',
      'MoveIt 2 is a free program for the robot software ROS 2 (lecture C1). The violet boxes can be exchanged one by one.',
    ],
    { x: 0.6, y: 5.1, w: 12.1, h: 1.25, fontSize: 18, paraSpaceAfter: 6 },
  );
  src(s, 'MoveIt documentation (motion planning, trajectory processing); ' + D.cite('sucan2012'), 0.6, 6.5, 12);
  D.deeper(s, 'B2.G8', 'MoveIt 2 with code');

  s = D.slide(
    'Title only',
    'Which planner for which movement?',
    null,
    `CHOOSING A PLANNER (3 min)
Read the first column as a question that you could ask in a project.

RANDOM TREES (library OMPL): when there are obstacles and you do not know the way.

FIXED SHAPES (Pilz industrial motion planner): joint to joint, straight line, arc. The same path every time. If the straight way is blocked, it says no.

NO PLAN (MoveIt Servo): small speed commands, many times per second, for a joystick or a camera that follows a part (part 2).

A TYPICAL PROGRAM MIXES THEM: a searched way over the table, then a straight line for the last ten centimetres.

QUESTION: "You weld a straight seam. Which row?" The second. "You take a cup out of a full dishwasher?" The first for the way, the second for pulling the cup out.

The full table with the names of the planners is in B2.G8.`,
  );
  D.table(
    s,
    [
      ['My movement', 'What fits', 'Good to know'],
      ['**Around obstacles,** the way is unknown', 'Random trees', 'Every run is different. It cannot say “impossible”'],
      ['**A line, an arc, or joint to joint**', 'Fixed shapes', 'The same path every time. It does not look for a way around'],
      ['**Follow a joystick or a camera**', 'No plan: many small speed commands', 'It looks only one short step ahead'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.3, 3.5, 4.33], fs: 18, rowH: [0.5, 0.95, 0.95, 0.95] },
  );
  key(s, ['**A typical program mixes them:**', 'a searched way over the table, then a straight line for the last ten centimetres.'], 0.6, 5.1, 12.13, 1.15, 19);
  src(s, 'All three are parts of MoveIt 2: MoveIt documentation (motion planning, Pilz planner, servo)', 0.6, 6.45, 12);

  s = D.slide(
    'Title only',
    '“No plan found.” Five places to look',
    null,
    `TROUBLESHOOTING (3 min)
This slide saves hours in a project. The order is the order in which to look.

1 START: the arm already touches something in the model, not in reality. Typical: the table was entered 2 cm too high, or the padding is too large. In the viewer RViz, touching parts are red.
2 GOAL: typical for gripping. The block itself is an obstacle. Allow fingers and block, or stop above it and go down on a straight line.
3 OUT OF REACH, or reachable only in a direction that the wrist cannot do. Test: allow any direction. If it works now, the direction was the problem.
4 NARROW GAP: the planner did not hit the gap in time. Give more time, less padding, or a point in between.
5 WRONG FRAME: the goal is given in the camera frame and read in the base frame. The arm plans to a place inside the floor, or metres away.

IN OUR SIMULATION at the wall, a padding of 3 cm gave case 2: the goal itself was refused.`,
  );
  rows(
    s,
    [
      ['1  The start touches something', 'In the model, not in reality: the table was entered too high, or the padding is too large.', X.A],
      ['2  The goal touches something', 'The block that you want to grip is an obstacle, too. Allow it, or stop above it.', X.A],
      ['3  The hand cannot get there', 'Too far, or not in this direction. Test: allow every direction of the hand.', X.T],
      ['4  The gap is narrow', 'Give more time, less padding, or a point in between.', X.T],
      ['5  The frame is wrong', 'A goal seen from the camera is read as if it came from the base.', X.S],
    ],
    0.6, 1.4, 12.13, 0.88, 0.12, 4.0, { f1: 18, f2: 17 },
  );

  // ════════════════════════════════════════════════ B2.4
  D.section('B2.4 A pick-and-place job from end to end', 'B2.4');
  s = opener(
    'B2.4',
    'Take it there. Easy?',
    ['A small child can put a block into a box. For a robot this is a chain of eight steps, and every step can fail.'],
    'About 45 minutes',
    `OPENER (1 min)
The gripper takes the orange block, lifts it and puts it back. The fingers really hold the block by friction: this is a physics simulation, not a drawing.

Ask: "What does the robot have to know for this movement?" Collect on the board: where the block is, how it is turned, how large it is, how heavy it is, how hard to press, whether it is really in the hand, where to go, what stands in the way. Leave the list on the board and tick off the items during this topic.

"Pick and place" is the usual first program for a robot arm, and at the same time a large business: warehouses and packing halls live from it.`,
  );
  D.img(s, G + P + 'slide31_topic4_opener.gif', 7.0, 0, 6.1, 6.1, 'Animation: a two-finger gripper takes an orange block from the floor, lifts it and puts it back');

  s = D.slide(
    'Title only',
    'Eight steps for one block',
    null,
    `THE COMPLETE JOB (4 min)
The simulation: UR5e with a two-finger gripper, three blocks with 45 mm edges, real contact forces. 15.25 seconds for three blocks.

Let the animation run once. Then name the steps aloud together while it runs a second time.

LONG STEPS (dark: 2 and 6): free air, fast. In a real cell the planner from B2.2 works here. In this simulation nothing stands in the way, so the long steps are simple joint moves between fixed positions.
SHORT STEPS (teal: 3, 5 and 7): the hand is near other things. Straight and slow.
FINGERS (orange: 4 and 8): wait until they hold, or until they have let go.

IMPORTANT: the camera in the animation is only drawn. The program knows the positions of the blocks and only waits 0.4 s once, before the first block. How a robot finds them with a camera is the subject of lecture D1.`,
  );
  await D.fit(s, G + P + 'slide32_topic4_pick.gif', 0.6, 1.35, 8.3, 4.3, 'Animation: an arm with a gripper brings three blocks into a box, a panel shows the step, the time and the number of blocks');
  [
    ['1', 'Look', X.T],
    ['2', 'Move above it', X.INK],
    ['3', 'Straight down', X.S],
    ['4', 'Close the fingers', X.A],
    ['5', 'Straight up', X.S],
    ['6', 'Transport', X.INK],
    ['7', 'Straight down', X.S],
    ['8', 'Open, and up', X.A],
  ].forEach((r, i) => {
    const y = 1.35 + i * 0.54;
    D.card(s, 9.1, y, 3.63, 0.47);
    D.dot(s, 9.2, y + 0.055, 0.36, r[2], r[0], { fs: 14 });
    D.txt(s, r[1], { x: 9.72, y, w: 2.95, h: 0.47, fontSize: 17, bold: true, valign: 'middle' });
  });
  D.txt(s, ['Dark steps are long and fast: here a planner can search the way. Teal steps are short, slow and straight: the hand is close to something.', '**Every step can fail.** The rest of this topic is about noticing it.'], { x: 0.6, y: 5.85, w: 12.1, h: 0.9, fontSize: 17, paraSpaceAfter: 4 });

  s = D.slide(
    'Text left',
    'Where is the block? A chain of three',
    [
      'The camera sees the block, but it only knows where the block is **from its own point of view**. The arm needs the place as seen from the **base**.',
      'Three poses lead from one to the other:',
      '**1  Base to hand.** The arm knows it from its joint angles.',
      '**2  Hand to camera.** The camera is screwed on. Measure it once.',
      '**3  Camera to block.** It comes from the picture, new every time.',
      'One wrong link in this chain, and the hand arrives beside the block.',
    ],
    `A CHAIN OF POSES (4 min)
The idea is known from lecture A2: a chain of poses. The inner names cancel: base to hand, hand to camera, camera to block gives base to block.

ASK: "The camera hangs on the hand and the arm moves. Which of the three links change?" The first and the third. The second is screwed on and must not change. If somebody bumps against the camera, exactly this link is wrong, and at first people do not notice it. The robot grips beside every block, always in the same direction of the hand. The repair is a new measurement of link 2, not a new neural network.

Link 2 is found by hand-eye calibration (A2.G3).

TIME IS PART OF THE CHAIN: link 1 has to be the pose at the moment of the picture. At 0.5 m/s and 0.1 s delay the hand is 5 cm further (lecture A3).

ANOTHER WAY: a camera on a stand beside the robot. Then the chain has two links: base to camera, camera to block.`,
  );
  await fig(s, A + P + 'topic4_chain.jpg', 'Arm with a gripper and a camera at the hand above a block. Arrow 1 from the base to the hand, arrow 2 from the hand to the camera, arrow 3 from the camera to the block, a dotted line from the base to the block');

  s = D.slide(
    'Title only',
    'The same chain with numbers',
    null,
    `NUMBERS (3 min)
All numbers fit the picture of the last slide. The hand points straight down.

STEP 1: the arm reports the pose of the hand: 45 cm forward, 20 cm to the right, 30 cm high.
STEP 2: the camera sits 6 cm to the side of the hand and 11 cm higher.
STEP 3: the picture says: the block is 4 cm to the side of the camera and 39 cm in front of it. The camera looks down, so "in front" means "lower".

Add the steps: sideways −20 − 6 − 4 = −30. Height 30 + 11 − 39 = 2 cm. This is the centre of the block. All values are rounded to centimetres: the block is 4.5 cm high, so its centre is at 2.25 cm.

WHY MAY WE ADD? Because all rows are written in the directions of the base. The hand and the camera have directions of their own. Here the hand is turned by 180 degrees about the x axis: what is "forward" for the camera (+39) is "down" for the base (−39), and what is +6 cm along the y axis of the hand is −6 cm along the y axis of the base. This turning is the work of the rotation matrices in the poses. The formula at the bottom does both: turn, then add.

CONVENTION: x forward, y to the left, z up (A2.1). So "to the right" is a negative y.

QUESTION: "The camera has slipped by 8 mm. Which row is wrong?" The second one, and with it every block.`,
  );
  D.table(
    s,
    [
      ['Link of the chain, **seen from the base**', 'Forward (x)', 'Left (y)', 'Up (z)'],
      ['**1  Base to hand,** from the joint angles', '45 cm', '−20 cm', '30 cm'],
      ['**2  Hand to camera,** measured once', '0', '−6 cm', '+11 cm'],
      ['**3  Camera to block,** from the picture', '0', '−4 cm', '−39 cm'],
      ['**Base to block**', '**45 cm**', '**−30 cm**', '**2 cm**'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.5, 2.21, 2.21, 2.21], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.68], align: ['left', 'right', 'right', 'right'] },
  );
  D.txt(s, 'We may add, because every row uses the directions of the base. The camera itself says “39 cm in front of me”. It looks down, so this becomes −39 cm. The formula with poses turns the directions and adds:', { x: 0.6, y: 4.65, w: 12.1, h: 0.75, fontSize: 18 });
  D.card(s, 0.6, 5.5, 12.13, 1.05);
  D.eq(s, P + 'eq_chain', 0.9, 5.5, { fs: 24, w: 7.6, h: 1.05 });
  D.txt(s, 'T is a pose. The names in the middle cancel (A2.1).', { x: 8.8, y: 5.5, w: 3.8, h: 1.05, fontSize: 16, valign: 'middle' });

  s = D.slide(
    'Text right',
    'One block needs five positions',
    [
      'A first program often uses one position: the block. A good one calculates five.',
      'Why not go directly to the block? The long way ends with the hand coming from the **side**. It would push the block away before the fingers close.',
      'So the hand stops above the block first, goes straight down, and straight up again. At the box it does the same.',
      'Check all five with inverse kinematics **before** the first movement.',
    ],
    `FIVE POSITIONS (4 min)
1 PRE-GRASP: about 10 cm above the block, fingers open. Up to here everything may be fast.
2 GRASP: fingers around the block, not touching the table.
3 LIFT: up again. Now the block is free, and the long way can begin.
4 PRE-PLACE and 5 PLACE: the same idea at the box.

DEMONSTRATION: put a pen upright on the table. Ask a student to take it as fast as possible in one straight movement from the shoulder. Then ask to do it slowly and watch the hand. People also go to a point near the object first, open the hand on the way, and slow down for the last centimetres.

HOW HIGH IS "ABOVE"? Higher than the neighbours are tall. In our simulation the finger tips stop at 14 cm, the blocks are 4.5 cm high.

DIRECTION: here the hand comes from above, because the blocks lie on a table. In a shelf it comes from the front. The direction belongs to the grasp. How a robot chooses a grasp is the subject of lecture D1.

THE ORDER MATTERS: if the arm can take the block but cannot reach the box, it stands there with a block in the hand and no plan.`,
  );
  [
    ['1', 'Pre-grasp', X.INK, 'above the block, fingers open'],
    ['2', 'Grasp', X.A, 'fingers around the block'],
    ['3', 'Lift', X.S, 'the block hangs free'],
    ['4', 'Pre-place', X.INK, 'the block above the box'],
    ['5', 'Place', X.A, 'low, then let go'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 1.42;
    D.img(s, A + D.fullName(`b2_f${i + 1}.png`), x, 1.35, 1.34, 2.7, 'Close view of the gripper, position ' + r[0] + ': ' + r[1] + ', ' + r[3]);
    D.card(s, x, 4.13, 1.34, 1.02);
    D.dot(s, x + 0.47, 4.2, 0.4, r[2], r[0], { fs: 15 });
    D.txt(s, r[1], { x: x + 0.02, y: 4.64, w: 1.3, h: 0.45, fontSize: 14.5, bold: true, align: 'center', valign: 'middle' });
  });
  key(s, ['**Fast** to 1, **slow** to 2 and 3,', '**fast** to 4, **slow** to 5.'], 0.6, 5.32, 7.02, 1.2, 19);

  s = D.slide(
    'Text left',
    'Errors add up like the sides of a triangle',
    [
      'The camera has a typical error of 3 mm. The place of the camera on the hand has one of 2 mm. How far is the hand from the block?',
      'The two errors have nothing to do with each other: sometimes they add up, sometimes one cancels a part of the other. The typical sum is the long side of a triangle with a right angle: **3.6 mm**.',
      'The larger error decides. Half the camera error gives 2.5 mm. Half the other error gives 3.2 mm. **Repair the largest one first.**',
    ],
    `ADDING ERRORS (4 min)
The rule is the theorem of Pythagoras: 3² + 2² = 13, and the root of 13 is 3.6. It holds for errors that are independent of each other. "Typical error" means the standard deviation in one direction. The technical words for the rule are "root sum of squares".

ADD THE ARM: with a typical error of 0.5 mm the sum is the root of 9 + 4 + 0.25 = 3.64 mm. The arm changes almost nothing.

CALCULATE TOGETHER: "You may improve one of the two by half. Which one?" Camera: root of 2.25 + 4 = 2.5 mm. Place of the camera: root of 9 + 1 = 3.2 mm.

WHEN THE RULE FAILS: if two errors have the same cause, they are not independent. They can add up completely, or cancel each other in part. Then look at the cause.

CHANCE OR CONSTANT? The camera error is new in every picture. The place of the camera is measured once: its error was chance on that day, and from then on it stays the same. So its share is the same for every block: the same distance, in the same direction of the hand. You can see such a constant error in the misses and correct it. You cannot correct the error that is new every time.

The numbers 3 mm and 2 mm are examples.`,
  );
  await D.fit(s, A + P + 'topic4_triangle.png', 5.7, 1.35, 7.03, 3.95, 'Triangle with a right angle: side camera 3 mm, side camera on the hand 2 mm, long side together 3.6 mm');
  D.card(s, 5.7, 5.45, 7.03, 1.0);
  D.eq(s, P + 'eq_rss', 5.95, 5.45, { fs: 24, w: 3.4, h: 1.0 });
  D.txt(s, 'Square both errors, add them, take the root.', { x: 9.4, y: 5.45, w: 3.2, h: 1.0, fontSize: 16, valign: 'middle' });

  s = D.slide(
    'Text left',
    'The gripper decides what is allowed',
    [
      'A hand may miss the middle of a part by a little and still hold it: its **tolerance**.',
      '**Wide fingers:** they open 85 mm for a block of 45 mm. That leaves 20 mm on each side, in the direction in which they close.',
      '**A suction cup** on a small part: perhaps 8 mm. **A pin in a hole:** 1 mm or less.',
      'Read the chart at 5 mm: the fingers nearly always work, the cup in 7 of 10 cases, the pin almost never.',
    ],
    `TOLERANCE (3 min)
THE CURVES: errors in two directions, both spread like a bell curve with the same width. The chart gives the chance to stay inside a circle with the radius of the tolerance. The formula is in B2.G9. With 8 mm: a typical error of 3 mm gives 97%, 5 mm gives 72, 10 mm gives 27.

THE FINGERS: (85 − 45) / 2 = 20 mm. This holds in the direction in which the fingers close. Along the width of the fingers other limits count.

THE CHART IS IDEALISED: it allows the same error in every direction, a circle, for all three tools. If only the closing direction counted for the fingers, a typical error of 10 mm would give 95% instead of the 86 of the chart. B2.G9 has both formulas.

IN THE EXERCISE the suction cup forgives 8 mm. CAMERA_ERROR 0.003 and 0.005 brought 6 of 6 parts in our run, 0.010 only 3 of 6. With only six parts, chance plays a large role: with 5 mm you would expect about 4 of 6 on average.

TWO WAYS OUT: make the error smaller, or make the tolerance larger. The second is often cheaper: a wider gripper, a funnel, a chamfer at the hole, a soft finger.`,
  );
  {
    const X0 = Array.from({ length: 49 }, (_, i) => i * 0.25),
      Q = (t) => X0.map((v) => (v < 0.01 ? 100 : f1(100 * (1 - Math.exp((-t * t) / (2 * v * v))))));
    lines(s, X0, [['Wide fingers: 20 mm', Q(20), 'k'], ['Suction cup: 8 mm', Q(8), 's'], ['Pin in a hole: 1 mm', Q(1), 'a']], 5.7, 1.35, 7.03, 4.0, {
      title: 'How often does the grip succeed? (percent)',
      xt: 'Typical error in each direction (mm)',
      xu: 2,
      xf: '0',
      lo: 0,
      hi: 100,
      unit: 20,
      alt: 'Line chart: with a tolerance of 20 mm the success stays above 75% up to 12 mm error, with 8 mm it falls to 27% at 10 mm, with 1 mm it falls almost at once',
    });
  }
  key(s, 'Make the error smaller, or the tolerance larger. A wider gripper often costs less than a better camera.', 5.7, 5.5, 7.03, 0.95, 17);
  src(s, 'Own calculation, same tolerance in all directions. Opening: ' + D.cite('robotiq_manual'), 5.7, 6.55, 7);
  D.deeper(s, 'B2.G9', 'Errors in numbers');

  s = D.slide(
    'Text left',
    'Small failures multiply',
    [
      'Every step works 98 times out of 100. That sounds good. But all eight steps must work, one after the other.',
      'Multiply 0.98 by itself eight times: **0.85**. About every seventh block goes wrong.',
      'A long task, such as clearing a table with ten things, has 80 steps. At 98% per step, only one attempt in five works from start to end.',
      'Two ways out: make every step better, or **notice** a failure and repeat.',
    ],
    `CHAINS (4 min)
0.98^8 = 0.851. 0.95^8 = 0.663. 0.995^8 = 0.961. 0.98^80 = 0.199. We may multiply if every step has its 98% whenever the steps before it have worked.

ASK FIRST, before you show the chart: "Every step works with 98%. Eight steps. How often does the whole thing work?" Many people say "about 98" or "90".

READ RESEARCH PAPERS WITH THIS IN MIND. A video shows one success. A table says "85%". In a factory with 1000 parts per hour, 85% means that a person has to come every 24 seconds. For a new skill in a laboratory, 85% is a good result.

THE FACTORY: 1358 parts per hour and one failure in 10,000 means one stop in about seven hours. So a factory wants 99.99% for the whole chain, which is about 99.999% for each of eight steps.

LINK TO MACHINE LEARNING: the same effect hits language models that act in many steps. Long chains need checks in between.`,
  );
  {
    const n = Array.from({ length: 41 }, (_, i) => i),
      Q = (p) => n.map((k) => f1(100 * p ** k));
    lines(s, n, [['99.9% per step', Q(0.999), 'k'], ['98% per step', Q(0.98), 's'], ['95% per step', Q(0.95), 'a']], 5.7, 1.35, 7.03, 4.05, {
      title: 'How often does the whole chain work? (percent)',
      xt: 'Number of steps',
      xu: 8,
      xf: '0',
      lo: 0,
      hi: 100,
      unit: 20,
      alt: 'Line chart: with 99.9% per step 96% remain after 40 steps, with 98% 45, with 95% 13',
    });
  }
  D.card(s, 5.7, 5.55, 7.03, 1.0);
  D.eq(s, P + 'eq_pow', 5.8, 5.55, { fs: 24, w: 2.9, h: 1.0 });
  D.txt(s, '8 steps with 98% each: 85 of 100 blocks arrive.', { x: 8.8, y: 5.55, w: 3.8, h: 1.0, fontSize: 17, valign: 'middle' });

  s = D.slide(
    'Title only',
    'After every step, one question',
    null,
    `CHECKS (3 min)
A blind program executes eight steps and assumes that all is well. A good program asks after each step. The questions are cheap, because the sensors are already there.

GO THROUGH THE TABLE. For each row, let the students guess the check before you read it.

FINGER WIDTH: fingers fully closed means nothing in between. Fingers stopped at 45 mm: something as wide as our block. Fingers at 60 mm: something else, perhaps two blocks. One number, three answers.

SUCTION CUP: it has no width to measure, but a pressure sensor. While the cup holds, the pressure inside stays low. If the part falls off, air flows in and the pressure rises at once. So the robot notices a lost part during the transport. The cup in the exercise of this week is simpler: the program knows whether it holds a part, without a sensor.

WEIGHT: the motor torques or the wrist sensor change when the block hangs in the air. If they do not change, it stayed on the table.

REACTIONS: look again and try another grip, grip lower or harder, move slower next time, or call a person.`,
  );
  D.table(
    s,
    [
      ['Step', 'What can go wrong', 'A cheap check'],
      ['**Look**', 'No block, or two on top of each other', 'Number and size of what was found'],
      ['**Go down**', 'The hand touches something too early', 'The force on the hand rises'],
      ['**Grip**', 'Nothing between the fingers', 'Finger width: 0 mm? 45 mm? 60 mm?'],
      ['**Lift**', 'The block stays on the table', 'Weight at the wrist'],
      ['**Transport**', 'The block slips out on the way', 'Finger width once more. With a suction cup: the vacuum'],
      ['**Place**', 'It stands on the edge of the box', 'One picture after letting go'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.9, 5.1, 5.13], fs: 18, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Most checks need no new sensor. The gripper knows its width, and the motors know their force.', 0.6, 5.75, 12.13, 0.8, 19);

  s = D.slide(
    'Text left',
    'A second attempt helps, if you notice the failure',
    [
      'One attempt works in 85 of 100 cases. What does a second attempt give, if the failures are pure chance?',
      'Of the 15 failures, 85% work the second time. Only about 2 blocks of 100 are left.',
      'Two conditions: the robot must **notice** the failure, and the failure must be **harmless**. A broken glass cannot be repeated.',
      'And change something: a new picture, another grip. If the camera cannot see the glass at all, the second attempt fails, too.',
    ],
    `RETRY (3 min)
0.15 × 0.15 = 0.0225, so 97.75% work with two attempts. Three attempts: 0.15³ = 0.0034, so 99.7%.

This is much cheaper than making every step perfect: to reach 97.75% in one attempt, each of the eight steps would need 99.72%.

THE CALCULATION ASSUMES that the attempts are independent. If the same cause strikes again (a transparent block that the camera never sees), the second attempt fails as well. B2.G9 calculates this case.

MEASURED IN THE EXERCISE: with a camera error of 10 mm, 3 of 6 parts arrived. With a check and up to four attempts for each part, the first one included: 6 of 6. It took 3.51 seconds per part instead of 2.65. (With two attempts it would have been 4 of 6, with three 5 of 6.)

QUESTION: "What does the robot do after the third failure?" It asks a person. This is part of a good program.`,
  );
  bar(s, ['1 attempt', '2 attempts', '3 attempts'], [['Blocks that arrive, of 100', [85, 97.8, 99.7], 's']], 5.7, 1.35, 7.03, 3.5, {
    dir: 'col',
    title: 'Blocks that arrive, of 100',
    cf: 17,
    df: 20,
    gap: 60,
    hi: 115,
    fmt: '0.0',
    alt: 'Column chart: 85 of 100 blocks arrive with one attempt, 97.8 with two, 99.7 with three',
  });
  D.card(s, 5.7, 5.05, 7.03, 1.05);
  D.eq(s, P + 'eq_retry', 5.9, 5.05, { fs: 22, w: 3.7, h: 1.05 });
  D.txt(s, 'Both attempts fail in 15% of 15% of the cases.', { x: 9.75, y: 5.05, w: 2.85, h: 1.05, fontSize: 16, valign: 'middle' });
  src(s, 'Calculated. The attempts are assumed to be independent of each other', 5.7, 6.3, 7);

  s = D.slide(
    'Text left',
    'The program is a set of states',
    [
      'At every moment the robot is in exactly **one** state: it looks, approaches, grips, transports or releases.',
      'After each action a check decides which state comes next. So the program can go **back**. A fixed list “step 1, step 2, step 3” cannot do that.',
      'The most important arrow is the orange one: nothing in the hand, look again. It is asked twice, after the grip and above the box.',
      'Such a plan is called a **state machine**.',
    ],
    `STATE MACHINE (3 min)
Let a student play the computer: you call out results ("block found", "finger width 0", "block found", "finger width 45"), the student says the state after each one.

QUESTIONS
"What happens if the camera sees a block that is only painted on the table?" It looks, grips air, looks, grips air, looks, grips air, then it calls a person. Without the counter it would try until the end of the shift.
"What if the block falls during the transport?" Above the box the program tests the width of the fingers once more. Nothing in the hand: this counts as a failure, too, and the robot looks again. Without this second test it would open empty fingers and count a block that never arrived.

Larger programs use the same idea in the form of a tree, called a behaviour tree. The navigation software Nav2 uses it (lectures C4 and C6).

The code of this machine is in B2.G9.`,
  );
  await fig(s, G + P + 'topic4_states.gif', 'Animation: boxes look, approach, grip, transport and release joined by arrows; after an empty grip, or if the block falls during the transport, an orange arrow leads back to look; after three failures the robot asks for help', {
    key: 'Every arrow is the answer to one check. Without the counter, the robot would try for ever.',
  });

  s = D.slide(
    'Text left',
    'Where do the seconds go?',
    [
      'Our simulated arm needs 15.25 seconds for three blocks, about 5 seconds each.',
      'The long ways take less than half of it. More than a third goes into the short, slow ways up and down.',
      'So an arm that flies **twice as fast** needs only **23%** less time.',
      'What helps more? Lift only as high as necessary. Let the camera look while the arm is on its way. Move the box closer.',
    ],
    `TIME (3 min)
Values from the simulation with three blocks: long ways 6.9 s (45%), up and down 5.7 s (37%), gripper 1.95 s (13%), looking and waiting 0.7 s (5%). Together 15.25 s.

CALCULATE TOGETHER: fly twice as fast: 6.9 becomes 3.45. Total 11.8 s, that is 23% less. If up and down are twice as fast, too: 41% less. Computer engineers know this as Amdahl's law: the part that you do not speed up limits the gain.

IN THE EXERCISE: SPEED 180 gives 2.65 seconds per part, SPEED 360 gives 2.42. Twice the speed limit, 9% less time. The arm accelerates and brakes, and the up and down with the suction does not change at all.

QUESTION: "Why does the robot wait 0.35 s when it closes the fingers?" The fingers need time to move and to build up force.`,
  );
  s.addChart(pres.charts.DOUGHNUT, [{ name: 'Seconds', labels: ['Long ways', 'Up and down', 'Gripper', 'Looking, waiting'], values: [6.9, 5.7, 1.95, 0.7] }], {
    x: 5.7, y: 1.35, w: 7.03, h: 3.85,
    holeSize: 55,
    chartColors: ['22303C', HX.s, HX.a, HX.t],
    ...D.chartFonts,
    showLegend: true,
    legendPos: 'r',
    legendFontSize: 16,
    legendColor: X.INK,
    showPercent: true,
    showValue: false,
    showLabel: false,
    dataLabelColor: 'FFFFFF',
    dataLabelFontSize: 15,
    dataLabelFontBold: true,
    showTitle: true,
    title: 'Three blocks, 15.25 seconds',
    titleFontSize: 15,
    titleColor: X.INK,
    altText: 'Ring chart: long ways 45%, up and down 37, gripper 13, looking and waiting 5%',
    objectName: 'Where the time goes',
  });
  big(s, 5.7, 5.3, 3.43, '−23%', 'time, if the long ways are twice as fast', X.INK, 1.2);
  big(s, 9.3, 5.3, 3.43, '−41%', 'if up and down are twice as fast, too', X.S, 1.2);
  D.deeper(s, 'B2.G10', 'Cycle time and layout');

  s = D.slide(
    'Text left',
    'Rows, belt, or a full bin',
    [
      'How the parts arrive decides how difficult the job is.',
      '**Neat rows:** the place of every part is known. No camera is needed.',
      '**On a belt:** flat, but at any place and angle. One camera is enough.',
      '**A full bin:** parts on top of each other, and walls in the way.',
      'Sometimes a better tray is cheaper than a better robot.',
    ],
    `ORDER (3 min)
The question to ask in every project: "Can we bring the parts in a better order?" A vibrating bowl, a plastic tray with holes, a second belt that spreads the parts out: each of them replaces a lot of software.

WHY IS THE BIN SO HARD?
1 See: shiny and transparent parts give holes in the depth picture (lecture A3).
2 Decide: which part lies on top, and where can fingers fit between the neighbours?
3 Reach: the hand must not touch the walls.
4 Take out: two parts hook into each other and come together.
5 Finish: the last parts lie in the corners.

LINK TO AI: networks look at a depth picture and score many possible grips. Dex-Net 2.0 and 3.0 from Berkeley are well-known examples for fingers and for suction cups. Lecture D1 is about this.

QUESTION: "A warehouse has one million different products. Which of the three pictures?" The third, and the number of different things is a new difficulty.`,
  );
  await D.fit(s, A + P + 'slide40_topic4_bins.png', 5.7, 1.35, 7.03, 2.6, 'Three drawings: parts in neat rows, parts loose on a belt, parts in a pile in a bin');
  D.table(
    s,
    [
      ['', 'Rows', 'Belt', 'Bin'],
      ['**Camera**', 'none', 'flat picture', 'depth picture'],
      ['**Way of the hand**', 'taught once', 'taught, shifted', 'planned each time'],
      ['**What limits it**', 'the arm', 'the arm', 'seeing, deciding'],
    ],
    { x: 5.7, y: 4.15, w: 7.03, colW: [1.93, 1.4, 1.75, 1.95], fs: 16, rowH: [0.44, 0.54, 0.54, 0.54] },
  );
  src(s, 'Learned grips from a bin: ' + H.cites('mahler2017', 'mahler2018') + ' (lecture D1)', 5.7, 6.4, 7);

  s = D.slide(
    'Title only',
    'Separate modules or one learned network?',
    null,
    `TWO WAYS (3 min)
On the left: everything of this topic. Modules that can be understood and tested one by one.
On the right: a neural network gets camera pictures and joint angles and gives the next movement, many times per second. It has learned from demonstrations by people. Lectures D2 and D3 are about this.

Go through the rows and ask which side they would choose for: (a) 10,000 equal parts per day, (b) folding towels, (c) a hospital that asks "why did it do that?".
(a) modules, (b) learned: a towel has no single pose, and it is hard to write down the steps, (c) modules, or a mixture.

THE MIXTURE is common: a network finds the object and proposes a grip, a planner brings the hand there without a collision, a force controller does the last centimetre, a state machine checks and repeats.

QUESTION: "Which of the two do you repair more easily at three in the morning?" The left one. You can look at each arrow between the boxes.`,
  );
  D.table(
    s,
    [
      ['', 'Separate modules', 'One learned network'],
      ['**Idea**', 'Find, plan, move, check', 'Pictures in, movements out'],
      ['**You need**', 'A model of the arm, the parts and the scene', 'Many demonstrations by people'],
      ['**Good at**', 'Exact, fast, the same every time', 'Soft and unknown things, untidy scenes'],
      ['**Limits**', 'Cloth, cables: hard to describe', 'Rare cases, a proof that it is safe'],
      ['**After a failure**', 'You see which module was wrong', 'You collect more data and train again'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 5.0, 5.03], fs: 18, rowH: [0.48, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  key(s, ['**Many systems are a mixture:** a network finds the part and proposes a grip.', 'A planner brings the hand there, and a state machine checks the result.'], 0.6, 5.3, 12.13, 1.15, 18);

  // ════════════════════════════════════════════════ B2.6
  D.section('B2.6 Industrial practice', 'B2.6');
  s = opener(
    'B2.6',
    'What does a factory want?',
    ['The same movement, ten million times, without a surprise. The arm is one machine among many, and all of them need a common order.'],
    'About 30 minutes',
    `OPENER (1 min)
A work cell from above: a belt brings a part, a sensor sees it, the belt stops, the arm takes the part to the tray. Two lamps show the state: green means ready, yellow means busy.

Ask: "Who decides that the belt has to stop?" Not the robot. A small computer in a cabinet connects all machines. It is called a PLC, and this topic is mainly about the conversation between it and the robot.

WHY FOR COMPUTER ENGINEERS? Because sooner or later your program has to live in such a cell. People there speak of cells, takt, PLC, TCP and OEE. After this half hour you can follow the conversation.`,
  );
  await D.fit(s, G + P + 'slide42_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a work cell from above, a belt brings parts and an arm carries them to a tray');

  s = D.slide(
    'Text right',
    'A work cell is more than an arm',
    [
      'The smallest complete unit in a factory is called a **work cell**.',
      '**1** and **6** opening for the belt, with a light curtain. **2** the arm. **3** camera. **4** tray with finished parts. **5** door with a switch.',
      '**7** the **teach pendant**: a tablet with which a person moves and programs the arm.',
      '**8** the **PLC**, a small computer that decides the order of all machines. The robot controller moves the arm. Two computers that have to talk.',
    ],
    `WORK CELL (3 min)
Walk through the numbers. Then ask: "Which of the eight things would you forget if you planned your first cell?" Usually 5 and 6, and the question where the finished tray goes.

WHO BUILDS IT? Usually a third company, called an integrator. The arm comes from one maker, the gripper from a second, the camera from a third.

COST: the arm is only one part of the bill. Fence, belts, tools, programming and tests come on top. Ask an integrator for real numbers.

QUESTION: "Where is your code in this picture?" In the robot controller and in the PLC. With a neural network: on one more computer next to the camera, and this computer has to talk with the PLC as well.`,
  );
  await D.fit(s, A + P + 'slide43_topic6_cell.png', 0.6, 1.35, 7.1, 5.2, 'Plan of a work cell with eight numbers: opening with belt, robot, camera, tray, door, light curtain, teach pendant, PLC');

  s = D.slide(
    'Title only',
    'Parts may come in, people may not',
    null,
    `PROTECTION (2 min)
THE FENCE keeps people out of the reach of the arm. Two openings are needed: a door for people and a gap for the parts.

THE DOOR: a switch tells the safety system that the door is open. The arm stops. When the door closes, the arm must not start by itself: somebody may still be inside. A person outside has to press start.

THE LIGHT CURTAIN: many parallel light beams across the gap. If a hand interrupts one of them, the arm stops. How does it know the difference between a hand and a part? Simple version: the gap is so small and the way so long that a hand cannot reach the arm. Clever version: the protection is suspended while a part passes. This is called muting. It is not a timer: at least two more sensors must see the part in the right order and at the right time, in a way that a person cannot imitate by walking in, and the protection returns by itself. Muting is a part of the safety system, never of the normal PLC program.

THE EMERGENCY STOP: a red button on a yellow ground, in easy reach. Which machines it stops is decided when the cell is designed. A gripper, for example, must not let a heavy part fall. An emergency stop is an additional measure and replaces no other protection (E3.1, E3.G3).

BEFORE ANYBODY TOUCHES OR REPAIRS THE ARM: the arm lies down on a support, its power is disconnected, and somebody has checked it (A5.7). An emergency stop is not enough, because the energy is still connected. The rules for repair work in the USA say the same: a push button does not separate a machine from its energy (OSHA 1910.147).

These devices do not go through the normal program. They have their own safe circuits. Lecture E3 has the details.`,
  );
  for (const [i, r] of [
    ['Door switch', 'If somebody opens the door, the arm stops. It does **not** start again by itself when the door closes. A person outside has to press start.', X.A, md.MdOutlineMeetingRoom],
    ['Light curtain', 'Light beams across the opening for the belt. A hand that breaks a beam stops the arm. A part may pass, but only if more sensors show that it is no person.', X.S, md.MdOutlineBlurLinear],
    ['Emergency stop', 'A red button on yellow ground, in easy reach. It stops the dangerous movements. It is an **additional** measure and replaces no other protection.', X.T, md.MdOutlinePanTool],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.4, 3.89, 3.7);
    D.dot(s, x + 0.25, 1.65, 0.8, r[2], '');
    await D.icon(s, r[3], x + 0.4, 1.8, 0.5, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.22, y: 1.65, w: 2.6, h: 0.8, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.65, w: 3.45, h: 2.35, fontSize: 18 });
  }
  key(s, 'These devices have their own safe circuits. They work even if the normal program has a mistake (lecture E3).', 0.6, 5.4, 12.13, 0.9, 19);

  s = D.slide(
    'Text left',
    'A PLC does the same three steps for ever',
    [
      'PLC means programmable logic controller: a computer made for machines.',
      'It reads all inputs, calculates its program, and sets all outputs. Then it starts again, typically after some milliseconds.',
      'It never waits. If a part has not arrived, the PLC asks again in the next round.',
      'Its behaviour is easy to predict, and an electrician can read the program.',
    ],
    `PLC (2 min)
A computer engineer would call it one endless loop without waiting functions. The time for one round is called the cycle time or scan time.

INPUTS: buttons, door switches, light barriers, signals from the robot. OUTPUTS: belt motor, lamps, valves, signals to the robot.

THE CONSEQUENCE: an input that changes twice within one round can be missed. B2.G11 calculates how late the answer can come.

LANGUAGES: the standard IEC 61131-3 defines a drawn language, the ladder diagram (next slide), and a written one, structured text.

QUESTION: "Could a Raspberry Pi do the same?" Logically yes. But not easily with 24 V inputs, in the heat, with vibrations, for 15 years, with spare parts from the shop.`,
  );
  {
    const b = [['Read all inputs', 'buttons, switches, sensors', X.S, 7.6, 1.45], ['Calculate every line', 'from top to bottom', X.T, 9.95, 3.75], ['Set all outputs', 'belt, lamps, robot', X.A, 5.8, 3.75]];
    b.forEach((r) => box(s, r[0], r[1], r[3], r[4], 2.75, 1.25, r[2], { fs: 18, fs2: 15 }));
    D.line(s, 10.0, 2.75, 11.0, 3.7, { arrow: true, w: 4 });
    D.line(s, 9.9, 4.37, 8.6, 4.37, { arrow: true, w: 4 });
    D.line(s, 7.3, 3.7, 8.3, 2.75, { arrow: true, w: 4 });
    D.txt(s, 'again and again', { x: 8.05, y: 3.05, w: 2.3, h: 0.5, fontSize: 16, italic: true, color: X.G, align: 'center', valign: 'middle' });
  }
  key(s, 'The program has no “wait here”. Every round looks at the whole machine.', 5.7, 5.35, 7.03, 0.95, 18);
  src(s, 'Languages for PLCs: ' + D.cite('iec61131-3-2025'), 5.7, 6.45, 7);

  s = D.slide(
    'Text left',
    'A line that keeps itself on',
    [
      'A PLC program is often drawn like an electric circuit, the **ladder diagram**. If all contacts on a line are closed, the circle on the right switches on.',
      'The upper line: the start button is pressed only for a moment. Then the contact “running” keeps its own line on.',
      'When the door opens, the line goes off. It **stays** off when the door closes again, until somebody presses start.',
      'The lower line starts the robot if three conditions are true at the same time.',
    ],
    `LADDER DIAGRAM (4 min)
THE UPPER LINE is called a latch: running = (start OR running) AND door_closed. Let the students write this line themselves.

Step by step in the animation: button pressed, line on, button released, line stays on. Door opens: line off. Door closes: the line stays off. Somebody has to press start again. Ask why this is wanted: a person may still be inside the cell when the door falls shut.

A WEAK POINT, good for a discussion: what happens if the start button is stuck, or somebody holds it while the door closes? Then the line switches on again without a new press. A better program asks for a NEW press: the button must go from "not pressed" to "pressed". The program in B2.G11 does this.

A RESET IS NOT A START. After a fault a person presses "reset". This only clears the message. Nothing may move because of it. Then a new press of "start" is needed (B2.G11).

THE LOWER LINE: start_robot = running AND part_is_there AND robot_free.

IMPORTANT: normal logic must not be the only protection of people. Door, emergency stop and light curtain go through special safety devices. Lecture E3.

The same program in text form is in B2.G11.`,
  );
  await D.fit(s, G + P + 'slide44_topic6_ladder.gif', 5.7, 1.35, 7.03, 3.75, 'Animation: a ladder diagram with two lines, green shows where power flows while a button is pressed and a door is opened');
  D.code(s, 'running = (start_button or running) and door_closed\nstart_robot = running and part_is_there and robot_free', 5.7, 5.0, 7.03, 1.15, 14.5);
  cap(s, 'The same two lines in a language like Python. B2.G11 also handles a button that is stuck.', 5.7, 6.22, 7.0, 0.3);
  D.deeper(s, 'B2.G11', 'PLC and robot program');

  s = D.slide(
    'Text top',
    'Two computers shake hands',
    ['The PLC knows that a part has arrived. The robot controller knows how to move. They speak with a few simple signals, and each one waits for the answer of the other. This is called a **handshake**.'],
    `HANDSHAKE (4 min)
PLAY IT WITH TWO STUDENTS. One is the PLC, one is the robot. Each signal is an arm: up means 1, down means 0.
1 The part arrives. The PLC stops the belt.
2 The PLC raises START.
3 The robot sees START, takes READY down and BUSY up. Only now may the PLC take START down.
4 The job is finished: BUSY down, DONE up.
5 The PLC has seen DONE: the belt runs, the robot is READY again.

Now let one of them make a mistake: the PLC takes START down before the robot has looked. The robot never starts, the PLC waits for DONE for ever, the whole line stands still, and there is no error message. Every handshake therefore needs a time limit. After the alarm a person looks first, then clears the fault with reset, then presses start. Reset alone must never start a movement: the robot may still be at work, or a person may be at the belt.

COMPUTER ENGINEERS know this from network protocols: two programs without a common clock need a confirmed exchange.

THE SIGNALS travel on real wires with 24 V, or over an industrial network (lecture A3, part 2).

FOR YOUR NEURAL NETWORK: the same signals. A program that needs between 0.1 and 3 seconds for its answer is no problem, if it raises DONE at the end.`,
  );
  await D.fit(s, A + P + 'slide45_topic6_shake.png', 0.6, 2.4, 7.9, 3.3, 'Time chart of five signals between PLC and robot with five numbered moments');
  [
    ['1', 'A part arrives, the belt stops'],
    ['2', 'PLC: “Start!”'],
    ['3', 'Robot: “I am busy.” Now the PLC may take “start” away'],
    ['4', 'Robot: “Done.”'],
    ['5', 'The belt runs again, the robot is ready'],
  ].forEach((r, i) => {
    const y = 2.4 + i * 0.84;
    D.card(s, 8.7, y, 4.03, 0.76);
    D.dot(s, 8.85, y + 0.165, 0.43, X.DK, r[0], { fs: 15 });
    D.txt(s, r[1], { x: 9.45, y, w: 3.15, h: 0.76, fontSize: 16, valign: 'middle' });
  });
  D.txt(s, '**What if the answer never comes?** Every waiting step needs a time limit and a message for a person.', { x: 0.6, y: 5.9, w: 7.9, h: 0.75, fontSize: 17 });

  s = D.slide(
    'Text left',
    'Teaching: the tool, the table, the points',
    [
      'The classic way to program a factory arm: drive it to a point, store the point, drive to the next one.',
      '**The tool.** Tell the arm where the tip of its tool is. This point is called **TCP**, tool centre point.',
      '**The table.** Give it a frame of its own. If the table moves, you teach three points again, not three hundred.',
      '**The points.** Joint moves for the long ways, straight moves near the part.',
    ],
    `TEACHING (3 min)
TCP: touch one fixed tip with the tool from four different directions and store the four poses. The controller calculates the only point of the tool that stayed at the same place. B2.G4 has the mathematics.

A WRONG TCP: after the gripper has been changed, people forget it. When the hand turns, the tip moves in an arc, and all points are wrong.

THE TABLE FRAME: three points on the table give origin, x direction and y direction. All other points are stored relative to it. This is the everyday use of the frames from lecture A2.

LANGUAGES: every maker has its own: RAPID (ABB), KRL (KUKA), URScript (Universal Robots). The words change, the ideas do not. B2.G11 shows a program.

OTHER WAYS
- Offline programming: the cell is built in a simulator, the program is made there. Then accuracy matters, not only repeatability (B2.1).
- Teaching by hand: take the arm and move it. Part 2, B2.5.

QUESTION: "How long does it take to teach 300 weld points at one minute per point?" Five hours, and the line stands still. This is one reason for offline programming.`,
  );
  await fig(s, A + P + 'topic6_teach.jpg', 'Arm above a table. Coloured axes at the tip of the tool and at a corner of the table; the points P1 above the block, P2 at the block and P3 above a box, joined by dotted lines');

  s = D.slide(
    'Title only',
    'Who may stand inside the fence?',
    null,
    `OPERATING MODES (3 min)
The mode is chosen with a selector switch or on the teach pendant. The two modes "by hand, slow" and "automatic" are the normal case. The third one, "by hand, fast", is not on every robot. An example (December 2026): on an arm of Universal Robots it has to be allowed in the safety settings first, it works only with a switch with three positions, and after five minutes without this switch the limit goes back to 250 mm/s. The names differ: T1, T2 and AUTO at some makers, manual and manual high speed at others.

BY HAND, SLOW: the normal mode for teaching. The speed of the tool is limited to 250 mm per second. From one side of a desk to the other that takes about five seconds. The low speed is only one of several protections. It does not promise that a person can step back in time: a hand can be caught at any speed. Therefore the special switch, training, and a free way out belong to it.

AUTOMATIC: nobody inside, door closed, and a person outside has confirmed it.

BY HAND, FAST: only for testing a program, only where the robot has this mode, and with extra rules. Do not use it in this course.

IN YOUR UNIVERSITY LAB the same ideas: test in simulation, first run at low speed, one hand at the stop button, nobody within reach, never alone, and always by the rules of the laboratory.

The rules are in ISO 10218. Lecture E3 has the details.`,
  );
  for (const [i, r] of [
    ['By hand, slow', 'Teaching. A person may stand inside, with a special switch in the hand (next slide).', '250 mm/s', 'at most, at the tip of the tool', X.OK, md.MdPanTool],
    ['By hand, fast', 'Testing a program. Not every robot has this mode, and on some it must first be allowed.', 'over 250 mm/s', 'special rules, only for trained people', X.P, md.MdWarning],
    ['Automatic', 'Production. The door is closed and the cell is empty. An open door stops the arm.', 'full speed', 'after a confirmation from outside', X.A, md.MdAutorenew],
  ].entries()) {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.4, 3.89, 4.2);
    D.dot(s, x + 0.25, 1.65, 0.8, r[4], '');
    await D.icon(s, r[5], x + 0.4, 1.8, 0.5, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 1.22, y: 1.65, w: 2.6, h: 0.8, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.65, w: 3.45, h: 1.4, fontSize: 18 });
    D.txt(s, r[2], { x: x + 0.25, y: 4.15, w: 3.45, h: 0.6, fontSize: 28, bold: true, valign: 'middle' });
    D.txt(s, r[3], { x: x + 0.25, y: 4.8, w: 3.45, h: 0.6, fontSize: 16, color: X.G });
  }
  src(s, H.cites('osha_robots', 'ur_modes', 'iso10218-1-2025') + '. December 2026', 0.6, 5.85, 12);

  s = D.slide(
    'Text top',
    'A switch with three positions',
    ['During teaching, a person stands next to the arm and holds a special switch on the back of the teach pendant. The arm can move only while the switch is pressed **halfway**.'],
    `ENABLING SWITCH (2 min)
Ask the class first: "Why is a normal push button not good enough?" Then: "What does your hand do when you are frightened?" A frightened person either lets go or grips as hard as possible. Both must stop the arm. A normal button would keep the arm moving in the second case.

The technical name is enabling device or enabling switch.

DEMONSTRATION: hold a soft bottle halfway pressed while you walk and talk. This is what teaching feels like after an hour.

After the third position, the switch has to be released completely before it can enable the arm again.`,
  );
  await D.fit(s, A + P + 'topic6_switch.png', 1.6, 2.35, 10.13, 3.45, 'Three drawings of a hand at the switch: let go, the robot stops; half pressed, the robot may move; squeezed, the robot stops');
  D.txt(s, '**Why the third position?** A frightened person lets go, or grips as hard as possible. Both must stop the arm.', { x: 0.6, y: 5.95, w: 12.1, h: 0.45, fontSize: 19 });
  src(s, D.cite('osha_robots'), 0.6, 6.5, 12);

  s = D.slide(
    'Text left',
    'The line has a rhythm: the takt time',
    [
      'A customer needs 9,000 parts in one shift. A shift has 7.5 hours of work, or 27,000 seconds.',
      'So one part has to leave the line every **3.0 seconds**. This rhythm is called the **takt time**.',
      'Now take the small arm of this week’s exercise. It has a suction cup and needs **2.65 seconds** for one part. That is its **cycle time**.',
      '2.65 is less than 3.0. Is that enough? Think before you turn the page.',
    ],
    `TAKT TIME (2 min)
CALCULATE TOGETHER: 7.5 h × 3600 = 27,000 s. 27,000 / 9,000 = 3.0 s per part.

TWO WORDS THAT ARE OFTEN MIXED UP
Takt time: what the customer needs. It comes from the order.
Cycle time: what the machine does. It comes from the robot.

The cycle time must be shorter than the takt time. How much shorter? The next slide.

The numbers of the order are an example. 2.65 s was measured in the simulation of the exercise. It is another robot than the arm with fingers in B2.4, which needs about 5 seconds for a block.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.6);
  D.eq(s, P + 'eq_takt', 5.95, 1.35, { fs: 26, w: 6.5, h: 1.6 });
  {
    const u = 6.0 / 3.0,
      bars = [['The customer needs one part every', 3.0, X.INK, '3.0 s'], ['The robot needs for one part', 2.65, X.S, '2.65 s']];
    bars.forEach((r, i) => {
      const y = 3.2 + i * 1.35;
      D.txt(s, r[0], { x: 5.7, y, w: 7, h: 0.4, fontSize: 17, bold: true });
      s.addShape(S.rect, { x: 5.7, y: y + 0.45, w: r[1] * u, h: 0.62, fill: { color: r[2] }, line: { type: 'none' }, objectName: r[0] });
      D.txt(s, r[3], { x: 5.9, y: y + 0.45, w: 3, h: 0.62, fontSize: 20, bold: true, color: X.W, valign: 'middle' });
    });
  }
  src(s, 'The order is an example. The 2.65 s were measured in the exercise of this week', 5.7, 6.2, 7);

  s = D.slide(
    'Text left',
    'Stops and bad parts eat the reserve',
    [
      'No machine runs all the time, and some parts are bad.',
      'Factories put this into one number, the **OEE**: the share of the perfect output that is left. Here it is 0.84.',
      'So the robot delivers about 8,500 good parts in a shift. **Not enough.**',
      'Two ways out: a faster robot, or fewer stops. Both reach the goal here.',
    ],
    `OEE (4 min)
OEE means overall equipment effectiveness. Three questions: does the machine run at all, does it run at full speed, are the parts good?

CALCULATE TOGETHER: 0.90 × 0.95 × 0.98 = 0.8379, about 0.84. The three values are examples. The 2.65 s are the ideal cycle time: one part without any stop.
Good parts in one shift: 27,000 × 0.8379 / 2.65 = 8,537.
Needed cycle: 3.0 × 0.8379 = 2.51 s.

A FASTER ROBOT: SPEED = 360 in the exercise gives 2.42 s, that is 9,348 parts. It also means more wear, more noise and higher forces on the suction cup.
FEWER STOPS: if the machine runs 96 instead of 90% of the time, OEE is 0.894 and 9,106 parts come out at the old speed.

To remove the cause of the stops is often easier than to make the robot faster. This is why a factory asks first for the failure rate and only then for the speed.

LINK TO SOFTWARE: availability, throughput and error rate are the numbers that you watch on a web server.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.95);
  D.eq(s, P + 'eq_oee', 5.95, 1.35, { fs: 28, w: 6.5, h: 1.3 });
  D.txt(s, '[[s|it runs]]   ×   [[t|at full speed]]   ×   [[k|with good parts]]', { x: 5.95, y: 2.62, w: 6.5, h: 0.5, fontSize: 18, align: 'center', valign: 'middle' });
  D.txt(s, 'Good parts in one shift. The customer needs 9,000.', { x: 5.7, y: 3.5, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  big(s, 5.7, 4.0, 2.25, '8,537', 'as it is now: 2.65 s per part', X.A, 1.75);
  big(s, 8.09, 4.0, 2.25, '9,348', 'faster robot: 2.42 s per part', X.OK, 1.75);
  big(s, 10.48, 4.0, 2.25, '9,106', 'fewer stops: it runs 96% of the time', X.OK, 1.75);
  src(s, 'OEE: ' + D.cite('muchiri2008') + '. The three factors are examples', 5.7, 6.0, 7);

  s = D.slide(
    'Title only',
    'Factory and laboratory ask different questions',
    null,
    `FACTORY AND LABORATORY (2 min)
A summary of B2.6 and a preparation for the second half of the course, where most examples come from the right column.

Read a row and ask: "Who is right?" Both. They solve different problems. The table shows typical cases. There are factories that change their product every day, and laboratories that count every failure.

"The world": in a factory you change the world until the robot fits. In a home the robot has to live with the world as it is.

BRIDGES BETWEEN THE TWO
- Drivers for industrial arms exist in ROS 2.
- Cameras with learned programs work in many cells: the network finds the part, the rest is classic.
- Force sensors have come from the laboratory to the factory.`,
  );
  D.table(
    s,
    [
      ['', 'Typical in a factory', 'Typical in a laboratory, home, hospital'],
      ['**The question**', 'How rarely does it fail? How many per hour?', 'What can it do at all?'],
      ['**The world**', 'Is changed until the robot fits', 'Stays as it is. The robot has to fit'],
      ['**The program**', 'Fixed points, tested, runs for years', 'Plans or learns, new every day'],
      ['**After a failure**', 'Stop, lamp, a person comes', 'Try again, collect the data'],
      ['**Can learn from the other**', 'To live with things that change', 'To count failures'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 4.5, 4.63], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'A good robot engineer can talk with both sides: with those who train networks and with those who program a PLC.', 0.6, 5.65, 12.13, 0.85, 18);

  // ════════════════════════════════════════════════ EXERCISE AND WRAP-UP
  D.section('Exercise and wrap-up', '');
  s = D.slide(
    'Text left',
    'This week in simulation: around the post',
    [
      'A small arm with two joints and a suction cup brings six parts from the grey tray to the teal tray. An orange post stands in the way.',
      '**1. Guess first.** The first run starts by itself. The program turns both joints straight to the goal and knows nothing about the post. How many of the six parts arrive? Write it down.',
      '**2.** Unzip **B2_1_around_the_post.zip**, open **worlds/around_the_post.wbt** in Webots, press play if it waits.',
      '**3.** A **control panel** opens in your browser. Look at the **joint map** of B2.2. Grey: here the arm touches the post. Red: what the arm does.',
    ],
    `THE EXERCISE (2 min)
Folder: B2_1_around_the_post. Simulator: Webots R2027a. All settings are in the control panel and at the top of the program pick.py. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

The recording shows the planner at work (ROUTE = "planner"), so that everybody knows the aim. The numbers of the six experiments come two slides later: let the students guess first.

THE THREE NUMBERS on the right are settings: the speed limit and the distance stand at the top of pick.py, the 8 mm belong to the model of the suction cup.

THE FIRST RUN: no part arrives, the arm hits the post six times. Let everybody write down a guess before the world is opened, because the first run starts by itself.

BEFORE EXPERIMENT 2, let them guess again: the point in between is (36, −100) in the file, shoulder 36 degrees, elbow −100. Does the arm pass? It does not. They have to find a better one on the map.

A HINT THAT YOU CAN GIVE: "The answer is on the display. Look for the gap below the grey shape."

THE PLANNER OF THE EXERCISE lays a grid with steps of 5 degrees over the joint map (69 × 61 = 4,209 points), searches the shortest way through the free points (method A*, lecture C5), and then cuts the corners. It tests every piece of the way, every quarter of a degree. This is possible because there are only two joints. It uses no chance, so it finds the same path every time.

LIMITS OF THE MODEL: the arm follows its path exactly, also over the corners, and the test for contacts runs over the corners, too. The fastest joint speeds up and brakes with 900 degrees per second squared along the whole way, but at a corner of the way the arm changes its direction without a stop. A real arm would have to round the corner. We calculated what this costs: about 3.0 s per part with rounded corners and 3.19 s with a stop at each corner, instead of 2.65 (B2_part1_exercise_calculations.py). There are no motors with torque. Contacts are calculated from the geometry. The suction cup is a model: it needs 0.18 s and forgives 8 mm.`,
  );
  await D.fit(s, G + P + 'slide50_simulation_ex1.gif', 5.7, 1.35, 5.05, 5.2, 'Recording: a two-joint arm brings six parts around an orange post while a map of its joint angles is drawn');
  big(s, 10.93, 1.35, 1.8, '180°/s', 'speed limit in the file', X.S, 1.62);
  big(s, 10.93, 3.13, 1.8, '2 cm', 'distance that the planner keeps', X.T, 1.62);
  big(s, 10.93, 4.91, 1.8, '8 mm', 'error that the cup forgives', X.A, 1.62);

  // picture: B2_shared_panel_pictures.py
  s = D.slide(
    'Text left wide',
    'The control panel: predict, run, compare',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'The arm draws its line on the joint map. Below it a curve shows the distance to the post.',
      'Every finished run becomes a line in a table: parts that arrived, seconds for a part, smallest distance.',
      'Under **Your own values** you can change all settings yourself.',
    ],
    `THE PANEL (1 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line.

THE COLOURS ON THE MAP: grey, here the arm touches the post. Amber (only with the planner): nearer to the post than you allow. Violet: the way that the program has chosen. Red: what the arm does. At a collision the red line ends at the grey shape.

"Fast" at the top runs the simulation as fast as the computer can. "Real time" is better for watching.

Whoever prefers the program changes the same settings at the top of pick.py, saves the file, and resets the simulation. The panel never changes the file.`,
  );
  await D.fit(s, A + P + 'exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks whether the arm passes the post with the elbow to the right, offers three answers, and has two buttons Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
Write the prediction down before you press Run. It takes ten seconds and you learn much more.

The results are on the next slide. If students work alone, tell them to stop here first.

In the control panel the experiments have the same numbers 1 to 6. In the program you change the settings at the top of pick.py.

UNITS: SPEED in degrees per second, MARGIN and CAMERA_ERROR in metres, WAIT in seconds, VIA in degrees (shoulder, elbow).

BACK TO THE START after each experiment: ROUTE = "straight", ELBOW = "left", VIA = (36, -100), MARGIN = 0.02, SPEED = 180, WAIT = 0.25, CAMERA_ERROR = 0.000, SEED = 7, POST = (0.40, 0.00). Experiments 3 to 6 all need ROUTE = "planner". Save the file, then reset the simulation.

For fast students, numbers 7 to 9 in the panel: the post moves, a combination below 2.4 seconds with six parts, and a check with more attempts for experiment 6.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Setting', 'Your prediction'],
      ['**1  The other elbow**', 'ELBOW = "right"', 'Does the arm pass the post now?'],
      ['**2  One point in between**', 'ROUTE = "via", then VIA = (36, -120) and (36, -140)', 'Where is the gap on the map?'],
      ['**3  The planner**', 'ROUTE = "planner", MARGIN = 0, 0.02, 0.04, 0.05 (metres)', 'What does a safety distance cost?'],
      ['**4  Speed**', 'planner, SPEED = 60, 180, 360', 'Twice as fast, twice as many parts?'],
      ['**5  Waiting for the suction**', 'planner, WAIT = 0.18, then 0.10 (seconds)', 'How long does the cup need?'],
      ['**6  A bad camera**', 'planner, CAMERA_ERROR = 0.005, then 0.010', 'How much does the cup forgive?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 5.4, 3.63], fs: 16.5, rowH: [0.48, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, 'Choose the experiment in the control panel, or change the lines at the top of **pick.py** and **set them back afterwards**. Our results are on the next slide.', { x: 0.6, y: 6.05, w: 12.1, h: 0.65, fontSize: 17 });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
Measured in Webots R2027a with the exercise world in December 2026.

1 Straight way: 0 of 6 with both elbows.
2 (36, −100) as in the file: 0 of 6. (36, −120): 6 of 6, 2.64 s, 3 mm between arm and post. (36, −140): 6 of 6, 2.86 s, 24 mm.
3 MARGIN 0: 2.61 s, less than 1 mm distance. 0.02: 2.65 s, 21 mm. 0.04: 2.68 s, 40 mm. 0.05: no way found, the arm does not move.
   Why no way with 0.05? When the arm turns past the post, its upper arm cannot be farther away than 43 mm.
4 SPEED 60: 4.80 s per part. 180: 2.65 s. 360: 2.42 s. Six times the speed limit, about twice the parts.
5 WAIT 0.25 (as in the file): 2.65 s. 0.18: 2.59 s, all parts arrive. 0.10: the arm lifts before the cup holds, no part arrives.
6 CAMERA_ERROR 0.003 and 0.005: 6 of 6. 0.010: 3 of 6. This was a lucky series of errors. With SEED = 1 it is 4 and 2 of 6 (2.65 and 2.66 s), and on average of 1,000 series 4.3 of 6 with 5 mm and 1.6 of 6 with 10 mm. Six parts are too few to judge a camera.

THE FASTEST COMBINATION that we tried: MARGIN 0, SPEED 360 and WAIT 0.18 together: 2.33 s, less than 1 mm away from the post. With MARGIN 0.02 it takes 2.36 s and keeps 21 mm. Ask: "Which one would you allow in a real factory?"

WITH A CHECK: a few more lines ("does the cup hold something? if not, look again") bring CAMERA_ERROR 0.010 from 3 of 6 to 6 of 6, with up to four attempts for each part, the first one included. It then takes 3.51 s per part. This was a lucky series: on average 4.3 of 6 arrive with four attempts.

IF THE POST MOVES (number 7 in the panel): with POST = (0.38, 0.10) the points in between bring only 2 and 3 of 6 parts, the planner 6 of 6 in 2.73 s. The program tells the planner the new place. A planner knows only its model, as in B2.2. The point in between has to be found again by a person.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Parts that arrived', 'Time for one part, and what we learn'],
      ['**1  The other elbow**', '0 of 6', 'The post is in the way of both elbows'],
      ['**2  One point in between**', '6 of 6 with (36, −120)', '2.64 s, only 3 mm beside the post. With −140: 2.86 s, 24 mm'],
      ['**3  The planner**', '6 of 6 with 0, 0.02 and 0.04', '2.61 s (less than 1 mm), 2.65 s (21 mm), 2.68 s (40 mm). With 0.05 there is no way'],
      ['**4  Speed** 60, 180, 360', '6 of 6', '4.80 s, 2.65 s, 2.42 s'],
      ['**5  Waiting** 0.18, 0.10', '6 of 6, then **none**', '2.59 s. With 0.10 the arm lifts before the cup holds'],
      ['**6  Camera** 0.005, 0.010', '6 of 6, then **3 of 6**', '2.65 s. Another series of errors: 4 of 6, then 2 of 6 (2.66 s)'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.3, 3.0, 5.83], fs: 16.5, rowH: [0.48, 0.62, 0.72, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'By hand we found a way of 2.64 seconds, the planner one of 2.65. If the post moves, the planner can search again, as soon as its model knows the new place.', 0.6, 5.85, 12.13, 0.85, 17);

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask four students to complete the sentences.

The idea behind all four: an arm moves well through free air, if the world is known. The rest of the course is about worlds that are not known.

NEXT, part 2: the hand touches something. A correct position is not enough any more. If the table is one millimetre higher than expected, a stiff arm breaks a glass, and a soft arm wipes the table clean.`,
  );
  H.takeaway(
    s,
    [
      ['B2.1', 'The build decides: delta for speed, SCARA for pressing down, six joints for every direction, gantry for size. The gripper is a part of the payload.', X.A],
      ['B2.2', 'A planner searches a way for the whole arm on a map of its joints. It knows only the world that you put into its model.', X.T],
      ['B2.4', 'Eight steps with 98% each are 85% together. Ask after every step whether it worked, and try again.', X.S],
      ['B2.6', 'A factory wants the same movement without a surprise. The PLC gives the order, the robot answers, and tenths of a second count.', X.G],
    ],
    1.1,
    1.25,
  );

  H.quiz(
    [
      {
        name: 'arms and planning',
        ask: [
          'Why does an arm with seven joints have an advantage over one with six?',
          'An arm has a payload of 5 kg. The gripper weighs 1 kg, the part 4.5 kg. Will it work?',
          'One joint is wrong by 0.02°. How far is the hand off at a distance of 0.8 m?',
          'MoveIt says “goal in collision” just before the fingers close around a block. Why?',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are on the slide after the next one.`,
      },
      {
        name: 'the job and the factory',
        ask: [
          'Yesterday the arm went over the wall, today it goes past its side. Same program. What happened?',
          'Each of eight steps works 97 times out of 100. How often does the whole job work? And with one more attempt, if that attempt is independent of the first?',
          'The gripper pushes the block away before the fingers close. What is missing in the program?',
          '7,200 parts in 8 hours, OEE 85%. Is a cycle time of 3.6 seconds short enough?',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are on the next slide.`,
      },
    ],
    [
      'Its elbow can move while the hand rests. This helps to pass an obstacle.',
      '**No.** The gripper is a part of the load, so 4 kg are left for the part.',
      '0.02° = 0.00035 rad, times 0.8 m: about **0.3 mm**.',
      'The block is still an obstacle in the planning scene. Allow its contact with the fingers.',
      'The planner uses random numbers. Store a good path and use it again.',
      '0.97⁸ = 0.784, about **78%**. With an independent second attempt about **95%**.',
      'The position above the block (**pre-grasp**) and a straight way down.',
      '**No.** The takt time is 28,800 s / 7,200 = 4.0 s, and 4.0 × 0.85 = **3.4 s**.',
    ],
    `ANSWERS (3 min)
1. Seven joints for six numbers of the hand: one freedom is left. The arm can move its elbow while the hand rests.
2. 1 kg of gripper leaves 4 kg for the part. And even below 4 kg the distance of the load from the flange has to be checked.
3. 0.02 degrees = 0.00035 rad, times 0.8 m = 0.28 mm, about 0.3 mm.
4. The block is an obstacle in the model of the world.
5. The planner uses random numbers. The same random seed gives the same path only if nothing else has changed.
6. 0.97 to the power 8 = 0.784, about 78%. With one more attempt for the whole job: 1 − 0.216 × 0.216 = 0.953, about 95%. This holds if every failure is noticed and if the second attempt has the same chance as the first. If the same cause returns, a second attempt helps less (B2.G9).
7. The position above the block, the pre-grasp, is missing. The way to the block should end with a straight, slow movement from above.
8. 28,800 / 7,200 = 4.0 s takt time. 4.0 × 0.85 = 3.4 s. So a cycle time of 3.6 s is too long.`,
  );

  D.terms(
    [
      ['Link', 'A stiff part of an arm between two joints, like your forearm.', 'B2.1'],
      ['Flange', 'The plate at the end of the arm where a tool is screwed on.', 'B2.1'],
      ['Gripper', 'The tool that holds things: fingers, a suction cup or a magnet.', 'B2.1'],
      ['Reach', 'The largest distance from the base at which the arm can work.', 'B2.1'],
      ['Workspace', 'All points that the hand can reach.', 'B2.1'],
      ['SCARA', 'An arm with two links that move flat and a rod that goes straight down.', 'B2.1'],
      ['Delta robot', 'Three light legs hold one small plate. The motors stay at the top. Very fast.', 'B2.1'],
      ['Gantry', 'Three straight axes on a frame, as in many 3D printers.', 'B2.1'],
      ['Payload', 'The largest load that the arm may carry. The gripper is a part of the load.', 'B2.1'],
      ['Torque', 'A turning force: force times the length of the lever. Unit: newton metre (Nm).', 'B2.1'],
      ['Repeatability', 'How well an arm comes back to a point that it has visited before.', 'B2.1'],
      ['Accuracy', 'How well an arm reaches a point that is only given in numbers.', 'B2.1'],
      ['Cobot', 'An arm made to share a space with people. Whether it needs a fence depends on the whole job.', 'B2.1'],
      ['Motion planning', 'Searching a way for the whole arm from start to goal that touches nothing.', 'B2.2'],
      ['Planning scene', 'The planner’s model of the world: the arm, all objects, and what may touch what.', 'B2.2'],
      ['Collision', 'An unwanted contact, for example between forearm and wall.', 'B2.2'],
      ['Joint map', 'A map with one axis for every joint. The whole arm is one point on it. Technical name: configuration space.', 'B2.2'],
      ['Random tree', 'A net of tested points that grows towards random points. Two trees that meet give a path.', 'B2.2'],
      ['Padding', 'A safety distance around the arm or the obstacles in the model.', 'B2.2'],
      ['Joint move', 'Every joint turns evenly to its goal. The hand flies on a curve. Commands: MoveJ, PTP.', 'B2.2'],
      ['Straight move', 'The hand follows a line, and the joints do what is needed. Commands: MoveL, LIN.', 'B2.2'],
      ['MoveIt 2', 'A free program for ROS 2 that plans the movements of arms.', 'B2.2'],
      ['Pre-grasp', 'The position shortly above or in front of an object, from which the hand goes straight to it.', 'B2.4'],
      ['Tolerance', 'How far a hand may miss the middle of a part and still hold it.', 'B2.4'],
      ['State machine', 'A program that is always in one state. A check decides which state comes next.', 'B2.4'],
      ['Work cell', 'The smallest complete unit in a factory: arm, tools, belts, sensors and protection.', 'B2.6'],
      ['PLC', 'Programmable logic controller. A computer that reads inputs, calculates and sets outputs in an endless loop.', 'B2.6'],
      ['Handshake', 'Two computers confirm each signal before they go on.', 'B2.6'],
      ['Teach pendant', 'A tablet or box with buttons with which a person moves and programs an arm.', 'B2.6'],
      ['TCP', 'Tool centre point. The point of the tool for which all movements are calculated.', 'B2.6'],
      ['Takt time', 'The rhythm that the customer needs: working time divided by the number of parts.', 'B2.6'],
      ['Cycle time', 'The time that the machine needs for one part.', 'B2.6'],
      ['OEE', 'The share of the perfect output that is left after stops, slow running and bad parts.', 'B2.6'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['ifr2026industrial', 'ur5e_data', 'ur_torques', 'fr3_datasheet', 'fanuc_sr6ia', 'abb_irb360', 'robodk_kr210', 'robotiq_manual', 'makino2014', 'rey1999', 'slamani2012', 'iso10218-1-2025', 'iso10218-2-2025', 'hartmann2026', 'osha_robots', 'osha1910_147', 'ur_modes', 'iec61131-3-2025', 'muchiri2008', 'lozanoperez1983', 'kuffner2000', 'geraerts2007', 'kunz2012', 'sucan2012', 'pan2012', 'hornung2013', 'mahler2017', 'mahler2018', 'moveit_concepts', 'moveit_scene', 'moveit_monitor', 'moveit_time', 'moveit_pilz', 'moveit_servo'],
      },
      {
        head: 'Go deeper',
        ids: ['siciliano2016', 'raghavan1993', 'pierrot1990', 'iso9283-1998', 'gilbert1988', 'berenson2011', 'karaman2011', 'ratliff2009', 'kalakrishnan2011', 'sundaralingam2023', 'moveit_kinematics', 'moveit_bullet', 'moveit_python', 'moveit_mtc', 'hanley1983', 'colledanchise2018', 'amdahl1967', 'wachter2024'],
      },
      { head: 'To read next', ids: [['lynch2017', 'Free PDF from the authors. Chapters 10 and 12'], ['tedrake_manipulation', 'Free online book'], ['moveit_first', 'First steps with MoveIt 2']] },
      { head: 'Robot models, programs, icons', ids: [['menagerie', 'UR5e, Franka arm, Robotiq gripper'], 'material_icons'], lines: ['Exercise world: Webots R2027a, Cyberbotics', 'SCARA, delta, gantry and factory arm: own models'] },
      { head: 'Made for this course', lines: ['All pictures, animations and charts. Planning, torques, times and errors were calculated or simulated with these models. The numbers of the error sum, the chains and the OEE are examples'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at the website of the maker.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['B2.G1', 'Arm architectures and the spherical wrist', 'Which joint does what, and why three axes should meet in one point'],
      ['B2.G2', 'The delta robot in equations', 'Inverse kinematics, acceleration, speed of hand and motors'],
      ['B2.G3', 'Payload: torque, inertia and own weight', 'What a quick start costs, and why the shape of the load counts'],
      ['B2.G4', 'Measuring repeatability and accuracy', 'The test of ISO 9283, and how to find the tip of a tool'],
      ['B2.G5', 'Collision checking', 'Pairs, distances, and contacts between two tests'],
      ['B2.G6', 'Joint space or hand space?', 'Eight answers for one goal, the speed on a line, a cup of tea'],
      ['B2.G7', 'Random trees and time, in numbers', 'The algorithm, 100 runs, and the fastest movement along a path'],
      ['B2.G8', 'MoveIt 2 in detail', 'Parts, planners, and a program in Python'],
      ['B2.G9', 'Errors, failures and retries, calculated', 'Three formulas, a test plan and the code of the state machine'],
      ['B2.G10', 'Cycle time and cell layout', 'Estimate a movement on paper, and find a better place for the base'],
      ['B2.G11', 'Robot program and PLC program', 'Structured text, response time, a taught program'],
    ],
    `GO DEEPER (1 min if you show it)
Eleven items for readers who want the formulas, the limits and the literature. Every line on the slide is a link, and every main slide with more behind it has a link at the bottom.

In class you can take one item as an extra, for example B2.G5 (collision checking) for computer engineers, or B2.G10 (cycle time and layout) for industrial engineers.

Part 2 of this lecture continues the numbering.`,
  );

  // ---------------------------------------------------------------- G1
  s = D.deep(
    'B2.G1',
    'Title only',
    'Five builds, described by their joints',
    null,
    `ARCHITECTURES
R means a turning joint (revolute), P a sliding joint (prismatic). The order goes from the base to the hand.

SERIAL: every joint carries all the following ones. PARALLEL: several legs hold the same plate.

ERRORS: in a serial arm, the errors of the joints add up along the chain. A turning joint: its small angle error (in radian) times the distance of the hand from its axis. So 0.02 degrees give 0.3 mm at 0.85 m. A sliding joint: 1 mm of error stays 1 mm, at any distance. This helps a gantry. Each of these small shifts has its own direction, so they add up as arrows (vectors), not as plain numbers. In a parallel robot several legs share the load, so the structure is stiff for its weight, but the workspace is small compared with the machine.

DIRECT AND INVERSE KINEMATICS CHANGE PLACES: for a serial arm the forward kinematics is easy and the inverse is hard. For a parallel robot it is the other way round. The delta robot is an example (B2.G2). The Stewart platform with six legs is the second well-known one (A4.8).`,
  );
  D.table(
    s,
    [
      ['Build', 'Joints', 'What the hand can do', 'Strengths. Limits'],
      ['**Six axes**', 'RRRRRR', 'All six', 'Reaches around things. Motors carry motors'],
      ['**Seven axes**', 'RRRRRRR', 'All six, and one free', 'Free elbow. One more motor'],
      ['**SCARA**', 'RRPR or PRRR', 'Four: x, y, z, turn about the vertical', 'Stiff downwards. No tilt'],
      ['**Delta**', '3 legs, one motor each', 'Three: x, y, z. Often a fourth: turn', 'Light moving parts. Small, flat workspace'],
      ['**Gantry**', 'PPP', 'Three: x, y, z', 'Easy to calculate, any size. Large frame'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.7, 2.6, 3.7, 4.13], fs: 16, rowH: [0.45, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'R: a joint that turns. P: a joint that slides. The order goes from base to hand. The delta is a **parallel** robot: three legs work side by side. The others are **serial**.', { x: 0.6, y: 5.6, w: 12.1, h: 0.8, fontSize: 16.5 });
  src(s, H.cites('siciliano2016', 'rey1999'), 0.6, 6.55, 12);

  s = D.deep(
    'B2.G1',
    'Text left',
    'If three axes meet, the problem splits in two',
    [
      'Many factory arms have a **spherical wrist**: the last three axes cross in one point, the wrist centre.',
      'The last three joints cannot move this point. So inverse kinematics has two easy parts:',
      '**1** Go back from the hand to the wrist centre. Joints 1 to 3 have to bring it there.',
      '**2** Joints 4 to 6 give the rest of the direction.',
      'The UR5e has no such point. Three of its axes are parallel, and this gives a formula, too (A2.G5).',
    ],
    `SPHERICAL WRIST
p: position of the hand. R: its direction as a rotation matrix. z-hat: the unit vector (0, 0, 1), so R z-hat is the direction in which the hand points. d6: the distance from the wrist centre to the hand.

Donald Pieper showed in 1968 that an arm with six joints has a closed solution if three neighbouring axes meet in one point. Parallel axes "meet at infinity", which is the case of the UR arms.

NUMBER OF ANSWERS: 2 shoulders × 2 elbows × 2 wrists = 8 for both types, if the joints can turn far enough. For a general arm with six turning joints there can be up to 16 (Raghavan and Roth). Then a numerical method is used.

THE PICTURE: left our own model of a factory arm, right the UR5e with the axes of its joints 4, 5 and 6.`,
  );
  await fig(s, A + P + 'G1_wrists.jpg', 'Two wrists with their three axes drawn as rods. Left: all axes cross in one point. Right, UR5e: the axes pass each other');
  formula(s, P + 'eq_wrist', ['[[a|p with w]]: wrist centre. p: hand', 'd₆: distance between the two', 'R ẑ: direction in which the hand points'], 5.7, 5.12, 7.03, 1.25, { fs: 24, split: 3.1, size: 14.5 });
  src(s, H.cites('lynch2017', 'raghavan1993'), 5.7, 6.5, 7);

  // ---------------------------------------------------------------- G2
  s = D.deep(
    'B2.G2',
    'Text left',
    'Inverse kinematics of a delta: one circle, three times',
    [
      'Look at one leg from the side. The knee moves on a circle around the motor. The rod has a fixed length ℓ, so the knee must also lie on a sphere around the plate.',
      'Circle and sphere meet in two points. The delta uses the outer one.',
      'x, y, z: from the motor to the end of the rod, seen in the frame of this leg.',
      'Do the same for the legs at 120° and 240°. The three equations do not depend on each other.',
    ],
    `DELTA, INVERSE KINEMATICS
The plate cannot turn, because each leg has two parallel rods. Therefore each end of a rod is the plate centre plus a constant offset.

FOR ONE LEG: turn the plate position into the frame of the leg, x = x_P + r − R (outward), y = y_P (sideways), z = z_P. Then expand (x − L cos θ)² + y² + (z − L sin θ)² = ℓ². This gives x cos θ + z sin θ = K, with K = (x² + y² + z² + L² − ℓ²)/(2L). Solution: θ = atan2(z, x) ± arccos(K/√(x² + z²)). The plus sign is the outer knee. If |K| is larger than the root, the point is out of reach.

PICTURE: plate at (10, 0, −75) cm, motor angle −19°. EXAMPLE with the same sizes, plate at (10, 5, −75) cm: motor angles −19.7°, −31.0°, −39.6°. We put them into the forward kinematics (three spheres that meet) and got the same point back.

NEGATIVE ANGLES point downwards.`,
  );
  await D.fit(s, A + P + 'G2_leg.png', 5.7, 1.35, 7.03, 3.35, 'One leg of a delta robot from the side: fixed frame, motor, upper arm of 30 cm, rods of 72 cm, plate; the plate is at (10, 0, −75) cm and the motor angle is −19 degrees');
  D.card(s, 5.7, 4.8, 7.03, 1.72);
  D.eq(s, P + 'eq_deltaleg', 5.9, 4.85, { fs: 17, w: 6.6, h: 0.5 });
  D.eq(s, P + 'eq_deltasol', 5.8, 5.4, { fs: 15, w: 3.7, h: 1.05 });
  D.eq(s, P + 'eq_deltak', 9.55, 5.4, { fs: 14, w: 3.1, h: 1.05 });
  src(s, H.cites('pierrot1990', 'rey1999') + '. Sizes: own example', 5.7, 6.62, 7);

  s = D.deep(
    'B2.G2',
    'Text left',
    'How hard does 0.15 seconds pull?',
    [
      'The hand has to go 305 mm and stop, in 0.15 seconds. With a smooth start and stop, the largest acceleration is about eight times gravity.',
      'The factor 5.77 belongs to the smooth curve of the chart. The smallest possible factor is 4: full power for half the way, then full braking. That gives 5.5 g.',
      'A gripper of 100 grams then pulls with 8 newtons, like a weight of 0.8 kg.',
    ],
    `ACCELERATION
The smooth curve is the minimum-jerk profile: x(u) = D (10u³ − 15u⁴ + 6u⁵) with u = t/T. Its largest acceleration is (10/√3) D/T² = 5.77 D/T², its largest speed 1.875 D/T.

D = 0.305 m, T = 0.15 s: a = 78.3 m/s² = 8.0 g, v = 3.8 m/s.
Full power, full braking: a = 4 D/T² = 54.2 m/s² = 5.5 g, v = 2 D/T = 4.1 m/s.

The real robot also has to go 25 mm up and down in this time, and the corners are rounded. So the numbers are an estimate for the long part of the path.

FORCE: 0.1 kg × 78 m/s² = 7.8 N.`,
  );
  {
    const n = 60,
      t = [...Array.from({ length: n + 1 }, (_, i) => i / n), 0.4999].sort((a, b) => a - b),
      g = 9.81,
      a0 = 0.305 / 0.15 ** 2 / g;
    lines(s, t.map((u) => +(u * 150).toFixed(2)), [['Smooth curve', t.map((u) => +(a0 * (60 * u - 180 * u * u + 120 * u ** 3)).toFixed(3)), 'a'], ['Full power, full braking', t.map((u) => +(u < 0.5 ? 4 * a0 : -4 * a0).toFixed(3)), 'g']], 5.7, 1.35, 7.03, 3.75, {
      title: 'Acceleration of the hand, in multiples of gravity',
      xt: 'Time (milliseconds)',
      xu: 30,
      xf: '0',
      lo: -10,
      hi: 10,
      unit: 5,
      alt: 'Line chart: the smooth curve rises to 8 g after 32 milliseconds and falls to −8 g after 118; full power stays at 5.5 g for half the time and then changes to −5.5 g',
    });
  }
  formula(s, P + 'eq_deltaacc', ['D: the way, 0.305 m', 'T: the time, 0.15 s'], 5.7, 5.25, 7.03, 1.15, { fs: 17, split: 4.9, size: 14.5 });
  src(s, 'Own calculation. Test path: ' + D.cite('abb_irb360'), 5.7, 6.55, 7);

  s = D.deep(
    'B2.G2',
    'Text left',
    'The same motor speed, a different hand speed',
    [
      'The Jacobian (A2.G9) connects the speeds of motors and hand. For the delta it changes from place to place.',
      'In the middle, one radian per second at the motors gives 0.45 m/s sideways, but only 0.20 m/s up and down.',
      'Towards the edge the fastest direction becomes faster and the slowest one slower. The slowest direction is then tilted, no longer straight up.',
      '**What it means:** fast sideways also means less force sideways, and a motor error grows with the same factor.',
    ],
    `JACOBIAN OF THE DELTA
For each leg: s · v = (s · b) θ-dot. s is the vector along the rod, from the knee to the plate, v the velocity of the plate, b the direction in which the knee moves (times L). Three legs give Jx v = Jq θ-dot, so J = Jx⁻¹ Jq. We checked it against small differences of the forward kinematics.

THE CHART shows the singular values of J for the sizes in B2.G2 at z = −75 cm. The largest and the smallest singular value tell how fast the hand moves in its fastest and in its slowest direction when the motor speeds together have the length 1 rad/s.

THE DIRECTIONS: in the middle, the slowest direction is straight up and down (0.205 m/s). At 40 cm it is tilted: 0.62 outwards for 0.78 downwards, with 0.158 m/s. Straight up the hand makes 0.193 m/s there, and sideways, along the circle around the middle, 0.606 m/s. So the factor between the extremes is 3.8, and the factor between sideways and straight up is 3.1.

SINGULARITIES: a parallel robot has two kinds. If an upper arm and its rods are in one line, the hand cannot move further (edge of the workspace). If the rods of the legs become parallel to one plane, the plate can move although all motors stand still. The second kind must be kept out of the workspace by design.`,
  );
  lines(s, [0, 10, 20, 30, 40], [['Fastest direction', [0.453, 0.472, 0.5, 0.541, 0.606], 'a'], ['Slowest direction', [0.205, 0.204, 0.198, 0.185, 0.158], 's']], 5.7, 1.35, 7.03, 4.1, {
    title: 'Speed of the hand for 1 rad/s at the motors (m/s)',
    xt: 'Distance of the plate from the middle (cm)',
    xu: 10,
    xf: '0',
    lo: 0,
    hi: 0.8,
    unit: 0.2,
    alt: 'Line chart: the fastest direction grows from 0.45 to 0.61 metres per second between the middle and 40 cm, the slowest falls from 0.20 to 0.16',
  });
  key(s, 'At 40 cm the fastest direction is almost **four** times as fast as the slowest. Sideways against straight up: **three** times.', 5.7, 5.6, 7.03, 0.75, 17);
  src(s, 'Own calculation for the sizes of the leg two slides back. Method: ' + D.cite('pierrot1990'), 5.7, 6.5, 7);

  // ---------------------------------------------------------------- G3
  s = D.deep(
    'B2.G3',
    'Text left',
    'Add the weights of all links, each with its lever',
    [
      'The torque that holds a joint is a sum over all parts that the joint carries: links, gripper and load. Each weight counts with its horizontal distance r from the joint. On the back side, r is negative.',
      'Look at the lowest line: at 80 cm this arm needs 43 Nm for itself.',
      'The second part of the formula belongs to a **moving** arm. The next slide has numbers for it.',
    ],
    `STATIC TORQUE
τ_i: torque of joint i. m_k: mass of part k. r_ik: horizontal distance of its centre of mass from the axis of joint i, positive in front of the axis and negative behind it. This simple sum holds for joints with a horizontal axis: shoulder, elbow and wrist 1. About a vertical axis, such as the base, a weight has no torque at all. The general formula takes for each mass the cross product of lever and weight, adds them up, keeps the part along the axis, and changes the sign, because the motor has to hold against gravity. g = 9.81 m/s². M: mass matrix, q̈: accelerations of the joints. Two more parts are left out here: forces that depend on the speeds, and friction.

CALCULATED with the MuJoCo model of the UR5e: total mass 21.0 kg (the data sheet says 20.7 kg with the cable). Hand 30 cm above the level of the base, pointing down. The load hangs 6 cm below the flange.

AT 80 cm: 43.3 Nm empty, 62.9 with 2.5 kg, 82.6 with 5 kg. The 5 kg alone: 5 × 9.81 × 0.80 = 39.2 Nm.

AT 30 cm the elbow is behind the shoulder. The parts behind the axis have a negative lever and win by a little: −0.8 Nm for the empty arm, so its line starts below zero.

THE SIGN: along the axis a, gravity turns the arm with a · (r × F). To hold the arm, the motor needs the same torque in the other direction: τ = −a · Σ (r × F). The formula on the slide already counts the holding torque as positive in front of the axis, so it has no minus sign.

Where the mass matrix comes from: Lynch and Park, Modern Robotics, chapter 8.`,
  );
  {
    const T = N.torque_shoulder;
    lines(s, T['0'].map((r) => Math.round(r[0] * 100)), [['5 kg', T['5'].map((r) => r[1]), 'a'], ['2.5 kg', T['2.5'].map((r) => r[1]), 's'], ['no load', T['0'].map((r) => r[1]), 'g']], 5.7, 1.35, 7.03, 3.55, {
      title: 'Torque of the shoulder to hold the arm (Nm)',
      xt: 'Distance of the hand from the base axis (cm)',
      xu: 10,
      xf: '0',
      x0: 30,
      x1: 80,
      lo: 0,
      hi: 100,
      unit: 25,
      alt: 'Line chart: between 30 and 80 cm the torque of the shoulder grows from about 0 to 43 Nm without load, to 63 with 2.5 kg and from 14 to 83 with 5 kg',
    });
  }
  formula(s, P + 'eq_taudyn', ['m: mass of a part, r: its lever, with sign', 'M: mass matrix', 'q with two dots: accelerations'], 5.7, 5.0, 7.03, 1.45, { fs: 17, split: 4.0, size: 14.5 });
  src(s, 'Own calculation with the model of the UR5e (' + D.cite('menagerie') + ')', 5.7, 6.55, 7);

  s = D.deep(
    'B2.G3',
    'Title only',
    'A quick start adds more torque than the load',
    null,
    `STARTING TORQUE
Pose: hand at 80 cm, load 6 cm below the flange. "Starting" means: the shoulder accelerates upwards with 450 degrees per second squared (7.85 rad/s²) and carries the whole arm with it. All other joints keep their angles. This is our assumption for a quick movement, not a value of the maker.

SHOULDER with 5 kg: 83 Nm to hold, 133 Nm to start. The maker publishes 150 Nm as the maximum of this joint, and writes on the same page that an application cannot use the full value. So 133 Nm does not mean "17 Nm are left". Friction and joints that move at the same time come on top, and the controller may refuse the movement. The calculation shows the size of the numbers. It does not replace the payload chart of the maker.
ELBOW: 40 and 64 Nm. WRIST 1: 6 and 9.5 Nm, published maximum 28 Nm.

WHAT YOU SEE: the shoulder is the bottleneck of a stretched arm. Fold the arm, and the same load is easy.

A PRACTICAL RULE: if a robot stops with a torque error, lower the acceleration first, then bring the load closer, and only then change the arm.`,
  );
  {
    const a = N['torque_all_joints_0kg'],
      b = N['torque_all_joints_5kg'],
      r0 = (v) => (v < 10 ? v.toFixed(1) : String(Math.round(v)));
    D.table(
      s,
      [
        ['Joint', 'Hold the empty arm', 'Hold 5 kg', 'Start quickly with 5 kg', 'Published maximum'],
        ['**Shoulder**', r0(a.static[1]), r0(b.static[1]), `**${r0(b.starting[1])}**`, '150'],
        ['**Elbow**', r0(a.static[2]), r0(b.static[2]), `**${r0(b.starting[2])}**`, '150'],
        ['**Wrist 1**', r0(a.static[3]), r0(b.static[3]), `**${r0(b.starting[3])}**`, '28'],
      ],
      { x: 0.6, y: 1.4, w: 12.13, colW: [2.13, 2.6, 2.1, 2.9, 2.4], fs: 18, rowH: [0.55, 0.7, 0.7, 0.7], align: ['left', 'right', 'right', 'right', 'right'] },
    );
  }
  D.txt(s, ['All values in Nm. Arm stretched, hand at 80 cm. “Start quickly”: the shoulder lifts the whole arm with 450° per second squared (our assumption). The maker warns that the published maximum cannot be used in full.'], { x: 0.6, y: 4.25, w: 12.1, h: 0.8, fontSize: 16.5 });
  key(s, ['**The arm stops with a torque error? Try in this order:**', 'a lower acceleration, a more folded arm, a lighter gripper, and only then a larger arm.'], 0.6, 5.2, 12.13, 1.1, 18);
  src(s, 'Own calculation with the model of the UR5e. Maximum: ' + D.cite('ur_torques'), 0.6, 6.5, 12);

  s = D.deep(
    'B2.G3',
    'Text left',
    'A long bar is harder to turn than a cube',
    [
      'The mass says how hard a thing is to push. The **moment of inertia** says how hard it is to turn. It grows with the square of the size.',
      'A steel cube of 5 kg and a bar of 5 kg, 1 m long, weigh the same. The bar needs **67 times** the torque for the same turn.',
      'So a controller asks for three things: mass, centre of mass, and inertia. With wrong values the arm shakes, or reports a contact that does not exist.',
    ],
    `INERTIA AND THE LOAD DATA
Bar: m l²/12 = 5 × 1² / 12 = 0.417 kg m², turned about its middle, across its length. Cube of steel: 5 kg, edge 8.6 cm, m a²/6 = 0.0062 kg m². Ratio 67.

WHY THE CONTROLLER WANTS THE VALUES: it calculates how much torque the movement needs. What is left over is taken as a contact. With a wrong load, the leftover is large, and a cobot stops for no visible reason. If the load is too small in the settings, an arm that is guided by hand sinks slowly.

THE CHART: payload divided by the arm's own weight, from the data sheets. UR5e 5/20.7, SCARA 6/30, KUKA 210/1111, Franka 3/18.3. About one fifth in all cases, although the arms could hardly be more different.`,
  );
  bar(s, ['UR5e', 'FANUC SR-6iA', 'KUKA KR 210', 'Franka Research 3'], [['Payload divided by own weight', [0.24, 0.2, 0.19, 0.16], 's']], 5.7, 1.35, 7.03, 3.3, {
    title: 'Payload divided by the own weight of the arm',
    cf: 15,
    df: 16,
    fmt: '0.00',
    hi: 0.3,
    alt: 'Bar chart: payload divided by own weight is 0.24 for the UR5e, 0.20 for the FANUC SR-6iA, 0.19 for the KUKA KR 210 and 0.16 for the Franka arm',
  });
  formula(s, P + 'eq_inertia', ['m: mass, l: length of the bar, a: edge of the cube. Turned about the middle'], 5.7, 4.8, 7.03, 1.4, { fs: 20, split: 4.2, size: 15 });
  src(s, 'Data sheets: ' + H.cites('ur5e_data', 'robodk_kr210', 'fanuc_sr6ia', 'fr3_datasheet'), 5.7, 6.4, 7);

  // ---------------------------------------------------------------- G4
  s = D.deep(
    'B2.G4',
    'Text left',
    'The test: thirty visits to the same point',
    [
      'The standard ISO 9283 describes how makers measure their arms. The idea in short:',
      'Choose five points inside a cube in the workspace. Let the arm visit them **30 times** and measure where the hand stops.',
      '**Accuracy:** from the point that was asked for to the mean of the stops.',
      '**Repeatability:** the radius of the cloud around this mean.',
      'The picture is a simulation of one point. The two numbers differ by a factor of 17.',
    ],
    `THE TEST
In December 2026 we use the edition of 1998. The standard is not free, so this is our short description of the position part. It also defines tests for paths, for speed, for overshoot and for the time to settle. If you need a measurement that a customer accepts, buy the standard.

THE SIMULATION: a UR5e whose joint zeros are wrong by up to 0.03 degrees (constant), and whose joints scatter by 0.0005 to 0.001 degrees at each visit. Accuracy 0.48 mm, repeatability 0.029 mm.

WHAT YOU CAN SEE: the constant errors move the whole cloud. They do not make it larger. This is why a taught point works so well: the same constant error was there when the point was stored.

A MEASURED ARM (Slamani and others, 2012, ABB IRB 1600): repeatability better than 0.037 mm, accuracy along straight lines better than 0.65 mm.

ACCURACY CAN BE IMPROVED: measure many points and correct the model of the arm. This is calibration, A2.G4.`,
  );
  await fig(s, A + P + 'G4_cloud.png', 'Left: from the point that was asked for to the cloud of stops it is 0.48 millimetres, the accuracy. Right: the 30 stops enlarged, inside a circle of 0.029 millimetres, the repeatability');
  src(s, 'Own simulation. The test: ' + D.cite('iso9283-1998') + '. A measured arm: ' + D.cite('slamani2012'), 5.7, 6.0, 7);

  s = D.deep(
    'B2.G4',
    'Text left',
    'The two numbers as formulas',
    [
      'Measure n stops and take their mean, the **p** with a bar.',
      '**Accuracy AP:** distance from the mean to the commanded point (index c).',
      '**Repeatability RP:** take the distance of every stop to the mean. Add three standard deviations to the average of these distances.',
      'So RP is no “plus or minus” along one axis. It is the radius of a ball that contains nearly all stops.',
    ],
    `FORMULAS
l_i: distance of stop i from the mean. l-bar: average of these distances. S_l: their standard deviation (with n − 1).

OUR SIMULATION: l-bar = 0.0124 mm, S_l = 0.0055 mm, RP = 0.0124 + 3 × 0.0055 = 0.029 mm.

WHAT THE DATA SHEET DOES NOT SAY: at which place, with which load, at which speed, and after how long a warm-up it was measured. The value is for the best conditions that the maker chose. A cold arm can move away by more than its repeatability during the first hour.

"±0.03 mm" on a data sheet usually means this RP, although the sign ± suggests something else.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, P + 'eq_ap', 5.95, 1.35, { fs: 28, w: 6.5, h: 1.35 });
  D.card(s, 5.7, 2.85, 7.03, 1.35);
  D.eq(s, P + 'eq_rp', 5.95, 2.85, { fs: 25, w: 6.5, h: 1.35 });
  big(s, 5.7, 4.4, 3.43, '0.48 mm', 'AP, one point of our simulation', X.A, 1.35);
  big(s, 9.3, 4.4, 3.43, '0.029 mm', 'RP = 0.0124 + 3 · 0.0055 mm', X.T, 1.35);
  src(s, 'Definitions: ' + D.cite('iso9283-1998') + '. Numbers: own simulation', 5.7, 6.0, 7);

  s = D.deep(
    'B2.G4',
    'Text left',
    'Where is the tip of the tool?',
    [
      'Touch one fixed tip with the tool from several directions, and store each pose. The tip **c** never moves, so all poses give the same equation.',
      'Subtract two of them: **c** disappears, and only the tool point **t** is unknown.',
      '**Tilt far.** With small tilts the left side is almost zero, and small errors of the touches become large.',
      '**Touch often.** Errors of single touches average out.',
    ],
    `TOOL POINT CALIBRATION
R_i, p_i: direction and position of the flange at touch i, known from the joint angles. t: tool point in the frame of the flange. c: the fixed tip in the base frame.

Every pair of touches gives three equations. Three or more touches with different directions are solved with least squares (A2.G4).

THE TABLE: simulation with a random touch error of 0.2 mm in each axis, median error of the tool point in 2,000 simulated calibrations (half of them are better, half are worse). Four touches with 15 degrees of tilt: 0.98 mm. With 45 degrees: 0.35 mm. So the tilt helps more than the number. Single calibrations can be much worse: with 15 degrees and three touches, one in twenty is wrong by more than 6.8 mm. With 45 degrees and eight touches this limit is 0.4 mm.

WHY IT MATTERS: with a wrong tool point, a pure rotation of the hand moves the tip. An error of 1 mm at a right angle to the axis and a turn of 90 degrees give 1.4 mm. An error along the axis does not matter in this turn.

The same trick finds a camera on the hand: hand-eye calibration, A2.G3.

SAFETY: a person stands beside the arm in this work. So use the mode "by hand, slow" and the switch with three positions (B2.6), and keep the fingers away from the tip. Before anybody changes or repairs the tool: arm down on a support, power disconnected, checked (A5.7). An emergency stop is not enough.`,
  );
  await D.fit(s, A + P + 'G4_touch.jpg', 5.7, 1.35, 7.03, 2.75, 'An arm touches a fixed tip on the table with its tool from four directions');
  D.card(s, 5.7, 4.2, 7.03, 0.75);
  D.eq(s, P + 'eq_tcp', 5.9, 4.2, { fs: 16, w: 6.6, h: 0.75 });
  D.table(
    s,
    [
      ['Median error', '3 touches', '4 touches', '8 touches'],
      ['Tilt 15°', '1.48 mm', '0.98 mm', '0.57 mm'],
      ['Tilt 45°', '0.53 mm', '**0.35 mm**', '**0.21 mm**'],
    ],
    { x: 5.7, y: 5.08, w: 7.03, colW: [2.65, 1.46, 1.46, 1.46], fs: 14.5, rowH: [0.4, 0.42, 0.42], align: ['left', 'right', 'right', 'right'] },
  );
  src(s, 'Own simulation, 2,000 calibrations each. Every touch is wrong by about 0.2 mm in each direction', 5.7, 6.5, 7);

  // ---------------------------------------------------------------- G5
  s = D.deep(
    'B2.G5',
    'Text left',
    'From 78 pairs to about five',
    [
      'A collision checker throws pairs away in three steps, the cheapest step first.',
      '**Not needed.** Neighbours always touch. Table and wall never move.',
      '**Rough step** (broad phase): boxes with sides parallel to the axes. Two boxes are apart if they are apart along x, y **or** z. That needs six comparisons.',
      '**Exact step** (narrow phase): the real shapes.',
      'Graphics cards do the same test for thousands of arm positions at once.',
    ],
    `THREE STEPS
Our scene has 13 shapes: 10 of the arm (8 capsules, 1 cylinder, 1 box around the open gripper) and 3 boxes of the world. 13 × 12 / 2 = 78 pairs.

The numbers in the chart are averages over 3000 random arm positions. After the rough step 5.0 pairs are left on average (median 4, largest number 22). In 39% of the random positions something touches.

WITH MANY OBJECTS even the list of pairs is too long. Then the boxes are sorted along one axis, or stored in a tree (bounding volume hierarchy), and most pairs are never looked at. A detailed surface with 187,000 triangles needs such a tree in any case.

FCL, the library in MoveIt, offers these methods. The article of Pan, Chitta and Manocha describes them.

TIME: less than 0.01 ms for one complete test of our simple model on our computer.`,
  );
  bar(s, ['All pairs', 'Pairs that can touch', 'Left after the rough step'], [['Pairs of shapes', [78, 54, 5], 't']], 5.7, 1.35, 7.03, 3.9, {
    title: 'Pairs of shapes for one arm position (13 shapes)',
    cf: 15,
    df: 18,
    fmt: 'General',
    hi: 92,
    alt: 'Bar chart: 78 pairs in total, 54 can touch, 5 are left on average after the rough step',
  });
  key(s, 'Only about one pair in eleven needs the exact and expensive test.', 5.7, 5.4, 7.03, 0.85, 17);
  src(s, 'Own calculation, average over 3000 random arm positions. Method: ' + D.cite('pan2012'), 5.7, 6.45, 7);

  s = D.deep(
    'B2.G5',
    'Text left',
    'Capsules: a distance in one line',
    [
      'A link of an arm looks much like a **capsule**: a line with a thickness. All points nearer than the radius r to a line belong to it.',
      'The distance between two capsules is the distance between two lines, minus both radii.',
      'A negative d means contact. A positive d is even more useful: it says how much room is left.',
      'For other convex shapes there is the GJK method. It finds the smallest distance in a few steps.',
    ],
    `DISTANCES
a(s) and b(u): points on the two centre lines, s and u run from 0 to 1. r_a, r_b: radii. The shortest distance between two line segments has a closed formula with a few special cases.

CAPSULES OF THIS ARM (model from the MuJoCo Menagerie): eight capsules with diameters from 76 mm (forearm) to 120 mm (shoulder). The last piece of the wrist is a cylinder, and the gripper is one box.

GJK: Gilbert, Johnson and Keerthi, 1988. It works with the difference of two convex shapes: if this difference contains the origin, the shapes touch. The method needs only one operation, "the farthest point of the shape in a given direction". Therefore it works for boxes, cylinders and convex hulls in the same way.

PADDING IS EASY FOR CAPSULES: add 1 cm to the radius.

WHY DISTANCES ARE BETTER THAN YES OR NO: an optimising planner needs to know in which direction the room grows (B2.G7), and a safety function can slow down when the distance becomes small.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.1);
  {
    const cp = (x1, y1, x2, y2, r, col) => {
      D.line(s, x1, y1, x2, y2, { w: r * 144, color: col });
      s.addShape(S.ellipse, { x: x1 - r, y: y1 - r, w: 2 * r, h: 2 * r, fill: { color: col }, line: { type: 'none' }, objectName: 'Capsule end' });
      s.addShape(S.ellipse, { x: x2 - r, y: y2 - r, w: 2 * r, h: 2 * r, fill: { color: col }, line: { type: 'none' }, objectName: 'Capsule end' });
    };
    cp(6.6, 3.8, 8.7, 2.7, 0.3, 'A9C9CC');
    cp(10.3, 1.95, 11.4, 3.8, 0.24, 'C6C0E6');
    D.line(s, 6.6, 3.8, 8.7, 2.7, { w: 2.5, color: X.S });
    D.line(s, 10.3, 1.95, 11.4, 3.8, { w: 2.5, color: X.T });
    // shortest connection from the end (8.7, 2.7) of a to the line b
    const bx = 1.1,
      by = 1.85,
      q = ((8.7 - 10.3) * bx + (2.7 - 1.95) * by) / (bx * bx + by * by),
      qx = 10.3 + Math.max(0, q) * bx,
      qy = 1.95 + Math.max(0, q) * by;
    D.line(s, 8.7, 2.7, qx, qy, { w: 2.5, color: X.A });
    D.dot(s, 8.63, 2.63, 0.14, X.INK, '');
    D.dot(s, qx - 0.07, qy - 0.07, 0.14, X.INK, '');
    D.txt(s, 'shortest line', { x: 8.35, y: 1.95, w: 1.5, h: 0.3, fontSize: 14, bold: true, color: X.A, valign: 'middle' });
    D.txt(s, 'line a(s)', { x: 6.1, y: 2.55, w: 1.75, h: 0.35, fontSize: 14, bold: true, color: X.S, valign: 'middle' });
    D.txt(s, 'line b(u)', { x: 9.0, y: 3.75, w: 1.9, h: 0.35, fontSize: 14, bold: true, color: X.T, valign: 'middle' });
  }
  formula(s, P + 'eq_capsule', ['a(s), b(u): points on the two lines', 'r with a and b: the two radii'], 5.7, 4.6, 7.03, 1.45, { fs: 17, split: 4.0, size: 14.5 });
  src(s, 'GJK method: ' + D.cite('gilbert1988'), 5.7, 6.25, 7);

  s = D.deep(
    'B2.G5',
    'Text left',
    'What happens between two tests?',
    [
      'A planner tests single positions. If the step is too large, a thin post fits between two of them.',
      'If one joint turns by 0.05 radian, the outermost point of this arm moves up to 5.8 cm. If all six joints turn, their parts add up.',
      'We tested 3,000 short moves. In 363 of them the arm touched something. With steps of 0.1 radian (about 6°) the test missed 10 of these contacts, with 0.02 radian still 3.',
      'Two cures: smaller steps, or a padding that is larger than what can slip through. A list of single tests is never a proof.',
    ],
    `STEP SIZE
Δx ≤ Σ r_i Δq_i: r_i is the largest distance of a point of the arm from the axis of joint i, Δq_i the step of this joint in radian. The reach of 0.85 m in the data sheet is not this distance: it ends at the wrist. With the gripper, the outermost corner of this arm is up to 1.15 m away from the axis of the base. ONE joint: 1.15 m × 0.05 = 5.8 cm. ALL SIX joints by 0.05 radian each, start position of our example: we tried all directions of turning, and the finger tips move by up to 8.7 cm. In the worst position it is more. The sum of the formula is an upper limit for all positions. A planner that limits the step of every single joint must calculate with the sum.

MISSED CONTACTS of 363: step 0.4 radian (22.9°): 86. 0.2 (11.5°): 32. 0.1 (5.7°): 10. 0.05 (2.9°): 4. 0.02 (1.1°): 3. The number 363 comes from a test with steps of 0.004 radian (0.23°). Even this test can miss a very light contact.

PADDING HELPS: with 1 cm of padding, none of 100 finished paths touched, although the search tested in steps of 0.05 radian. Without padding, ${N.padding[0].touch} of 100 touched the shelf board, by up to ${Math.round(-N.padding[0].smallest_distance_mm)} mm. But 1 cm is less than the 5.8 cm that the arm can move between two tests. So "none of 100" is an observation and no proof.

ROUND THE NUMBER OF STEPS UP, never down: a move of 0.099 radian with steps of 0.05 needs two steps. An early version of our own program cut the number off to one, and missed contacts.

THE STRICT WAY is a continuous test: it calculates the volume that a link sweeps between two positions, or uses the distance: if the arm is 3 cm away from everything and every point moves LESS than 3 cm, the step is safe without another test. If an obstacle moves, too, add its way. MoveIt offers continuous checking with the library Bullet.`,
  );
  await D.fit(s, A + P + 'G5_step.png', 5.7, 1.35, 7.03, 2.6, 'An arm link turns past a pin. With steps of 20 degrees no tested position touches the pin, with steps of 5 degrees one does');
  bar(s, ['0.4', '0.2', '0.1', '0.05', '0.02'], [['Missed contacts, of 363', [86, 32, 10, 4, 3], 'a']], 5.7, 4.0, 4.0, 2.4, { dir: 'col', title: 'Missed, of 363. Step in radian', cf: 12, df: 13, gap: 40, hi: 105, alt: 'Column chart: 86 of 363 contacts are missed with a step of 0.4 radian, 32 with 0.2, 10 with 0.1, 4 with 0.05 and 3 with 0.02' });
  D.card(s, 9.8, 4.1, 2.93, 2.25);
  D.eq(s, P + 'eq_step', 9.9, 4.15, { fs: 12, w: 2.73, h: 0.8 });
  D.txt(s, ['One joint: 1.15 m · 0.05 = **5.8 cm**', 'r: largest lever of joint i', 'Δq: its step in radian', 'Δx: way of any point'], { x: 9.95, y: 4.95, w: 2.7, h: 1.35, fontSize: 14, paraSpaceAfter: 3 });
  src(s, 'Own simulation: UR5e at the wall', 5.7, 6.5, 7);

  // ---------------------------------------------------------------- G6
  s = D.deep(
    'B2.G6',
    'Title only',
    'One goal of the hand, eight goals for the joints',
    null,
    `EIGHT ANSWERS
The goal pose of our example at the wall has eight sets of joint angles (A2.3): two shoulders, two elbows, two wrists. The table lists them grouped. "Length" is the length of the path in the space of the joints, in radian: for every small step of the path the root of the sum of the squared joint changes, then all steps added. For planned paths it is the median of 20 runs.

ROW 1: the same family as the start. The direct way hits the wall (1.56 rad), the planned way has 3.3 rad.
ROW 2: three answers can be reached directly, without any plan! But the arm turns its base by 91 degrees the other way round (instead of 63), and arrives with the shoulder on the other side. The path is longer than the planned one.
ROW 3: two more answers need a plan and are longer still.
ROW 4: two answers touch the scene.

HOW WE COUNTED: every answer was made exact in the model of the planner. Every finished path was tested once more in steps of 0.002 radian. Without padding ${N.goal_answers[2].touch} of the 20 paths of row 1 touched between two tests, and ${N.goal_answers[0].touch} and ${N.goal_answers[1].touch} of row 3. They do not count in the medians.

LESSONS
1 Do not take the first answer of the inverse kinematics. Test all, throw away those that touch, and give the rest to the planner. RRT-Connect can start one goal tree with several roots.
2 A free direct way is not always the best way. Compare lengths, or better: times.
3 Stay in the same family if you can. A change of the elbow leads through a singularity or needs a large detour.`,
  );
  D.table(
    s,
    [
      ['Joint angles for the same pose', 'Direct way', 'With a planner', 'Length of the path'],
      ['**1 answer:** the same family as the start', 'hits the wall', 'free', '**3.3 rad**'],
      ['**3 answers:** the base turns to the other side', '**free**', 'not needed', '4.2 to 5.2 rad'],
      ['**2 answers:** the wrist is turned over', 'hits the wall', 'free', '5.8 rad'],
      ['**2 answers**', 'the goal touches the scene', 'impossible', '–'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.4, 2.6, 2.0, 2.13], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7, 0.7] },
  );
  D.txt(s, 'Length: all small steps of the path added up. One step is the root of the sum of the squared joint changes. For planned paths: median of 20 runs, without those that touched in a finer test.', { x: 0.6, y: 4.85, w: 12.1, h: 0.62, fontSize: 16 });
  key(s, 'Give the planner **all** free answers, not only the first one. Prefer the family of the start.', 0.6, 5.6, 12.13, 0.8, 18);
  src(s, 'Own calculation for the UR5e at the wall', 0.6, 6.6, 7);

  s = D.deep(
    'B2.G6',
    'Text left',
    'The nearer to the base, the more a line costs',
    [
      'A straight move past the base makes one joint turn very fast in the middle. The chart shows the fastest joint for both kinds of movement, with the same smooth start and stop.',
      'At 15 cm from the base, 1 m in 5 s would need 196° per second. The limit is 180. The line is still possible, but the hand must slow down near the base.',
      'Let both moves go as fast as the limits allow: the joint move was the faster one each time, by 17 to 30%.',
    ],
    `SPEED ON A LINE
Way: 1 m, past the base of the UR5e, 5 s, same smooth profile for both. Limits for the last column: 180 degrees per second for each joint (data sheet), 450 degrees per second squared (assumption).

THE TABLE, all distances: 0.15 m: 196 and 55 degrees per second, fastest times 1.74 and 1.21 s. 0.20 m: 122 and 51, 1.50 and 1.16 s. 0.30 m: 75 and 44, 1.28 and 1.06 s. 0.45 m: 49 and 36, 1.17 and 0.93 s.

WHY: the joint speeds are the inverse of the Jacobian times the speed of the hand (A2.3). Near the axis of the base, the same sideways speed needs a larger turn of the base: roughly speed divided by distance.

IS A LINE AT 15 cm IMPOSSIBLE? No. The 196 degrees per second belong to this smooth movement of 5 seconds, which is fastest exactly where the hand is nearest to the base. A movement that slows down there and is fast elsewhere keeps the limit, even in 1.74 s (last column).

WHERE IS THE LINE REALLY IMPOSSIBLE? Nearer than about 13 cm, with the hand pointing down. The wrist of this arm stands 13.3 cm beside the plane of upper arm and forearm, so the hand cannot come closer to the axis. That is a question of reach, not of speed.

WHAT TO DO if the line is necessary: move the work away from the base, turn the hand freely about its own axis if the tool allows it, or lower the speed for the middle part.`,
  );
  {
    const L = N.line_or_joint.chart;
    lines(s, L.t, [['Straight move', L.line, 'a'], ['Joint move', L.joint, 's']], 5.7, 1.35, 7.03, 3.2, {
      title: 'Fastest joint, 20 cm from the base (° per second)',
      xt: 'Time (s)',
      xu: 1,
      xf: '0',
      lo: 0,
      hi: 150,
      unit: 50,
      alt: 'Line chart: on the straight line the fastest joint reaches 122 degrees per second in the middle, with the joint move 51',
    });
  }
  D.table(
    s,
    [
      ['Distance', 'Straight', 'Joint move', 'Shortest time'],
      ['15 cm', '[[a|196°/s]]', '55°/s', '1.74 / 1.21 s'],
      ['20 cm', '122°/s', '51°/s', '1.50 / 1.16 s'],
      ['45 cm', '49°/s', '36°/s', '1.17 / 0.93 s'],
    ],
    { x: 5.7, y: 4.62, w: 7.03, colW: [1.6, 1.65, 1.75, 2.03], fs: 14.5, rowH: [0.42, 0.42, 0.42, 0.42], align: ['left', 'right', 'right', 'right'] },
  );
  src(s, 'Own calculation, UR5e, 1 m in 5 s. Shortest time (straight / joint move) with 180° per second, 450° per second squared', 5.7, 6.45, 7);

  s = D.deep(
    'B2.G6',
    'Text left',
    'Carry a cup: a rule for the whole way',
    [
      'A full cup must stay upright during the whole movement. This is a **constraint**.',
      'A random position of the joints is practically never upright. So the planner moves each random point to an upright position nearby, if it can: **projection**.',
      'Constraints are often given as ranges for the six numbers of the hand.',
    ],
    `CONSTRAINTS
The range table is the idea of a "task space region": for each of the six numbers of the hand (relative to a frame of the task) a lower and an upper limit (Berenson, Srinivasa and Kuffner, 2011).

CUP OF TEA: place free, turn about the vertical free, and the axis of the cup at most 5 degrees away from the vertical. This is a cone. It is not the same as "each of the two horizontal axes between −5 and 5 degrees": if both are at 5 degrees, the cup is tilted by 7.1 degrees. With ranges for single angles, choose them smaller (3.5 degrees each).
DOOR HANDLE: in the frame of the hinge everything is fixed, only the angle of the door is free: from 0 to 90 degrees.
GRIP A BOTTLE: height between 5 and 12 cm, turn about the bottle axis free, everything else fixed. This is a set of goals, not a rule for the whole way.

PROJECTION: one step of numerical inverse kinematics after the other, until the limits hold (A2.G5). The method ends at an allowed position nearby, not always at the nearest one, and sometimes at none. Then the planner takes the next random point. Between two points of the path the rule has to be tested again.

IN MOVEIT 2 such rules are called path constraints. Planning takes longer with them. If the rule is a straight line, use the straight move instead.

PLANNING IN THE JOINTS OR IN THE HAND? Joints: every point is a real arm position, limits are simple, contacts are tested directly. Hand: lines and constraints are simple, but every point needs inverse kinematics, and the answer can jump from one family to another.`,
  );
  D.table(
    s,
    [
      ['Task', 'Fixed', 'Free'],
      ['**Carry a cup**', 'tilt: at most 5°', 'place, turn about the vertical'],
      ['**Open a door**', 'all but one number', 'the angle of the door'],
      ['**Grip a bottle**', 'distance and tilt', 'turn around it, height from 5 to 12 cm'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.1, 2.45, 2.48], fs: 16, rowH: [0.46, 0.8, 0.8, 0.95] },
  );
  key(s, ['**Plan in the joints** for a free way past obstacles.', '**Plan for the hand** if its path is a part of the job.'], 5.7, 4.75, 7.03, 1.25, 17);
  src(s, D.cite('berenson2011') + ' (“task space regions”)', 5.7, 6.2, 7);

  // ---------------------------------------------------------------- G7
  s = D.deep(
    'B2.G7',
    'Text left',
    'RRT-Connect as a program',
    [
      '**nearest** compares the random point with all points of the tree. It is a search for the nearest neighbour, as in machine learning.',
      '**step** goes a short way towards the point and tests it for contacts.',
      '**swap** changes the roles of the trees after every round. The answer still runs from start to goal: the program remembers which tree began where.',
      'The method is **probabilistically complete**: if a way with some room exists, the chance to find it goes to 1 with the time. It gives no proof if there is none.',
    ],
    `THE ALGORITHM
One growth step is 0.35 rad long in our program. Every growth step is tested in steps of at most 0.05 rad.

THE LAST TWO LINES OF THE LOOP hide two mistakes that are easy to make. (1) The trees have met only if the last step was FREE and reached a. A blocked last step must not count. (2) After an odd number of swaps, A is the tree of the goal. So take the way from the start to the meeting point, then the other way backwards to the goal, and do not count the meeting point twice.

IN OUR 100 RUNS the medians are: ${N.growth_steps[0]} growth steps, ${N.checks[0]} contact tests, about ${Math.round(N.ms_here[0])} ms.

WHY IT EXPLORES: a point at the edge of the tree is the nearest one for a large empty region. So it is chosen often, and the tree grows into the empty region. This is called Voronoi bias.

WHY TWO TREES: near the goal the space is often narrow (the hand is between things). A tree that starts there finds its way out more easily than another tree finds its way in.

NOT THE SHORTEST PATH: RRT and RRT-Connect do not converge to the best path. RRT* does, by reconnecting points when a shorter way appears (Karaman and Frazzoli, 2011). It needs more time. Lecture C5 compares these methods.`,
  );
  D.code(
    s,
    `A, B = Tree(start), Tree(goal)
repeat until time is over:
    r = random_position()
    a = step(A, nearest(A, r), r)     # one step
    if a is free:
        A.add(a)
        do:                           # B runs to a
            b = step(B, nearest(B, a), a)
            if b is free: B.add(b)
        while b is free and b != a
        if b is free and b == a:      # they met
            return path from start over a to goal
    swap(A, B)
return "nothing found"`,
    5.7, 1.35, 7.03, 4.3, 15,
  );
  src(s, D.cite('kuffner2000') + '. Shortest paths (RRT*): ' + D.cite('karaman2011') + ' (lecture C5)', 5.7, 5.85, 7);

  s = D.deep(
    'B2.G7',
    'Text left',
    'One hundred runs show a spread, not a number',
    [
      'The same question, 100 times. Most movements take between 1.7 and 2.4 seconds, but one needs more than 2.7.',
      'So never judge a planner by one run. Report the **median** (half of the runs are faster, half are slower) and the spread.',
      '**A simple cure:** plan k times and keep the fastest. Searching, cutting and rounding the corners take about 45 ms per plan here, so ten plans take half a second. Adding the times comes on top.',
      'With ten plans, the chance that **all** are slower than the median is 0.5¹⁰, about 1 in 1000.',
    ],
    `STATISTICS
Finished movements: smallest ${N.seconds_final_min_max[0].toFixed(2)} s, median ${N.seconds_raw_short_rounded[2]} s, largest ${N.seconds_final_min_max[1].toFixed(2)} s.

MORE NUMBERS OF THE 100 RUNS, median (smallest to largest)
Contact tests of the search: ${N.checks[0]} (${N.checks[1]} to ${N.checks[2]}). For cutting and rounding the corners, in finer steps: about ${Math.round(N.checks_shorten[0] / 100) * 100} more.
Time of the search: about ${Math.round(N.ms_here[0])} ms (${Math.round(N.ms_here[1])} to ${Math.round(N.ms_here[2])}) on our computer, one core, Python with a compiled contact test. With cutting and rounding: about 45 ms. Adding the times comes on top: 7 ms per path in compiled code, 0.9 s in plain Python.
Length of the first path: ${N.length_raw[0].toFixed(1)} rad (${N.length_raw[1].toFixed(1)} to ${N.length_raw[2].toFixed(1)}). After cutting corners: ${N.length_short[0].toFixed(1)} rad (${N.length_short[1].toFixed(1)} to ${N.length_short[2].toFixed(1)}). The direct way through the wall would have ${N.length_direct.toFixed(1)} rad.

THE LONG TAIL to the right is typical for random planners: some runs begin with a detour, and cutting corners cannot repair every detour.

QUESTION: "How many plans do you need to be 99% sure to get one from the best quarter?" 0.75^k ≤ 0.01. With k = 16 it is 0.01002, just too large. So k = 17.`,
  );
  const bins = Array.from({ length: 13 }, (_, i) => 15 + i), // tenths of a second
    runsIn = bins.map((b) => N.final_seconds_of_all_runs.filter((v) => Math.floor(v * 10 + 1e-9) === b).length);
  if (runsIn.reduce((a, b) => a + b, 0) !== 100) throw new Error('histogram of the 100 runs: the bins do not hold all runs');
  bar(s, bins.map((b) => (b / 10).toFixed(1)), [['Number of runs', runsIn, 't']], 5.7, 1.35, 7.03, 4.1, {
    dir: 'col',
    gap: 12,
    title: 'Number of runs, by the time of the finished movement',
    xt: 'Seconds (1.5 means from 1.5 to 1.6)',
    cf: 13,
    df: 13,
    hi: 25,
    alt: 'Histogram of 100 runs: 85 movements take 1.7 to 2.4 seconds, the largest group of 20 runs lies between 1.9 and 2.0 seconds, two runs lie above 2.6',
  });
  key(s, 'Ten plans cost half a second, once. The movement may run thousands of times.', 5.7, 5.6, 7.03, 0.8, 17);
  src(s, 'Own simulation: UR5e at the wall, 100 different random numbers', 5.7, 6.55, 7);

  s = D.deep(
    'B2.G7',
    'Text left',
    'The fastest movement along a fixed path',
    [
      'A path says where, a trajectory also says when. Write the path as **q**(s), with s from 0 to 1. Then only one function is unknown: s(t).',
      'At every place, the limits of all joints give a largest speed. Two passes find the fastest motion: forward as fast as possible, backward so that the arm can still brake.',
      'The chart shows the result. Almost all the time, one of the joints is at a limit of speed or acceleration. So on this path there is hardly any time left to save.',
    ],
    `TIME ALONG A PATH
q'(s): direction of the path in the space of the joints. q''(s): its bend. In a sharp corner q'' is infinite, so the arm would have to stop there: this is why the corners are rounded.

Limits: |q̇_i| ≤ 180 degrees per second (data sheet), |q̈_i| ≤ 450 degrees per second squared (our assumption).

This is the idea behind the method TOTG in MoveIt 2 (Kunz and Stilman, 2012) and behind TOPP-RA. With torque limits instead of acceleration limits the same method works, the formulas are longer.

THE JERK is not limited here: the acceleration jumps. A real arm shakes a little. MoveIt can smooth the result in one more step after TOTG (Ruckig).

ANOTHER WAY is to improve path and time together with optimisation: CHOMP, STOMP, TrajOpt, and cuRobo on a graphics card. They need a first guess and can get stuck behind a large obstacle. Lecture C5 explains them (C5.5).

THE CHART belongs to the run in the middle of our list: ${N.time_run.seconds} s. During ${(100 * N.time_run.share_at_limit).toFixed(1)} percent of this time, one joint uses more than 95% of a limit. We calculated with 5,000 places along the path. Between two places the acceleration along the path stays the same, and the limits are kept at both ends. Then we tested seven more places in every piece and made the whole movement slower by the largest ratio that we found: at most ${(100 * (N.slowed_down_by[2] - 1)).toFixed(1)}%. A calculation that looks only at the places themselves can give a time that is too short. So test the result, also between the points.\n\nA CORNER THAT CANNOT BE ROUNDED stays, and the arm stops there. This happened in ${N.runs_with_a_stop_at_a_corner} of the 100 runs.`,
  );
  {
    const B = N.best_speed,
      nm = ['Base', 'Shoulder', 'Elbow', 'Wrist 1'],
      cl = ['g', 'a', 't', 's'];
    lines(s, B.t, nm.map((q, i) => [q, B.q[i], cl[i]]), 5.7, 1.35, 7.03, 3.7, {
      title: 'Speeds of four joints (degrees per second)',
      xt: 'Time (s)',
      xu: 0.5,
      xf: '0.0',
      x1: 2.1,
      lo: -150,
      hi: 150,
      unit: 50,
      alt: 'Line chart: the speeds of base, shoulder, elbow and wrist 1 during one movement of 2.02 seconds; the base reaches the largest speed, about 150 degrees per second',
    });
  }
  formula(s, P + 'eq_path', ['**q**′, **q**″: direction and bend', '[[a|s with dots]]: our speed and acceleration along the path'], 5.7, 5.2, 7.03, 1.15, { fs: 16, split: 4.0, size: 14.5 });
  src(s, 'Own calculation. Method: ' + D.cite('kunz2012'), 5.7, 6.5, 7);

  // ---------------------------------------------------------------- G8
  s = D.deep(
    'B2.G8',
    'Title only',
    'The parts of MoveIt 2 can be exchanged',
    null,
    `PLUGINS
MoveIt 2 loads its parts as plugins from settings files. The program that uses MoveIt does not change when you take another planner.

PLANNING PIPELINE: before the planner run small steps (is the start inside its limits? does it touch something?), after it run others (add times, check the path again). These steps are called request and response adapters.

INVERSE KINEMATICS: the standard plugin KDL works with a numerical method and stops at the first answer. It can fail near joint limits. TRAC-IK and pick_ik are common replacements. For the UR arms a closed formula exists.

TIME: TOTG is recommended by the documentation. Ruckig does not replace it: it is one more step that smooths the result of TOTG, so that the jerk stays below a limit. The default distance between two points of the result is 0.1 s; the controller fills the space between them.

MOVEIT TASK CONSTRUCTOR: describes a job as a chain of stages, for example "connect", "approach", "close hand", "lift". It searches a combination for which ALL stages work, before the arm moves. This solves the problem "the block can be gripped, but then the box cannot be reached".`,
  );
  D.table(
    s,
    [
      ['Part', 'What it does', 'Common choice', 'Change it when'],
      ['**Inverse kinematics**', 'From the pose of the hand to joint angles', 'KDL (numerical)', 'It fails near limits, or you want all answers'],
      ['**Collision checker**', 'Does the arm touch anything?', 'FCL', 'You need a test between two positions: Bullet'],
      ['**Planner**', 'Searches a path', 'OMPL with RRT-Connect', 'Next slide'],
      ['**Time**', 'Adds a time to every point', 'TOTG', 'Jerk must be limited: add Ruckig after TOTG'],
      ['**Task Constructor**', 'Plans a chain of steps as a whole', 'extra package', 'Grip and place depend on each other'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 3.5, 2.6, 3.43], fs: 16, rowH: [0.45, 0.74, 0.74, 0.62, 0.62, 0.74] },
  );
  key(s, 'Your program asks MoveIt. Which parts answer is written in settings files.', 0.6, 5.6, 12.13, 0.75, 18);
  src(s, 'MoveIt documentation (kinematics, planning scene monitor, Bullet, motion planning, trajectory processing, Task Constructor)', 0.6, 6.55, 12);

  s = D.deep(
    'B2.G8',
    'Title only',
    'Planners of MoveIt 2 by their method',
    null,
    `PLANNERS
OMPL: a library with many sampling planners. RRT-Connect is a good first choice. PRM keeps its map and is useful if the world stays the same. RRT* improves its path as long as you let it run.

PILZ: PTP, LIN and CIRC, the three classic movements of industrial robots. The shape is fixed, and the result is always the same.

OPTIMISATION: CHOMP uses the direction in which the distance to obstacles grows. STOMP tries random variations and needs no derivatives. Both start from a simple guess.

SERVO: no planner. It turns speed commands into joint speeds and slows down near singularities and obstacles.

GRAPHICS CARD: cuRobo by NVIDIA calculates many candidate movements at the same time and offers a connection to MoveIt 2.

Lecture C5 explains why these families behave so differently.`,
  );
  D.table(
    s,
    [
      ['Family', 'Members', 'What you get', 'What it cannot do'],
      ['**Random search**', 'OMPL: RRT-Connect, PRM, RRT*', 'A way around obstacles', 'The same path twice, or “impossible”'],
      ['**Fixed shapes**', 'Pilz: PTP, LIN, CIRC', 'The same path every time', 'Look for a way around'],
      ['**Improve a guess**', 'CHOMP, STOMP', 'Smooth paths with a distance', 'Escape from behind a large obstacle'],
      ['**Follow commands**', 'MoveIt Servo', 'New joint speeds, many per second', 'Look ahead'],
      ['**Many at once**', 'cuRobo, on a graphics card', 'Thousands of candidates in parallel', 'Run without such a card'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 3.4, 3.2, 3.13], fs: 16, rowH: [0.45, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  D.txt(s, 'Test a planner with your arm, your scene and many runs (B2.G7).', { x: 0.6, y: 5.75, w: 12.1, h: 0.6, fontSize: 17 });
  src(s, 'MoveIt documentation (motion planning, Pilz planner, servo); ' + H.cites('sucan2012', 'ratliff2009', 'kalakrishnan2011', 'sundaralingam2023'), 0.6, 6.55, 12);

  s = D.deep(
    'B2.G8',
    'Text left',
    'Plan and move, in Python',
    [
      'The library is called MoveItPy. The steps are the same in every program:',
      '**1** Name the group of joints. The gripper is another group.',
      '**2** Put the objects into the scene.',
      '**3** Give the goal: a pose, and the name of the link that should reach it.',
      '**4** Plan. **Ask whether there is a plan.**',
      '**5** Move. First in simulation, then slowly on the real arm, while all people stay out of its reach.',
    ],
    `MOVEITPY
The names follow the official MoveIt 2 tutorial for Python. The example is shortened: the creation of the messages for the box ("wall") and the goal pose ("above_block") is left out, and we have not run it on a robot. The arm in the tutorial is a Franka arm, therefore "panda_arm" and "panda_link8".

TWO TYPICAL MISTAKES
1 The result of plan() is not checked. If there is no plan, the next line fails, or the arm repeats an old movement.
2 The goal is given for the flange although you thought of the finger tips. The hand stops a gripper length too low.

SPEED: the settings max_velocity_scaling_factor and max_acceleration_scaling_factor. For the first run on a real arm take a small value such as 0.1. These are ordinary settings of a program. They are no safety function: the slow mode of the robot, the stop button and the empty space around the arm protect people (B2.6).`,
  );
  D.code(
    s,
    `robot = MoveItPy(node_name="pick_demo")
arm   = robot.get_planning_component("panda_arm")

# the wall is a part of the world
monitor = robot.get_planning_scene_monitor()
with monitor.read_write() as scene:
    scene.apply_collision_object(wall)
    scene.current_state.update()

arm.set_start_state_to_current_state()
arm.set_goal_state(pose_stamped_msg=above_block,
                   pose_link="panda_link8")

result = arm.plan()
if result:                     # it can fail
    robot.execute(result.trajectory, controllers=[])`,
    5.7, 1.35, 7.03, 4.75, 14.5,
  );
  src(s, 'Shortened from the MoveIt documentation (motion planning Python API)', 5.7, 6.3, 7);

  // ---------------------------------------------------------------- G9
  s = D.deep(
    'B2.G9',
    'Text left',
    'The chance to hit a circle',
    [
      'Let the error in x and the error in y each follow a bell curve with the width σ. The chance that the hand stays inside a circle of radius t has a simple formula.',
      '**Suction cup, t = 8 mm:** σ = 3 mm gives 97%, 5 mm gives 72%, 10 mm gives 27%.',
      '**Turned around:** 99% needs t = 3.04 σ, 99.9% needs 3.72 σ.',
      '**Two fingers** limit only one direction, a strip. For t = 20 mm and σ = 10 mm this gives 95% instead of 86%.',
      'A tilted camera adds an error with a direction. One degree at a height of 31 cm shifts every block by 5 mm.',
    ],
    `TOLERANCE, THE FORMULA
The distance √(x² + y²) of two independent bell curves with the same σ follows the Rayleigh distribution. P = 1 − exp(−t²/(2σ²)). Checked with random numbers: 72.2% for t = 8, σ = 5.

TURNED AROUND: t = σ √(−2 ln(1 − P)). P = 0.99: 3.035 σ, rounded up 3.04. P = 0.999: 3.717 σ, rounded up 3.72. Compare with one dimension: 2.58 σ and 3.29 σ.

A STRIP INSTEAD OF A CIRCLE: two parallel fingers limit only one direction. Then P = erf(t/(σ√2)). For t = 20 mm and σ = 10 mm: 95% instead of 86.

A CONSTANT ERROR is not covered by the formula. 31 cm × tan(1°) = 5.4 mm, always to the same side. Look at the direction of your misses: if they all point the same way, calibrate. If they point everywhere, reduce the noise.

SMALL NUMBERS OF TRIALS: with σ = 5 mm and 72%, six out of six succeed in 14% of all tests. So "6 of 6" proves little.`,
  );
  {
    const r = Array.from({ length: 81 }, (_, i) => +(i * 0.05).toFixed(2));
    lines(s, r, [['Chance to be inside', r.map((v) => f1(100 * (1 - Math.exp((-v * v) / 2)))), 's']], 5.7, 1.35, 7.03, 3.75, {
      title: 'Chance to stay inside the circle (percent)',
      xt: 'Radius of the circle divided by the typical error (t / σ)',
      xu: 1,
      xf: '0',
      lo: 0,
      hi: 100,
      unit: 20,
      alt: 'Line chart: the chance is 39% for a radius of one sigma, 86 for two, 99 for three and almost 100 for four',
    });
  }
  formula(s, P + 'eq_ray', ['P: chance to hold the part', '[[s|t]]: tolerance of the gripper', '[[a|σ]] (say “sigma”): typical error in x and in y'], 5.7, 5.2, 7.03, 1.25, { fs: 23, split: 2.7, size: 14.5 });
  src(s, 'Own calculation, checked with random numbers', 5.7, 6.55, 7);

  s = D.deep(
    'B2.G9',
    'Text left',
    'If the same cause returns, a second attempt helps less',
    [
      'The main slide assumed that attempts are independent. Now let a part c of the failures have a cause that stays: a glass that the camera never sees.',
      'Then the curve no longer goes to 100%. With c = 0.2 it stops at 97, with c = 0.5 at 92.5.',
      'So look at your failures. If the third attempt adds nothing, stop repeating and remove the cause.',
    ],
    `DEPENDENT ATTEMPTS
f: chance that one attempt fails, 0.15. c: share of these failures that will always fail again. k: number of attempts.
P_k = 1 − f (c + (1 − c) f^(k−1)). For k → ∞: 1 − f c.

VALUES for k = 1, 2, 3: c = 0: 85, 97.8, 99.7%. c = 0.2: 85, 95.2, 96.7. c = 0.5: 85, 91.4, 92.3.

THE COST: with at most three INDEPENDENT attempts (c = 0), the average number of attempts per block is 1 + 0.15 + 0.15² = 1.17. So 17% more time for the gripping part. If a part of the failures always returns, the third attempt is needed more often: 1 + f + f (c + (1 − c) f). c = 0.2: 1.20, so 20% more. c = 0.5: 1.24, so 24% more.

CHANGE SOMETHING: another grip, another view of the camera, another light. This makes the attempts more independent, and c becomes smaller.

THE SAME IDEA IN SOFTWARE: a retry after a network error helps, a retry after a wrong password does not.`,
  );
  const again = (c) => [1, 2, 3, 4, 5, 6, 7, 8].map((k) => +(100 * (1 - 0.15 * (c + (1 - c) * 0.15 ** (k - 1)))).toFixed(2));
  lines(s, [1, 2, 3, 4, 5, 6, 7, 8], [['c = 0', again(0), 'k'], ['c = 0.2', again(0.2), 's'], ['c = 0.5', again(0.5), 'a']], 5.7, 1.35, 7.03, 3.9, {
    title: 'Blocks that arrive (percent)',
    xt: 'Largest number of attempts',
    x0: 1,
    x1: 8,
    xu: 1,
    xf: '0',
    lo: 80,
    hi: 100,
    unit: 5,
    alt: 'Line chart: with independent failures the success goes from 85 to almost 100%, with a constant part of 0.2 it stops at 97, with 0.5 at 92.5',
  });
  formula(s, P + 'eq_dep', ['f: chance of a failure, 0.15', 'c: part that always returns', 'k: number of attempts'], 5.7, 5.35, 7.03, 1.1, { fs: 18, split: 3.7, size: 14 });
  src(s, 'Own calculation', 5.7, 6.55, 7);

  s = D.deep(
    'B2.G9',
    'Text left',
    'How many tests support “99%”?',
    [
      'The robot worked 20 times without a failure. Is it 99% reliable? We do not know: a robot with 95% does the same in one of three tests.',
      '**Rule of three:** after n independent tests without a failure, you can say with 95% confidence: the failure rate is below 3/n.',
      'So 99% needs 300 tests without a failure, 99.99% needs 30,000.',
      'A factory gets its 30,000 tests in one day. A laboratory almost never.',
    ],
    `HOW MANY TESTS
Question: which failure rate f would give "no failure in n tests" in only 5% of the cases? (1 − f)^n = 0.05, so f = 1 − 0.05^(1/n) ≈ −ln(0.05)/n = 3.0/n (Hanley and Lippman-Hand, 1983).

EXACT VALUES: 299 tests for 1%, 2995 for 0.1%, 29,956 for 0.01%.

WHAT "95 PERCENT CONFIDENCE" MEANS: if the failure rate were higher than the limit, a series without a failure would happen in fewer than 5 of 100 such series. It does not mean "the rate is below the limit with a chance of 95%". And it holds only if the tests are independent and look like the real work.

20 TESTS: 0.95^20 = 0.36. The rule gives 3/20 = 15% as the upper limit of the failure rate (exactly: 13.9%).

30,000 PARTS at 1358 parts per hour are 22 hours.

WHAT IT MEANS FOR PAPERS: "10 of 10 successful" is compatible with a failure rate of 26%. Always ask for the number of trials.

THE TESTS MUST LOOK LIKE THE REAL WORLD. 300 tests with the same block at the same place show how well the robot repeats this one case. They say little about other blocks, other places and another light. Lecture E3 has more about proofs of safety.`,
  );
  D.table(
    s,
    [
      ['Tests without a failure', 'Failure rate below', 'So it works at least in'],
      ['20', '15%', '85% of the cases'],
      ['300', '1%', '99%'],
      ['3,000', '0.1%', '99.9%'],
      ['30,000', '0.01%', '**99.99%** (factory)'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 2.2, 2.43], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6, 0.6], align: ['right', 'right', 'left'] },
  );
  formula(s, P + 'eq_three', ['[[a|f]]: failure rate', 'n: tests without a failure', '0.05: the risk that we are wrong'], 5.7, 4.6, 7.03, 1.35, { fs: 19, split: 4.0, size: 14.5 });
  src(s, D.cite('hanley1983') + '. With 95% confidence', 5.7, 6.15, 7);

  s = D.deep(
    'B2.G9',
    'Text left',
    'The state machine as a program',
    [
      'One loop, one variable for the state, one “if” for every state. Every way through the program is easy to follow.',
      '**tries** counts the failures. Without it the robot would try for ever. “I see no block” is not the same as “the table is empty”.',
      '**ok** is the check: the block is 45 mm wide, so a width of 40 to 50 mm is right. 0 mm means nothing, 60 mm means a wrong thing.',
      'Every state should also have a **time limit**. If a sensor never answers, the program must not wait for ever.',
    ],
    `THE CODE
Written as pseudo Python. camera, arm, gripper and box stand for the parts of your robot.

pick() contains the steps "move above", "straight down", "close", "straight up". put_back() goes down again and opens the fingers.

THREE CHECKS, the same as in the diagram of the main part: the first look may find nothing although a block is there (glass, bad light): then a person has to look. After the grip, only the right width counts. Above the box, the width is tested once more: if the block has fallen on the way, this counts as a failure, and the robot looks again. With a suction cup, take the vacuum instead of the width.

We ran the logic 100,000 times on a computer with invented failures: 15% failed grips give 99.7% delivered blocks with three attempts, as calculated on the slide about the second attempt.

WHAT IS MISSING HERE, and what a real program needs
- A time limit for each state.
- A log: state, time, sensor values. The first question after a failure is "what did it see?".
- A stop that works in every state. The emergency stop does not belong into this program, it has its own circuit.
- A decision for a fallen block that lies where the camera cannot see it.

FROM 10 STATES ON, a state machine becomes confusing: every state needs an arrow for every failure. A behaviour tree solves this with small parts that can be combined ("try this, otherwise that"). The book of Colledanchise and Ögren explains it. Nav2 uses such a tree (lectures C4 and C6).`,
  );
  D.code(
    s,
    `ok = lambda: 0.040 < gripper.width() < 0.050
state, tries = "look", 0
while state not in ("done", "help"):
    if state == "look":
        pose = camera.find_block()
        if pose:                   state = "pick"
        elif camera.table_empty(): state = "done"
        else:                      state = "help"
    elif state == "pick":
        arm.pick(pose)
        if ok(): state = "carry"
        else:    arm.put_back(); state = "again"
    elif state == "carry":
        arm.move_above(box)
        if ok():                   # still there
            arm.place(box)
            state, tries = "look", 0
        else: state = "again"      # it has fallen
    elif state == "again":
        tries += 1
        state = "look" if tries < 3 else "help"`,
    5.7, 1.35, 7.03, 5.1, 13,
  );
  src(s, 'Larger programs use behaviour trees: ' + D.cite('colledanchise2018'), 5.7, 6.55, 7);

  // ---------------------------------------------------------------- G10
  s = D.deep(
    'B2.G10',
    'Text left',
    'Estimate a movement on paper',
    [
      'A movement speeds up, keeps its speed, and brakes. The chart of the speed is a trapezoid.',
      '**Long way:** the time is way divided by speed, plus the time for one start.',
      '**Short way:** the arm brakes before it reaches full speed. Then the speed limit has no influence. Only the acceleration counts.',
      'Example: a joint turns 90° with 180°/s and 450°/s². It takes 0.90 s. With twice the speed limit: 0.89 s.',
    ],
    `TRAPEZOID
D: way (angle or length), v: largest speed, a: acceleration.
The arm needs v²/(2a) to speed up and the same to brake. If D is smaller than v²/a, the full speed is never reached.

EXAMPLE: v²/a = 180²/450 = 72 degrees. D = 90 is longer: T = 90/180 + 180/450 = 0.5 + 0.4 = 0.90 s. With v = 360: v²/a = 288 degrees, D is shorter: T = 2√(90/450) = 0.894 s.

THIS EXPLAINS THE EXERCISE: SPEED 180 gives 2.65 s, SPEED 360 gives 2.42 s. Most ways are short, so the speed limit is not what limits. (The arm of the exercise accelerates with 900 degrees per second squared, not 450. There, 90 degrees take 0.70 s with the limit 180 and 0.63 s with 360.)

SEVERAL JOINTS: calculate T for each joint. The slowest one decides, the others are slowed down to arrive at the same time.

A COMPLETE ESTIMATE for a pick: two long ways, four short ways up and down, two times for the gripper, one picture. Add 10% for settling and communication, then simulate.`,
  );
  {
    const t = Array.from({ length: 101 }, (_, i) => +(i / 100).toFixed(2));
    const sp = (v, a, D_) => (u) => {
      const T = D_ >= (v * v) / a ? D_ / v + v / a : 2 * Math.sqrt(D_ / a);
      return u > T ? 0 : f1(Math.min(v, a * u, a * (T - u)));
    };
    lines(s, t, [['Limit 180° per second: 0.90 s', t.map(sp(180, 450, 90)), 'a'], ['Limit 360° per second: 0.89 s', t.map(sp(360, 450, 90)), 's']], 5.7, 1.35, 7.03, 3.5, {
      title: 'Speed of a joint that turns 90° (degrees per second)',
      xt: 'Time (s)',
      xu: 0.2,
      xf: '0.0',
      lo: 0,
      hi: 250,
      unit: 50,
      alt: 'Line chart: with a limit of 180 the speed has the shape of a trapezoid and ends after 0.90 seconds, with 360 it is a triangle that reaches 201 and ends after 0.89 seconds',
    });
  }
  formula(s, P + 'eq_trap', ['T: time, D: way', 'v: largest speed, a: acceleration'], 5.7, 5.0, 7.03, 1.45, { fs: 17, split: 4.2, size: 14.5 });
  src(s, 'Own calculation. 450° per second squared is our assumption', 5.7, 6.55, 7);

  s = D.deep(
    'B2.G10',
    'Text left',
    'Where should the base stand?',
    [
      'Block and box stay where they are. We tried 1,369 places for the base and calculated the time of the long move. At three of ten the job is possible.',
      '**Now:** 0.78 s. **Best place:** 0.59 s, a quarter less. **Worst place:** 1.06 s.',
      'The arm, its speed and the parts are the same. Only the place has changed.',
      'Our map leaves out walls and contacts. A real study adds them and counts all movements of the job.',
    ],
    `CELL LAYOUT
For every place of the base we calculated all joint answers for "above the block" and "above the box" (gripper may be turned by 90 degrees), and took the pair with the smallest largest joint turn. The time follows from 180 degrees per second and 450 degrees per second squared. The base is not turned.

WHY THE GOOD PLACES ARE FAR AWAY: seen from far, the angle between block and box is small, so the base joint turns less. Seen from between them, the arm has to turn almost half a circle. But far away the arm is stretched, and then the payload is worse (B2.1). A real decision needs both.

A PUBLISHED STUDY (Wachter, Hartl-Nesic and Kugi, 2024) optimised the place of the base for several pick-and-place jobs and found up to 44% less cycle time between the worst and the best place.

BEFORE YOU BUY A FASTER ARM, move the table.`,
  );
  await fig(s, A + P + 'G10_layout.png', 'Map from above: every coloured square is a possible place of the base. Green places on the left and right give 0.59 seconds, red places between box and block 1.06 seconds', {
    src: 'Own calculation for the UR5e. A published study: ' + D.cite('wachter2024'),
  });

  s = D.deep(
    'B2.G10',
    'Text left',
    'What limits the gain, and what the line delivers',
    [
      '**Amdahl’s law.** If only a part of the time becomes faster, the rest stays. Three blocks take 15.25 s, and 6.9 s of them are long ways. Even an infinitely fast flight leaves 8.35 s.',
      '**OEE in one step.** Count the good parts, multiply by the ideal cycle time, divide by the planned time.',
      'In our example: 8,537 · 2.65 s / 27,000 s = 0.84. The three single factors tell you **where** the loss is.',
    ],
    `AMDAHL AND OEE
AMDAHL: T = 15.25 s, T_part = 6.9 s. k = 2: 3.45 + 8.35 = 11.8 s, that is 23% less. k → ∞: 8.35 s, 45% less. Gene Amdahl wrote about computers with many processors in 1967. The law is the same.

OEE = availability × performance × quality. If you multiply the three fractions, most terms cancel, and one fraction is left: good parts × ideal cycle time / planned time.

ATTENTION with comparisons: firms define "planned time" and "ideal cycle time" in different ways. The review of Muchiri and Pintelon (2008) shows several versions. Compare a machine with itself over time, not with a number from another firm.

THE BOTTLENECK: if a second machine in the line needs 3.2 s per part, a faster robot changes nothing. The slowest station sets the rhythm.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.35);
  D.eq(s, P + 'eq_amdahl', 5.95, 1.4, { fs: 23, w: 6.5, h: 1.35 });
  D.txt(s, 'T: whole time. “part”: the part that becomes [[a|k]] times as fast. With k = 2: 6.9/2 + 8.35 = 11.8 s, 23% less.', { x: 5.95, y: 2.75, w: 6.5, h: 0.85, fontSize: 15.5 });
  D.card(s, 5.7, 3.9, 7.03, 2.2);
  D.eq(s, P + 'eq_oeedef', 5.95, 3.95, { fs: 22, w: 6.5, h: 1.3 });
  D.txt(s, 'Planned time: the shift without breaks. Ideal cycle time: one part without any stop.', { x: 5.95, y: 5.25, w: 6.5, h: 0.75, fontSize: 15.5 });
  src(s, H.cites('amdahl1967', 'muchiri2008'), 5.7, 6.35, 7);

  // ---------------------------------------------------------------- G11
  s = D.deep(
    'B2.G11',
    'Text left',
    'The PLC program as text',
    [
      'The standard IEC 61131-3 defines several languages. **Structured text** looks like Pascal. The sign := gives a value.',
      '**pressed** is true only in the round in which the button goes down. A button that is stuck starts nothing.',
      '**step** remembers where the handshake is. 0: wait for a part. 1: ask the robot. 2: it works. 3: it has finished.',
      'The **belt** runs only if the robot is ready. So no part comes while the hand is still there.',
    ],
    `STRUCTURED TEXT
A variable keeps its value until the next round. pressed is a function block of the type R_TRIG: it finds the moment in which a signal goes from 0 to 1. It is defined in the standard.

THE LATCH is the upper line of the ladder diagram, with two differences. It needs a NEW press, and it goes off when there is an alarm. If the start button is stuck or held, closing the door starts nothing.

THE HANDSHAKE follows the five moments of the time chart in the main part. In step 1 the signal start stays on until the robot answers "busy". In step 2 the PLC waits for "done". In step 3 it waits until the robot is ready again. The belt runs only in step 0. A simpler rule, "the belt runs when no part is there", would be wrong: the sensor is free as soon as the robot lifts the part, and the next part would come while the hand is still there.

robot_may_move: when running goes off, the robot controller brakes the arm and pauses its program. When running comes back after a new press of start, the program goes on. This signal is for the order of the machines. It does not protect people.

NOTICE: there is no loop and no waiting function. The PLC itself repeats the program.

The program goes on on the next slide. Both parts are calculated in the same round.`,
  );
  D.code(
    s,
    `(* one round, repeated for ever *)
pressed(CLK := start_button);       (* a NEW press? *)
running := (pressed.Q OR running)
           AND door_closed AND NOT alarm;
CASE step OF
  0: IF running AND part_is_there AND robot_ready
       THEN step := 1; END_IF       (* ask the robot *)
  1: IF robot_busy  THEN step := 2; END_IF
  2: IF robot_done  THEN step := 3; END_IF
  3: IF robot_ready THEN step := 0; END_IF
END_CASE
start_robot := running AND step = 1;
robot_may_move := running;          (* off: it stops *)
belt := running AND step = 0 AND robot_ready
        AND NOT part_is_there;`,
    5.7, 1.35, 7.03, 4.55, 14,
  );
  src(s, 'Own example. The languages: ' + D.cite('iec61131-3-2025'), 5.7, 6.3, 7);

  s = D.deep(
    'B2.G11',
    'Text left',
    'A reset starts nothing',
    [
      '**watch** is a timer. If the robot does not finish, or does not become ready, the alarm comes after 10 seconds. It switches off the belt and the robot.',
      '**Look:** a person finds the reason and brings the robot home by hand, slowly.',
      '**Reset:** the button clears the alarm, but only if nothing runs and the robot is ready. **No output goes on.**',
      '**Start:** only a new press of the start button lets the cell run again.',
    ],
    `WHEN SOMETHING GOES WRONG
watch is a function block of the type TON. Its output Q becomes true when its input was true for the time PT; limit has the value T#10s. The time runs while a job is open, and also while the robot is not ready. So it covers a robot that never answers, one that stops in the middle, and one that never becomes ready.

THE ALARM switches running off, one round later. Then start_robot, robot_may_move and belt are off too, and they stay off.

WHY IS RESET SO STRICT? A first idea is often: "reset: alarm off, step := 0". This is dangerous. In our simulation somebody pressed reset while the robot was at work. The step became 0, the PLC believed that the robot was free, and the belt brought the next part under the hand. So three rules:
1 Reset is accepted only if nothing runs and the robot reports "ready" and not "busy".
2 It must be a new press. A button that is stuck does nothing.
3 It clears the message and the step, and switches nothing on. The movement needs a new press of start.

WHO PRESSES, AND WHERE? A person who sees the whole cell and stands outside. The robot goes home in the mode "by hand, slow". Before anybody touches or repairs the arm: arm down on a support, power disconnected, checked (A5.7). An emergency stop is not enough.

NOT IN THIS PROGRAM: the protection of people. "door_closed" is used here only for the order of the machines. Door, light curtain and emergency stop work through a safety PLC or safety relays, with two channels and tests (E3.1, E3.G3).

WHAT IS MISSING: a signal "the tray is full", and a message that says in which step the alarm came.

TESTED in a small simulation, which reads the printed program: normal work, a robot that dies, one that never answers, one that never becomes ready, a door that opens, buttons that are held or pressed together, reset during the work, and 300 cells in which all this happens at any time. The simulation is a test, no proof. The program did not run on a real PLC.`,
  );
  D.code(
    s,
    `(* the same round goes on: when something goes wrong *)
watch(IN := running AND (step > 0 OR NOT robot_ready),
      PT := limit);                 (* 10 s *)
IF watch.Q THEN alarm := TRUE; END_IF
cleared(CLK := reset_button);       (* a NEW press? *)
IF cleared.Q AND NOT running
   AND robot_ready AND NOT robot_busy
  THEN alarm := FALSE; step := 0;   (* starts nothing *)
END_IF`,
    5.7, 1.35, 7.03, 2.85, 14,
  );
  [['Alarm', 'all off', X.A], ['Look', 'robot home', X.S], ['Reset', 'all stays off', X.T], ['Start', 'the cell runs', X.OK]].forEach((q, i) => {
    const x = 5.7 + i * 1.79;
    box(s, q[0], q[1], x, 4.45, 1.56, 0.95, q[2], { fs: 17, fs2: 14 });
    if (i < 3) D.line(s, x + 1.58, 4.92, x + 1.77, 4.92, { arrow: true, w: 2.5 });
  });
  key(s, 'This is the order of the machines. The protection of people has its own safe circuits (E3.1).', 5.7, 5.6, 7.03, 0.75, 16);

  s = D.deep(
    'B2.G11',
    'Text left',
    'How late can a PLC answer?',
    [
      'A signal that changes just after the reading waits almost a full round. Then the program needs one more round.',
      'With a round of 10 ms and 2 ms each for input and output: up to **24 ms**.',
      'A belt with 0.5 m/s moves 12 mm in this time. So the sensor stands a little before the stopping point.',
      'A signal that is shorter than one round can be missed. A quick input or a longer pulse helps.',
    ],
    `RESPONSE TIME
t_input: delay of the input filter. t_cycle: time of one round. t_output: time until the output has switched. The numbers are examples. The maker of your PLC gives the real ones.

WORST CASE: the signal changes just after the inputs were read. Round 1 does not see it. At the start of round 2 it is read, at the end of round 2 the output is set. So two rounds.
BEST CASE: just before the reading: one round.
The difference between best and worst case is the jitter: 10 ms here, 5 mm on the belt.

WHAT TO DO if 5 mm are too much: use a fast hardware input that stores the time of the event, or let the drive of the belt look at the sensor itself.

The robot controller has its own cycle, too, often a few milliseconds. The times of both computers and of the network between them add up.

COMPUTER ENGINEERS: this is a polling loop, with all its advantages (simple, predictable) and disadvantages (late, blind between two readings).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.75);
  {
    // two rounds with read, calculate, write
    const x0 = 6.0,
      w = 3.1;
    [0, 1].forEach((k) => {
      const x = x0 + k * w;
      [['read', 0.55, X.S], ['calculate', 1.95, X.T], ['set', 0.55, X.A]].reduce((xx, r) => {
        s.addShape(S.rect, { x: xx, y: 2.35, w: r[1], h: 0.6, fill: { color: r[2] }, line: { color: X.W, width: 1 }, objectName: r[0] });
        D.txt(s, r[0], { x: xx, y: 2.35, w: r[1], h: 0.6, fontSize: 14, bold: true, color: X.W, align: 'center', valign: 'middle' });
        return xx + r[1];
      }, x);
      D.txt(s, `round ${k + 1}`, { x, y: 3.05, w: 3.05, h: 0.35, fontSize: 14, color: X.G, align: 'center' });
    });
    D.line(s, x0 + 0.62, 1.8, x0 + 0.62, 2.33, { arrow: true, w: 2.5, color: X.A });
    D.txt(s, 'signal changes: too late for round 1', { x: x0 + 0.8, y: 1.62, w: 5.2, h: 0.4, fontSize: 14, bold: true, color: X.A, valign: 'middle' });
    D.line(s, x0 + 2 * w - 0.05, 3.55, x0 + 2 * w - 0.05, 2.97, { arrow: true, w: 2.5, color: X.A });
    D.txt(s, 'output answers', { x: x0 + 2 * w - 3.1, y: 3.55, w: 3.2, h: 0.4, fontSize: 14, bold: true, color: X.A, align: 'right', valign: 'middle' });
  }
  formula(s, P + 'eq_scan', ['2 + 2 · 10 + 2 = 24 ms', '12 mm on a belt with 0.5 m/s'], 5.7, 4.3, 7.03, 1.15, { fs: 17, split: 4.1, size: 15.5 });
  key(s, 'It matters most that the largest delay is known.', 5.7, 5.65, 7.03, 0.8, 17);

  s = D.deep(
    'B2.G11',
    'Text left',
    'The robot program of a taught job',
    [
      'The program begins with the tool and the frame of the tray.',
      'Only one place in the tray is taught. All others follow from the distance between two places. If the tray moves, teach its frame again: three points.',
      '**WAIT** and **SET** are the handshake with the PLC: ready, start, busy, done. If **robot_may_move** goes off, the controller pauses this program.',
      'Every maker has a language of its own: RAPID (ABB), KRL (KUKA), URScript (Universal Robots). The commands are very similar.',
    ],
    `ROBOT PROGRAM
Pseudo code, not the language of a maker.

LOOK FOR: joint moves for the long ways, straight moves near the parts, waiting times for the gripper, and the counter i for the place in the tray.

THE GRID: place i = first place + column × 60 mm in x + row × 60 mm in y, all in the frame of the tray. column = i mod 4, row = i div 4, for a tray with four columns.

BLENDING: real programs give a radius ("zone", "blend") at the points above_part and above_tray, so that the arm does not stop there. With a radius of 5 cm at the two upper points a job becomes clearly faster. The arm then cuts the corner, so nothing may stand there.

THE SIGNAL done stays on for 0.1 s. A PLC with a round of 10 ms sees it about ten times. If it were shorter than one round, the PLC could miss it.

WHAT IS MISSING: a check of the gripper after CLOSE, a time limit for WAIT, and an answer to the question "what happens when the tray is full?" Add them as an exercise.`,
  );
  D.code(
    s,
    `TOOL  gripper = tip 145 mm below the flange
FRAME tray    = 3 points on the tray
i = 0
LOOP
  SET   ready = 1              # to the PLC
  WAIT  start == 1             # from the PLC
  SET   ready = 0 ; SET busy = 1
  MoveJ above_part     50%    # joint move, fast
  MoveL at_part        100 mm/s
  CLOSE gripper ; WAIT 0.3 s
  MoveL above_part     200 mm/s
  MoveJ above(tray, i) 50%
  MoveL place(tray, i) 100 mm/s
  OPEN  gripper ; WAIT 0.2 s
  MoveL above(tray, i) 200 mm/s
  i = i + 1
  SET   busy = 0 ; SET done = 1 ; WAIT 0.1 s
  SET   done = 0`,
    5.7, 1.35, 7.03, 5.0, 14,
  );
  cap(s, 'Pseudo code, an example for teaching.', 5.7, 6.4, 7.0, 0.3);

  await D.save('decks/B2_1_What_Can_an_Arm_Do.pptx');
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
