// Deck B1_1 "How does it roll?": wheeled bases, odometry, following a path.
//   node B1/B1_part1_deck.js            writes decks/B1_1_How_Does_It_Roll.pptx
// Numbers: B1_part1_numbers.py. Charts: B1_part1_chart_data.py. Pictures: see the comment at each slide.
const fs = require('fs'),
  path = require('path');
const NAME = 'How does it roll?';
const H = require('../lib/head.js')('B1', NAME, 1, 'B1_part1_title_picture.jpg');
const { D, pres, X, C, A, G, S, md, fa, tb, src, opener, cap, lines, big, box, rows, roadmap, takeaway, check, HX, cites } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'B1_part1_chart_data.json'), 'utf8'));
// In texts of this deck: v_x, r_R, n_eff become subscripts, s^1.5 and e^(−kt) become superscripts. Not in programs.
{
  const add = pres.addSlide.bind(pres),
    re = /(?<!\w)([A-Za-zδσ])_([A-Za-z]{1,3})(?!\w)|\^\(([^)]+)\)|\^([\d.]+\d)/g;
  const split = (q) => {
    const out = [];
    let i = 0;
    for (const m of q.text.matchAll(re)) {
      const a = q.text.slice(i, m.index) + (m[1] || '');
      if (a) out.push({ text: a, options: { ...q.options, breakLine: false } });
      out.push({ text: m[2] || m[3] || m[4], options: { ...q.options, breakLine: false, baseline: m[2] ? -360 : 600 } });
      i = m.index + m[0].length;
    }
    if (!i) return [q];
    if (i < q.text.length) out.push({ text: q.text.slice(i), options: { ...q.options } });
    out[out.length - 1].options.breakLine = q.options?.breakLine;
    return out;
  };
  const all = (x) => (typeof x === 'string' ? (x.search(re) < 0 ? x : split({ text: x, options: {} })) : Array.isArray(x) ? x.flatMap(split) : x);
  pres.addSlide = (...a) => {
    const s = add(...a),
      text = s.addText.bind(s),
      table = s.addTable.bind(s);
    s.addText = (x, o) => text(o?.objectName === 'Code' ? x : all(x), o);
    s.addTable = (rows, o) => table(rows.map((q) => q.map((c) => ({ ...c, text: all(c.text) }))), o);
    return s;
  };
}
(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture B1, part 1', 'Wheeled bases, odometry, path following', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
This lecture is about the most common mobile robots: robots on wheels.

The picture shows the three questions of today. The teal line is where the robot has been: how do its two wheels make such a curve? (B1.1) How does it know that it has driven this line and no other? (B1.2) The orange line is where it should go: how does it steer? (B1.7) The yellow point on the orange line belongs to the third answer.

HOW B1 IS DIVIDED
Part 1, this deck: wheels. Part 2: legs, wings, fins, and robots that carry an arm.

TWO LAYERS
The slides up to "Sources" are for everybody. They need school geometry and nothing from the later lectures. The slides after "Go deeper" (B1.G1 to B1.G10) are for readers who want the equations, the proofs and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved. If you leave out B1.7, the exercise of this lecture goes with it.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 190 minutes, without the quiz at the end. Suggested split over two sessions: first B1.1 and B1.2 (about 100 minutes), then B1.7 and the exercise.

SHORT VERSION (90 minutes): in B1.1 the slides on differential drive, the car, parking, and the table of bases; in B1.2 the slides on counting, one step, the two kinds of error, and the landmark; in B1.7 the two errors, pure pursuit, the one number that decides, and the exercise.

THE THREAD: a wheel rolls and does not slip. The first topic asks what follows from this rule, the second what happens when the rule is broken a little, and the third how a robot reaches its goal all the same.

WHAT THEY NEED: speed in metres per second, angles in degrees. Everything else is explained on the slide where it is needed.`,
  );
  roadmap(
    s,
    [
      ['B1.1', 'What can wheels do?', 'Two driven wheels, a car, wheels with rollers', '50 min', X.A],
      ['B1.2', 'Where have I been?', 'Counting the turns of the wheels, and why the answer slowly becomes wrong', '45 min', X.S],
      ['B1.7', 'How do I stay on the path?', 'Steering towards a point ahead, braking before bends, trying a thousand futures', '65 min', X.T],
    ],
    12.13,
    0.98,
    1.2,
  );
  D.txt(s, '**In the exercise** a simulated robot follows a line between shelves. You change one number, and it swings, cuts the corners, or drives cleanly.', {
    x: 0.6, y: 5.2, w: 12.1, h: 0.8, fontSize: 18,
  });

  D.courseMap(
    'B1',
    `COURSE MAP (1 min)
B1 is the first lecture about whole robots. What it starts is used later: odometry in C3 (sensor fusion) and C4 (maps), the two positions odom and map in C1, the smallest curve of a car in C5 (motion planning), and learned driving in D2 and D3.

For newcomers this deck comes early, after A1, A0, C2 part 1 and A3 part 1. It repeats the geometry it needs in one line each.`,
  );

  // animation: B1_part1_animations_drive_types.py, part "wheel"
  s = D.slide(
    'Text left',
    'A wheel rolls, turns, and resists the side',
    [
      'A wheel can **roll** in its own direction. It can **turn** on the spot. It resists every push from the **side**: if you force it, it scratches over the floor.',
      'This is useful. A wheel that does not slip moves exactly as far as it rolls, so we can calculate the way of the robot from the turns of its wheels.',
      'It is also a limit. A robot on ordinary wheels cannot step to the left. It has to manoeuvre, like you in a parking space.',
    ],
    `ONE WHEEL (3 min)
DEMONSTRATION: take a coin or a roll of tape, put it upright on the desk, roll it, turn it, push it sideways.

The rule "the speed to the side is zero" is the only physics in the first topic. Everything that follows is geometry.

QUESTION: "Which vehicles do not have this limit?" A tank that turns on the spot still has it, and its tracks slip. A helicopter, a hovercraft, and robots with special wheels do not have it. The special wheels come in a few minutes.

GO DEEPER: B1.G1 writes the rule as an equation for a wheel at any place under any robot.`,
  );
  await H.fig(s, G + 'B1_part1_slide03_opening_wheel.gif', 'Animation: a wheel rolls, turns on the spot, and resists a push from the side', {
    key: '**The rule of this lecture:** a wheel rolls forwards and does not move to the side.',
  });
  D.deeper(s, 'B1.G1', 'Wheel equations');

  // ════════════════ B1.1
  D.section('B1.1 Wheeled bases', 'B1.1');

  // animation: B1_part1_animations_openers_path_following_recording.py, part "o1"
  s = opener(
    'B1.1',
    'What can wheels do?',
    ['Two wheels with their own motors, a car, or wheels with small rollers on them. Each choice decides which movements are easy, difficult or impossible.'],
    'About 50 minutes',
    `Transition slide.
Four robots from above. Let the students describe the movements before you name the bases.

Top left: two driven wheels. It drives in circles and always looks in the direction of travel.
Top right: a car. It needs space for its curves.
Bottom left: three wheels with rollers. It drives a square and never turns.
Bottom right: four wheels with slanted rollers. It moves in a circle and always looks upwards.

Ask: "Which one would you like to have in a narrow corridor? Which one on a field?"`,
  );
  await D.fit(s, G + 'B1_part1_slide04_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: four mobile bases seen from above, each moving in its own way');

  // animation: B1_part1_animations_drive_types.py, part "diff"
  s = D.slide(
    'Text left',
    'Two motors are enough: differential drive',
    [
      'The **differential drive** has two wheels, each with its own motor. One or two small free wheels keep the robot from falling over.',
      'Both wheels equally fast: straight on. One faster: a curve. Equally fast in opposite directions: it **turns on the spot**.',
      'In a curve the whole robot turns about one point. This **turning point** lies on the line through the two wheels.',
      'Robot vacuum cleaners, many warehouse robots and the teaching robot TurtleBot3 are built like this.',
    ],
    `DIFFERENTIAL DRIVE (5 min)
Let the animation run once. Then ask the class to predict each case from the two bars.

DEMONSTRATION: two students stand side by side and hold a broomstick horizontally between them. They walk equally fast: straight on. One walks slower: a curve. One stands still: the other walks around. They walk equally fast in opposite directions: the stick turns about its middle.

WHY THE TURNING POINT LIES ON THE LINE: each wheel may only move at right angles to its axle. If the robot turns about a point, every part of it moves on a circle around this point. Both rules fit together only when the point lies on the line through both axles. When the robot drives straight on, this point is infinitely far away. When it stands still, there is none.

SKID STEER is the same idea with four or six wheels, or with tracks. In a curve all wheels must slip sideways. B1.G6 has the numbers.`,
  );
  await H.fig(s, G + 'B1_part1_slide05_topic1_diff.gif', 'Animation: a robot with two driven wheels drives straight, in a curve, about one wheel, and turns on the spot', {
    key: 'The **difference** between the two wheel speeds makes the curve. This gave the drive its name.',
  });

  // picture: B1_part1_pictures_wheels.py, part "curve"
  s = D.slide(
    'Text left',
    'Two wheel speeds make one curve',
    [
      'The TurtleBot3 has its wheels b = 0.16 m apart. The left one rolls at 0.10 m/s, the right one at 0.20 m/s.',
      'The robot moves with the **mean**: v = 0.15 m/s.',
      'It turns with the **difference**, divided by the distance b: ω = 0.10 / 0.16 = 0.625 radians per second. One radian is 57°, so this is 36° per second.',
      'Speed divided by turning rate is the **radius** of the curve: 0.15 / 0.625 = 0.24 m.',
    ],
    `WORKED EXAMPLE (5 min)
Do it on the board, then change one number and let the class do it again: left 0.05, right 0.20 gives v = 0.125 m/s, omega = 0.94 rad/s = 54 degrees per second, radius 13 cm.

SYMBOLS: v is the speed of the middle of the robot, the Greek letter omega is the turning rate, v_L and v_R are the speeds of the two wheels on the floor, b is the distance between the wheels.

WHY THE MEAN: the middle lies halfway between the wheels, so it moves halfway between their speeds.
WHY THE DIFFERENCE: seen from the left wheel, the right wheel moves away with the speed v_R - v_L on a circle with the radius b.

A RADIAN is the angle for which the arc is as long as the radius. It is used because then "arc = radius x angle" needs no other number.

Equal speeds give omega = 0 and an infinitely large radius: a straight line. A program should therefore calculate with v and omega, never with the radius.`,
  );
  await H.fig(s, A + 'B1_part1_topic1_curve.png', 'A robot with two wheels on a curve. The left wheel makes a shorter way than the right one. Both circles have the same centre.');
  H.formula(s, 'B1_part1_eq_two', null, 5.7, 5.45, 7.03, 1.15, { fs: 24 });
  src(s, `Distance between the wheels: ${D.cite('turtlebot3')}.`, 5.7, 6.68, 7);

  // animation: B1_part1_animations_drive_types.py, part "ack"
  s = D.slide(
    'Text left',
    'The car: four wheels, one turning point',
    [
      'A car steers with its front wheels. If no wheel is to scratch over the road, the lines through the axles of all wheels must meet in **one point**.',
      'The inner front wheel is nearer to this point, so it must turn more than the outer one. This is called **Ackermann steering**.',
      'It was patented in 1818 for coaches. A similar design by Erasmus Darwin is sixty years older.',
      'A car drives fast and steadily with one motor. It cannot turn on the spot.',
    ],
    `ACKERMANN STEERING (4 min)
The steering angle changes in the animation. The violet lines stand at right angles to each wheel. They always meet in one point, on the line of the rear axle.

QUESTION: "What happens in a cheap toy car in which both front wheels turn by the same angle?" One of them always slips a little. A toy is light and slow, so it does not matter there.

HISTORY: Rudolph Ackermann took the patent in London in 1818. The historian Desmond King-Hele describes the earlier design of Erasmus Darwin, the grandfather of Charles Darwin, from 1758. He tested it on his own carriages over 20,000 miles. It was forgotten and found again more than fifty years later, and came into use with the early cars.

Real cars differ a little from the exact geometry, because their tyres deform in a fast bend.`,
  );
  await H.fig(s, G + 'B1_part1_slide06_topic1_ack.gif', 'Animation: a car seen from above steers, lines at right angles to all wheels meet in one point', {
    key: 'Choose a car base for **speed and distance**, not for narrow rooms.',
    src: `Darwin’s design: ${D.cite('kinghele2002')}. Patent of 1818: ${D.cite('graces_ackermann')}.`,
  });

  // picture: B1_part1_pictures_wheels.py, part "car"
  s = D.slide(
    'Text left',
    'How tight can a car turn?',
    [
      'Think of the car as a **bicycle**: one front wheel and one rear wheel in the middle. This is the **bicycle model**.',
      'Two numbers then decide the curve: the **wheelbase** L, from axle to axle, and the steering angle δ (delta).',
      'With L = 2.7 m and δ = 35° the middle of the rear axle drives on a circle with a radius of 3.9 m.',
      'If the left and right wheels are 1.55 m apart, the inner front wheel turns by 41° and the outer one by 30°.',
    ],
    `THE SMALLEST CIRCLE (4 min)
The formula is a right-angled triangle: the turning point, the middle of the rear axle and the middle of the front axle. The angle at the turning point is the steering angle. Its tangent is wheelbase divided by radius.

WORKED EXAMPLE: tan(35 degrees) = 0.70. 2.7 / 0.70 = 3.86 m.
Distance between the left and right wheels 1.55 m: inner wheel atan(2.7 / (3.86 - 0.78)) = 41 degrees, outer wheel atan(2.7 / (3.86 + 0.78)) = 30 degrees.

The corners of the body make a larger circle than this. Data sheets of cars give the circle between two kerbs, as a diameter.

LET THE STUDENTS CALCULATE: a small delivery robot with a wheelbase of 0.6 m and the same steering angle: 0.86 m.

The bicycle model is used in many programs that plan the way of a car. At high speed the tyres slip a little to the side, and the model needs more terms (B1.G6).`,
  );
  await H.fig(s, A + 'B1_part1_topic1_car_radius.png', 'A car with a wheelbase of 2.7 m and a steering angle of 35 degrees turns about a point 3.9 m beside its rear axle');
  H.formula(s, 'B1_part1_eq_carnum', null, 5.7, 5.3, 7.03, 1.3, { fs: 23 });

  // animation: B1_part1_animations_drive_types.py, part "park"
  s = D.slide(
    'Text left',
    'You can go everywhere, but not directly',
    [
      'A car cannot move sideways, but drivers park between two cars every day. They use **two curves**: backwards to the right, then backwards to the left.',
      'The two rotations cancel out. A shift to the side remains, here two metres.',
      'So the forbidden direction can be reached. It costs distance, time and free space.',
      'A path with sharp corners is therefore **useless for a car**. The planner must know its smallest curve (C5).',
    ],
    `PARKING (3 min)
The animation is computed with the bicycle model: wheelbase 2.7 m, largest steering angle 33 degrees, radius 4.2 m. Two arcs of 41 degrees give a shift of 2.05 m.

DEMONSTRATION: a sheet of paper on the desk. Rule: it may only turn about a point on the prolonged rear edge. Who can move the sheet sideways?

QUESTION: "How many manoeuvres does it need if the gap is only a little longer than the car?" Many small zigzags, each one gives a few centimetres. In theory it is always possible, as long as there is any space at all.

THREE NUMBERS, TWO CONTROLS: position x, position y and the direction are three numbers. Pedal and steering wheel are two controls. This is the difference between "reach" and "reach directly". B1.G2 has the word for it (nonholonomic) and the proof.

LINK TO MACHINE LEARNING: if a network may order any movement in x and y, and the robot has ordinary wheels, it learns orders that the body cannot carry out.`,
  );
  await H.fig(s, G + 'B1_part1_slide07_topic1_park.gif', 'Animation: a car parks backwards between two cars with two opposite curves');
  big(s, 5.7, 4.9, 2.25, '3', 'numbers to reach: x, y and the direction', X.INK, 1.55);
  big(s, 8.09, 4.9, 2.25, '2', 'controls: pedal and steering wheel', X.A, 1.55);
  big(s, 10.48, 4.9, 2.25, '2 m', 'to the side with two curves', X.OK, 1.55);
  D.deeper(s, 'B1.G2', 'Which movements exist');

  // animation: B1_part1_animations_omnidirectional_and_odometry.py, part "omni"
  s = D.slide(
    'Text left',
    'Omni wheels: sideways is allowed',
    [
      'An **omni wheel** has small free rollers around its rim. It still pushes in its own direction, and it **lets itself be pulled sideways**.',
      'Three such wheels, 120° apart, can move the robot in every direction and turn it at the same time: three motors for three numbers.',
      'In the animation the robot drives a square and never turns. Each side of the square needs another mixture of the three wheel speeds.',
      'Football robots and some service robots use them.',
    ],
    `OMNI WHEELS (4 min)
THE IDEA IN ONE SENTENCE: each wheel takes care of the part of the movement that points in its own direction, and its rollers let the rest pass.

CHECK with the animation, drive to the right with speed 1. The wheel at the top (90 degrees) must turn with -1, the two others with +0.5. On the way up: 0, -0.87, +0.87. The table for every direction is in B1.G3.

QUESTION: "Why not four wheels?" Possible, and common. But then four motors make three movements. If the four speeds do not fit together exactly, the wheels work against each other. And on an uneven floor one of four wheels may lose contact. Three always stand, like a stool.

EXAMPLE: the home robot Stretch 4 of Hello Robot (2026) has an omnidirectional base. Its predecessor Stretch 3 had two driven wheels. Ask why they may have changed it: a robot that works in front of shelves saves a lot of manoeuvring.`,
  );
  await H.fig(s, G + 'B1_part1_slide08_topic1_omni.gif', 'Animation: a round robot with three omni wheels drives a square without turning, three curves show its wheel speeds', {
    key: 'Each wheel makes the part of the movement in **its own direction**. The rollers let the rest pass.',
    src: `Example of a service robot: Stretch 4, ${D.cite('stretch4_page')}.`,
  });
  D.deeper(s, 'B1.G3', 'Omni and mecanum');

  // picture: B1_part1_pictures_wheels.py, part "wheel45"
  s = D.slide(
    'Text left',
    'A mecanum wheel pushes at an angle',
    [
      'On a **mecanum wheel** the rollers are mounted at **45°** to the axle.',
      'A free roller cannot push in the direction in which it rolls. It can only push along its own axis. So the motor turns the wheel forwards, and the floor pushes the robot **diagonally**: as much to the side as to the front.',
      'There are left and right mecanum wheels, with rollers slanted in opposite ways. A robot needs two of each.',
      'Bengt Ilon, a Swedish engineer, patented the wheel in the 1970s.',
    ],
    `ONE MECANUM WHEEL (3 min)
If you have a mecanum wheel, pass it around. Let the students turn a roller with a finger: easy across its axis, impossible along it.

THE ARGUMENT AGAIN: a force needs something that resists. The roller turns freely, so it offers no resistance in its rolling direction. What remains is the direction of its own axis, and this axis stands at 45 degrees.

THE PRICE FOR THIS: with the same motor torque, only a part of the push goes to the front.

The US patent is from 1975. The wheel is also called Ilon wheel or Swedish wheel. Its common name comes from the company Mecanum AB.

A COMMON MISTAKE when building one: a left and a right wheel swapped. Seen from above, the rollers of the four wheels must form an X. With two wheels swapped the robot drives forwards well and does something strange sideways.`,
  );
  await H.fig(s, A + 'B1_part1_topic1_mecanum_wheel.png', 'Left: one mecanum wheel from above, the roller on the floor at 45 degrees. Right: the push of the floor splits into a part forwards and an equal part to the side.', {
    key: 'One mecanum wheel alone pulls the robot to the side. **Four together** can cancel what is not wanted.',
    src: `Patent: ${D.cite('ilon1975')}.`,
  });

  // animation: B1_part1_animations_omnidirectional_and_odometry.py, part "mec"
  s = D.slide(
    'Text left',
    'Four pushes, four movements',
    [
      'The robot feels the sum of the four diagonal pushes. Here all turning wheels are **equally fast**.',
      '**All forwards:** the parts to the side cancel out. It drives straight on.',
      '**Two forwards, two backwards, crosswise:** now the parts to the front cancel out. It slides to the side.',
      '**Only two wheels turn,** opposite corners: it drives diagonally.',
      '**Left side against right side:** it turns on the spot, like a differential drive.',
      'No wheel is steered. The four speeds and their signs decide.',
    ],
    `MECANUM (4 min)
Go through the four cases. Look only at the orange arrows and add them. In the last case the sum is zero, but the arrows on the two sides push in opposite directions beside the middle, so the robot turns.

TO THE LEFT: front left backwards, front right forwards, rear left forwards, rear right backwards, all equally fast. "Crosswise" is important: with both left wheels forwards and both right wheels backwards the robot turns.
DIAGONAL: the other two wheels stand still, and the robot rolls over them on their rollers.

WHY "EQUALLY FAST"? With the wheel speeds -1, 2, 2 and -1 m/s the signs are the same, but the platform also moves forwards: 0.5 m/s forwards and 1.5 m/s to the left.

EXERCISE FOR PAIRS: what must the four wheels do to slide to the right? (All signs of "to the left" reversed.)

You see this base under heavy platforms in factories that must be placed to the centimetre, and on many student robots.

GO DEEPER: B1.G3 has the matrix, and the answer to the question what the platform can still do when one motor fails.`,
  );
  await H.fig(s, G + 'B1_part1_slide09_topic1_mec.gif', 'Animation: a platform with four mecanum wheels drives forwards, sideways, diagonally and turns, arrows show the push of each wheel', {
    key: 'The sum of the arrows shows where the robot **goes**. Their places show whether it **turns**.',
  });
  D.deeper(s, 'B1.G3', 'Omni and mecanum');

  s = D.slide(
    'Title only',
    'Which base is good at what?',
    null,
    `COMPARISON (4 min)
Cover the last column and ask what each base is bad at.

OMNI AND MECANUM carry the load on small rollers. Thresholds, cables, thick carpet and dirt are difficult for them, they vibrate, and their counting of the way is less exact because the contact points jump from roller to roller. In return they save time in narrow places.

SKID STEER: robust, no steering parts. In every curve the wheels scratch sideways over the ground. This costs energy and tyres, and it damages a lawn.

SWERVE: each wheel is steered and driven. A robot with four such wheels has eight motors. Good grip and full freedom of movement, more parts and more software.

QUESTION: "Your robot must move sideways in front of a shelf in a supermarket. Mecanum?" Perhaps. Also ask whether two driven wheels and an arm that reaches sideways do the job.

The table is our own summary of what textbooks and robot builders report, for example Siegwart, Nourbakhsh and Scaramuzza, chapters 2 and 3.`,
  );
  D.table(
    s,
    [
      ['Base and its motors', 'On the spot / sideways', 'Good at', 'Difficult'],
      ['**Differential drive**, 2 motors', 'yes / no', 'Indoors, cheap, easy to calculate', 'Thresholds at doors'],
      ['**Skid steer, tracks**, 2 to 4', 'slipping / no', 'Mud, stones, heavy loads', 'Curves cost energy and rubber'],
      ['**Car**, 1 + steering', '[[a|no]] / no', 'Speed, long distances', 'Needs space for its curves'],
      ['**Omni wheels**, 3', 'yes / [[k|yes]]', 'Narrow rooms, football', 'Needs a smooth floor'],
      ['**Mecanum wheels**, 4', 'yes / [[k|yes]]', 'Heavy platforms in halls', 'Vibrates, slips, loses energy'],
      ['**Swerve**, 4 to 8', 'yes / [[k|yes]]', 'Full freedom with good grip', 'Many motors, much software'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.35, 2.4, 3.2, 3.18], fs: 16, rowH: [0.46, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**Look at the floor first.** Then ask whether the task needs a movement to the side.', { x: 0.6, y: 5.95, w: 12.1, h: 0.45, fontSize: 19 });
  src(s, `Summary for this course, after ${D.cite('siegwart2011')}, chapters 2 and 3.`, 0.6, 6.55);

  s = D.slide(
    'Text left',
    'From “go there” to the speed of a wheel',
    [
      'A navigation program does not think in wheels. It orders two numbers: the forward speed **v** and the turning rate **ω**.',
      'Every base translates them for its own wheels. For two wheels the formula stands on the right.',
      'So one program can drive very different robots, if it orders only what the base can do. A car cannot turn while v = 0.',
    ],
    `FROM COMMAND TO WHEEL (3 min)
In ROS 2, the common software for robots (C1), this order is a message called Twist, usually on the topic /cmd_vel. It is the plug between navigation and robot. Whoever builds a new base writes this translation.

WORKED EXAMPLE: v_L = 0.20 - 1.5 x 0.16 / 2 = 0.20 - 0.12 = 0.08 m/s. v_R = 0.20 + 0.12 = 0.32 m/s. The curve has a radius of 0.20 / 1.5 = 0.133 m.

A robot with omni wheels takes a third number: the speed to the side.

FOR A CAR the order must respect the smallest circle: omega can be at most v x tan(largest steering angle) / wheelbase. With v = 0 this is zero. A planner for cars therefore orders a speed and a steering angle, or checks every order against this limit.

The next slide continues with this example: the motors of the TurtleBot3 reach only 0.22 m/s.`,
  );
  [
    ['Navigation', 'orders v and ω', X.T, md.MdNavigation],
    ['Translation', 'different for every base', X.INK, md.MdSwapHoriz],
    ['Wheels', 'left 0.08, right 0.32 m/s', X.A, md.MdSettings],
  ].forEach((r, i) => box(s, r[0], r[1], 5.7 + i * 2.44, 1.6, 2.15, 1.35, r[2], { fs: 18, fs2: 14 }));
  [0, 1].forEach((i) => D.line(s, 7.88 + i * 2.44, 2.27, 8.1 + i * 2.44, 2.27, { arrow: true, w: 3, color: X.INK }));
  H.formula(s, 'B1_part1_eq_inv2', null, 5.7, 3.3, 7.03, 1.25, { fs: 23 });
  D.table(
    s,
    [
      ['Order', 'Left wheel', 'Right wheel'],
      ['v = 0.20 m/s, ω = 0', '0.20 m/s', '0.20 m/s'],
      ['v = 0.20 m/s, ω = 1.5 rad/s', '**0.08 m/s**', '**0.32 m/s**'],
      ['v = 0, ω = 1.5 rad/s', '−0.12 m/s', '0.12 m/s'],
    ],
    { x: 5.7, y: 4.8, w: 7.03, colW: [3.4, 1.8, 1.83], fs: 16, rowH: 0.43 },
  );

  // animation: B1_part1_pictures_wheels.py, part "limit"
  s = D.slide(
    'Text left',
    'Too fast for one wheel? Slow both down',
    [
      'The TurtleBot3 Burger drives at most 0.22 m/s, so we allow each wheel this speed. The order needs 0.32 m/s on the right.',
      '**Wrong:** cut off the right wheel only. Now the ratio of the two wheels has changed, and the robot drives **another curve**: radius 17 cm, not 13 cm. It leaves its path.',
      '**Right:** make both wheels slower by the same factor, 0.22 / 0.32. The robot needs more time and drives the curve that was ordered.',
    ],
    `THE LIMIT (4 min)
Order: v = 0.20 m/s, omega = 1.5 rad/s, radius 0.133 m. Wheel speeds 0.08 and 0.32 m/s.
Cut off: (0.08, 0.22): v = 0.15, omega = 0.875, radius 0.171 m. 29 percent wider.
Scaled by 0.22 / 0.32 = 0.69: (0.055, 0.22): v = 0.1375 m/s, omega = 1.03, radius 0.133 m. The right curve, only slower.

THE SAME MISTAKE exists with drones and arms: when one motor reaches its limit, the direction of the whole movement changes, unless all of them are slowed down together.

QUESTION: "Is it sometimes better to keep the speed and give up the curve?" On an empty field perhaps. Between shelves never.

The program of six lines is in B1.G4.`,
  );
  await H.fig(s, G + 'B1_part1_topic1_speed_limit.gif', 'Animation: two robots get the same order. The one whose fast wheel is cut off drives a wider curve, the one with both wheels slowed stays on the ordered curve.', {
    key: 'First keep the **direction**, then the speed.',
    src: `Largest speed of the TurtleBot3: ${D.cite('tb3_manual')}. Own calculation.`,
  });
  D.deeper(s, 'B1.G4', 'The program');

  s = D.slide(
    'Text top',
    'You decide: five jobs, which base?',
    ['Two minutes in pairs. Name the base, and say why the others are worse.'],
    `CASES (6 min)
Accept every answer with a good reason. Do not show the next slide before the discussion.

Help for groups that are stuck: ask the four questions in the dark box, in this order. After the first two questions most bases are already out.`,
  );
  const IC = [];
  [
    ['Meals in a hospital', 'Long corridors, lifts, smooth floor, people everywhere.', md.MdLocalHospital],
    ['Assembling an aircraft', 'A platform of 5 tonnes, to be placed exactly under a wing.', md.MdFlight],
    ['Spraying fruit trees', 'Earth, stones, mud after rain, narrow turns at the end of the row.', md.MdAgriculture],
    ['Parcels in the city', 'On the road, 25 km/h, several kilometres.', md.MdLocalShipping],
    ['Robot football', 'Look at the ball, move sideways, turn at full speed.', md.MdSportsSoccer],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 3) * 4.12,
      y = 2.05 + Math.floor(i / 3) * 2.35;
    IC.push([r[2], x + 3.2, y + 1.47]);
    D.card(s, x, y, 3.89, 2.15);
    D.dot(s, x + 0.2, y + 0.2, 0.62, [X.S, X.T, X.OK, X.A, X.INK][i], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: x + 1.0, y: y + 0.2, w: 2.75, h: 0.62, fontSize: 18, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.22, y: y + 0.97, w: 3.5, h: 1.1, fontSize: 16 });
  });
  for (const q of IC) await D.icon(s, q[0], q[1], q[2], 0.5, 'B9C4CD', 'Icon');
  D.card(s, 8.84, 4.4, 3.89, 2.15, { fill: X.DK });
  D.txt(s, ['**For each job:**', '- What does the floor look like?', '- How narrow is it?', '- How fast, how heavy?', '- Is sideways needed?'], {
    x: 9.06, y: 4.4, w: 3.5, h: 2.15, fontSize: 16, color: X.W, valign: 'middle', paraSpaceAfter: 4,
  });

  s = D.slide(
    'Title only',
    'Five jobs: one possible answer',
    null,
    `ANSWERS (3 min)
Compare with the answers of the class. Another base with a good reason is as right as ours.

1. HOSPITAL: at the thresholds of the lifts the free wheels are the weak point. Put the driven wheels in the middle and springs under the free wheels.
2. AIRCRAFT WING: slow, perfect floor, energy does not matter.
3. ORCHARD: skid steer or tracks if the robot must turn at the end of the row. A car base if there is space, because it is gentler to the ground.
4. PARCELS: at 25 km/h a vehicle that turns by scratching its tyres over the road would wear them out and swing.
5. FOOTBALL: three or four omni wheels.

In all five cases the floor and the space decided, before anybody spoke about software.`,
  );
  D.table(
    s,
    [
      ['Job', 'Base', 'Why this one', 'Why not the others'],
      ['**1 Hospital**', 'Differential drive', 'Smooth floor, turns on the spot', 'A car needs too much space'],
      ['**2 Aircraft**', 'Mecanum or swerve', 'Moves by centimetres in every direction', 'Others have to manoeuvre'],
      ['**3 Orchard**', 'Skid steer or tracks', 'Grip in mud, turns between the rows', 'Rollers fill with earth'],
      ['**4 Parcels**', 'Car', 'Steady at 25 km/h, saves energy', 'Skid steer would wear out its tyres'],
      ['**5 Football**', 'Omni wheels', 'Sideways and turning at the same time', 'Two wheels must turn first'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.75, 2.6, 3.7, 4.08], fs: 16.5, rowH: [0.46, 0.76, 0.76, 0.76, 0.76, 0.76] },
  );
  D.txt(s, 'In every row the **floor** and the **space** decided first.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 19 });

  // ════════════════ B1.2
  D.section('B1.2 Odometry', 'B1.2');

  // animation: B1_part1_animations_openers_path_following_recording.py, part "o2"
  s = opener(
    'B1.2',
    'Where have I been?',
    ['The wheels count their turns. From these counts the robot calculates its way. This is a very cheap position sensor, and its error grows with every metre.'],
    'About 45 minutes',
    `Transition slide.
220 simulated robots receive exactly the same commands. All wheels make small random errors. At the beginning you see one robot. After some metres you see a cloud.

Ask: "What shape does the cloud have?" Long and narrow, across the direction of travel, and bent like a banana. We will see why.

The three steps of this topic: how the position is calculated, where the errors come from, and what can be done about them.`,
  );
  await D.fit(s, G + 'B1_part1_slide13_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a cloud of robots spreads out while all of them drive the same curve');

  // picture: B1_part1_pictures_odometry.py, part "counts"
  s = D.slide(
    'Text left',
    'Count the turns of the wheel',
    [
      'An **encoder** is a sensor on the motor that counts small steps of rotation. In the TurtleBot3 it counts 4,096 steps in one turn of the wheel.',
      'One turn moves the wheel forwards by its circumference: 2 × π × 33 mm = 207 mm.',
      'So one count is a twentieth of a millimetre, and 1,000 counts are 51 mm.',
      'This works only while the wheel **rolls and does not slip**. The encoder sees the turning of the wheel. It does not see the floor.',
    ],
    `FROM COUNTS TO MILLIMETRES (4 min)
207.3 mm / 4,096 = 0.0506 mm for one count. The 4,096 steps stand in the manual of the motor (XL430), the wheel radius of 33 mm in the robot description of the manufacturer.

ASK: "The wheel spins on ice. What does the encoder report?" A normal drive.

The number is very fine. That does not make the position exact: a radius that is wrong by 1 percent (a third of a millimetre!) makes every distance wrong by 1 percent, 10 cm in 10 metres. How finely a sensor counts and how right it is are two different things (A3.1: resolution and accuracy).

LET THE STUDENTS CALCULATE: a wheel with a radius of 5 cm and an encoder with 1,000 steps: 0.31 mm for one step.`,
  );
  await H.fig(s, A + 'B1_part1_topic2_counts.png', 'A wheel rolls once: 4,096 counts, 207 mm of floor. A thousand counts are 51 mm.', {
    key: 'Counts × 207 mm / 4,096 = the **distance** that the wheel has rolled.',
    src: `Encoder: ${D.cite('xl430_manual')}. Wheel radius: ${D.cite('turtlebot3')}.`,
  });

  // picture: B1_part1_pictures_odometry.py, part "step"
  s = D.slide(
    'Text left',
    'From two wheels to one small step',
    [
      'Many times per second the program asks: how far has each wheel rolled since the last time?',
      'The **mean** of the two distances is the distance that the robot moved. Their **difference**, divided by the distance between the wheels, is its turn.',
      'It adds this small step to the old position, along the direction that the robot had in the middle of the step: here 31.8°.',
      'Adding up small steps like this is called **odometry**.',
    ],
    `ODOMETRY BY HAND (6 min)
Do the example on the board. Left 1,000 counts: 50.6 mm. Right 1,200 counts: 60.7 mm. Distance between the wheels 160 mm.

Distance moved: 55.7 mm. Turn: (60.7 - 50.6) / 160 = 0.063 radians = 3.6 degrees.
Old position: x = 1.000 m, y = 2.000 m, direction 30 degrees.
Direction in the middle of the step: 30 + 1.8 = 31.8 degrees.
x = 1.000 + 0.0557 x cos(31.8) = 1.047 m. y = 2.000 + 0.0557 x sin(31.8) = 2.029 m. Direction 33.6 degrees.

(Cosine and sine of the direction say how much of the step goes along x and how much along y.)

The same idea has been used on ships for centuries: speed, compass and time give a new position on the chart. There it is called dead reckoning.

LINK TO MACHINE LEARNING: the new state is calculated from the old state and an input, as in a recurrent network. And like every such model it adds up its own errors.`,
  );
  await H.fig(s, A + 'B1_part1_topic2_step.png', 'One step of odometry: the left wheel rolls 50.6 mm, the right one 60.7 mm, the middle moves 55.7 mm and the robot turns by 3.6 degrees');
  D.table(
    s,
    [
      ['', 'x', 'y', 'Direction'],
      ['Before the step', '1.000 m', '2.000 m', '30.0°'],
      ['**After the step**', '**1.047 m**', '**2.029 m**', '**33.6°**'],
    ],
    { x: 5.7, y: 5.33, w: 7.03, colW: [2.4, 1.5, 1.5, 1.63], fs: 16, rowH: 0.42 },
  );
  D.deeper(s, 'B1.G4', 'The program');

  // picture: B1_part1_animations_omnidirectional_and_odometry.py, part "euler"
  s = D.slide(
    'Text left',
    'Large steps make their own error',
    [
      'The program calculates in straight pieces, so a circle becomes a polygon. With two steps per second it leaves this circle by 13 cm.',
      'Better: use the direction in the **middle** of the step, the old direction plus half of the turn. Then it is less than 1 cm.',
      'This error comes from the program. The errors on the next slides come from the world, and no formula removes them.',
    ],
    `STEPS (3 min)
The robot drives a circle with 0.5 m/s and 0.8 rad/s, so the radius is 0.625 m. Teal is the truth. Orange uses the OLD direction for each step.

Why does the polygon lie beside the circle? Each step starts in the old direction, so it goes a little too far outwards.

FOR PROGRAMMERS: there are errors of the method and errors of the measurement. Remove the first kind first.

In practice odometry often runs at 50 steps per second and more; then even the old direction is wrong by only half a centimetre on this circle. But messages are sometimes lost, and then one step is suddenly long.

B1.G4 shows the exact formula for a piece of a circle.`,
  );
  await H.fig(s, A + 'B1_part1_slide15_topic2_euler.png', 'A circle and the calculated polygon with two and with ten updates per second');
  D.table(
    s,
    [
      ['Largest distance from the circle', '2 per second', '10 per second'],
      ['Old direction for the whole step', '[[a|12.9 cm]]', '2.5 cm'],
      ['Direction in the middle of the step', '[[k|0.8 cm]]', '[[k|0.03 cm]]'],
    ],
    { x: 5.7, y: 4.85, w: 7.03, colW: [3.5, 1.75, 1.78], fs: 16, rowH: [0.45, 0.5, 0.5] },
  );
  src(s, 'Own calculation: circle with a radius of 0.625 m, driven at 0.5 m/s.', 5.7, 6.55, 7);

  // animation: B1_part1_animations_omnidirectional_and_odometry.py, part "umb"
  s = D.slide(
    'Text left',
    'Errors that are always the same',
    [
      'No robot is built exactly as it is drawn. One tyre is a little larger. The wheels stand 165 mm apart, and the program believes 160.',
      'Such errors are **systematic**: every drive is wrong in the same way. They can be measured and then corrected in the program. This is called **calibration**.',
      'A test: let the robot drive a square of 2 metres. It believes that it is back at the start. The distance to the real start shows the error.',
    ],
    `SYSTEMATIC ERRORS (4 min)
Left picture: the right wheel is 1 percent larger than the left one. The robot ends 66 cm beside the start when it drives to the left, and 74 cm when it drives to the right.
Right picture: the wheels are 3 percent farther apart than the program believes. Every corner is turned too little, by 2.6 degrees. The robot ends 26 cm beside the start.

The simulated robot has the measures of the TurtleBot3 (wheels 0.16 m apart). A robot with wheels farther apart would suffer less from a wheel that is 1 percent larger.

AIR PRESSURE: with rubber tyres the radius changes with load and pressure. A robot that is calibrated empty can be wrong when it is full.

The idea of the test comes from J. Borenstein and L. Feng, 1996. They used a square of 4 metres.`,
  );
  await H.fig(s, G + 'B1_part1_slide16_topic2_umb.gif', 'Animation: robots drive a square to the left and to the right, unequal wheels and a wrong wheel distance give different end points');
  big(s, 5.7, 5.15, 3.4, 'about 70 cm', 'beside the start: one wheel 1% larger', X.INK, 1.3);
  big(s, 9.33, 5.15, 3.4, '26 cm', 'beside the start: wheels 3% farther apart', X.INK, 1.3);
  src(s, `Own simulation. The test: ${D.cite('borenstein1996')}.`, 5.7, 6.55, 7);

  s = D.slide(
    'Text left',
    'Why the square is driven both ways',
    [
      'One square to the left does not show which fault the robot has. Two faults can even **hide each other** (last row).',
      'So the test is driven **in both directions**. From the end points one can calculate both faults.',
      'In the original experiments the error became at least ten times smaller.',
    ],
    `BOTH DIRECTIONS (4 min)
OUR EXAMPLE, computed: right wheel 1 percent larger, wheels 8.7 percent farther apart. Square of 2 m: end point 6 cm from the start to the left, 150 cm to the right.

WHY: to the left, the larger right wheel turns the robot too much and the larger distance turns it too little. The two errors cancel. To the right, both turn it in the same wrong way.

THE METHOD is called UMBmark (University of Michigan Benchmark). The authors drove a 4 m x 4 m square five times in each direction, slowly, to avoid slip. In their first experiment the error went from 317 mm to 21 mm. Over eight experiments it became 10 to 22 times smaller.

WITH A REAL ROBOT: it drives by itself and sees nobody. Mark a free area that is larger than the square. Nobody stands or sits in it, and nobody reaches into it while the robot can move. Somebody stands ready at the stop button; this is an additional measure and does not replace the free area.

A GENERAL RULE for tests: a test with only one kind of movement can hide a fault.

GO DEEPER: B1.G5 has the formulas and a complete example with numbers.`,
  );
  D.table(
    s,
    [
      ['The fault', 'Square to the left', 'Square to the right'],
      ['Right wheel 1% larger', '66 cm off', '74 cm off'],
      ['Wheels 3% farther apart', '26 cm off', '26 cm off'],
      ['**Both faults together**', '[[k|6 cm off]]', '[[a|150 cm off]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.9, 2.05, 2.08], fs: 17, rowH: [0.5, 0.68, 0.68, 0.68] },
  );
  D.txt(s, 'Square of 2 m. Last row: wheels 8.7% farther apart.', { x: 5.7, y: 4.0, w: 7.03, h: 0.35, fontSize: 14, color: X.G });
  big(s, 5.7, 4.5, 3.4, '317 mm', 'before the calibration', X.A, 1.3);
  big(s, 9.33, 4.5, 3.4, '21 mm', 'after it', X.OK, 1.3);
  src(s, `Table: own simulation. 317 and 21 mm: ${D.cite('borenstein1996')}, square of 4 m.`, 5.7, 6.0, 7);
  D.deeper(s, 'B1.G5', 'Calibration in numbers');

  // animation: B1_part1_animations_omnidirectional_and_odometry.py, part "cloud"
  s = D.slide(
    'Text left',
    'Errors that are different every time',
    [
      'Some errors remain after calibration: from small stones, joints between tiles, a little slip. These errors are **random**.',
      'In the simulation 400 robots get the same command: 8 metres straight on. They end up far apart to the side, and close together along the way.',
      'So odometry should not only say “I am here”. It should add **how unsure** it is. C3 and C4 use this.',
    ],
    `RANDOM ERRORS (4 min)
The numbers: after 8 m the spread is 64 cm to the side and 5 cm along the way. The spread here is the standard deviation: about two thirds of the robots lie within plus or minus this distance of the middle.

WHY A BANANA: every robot has driven about the same distance, but in a slightly different direction. So all of them lie near a circle around the start.

THE SIZE OF THE RANDOM ERROR is our own choice for the simulation: 5.5 mm for each wheel after one metre, growing with the square root of the distance. On a good floor a real robot is better, on gravel it is worse.

IN PRACTICE: in ROS every odometry message has a field for the uncertainty (the covariance, B1.G4). Look at what your robot writes there. Zeros or invented numbers mislead every program that uses them.

LINK TO MACHINE LEARNING: a network that predicts one number and does not say how sure it is has the same problem.`,
  );
  await H.fig(s, G + 'B1_part1_slide17_topic2_cloud.gif', 'Animation: 400 simulated robots drive straight on and spread out into a banana-shaped cloud');
  big(s, 5.7, 4.75, 3.4, '± 64 cm', 'to the side, after 8 metres', X.A, 1.5);
  big(s, 9.33, 4.75, 3.4, '± 5 cm', 'along the way', X.T, 1.5);
  src(s, 'Own simulation. The size of the random errors was chosen for this example.', 5.7, 6.4, 7);
  D.deeper(s, 'B1.G4', 'How the cloud grows');

  // picture: B1_part1_pictures_odometry.py, part "triangle"
  s = D.slide(
    'Text left',
    'A small turn becomes a large distance',
    [
      'Why does the cloud spread to the side? Because of the **direction**.',
      'A robot that is turned by only 2° at the beginning leaves its line more and more. After 10 metres it is 35 cm beside it. An error of 1% in the distance makes only 10 cm.',
      'So a better sensor for the **direction** usually helps more than a better sensor for the distance.',
      'This is why many robots carry a gyroscope, the chip that measures turning (A3).',
    ],
    `DIRECTION FIRST (4 min)
RULE OF THUMB: error to the side = distance x error of the direction in radians. 2 degrees = 0.035 radians. 10 m x 0.035 = 0.35 m.

Both errors on the slide grow with the distance. 1 percent in the distance is a wheel radius that is wrong by a third of a millimetre. 2 degrees is about the width of a thumb at the end of a stretched arm.

LET THE STUDENTS CALCULATE: 1 degree over 100 metres. 100 x 0.0175 = 1.75 m.

The rule is for an error that is there from the beginning. When the direction becomes wrong little by little, the error to the side is smaller, but it still grows faster than the distance. B1.G4 has the formula.

DEMONSTRATION: everybody stays seated, closes the eyes, points to the door, opens the eyes. Most people are wrong by some degrees. At the door this is half a metre.`,
  );
  await H.fig(s, A + 'B1_part1_topic2_small_turn.png', 'A robot whose direction is wrong by 2 degrees is 9 cm beside its line after 2.5 m, 17 cm after 5 m and 35 cm after 10 m');
  D.card(s, 5.7, 4.45, 7.03, 1.0);
  D.eq(s, 'B1_part1_eq_side', 5.85, 4.45, { fs: 21, w: 6.73, h: 1.0 });
  D.card(s, 5.7, 5.6, 7.03, 1.0);
  D.eq(s, 'B1_part1_eq_sidenum', 5.85, 5.6, { fs: 21, w: 6.73, h: 1.0 });

  s = D.slide(
    'Title only',
    'When the wheel slips',
    null,
    `SLIP (4 min)
The errors of the last slides grow slowly. A slip comes at once and is large.

Go through the rows. For each one ask: "How could the robot notice it?" The answer is the same in every row: with a second sensor that does not count the turns of the wheels.

THE CARPET: the fibres lie in one direction, like grass, and carry the robot a little to the side.

LIFTED BY A HAND (with a real robot only when its power is disconnected, because the wheels could start): called the kidnapped robot problem. The wheels stand still, the world changes. Odometry can never notice it.

A FAMOUS EXAMPLE: NASA's Mars rovers Spirit and Opportunity compared camera pictures to measure how much they slipped in the sand. This is called visual odometry and comes in C3.

A robot with more wheels than it needs can sometimes see from the wheels alone that something is wrong, because they contradict each other (B1.G1). When all wheels slip in the same way, they do not.

The numbers in the table are examples, chosen for this slide.`,
  );
  D.table(
    s,
    [
      ['What happens', 'The wheels say', 'The truth', 'Who notices it?'],
      ['**Fast start on a wet floor**', '30 cm driven', '10 cm, the wheels spin', 'Camera, laser scanner'],
      ['**Robot pushes against a door**', 'It is driving', 'It stands', 'Motor current, laser scanner'],
      ['**Tracks in a curve**', 'Turned by 90°', 'Turned by 60°', 'Gyroscope'],
      ['**Thick carpet**', 'Straight on', 'It drifts to one side', 'Camera, laser scanner'],
      ['**Somebody lifts the robot**', 'Nothing has happened', 'It is in another room', 'Accelerometer'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.3, 2.5, 3.5, 2.83], fs: 17, rowH: [0.48, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.txt(s, '**The encoder of a slipping wheel looks normal.** Compare it with a sensor that does not count turns.', { x: 0.6, y: 5.6, w: 12.1, h: 0.5, fontSize: 20 });
  src(s, `Slip measured with cameras on Mars: ${D.cite('maimone2007')}. Numbers: examples.`, 0.6, 6.3);
  D.deeper(s, 'B1.G6', 'Slip under the wheel');

  // chart: B1_part1_chart_data.py, key "slip"
  s = D.slide(
    'Text left',
    'A second sensor finds the slip',
    [
      'A robot on tracks turns on the spot. For a second it stands on a wet place, and the tracks slip.',
      'From the turns of the tracks the program calculates 90°. The **gyroscope** measures the turning of the body: 61°. The difference is slip.',
      'Here the program should believe the gyroscope. On a slow, straight drive the wheels are better, because a gyroscope reports a small turning rate even when it stands still.',
      'Combining sensors by their strengths is called **sensor fusion** (C3).',
    ],
    `TWO WITNESSES (3 min)
Simulated example: the tracks turn as if the body turned at 45 degrees per second, from 0.4 to 2.4 s. Between 1.0 and 1.9 s the tracks stand on a wet place, and the body turns at only a quarter of this rate. The gyroscope has a small constant error (bias) and noise, so it shows 61 and not 60 degrees at the end.

ASK: "Where in the chart do you see the slip?" Where the two curves have a different slope.

ASK: "What would you do in the program when the two sensors disagree by 29 degrees?" Trust the gyroscope for the direction, and remember that slip has happened: the distance from the wheels is doubtful too.

A robot on tracks slips a little in every curve, also on a dry floor. This part is nearly the same every time and can be calibrated (B1.G6).`,
  );
  lines(
    s,
    J.slip.t,
    [
      ['Calculated from the tracks', J.slip.wheels, 'a'],
      ['Measured by the gyroscope', J.slip.gyro, 't'],
    ],
    5.7, 1.35, 7.03, 4.3,
    { title: 'Angle turned, in degrees', xt: 'Time (s)', xu: 0.5, x1: 3, lo: 0, hi: 100, unit: 20, alt: 'Line chart: the tracks report a turn of 90 degrees in three seconds, the gyroscope 61 degrees' },
  );
  D.card(s, 5.7, 5.75, 7.03, 0.75);
  D.txt(s, 'Never test a sensor only against itself.', { x: 5.95, y: 5.75, w: 6.55, h: 0.75, fontSize: 19, bold: true, valign: 'middle' });
  src(s, 'Own simulation.', 5.7, 6.62, 2);
  D.deeper(s, 'B1.G6', 'Slip under the wheel');

  // chart: B1_part1_chart_data.py, key "fix"
  s = D.slide(
    'Text left',
    'Look at the world from time to time',
    [
      'Three ways to know the position, over 60 metres. The curves show the typical error of 300 simulated robots.',
      '**Wheels alone:** up to 4.6 m.',
      '**Direction from a gyroscope:** up to 1.7 m.',
      '**Plus a known object every 10 metres**, for example a door or a marker: up to 0.35 m.',
      'The first two errors grow **without limit**. The third is cut back at every object. A known object like this is called a **landmark**.',
    ],
    `IMPROVING ODOMETRY (4 min)
The simulation: 300 robots, 60 metres with curves. Wheel sizes with 0.3 percent error, random errors at each wheel, gyroscope with a remaining bias of 0.2 degrees per second. Landmark every 10 m, seen with an error of 5 cm and 1 degree. The chart shows the root mean square over all robots, a kind of average in which large errors count more. It is not a limit: the worst single robot was wrong by 10.8 m with wheels, 5.5 m with the gyroscope and 1.2 m with landmarks.

Ask before you show the green curve: "How will the curve look if the robot recognises a door every 10 metres?" Let somebody draw it on the board.

WHY DO THE CURVES GO UP AND DOWN? The path swings to the left and to the right. A wrong direction carries the robot away on one half and partly back on the other.

Between two landmarks the green curve grows too. It uses the same odometry. The better the odometry, the fewer landmarks are needed.

HOW ARE THE TWO MIXED? If the landmark says 3 m and the odometry says 3.4 m, the answer depends on how sure each one is. This is the Kalman filter (C3.3).`,
  );
  lines(
    s,
    J.fix.s,
    [
      ['Wheels alone', J.fix.w, 'a'],
      ['Wheels and gyroscope', J.fix.g, 't'],
      ['… and a landmark every 10 m', J.fix.l, 'k'],
    ],
    5.7, 1.35, 7.03, 5.1,
    {
      title: 'Typical error of the position in metres', xt: 'Distance driven (m)', xu: 10, xf: '0', x1: 60, lo: 0, hi: 5, unit: 1,
      alt: 'Line chart: the error with wheels alone grows to 4.6 m, with a gyroscope to 1.7 m, with landmarks to at most 0.35 m',
    },
  );
  src(s, 'Own simulation. Typical error: root mean square over 300 robots.', 5.7, 6.55, 7);

  // animation: B1_part1_pictures_odometry.py, part "positions"
  s = D.slide(
    'Text left',
    'A corrected position jumps',
    [
      'The teal robot is the real one. The orange one is where the **wheel counts** place it. The green one is corrected at every mark on the floor.',
      'At a mark the green position **jumps**, here by 4 to 33 cm. The real robot has not moved in that moment.',
      'A program that steers with the green position suddenly sees a large error, and jerks the wheels.',
      'The orange position never jumps. But after 32 metres it is wrong by almost a metre.',
    ],
    `THE JUMP (3 min)
One simulated robot with the measures of the TurtleBot3, two rounds of 16 m, a mark every 4 m. Its odometry has a small systematic error (one wheel 0.3 percent larger) and random errors. At each mark the position and the direction are corrected; the mark itself is seen with a small error.

The jumps in this run: 8, 33, 4, 22, 28, 6, 19 and 15 cm.

ASK: "Which of the two positions would you use to steer? Which one to find the kitchen?" The next slide answers.`,
  );
  await H.fig(s, G + 'B1_part1_topic2_two_positions.gif', 'Animation: a robot drives two rounds. The position from the wheels drifts away smoothly, the corrected position jumps back to the real robot at every mark.', {
    key: 'The robot did not jump. **Its knowledge jumped.**',
    src: 'Own simulation: 32 metres, a mark every 4 metres.',
  });

  s = D.slide(
    'Text left',
    'Two positions: odom and map',
    [
      'Robots therefore keep **two positions at the same time**. In ROS, the common robot software, they belong to two frames, **odom** and **map**.',
      'The first is smooth and drifts away. The second jumps at each correction.',
    ],
    `ODOM AND MAP (4 min)
This convention is written down in the ROS document REP 105. Strictly, "odom" and "map" are names of coordinate frames: the same robot has one position in each of them. There the frames form a chain: map -> odom -> base_link (the robot). The robot moves smoothly in "odom". When a landmark is seen, the robot stays where it is in "odom", and the whole frame "odom" is shifted inside "map".

QUESTION: "An obstacle was seen two seconds ago, 1 metre in front of the robot. In which of the two do you store it?" In odom. For a short time it is more exact than the map, because no jump can come in between.
"And the position of the charging station?" In map.

This slide prepares C1.2 (frames in ROS 2) and C4 (maps).`,
  );
  D.table(
    s,
    [
      ['', '[[a|odom]]', '[[k|map]]'],
      ['Where it comes from', 'Wheels, often with a gyroscope', 'Odometry, corrected with the world'],
      ['How it moves', 'Smoothly', 'In jumps'],
      ['Its error', 'Grows without limit', 'Small while landmarks are seen'],
      ['Use it for', '**Steering, braking**', '**Planning, finding rooms**'],
      ['Example', '“1 metre ahead is a box”', '“The charging station is here”'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.83, 2.45, 2.75], fs: 16, rowH: [0.5, 0.78, 0.65, 0.65, 0.65, 0.78] },
  );
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  D.txt(s, 'For the next metre trust **odom**. For the next room trust **map**.', { x: 5.95, y: 5.6, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });
  src(s, `Convention: ${D.cite('rep105')}.`, 5.7, 6.55, 7);

  // ════════════════ B1.7
  D.section('B1.7 Path following', 'B1.7');

  // animation: B1_part1_animations_openers_path_following_recording.py, part "o7"
  s = opener(
    'B1.7',
    'How do I stay on the path?',
    ['The path is known and the position is known. Now the robot has to steer. One good answer is known from cycling: look ahead.'],
    'About 65 minutes',
    `Transition slide.
A robot drives endlessly around a course. The yellow point always runs a little in front of it.

Ask: "Where do you look when you ride a bicycle?" At a point some metres ahead, not at the front wheel. When you ride faster, you look farther.

The numbers jump from B1.2 to B1.7 because legs, propellers, fins and robots with an arm (B1.3 to B1.6) are in part 2.

HOW THIS TOPIC GOES: what is the error (three slides), steering (six slides), speed (two slides), two other methods (four slides), choosing and repairing (two slides).`,
  );
  await D.fit(s, G + 'B1_part1_slide21_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot follows a closed path by steering towards a yellow point ahead of it');

  s = D.slide(
    'Text left',
    'Two errors: distance and direction',
    [
      'The robot should drive along the green path. Two numbers say how well it does this.',
      '**e** is the distance to the path. **ψ** (psi) is the difference between the direction of the path and the direction of the robot.',
      'Both are needed. A robot that stands exactly on the path but points across it has e = 0, and leaves the path in the next moment.',
      'In this lecture both are positive when the robot must steer to the **left**, as in the picture.',
    ],
    `TWO ERRORS (3 min)
Let a student stand on a joint between two floor tiles, facing along it: both errors are zero. Then turn the student by 45 degrees: the distance is zero, and one step later it is not.

THE SIGN is a convention, and every book chooses its own. Here: e is how far the path lies to the left of the robot, psi is the direction of the path minus the direction of the robot. In the picture both are positive: the path lies to the left, and it points more to the left than the robot does.

A program that mixes two conventions steers away from the path. This is a common first bug.

ATTENTION: the control panel of this week's exercise shows the distance the other way round. There, above 0 means that the ROBOT is left of the line.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 5.2);
    const cx = 7.6, cy = 4.35, a = (28 * Math.PI) / 180, L0 = 3.7;
    s.addShape(S.line, { x: 6.0, y: 2.35, w: 6.4, h: 0, line: { color: 'A9D8BB', width: 10 }, objectName: 'Path' });
    D.txt(s, 'the path', { x: 10.6, y: 1.85, w: 1.8, h: 0.35, fontSize: 17, color: X.OK, bold: true, align: 'right' });
    s.addShape(S.line, { x: cx, y: 2.43, w: 0, h: cy - 2.43, line: { color: X.A, width: 4 }, objectName: 'e' });
    D.txt(s, '**e**  distance', { x: 5.85, y: 3.05, w: 1.6, h: 0.4, fontSize: 18, color: X.A, align: 'right' });
    s.addShape(S.line, { x: cx, y: cy, w: L0, h: 0, line: { color: '9AA7B2', width: 2, dashType: 'dash' }, objectName: 'Direction of the path' });
    D.txt(s, 'direction of the path', { x: 9.6, y: 3.92, w: 2.9, h: 0.35, fontSize: 15, color: X.G });
    s.addShape(S.line, { x: cx, y: cy, w: L0 * 0.8, h: L0 * 0.8 * Math.tan(a), line: { color: X.T, width: 3.5, endArrowType: 'triangle' }, objectName: 'Direction of the robot' });
    s.addShape(S.arc, { x: cx - 2.0, y: cy - 2.0, w: 4.0, h: 4.0, angleRange: [0, 28], line: { color: X.T, width: 3 }, objectName: 'psi' });
    D.txt(s, '**ψ**  difference of direction', { x: 9.75, y: 4.62, w: 2.95, h: 0.4, fontSize: 17, color: X.T });
    s.addShape(S.roundRect, { x: cx - 0.62, y: cy - 0.42, w: 1.24, h: 0.84, rectRadius: 0.2, rotate: 28, fill: { color: X.S }, objectName: 'Robot' });
    [-0.5, 0.5].forEach((q) => {
      const px = cx - q * Math.sin(a), py = cy + q * Math.cos(a);
      s.addShape(S.roundRect, { x: px - 0.24, y: py - 0.08, w: 0.48, h: 0.16, rectRadius: 0.04, rotate: 28, fill: { color: X.INK }, objectName: 'Wheel' });
    });
  }

  s = D.slide(
    'Text left',
    'Path or trajectory?',
    [
      'Wheeled robots mostly follow a **path**. If the robot has to wait, it goes on later.',
      'With a **trajectory** it would have to race to catch up. Trajectories are needed where several movements must fit together in time.',
      'Today we follow paths. The steering rules of today **see no people**. Stopping for a person is the job of a separate protective device (E3).',
    ],
    `PATH AND TRAJECTORY (3 min)
WHO STOPS FOR A PERSON? Not the path follower. It knows a line and a position, nothing else. A robot that drives among people needs a separate protective function, for example a safety laser scanner that stops the motors, with a zone that fits the speed (E3). A low speed alone protects nobody.

ASK: "Tram or taxi? Which one follows a trajectory?" The tram has a timetable. The taxi follows a path.

A path can be turned into a trajectory by adding a speed for each place. We do this two slides before the race in the desert ("Brake before the bend"). Where the path comes from is the topic of C5.

What the controller gets: the path as a list of points, and the present position. What it must deliver, many times per second: how strongly to turn, and how fast to drive. In this lecture we first look only at the turning.`,
  );
  rows(
    s,
    [
      ['Path', '**Only where:** “drive along this line”. A robot in a hospital, a tractor on a field.', X.S],
      ['Trajectory', '**Where and when:** “at 10:00:03 you are here”. A show with many drones, an arm beside a conveyor belt.', X.T],
      ['The task', 'Given: path and position. Wanted, many times per second: how strongly to turn, how fast to drive.', X.A],
    ],
    5.7, 1.35, 7.03, 1.55, 0.2, 1.85,
    { f1: 19, f2: 17 },
  );

  // animation: B1_part1_pictures_path_following.py, part "past"
  s = D.slide(
    'Text left',
    'The robot sees the past',
    [
      'A camera takes a picture, a program searches in it, a message travels to the controller. All this takes time. When the position arrives, it is already **old**.',
      'In our exercise it is 0.15 seconds old. At 0.4 m/s the robot is then 6 cm farther than its program believes. At 1.0 m/s it is 15 cm.',
      'This time is called the **delay**. It makes a robot swing, and it hurts more when the robot is fast.',
    ],
    `DELAY (3 min)
Way during the delay = speed x delay. 0.4 x 0.15 = 0.06 m. 1.0 x 0.15 = 0.15 m.

DEMONSTRATION, only on a free floor without steps: one student walks slowly along a line with closed eyes. A second one walks beside and holds the arm. A third one gives commands, "left", "right", but always waits a second before speaking. The walk becomes a wave.

The same effect is known from a shower with a long pipe: the water becomes warm only some seconds after you turn the tap, so you turn too far, and then too far back. A2 part 2 and A6 look at delay in control loops.

In the exercise the delay is one of the five numbers. One experiment switches it off.`,
  );
  await H.fig(s, G + 'B1_part1_topic7_old_position.gif', 'Animation: a slow and a fast robot. The program believes that the robot is where it was 0.15 s ago: 6 cm behind at 0.4 m/s, 15 cm behind at 1.0 m/s.');
  D.card(s, 5.7, 4.75, 7.03, 1.0);
  D.txt(s, 'way during the delay = [[a|speed]] × [[t|delay]]', { x: 5.95, y: 4.75, w: 6.55, h: 1.0, fontSize: 22, bold: true, valign: 'middle', align: 'center' });
  D.txt(s, '0.4 m/s × 0.15 s = 6 cm        1.0 m/s × 0.15 s = 15 cm', { x: 5.7, y: 5.95, w: 7.03, h: 0.4, fontSize: 17, align: 'center' });

  // animation: B1_part1_animations_openers_path_following_recording.py, part "pctl"
  s = D.slide(
    'Text left',
    'First attempt: react to the distance',
    [
      'Too far to the right? Steer to the left. We try this in three ways.',
      '**Full left or full right:** the robot swings more and more.',
      '**In proportion to the distance:** softer, but it swings too, even without a delay. On the line the distance is zero, so the order is “straight on”. But the robot still **points across the line** and drives over it.',
      '**Steering to a point ahead:** the robot turns back before it reaches the line, and settles.',
    ],
    `STEERING BY DISTANCE (4 min)
Three robots start in the same place. All of them get their position 0.15 seconds late.

TWO REASONS for the swinging of the second robot. The first is on the slide and needs no delay: the distance says nothing about the direction. The second is the delay: in the animation the robot crosses the line while its program still sees it beside the line and still orders a turn. So the order reaches zero too late, and the swings grow.

LIKE A MASS ON A SPRING: the distance to the line is the position, the direction is the speed. A controller that uses only the distance is a spring without a damper. With delay the swinging even grows.

HOW COULD ONE REPAIR THE SECOND ONE? Add the direction as a second term. This works well for a line-following robot at constant speed (it is the D in PID, A2 part 2). But then there are two or three numbers, and they must be tuned again for each speed.

The third robot needs only one number, in metres, and everybody understands it: how far ahead do I look?

DEMONSTRATION: walk along a joint between the floor tiles while looking down at your toes. Then once more with your eyes three metres ahead.`,
  );
  await H.fig(s, G + 'B1_part1_slide23_topic7_pctl.gif', 'Animation: three robots return to a line, two of them swing around it more and more, the third one settles', {
    key: 'The distance says where you are. It does not say **where you are going**.',
  });

  // animation: B1_part1_animations_openers_path_following_recording.py, part "pp"
  s = D.slide(
    'Text left',
    'Pure pursuit: chase a point',
    [
      'Draw a circle around the robot. Its radius is the **lookahead**. Where the path leaves this circle lies the **goal point**.',
      'Drive on the **arc** that leads from the robot to this point. It is an arc and not a straight line, because the robot can only leave in the direction in which it points.',
      'A moment later the robot and the point have both moved. The program calculates a new arc. It never reaches the point.',
      'This method is called **pure pursuit**.',
    ],
    `PURE PURSUIT (4 min)
Watch the three elements in the animation: the grey circle (lookahead), the yellow point (goal point), the dashed arc (what would happen if the program did not calculate again).

The arc has two conditions: it starts in the direction of the robot, and it goes through the yellow point. Exactly one circle does both. (If the point lies straight ahead, the arc is a straight line.)

HOW OFTEN: in the exercise the arc is calculated 100 times per second.

HISTORY: used at Carnegie Mellon University in the 1980s on the outdoor vehicle Terragator, later on the NavLab cars. The report by R. Craig Coulter (1992) is short and easy to read. He says that the method was found by thinking about how a driver looks at a spot on the road ahead.

FOR THE PROGRAMMER: do not search the nearest point on the whole path, only near the last one. Otherwise the robot jumps to another part when the path comes back close by. At the end of the path no point lies far enough ahead. The exercise then prolongs the last line by one lookahead, and stops when the robot crosses the end of the path. So near the end the goal point can be almost two lookaheads away. The formula on the next slide needs the REAL distance to the goal point, not the lookahead that was set.

AND THE GOAL MUST LIE AHEAD. If the robot points the wrong way, the goal can lie exactly behind it. Then y = 0 and the formula says "straight on". A program for a real robot checks this first, and turns on the spot (B1.G7).`,
  );
  await H.fig(s, G + 'B1_part1_slide24_topic7_pp.gif', 'Animation: a robot follows a closed path, a circle shows the lookahead distance, a dashed arc leads to the goal point', {
    key: '**Plan far, drive a little, plan again.** MPPI does the same with a thousand plans.',
    src: `Method and history: ${D.cite('coulter1992')}.`,
  });

  // picture: B1_part1_pictures_path_following.py, part "arc"
  s = D.slide(
    'Text left',
    'One formula gives the curve',
    [
      'Look at the goal point from the robot. **y** says how far it lies to the left, the lookahead **L** how far away.',
      'The formula gives the **curvature** κ (kappa) of the arc. Curvature is one divided by the radius: large means a tight curve.',
      'With y = 10 cm and L = 50 cm the curvature is 0.8 per metre, a radius of 1.25 m.',
      'Speed times curvature is the turning rate: 0.4 m/s × 0.8 = 0.32 radians per second.',
      'On the right y is negative: the robot turns right.',
    ],
    `THE FORMULA (5 min)
WORKED EXAMPLE: 2 x 0.10 / 0.50^2 = 0.2 / 0.25 = 0.8 per metre. Radius 1 / 0.8 = 1.25 m.
Turning rate = speed x curvature, omega = v x kappa: at 0.4 m/s it is 0.32 rad/s, 18 degrees per second. This is the order from B1.1, and the formulas there turn it into two wheel speeds.

LOOK AT L SQUARED: with half the lookahead the same y gives four times the curvature. A robot with a short lookahead reacts strongly to small errors.

A y of zero gives curvature zero: straight on. The formula needs no special cases.

FOR A CAR, turn the curvature into a steering angle with the formula from B1.1: tan(delta) = wheelbase x curvature.

GO DEEPER: B1.G7 has the derivation in one line, and the program.`,
  );
  await H.fig(s, A + 'B1_part1_topic7_arc.png', 'A robot, its goal point 50 cm away and 10 cm to the left, and the arc with a radius of 1.25 m that leads there');
  H.formula(s, 'B1_part1_eq_pp', ['[[a|κ]]  curvature of the arc', '[[s|y]]  how far the goal lies to the left', '[[t|L]]  lookahead'], 5.7, 5.15, 7.03, 1.45, { fs: 28, split: 2.9, size: 17 });
  D.deeper(s, 'B1.G7', 'Derivation and program');

  // animation: B1_part1_animations_openers_path_following_recording.py, part "look"
  s = D.slide(
    'Text left',
    'The one number that decides',
    [
      'Three robots, the same path, the same program. Only the lookahead is different.',
      '**10 cm:** it corrects too strongly and swings around the line.',
      '**80 cm:** it is calm and cuts the corners, because its goal point already lies behind the corner. Between shelves this can be an accident.',
      '**30 cm:** good for this robot, at this speed.',
      'Seen as time, the short one looks ahead only 0.25 s. Its position is already 0.15 s old.',
    ],
    `LOOKAHEAD (5 min)
This is the main slide of B1.7.

ASK BEFORE THE ANIMATION: "What happens with a very small lookahead? With a very large one?"

Speed 0.4 m/s, position 0.15 s old. Largest errors: 9 cm with L = 0.10 m, 4 cm with L = 0.30 m, 27 cm with L = 0.80 m. The first robot loses so much way by its swinging that it needs 45 seconds to the end, almost twice as long as the second one. This is a simple simulation without mass and tyres. In Webots, where the robot has both, the robot with 10 cm loses the path completely: experiment 2 of the exercise.

FROM METRES TO SECONDS: 0.10 / 0.4 = 0.25 s, 0.30 / 0.4 = 0.75 s, 0.80 / 0.4 = 2 s.

WHY DOES IT CUT THE CORNER? The arc leads to a point behind the corner. The corner itself does not appear in the formula.

IN NARROW PLACES a robot must look only a short way ahead, and so it must drive slowly.`,
  );
  await H.fig(s, G + 'B1_part1_slide26_topic7_look.gif', 'Animation: three robots with lookahead distances of 10, 30 and 80 cm follow the same path');
  big(s, 5.7, 5.0, 2.25, '0.25 s', 'ahead: hardly more than the delay', X.A, 1.45);
  big(s, 8.09, 5.0, 2.25, '0.75 s', 'ahead: enough time to react', X.OK, 1.45);
  big(s, 10.48, 5.0, 2.25, '2 s', 'ahead: the corner is missed', X.T, 1.45);
  src(s, 'Own simulation at 0.4 m/s, position 0.15 s old.', 5.7, 6.55, 7);

  // chart: B1_part1_chart_data.py, key "look"
  s = D.slide(
    'Text left',
    'Faster means: look farther',
    [
      'Every point of these curves is one complete drive in the simulation. Low is good.',
      'Each curve has a valley. Left of it the robot swings, right of it the robot cuts the corners.',
      'At 0.4 m/s the best lookahead is about 20 cm. At 0.8 m/s it is about 43 cm.',
      'So a lookahead that was tuned at one speed is **wrong at another speed**. And even the best value is less exact when the robot drives fast.',
    ],
    `LOOKAHEAD AND SPEED (4 min)
Same simple simulation as before: position 0.15 s old, limited motors, path of the exercise. Average distance to the path.

Best values: 0.4 m/s: 0.21 m, average error 0.2 cm. 0.6 m/s: 0.32 m, 0.7 cm. 0.8 m/s: 0.43 m, 1.3 cm.
At 0.8 m/s with a lookahead of 10 cm the robot loses the path, so the orange curve begins at 12 cm.

LET THE STUDENTS READ THE CHART: "Which lookahead do you take when the robot drives sometimes 0.4 and sometimes 0.8 m/s?" None is good for both. The next slide has the answer.

LINK TO MACHINE LEARNING: again a curve with a valley, like overfitting and underfitting. Too short: it reacts to everything. Too long: it ignores the details.`,
  );
  {
    const k = J.look.L.length;
    lines(
      s,
      J.look.L.slice(0, k),
      [
        ['0.4 m/s', J.look.v4, 's'],
        ['0.6 m/s', J.look.v6, 't'],
        ['0.8 m/s', J.look.v8, 'a'],
      ],
      5.7, 1.35, 7.03, 5.1,
      { title: 'Average distance to the path in centimetres', xt: 'Lookahead in metres', xu: 0.1, x0: 0.1, x1: 0.8, lo: 0, hi: 12, unit: 2, alt: 'Line chart: error against lookahead for three speeds. The best lookahead is 0.21 m at 0.4 m/s, 0.32 m at 0.6 m/s and 0.43 m at 0.8 m/s.' },
    );
    src(s, 'Own simulation on the path of the exercise, position 0.15 s old.', 5.7, 6.55, 7);
  }

  s = D.slide(
    'Text left',
    'Think in seconds, not in metres',
    [
      'The simulation again, now with the lookahead chosen in **seconds**. The robot looks as far ahead as it drives in this time.',
      'Now all three valleys lie at the same place, a little above half a second.',
      'So store the lookahead as a **time**. The program multiplies it by the present speed and adds a small fixed length for very slow driving.',
      'The pure pursuit controller of the ROS 2 navigation software can do this, too.',
    ],
    `THE RULE (4 min)
THE CHART is a new set of drives with the same robot and the same path: for each time on the axis, lookahead = time x speed. The best values of the last slide say the same: 0.21 m / 0.4 m/s = 0.53 s. 0.32 / 0.6 = 0.53 s. 0.43 / 0.8 = 0.54 s.

WHERE DOES THIS TIME COME FROM? From the delay and from the motors. With a longer delay the valley moves to the right. B1.G7 shows the limit: with a delay of 0.15 s a lookahead below 0.29 s cannot be stable on a straight line, even with perfect motors.

In the exercise: lookahead = LOOKAHEAD + LOOKAHEAD_TIME x speed.

IN NAV2, the navigation software of ROS 2, the controller is called "regulated pure pursuit". As delivered (December 2026) it uses a fixed lookahead of 0.6 m. When the setting for a lookahead that grows with the speed is switched on, it is speed x 1.5 seconds, between 0.3 and 0.9 m. It also reduces the speed in curves and near obstacles.

START VALUE for your own robot: half a second to one second, then measure.`,
  );
  lines(
    s,
    J.look.T,
    [
      ['0.4 m/s', J.look.v4t, 's'],
      ['0.6 m/s', J.look.v6t, 't'],
      ['0.8 m/s', J.look.v8t, 'a'],
    ],
    5.7, 1.35, 7.03, 3.95,
    { title: 'Average distance to the path in centimetres', xt: 'Lookahead in seconds', xu: 0.2, x0: 0.1, x1: 1.7, lo: 0, hi: 12, unit: 2, alt: 'Line chart: new drives with the lookahead chosen as a time. All three curves have their valley a little above half a second.' },
  );
  H.formula(s, 'B1_part1_eq_look', ['[[s|t]]  about half a second to one second', '**v**  present speed, **L₀**  a few centimetres'], 5.7, 5.4, 7.03, 1.05, { fs: 26, split: 2.9, size: 16 });
  src(s, `Own simulation. Controller with a lookahead time: ${D.cite('nav2_rpp')}.`, 5.7, 6.55, 7);
  D.deeper(s, 'B1.G7', 'Why the delay sets it');

  // picture: B1_part1_pictures_path_following.py, part "bends"
  s = D.slide(
    'Text left',
    'Every bend has a highest speed',
    [
      'In a bend the floor must push the robot to the side. The faster it drives and the tighter the bend, the stronger this push must be.',
      'Too much, and the wheels slide, a tall robot tips over, or the coffee spills.',
      'So choose a limit for this push, here a gentle a = 0.5 m/s². Then every radius R has its highest speed.',
      '**Twice the speed needs four times the push.**',
    ],
    `SPEED IN A BEND (4 min)
The push per kilogram is called side acceleration: speed squared divided by radius, a = v^2 / R. Solved for the speed: v = square root of (a x R).

WORKED EXAMPLE: a = 0.5 m/s^2, R = 0.30 m. 0.5 x 0.3 = 0.15, the root is 0.39 m/s.
R = 0.10 m: 0.22 m/s. R = 1.0 m: 0.71 m/s.

LET THE STUDENTS CALCULATE: a bus, 2 m/s^2, bend with a radius of 8 m: 4 m/s = 14 km/h.

HOW LARGE CAN THE LIMIT BE? Tyres on dry asphalt reach something near the weight of the vehicle, 8 to 10 m/s^2. People in a vehicle feel uncomfortable much earlier. Our 0.5 is an example for a robot that carries something.`,
  );
  await H.fig(s, A + 'B1_part1_topic7_bends.png', 'Three bends with radius 0.1, 0.3 and 1.0 m allow 0.22, 0.39 and 0.71 m/s with 0.5 m/s² to the side');
  H.formula(s, 'B1_part1_eq_bend', ['radius R = 0.3 m', 'limit a = 0.5 m/s²'], 5.7, 4.85, 7.03, 1.5, { fs: 24, split: 4.7, size: 17 });

  // chart: B1_part1_chart_data.py, key "prof"
  s = D.slide(
    'Text left',
    'Brake before the bend, not in it',
    [
      'The grey line is the highest speed that each place of the path allows. In every bend it drops at once.',
      'No robot can lose its speed at once. The orange line is the plan: it brakes **before** each bend and accelerates after it.',
      'For this the program must look for the **next** bend. A program that looks only at the present place brakes in the middle of the bend, and that is too late.',
    ],
    `SPEED PROFILE (4 min)
The path is the one of the exercise, 9.5 m. Limits: 1.0 m/s, 0.5 m/s^2 to the side, 0.6 m/s^2 for braking and accelerating. The smallest radius is 0.25 m, so the lowest speed is 0.35 m/s. With this plan the drive takes 18.2 seconds.

HOW THE ORANGE LINE IS MADE: go along the path once from the beginning, never faster than the acceleration allows. Then once from the end backwards, never faster than the brakes allow. Take the smallest value at each place. B1.G9 has the program.

In the exercise the program looks 60 cm ahead for the sharpest bend (experiment 6).

WHY NOT BRAKE IN THE BEND? The tyre has a limited grip and needs it for the push to the side. Whoever brakes hard in a bend has less grip left for steering.`,
  );
  lines(
    s,
    J.prof.s,
    [
      ['Highest speed that the bend allows', J.prof.lim, 'B8C4CE'],
      ['Plan with braking and accelerating', J.prof.v, 'a'],
    ],
    5.7, 1.35, 7.03, 5.1,
    { title: 'Speed in m/s along the path of the exercise', xt: 'Way along the path (m)', xu: 1, xf: '0', x1: 9.5, lo: 0, hi: 1.2, unit: 0.2, alt: 'Line chart: the allowed speed drops in every bend, the planned speed brakes before each bend and accelerates afterwards' },
  );
  src(s, 'Own calculation: at most 1.0 m/s, 0.5 m/s² to the side, 0.6 m/s² for braking and accelerating.', 5.7, 6.55, 7);
  D.deeper(s, 'B1.G9', 'Planning the speed');

  // picture: B1_part1_pictures_path_following.py, part "race"
  s = D.slide(
    'Text left',
    'A year and a half between two races',
    [
      'In 2004 the US research agency DARPA sent 15 vehicles without drivers through the Mojave desert. The best one travelled 12 km.',
      'In October 2005 the race was repeated. Five vehicles finished the whole route.',
      'The first was **Stanley**, a Volkswagen from Stanford University. It drove 212 km in 6 hours and 53 minutes, 31 km/h on average.',
      'Its steering rule became known under the name of the car. The next slide explains it.',
    ],
    `THE RACE (3 min)
DARPA: 13 March 2004, 15 vehicles, a course of 142 miles (229 km), the best one travelled 7.5 miles (12 km). The second race, 8 October 2005: 132 miles (212 km), five vehicles completed it, Stanley was the fastest with 6 hours 53 minutes.

212 km / 6.88 h = 31 km/h.

The leader of the Stanford team was Sebastian Thrun. Many people from these teams later built the first self-driving cars in companies.

ASK: "What changed between the two races?" The vehicles were similar. The software was better at two things: finding the road in the data of laser scanners and cameras, and handling errors of the sensors. The paper about Stanley describes this in detail.`,
  );
  await H.fig(s, A + 'B1_part1_topic7_race.png', 'Two bars: in 2004 the best vehicle drove 12 of 229 km, in 2005 Stanley drove all 212 km', {
    key: 'From 12 km to the **whole route** in the next race.',
    src: `${D.cite('darpa_grandchallenge')}; ${D.cite('thrun2006')}.`,
  });

  // animation: B1_part1_animations_openers_path_following_recording.py, part "stan"
  s = D.slide(
    'Text left',
    'Stanley’s rule: two angles, added',
    [
      'This rule has no lookahead. It measures at the **front wheel** and adds two angles.',
      'The first, ψ, turns the wheel parallel to the path. The second steers back to the path. It grows with the distance e.',
      'In the second angle the distance is divided by the speed: **the faster the car, the more gently it steers back**. One metre beside the path it is 27° at 5 m/s and 6° at 25 m/s (with k = 2.5 per second).',
    ],
    `STANLEY'S RULE (5 min)
SYMBOLS: delta is the steering angle, psi the direction of the path minus the direction of the car, e how far the path lies to the left of the front wheel, v the speed of the front wheel, k a number to tune with the unit one per second. All positive to the left.

WORKED EXAMPLE: e = 1 m, k = 2.5 per second (our choice). At 5 m/s: arctan(2.5 / 5) = 27 degrees. At 25 m/s (90 km/h): arctan(0.1) = 6 degrees.

THE ARCTANGENT (arctan) answers the question: which angle has this tangent? It limits the second angle to 90 degrees: even 50 metres beside the path the car only drives straight towards it. (A real steering stops earlier, at 30 to 40 degrees.)

AT v = 0 one would divide by zero. Real programs add a small constant to v. In reverse the rule does not work without changes.

COMPARE: pure pursuit has one number to tune, this rule also has one (k). Both are pure geometry and do not know that tyres slip.

Reported result in the race of 2005: root mean square error to the side 0.1 m, less than half the width of a tyre.`,
  );
  await H.fig(s, G + 'B1_part1_slide29_topic7_stan.gif', 'Animation: a car follows a path, two bars show the angle from the difference of direction and the angle from the distance');
  H.formula(s, 'B1_part1_eq_stan', ['[[a|δ]]  steering angle', '[[t|ψ]]  difference of direction', '[[s|e]]  distance, **v**  speed, **k**  to tune'], 5.7, 5.0, 7.03, 1.45, { fs: 24, split: 3.4, size: 16 });
  src(s, `${D.cite('hoffmann2007')}.`, 5.7, 6.55, 7);
  D.deeper(s, 'B1.G8', 'Why it converges');

  // animation: B1_part1_animations_openers_path_following_recording.py, part "mppi"
  s = D.slide(
    'Text left',
    'Try a thousand futures',
    [
      'Pure pursuit does not see obstacles. Another method does, and it uses **random numbers**.',
      'The program invents 1,000 different steering plans for the next 3 seconds. It calculates where each one would lead.',
      'It gives **penalty points**: some for being far from the path, very many for touching an obstacle.',
      'It mixes the good plans, drives the first small step, and starts again.',
      'The method is called **MPPI**. ROS 2 has a ready-made version.',
    ],
    `MPPI: MODEL PREDICTIVE PATH INTEGRAL CONTROL (5 min)
Let the animation run. Grey: some of the 1,000 futures. Orange: some of the best 100. Black: the mixture that is driven.

THE FOUR STEPS on the board: 1. take the plan of the last step and add random changes, 1,000 times. 2. Calculate each one with the model of the robot from B1.1. 3. Give penalty points. 4. Mix the orders (next slide).

WHY IT IS POPULAR: the penalty may be anything that can be calculated: "stay away from obstacles", "do not drive backwards". And 1,000 independent calculations fit well to modern processors.

NUMBERS from the Nav2 documentation (December 2026): 1,000 plans, 56 steps of 0.05 s, so 2.8 seconds. It reports more than 100 rounds per second on an Intel i5 of the fourth generation. The animation uses the same 1,000 plans and 56 steps. It is a simplified version: each random change is kept for eight steps, and one term of the theory is left out (B1.G10).

THE GENERAL IDEA is model predictive control (MPC): plan far, drive the first step, plan again. Pure pursuit is a very small relative.

NO PROTECTION FOR PEOPLE: a penalty is a wish, not a guarantee. The sensor may miss a person, the program may be late, and the mixture of two good plans can be a bad one (B1.G10). Where people are, a separate protective device must stop the robot (E3).

ITS WEAKNESS: it only finds what the random numbers happen to try. In a dead end all 1,000 futures are bad. The way out must come from the planner (C5).`,
  );
  await H.fig(s, G + 'B1_part1_slide30_topic7_mppi.gif', 'Animation: a robot tries a thousand random futures in every step and drives between three obstacles along a path', {
    key: '1,000 plans of 2.8 seconds, calculated again **many times per second**.',
    src: `${D.cite('williams2017')}; default values: ${D.cite('nav2_mppi')}.`,
  });
  D.deeper(s, 'B1.G10', 'MPPI step by step');

  // picture: B1_part1_pictures_path_following.py, part "average"
  s = D.slide(
    'Text left',
    'The good futures count more',
    [
      'How are the plans mixed? With an **average in which each plan has a weight**. Few penalty points give a large weight.',
      'Three plans as an example. A stays close to the path, B leaves it, C hits the obstacle.',
      'Each penalty point more makes the weight 2.7 times smaller. So A gets 72%, B 27% and C only 1%.',
      'The program averages the **orders** of the plans, not their lines on the map. The result: mostly A, with a little of B.',
    ],
    `THE AVERAGE (4 min)
The rule for the weight is e to the power of minus the penalty, divided by the sum over all plans. e is 2.718, therefore the factor of 2.7. (This is for the temperature 1. B1.G10 shows what the temperature changes.)

WORKED EXAMPLE: penalties 1, 2 and 5. e^-1 = 0.368, e^-2 = 0.135, e^-5 = 0.0067. Sum 0.510. Weights 0.72, 0.27, 0.01.
Turning rates of the plans: A +0.12, B +0.45, C -0.35 rad/s. Average: 0.72 x 0.12 + 0.27 x 0.45 - 0.01 x 0.35 = +0.20 rad/s.

WHY NOT TAKE THE BEST ONE ONLY? The plans are random and each one trembles. The average of many good ones is smooth.

STUDENTS OF MACHINE LEARNING know this formula: it is a softmax. How strongly the best ones are preferred is set by one more number, the temperature (B1.G10).`,
  );
  await H.fig(s, A + 'B1_part1_topic7_average.png', 'Three futures: A close to the path with weight 72 percent, B far from the path with 27 percent, C hits the obstacle with 1 percent. The dashed average lies between A and B.', {
    key: 'A bad plan is not deleted. It gets **almost no weight**.',
  });
  D.deeper(s, 'B1.G10', 'MPPI step by step');

  s = D.slide(
    'Title only',
    'Which one would you take?',
    null,
    `COMPARISON (3 min)
Ask the class first: "For which robot would you use which controller?"

PID (A2.5) adds three reactions: to the present error (P), to the sum of the old errors (I) and to its change (D).

LINE-FOLLOWING ROBOT with a cheap sensor: PID on the distance. It measures nothing else.
VACUUM CLEANER: pure pursuit, slow and robust.
TRACTOR: pure pursuit or Stanley, long smooth lines.
ROBOT IN A BUSY HALL: MPPI or a similar predictive controller, because it steers around things. It does not protect people. For this the robot needs a separate protective device, whichever controller steers (E3).
RACING CAR: predictive control with a model of the tyres.

ADVICE: begin with pure pursuit. A first version runs after one afternoon. Change only if you can say what is missing.

NEURAL NETWORK: in 2016 NVIDIA showed a network that turns the camera picture directly into a steering command. It drove on real roads. It is hard to say why it steers as it does, and hard to test. Many systems today let a network plan the path and leave the steering to one of the controllers above it in the table.`,
  );
  D.table(
    s,
    [
      ['Controller', 'What it looks at', 'Good at', 'Difficult'],
      ['**PID on the distance**', 'The present distance', 'One cheap sensor is enough', 'Swings when the robot is fast'],
      ['**Pure pursuit**', 'One point ahead', 'One number to tune, robust', 'Cuts corners, blind to obstacles'],
      ['**Stanley’s rule**', 'The front wheel', 'Exact on smooth paths', 'Sharp corners, driving backwards'],
      ['**MPPI**', '1,000 futures', 'Obstacles, any kind of wish', 'Many settings, much computing'],
      ['**Neural network**', 'The camera picture', 'Situations hard to describe', 'Hard to test and to explain'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 2.5, 3.45, 3.48], fs: 17, rowH: [0.48, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  D.txt(s, '**Begin with pure pursuit.** Change when you can say what is missing.', { x: 0.6, y: 5.65, w: 12.1, h: 0.45, fontSize: 19 });
  D.txt(s, '**PID** reacts to the error, to its sum, and to its change (A2.5).', { x: 0.6, y: 6.1, w: 12.1, h: 0.4, fontSize: 16 });
  src(s, `Summary for this course. Network that steers: ${D.cite('bojarski2016')}.`, 0.6, 6.6);

  s = D.slide(
    'Title only',
    'It does not follow the path. What is wrong?',
    null,
    `TROUBLESHOOTING (5 min)
Cover the right column and let the students guess.

SWINGS: first make the lookahead longer or drive slower. If this does not help, measure the delay of the position.

ALWAYS A LITTLE TO ONE SIDE on a straight line: pure pursuit does not add up old errors (it has no I part, A2 part 2). If a wheel is larger, a constant error remains. Repair the cause: calibrate.

TURNS THE WRONG WAY: test on the first day, with the wheels in the air. BEFORE ANYBODY TOUCHES THE ROBOT: power disconnected, checked (try to start it: nothing moves). An emergency stop is not enough, the energy is still connected. Put the robot on a firm support, so that no wheel touches anything. Keep hands, hair and sleeves away. Only then connect the power, and order a small positive turning rate. The right wheel must turn forwards and the left one backwards: this turns the robot to the left. Disconnect the power again before you take it down.

JUMPS TO ANOTHER PART: search for the nearest point only near the last one.

JERKS EVERY FEW SECONDS: see the slide "Two positions: odom and map".

CIRCLES AT THE END: the end point is closer than the lookahead, or behind the robot. It needs a rule for the end. The exercise stops when the robot crosses the end of the line.`,
  );
  D.table(
    s,
    [
      ['What you see', 'Probable reason', 'What to do'],
      ['**Swings around the line**', 'Lookahead too short', 'Look farther, drive slower'],
      ['**Good slowly, bad fast**', 'Lookahead fixed in metres', 'Give it in seconds'],
      ['**Always off to one side**', 'Wheels of different size', 'Calibrate the odometry'],
      ['**Turns the wrong way**', 'Wrong sign, or degrees for radians', 'Test one order, wheels in the air'],
      ['**Jerks every few seconds**', 'It steers with “map”', 'Steer with “odom”'],
      ['**Circles at the end**', 'The goal lies behind it', 'Slow down, stop near the end'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.2, 4.03], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '**Test in this order:** signs, a slow straight line, one bend, more speed at the end.', { x: 0.6, y: 5.72, w: 12.1, h: 0.42, fontSize: 18 });
  D.txt(s, '[[a|Before you touch a real robot:]] power disconnected, checked. Lift it onto a support. Hands away, then power on.', { x: 0.6, y: 6.18, w: 12.1, h: 0.42, fontSize: 17 });

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'B1');

  // animation: B1_part1_animations_openers_path_following_recording.py, part "ex"
  s = D.slide(
    'Text left',
    'This week in simulation: follow the path',
    [
      'A robot with two driven wheels follows a green line of 9.5 m between three shelves. The program is pure pursuit.',
      'The robot learns its position **0.15 seconds late**. If it is more than 30 cm away from the line, it counts as lost.',
      '**1.** Write down your guess: on which side of the line will it be in the bends? The first run starts by itself.',
      '**2.** Unzip **B1_1_follow_the_path.zip**. Open **worlds/follow_the_path.wbt** in Webots. A **control panel** opens in your browser.',
    ],
    `THE EXERCISE (3 min)
The animation is a recording of the exercise world, about 1.4 times faster than real time, with the values of experiment 5.

Tested with Webots R2027a. Open the world once on your own computer before the lecture. The first run is experiment 1 and starts as soon as the world is open. So ask for the guess before that: inside of the bend, outside, or exactly on the line? If the simulation is paused, press play. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

THE ROBOT is our own simple model: wheels with a radius of 4 cm, 20 cm apart, 1.4 kg in all. The shelves are only drawn: a robot that cuts a corner too much drives through them, and nothing stops it. Watch for it on the map.

THE BOARD above the hall shows the same as the panel: the way from above, and the distance from the line. Its grey lines are 10 cm apart.

IF SOMEBODY CANNOT RUN WEBOTS: the same formula fits into about 40 lines of Python with a drawing at the end. A good alternative task.`,
  );
  await H.fig(s, G + 'B1_part1_slide33_simulation_ex1.gif', 'Recording: a robot with two driven wheels follows a green line between shelves in the Webots simulator', {
    src: 'Exercise in Webots R2027a, about 1.4 times faster than real time.',
  });

  // pictures: B1_part1_panel_picture.py
  s = D.slide(
    'Text left wide',
    'The control panel: five numbers',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'The robot appears on the map, and every finished run becomes a line in the table.',
      'Under **Your own values** you can change the five numbers yourself. They also stand at the top of the program **follow.py**.',
    ],
    `THE PANEL (3 min)
Show it once live: open an experiment, choose an answer, press Run, wait for the result line. The panel draws the track of the robot on a map, and below it the distance from the line. Above 0 means that the robot is left of the line.

"Fast" at the top runs the simulation faster than real time. "Real time" is better for watching.

THE PROGRAM: controllers/follow/follow.py. The five values at the top have the same names as in the table on this slide. Whoever prefers the program changes them there, saves the file, and resets the simulation. The panel never changes the file.

SIDE_LIMIT = None means that the robot never brakes before a bend. With a number, the program looks for the sharpest bend of the LINE in the next 60 cm and orders the speed at which this bend needs exactly this push. It is a number for planning and no limit for the robot: the robot swings a little around the line, so its real push can be larger for a moment. With 0.5 it reached up to 0.95 m/s^2 (calculated from its measured way).

DELAY is the age of the position. On a real robot nobody can choose it. Here it can be switched off, which is an experiment of its own (number 7).

Best places to change something in the program itself: the three lines of pure_pursuit.`,
  );
  D.table(
    s,
    [
      ['In follow.py', 'Start value', 'What it is'],
      ['**SPEED**', '0.4 m/s', 'Speed on a straight line'],
      ['**LOOKAHEAD**', '0.30 m', 'How far ahead the goal point lies'],
      ['**LOOKAHEAD_TIME**', '0.0 s', 'Adds speed × this time to it'],
      ['**SIDE_LIMIT**', 'None', 'Planned push to the side in bends'],
      ['**DELAY**', '0.15 s', 'How old the position is'],
    ],
    { x: 0.6, y: 3.95, w: 6.1, colW: [2.25, 1.15, 2.7], fs: 14, rowH: 0.43 },
  );
  await D.fit(s, A + 'B1_part1_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks on which side of the line the robot will be in the bends, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Seven experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers 1 to 7 are the numbers in the panel. In the program the same experiments are the changes in the second column; everything else stays as delivered.

Choose or write the prediction before pressing Run. For number 1 this means: before the world is opened, because this run starts by itself.

NUMBER 6 has two buttons. "4 with brakes" differs from number 4 only in the braking, "5 with brakes" differs from number 5 only in the braking. So each comparison changes one thing. In the program: the values of number 4 or 5, and SIDE_LIMIT = 0.5. A wrong prediction is the interesting one: it shows where your picture of the robot is not right yet.

If students work alone, tell them to stop here. The results are on the next slide.

Number 8 in the panel is the race: who finishes fastest without ever being more than 10 cm away from the line? Collect the best times next week.`,
  );
  D.table(
    s,
    [
      ['Experiment in the panel', 'The same in follow.py', 'Write down before you run it'],
      ['**1  As delivered**', 'nothing', 'On which side of the line is it in the bends?'],
      ['**2  Look very closely**', 'LOOKAHEAD = 0.10', 'More exact, or less?'],
      ['**3  Look far ahead**', 'LOOKAHEAD = 0.60', 'What happens at the corners?'],
      ['**4  Drive fast**', 'SPEED = 1.0', 'Does it arrive?'],
      ['**5  Fast, longer lookahead**', 'SPEED = 1.0, LOOKAHEAD = 0.15, LOOKAHEAD_TIME = 0.3', 'How far does it look at full speed?'],
      ['**6  Fast, brakes before bends**', 'Number 4, then number 5, each with SIDE_LIMIT = 0.5', 'Is number 4 saved? How much later is 5?'],
      ['**7  Who is to blame?**', 'LOOKAHEAD = 0.10, DELAY = 0.0', 'Lost again, as in number 2?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.75, 4.4, 3.98], fs: 16, rowH: [0.46, 0.53, 0.53, 0.53, 0.53, 0.73, 0.73, 0.53] },
  );
  D.txt(s, '**8  The race:** who is fastest without ever being more than 10 cm away from the line?', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 18 });

  // picture: B1_part1_pictures_path_following.py, part "tracks", from B1_part1_webots_experiments.py
  s = D.slide(
    'Text left',
    'What we measured',
    [
      '**1** It cuts each bend a little on the inside.',
      '**2** It swings more and more, and is lost.',
      '**3** It cuts the corners by up to 22 cm. The way is shorter, so it even arrives earlier.',
      '**4** Lost after the second bend.',
      '**5** At full speed it looks 45 cm ahead: 0.15 + 0.3 × 1.0. This is our fastest run.',
      '**6** Number 4 with brakes: it arrives.',
    ],
    `RESULTS (4 min)
All values measured in Webots R2027a with the exercise world. Time, average distance, largest distance:
1. 23.7 s, 1.0 cm, 4.7 cm.
2. Lost after 18.1 s.
3. 22.4 s, 5.0 cm, 21.8 cm. (With 0.80 m it is lost after 12.6 s.)
4. Lost after 5.9 s. (With 0.8 m/s it arrives: 12.7 s, 2.3 cm, 17.5 cm.)
5. 9.7 s, 1.5 cm, 6.4 cm.
6. As number 4, with brakes: 18.6 s, 1.3 cm, 5.4 cm. This run is in the picture. As number 5, with brakes: 18.7 s, 1.0 cm, 4.0 cm.
7. 23.8 s, 0.1 cm, 0.9 cm. It has a slide of its own.

THE DISTANCE is measured from the true position of the robot to the nearest place on the line, 100 times per second. The clock stops when the robot crosses the end of the line. Lost means: more than 30 cm away. The program that steers knows none of this: it only gets the late position.

THE RACE: our best is experiment 5 with 9.7 s. It can be beaten.

In the pictures the thick green line is the path, the grey boxes are the shelves, the thin line is the measured way of the robot.`,
  );
  await H.fig(s, A + 'B1_part1_exercise_tracks.png', 'Measured ways of the robot in experiments 1 to 6. In 2 and 4 it is lost, in 3 it cuts the corners, in 1, 5 and 6 it stays close to the path.', {
    key: 'Fast **and** on the path: look farther, or brake early.',
    src: 'Measured in Webots R2027a with the world of the exercise.',
  });

  s = D.slide(
    'Text left',
    'The same runs in numbers',
    [
      'Compare runs that differ in **one** thing.',
      '**4 and 5:** only the lookahead is longer. Lost becomes arrived.',
      '**4, without and with brakes:** braking saves the run, too.',
      '**5, without and with brakes:** more exact, and 9 seconds later.',
      'The two numbers of 5, 0.15 m + 0.3 s × speed, also work at 0.4 m/s: never more than 4 cm off.',
    ],
    `COMPARING RUNS (3 min)
THE RULE for experiments: change one thing at a time. Otherwise you do not know what helped.

WHAT BRAKING COSTS: compare number 5 without and with brakes, 9.7 and 18.7 s. That is about 9 seconds more, and the robot is more exact (4.0 instead of 6.4 cm). Do not compare number 6 (as 4) with number 5: they differ in two things, the braking and the lookahead.

ONE SETTING FOR BOTH SPEEDS: 0.15 m + 0.3 s at 0.4 m/s gives a lookahead of 0.27 m. 23.8 s, average 0.7 cm, largest 3.6 cm. It is not in the list of the panel; the students can set it under "Your own values".

THE LOOKAHEAD FOLLOWS THE ORDERED SPEED. In number 5 the order is 1.0 m/s all the time, so the lookahead is 0.45 m from the first moment, also while the robot is still picking up speed. With brakes the order changes, and the lookahead with it: 0.26 m for the tightest bends, 0.45 m on the straight parts. It becomes shorter already before the bend, when the bend comes within 60 cm.

NUMBER 7: 23.8 s, average 0.1 cm, largest 0.9 cm. It is on the next slide.

AVERAGE AND LARGEST say different things. Number 3 has a large average: it is wrong in every corner. With 0.8 m/s and 30 cm the average is only 2.3 cm, but the largest distance is 17.5 cm: one bad moment.`,
  );
  D.table(
    s,
    [
      ['Speed, lookahead', 'Time', 'Average', 'Largest'],
      ['**1**  0.4 m/s, 30 cm', '23.7 s', '1.0 cm', '4.7 cm'],
      ['**2**  0.4 m/s, 10 cm', '[[a|lost]] after 18.1 s', '', ''],
      ['**3**  0.4 m/s, 60 cm', '22.4 s', '5.0 cm', '21.8 cm'],
      ['**4**  1.0 m/s, 30 cm', '[[a|lost]] after 5.9 s', '', ''],
      ['**5**  1.0 m/s, 45 cm', '[[k|9.7 s]]', '1.5 cm', '6.4 cm'],
      ['**6**  as 4, with brakes', '18.6 s', '1.3 cm', '5.4 cm'],
      ['**6**  as 5, with brakes', '18.7 s', '1.0 cm', '4.0 cm'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.6, 1.95, 1.22, 1.26], fs: 17, rowH: [0.48, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(s, 'Average and largest distance from the line. Number 7 is on the next slide.', { x: 5.7, y: 6.1, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, 'Measured in Webots R2027a with the world of the exercise.', 5.7, 6.55, 7);

  // chart: B1_part1_chart_data.py, key "blame"
  s = D.slide(
    'Text left',
    'Who was to blame?',
    [
      'Experiment 2 looks 10 cm ahead and gets lost. Experiment 7 looks 10 cm ahead, too, and is the most exact run of all: never more than 0.9 cm beside the line.',
      'The only difference is the **age of the position**.',
      'At 0.4 m/s and 0.15 s the robot is 6 cm farther than it believes. More than half of the 10 cm lookahead is already used up.',
      'If you cannot shorten the delay, look farther ahead or drive more slowly.',
    ],
    `THE DELAY (3 min)
Experiment 2: lost after 18.1 s. Experiment 7: 23.8 s, average 0.1 cm, largest 0.9 cm.

The first bend begins after 6.5 seconds. Until then the robot stands exactly on a straight line, and nothing starts the swinging. The bend gives the first push. Above 0 in the chart the robot is left of the line, as in the control panel. The distance e of slide 33 has the opposite sign.

ASK: "Would you say the lookahead was wrong, or the delay?" Both are answers. On a real robot the delay can be made shorter (faster program, position from odometry between two messages), but never zero.

This is a general rule for feedback: the older the information, the more gently one must react. It returns in A6 and in every lecture on control.

GO DEEPER: B1.G7 computes the shortest lookahead that a given delay allows, and compares it with these experiments.`,
  );
  lines(
    s,
    J.blame.t,
    [
      ['Experiment 2: position 0.15 s old', J.blame['2'], 'a'],
      ['Experiment 7: no delay', J.blame['7'], 'k'],
    ],
    5.7, 1.35, 7.03, 5.1,
    { title: 'Distance from the line in cm (above 0: robot left of it)', xt: 'Time (s)', xu: 4, xf: '0', x1: 24, lo: -30, hi: 30, unit: 10, ls: 2.5, alt: 'Line chart: with a delay of 0.15 s the robot swings more and more and leaves the line after 18 s, without delay it stays within 1 cm' },
  );
  src(s, 'Measured in Webots R2027a with the world of the exercise.', 5.7, 6.55, 7);
  D.deeper(s, 'B1.G7', 'The limit, calculated');

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask five students to complete the sentences.

NEXT, part 2: what do we do where wheels cannot go? Legs, propellers, fins, and arms on moving bodies.`,
  );
  takeaway(s, [
    ['B1.1', 'A wheel rolls and does not move to the side. This makes the way of the robot easy to calculate, and parking difficult.', X.A],
    ['B1.1', 'Moving to the side is possible with rollers. They need a smooth floor. So look at the floor first.', X.INK],
    ['B1.2', 'Odometry adds up small steps. Its error grows without limit, most of all because of the direction.', X.S],
    ['B1.2', 'Calibrate the errors that are always the same. For the others, look at the world from time to time.', X.G],
    ['B1.7', 'Steer to a point ahead. The faster the robot and the older its position, the farther ahead the point must be.', X.T],
  ]);

  H.quiz(
    [
      {
        name: 'wheels and odometry',
        ask: [
          'Two wheels, 40 cm apart: left 0.1 m/s, right 0.3 m/s. Speed of the robot? Radius of the curve?',
          'A car: wheelbase 2.5 m, steering angle 30°. Radius of the curve?',
          'Two mecanum wheels turn forwards, two backwards, crosswise and equally fast. Why does the robot slide to the side?',
          'The direction is wrong by 1°. How far is the robot from its line after 30 m?',
        ],
      },
      {
        name: 'errors and steering',
        ask: [
          'Name a systematic and a random error of odometry. How do you tell them apart?',
          'The goal point is 80 cm away, 20 cm to the right. Which curvature?',
          'Good at 0.4 m/s, swinging at 0.8 m/s. What do you change?',
          'A bend with a radius of 8 m, at most 2 m/s² to the side. How fast may the bus drive?',
        ],
      },
    ],
    [
      'Speed (0.1 + 0.3) / 2 = **0.2 m/s**. Turning rate 0.2 / 0.4 = 0.5 rad/s. Radius 0.2 / 0.5 = **0.4 m**, to the left.',
      '2.5 m / tan 30° = **4.3 m**, measured at the rear axle.',
      'The pushes to the front cancel out. The pushes to the side add up.',
      '30 m × 1° × π / 180° = **0.52 m**.',
      'One wheel larger, or small stones. Drive the same way several times: what is the same each time is **systematic**.',
      '2 × (−0.2) / 0.8² = **−0.625 per metre**: a radius of 1.6 m, to the right.',
      'Give the lookahead mostly in **seconds**. At twice the speed this part is twice as long.',
      '√(2 × 8) = **4 m/s**, about 14 km/h.',
    ],
    `ANSWERS (4 min)
1. v = (0.3 + 0.1) / 2 = 0.2 m/s. Turning rate = (0.3 - 0.1) / 0.4 = 0.5 rad/s. Radius = 0.2 / 0.5 = 0.4 m. To the left, because the right wheel is faster.
2. R = 2.5 / tan(30 degrees) = 4.3 m.
3. The parts of the pushes to the front cancel out, because two wheels turn forwards and two backwards, all equally fast. The parts to the side add up. (Crosswise: front left and rear right in one direction, the other two in the other. If both left wheels turn one way and both right wheels the other way, the robot turns instead.)
4. 30 m x 1 degree x pi / 180 = 0.52 m.
5. Systematic: one wheel larger, wrong distance between the wheels. Random: small stones, joints between tiles, a little slip.
6. 2 x (-0.2) / 0.8^2 = -0.625 per metre: radius 1.6 m, to the RIGHT.
7. The lookahead is probably fixed in metres. Give it as a small fixed length plus a time x speed. Only the second part doubles with the speed: 0.15 m + 0.3 s gives 0.27 m at 0.4 m/s and 0.39 m at 0.8 m/s. Also check the age of the position.
8. Square root of (2 x 8) = 4 m/s = 14 km/h.`,
  );

  D.terms(
    [
      ['Differential drive', 'A base with two driven wheels side by side. The difference of their speeds makes the curve.', 'B1.1'],
      ['Turning point', 'The point about which the whole robot turns at one moment. Also called the instantaneous centre of rotation.', 'B1.1'],
      ['Ackermann steering', 'Steering in which the inner front wheel turns more than the outer one, so that all wheels turn about one point.', 'B1.1'],
      ['Bicycle model', 'A car, calculated as if it had one front wheel and one rear wheel in the middle.', 'B1.1'],
      ['Omni wheel, mecanum wheel', 'Wheels with free rollers around the rim. The robot can also move to the side. On mecanum wheels the rollers stand at 45°.', 'B1.1'],
      ['Encoder', 'A sensor that counts small steps of rotation of a motor or a wheel.', 'B1.2'],
      ['Odometry', 'Calculating the position by adding up small steps, here from the turns of the wheels.', 'B1.2'],
      ['Systematic error', 'An error that is the same in every drive, for example from a wheel that is too large. It can be calibrated.', 'B1.2'],
      ['Random error', 'An error that is different every time. It can be described by its spread and not removed.', 'B1.2'],
      ['Calibration', 'Measuring the errors that are always the same, and correcting the numbers in the program.', 'B1.2'],
      ['Slip', 'The wheel turns more, or less, than it moves over the floor. The encoder does not notice it.', 'B1.2'],
      ['Landmark', 'An object whose place is known. Seeing it corrects the position of the robot.', 'B1.2'],
      ['odom and map', 'Two frames in ROS. The position in odom is smooth and drifts. The position in map is corrected, and jumps.', 'B1.2'],
      ['Path, trajectory', 'A path says where to drive. A trajectory says where and when.', 'B1.7'],
      ['Delay', 'The time between a measurement and the reaction to it. It makes a controller swing.', 'B1.7'],
      ['Lookahead', 'The distance, or the time, by which the goal point lies ahead of the robot.', 'B1.7'],
      ['Pure pursuit', 'Steering on the arc that leads to a point ahead on the path, calculated again and again.', 'B1.7'],
      ['MPPI', 'Model predictive path integral control: try many random plans, give penalty points, drive their weighted average.', 'B1.7'],
    ],
    `WORDS
For repetition at home, or for a quick quiz: read an explanation aloud, the class names the word.

The same words, with their Turkish names, are in the glossary of the book.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['borenstein1996', 'coulter1992', 'hoffmann2007', 'darpa_grandchallenge', 'thrun2006', 'williams2017', 'nav2_mppi', 'nav2_rpp', 'rep105', 'tb3_manual', 'xl430_manual', 'stretch4_page', 'maimone2007', 'bojarski2016', 'ilon1975', 'kinghele2002', 'graces_ackermann'],
      },
      {
        head: 'Go deeper',
        ids: ['campion1996', 'muir1987', 'murray1993', 'taheri2015', 'chong1997', 'kelly2004', 'long2012', 'antonelli2005', 'censi2013', 'martinez2005', 'mandow2007', 'rajamani2012', 'pacejka2012', 'ollero1995', 'heredia2007', 'williams2018', ['thrun2005', 'Chapter 5']],
      },
      {
        head: 'To read next',
        ids: [['siegwart2011', 'Chapters 2 and 3'], ['lynch2017', 'Free PDF from the authors. Chapter 13'], ['lavalle2006', 'Free online. Chapters 13 and 15'], ['sakai2018', 'Short programs of many controllers']],
      },
      { head: 'Exercise, robot model and its measures, icons', ids: ['webots_github', 'turtlebot3', 'material_icons'], lines: ['Robot, hall and control panel of the exercise: made for this course'] },
      {
        head: 'Made for this course',
        lines: ['Pictures, animations and charts, with the robot model and the icons named above. The robots from above are calculated with the models of this lecture'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv, or on the page itself.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════ Go deeper
  D.deepOpener(
    [
      ['B1.G1', 'Wheel equations for any vehicle', 'Rolling and not sliding as equations, stacked into one matrix'],
      ['B1.G2', 'Mobility, steerability, and the parking car', 'Five families of robots, and why four moves shift a car sideways'],
      ['B1.G3', 'Omni and mecanum wheels in numbers', 'The matrices, wheels that work against each other, a broken motor'],
      ['B1.G4', 'Odometry: the program, and how the uncertainty grows', 'Twelve lines of code, the exact step, covariance'],
      ['B1.G5', 'Calibrating a robot with two driven wheels', 'The square test in both directions, formulas and a full example'],
      ['B1.G6', 'Slip: what happens under the wheel', 'Slip ratio, slip angle, grip, skid steering'],
      ['B1.G7', 'Pure pursuit: derivation, program, stability', 'Why the lookahead must be longer than 1.92 × speed × delay'],
      ['B1.G8', 'Stanley’s rule: derivation and convergence', 'What the front wheel does, far from the path and near to it'],
      ['B1.G9', 'Planning the speed along a path', 'Two passes, one minimum, and what each limit costs'],
      ['B1.G10', 'MPPI step by step', 'Penalties, weights, temperature, settings'],
    ],
    `GO DEEPER
Ten items for readers who want the equations, the limits and the literature. They need vectors, matrices and derivatives (A0).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 2 of this lecture continues with B1.G11.`,
  );

  // ──────────────── G1
  s = D.deep(
    'B1.G1',
    'Text left',
    'The speed of the floor under any wheel',
    [
      'This item gives you wheel equations for **any vehicle**, so that you do not have to look for a formula for each new base.',
      'The frame of the robot has x forwards and y to the left. The robot moves with (v_x, v_y) and turns with ω.',
      'A wheel sits at the point (p_x, p_y). Its rolling direction makes the angle β with the x axis.',
      'The mounting point moves with the robot, plus a part from the turning: ω times the lever arm.',
    ],
    `THE SPEED OF A POINT ON A RIGID BODY
This is the only physics. In three dimensions it is v + omega x p; in the plane the cross product becomes (-omega p_y, omega p_x).

CHECK with the differential drive: the right wheel sits at (0, -b/2). Its speed forwards is v_x + omega b/2. This is the formula from B1.1.

Everything on the next slide is this vector, projected onto two directions: along the wheel and across it.

Muir and Neuman (1987) derive the equations for all common wheels in this way, with one frame for each wheel. Siegwart and others use polar coordinates (l, alpha) for the mounting point; the result is the same.`,
  );
  await H.fig(s, A + 'B1_part1_G1_wheel_coordinates.png', 'The frame of the robot with x forwards and y to the left, a wheel at the point p with its rolling direction at the angle beta');
  H.formula(s, 'B1_part1_eq_lever', ['speed of the mounting point,', 'seen in the frame of the robot'], 5.7, 5.42, 7.03, 1.05, { fs: 22, split: 3.3, size: 16 });
  src(s, `${cites('muir1987', 'siegwart2011')}.`, 5.7, 6.55, 7);

  s = D.deep(
    'B1.G1',
    'Text top',
    'Two conditions: it rolls, and it does not slide',
    ['Project the speed of the mounting point onto the rolling direction and onto the axle. An ordinary wheel with the radius r obeys the first two lines. φ with a dot is its turning speed.'],
    `ROLLING AND NOT SLIDING
Line 1: the speed along the wheel equals the speed of the rim. With a motor, the motor sets it. Without a motor, the movement of the robot sets it: such a wheel only measures.
Line 2: the speed along the axle is zero.

FIXED WHEEL: beta is a constant. STEERED WHEEL: beta changes, and the steering motor sets it. FREE CASTOR: it turns itself so that line 2 is fulfilled. It gives no condition for the robot.

WHEELS WITH ROLLERS: gamma is the angle between the rolling direction of the wheel and the axis of the roller that touches the floor. Only the speed along this axis is set by the motor. Omni wheel: gamma = 0, the roller axis lies along the rim. Mecanum: gamma = plus or minus 45 degrees. One equation remains instead of two: the second direction is free.

CHECK: with gamma = 0 the third line is the first one.

These conditions are linear in the speeds. That is why everything that follows is linear algebra.`,
  );
  [
    ['Rolling', 'B1_part1_eq_roll', 'Ordinary wheels'],
    ['Not sliding', 'B1_part1_eq_slide', 'Ordinary wheels, fixed or steered'],
    ['With rollers', 'B1_part1_eq_general', 'Omni: γ = 0. Mecanum: γ = ±45°'],
  ].forEach((r, i) => {
    const y = 2.4 + i * 1.12;
    D.card(s, 0.6, y, 12.13, 1.0);
    D.txt(s, r[0], { x: 0.85, y, w: 1.7, h: 1.0, fontSize: 18, bold: true, valign: 'middle' });
    D.eq(s, r[1], 2.55, y, { fs: 20, w: 6.7, h: 1.0 });
    D.txt(s, r[2], { x: 9.55, y, w: 3.0, h: 1.0, fontSize: 16, valign: 'middle' });
  });
  D.txt(s, 'A free castor turns itself into the right direction. It gives **no condition**. γ (gamma) is the angle between the rolling direction and the axis of the roller.', {
    x: 0.6, y: 5.85, w: 12.1, h: 0.7, fontSize: 17,
  });
  src(s, `${cites('muir1987', 'campion1996')}.`, 0.6, 6.66);

  s = D.deep(
    'B1.G1',
    'Text left',
    'One row per condition: the matrix of a base',
    [
      'Write one row for each condition. Two driven wheels at (0, ±b/2) give two rows for rolling and one for not sliding. (They share an axle, so a second “not sliding” row would be a copy.)',
      'Multiply the matrix by a wanted movement, and you get the **wheel speeds** for it.',
      'Solved for v and ω it gives the **movement** from measured wheel speeds. This is odometry.',
    ],
    `THE MATRIX OF A DIFFERENTIAL DRIVE
Rows 1 and 2: v_x minus or plus omega b/2 = r times the turning speed. Row 3: v_y = 0.

The inverse exists: v_x = r (left + right) / 2, omega = r (right - left) / b, v_y = 0.

RECIPE FOR ANY BASE: measure p_x, p_y, beta (and gamma) for each wheel, write the rows with the general equation, and let the computer do the rest. With this recipe a program can handle a base that nobody has drawn before.

If a base has more rows than three, the equations may contradict each other when a wheel slips. The next slide uses this.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.9);
  D.eq(s, 'B1_part1_eq_stack', 5.85, 1.35, { fs: 21, w: 6.73, h: 1.9 });
  D.code(
    s,
    `import numpy as np

def row(px, py, beta, gamma=0.0):
    a = beta + gamma
    return np.array([np.cos(a), np.sin(a),
                     px * np.sin(a) - py * np.cos(a)]
                    ) / np.cos(gamma)

b, r = 0.16, 0.033
A = np.array([row(0,  b/2, 0),           # left
              row(0, -b/2, 0),           # right
              row(0,  b/2, np.pi/2)])    # no sliding`,
    5.7, 3.45, 7.03, 3.1, 14,
  );

  s = D.deep(
    'B1.G1',
    'Text left',
    'More wheels than freedoms: least squares',
    [
      'Four mecanum wheels give four rows for three unknowns. Measured speeds never fit exactly. The best movement in the sense of **least squares** makes the remaining error as small as possible.',
      'What remains is the **residual**. A large one means: a wheel slips, or a number in A is wrong. If all slip in the same way, it stays zero.',
      'Example: three wheels report 1.0 m/s, the last one 0.8.',
    ],
    `LEAST SQUARES (needs A0)
The example: k = 0.3 m (half the length plus half the width). Speeds of the rims (FL, FR, RL, RR) = (1, 1, 1, 0.8) m/s.
Result: v_x = 0.95 m/s, v_y = 0.05 m/s, omega = -0.167 rad/s. Residual: (0.05, 0.05, -0.05, -0.05) m/s.

A SMALL RESIDUAL is always there, from noise and from small errors of the geometry. Compare it with its usual size.

THE BEST MOVEMENT here: 0.95 m/s forwards with a slow turn to the right.

THE LIMIT: four rows and three unknowns leave one direction in which a contradiction can show itself. Which wheel slips cannot be seen from it: a slip at any of the four wheels gives the same pattern, only with other signs. A gyroscope adds one more row and helps.

A programmer uses np.linalg.lstsq and not the inverse of A^T A: it is numerically safer.`,
  );
  H.formula(s, 'B1_part1_eq_lsq', ['[[a|w]]  measured speeds of the wheels', '**ξ**  best movement (v_x, v_y, ω)'], 5.7, 1.35, 7.03, 1.25, { fs: 24, split: 3.2, size: 16 });
  D.table(
    s,
    [
      ['Wheel', 'Measured', 'Fits to the best movement', 'Residual'],
      ['Front left', '1.00 m/s', '0.95 m/s', '+0.05'],
      ['Front right', '1.00 m/s', '0.95 m/s', '+0.05'],
      ['Rear left', '1.00 m/s', '1.05 m/s', '−0.05'],
      ['Rear right', '[[a|0.80 m/s]]', '0.85 m/s', '−0.05'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [1.5, 1.6, 2.68, 1.25], fs: 16, rowH: 0.5 },
  );
  D.code(s, `xi, *_ = np.linalg.lstsq(A, w, rcond=None)\nresidual = w - A @ xi`, 5.7, 5.6, 7.03, 0.85, 15);

  // ──────────────── G2
  s = D.deep(
    'B1.G2',
    'Text left',
    'Count the freedoms: mobility and steerability',
    [
      'This item shows which movements a base can make at once, which only by manoeuvring, and why.',
      'Collect the “not sliding” rows in a matrix C. The **mobility** δ_m counts the movements that remain free at this moment.',
      'The **steerability** δ_s counts the steering angles that can be chosen independently. The front wheels of a car are linked: one angle (bicycle model).',
      'There are only **five families** of wheeled robots.',
    ],
    `FIVE FAMILIES (Campion, Bastin, Dandrea-Novel, 1996), under general assumptions: a stiff body, wheels that do not slip, and a base that can move at all.
The pair (mobility, steerability) names the family. Their sum tells how many of the three numbers x, y and direction can be controlled in the long run by choosing a turning point: 3 means full freedom to choose it, 2 means that the turning point is bound to a line.

(2,0) differential drive: the turning point lies on the axle.
(1,1) car: the turning point lies on the rear axle, the steering chooses where.
(1,2) two steered wheels that are not on one axle: any turning point, but the wheels must turn first.
(2,1) one steered wheel and free castors.
(3,0) omni, mecanum: everything at once.

WHY THE BICYCLE MODEL FOR A CAR: the two front wheels stand at different angles (41 and 30 degrees in our example). As two free rows they would have the rank 2, although the driver has only one steering wheel. C_s holds the rows of the steered wheels that can be turned independently.

Mobility is a statement about this moment. Which positions can be reached in the end is another question: for a car, all of them (next slide).

A robot with four swerve wheels belongs to the family (1,2): only two of the four steering angles are free. The others must follow, or wheels scratch.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, 'B1_part1_eq_dm', 5.85, 1.35, { fs: 23, w: 6.73, h: 1.0 });
  D.table(
    s,
    [
      ['Base', 'δ_m', 'δ_s', 'The turning point can lie'],
      ['Omni, mecanum', '3', '0', 'anywhere, at once'],
      ['Differential drive', '2', '0', 'on the line of the axle'],
      ['One steered wheel, free castors', '2', '1', 'on the line of its axle'],
      ['Car', '1', '1', 'on the line of the rear axle'],
      ['Two or more steered wheels', '1', '2', 'anywhere, after steering'],
    ],
    { x: 5.7, y: 2.6, w: 7.03, colW: [2.95, 0.65, 0.65, 2.78], fs: 16, rowH: [0.45, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  src(s, `Families: ${D.cite('campion1996')}.`, 5.7, 6.4, 7);

  s = D.deep(
    'B1.G2',
    'Text left',
    'Why four short moves shift a robot sideways',
    [
      'The rule “not to the side” limits the **speed**. It cannot be written as a rule for the position. Such a condition is called **nonholonomic**.',
      'The controls are “drive”, g₁, and “turn”, g₂. Do four short moves: drive, turn, drive back, turn back. The smaller they are, the better the shift points along the **Lie bracket** [g₁, g₂].',
      'This direction points to the side. Together with g₁ and g₂ it fills all three dimensions, so **every** position can be reached.',
    ],
    `THE LIE BRACKET
For two vector fields: [g1, g2] = (Dg2) g1 - (Dg1) g2. Here Dg2 = 0 and the derivative of g1 with respect to theta is (-sin, cos, 0). So the bracket is (sin theta, -cos theta, 0): at right angles to the direction of driving.

THE EXAMPLE IN THE PICTURE: a = 50 cm, 20 degrees. The robot ends 17.1 cm to the right and also 3.0 cm in front of the start: a (1 - cos phi) forwards, a sin phi to the side. For small angles the part forwards disappears faster than the part to the side. The bracket describes this limit. With the order turn, drive, turn back, drive back the shift goes to the left.

The rank of (g1, g2, [g1, g2]) is 3 everywhere. This is the condition of Chow for a system without drift: any two poses can be connected, even inside a small tube around any curve.

HOLONOMIC, the other case: a train on rails. Its condition can be integrated to a condition on the position.

FOR A CAR the turning also needs driving. One more bracket is needed, and the shift per cycle is smaller. This is why parking into a tight gap takes so many moves.

Murray and Sastry (1993) steer such systems with sine waves whose frequencies are chosen to produce the wanted bracket.`,
  );
  await H.fig(s, A + 'B1_part1_G2_four_moves.png', 'Four moves of a small robot: forwards 50 cm, turn left by 20 degrees, back 50 cm, turn right by 20 degrees. It ends 17 cm to the right of its start.');
  D.card(s, 5.7, 3.6, 7.03, 1.55);
  D.eq(s, 'B1_part1_eq_fields', 5.85, 3.6, { fs: 20, w: 6.73, h: 1.55 });
  D.card(s, 5.7, 5.35, 7.03, 1.0);
  D.txt(s, 'The bracket needs **two** small steps: half the size of each move gives a **quarter** of the shift.', { x: 5.95, y: 5.35, w: 6.55, h: 1.0, fontSize: 17, valign: 'middle' });
  src(s, `${cites('murray1993', 'lavalle2006')}.`, 5.7, 6.5, 7);

  s = D.deep(
    'B1.G2',
    'Text left',
    'What this costs, and what a planner does',
    [
      'The robot drives the way a, turns by φ, drives back the way a, and turns back. The shift to the side is a · sin φ.',
      'With small angles this is expensive: with 5° the robot drives a metre to gain 4 cm.',
      'Planners for cars therefore join pieces that a car can drive: arcs of the smallest radius and straight lines. The shortest such curves are known.',
    ],
    `NUMBERS
a = 0.5 m, so 1 m of driving each time. 20 degrees: 17.1 cm. 10 degrees: 8.7 cm. 5 degrees: 4.4 cm.

SHORTEST CURVES: Dubins (1957) for a car that only drives forwards, Reeds and Shepp (1990) for both directions. LaValle's free book explains both in chapter 15. C5 uses them.

ALTERNATIVES for a planner: sampling with the model of the car (kinodynamic planning), or a grid of prepared pieces (state lattice). Both are in C5.

FOR LEARNING: a policy that orders (v, omega) or (v, steering angle) can only order movements that exist. A policy that orders (dx, dy) needs a layer below that translates.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, 'B1_part1_eq_gain4', 5.85, 1.35, { fs: 24, w: 6.73, h: 1.0 });
  D.table(
    s,
    [
      ['Turn by φ', 'Way a, twice', 'Shift to the side'],
      ['20°', '1 m', '**17.1 cm**'],
      ['10°', '1 m', '8.7 cm'],
      ['5°', '1 m', '4.4 cm'],
    ],
    { x: 5.7, y: 2.6, w: 7.03, colW: [1.8, 2.8, 2.43], fs: 17, rowH: 0.5 },
  );
  D.card(s, 5.7, 4.9, 7.03, 1.4);
  D.txt(s, 'A neural network should order **v and ω**, or for a car v and the steering angle, and not a shift in x and y. Then it orders only what the body can do.', {
    x: 5.95, y: 4.9, w: 6.55, h: 1.4, fontSize: 17, valign: 'middle',
  });
  src(s, `Shortest curves for cars: ${D.cite('lavalle2006')}, chapter 15.`, 5.7, 6.45, 7);

  // ──────────────── G3
  s = D.deep(
    'B1.G3',
    'Text left',
    'Three omni wheels as a matrix',
    [
      'This item gives you the matrices of the common omnidirectional bases, and the answer to “what if one motor fails?”',
      'The wheels sit at 90°, 210° and 330° on a circle with the radius d. Each row is the general wheel equation from B1.G1.',
      'The matrix is square and has an inverse for every d > 0. So every movement has **exactly one** set of wheel speeds, and the wheels never work against each other.',
    ],
    `THREE OMNI WHEELS
Row i: -sin(alpha_i) v_x + cos(alpha_i) v_y + d omega, with alpha = 90, 210, 330 degrees. Here x points to the right in the animation of the main part, and positive wheel speeds turn the robot to the left.

READ IT BY COLUMNS: column 1 is what the wheels do for a drive along x: (-1, 1/2, 1/2). Column 2 for y: (0, -0.87, 0.87). Column 3 for turning: all the same.

THE SPEED LIMIT depends on the direction. With wheels limited to 1 m/s the robot reaches 1.0 m/s along x (wheel 1 is the limit) and 1.15 m/s along y (1 / 0.87).

CONDITION: the columns are orthogonal, so all directions are equally well supported by the wheels. For other angles between the wheels this is not so.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.0);
  D.eq(s, 'B1_part1_eq_omni3', 5.85, 1.35, { fs: 20, w: 6.73, h: 2.0 });
  D.table(
    s,
    [
      ['Movement', 'Wheel 1', 'Wheel 2', 'Wheel 3'],
      ['Along x with 1 m/s', '−1', '+0.5', '+0.5'],
      ['Along y with 1 m/s', '0', '−0.87', '+0.87'],
      ['Turning with 1 rad/s, d = 0.2 m', '+0.2', '+0.2', '+0.2'],
    ],
    { x: 5.7, y: 3.6, w: 7.03, colW: [3.13, 1.3, 1.3, 1.3], fs: 16, rowH: 0.5 },
  );
  D.txt(s, 'Speeds of the rims in m/s. With wheels limited to 1 m/s this base reaches 1.0 m/s along x and 1.15 m/s along y.', {
    x: 5.7, y: 5.75, w: 7.03, h: 0.7, fontSize: 16,
  });

  s = D.deep(
    'B1.G3',
    'Text left',
    'Four mecanum wheels, three movements',
    [
      'Each row has only plus and minus signs. The length **k** is half the distance between the axles plus half the distance between left and right wheels.',
      'Four motors make three movements, so one combination of wheel speeds moves nothing: front wheels against rear wheels. The wheels then only work **against each other**.',
      'A good program orders speeds that fulfil the condition below. If the motors do not follow exactly, the difference becomes slip and heat.',
    ],
    `MECANUM MATRIX
Order of the wheels: front left, front right, rear left, rear right. x forwards, y to the left.
Sideways to the left: (-1, +1, +1, -1). Turning to the left: (-k, +k, -k, +k).

THE COMBINATION THAT MOVES NOTHING: (1, 1, -1, -1). It is at right angles to all three columns. For the odometry this is the pattern of the "rest" in B1.G1.

FROM WHEEL SPEEDS TO MOVEMENT: the pseudo-inverse is the transposed matrix with simple factors, v_x = (FL + FR + RL + RR) / 4, v_y = (-FL + FR + RL - RR) / 4, omega = (-FL + FR - RL + RR) / (4k).

Taheri and others (2015) derive the same matrix with the angles written out.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.3);
  D.eq(s, 'B1_part1_eq_mec', 5.85, 1.35, { fs: 20, w: 6.73, h: 2.3 });
  D.card(s, 5.7, 3.85, 7.03, 0.95);
  D.eq(s, 'B1_part1_eq_fight', 5.85, 3.85, { fs: 22, w: 6.73, h: 0.95 });
  D.table(
    s,
    [
      ['Front left, front right, rear left, rear right', 'Movement'],
      ['+1, +1, +1, +1', 'forwards'],
      ['−1, +1, +1, −1', 'to the left'],
      ['+1, +1, −1, −1', '[[a|none, the wheels slip]]'],
    ],
    { x: 5.7, y: 4.98, w: 7.03, colW: [4.4, 2.63], fs: 15, rowH: 0.38 },
  );
  src(s, `${D.cite('taheri2015')}.`, 5.7, 6.62, 7);

  s = D.deep(
    'B1.G3',
    'Text left',
    'One motor fails: can it still move sideways?',
    [
      'It depends on **how** the motor fails.',
      '**The wheel turns freely:** three rows remain, and their matrix still has rank 3. Every movement is possible. The floor turns the free wheel.',
      '**The wheel is blocked:** its row becomes a condition, “this speed is zero”. Two free movements remain. Pure sideways is not one of them.',
    ],
    `ONE MOTOR FAILS
RANK TEST: take the 4 x 3 matrix, delete any one row, compute the rank: always 3.

FREE WHEEL, sideways to the left with 1 m/s: rows give (-1, +1, +1, -1). The three working motors turn as before. The free wheel turns with -1, driven by the floor. Its rollers and bearings brake a little, so the robot turns slightly and needs a correction from its controller. The force that can be used is smaller, too: one wheel no longer pushes.

BLOCKED WHEEL (gearbox stuck): row times movement = 0. For the front left wheel v_x - v_y - k omega = 0. Sideways alone (0, 1, 0) gives -1, not allowed. Allowed are, for example, the diagonal (1, 1, 0) and forwards with a turn (k, 0, 1).

IN PRACTICE a motor with a gearbox of high ratio is hard to turn from outside. It behaves more like a blocked wheel.`,
  );
  D.table(
    s,
    [
      ['Front left wheel', 'Turns freely', 'Is blocked'],
      ['What its row says', 'nothing', 'v_x − v_y − k ω = 0'],
      ['Free movements', '3', '2'],
      ['Forwards', '[[k|yes]]', '[[a|only with a turn]]'],
      ['Exactly to the side', '[[k|yes]]', '[[a|no]]'],
      ['Diagonal, forwards and left', '[[k|yes]]', '[[k|yes]]'],
          ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.75, 1.75, 2.53], fs: 16, rowH: 0.56 },
  );
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.txt(s, 'A motor with a high gear ratio is hard to turn from outside. It acts like a **blocked** wheel.', { x: 5.95, y: 5.5, w: 6.55, h: 1.0, fontSize: 17, valign: 'middle' });

  // ──────────────── G4
  s = D.deep(
    'B1.G4',
    'Text left',
    'Twelve lines: orders out, position in',
    [
      'This item gives you the program for two driven wheels, and a way to calculate how unsure the position is.',
      '**drive** turns an order (v, ω) into two wheel speeds and keeps the curve at the speed limit.',
      '**odometry** adds one step to the position. dl and dr are the ways of the two wheels since the last call.',
      'Test it: equal ways give a straight line, opposite ways leave x and y as they are.',
    ],
    `THE PROGRAM
drive: k is 1 when both wheels are below the limit, because LIMIT is one of the three numbers in max. Otherwise both wheels are multiplied by the same number below 1.

odometry: way and turn as on the main slide, then the direction in the middle of the step. The angle is kept between -pi and pi by atan2(sin, cos) when it is compared with another angle, not here.

COUNTERS OVERFLOW: a 32-bit counter jumps from its largest to its smallest value. Take the difference as a signed 32-bit number, then the jump disappears.

TIME: the program needs no time step for the position, only the two ways. For the speed (v, omega) it divides by the measured time between two calls, never by the planned time.

Checked with the numbers of the main slides: drive(0.20, 1.5) gives 0.055 and 0.22 m/s; one step with 50.6 and 60.7 mm from (1, 2, 30 degrees) gives (1.047, 2.029, 33.6 degrees).`,
  );
  D.code(
    s,
    `from math import cos, sin
B, LIMIT = 0.16, 0.22      # metres, m/s

def drive(v, w):
    left, right = v - w * B / 2, v + w * B / 2
    k = LIMIT / max(abs(left), abs(right), LIMIT)
    return k * left, k * right

def odometry(x, y, angle, dl, dr):
    way, turn = (dl + dr) / 2, (dr - dl) / B
    middle = angle + turn / 2
    return (x + way * cos(middle),
            y + way * sin(middle),
            angle + turn)`,
    5.7, 1.35, 7.03, 4.4, 15.5,
  );
  D.txt(s, 'Angles in radians, positive to the left.', { x: 5.7, y: 5.95, w: 7.03, h: 0.35, fontSize: 15, color: X.G });

  s = D.deep(
    'B1.G4',
    'Text left',
    'The exact step on an arc',
    [
      'If both wheel speeds stay constant during a step, the robot drives an arc with the radius R = way / turn. Then the new position can be written **exactly**.',
      'For a very small turn R becomes huge and the formula divides by almost zero. A program needs a second case for this.',
      'The middle direction is nearly as good. Its way is too long by a factor of only 1 + Δθ²/24.',
    ],
    `THREE WAYS TO ADD ONE STEP
OLD DIRECTION (Euler): error per step proportional to the square of the turn.
MIDDLE DIRECTION: the direction of the chord of an arc is exactly the middle direction. Only the length differs: chord = 2 R sin(turn / 2), arc = R x turn. The ratio is 1 + turn^2 / 24 for small turns. For a turn of 23 degrees (0.4 rad) this is 0.7 percent.
EXACT ARC: right as long as the wheel speeds are constant in the step.

NUMBERS in the table: circle with v = 0.5 m/s, omega = 0.8 rad/s, largest distance of the calculated points from the true circle during one round.

WHICH ONE? The middle direction. At 50 steps per second its error is far below that of the wheel radius, and it has no special case.

In the language of Lie groups the exact step is the exponential map of SE(2) (A2.G2).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.15);
  D.eq(s, 'B1_part1_eq_arc', 5.8, 1.35, { fs: 19, w: 6.83, h: 1.15 });
  D.table(
    s,
    [
      ['Steps per second', '2', '10', '50'],
      ['Turn in one step', '23°', '4.6°', '0.9°'],
      ['Old direction', '[[a|12.9 cm]]', '2.5 cm', '0.5 cm'],
      ['Middle direction', '0.8 cm', '0.03 cm', '0.00 cm'],
      ['Exact arc', '0', '0', '0'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [2.53, 1.5, 1.5, 1.5], fs: 17, rowH: 0.52 },
  );
  D.txt(s, 'Largest distance from a true circle with a radius of 0.625 m, driven at 0.5 m/s.', { x: 5.7, y: 5.6, w: 7.03, h: 0.35, fontSize: 15, color: X.G });

  s = D.deep(
    'B1.G4',
    'Text left',
    'Carrying the uncertainty along',
    [
      'The **covariance** P is a 3 × 3 table. Its diagonal holds the squared spreads of x, y and direction.',
      'Each step changes it in two ways. F carries the old uncertainty along: an error of the direction turns into an error of the position. G adds the new random errors of the two wheels.',
      'A common model: the variance of each wheel grows in proportion to its way. k is measured in metres per square root of a metre.',
    ],
    `ERROR PROPAGATION
F is the derivative of the odometry step with respect to the old pose, G the derivative with respect to the ways of the two wheels (dl, dr). Theta with a bar is the direction in the middle of the step.

G has the columns d(x, y, theta)/d(dl) and d(x, y, theta)/d(dr): (cos/2 + d sin/(2b), sin/2 - d cos/(2b), -1/b) and (cos/2 - d sin/(2b), sin/2 + d cos/(2b), 1/b).

THE MODEL Q: small independent errors add up like a random walk, so the variance (not the spread) grows with the distance. Chong and Kleeman (1997) use this model, because with it the result does not depend on the number of steps. Some programs use a spread proportional to the way of the step. Then the result changes with the step length: a common mistake.

OUR NUMBER: k = 0.0055 per root metre: 5.5 mm after 1 m, 11 mm after 4 m.

This prediction is one half of the Kalman filter (C3.3). The other half is a look at the world.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.05);
  D.eq(s, 'B1_part1_eq_cov', 5.85, 1.35, { fs: 27, w: 6.73, h: 1.05 });
  D.card(s, 5.7, 2.6, 7.03, 1.75);
  D.eq(s, 'B1_part1_eq_FG', 5.85, 2.6, { fs: 18, w: 6.73, h: 1.75 });
  D.code(
    s,
    `F = np.array([[1, 0, -d * sin(m)],
              [0, 1,  d * cos(m)],
              [0, 0,  1]])
Q = np.diag([k**2 * abs(dl), k**2 * abs(dr)])
P = F @ P @ F.T + G @ Q @ G.T`,
    5.7, 4.55, 7.03, 1.85, 15,
  );
  src(s, `Error model: ${cites('chong1997', 'thrun2005')}.`, 5.7, 6.55, 7);

  s = D.deep(
    'B1.G4',
    'Text left',
    'Direction like √s, side like s^1.5',
    [
      'On a straight line of the length s the equations can be solved. The spread of the direction grows with the root of s. The spread to the side grows with s to the power 1.5: **twice as far, 2.8 times as wrong**.',
      'The ellipse of the formula fits well after 2 m. After 8 m the real cloud is bent and leaves it: only half of the robots lie inside the “95%” ellipse.',
      'Coordinates that follow the arc describe the bent cloud much better.',
    ],
    `GROWTH
Numbers with b = 0.16 m, k = 0.0055: spread to the side after 1, 2, 4, 8, 16 m: 2.8, 7.9, 22, 64, 180 cm. Direction after 8 m: 7.9 degrees from the formula, 8.3 in the simulation.

WHY 1.5: the direction error is a random walk; the side error is its integral. The variance of the integral grows with s^3.

WIDE ROBOTS ARE BETTER: both formulas have b in the denominator. Twice the distance between the wheels, half the error.

INSIDE THE ELLIPSE: 90 percent of the robots after 2 m, 78 after 4 m, 50 after 8 m. The linear formula cannot describe the bend.

"THE BANANA DISTRIBUTION IS GAUSSIAN" is the title of a paper by Long and others (2012): if the pose is described with the exponential coordinates of SE(2) instead of x and y, a normal distribution fits much better. It is still an approximation, and with the large errors of our example a visible one. Modern filters use this.

THE TWO FORMULAS hold for a straight line, small angles, and random errors of the two wheels that are independent of each other.

Kelly (2004) gives closed solutions for any path. One result: on closed paths some errors cancel.`,
  );
  await H.fig(s, A + 'B1_part1_G4_ellipses.png', '400 simulated robots after 2, 4 and 8 m and the 95 percent ellipses of the linear formula. After 8 m the cloud is bent and leaves the ellipse.');
  D.card(s, 5.7, 4.75, 7.03, 1.45);
  D.eq(s, 'B1_part1_eq_grow', 5.85, 4.75, { fs: 24, w: 6.73, h: 1.45 });
  src(s, `Own simulation. ${cites('kelly2004', 'long2012')}.`, 5.7, 6.5, 7);

  // ──────────────── G5
  s = D.deep(
    'B1.G5',
    'Text left',
    'The square test: what to measure',
    [
      'After this item you can calibrate a robot with two driven wheels.',
      '**1.** Drive a square slowly, five times to the left and five times to the right.',
      '**2.** Measure the true position. Subtract the position from the odometry.',
      '**3.** Take the middle of the five points for each direction. The spread is random, the **middle is systematic**.',
    ],
    `UMBMARK (Borenstein and Feng, 1996)
You need a tape measure and about an hour.
SAFETY: the robot drives by itself and sees nobody. Keep the whole area free. Before you kneel down beside it to measure: power disconnected, checked.
The order of the subtraction matters: true position minus position from the odometry. The other way round both corrections go in the wrong direction.
Original test: square of 4 m x 4 m, five times in each direction, with a short stop after every side and turns on the spot, at 0.2 m/s. The robot was a LabMate with a nominal distance between the wheels of 340 mm.

TWO FAULTS, two fingerprints:
Type A: the turning angle in the corners is wrong by alpha (wrong distance between the wheels). In both directions the robot turns too much, or in both too little.
Type B: the straight sides are bent by beta (unequal wheels). To the left this adds to the turning, to the right it takes away from it.

A THIRD ERROR, the mean wheel radius: if both wheels are 1 percent larger, every turn is 1 percent too large (90.9 degrees), as if the distance between the wheels were wrong. On our square of 2 m the robot ends 9 cm beside the start. The test alone cannot tell the two apart. So measure one long straight drive first and correct the radius.

BEFORE YOU START: check the pressure of the tyres and load the robot as in real use.

THE MEASURE for the quality is the larger distance of the two middle points from the start.`,
  );
  D.table(
    s,
    [
      ['Fault in the robot', 'What the test shows', 'Where it acts'],
      ['Wrong distance between the wheels', 'Every corner wrong by [[t|α]]', 'While turning'],
      ['One wheel larger', 'Every side bent by [[a|β]]', 'On the straight sides'],
      ['Both wheels larger', 'Looks like the first row', 'Everywhere: test it first'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.45, 2.55, 2.03], fs: 16, rowH: [0.46, 0.95, 0.95, 0.95] },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.3);
  D.txt(s, '**Result:** distance from the start to the middle of the worse group.', { x: 5.95, y: 5.0, w: 6.55, h: 1.3, fontSize: 18, valign: 'middle' });
  src(s, `${D.cite('borenstein1996')}.`, 5.7, 6.5, 7);

  s = D.deep(
    'B1.G5',
    'Text left',
    'From the end points to two corrections',
    [
      '(x_L, y_L) is the middle of the end points of the squares to the left, (x_R, y_R) to the right. D is the side of the square, b the distance between the wheels.',
      '**Step 1:** the two angles α and β, in radians.',
      '**Step 2:** the ratio of the distances E_b, true to believed, and the ratio of the wheels E_d, right to left.',
      '**Step 3:** three new numbers for the program. c_L and c_R multiply the ways of the wheels.',
    ],
    `THE FORMULAS
Coordinates: start (0, 0), the first side along +x. End point = true position minus position from the odometry.

Step 1 averages two estimates, one from the x values and one from the y values. In the paper they stand as separate equations, valid for small angles. With large errors, as in our example, the two differ a lot, and their mean is much better than each one.

Step 2: E_b = true distance / believed distance. The program believes that it turned by 90 degrees, and it turned by 90 minus alpha. E_d = right wheel / left wheel, from the geometry of the bent side. It is an arc with the radius R = (D/2) / sin(beta/2). The outer wheel rolls on R + b/2, the inner one on R - b/2. Their ratio, multiplied by 2 sin(beta/2), is the formula on the slide. It also works for beta = 0, where R would be infinite.

RADIANS: alpha and beta come out in radians, so 90 degrees stands as pi/2 in the formula.

Step 3: the corrections keep the mean of the two wheels as it was, so the calibration does not change the length of straight lines.

If the errors are large, run the test a second time with the new numbers.`,
  );
  [['B1_part1_eq_alpha', '1'], ['B1_part1_eq_ebed', '2'], ['B1_part1_eq_corr', '3']].forEach((r, i) => {
    const y = 1.35 + i * 1.62;
    D.card(s, 5.7, y, 7.03, 1.45);
    D.dot(s, 5.85, y + 0.12, 0.42, X.DK, r[1], { fs: 16 });
    D.eq(s, r[0], 6.4, y, { fs: 19, w: 6.2, h: 1.45 });
  });
  src(s, `Equations after ${D.cite('borenstein1996')}.`, 5.7, 6.4, 7);

  s = D.deep(
    'B1.G5',
    'Text left',
    'A complete example with numbers',
    [
      'Our simulated robot has a right wheel that is 1% larger, and its wheels are 3% farther apart. Square of 2 m, random errors as before.',
      'The table shows what the formulas find without random errors: almost exactly the two faults.',
      'With random errors and five squares each way the result is less exact, and the robot is still **five times better**: 22 cm, not 113 cm.',
      'What remains is mostly random. More squares help, a longer formula does not.',
    ],
    `THE EXAMPLE
WITHOUT RANDOM ERRORS: end points left (0.333, -0.234), right (-0.463, -0.899) m. alpha = 2.84 degrees, beta = 6.91 degrees, R = 16.6 m. E_d = 1.0097 (true 1.01), E_b = 1.0326 (true 1.03). Corrections c_L = 0.9952, c_R = 1.0048, and b = 1.0326 x 160 mm = 165.2 mm. With all three the worse end point moves from 101 cm to 4 cm.

WITH RANDOM ERRORS (picture), five squares each way: middle left (0.26, -0.13), right (-0.43, -1.04). E_d = 1.0094, E_b = 1.045. The worse middle point goes from 113 cm to 22 cm. Single end points lie farther away: up to 130 cm before the correction and 40 cm after it.

COMPARE WITH THE PAPER: there the error fell by a factor of 10 to 22. Their robot had wheels 34 cm apart and drove on a good floor, so its random errors were much smaller than those of our narrow robot.

Program: B1_part1_odometry_simulation.py, functions square and umbmark.`,
  );
  await H.fig(s, A + 'B1_part1_G5_clusters.png', 'End points of five squares in each direction. The centre of the worse group lies 113 cm from the start before the correction and 22 cm after it.');
  D.table(
    s,
    [
      ['', 'True', 'Found'],
      ['Right wheel / left wheel, E_d', '1.010', '**1.0097**'],
      ['Distance true / believed, E_b', '1.030', '**1.0326**'],
      ['New b for the program', '164.8 mm', '**165.2 mm**'],
    ],
    { x: 5.7, y: 5.14, w: 7.03, colW: [3.83, 1.6, 1.6], fs: 14.5, rowH: 0.345 },
  );
  src(s, 'Own simulation. The table is calculated without random errors.', 5.7, 6.6, 7);

  s = D.deep(
    'B1.G5',
    'Text left',
    'Without a square: least squares on varied drives',
    [
      'Several **different** measured drives do the same. The change of the direction is **linear** in two unknowns, r_R/b and r_L/b.',
      'One line for each drive, solved by least squares. The positions then give b, if a drive **ends away from its start**.',
      'With a laser scanner no tape measure is needed. Its place on the robot is found **at the same time**.',
    ],
    `LEAST-SQUARES CALIBRATION
Delta phi_R and Delta phi_L are the angles of the wheels, from the encoders. The sums run over one drive.

Antonelli, Chiaverini and Fusco (2005): first the two ratios from the directions, then the scale from the positions. Both steps are linear, and the result comes with an estimate of its own uncertainty.

Censi, Franchi, Marchionni and Oriolo (2013): three parameters of the wheels and three of the sensor pose, from the scans of a laser scanner. Needs no known path.

THE SECOND STEP: calculate the drive once with b = 1 and the two ratios from step 1. This gives a displacement z for each drive. The true one, p, is b times as large. So b = sum of (z . p) / sum of (z . z).
With full circles only, every z is zero and this is 0 / 0: the directions fit, and nothing tells how large the robot is. So at least one drive must end clearly away from its start, for example an open curve.

THE DRIVES MUST BE DIFFERENT. The table of the sums (one line for each drive) must have the rank 2: at least two drives with a different ratio of left to right. Straight drives alone say nothing about b, full circles alone nothing either (see above). Drives that are nearly alike give a badly conditioned problem: small errors of the measurement become large errors of the result. Open curves in both directions are a good choice.

COUNT FULL TURNS: the change of direction must not jump from 180 to -180 degrees.

ONLINE: put the parameters into the state of the Kalman filter and let them adapt while driving. Use this with care: a slip can look like a change of the wheel radius.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.3);
  D.eq(s, 'B1_part1_eq_reg', 5.85, 1.35, { fs: 21, w: 6.73, h: 1.3 });
  D.table(
    s,
    [
      ['Method', 'Needs', 'Finds'],
      ['Square test', 'Tape measure, ten squares', 'Ratio of the wheels, b'],
      ['Least squares', 'True end pose of each drive', 'Both radii, b, uncertainty'],
      ['Laser scanner', 'Scans during varied drives', 'Radii, b, pose of the scanner'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [1.9, 2.45, 2.68], fs: 16, rowH: [0.46, 0.72, 0.72, 0.72] },
  );
  D.card(s, 5.7, 5.7, 7.03, 0.75);
  D.txt(s, 'Straight lines or full circles alone are not enough. **Drive open curves both ways.**', { x: 5.95, y: 5.7, w: 6.55, h: 0.75, fontSize: 17, valign: 'middle' });
  src(s, `${cites('antonelli2005', 'censi2013')}.`, 5.7, 6.55, 7);

  // ──────────────── G6
  s = D.deep(
    'B1.G6',
    'Text left',
    'Slip ratio and slip angle',
    [
      'This item shows how to calculate with slip.',
      'The **slip ratio** s compares the rim, r·ω, with the speed v_x over the floor. 0: no slip in this direction. 1: spinning on the spot. −1: a blocked wheel that slides.',
      'The **slip angle** α is the angle between where the wheel points and where it moves. A wheel that slides to the left gets a force to the right: hence the minus sign.',
      'A rolling tyre passes on a force only with a little slip.',
    ],
    `TWO KINDS OF SLIP
The example from the table "When the wheel slips": the wheels report 30 cm, the robot drove 10 cm. In the same time: s = (0.30 - 0.10) / 0.30 = 0.67.

The formula divides by the larger of the two speeds. So s stays between -1 and 1 as long as rim and floor move in the same direction: driving is positive, braking is negative. If the wheel turns backwards while the robot still slides forwards, s is below -1: rim -0.1 m/s, floor 0.2 m/s gives -1.5. Books use different signs. When both speeds are almost zero, the ratio has no meaning, and a program needs its own rule.

The slip ratio says nothing about slip to the side: with s = 0 the wheel can still slide sideways. For this there is the slip angle, alpha = -atan2(v_y, |v_x|).

THE SIGN: here a positive alpha gives a force to the left, F_y = C x alpha with a positive stiffness C, as in Rajamani and in C9.G1. The force points against the sideways movement. EXAMPLE: the wheel moves with 0.30 m/s forwards and 0.03 m/s to the left. alpha = -atan2(0.03, 0.30) = -5.7 degrees, so the force points to the right. A program without the minus sign would push the wheel even further to the left.

WHY A ROLLING TYRE SLIPS: the rubber in the contact patch is stretched while it passes on a force. Each piece enters the patch unstretched and leaves it stretched. So the wheel turns a little more than it moves, although no point needs to slide. For small forces this "creep" is proportional to the force.

FOR ODOMETRY: a robot that accelerates often, or pushes a load, measures too long a way. A passive measuring wheel without a motor has much less slip.

Books on vehicles: Rajamani (2012), Pacejka (2012).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'B1_part1_eq_slipr', 5.85, 1.35, { fs: 25, w: 6.73, h: 1.45 });
  D.table(
    s,
    [
      ['Situation', 'Rim', 'Floor', 'Slip ratio'],
      ['Rolling without a load', '0.30 m/s', '0.30 m/s', '0'],
      ['Pulling normally', '0.30 m/s', '0.29 m/s', '0.03'],
      ['Fast start on a wet floor', '0.30 m/s', '0.10 m/s', '[[a|0.67]]'],
      ['Stuck in sand', '0.30 m/s', '0', '[[a|1]]'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [2.98, 1.35, 1.35, 1.35], fs: 16.5, rowH: 0.52 },
  );
  src(s, `Definitions: ${D.cite('rajamani2012')}. The numbers are examples.`, 5.7, 6.0, 7);

  // chart: B1_part1_chart_data.py, key "tyre"
  s = D.deep(
    'B1.G6',
    'Text left',
    'More slip, more grip, and then less',
    [
      'The curves show the force that a wheel can pass on, divided by its load, against the slip.',
      'On the left side more slip gives more force: this part is **stable**. Behind the top the force drops, the wheel spins faster, and the force drops further.',
      'Traction control keeps the wheel on the left of the top.',
      'The shape comes from a formula of Hans Pacejka with fitted numbers. It describes measurements and does not explain them.',
    ],
    `THE GRIP CURVE
mu(s) = D sin(C arctan(B s)), a short form of the "magic formula". D is the height of the top, B x C x D the slope at the beginning, C the shape.

The parameters in the chart are our own examples for dry, wet and icy ground. They are not measured. The top of the dry curve lies at a slip of 11 percent.

FORCES TO THE SIDE have the same kind of curve, against the slip angle. For small angles: side force = stiffness x slip angle, with the sign of the last slide. This linear part is what the "dynamic bicycle model" uses for cars at higher speed.

BOTH TOGETHER: the tyre has one budget for driving, braking and steering. Drawn as a diagram it is called the friction circle: (F_x)^2 + (F_y)^2 cannot be larger than (mu x load)^2.

FOR SMALL INDOOR ROBOTS with hard wheels the top is reached very early. There one mostly works with simple Coulomb friction (A5).`,
  );
  lines(
    s,
    J.tyre.s,
    [
      ['Dry', J.tyre.dry, 's'],
      ['Wet', J.tyre.wet, 't'],
      ['Ice', J.tyre.ice, 'g'],
    ],
    5.7, 1.35, 7.03, 4.1,
    { title: 'Force divided by load', xt: 'Slip in percent', xu: 20, xf: '0', x1: 100, lo: 0, hi: 1.2, unit: 0.2, alt: 'Line chart: grip against slip for dry, wet and icy ground. Each curve rises to a top at small slip and then falls.' },
  );
  D.card(s, 5.7, 5.55, 7.03, 0.85);
  D.eq(s, 'B1_part1_eq_tyre', 5.85, 5.55, { fs: 21, w: 6.73, h: 0.85 });
  src(s, `Shape: ${cites('pacejka2012', 'rajamani2012')}. Parameters: own examples.`, 5.7, 6.55, 7);

  s = D.deep(
    'B1.G6',
    'Text left',
    'Skid steering: a wider robot in the calculation',
    [
      'With four fixed wheels or tracks, every curve needs slip to the side. The exact forces depend on the ground and the load.',
      'A simple model works well in practice: calculate as for two wheels, but with a **larger distance** χ·b.',
      'Find the factor χ (chi) by experiment: turn on the spot, compare the angle from the wheels with the angle from a gyroscope.',
      'Example: the tracks say 90° and the robot turned by 60°. So χ is 1.5.',
    ],
    `SKID STEERING
WHY IT WORKS: the turning points of the left and the right track do not lie on the tracks but farther outside. On one kind of ground and at moderate speed they stay nearly in the same place. Martinez and others (2005) found this for tracks, Mandow and others (2007) for wheels.

THE CALIBRATION (nobody within reach while the robot turns): chi = angle from the wheels / true angle. Turn ten full turns, not a quarter, then the error of the measurement becomes small.

A complete model has five to six numbers: the two turning points (x and y), and one scale for each side. chi alone assumes a robot that is the same left and right.

LIMITS: chi changes with the ground (asphalt, grass, carpet), with the load and its place, and with the radius of the curve. On a robot that changes ground, a gyroscope for the direction is better than any chi.

A robot with a short wheelbase and wheels far apart turns more easily: less sideways way for each wheel.`,
  );
  await H.fig(s, A + 'B1_part1_G6_skid_steer.png', 'A robot on two tracks turns to the left on the spot. The ends of the tracks scrape sideways. In the calculation the robot is 1.5 times as wide as it is.');
  H.formula(s, 'B1_part1_eq_skid', null, 5.7, 4.95, 7.03, 1.4, { fs: 24 });
  src(s, `${cites('martinez2005', 'mandow2007')}.`, 5.7, 6.5, 7);

  // ──────────────── G7
  s = D.deep(
    'B1.G7',
    'Text left',
    'Pure pursuit: derivation and program',
    [
      'This item derives the formula, gives the program, and shows how short the lookahead may be for a given delay.',
      'Put the robot at the origin, x forwards, y to the left. The arc starts straight ahead, so its centre lies beside the robot, at (0, R).',
      'The goal point (x, y) lies on this circle and at the distance L. R follows in one line.',
    ],
    `DERIVATION
Circle around (0, R) with the radius R: x^2 + (y - R)^2 = R^2. Multiply out: x^2 + y^2 = 2 R y. The left side is L^2. So 1/R = 2 y / L^2.

THE LINE WITH SIN AND COS turns the vector to the goal from the hall into the frame of the robot (A2.1, the inverse of a rotation). Only the second row is needed.

THE PROGRAM is the function of the exercise. It divides by the REAL distance to the goal and not by the lookahead that was set. This matters at the end of the path. There the exercise prolongs the last line by one lookahead beyond the end point, so the goal can be almost two lookaheads away. (A program that takes the end point itself as the goal gets a distance shorter than the lookahead, and at last a division by zero.)

THE GOAL MUST LIE AHEAD. Its part forwards is x = cos(heading) dx + sin(heading) dy. If x is not positive, the robot must first turn on the spot, or a car needs a new plan. Without this check a goal exactly behind the robot has y = 0, and the formula says "straight on", away from the goal. The robot of the exercise starts on the line and points along it, so its program does not need the check.

THE GOAL POINT (Coulter, 1992): first find the nearest point of the path, then go along the path until the distance is L. Starting at the nearest point avoids goal points on a part of the path that is already done.

FOR A CAR: steering angle = atan(wheelbase x curvature), measured at the middle of the rear axle.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'B1_part1_eq_ppd1', 5.8, 1.35, { fs: 19, w: 6.83, h: 1.35 });
  D.code(
    s,
    `from math import cos, hypot, sin

def pure_pursuit(x, y, heading, goal):
    dx, dy = goal[0] - x, goal[1] - y
    # how far to the left of the robot is the goal?
    side = -sin(heading) * dx + cos(heading) * dy
    return 2 * side / hypot(dx, dy) ** 2

curvature = pure_pursuit(x, y, heading, goal)
pilot.drive(speed, speed * curvature)`,
    5.7, 2.95, 7.03, 3.0, 14.5,
  );
  src(s, `${D.cite('coulter1992')}. Program: exercise B1_1, controllers/follow/follow.py.`, 5.7, 6.2, 7);

  s = D.deep(
    'B1.G7',
    'Text left',
    'Near the line it is a spring with a damper',
    [
      'Take a straight path and small errors: y is the distance from the line, θ the direction. The goal then lies at the side −y − Lθ.',
      'Insert this into the formula. The speed to the side is v·θ, the turning rate v·κ. The result is the equation of a **mass on a spring with a damper**.',
      'The damping is 0.71 for every speed and every lookahead. The robot returns with almost no overshoot.',
      'Only the pace changes: it is proportional to v / L.',
    ],
    `THE LINEAR MODEL
theta' = v kappa = v x 2 (-y - L theta) / L^2. y' = v theta. Together: y'' + (2v/L) y' + (2v^2/L^2) y = 0.

Compare with s^2 + 2 zeta w s + w^2: w = sqrt(2) v / L, 2 zeta w = 2 v / L, so zeta = 1 / sqrt(2) = 0.71. This value is often chosen by hand for controllers. Here it comes out by itself.

v / L is one divided by the lookahead TIME. This is the reason for the rule "think in seconds": with a constant lookahead time the robot has the same behaviour in time at every speed.

WHAT IT MEANS FOR THE EXERCISE: without delay there is no lookahead that is too short, as long as the motors follow. Experiment 7 shows it: 10 cm, no delay, largest error 0.9 cm.

The swinging in experiment 2 must therefore come from something that this model leaves out. The next slide adds it.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'B1_part1_eq_pplin', 5.85, 1.35, { fs: 25, w: 6.73, h: 1.45 });
  D.card(s, 5.7, 3.0, 7.03, 1.45);
  D.eq(s, 'B1_part1_eq_ppdamp', 5.85, 3.0, { fs: 25, w: 6.73, h: 1.45 });
  D.table(
    s,
    [
      ['Lookahead time L / v', '0.25 s', '0.5 s', '1 s'],
      ['Own frequency √2 v / L', '5.7 /s', '2.8 /s', '1.4 /s'],
      ['Damping', '0.71', '0.71', '0.71'],
    ],
    { x: 5.7, y: 4.75, w: 7.03, colW: [3.13, 1.3, 1.3, 1.3], fs: 16.5, rowH: 0.5 },
  );

  // chart: B1_part1_chart_data.py, key "stab"
  s = D.deep(
    'B1.G7',
    'Text left',
    'With a delay there is a shortest lookahead',
    [
      'The controller sees the position from τ (tau) seconds ago. In the equation this adds the factor e^(−τs).',
      'The solution is stable on a straight line only if the lookahead is longer than **1.92 × speed × delay**.',
      'The chart shows a robot that starts 5 cm beside the line. The numbers in the legend are L divided by v·τ.',
      'Just above the limit the robot swings for a long time. From about 3 on it settles quickly.',
    ],
    `THE LIMIT
Characteristic equation: s^2 + (2v/L s + 2v^2/L^2) e^(-tau s) = 0. At the limit s = i w.
Size: w^2 = sqrt((2 v w / L)^2 + (2 v^2 / L^2)^2). With W = w L / v: W^4 = 4 W^2 + 4, W = 2.197.
Phase: w tau = atan(W). So v tau / L = atan(2.197) / 2.197 = 0.5205 and L = 1.92 v tau.

We checked the limit by simulating the linear model: at 1.92 the swing keeps its size, at 1.8 it grows, at 2.0 it dies out slowly.

Ollero and Heredia (1995, 2007) did this analysis for straight and for circular paths, and compared it with experiments on real vehicles near the limit.

WHAT COUNTS AS DELAY: the age of the position, the computing time, the time until the motors have reached the new speed. Add them.

Chart: v = 0.4 m/s, tau = 0.20 s.`,
  );
  lines(
    s,
    J.stab.t,
    [
      ['1.7', J.stab['1.7'].map((q, i) => (i <= J.stab['1.7'].findIndex((z) => Math.abs(z) > 10) ? Math.max(-10, Math.min(10, q)) : null)), 'a'],
      ['2.0', J.stab['2.0'], 'p'],
      ['3.0', J.stab['3.0'], 's'],
      ['5.0', J.stab['5.0'], 't'],
    ],
    5.7, 1.35, 7.03, 3.75,
    { title: 'Distance from the line in cm, for four values of L / (v·τ)', xt: 'Time (s)', xu: 1, xf: '0', x1: 5, lo: -10, hi: 10, unit: 5, ls: 2.5, alt: 'Line chart: with L = 1.7 v tau the swing grows, with 2.0 it dies out very slowly, with 3 and 5 it settles in one to two seconds' },
  );
  D.card(s, 5.7, 5.25, 4.2, 1.15);
  D.eq(s, 'B1_part1_eq_ppchar', 5.75, 5.25, { fs: 17, w: 4.1, h: 1.15 });
  D.card(s, 10.05, 5.25, 2.68, 1.15);
  D.eq(s, 'B1_part1_eq_pplim', 10.1, 5.25, { fs: 21, w: 2.58, h: 1.15 });
  src(s, `Own calculation. Method: ${cites('ollero1995', 'heredia2007')}.`, 5.7, 6.55, 7);

  s = D.deep(
    'B1.G7',
    'Text left',
    'The limit explains the experiments',
    [
      'In the exercise the position is 0.15 s old, and the motors need about 0.05 s: τ is about 0.20 s.',
      'The two lost runs lie clearly **below the limit of 1.92**. The run at 0.8 m/s lies just below it.',
      'The limit is for an endless straight line. Every bend pushes the robot off it. So keep a distance from the limit.',
    ],
    `COMPARISON WITH WEBOTS
L / (v tau) with tau = 0.20 s:
Experiment 1: 0.30 / 0.08 = 3.75. Arrives, largest error 4.7 cm.
Experiment 2: 0.10 / 0.08 = 1.25. Lost after 18.1 s.
0.8 m/s: 0.30 / 0.16 = 1.87. Arrives with a largest error of 17.5 cm. Just below the limit a swing grows so slowly that the path ends before the robot is lost.
Experiment 4: 0.30 / 0.20 = 1.50. Lost after 5.9 s.
Experiment 5: 0.45 / 0.20 = 2.25. Arrives, 6.4 cm.

THE 0.05 s FOR THE MOTORS is our estimate for this simulated robot. It is not measured separately. Three things are mixed here: the position is really 0.15 s old (a delay); in our simple simulation the motors follow with a time constant of 0.05 s (a lag); in Webots the acceleration of the wheels is limited to 1.6 m/s^2 (a limit, which matters mostly at the start). Adding delay and lag is a common approximation, not a law. With a delay of 0.15 s alone the ratios are a third larger; experiment 4 then lies at 2.0, just above the limit, and is lost in the simulation all the same.

BEST VALUES from the simple simulation: a lookahead time of about 0.53 s with 0.20 s of delay and lag together: more than two and a half times as long.

FOR A REAL ROBOT: measure the delay first. Order a slow turn on the spot while nobody is within reach, and compare the time stamps of the gyroscope and of the position. Turning the robot by hand also works, but only when the power of the motors is disconnected and checked, while the sensors stay on.`,
  );
  D.table(
    s,
    [
      ['Run', 'L / (v·τ)', 'Result in Webots'],
      ['2: L = 0.10 m, 0.4 m/s', '[[a|1.25]]', '[[a|lost after 18 s]]'],
      ['4: L = 0.30 m, 1.0 m/s', '[[a|1.50]]', '[[a|lost after 6 s]]'],
      ['L = 0.30 m, 0.8 m/s', '1.87', 'up to 17.5 cm off'],
      ['5: L = 0.45 m, 1.0 m/s', '[[k|2.25]]', '[[k|up to 6.4 cm off]]'],
      ['1: L = 0.30 m, 0.4 m/s', '[[k|3.75]]', '[[k|up to 4.7 cm off]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.75, 1.4, 2.88], fs: 16.5, rowH: 0.56 },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.2);
  D.txt(s, 'Measure the delay first. Begin your tests with a lookahead of **3 × speed × delay**.', { x: 5.95, y: 5.0, w: 6.55, h: 1.2, fontSize: 18, valign: 'middle' });
  src(s, 'Webots R2027a. The 0.05 s are our estimate.', 5.7, 6.4, 7);

  // ──────────────── G8
  s = D.deep(
    'B1.G8',
    'Text left',
    'What the front wheel does to the distance',
    [
      'This item shows why Stanley’s rule always leads back to the path, and where its limits are.',
      'The front wheel moves in the direction in which it is **steered**. Relative to the path this is the angle δ − ψ. So the distance e shrinks with v · sin(δ − ψ).',
      'Insert the rule: δ − ψ is exactly the second angle, arctan(k·e/v). The direction ψ drops out.',
      'One simple equation for e remains.',
    ],
    `DERIVATION
Signs: e > 0 when the path lies to the left of the front wheel, all angles positive to the left. The front wheel moves with the speed v in the direction theta + delta. The path has the direction theta + psi. The part of the speed towards the path is v sin(delta - psi), so e' = -v sin(delta - psi).

With delta - psi = arctan(k e / v) and sin(arctan(q)) = q / sqrt(1 + q^2):
e' = -k e / sqrt(1 + (k e / v)^2).

e and e' always have opposite signs. So e goes to zero from every distance. Hoffmann and others (2007) prove global asymptotic stability for the kinematic model.

THE TRICK is the choice of the point. At the front axle the steering acts directly on e. Measured at the rear axle, the steering acts on the direction first, and the direction on the distance: a system of second order, as with pure pursuit.

ASSUMPTIONS: v is the speed of the front wheel and larger than zero, no slip, no delay, a steering that reaches every angle at once, a path with small curvature. A real steering stops at 30 to 40 degrees. While it stands at this stop, the equation does not hold.`,
  );
  H.formula(s, 'B1_part1_eq_stde', ['the distance shrinks with the part', 'of the speed towards the path'], 5.7, 1.35, 7.03, 1.35, { fs: 26, split: 3.6, size: 16 });
  H.formula(s, 'B1_part1_eq_stan', ['Stanley’s rule from the main part'], 5.7, 2.9, 7.03, 1.35, { fs: 24, split: 3.6, size: 16 });
  D.card(s, 5.7, 4.45, 7.03, 1.75);
  D.eq(s, 'B1_part1_eq_stsol', 5.8, 4.45, { fs: 20, w: 6.83, h: 1.75 });
  src(s, `After ${D.cite('hoffmann2007')}, with the signs of this lecture.`, 5.7, 6.4, 7);

  // chart: B1_part1_chart_data.py, key "stan"
  s = D.deep(
    'B1.G8',
    'Text left',
    'Far away and near: two ways to return',
    [
      '**Far from the path** (k·e much larger than v) the car drives straight towards it. The distance shrinks with the full speed v.',
      '**Near the path** the distance falls as e^(−kt). It halves in the same time again and again, 0.28 s with k = 2.5.',
      'Near the path the speed has no influence on the **time** of the return. So a fast car returns on a longer way, with a smaller steering angle.',
    ],
    `READING THE CHART
Start 3 m beside a straight path, k = 2.5 per second.
v = 3 m/s: k e / v = 2.5 at the beginning. The car first drives towards the path with nearly full speed: an almost straight line in the chart.
v = 20 m/s: k e / v = 0.4. The curve is an exponential from the beginning.

After 2 s the distances are a few centimetres in the two faster cases.

HALF TIME: ln 2 / k = 0.277 s.

ACCELERATION TO THE SIDE: with a fixed time of return, the side acceleration near the path is about k^2 e, for every speed. For e = 0.5 m and k = 2.5: 3 m/s^2. This is a second reason to keep k small on slippery ground, in addition to the delay.

THE UNIT of k is one per second. k is one divided by the time of return.`,
  );
  lines(
    s,
    J.stan.t,
    [
      ['3 m/s', J.stan['3'], 's'],
      ['6 m/s', J.stan['6'], 't'],
      ['20 m/s', J.stan['20'], 'a'],
    ],
    5.7, 1.35, 7.03, 5.0,
    { title: 'Distance of the front wheel from the path in metres', xt: 'Time (s)', xu: 1, xf: '0', x1: 4, lo: 0, hi: 3, unit: 0.5, alt: 'Line chart: three cars return to a path from 3 m. The slow one first follows a straight line, the fast one an exponential curve.' },
  );
  src(s, 'Own calculation with k = 2.5 per second.', 5.7, 6.55, 7);

  s = D.deep(
    'B1.G8',
    'Title only',
    'Where the simple rule ends',
    null,
    `LIMITS AND REPAIRS
STANDING STILL: k e / v grows without limit for small v, and the steering reacts to every noise. Add a constant to v.

REVERSE: the wheel in front of the movement is now the rear wheel, and it cannot be steered. Use the rear axle and another law, or drive pure pursuit with a goal point behind the car.

SHARP CORNERS: the rule knows only the direction of the path at the nearest point. It turns when the front wheel has reached the corner. Pure pursuit turns earlier. A term with the curvature of the path ahead helps.

DELAY: distance and direction are both late. Then the direction does not drop out any more. For small errors on a straight line, with a = v / wheelbase: s^2 + ((a + k) s + a k) e^(-tau s) = 0. The size gives w^4 = (a + k)^2 w^2 + (a k)^2 and the phase tau = atan((a + k) w / (a k)) / w. With k = 2.5 per second and a wheelbase of 2.7 m the largest delay is 0.37 s at 3 m/s, 0.27 s at 6 m/s and 0.14 s at 20 m/s. We checked the values with a simulation. At high speed the direction is the critical part: a must then be small compared with 1 / tau, whatever k is. If only the distance were late, the limit would be k tau < pi / 2 at every speed, which is much too optimistic.

TYRES: at high speed in a bend a car must point a little to the inside or outside of the path. The authors of the rule added terms for the tyres and for the slow steering motor. In the race of 2005 they measured a root mean square error of 0.1 m.

BEYOND BOTH: a predictive controller with the dynamic bicycle model.`,
  );
  D.table(
    s,
    [
      ['Situation', 'What happens', 'What helps'],
      ['**Almost standing**', 'Division by a tiny speed: it trembles', 'Add a small constant to v'],
      ['**Driving backwards**', 'The steered wheel is now behind', 'Another rule, for the rear axle'],
      ['**Sharp corner**', 'It begins to turn only at the corner', 'Use the curvature of the path ahead'],
      ['**Position is late**', 'It swings. The limit at 6 m/s: 0.27 s, at 20 m/s: 0.14 s', 'Shorten the delay, drive slower'],
      ['**Fast bend**', 'The tyres slip to the side, an error remains', 'A model of the tyres'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 4.65, 4.58], fs: 17, rowH: [0.48, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  D.txt(s, 'With extra terms for tyres and steering, the error in the race was **0.1 m** (root mean square).', { x: 0.6, y: 5.85, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `${D.cite('hoffmann2007')}. Limits for the delay: own calculation, k = 2.5 per second.`, 0.6, 6.55);

  // ──────────────── G9
  s = D.deep(
    'B1.G9',
    'Text left',
    'Two passes over the path',
    [
      'After this item you can turn any path into a plan of speeds, in a dozen lines of code.',
      'The path is a list of points with the distance ds. Each point has a curvature κ.',
      '**First** take the limit of the bend at each point.',
      '**Forwards:** no faster than the motors can accelerate.',
      '**Backwards** from the end: no faster than the brakes allow.',
    ],
    `THE ALGORITHM
From v^2 = v0^2 + 2 a s: the largest speed after the way ds is sqrt(v0^2 + 2 a ds).

WHY TWO PASSES ARE ENOUGH: the forward pass makes every step upwards possible. The backward pass lowers some values and makes every step downwards possible. The result is the fastest plan for these limits.

CURVATURE FROM POINTS: change of direction divided by the way, over a few points. Over too few points it is noisy, and the plan brakes for bends that do not exist.

LINK TO ARMS: for a robot arm the same idea works along a path of joint angles, with the limits of all joints (A2 part 2). There it is called time-optimal path parameterisation.

WHERE A LINE MEETS A BEND, take the curvature of the bend. A mean over both would allow a speed that is too high.

TIME: a piece of the path takes 2 ds / (v[i] + v[i+1]), because its mean speed counts.

IF THE ROBOT MUST STOP at the end, set v[-1] = 0 before the backward pass.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, 'B1_part1_eq_prof', 5.8, 1.35, { fs: 15, w: 6.83, h: 1.0 });
  D.code(
    s,
    `import numpy as np
from math import sqrt

def plan(curvature, ds, top, side, gas, brake):
    v = np.minimum(top, np.sqrt(
            side / np.maximum(abs(curvature), 1e-6)))
    v[0] = min(v[0], 0.1)      # start slowly
    for i in range(1, len(v)):         # forwards
        v[i] = min(v[i],
                   sqrt(v[i-1]**2 + 2 * gas * ds))
    for i in range(len(v) - 2, -1, -1):   # backwards
        v[i] = min(v[i],
                   sqrt(v[i+1]**2 + 2 * brake * ds))
    return v`,
    5.7, 2.55, 7.03, 3.95, 14.5,
  );

  s = D.deep(
    'B1.G9',
    'Text left',
    'Which limit costs the most time?',
    [
      'The plan answers questions about the design before the robot is built. Here is the path of the exercise with different limits.',
      'Twice the top speed brings almost nothing: this path has seven bends in 9.5 m.',
      'More push to the side brings the most. It needs a lower load or better grip.',
      'In a long corridor the answer would be different.',
    ],
    `WHAT EACH LIMIT COSTS
Path of the exercise, 9.55 m, radii from 0.25 m. Start at 0.1 m/s, no stop at the end.
As in the main part (1.0 m/s, side 0.5, gas and brake 0.6 m/s^2): 18.2 s.
Top speed 2.0 m/s: 18.1 s. The robot reaches 1.3 m/s on the first straight part.
Gas and brake 1.2: 16.8 s. Side 1.0: 14.5 s. Both: 13.5 s.

COMPARE WITH THE EXERCISE: experiment 5 needs only 9.7 s, without any braking. There the tightest bends ask for 1.0^2 / 0.25 = 4 m/s^2. From the track of the robot we calculate up to 3.6 m/s^2. The simulated robot is low and has good tyres. With a cup of coffee on it, 9.7 s would not be possible.

THE FRICTION CIRCLE: braking and turning share the grip. A better plan uses, at each point, only what the bend leaves for the brakes: a_brake = sqrt(a_max^2 - (v^2 kappa)^2). The two passes work in the same way.`,
  );
  D.table(
    s,
    [
      ['Limits', 'Time for 9.5 m'],
      ['**Main part:** 1.0 m/s, side 0.5, gas and brake 0.6', '18.2 s'],
      ['Top speed 2.0 m/s', '18.1 s'],
      ['Gas and brake 1.2 m/s²', '16.8 s'],
      ['Push to the side 1.0 m/s²', '[[k|14.5 s]]'],
      ['Side 1.0, gas and brake 1.2 m/s²', '[[k|13.5 s]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [5.03, 2.0], fs: 17, rowH: [0.48, 0.85, 0.56, 0.56, 0.56, 0.56] },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.1);
  D.txt(s, 'Change one limit at a time and compare the **times**.', { x: 5.95, y: 5.2, w: 6.55, h: 1.1, fontSize: 18, valign: 'middle' });
  src(s, 'Own calculation on the path of the exercise.', 5.7, 6.5, 7);

  // ──────────────── G10
  s = D.deep(
    'B1.G10',
    'Text left',
    'MPPI: one round of the calculation',
    [
      'This item gives you the algorithm, its settings, and its typical failures.',
      'u is the present plan: one order for each of the 56 steps. ε are random changes with the spread σ.',
      'Make K plans u + ε, drive each one in the model, add up its penalties S.',
      'Change the plan by the weighted average of the changes. **Check it**, send the first order, shift the plan, start again.',
    ],
    `THE ALGORITHM (Williams and others, 2017 and 2018)
Everything runs on arrays, so that all K plans are calculated at once (NumPy, or a graphics card).

S is the sum of the penalties along the way. The theory adds the term lambda u^T Sigma^-1 epsilon in every step. It can be positive or negative: a change in the same direction as the present order costs something, a change against it gives something back. It corrects for the fact that the random plans were made around the present plan and not around zero (importance sampling). Without it the method still works in many cases, but it is no longer the one derived in the papers.

lambda is the temperature, Sigma the covariance of the random changes.

THE CHECK before sending: collides(state, u) drives the averaged plan in the model and tells whether it touches an obstacle. It is needed, because the average of two good plans can hit the obstacle between them. Then the program orders "stop" and begins the next round with an empty plan. This helps only if the obstacle was seen, and if the robot can brake in the free space that is left. It does not replace a protective device for people (E3).

model, penalty, collides and send are functions of your robot; K, T, sigma, lam and rng = np.random.default_rng() are set before the loop.

WARM START: the plan of the last round, shifted by one step, is the start of the new one. So the method improves the plan over many rounds, although each round makes only one step.

THE MODEL can be the two lines of a differential drive, a dynamic bicycle model, or a trained neural network. In the paper of 2017 it is a neural network, learned from driving data.

COST: K x T steps of the model per round: 1,000 x 56 = 56,000.`,
  );
  D.code(
    s,
    `eps = rng.normal(0, sigma, (K, T, 2))  # K plans
x = np.tile(state, (K, 1))
S = np.zeros(K)
for t in range(T):
    x = model(x, u[t] + eps[:, t])       # all K at once
    S += penalty(x)
    S += lam * (u[t] * eps[:, t] / sigma**2).sum(1)
w = np.exp(-(S - S.min()) / lam)
w /= w.sum()
u += np.einsum('k,kti->ti', w, eps)      # new plan
if collides(state, u):                   # check it
    u[:] = 0                             # stop
send(u[0])
u = np.vstack([u[1:], u[-1:]])           # shift`,
    5.7, 1.35, 7.03, 3.9, 14,
  );
  D.card(s, 5.7, 5.4, 7.03, 1.0);
  D.eq(s, 'B1_part1_eq_mc', 5.85, 5.4, { fs: 20, w: 6.73, h: 1.0 });
  src(s, `After ${cites('williams2017', 'williams2018')}.`, 5.7, 6.55, 7);

  // picture: B1_part1_pictures_path_following.py, part "weights"
  s = D.deep(
    'B1.G10',
    'Text left',
    'The temperature: how strict is the choice?',
    [
      'The number λ (lambda) says how much worse a plan may be and still count. It has the unit of the penalties and is called **temperature**, as in the softmax of a neural network.',
      '**Small λ:** a handful of plans decide. The order trembles from round to round.',
      '**Large λ:** many mediocre plans count, and the average becomes careless.',
      'The number n_eff tells how many plans really count.',
    ],
    `TEMPERATURE
The picture shows the same 1,000 random plans three times, with three temperatures. Only the weights differ. Effective number of plans: about 6, 96 and 478.

SUBTRACTING THE SMALLEST PENALTY changes nothing in the weights, because the factor cancels. It prevents numbers like exp(-5000), which a computer rounds to zero for all plans.

THE AVERAGE OF TWO GOOD PLANS CAN BE BAD: one passes the obstacle on the left, one on the right, the average drives into it. With many random plans one side usually has the lower penalty and wins after a few rounds. A small lambda helps here. Therefore the program calculates the averaged plan once more and checks it before the first order is sent.

SETTING IT: look at n_eff. A few percent of K is a common aim. Some programs adapt lambda in every round to keep n_eff constant.

WITH THE THREE PLANS of the main part (penalties 1, 2, 5): lambda = 0.3 gives weights 0.97, 0.03, 0.00; lambda = 1 gives 0.72, 0.27, 0.01; lambda = 5 gives 0.44, 0.36, 0.20.`,
  );
  await H.fig(s, A + 'B1_part1_G10_weights.png', 'The same thousand plans with the temperatures 0.03, 0.3 and 10. About 6, 96 and 478 plans count. With the highest temperature the average leaves the path.');
  D.card(s, 5.7, 4.5, 7.03, 1.95);
  D.eq(s, 'B1_part1_eq_mw', 5.8, 4.5, { fs: 19, w: 6.83, h: 1.1 });
  D.eq(s, 'B1_part1_eq_neff', 5.8, 5.5, { fs: 19, w: 6.83, h: 0.9 });
  src(s, 'Own simulation with 1,000 plans.', 5.7, 6.55, 7);

  s = D.deep(
    'B1.G10',
    'Text left',
    'Settings, and what goes wrong',
    [
      'The numbers on the right are the default values of the controller in Nav2, the navigation software of ROS 2.',
      '**Stands still in a corner:** all plans hit something. The planner must help.',
      '**Trembles:** too few plans, or λ too small.',
      '**Drives into obstacles:** a penalty guarantees nothing. Check the averaged plan before driving it, and **stop** if it collides.',
    ],
    `SETTINGS
Nav2 documentation (December 2026): 1,000 plans at 50 rounds per second, or 2,000 at 30. 56 steps of 0.05 s = 2.8 s. The time step must not be shorter than the time of one round.

SPREAD OF THE SPEED 0.2 m/s: larger values find more, and tremble more.

LOOKAHEAD: 2.8 s at 0.5 m/s are 1.4 m. The part of the map that the robot knows must be at least as large, or the plans end in unknown space.

COLLISIONS: give them a penalty that no sum of the others can reach. This is necessary and not sufficient. Two safe plans, one on each side of an obstacle, can have an average that hits it. Only a check of the averaged plan, with a rule for stopping, finds this.

HOW TO TUNE: start with an empty hall and only two penalties (path, speed). Then add obstacles. Then everything else, one at a time. Watch n_eff.

COMPARE WITH OTHER PREDICTIVE CONTROLLERS: methods with derivatives (iLQR, SQP) need fewer calculations and find a precise optimum near their start. They need smooth penalties. MPPI needs none, and pays with computing time and random trembling. It also works with a model of which only simulations exist.`,
  );
  D.table(
    s,
    [
      ['Setting', 'Default', 'Larger means'],
      ['Number of plans K', '1,000', 'smoother, more computing'],
      ['Steps T × time step', '56 × 0.05 s', 'looks farther ahead'],
      ['Spread of the speed', '0.2 m/s', 'finds more, trembles more'],
      ['Rounds per plan', '1', 'better plan, more computing'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.6, 1.65, 2.78], fs: 16.5, rowH: 0.56 },
  );
  D.card(s, 5.7, 4.45, 7.03, 1.6);
  D.txt(s, 'Tune in an empty hall first, with two penalties: **path and speed**. Then add the others one at a time.', { x: 5.95, y: 4.45, w: 6.55, h: 1.6, fontSize: 18, valign: 'middle' });
  src(s, `Default values, December 2026: ${D.cite('nav2_mppi')}.`, 5.7, 6.3, 7);

  await D.save(path.join(__dirname, '../decks/B1_1_How_Does_It_Roll.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
