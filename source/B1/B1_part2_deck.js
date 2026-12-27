// Deck B1_2 "Legs, wings and fins": legs, drones, water, space, moving arms, unusual bodies.
//   node B1/B1_part2_deck.js            writes decks/B1_2_Legs_Wings_and_Fins.pptx
// Numbers: B1_part2_numbers.py. Charts: B1_part2_chart_data.py and B1_part2_animations_quadrotor.py. Pictures: see the comment at each slide.
const fs = require('fs'),
  path = require('path');
const NAME = 'Legs, wings and fins';
const H = require('../lib/head.js')('B1', NAME, 2, 'B1_part2_title_picture.jpg');
const { D, pres, X, C, A, G, S, md, fa, tb, src, opener, cap, lines, big, box, rows, roadmap, takeaway, check, HX, cites } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'B1_part2_chart_data.json'), 'utf8'));
const K = JSON.parse(fs.readFileSync(path.join(__dirname, 'B1_part2_chart_data_calculated.json'), 'utf8'));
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
// a native bar chart in the colours of the course
const bar = (s, labels, vals, cols, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, [{ name: o.name || 'value', labels, values: vals }], {
    x,
    y,
    w,
    h,
    barDir: o.dir || 'bar',
    chartColors: cols,
    barGapWidthPct: o.gap || 45,
    ...D.chartFonts,
    catAxisLabelFontSize: 15,
    catAxisLabelColor: X.INK,
    ...(o.dir === 'col' ? {} : { catAxisOrientation: 'maxMin' }),
    valAxisHidden: true,
    valGridLine: { style: 'none' },
    valAxisMinVal: 0,
    valAxisMaxVal: o.hi,
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || '#,##0',
    dataLabelFontSize: 16,
    dataLabelFontBold: true,
    showLegend: false,
    showTitle: true,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: o.alt || o.title,
    objectName: o.title,
  });
(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture B1, part 2', 'Walking, flying, swimming, floating in space, grasping', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
Part 1 was about wheels. A wheel needs a floor that somebody has built. Most of the world has no such floor: stairs, forests, rivers, the air, the inside of a pipe, space. Today we look at the bodies for these places.

THE THREAD: for every body we ask the same two questions. What keeps it up? How does it steer?

HOW B1 IS DIVIDED
Part 1: wheels, odometry, following a path. Part 2, this deck: legs, propellers, tracks, boats, submarines, spacecraft, arms on moving bodies, and unusual bodies.

TWO LAYERS
The slides up to "Sources" are for everybody. They need school geometry and part 1. The slides after "Go deeper" (B1.G11 to B1.G21) are for readers who want the equations, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved. The exercise belongs to B1.4.

The pictures are rendered from open models, drawn, or calculated. The dog on this slide is a Unitree Go2, the drone a Skydio X2.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 240 minutes, without the quiz at the end. Suggested split over three sessions: B1.3 with the opening (about 60 minutes), B1.4 with the exercise (about 80 minutes), then B1.5, B1.6 and B1.8 (about 100 minutes).

SHORT VERSION (90 minutes): the two questions; in B1.3 the support area, "fall, and catch yourself" and the step after a push; in B1.4 everything up to "Four loops, one inside the other"; in B1.5 "weigh nothing" and the slide on moving in space; in B1.6 "The base moves, the hand stays"; the exercise and the five sentences.

WHAT THEY NEED: the loop "sense, think, act" from A1, speed and angles, and from part 1 the idea that a body decides which movements are easy.

This is a tour. After it, students can explain how each of these machines works and choose between them. The drone is treated in more detail, because its controller is the exercise.`,
  );
  roadmap(
    s,
    [
      ['B1.3', 'How do legs walk?', 'Balance, falling and catching yourself, gaits, learning in simulation', '45 min', X.A],
      ['B1.4', 'How does it stay up?', 'Four propellers, four loops, one battery, and the rules', '60 min', X.S],
      ['B1.5', 'Mud, waves, deep water, space', 'Tracks, boats, submarines, and robots that float', '45 min', X.T],
      ['B1.6', 'An arm that can move', 'Mobile manipulators, the bodies for homes and shops', '25 min', X.OK],
      ['B1.8', 'What else can a body be?', 'Soft, long, made of modules, tiny', '25 min', X.INK],
    ],
    12.13,
    0.82,
    0.93,
  );
  D.txt(s, '**In the exercise** you tune the autopilot of a small drone. Six numbers decide between a calm flight and a crash.', { x: 0.6, y: 6.15, w: 12.1, h: 0.5, fontSize: 18 });

  D.courseMap(
    'B1',
    `COURSE MAP (1 min)
B1 is about whole robots. Part 2 opens many doors: walking and humanoids continue in B4 (whole-body motion), learned walking in D2, grasping in B2, the estimate of position and tilt from several sensors in C3, swarms in E1, water, space and fields in E5.

For newcomers this deck comes after A2 and A6. The loop with a gain, overshoot and delay are known from there. Every slide says in one line what it needs.`,
  );

  // picture: B1_part2_pictures_legs.py, part "five"
  s = D.slide(
    'Title only',
    'Every body answers two questions',
    null,
    `TWO QUESTIONS (3 min)
Let the class fill in the lower row before you show it: how does each one steer?

LEG: it pushes on the ground. It steers with the place of the next foot.
PROPELLER: it throws air down. A drone steers by leaning.
BOAT: it pushes water aside until the weight of this water equals its own weight. It steers with a rudder or with two propellers.
SUBMARINE: it weighs as much as the water it pushes away. Several propellers move it in every direction.
SPACECRAFT: nothing holds it up. It falls around the Earth. It steers with gas jets and turns with wheels inside its body.

A WHEEL, for comparison: the floor carries it, and friction to the side steers it.

Come back to this picture at the end of the lecture.`,
  );
  D.img(s, A + 'B1_part2_opening_five.png', 0.6, 1.75, 12.13, 3.97, 'Five bodies: a walking robot pushes on the ground, a drone throws air down, a boat pushes water away, a submarine weighs nothing in water, a spacecraft falls around the Earth');
  D.txt(s, '**What keeps it up?**', { x: 0.6, y: 1.3, w: 6, h: 0.4, fontSize: 18, color: X.S });
  D.txt(s, '**How does it steer?**', { x: 0.6, y: 5.78, w: 6, h: 0.36, fontSize: 18, color: X.A });
  ['with the place of the next foot', 'by leaning', 'with a rudder or two propellers', 'with several propellers', 'with gas, and wheels inside'].forEach((t, i) =>
    D.txt(s, t, { x: 0.62 + i * 2.465, y: 6.14, w: 2.3, h: 0.62, fontSize: 15, valign: 'top' }),
  );

  // equations: cot, cotnum. PowerPoint chart, drawn by this script
  s = D.slide(
    'Text left',
    'What does one metre cost?',
    [
      'To compare a car with a drone, divide the energy by weight and distance. The result is the **cost of transport**. It has no unit.',
      'A value of 1 means: with the same energy you could lift the machine straight up by the same distance.',
      'A leg must carry the weight and swing itself. A drone needs power even when it stands still in the air.',
      'So take these bodies **where a wheel cannot go**.',
    ],
    `COST OF TRANSPORT (4 min)
Let the students guess the order before you show the chart: car, person, robot dog, drone, humanoid.

HOW THE NUMBERS WERE CALCULATED
CAR: 15 kWh for 100 km, 1.8 tonnes: 54 MJ / (1800 x 9.81 x 100,000 J) = 0.03. An example with typical round values.
SPOT: from the data sheet: battery 564 Wh, 32.7 kg with the battery, 90 minutes on average, at most 1.6 m/s. If it walked at full speed for 90 minutes, it would go 8.6 km. This gives 0.73. An estimate from a data sheet, not a measurement.
DRONE: DJI Mini 5 Pro: 19.52 Wh, 249.9 g, at most 21 km. This gives 1.36.
PERSON 0.2 and HONDA ASIMO 3.2: Collins and others, 2005. For the person it is the energy from food.

The same paper presents simple walking machines that need as little as a person (0.2). They use gravity: they fall forwards, step after step. We come to this in a few minutes.

QUESTION: "Why does a large aeroplane need less than a small drone?" A wing only has to push against the drag. The drone must push air down all the time.`,
  );
  bar(s, ['Electric car on a road', 'Person walking', 'Robot dog (Spot)', 'Small drone (DJI Mini)', 'Humanoid of 2000 (ASIMO)'], [0.03, 0.2, 0.73, 1.36, 3.2], [HX.s], 5.7, 1.35, 7.03, 3.75, {
    title: 'Cost of transport (smaller is better)',
    fmt: '0.00',
    hi: 3.8,
    alt: 'Bar chart: cost of transport, car 0.03, person 0.2, Spot 0.73, small drone 1.36, ASIMO 3.2',
  });
  H.formula(s, 'B1_part2_eq_cot', ['E: energy, m: mass, d: distance', 'g = 9.81 m/s²'], 5.7, 5.25, 7.03, 1.2, { fs: 19, split: 4.0, size: 15 });
  src(s, `Spot, DJI: estimated from ${cites('spot_datasheet', 'dji_mini5')}. Person, ASIMO: ${D.cite('collins2005')}. Car: example.`, 5.7, 6.55, 7.03);

  // ════════════════ B1.3
  D.section('B1.3 Legs and humanoids', 'B1.3');

  // animation: B1_part2_title_picture_and_animations_3d.py, part "o3"
  s = opener(
    'B1.3',
    'How do legs walk?',
    ['Walk in slow motion, as slowly as you can. You begin to wobble. At normal speed you do not. Why is slow walking harder? The answer explains how most walking robots work.'],
    'About 45 minutes',
    `Transition slide. (1 min)
A humanoid (Unitree G1) walks on the spot, the floor moves under it. The movement is calculated: the feet follow a curve, and the joint angles follow from the position of the feet, as in A2.3.

Ask everybody to stand up and walk three steps in slow motion, then at normal speed. The question carries the first half of the topic. The answer comes on the slide "The fast way".`,
  );
  await D.fit(s, G + 'B1_part2_slide04_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a humanoid robot walks, its footprints pass under it');

  // animation: B1_part2_pictures_legs.py, part "ground"
  s = D.slide(
    'Text left',
    'A leg uses only a few places of the ground',
    [
      'A wheel touches the ground **everywhere** along its way. One wide gap stops it.',
      'A leg touches the ground only at a few places, and the robot can **choose** them. Here it steps over the gap and onto both blocks.',
      'This is the reason for legs: stairs, rubble, forest, every place without a road.',
    ],
    `WHY LEGS? (3 min)
Let the animation run once and ask: "What is the difference between the red and the green marks?" The wheel needs a road without holes. The leg needs some good places.

A wheel can climb a step that is clearly lower than its radius. A leg steps over it.

QUESTION: "Where would a robot on wheels get stuck in our building?" Collect the places on the way from the entrance to this room. Every one is an argument for legs, or for a ramp. A ramp is usually cheaper.

MIXED FORMS: legs with wheels at their feet. They roll on the road and walk on the stairs.`,
  );
  await H.fig(s, G + 'B1_part2_topic3_ground.gif', 'Animation: a wheel rolls along the ground and gets stuck in a gap. A robot with four legs steps over the gap and onto two blocks, green marks show where its feet stood', {
    key: 'First ask: can the ground be changed? A **ramp** is cheaper than legs.',
  });

  s = D.slide(
    'Title only',
    'What legs cost',
    null,
    `THE OTHER SIDE (3 min)
Go through the rows and let the students guess the right column first.

MOTORS: a robot dog has three in each leg. The Unitree G1 has 23 to 43 joints with motors, depending on the version (page of the manufacturer, December 2026).

STANDING: a wheeled robot can switch its motors off. A robot with bent knees must hold its weight with motor torque all the time.

POWER FAILURE: a legged robot without power falls down, also when somebody presses the emergency stop. So nobody stands under it or beside it, and it sits down before it is switched off. Before anybody touches it: robot down on a support, power disconnected, checked. An emergency stop is not enough.

COST OF TRANSPORT: the values of the opening slide. Car 0.03, Spot 0.73.

ON A SLOPE a robot on wheels rolls away without power. So many have brakes that close when the power fails.`,
  );
  D.table(
    s,
    [
      ['', 'Wheels', 'Legs'],
      ['**Motors**', '2 for a small robot', '12 for a robot dog, 23 and more for a humanoid'],
      ['**Standing still**', 'The motors can rest', 'The motors hold the weight all the time'],
      ['**Power failure**', 'On a flat floor it rolls to a stop', 'It falls. So nobody stands under or beside it'],
      ['**Control**', 'The short programs of part 1', 'Balance, corrected many times per second'],
      ['**Cost of transport**', '0.03 (electric car)', '0.73 (robot dog Spot)'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.9, 3.9, 5.33], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'The hardest line is **control**. The rest of this topic is about it: how does a robot keep its balance?', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 18 });
  src(s, `Humanoid: ${D.cite('g1_page')}. Spot: calculated from ${D.cite('spot_datasheet')}.`, 0.6, 6.6, 9);

  // picture: B1_part2_pictures_legs.py, part "support"
  s = D.slide(
    'Text left',
    'Where may the weight be?',
    [
      'Put a rubber band around everything that touches the ground. The area inside is the **support area**.',
      'The black and white disc is the **centre of mass**. The whole weight seems to act at this point.',
      'As long as the robot stands or moves slowly, the centre of mass must be **above the support area**. Otherwise the robot tips over.',
      'Large soles give area. So a robot can even stand on one foot.',
    ],
    `SUPPORT AREA (3 min)
DEMONSTRATION: a student stands with one shoulder and one foot against the wall and tries to lift the other foot. It does not work: the body cannot move over the standing foot, because the wall is in the way.

A second one: stand with your back against the wall and try to pick up a book from the floor. The hips cannot move backwards, so the centre of mass leaves the area of the feet.

This is the tipping rule of A5.1. In textbooks the area is called the support polygon.

"Moves slowly" is important. When the body accelerates, the rule changes. B1.G11 gives the exact form: the point where the ground pushes back must stay inside the area.`,
  );
  await H.fig(s, A + 'B1_part2_topic3_support.png', 'Support areas from above: four point feet with a large area between them, two soles with the area around both, one sole alone', {
    key: 'The larger the green area, the easier it is to stand.',
  });
  D.deeper(s, 'B1.G11', 'When the body accelerates');

  // animation: B1_part2_animations_walking.py, part "tri"
  s = D.slide(
    'Text left',
    'The safe way: always three feet',
    [
      'A robot dog lifts one leg. Three feet stay on the ground, and the support area is a **triangle**.',
      'Before a leg may move, the body shifts until the centre of mass is above the triangle of the other three feet.',
      'This is **static walking**. The robot can stop at any moment and stays standing.',
      'It is safe and slow. A robot with two legs needs large soles for it, and shifts its weight from one to the other.',
    ],
    `STATIC WALKING (3 min)
The number at the right shows how far the centre of mass (black and white disc) is from the edge of the triangle. The body moves sideways before each step, so that at least 4.5 cm remain.

INSECTS have six legs. Many of them walk with three on the ground while the other three swing. This is why robots with six legs are easy to program.

QUESTION: "Which robots should walk like this?" Those that must not fall: heavy machines, climbing robots, and other robots for some steps on very difficult ground.`,
  );
  await H.fig(s, G + 'B1_part2_slide06_topic3_tri.gif', 'Animation: a four-legged robot from above lifts one leg at a time, its centre of mass stays inside the triangle of the three standing feet', {
    key: '**Static walking:** the centre of mass never leaves the support area.',
  });

  // animation: B1_part2_animations_walking.py, part "walk"
  s = D.slide(
    'Text left',
    'The fast way: fall, and catch yourself',
    [
      'Balance a broom on your hand. It falls to one side, and you move your hand **under** it.',
      'Walking is similar. While the body is behind the foot, it slows down. In front of the foot it **falls forwards**, faster and faster. Then the next foot lands.',
      'This is **dynamic walking**. Frozen in the middle of a step, the robot would fall.',
      'Now the answer: at normal speed each fall lasts half a second. In slow motion you must balance on one small foot for seconds.',
    ],
    `DYNAMIC WALKING (5 min)
The animation is calculated with the simplest model: the whole mass in one point, always at the same height, on a leg without mass. It is called the linear inverted pendulum.

NUMBERS OF THE ANIMATION: height 0.9 m, a step of 55 cm every 0.5 s, so 1.1 m/s on average. The speed changes between 0.98 and 1.34 m/s.

COMPARE WITH A2: a mass on a spring is pulled BACK to its place, the pendulum on its head is pushed AWAY from the foot. Only the sign is different.

FOR LATER: the "cart pole", a standard exercise in reinforcement learning (D2), is a relative: a stiff pole on a cart that you push. It falls in the same way, but its mass moves on an arc, and the cart has a mass, too.

GO DEEPER: B1.G11 has the equation and its solution. B1.G12 shows walking machines that need no motor at all on a gentle slope.`,
  );
  await H.fig(s, G + 'B1_part2_slide07_topic3_walk.gif', 'Animation: a person walks, a curve shows how the body gets slower before and faster after it passes the foot', {
    key: 'Speed of the body: 1.0 m/s above the foot, 1.3 m/s when the next foot lands.',
  });
  D.deeper(s, 'B1.G11', 'The falling pendulum');

  // animation: B1_part2_animations_walking.py, part "cap"
  s = D.slide(
    'Text left',
    'One step after a push',
    [
      'Somebody pushes you. You take one step, and you stand again. Where must the foot land?',
      '**Too short:** the body goes over the foot and falls forwards. **Too long:** it does not reach the foot and falls back.',
      'At one place between them the body comes to rest above the foot. This place is the **capture point**.',
      'A walking robot calculates it again and again, many times per second.',
    ],
    `CAPTURE POINT (4 min)
DEMONSTRATION: a student stands straight, and you push carefully from behind (ask before, and stand ready). Everybody takes ONE step without thinking.

The three figures move at 0.5 m/s when the foot lands. The steps are 8 cm, 15 cm and 23 cm.

TO KEEP WALKING, the robot puts the foot a little before the capture point: the body goes on over the foot. To turn back, it puts the foot a little beyond it. So the place of the foot decides where the robot goes.

If the legs are not long enough for the right place, the robot needs two or three steps.

SOURCE: Pratt and others, 2006.`,
  );
  await H.fig(s, G + 'B1_part2_slide08_topic3_cap.gif', 'Animation: three people take a step after a push, one too short, one right, one too long', {
    key: 'A walking robot steers with the **place of its next foot**.',
    src: `Capture point: ${D.cite('pratt2006')}.`,
  });

  // equation: cap. PowerPoint chart from B1_part2_chart_data.py, key "late"
  s = D.slide(
    'Text left',
    'How long must this step be?',
    [
      'The faster the body, the longer the step. The height h of the body gives a time: for 0.9 m it is √(0.9 / 9.81) = **0.30 s**.',
      'Speed times this time is the step: 0.5 m/s × 0.30 s = **15 cm**.',
      'Do not wait. The body goes on falling, and the right place moves away. If the foot lands 0.3 s later, the step must be **41 cm** long.',
    ],
    `THE STEP IN NUMBERS (3 min)
THE FORMULA: p is the place of the foot, x the place of the body, v its speed, h its height. Only sqrt(h / g) depends on the body: this is the "clock" of a walker.

MORE EXAMPLES: 1.1 m/s: 33 cm. A robot dog with the body at 0.6 m, pushed to 0.8 m/s: 20 cm (it is in "Check yourself").

THE CURVE: the body starts above the old foot with 0.5 m/s. While the robot waits, the body falls away from the old foot, and the capture point moves away even faster: every 0.3 s it is 2.7 times as far.

A short person has a shorter clock than a tall one: a small robot must react faster. With h = 0.3 m the time is 0.17 s.`,
  );
  lines(s, K.late.t, [['Length of the step', K.late.p, 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'How long the step must be, in cm', xt: 'How long the robot waits (s)', xu: 0.1, x1: 0.4, lo: 0, hi: 60, unit: 10, alt: 'Line chart: the necessary step grows from 15 cm without waiting to 41 cm after 0.3 s and 57 cm after 0.4 s',
  });
  H.formula(s, 'B1_part2_eq_cap', ['p: the foot, x: the body, v: its speed,', 'h: its height, g = 9.81 m/s²'], 5.7, 5.25, 7.03, 1.2, { fs: 20, split: 3.0, size: 15.5 });
  src(s, 'Calculated: body at 0.9 m, pushed to 0.5 m/s, measured from the old foot.', 5.7, 6.55, 7);
  D.deeper(s, 'B1.G11', 'Derivation, and many steps');

  // animation: B1_part2_animations_walking.py, part "gait"
  s = D.slide(
    'Text left',
    'Walk, trot, gallop',
    [
      'Four legs can move in many orders. Each order is a **gait**.',
      '**Walk:** three feet stand, one moves. **Trot:** two diagonal legs move together. **Gallop:** at moments all four feet are in the air.',
      'Read the bars under each animal like music. A coloured bar means: this foot stands. The black line is now.',
      'Animals change the gait with the speed. Robot dogs mostly trot.',
    ],
    `GAITS (3 min)
Clap the rhythm: walk 1-2-3-4, trot 1-2.

WHY DO ROBOT DOGS TROT? The two diagonal legs balance each other, so the body hardly tilts. And the trot works from standing to fairly fast. One program is enough.

The diagrams are typical examples of regular gaits, in which each foot stands once in every cycle. Real animals have many more gaits: pace, amble, bound.

GO DEEPER: B1.G13 describes such gaits with two numbers for each leg.`,
  );
  await H.fig(s, G + 'B1_part2_slide09_topic3_gait.gif', 'Animation: three four-legged robots in walk, trot and gallop, bars show which feet are on the ground', {
    key: 'A gait is a rhythm: which foot stands, and when.',
  });
  D.deeper(s, 'B1.G13', 'Gaits in numbers');

  // equation: run. PowerPoint chart from B1_part2_chart_data.py, key "froude"
  s = D.slide(
    'Text left',
    'When does running begin?',
    [
      'Walk faster and faster. At some speed you begin to run, although you could still walk.',
      'In a walk the body swings over the foot in an arc. The faster it moves, the less gravity can hold it on this arc.',
      'People change when v² / (g ℓ) is about **0.5**. This is the **Froude number**. ℓ is the length of the leg.',
      'Short legs begin earlier: 30 cm at 1.2 m/s, 90 cm at 2.1 m/s. So a child runs beside its walking parents.',
    ],
    `THE FROUDE NUMBER (3 min)
On an arc with the radius l the body needs the force m v^2 / l towards the foot. Only gravity can give it: m g. The ratio of the two is the Froude number. At 1 the foot would lift off by itself. People change earlier, at about 0.5.

EVIDENCE: Kram and others (1997) measured nine people on a treadmill, also with a part of their weight taken away. From the full weight down to 40% of it the speed of the change fell from 1.98 to 1.39 m/s, and the Froude number stayed between 0.45 and 0.56. With still less weight it rose clearly: 0.83 at 20%, 1.13 at 10%. So take 0.5 as a rough value for normal gravity. Alexander (1989) compares animals of very different size: similar Froude numbers, similar gaits.

PERSON with a leg of 0.9 m: v = sqrt(0.5 x 9.81 x 0.9) = 2.1 m/s = 7.6 km/h. Try it on a treadmill.
ROBOT DOG with legs of 0.3 m: 1.2 m/s. This is an estimate from people and animals. A robot may change at another speed, or never: many trot at every speed.`,
  );
  lines(s, K.froude.l, [['Froude number 0.5', K.froude.v, 'a']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Speed at which running begins, in m/s', xt: 'Length of the leg (m)', xu: 0.2, x1: 1, lo: 0, hi: 2.5, unit: 0.5, fmt: '0.0', alt: 'Line chart: the speed at which running begins grows with the length of the leg, 1.2 m/s at 0.3 m and 2.1 m/s at 0.9 m',
  });
  H.formula(s, 'B1_part2_eq_run', ['Four times the leg,', 'twice the speed'], 5.7, 5.4, 7.03, 1.05, { fs: 23, split: 3.6, size: 16 });
  src(s, `${cites('kram1997', 'alexander1989')}. Curve: calculated with 0.5.`, 5.7, 6.55, 7);
  D.deeper(s, 'B1.G13', 'The Froude number');

  s = D.slide(
    'Title only',
    'Three ways to make a robot walk',
    null,
    `THREE WAYS (3 min)
PLAN IT: calculate every movement in advance so that the ground always pushes inside the sole. The method goes back to Vukobratovic, around 1970, and was used in Honda's humanoids. Typical look: bent knees, flat feet.

LOOK AHEAD: the robot has a simple model of itself and calculates one or two steps into the future, again and again (predictive control). The idea is the same as MPPI in part 1. Kajita and others showed it for a humanoid in 2003. The MIT Cheetah 3 (Di Carlo and others, 2018) calculates the forces of its feet in this way. The place of each foot comes from a separate rule, close to the capture point.

LEARN IT: reinforcement learning in simulation. We only say what is good and what is bad. Examples: Tan and others (2018), ANYmal (Hwangbo and others, 2019).

THE YEARS belong to early examples, not to the end of the older way. All three are in use, and many robots mix them: a learned program for the legs, a planned one for the arms.

QUESTION: "What do you lose from left to right?" It becomes harder to say why the robot does what it does.

B4 (whole-body motion) continues here.`,
  );
  [
    ['since the 1970s', 'Plan it', 'Every movement is calculated before. The ground must push inside the sole.', 'Exact on a flat floor', 'A pencil on the floor is a problem', X.G],
    ['since about 2003', 'Look ahead', 'A simple model calculates the next second again and again: how hard must each foot push?', 'Reacts to pushes', 'Needs a good model', X.T],
    ['since about 2018', 'Learn it', 'Thousands of simulated robots try, fall and improve. Result: a small neural network.', 'Stones, grass, stairs', 'Hard to say why it works', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.35, 3.89, 4.35);
    s.addShape(S.rect, { x, y: 1.35, w: 3.89, h: 0.12, fill: { color: r[5] }, objectName: 'Colour bar' });
    D.txt(s, r[0], { x: x + 0.25, y: 1.6, w: 3.4, h: 0.32, fontSize: 15, color: X.G });
    D.txt(s, r[1], { x: x + 0.25, y: 1.92, w: 3.4, h: 0.5, fontSize: 24, bold: true, color: r[5] });
    D.txt(s, r[2], { x: x + 0.25, y: 2.55, w: 3.4, h: 1.65, fontSize: 17 });
    D.txt(s, ['**+** ' + r[3], '**−** ' + r[4]], { x: x + 0.25, y: 4.35, w: 3.4, h: 1.25, fontSize: 17, paraSpaceAfter: 6 });
  });
  D.txt(s, 'To the right: ready for more surprises, harder to explain.', { x: 0.6, y: 5.9, w: 12.1, h: 0.45, fontSize: 18, bold: true });
  src(s, `${cites('vukobratovic2004', 'kajita2003', 'dicarlo2018', 'tan2018')}.`, 0.6, 6.55, 9.5);
  D.deeper(s, 'B1.G12', 'Walking as a system');

  // picture: B1_part2_title_picture_and_animations_3d.py, part "many"
  s = D.slide(
    'Text right',
    'Learning to walk in twenty minutes',
    [
      'Do not teach one robot. Teach **thousands at once**, in a simulator on one graphics card. Each one tries something a little different.',
      'A robot that walks forwards gets points. A robot that falls starts again. After some hundred rounds they walk.',
      'In these 20 minutes the 4,096 robots collect **34 days** of practice together.',
      'Then the finished program is copied into the real robot.',
    ],
    `LEARNED WALKING (4 min)
The picture is an illustration with 116 copies of one robot. The orange ones have fallen.

SOURCE: Rudin and others, "Learning to walk in minutes using massively parallel deep reinforcement learning", with the robot ANYmal.

CALCULATE ON THE BOARD: 4,096 robots, 1,500 rounds of 24 steps of 0.02 s. Each robot lives 12 simulated minutes. 4,096 x 12 min = 34 days.

WHY DOES IT WORK ON THE REAL ROBOT? Every copy is a little different: other weight, other friction, late motors, pushes from the side. A program that walks with all of them has a better chance with the real one. There is no guarantee. This is domain randomisation (C2.3).

HOW the learning works is the topic of D2.`,
  );
  await D.fit(s, A + 'B1_part2_slide11_topic3_many.png', 0.6, 1.35, 7.03, 3.25, 'More than a hundred copies of a robot dog in simulation, some of them have fallen and are coloured orange');
  big(s, 0.6, 4.9, 2.25, '4 min', 'to walk on flat ground', X.OK, 1.45);
  big(s, 2.99, 4.9, 2.25, '20 min', 'for uneven ground and stairs', X.T, 1.45);
  big(s, 5.38, 4.9, 2.25, '1', 'graphics card', X.INK, 1.45);
  src(s, `Times: ${D.cite('rudin2022')}. The 34 days are calculated from its settings.`, 0.6, 6.5, 7);

  s = D.slide(
    'Title only',
    'Walking without eyes: 45 numbers in, 12 out',
    null,
    `INSIDE A WALKING NETWORK (3 min)
Many students imagine a robot with camera eyes. The basic walking program has none. It works like you in a dark room.

COUNT THE INPUTS with the class: 3 + 3 + 3 + 12 + 12 + 12 = 45. Teal: measured. Black: the order from outside. Violet: its own last answer. This is an example without a camera. Details differ from paper to paper: some add an estimated speed. The robots on the slide before also get the heights of the ground around them, because they climb stairs.

THE NETWORK is small. Example: three layers with 512, 256 and 128 neurons have 189,324 numbers to learn. A language model has billions.

THE OUTPUTS are wanted joint ANGLES. A P controller with damping turns them into torque, some hundred times per second. So under the neural network there is still the controller from A2.5.

POINTS: finding good weights for them is much of the work. Too many points for saving energy, and the robot stands still, because this is cheapest.`,
  );
  D.card(s, 0.6, 1.35, 4.2, 5.1);
  D.txt(s, 'It gets', { x: 0.85, y: 1.5, w: 3.8, h: 0.4, fontSize: 19, bold: true, color: X.S });
  [
    ['3', 'How fast do I turn?'],
    ['3', 'Where is down?'],
    ['3', 'The order: speed and turn'],
    ['12', 'Angles of the joints'],
    ['12', 'Speeds of the joints'],
    ['12', 'My last answer'],
  ].forEach((r, i) => {
    const y = 2.1 + i * 0.7;
    D.dot(s, 0.85, y, 0.56, i === 2 ? X.INK : i === 5 ? X.T : X.S, r[0], { fs: 16 });
    D.txt(s, r[1], { x: 1.6, y, w: 3.05, h: 0.56, fontSize: 17, valign: 'middle' });
  });
  D.line(s, 4.88, 3.9, 5.32, 3.9, { arrow: 1, w: 3, color: X.INK });
  box(s, 'Small neural network', '50 times per second', 5.4, 3.1, 2.5, 1.6, X.T, { fs: 18, fs2: 14 });
  D.line(s, 7.98, 3.9, 8.42, 3.9, { arrow: 1, w: 3, color: X.INK });
  D.card(s, 8.5, 1.35, 4.23, 2.35);
  D.txt(s, 'It answers', { x: 8.75, y: 1.5, w: 3.8, h: 0.4, fontSize: 19, bold: true, color: X.A });
  D.txt(s, 'A wanted angle for each of the **12 joints**. A P controller with damping (A2) turns the angle into torque.', { x: 8.75, y: 1.98, w: 3.75, h: 1.6, fontSize: 17 });
  D.card(s, 8.5, 3.9, 4.23, 2.55);
  D.txt(s, 'It got points for', { x: 8.75, y: 4.05, w: 3.8, h: 0.4, fontSize: 19, bold: true, color: X.OK });
  D.txt(s, ['- the ordered speed', '- lifting its feet', '- little energy', '- **not falling**'], { x: 8.75, y: 4.52, w: 3.75, h: 1.85, fontSize: 17, paraSpaceAfter: 4 });
  src(s, `Example without a camera. Inputs and points similar to ${D.cite('rudin2022')}.`, 0.6, 6.55, 10);

  // picture: B1_part2_title_picture_and_animations_3d.py, part "stills"
  s = D.slide(
    'Text left',
    'Humanoids: the shape of our world',
    [
      'Why build a robot like a person? **Doors, stairs, tools and shelves** are made for our bodies.',
      'There is a second reason: a robot with our shape can learn from films of people.',
      'The disadvantages: many motors, a battery for about two hours, and the danger of falling.',
      'On a flat factory floor **an arm on wheels** is cheaper and does not have to balance. Which jobs need a humanoid is an open question.',
    ],
    `HUMANOIDS (2 min)
The picture shows the Unitree G1, rendered from an open model. Numbers from the page of the manufacturer (December 2026): about 35 kg, 1.32 m, 23 to 43 joints depending on the version, about 2 hours, from 13,500 US dollars for the basic version.

A falling robot of 35 kg beside a child is a real danger (safety: E3). Nobody stands under or beside a humanoid that can fall, and nobody when it is switched off. An arm on wheels can tip, too, with a heavy load far out or on a slope (A5.1). But standing still costs it nothing.

DISCUSSION: "What will be the first job that a humanoid does better than every other machine?"

B4 (whole-body motion) has more: how a humanoid moves arms, legs and body at the same time.`,
  );
  D.card(s, 5.7, 1.35, 3.4, 5.1);
  await D.fit(s, A + 'B1_part2_slide13_topic3_g1.png', 5.9, 1.45, 3.0, 4.9, 'A humanoid robot with a height of 1.32 metres');
  big(s, 9.35, 1.35, 3.38, '1.32 m', 'tall, weight about 35 kg', X.INK, 1.16);
  big(s, 9.35, 2.66, 3.38, '23 to 43', 'joints with motors', X.A, 1.16);
  big(s, 9.35, 3.97, 3.38, '2 hours', 'battery, says the maker', X.A, 1.16);
  big(s, 9.35, 5.28, 3.38, '$13,500', 'and more, basic version', X.INK, 1.17);
  src(s, `${D.cite('g1_page')}, December 2026.`, 5.7, 6.55, 7);

  s = D.slide(
    'Title only',
    'Five questions for every robot video',
    null,
    `BEFORE YOU BELIEVE A VIDEO (2 min)
Show any robot video of the week and let the class answer the five questions. For most videos two or three answers are missing.

None of this means that the video is false. A film shows what is possible on a good day. A product must work on every day.

The questions hold for every robot in this course, not only for humanoids. D2.9 and D3.9 come back to fair tests.`,
  );
  [
    ['Is it one take, without cuts?', 'Between two cuts anything can happen.'],
    ['Is it shown at real speed?', 'Look for a small “4×” in a corner.'],
    ['Who controls it?', 'The robot, or a person with a remote control?'],
    ['How many attempts were needed?', 'One success after thirty failures is still one success.'],
    ['Who prepared the scene?', 'Is the cup always at the same place?'],
  ].forEach((r, i) => {
    const y = 1.4 + i * 0.98;
    D.card(s, 0.6, y, 12.13, 0.85);
    D.dot(s, 0.82, y + 0.13, 0.59, [X.A, X.T, X.S, X.INK, X.OK][i], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: 1.7, y, w: 4.8, h: 0.85, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 6.5, y, w: 6.0, h: 0.85, fontSize: 18, valign: 'middle' });
  });

  // ════════════════ B1.4
  D.section('B1.4 Drones', 'B1.4');

  // animation: B1_part2_title_picture_and_animations_3d.py, part "o4"
  s = opener(
    'B1.4',
    'How does it stay up?',
    ['A **quadrotor** is a drone with four propellers. It has no rudder, no wing and no brake. Four motor speeds do all the work, and a computer corrects them hundreds of times per second.'],
    'About 60 minutes',
    `Transition slide. (1 min)
The drone flies an eight. Its tilt is calculated from the acceleration that the path needs. At the turning points it leans most.

Ask: "What happens if I switch the computer off for one second?" The drone falls. The motors could go on turning: without corrections it tips over, like the broom on the hand.

These machines became common when small gyroscopes became cheap. The same sensors are in every telephone.`,
  );
  await D.fit(s, G + 'B1_part2_slide14_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a quadrotor flies a figure of eight and leans into the curves');

  // animation: B1_part2_pictures_air.py, part "air"
  s = D.slide(
    'Text left',
    'It stays up by throwing air down',
    [
      'A propeller pushes air down. The air pushes back: upwards. If this push equals the weight of the drone, the drone **hovers**: it stays at one height.',
      'The same push can be made in two ways: **much air slowly**, or **little air fast**.',
      'Slowly is better. Air that is thrown down fast takes more energy with it.',
      'This is why drones that carry heavy loads have large propellers.',
    ],
    `HOVERING (3 min)
DEMONSTRATION: sit on an office chair and throw a heavy ball away. The chair rolls backwards. A propeller does this all the time, with air.

THE NUMBERS come from the simplest theory of the propeller (momentum theory) for a drone of 1 kg. Push = kilograms of air per second x speed of this air.
Large, 10 inches = 25.4 cm: 1.1 kg/s x 8.9 m/s = 9.8 N. Small, 5 inches = 12.7 cm: 0.55 kg/s x 17.8 m/s = 9.8 N.
Power, ideal: 44 W and 87 W.

The energy of the air grows with the square of its speed, the push only with the speed. So twice the speed costs twice the energy for the same push.

GO DEEPER: B1.G17 derives the formula.`,
  );
  await H.fig(s, G + 'B1_part2_topic4_air.gif', 'Animation: two drones of 1 kg hover. The one with large propellers throws 1.1 kg of air per second down at 9 m/s, the one with small propellers 0.6 kg at 18 m/s', {
    key: 'Same weight, same push. The large propellers need **half** the power.',
  });
  D.deeper(s, 'B1.G17', 'Power in the air');

  // animation: B1_part2_animations_quadrotor.py, part "orders"
  s = D.slide(
    'Text left',
    'Four propellers: up, forwards, to the side',
    [
      '**All four faster:** the drone climbs.',
      '**The rear two faster** (3 and 4): the nose goes down, and the drone flies forwards.',
      '**The left two faster** (1 and 3): it leans to the right and flies to the right.',
      'It cannot fly forwards without leaning. A body in the air can move in six ways: three directions and three rotations. Here only four motors control them.',
    ],
    `THREE ORDERS (4 min)
Stop before each case and let the students predict which bars grow.

NUMBERS in this lecture and in the exercise: 1 front left, 2 front right, 3 rear left, 4 rear right. Other autopilots use other numbers. A wrong order of the motors is a common reason for a crash at the first start. So the motors are tried only WITHOUT propellers: look which motor reacts, and which way it turns. Before somebody puts the propellers on or touches the drone: battery disconnected, and checked. Switching it off with the remote control is not enough.

UNDERACTUATED: fewer motors than movements. The drone can control its height and three angles directly. Forwards and to the side it reaches only by leaning. The car of part 1 had the same kind of limit: it cannot move sideways.

The changes of the bars are larger than in a real flight, so that you can see them.`,
  );
  await H.fig(s, G + 'B1_part2_topic4_orders.gif', 'Animation: a quadrotor from above. All four propellers faster: up. The rear two faster: forwards. The left two faster: to the right. Bars show the push of each propeller', {
    key: 'Six ways to move, four motors: such a machine is called **underactuated**.',
  });
  D.deeper(s, 'B1.G14', 'The equations');

  // animation: B1_part2_animations_quadrotor.py, part "yaw"
  s = D.slide(
    'Text left',
    'How does it turn on the spot?',
    [
      'A propeller turns the air. The air turns the drone **the other way**.',
      'So two propellers turn to the left (1 and 4) and two to the right (2 and 3). While the drone hovers, the four effects cancel out.',
      'To turn left, propellers 2 and 3 run faster and 1 and 4 slower. The lift stays the same, and the air turns the body to the left.',
    ],
    `TURNING (3 min)
DEMONSTRATION: hold a cordless screwdriver WITHOUT a bit loosely by its handle while it starts, at its lowest speed. The handle turns against the motor. Keep sleeves and long hair away from it. Never show this with a drone motor and a propeller.

LEFT means counter-clockwise, seen from above. This is the positive direction in the whole course.

WHY SO WEAK? Leaning uses the lift of the propellers and a lever of 12 cm. Turning uses only the resistance of the air against the blades. With the drone of the exercise the same change of push gives 8 times more torque for leaning than for turning.

QUESTION: "Why does a helicopter with one large rotor need the small one at its tail?" Nothing else would cancel the turning.

With three propellers the effects do not cancel. A drone with three needs an extra motor that tilts one of them.`,
  );
  await H.fig(s, G + 'B1_part2_topic4_yaw.gif', 'Animation: a quadrotor from above. While it hovers the four turning effects cancel out. When propellers 2 and 3 run faster, the body turns to the left', {
    key: 'This effect is weak. Our drone leans **8 times** more strongly than it turns.',
  });

  s = D.slide(
    'Text left',
    'The mixer: from four wishes to four motors',
    [
      'The controller has four wishes: lift, leaning to the side, leaning forwards, turning. The **mixer** makes one order for each motor out of them.',
      'Every wish has a plus or a minus at each propeller. Here the drone leans to the right and turns left at the same time.',
      'A motor has limits. If the sum is too large, a good program gives up **turning** first.',
    ],
    `THE MIXER (4 min)
All numbers are the push of one propeller in newtons, for the drone of the exercise (0.5 kg).

CHECK with the class: add each row. Lift: 4.92 N, the weight of the drone. Leaning: zero. Turning: zero. So the wishes do not disturb each other.
And the columns: 1.23 + 0.40 - 0.10 = 1.53.

LIMITS: a propeller cannot pull downwards, and it has a largest push. In part 1 the function drive() scaled both wheels when one was too fast. Here the wishes have different importance: a drone that turns too slowly is a small problem, a drone that cannot control its leaning falls. The simple mixer of our exercise only cuts each motor at 0 and 5 N.

FORCE AND SPEED: a motor needs a speed, not a force. The push grows with the SQUARE of the propeller speed: push = k x speed^2. So the last line of the mixer is speed = square root of (push / k). Hover: 1.23 N, k = 1.362e-5: 300 rad/s = 2,865 turns per minute.

GO DEEPER: B1.G14 has the matrix and a program with priorities.`,
  );
  D.table(
    s,
    [
      ['Push in newtons', '1', '2', '3', '4'],
      ['Lift: hover', '1.23', '1.23', '1.23', '1.23'],
      ['Lean to the right', '[[s|+0.40]]', '[[a|−0.40]]', '[[s|+0.40]]', '[[a|−0.40]]'],
      ['Turn left', '[[a|−0.10]]', '[[s|+0.10]]', '[[s|+0.10]]', '[[a|−0.10]]'],
      ['**Order**', '**1.53**', '**0.93**', '**1.73**', '**0.73**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.63, 1.1, 1.1, 1.1, 1.1], fs: 19, rowH: [0.55, 0.72, 0.72, 0.72, 0.8] },
  );
  D.card(s, 5.7, 5.15, 7.03, 1.3);
  D.txt(s, ['1: front left. 2: front right. 3: rear left. 4: rear right.', 'The four orders add up to the weight of the drone, about 4.9 N.'], { x: 5.95, y: 5.15, w: 6.55, h: 1.3, fontSize: 17, valign: 'middle', paraSpaceAfter: 6 });
  D.deeper(s, 'B1.G14', 'Matrix and limits');

  // animation: B1_part2_animations_quadrotor.py, part "tilt"
  s = D.slide(
    'Text left',
    'To go there, lean',
    [
      'The propellers pull along the axis of the drone. To fly to the right, the whole machine must lean to the right. Then a part of the pull goes sideways.',
      'To stop, it must lean **back**, before it has arrived. Look at the curve of the tilt: first plus, then minus.',
      'So the tilt controls the speed, and the motors control the tilt. One thing after the other.',
    ],
    `LEANING (3 min)
The animation is a flight in our simulation: 3.2 metres to the right in 2.6 seconds, a pause of the goal of half a second, and back. The drone does not stand still in this pause: it still leans back from braking, so it drifts back by about 10 cm. The controller is the one of the exercise, and it also knows the speed and the acceleration of the path (B1.G16). Tilt and speed are values from the calculation. The largest tilt is 21 degrees.

CAMERA: the drone always leans, so its camera hangs in a small frame with motors of its own (gimbal) that cancel the leaning.

WIND: a drone that stands still in the wind leans and flies against it. From its angle you can read how strong the wind is. We calculate this in the exercise.

QUESTION: "Can a drone carry a full cup of tea?" In our simple model yes: when the drone leans and speeds up, the tea is pressed straight to the bottom of the cup. Try it with a bucket of water on a rope.`,
  );
  await H.fig(s, G + 'B1_part2_slide17_topic4_tilt.gif', 'Animation: a drone flies to the right and back, it leans forwards to speed up and back to brake, two curves show speed and tilt', {
    key: 'Lean to speed up. Lean back to brake.',
  });

  // picture: B1_part2_pictures_air.py, part "lean". equation: tilt
  s = D.slide(
    'Text left',
    'How much must it lean?',
    [
      'The pull has two parts. The part **upwards** carries the weight. The part **to the side** speeds the drone up.',
      'An angle of 15° gives 2.6 m/s². This is as fast as a normal car starts.',
      'The more it leans, the smaller is the part upwards. So the propellers must pull harder, or the drone sinks. At 60° they must pull with twice the weight.',
    ],
    `THE ANGLE IN NUMBERS (3 min)
THE FORMULA: upwards F cos(theta) = m g, so that the height stays the same. To the side F sin(theta) = m a. Divide the second by the first: a = g tan(theta).

EXAMPLES: 5 degrees: 0.86 m/s^2. 15 degrees: 2.63. 30 degrees: 5.66. 45 degrees: 9.81.
PULL: weight / cos(theta): 1.04 times the weight at 15 degrees, 1.41 at 45, 2.0 at 60.

2.6 m/s^2 means: from 0 to 100 km/h in about 11 seconds.

The mass is not in the formula. A heavy and a light drone at the same angle speed up equally.

GO DEEPER: B1.G16 turns this around: from any path in space to the tilt and the four motors.`,
  );
  await H.fig(s, A + 'B1_part2_topic4_lean.png', 'A drone leans by 15 degrees. The pull of the propellers has a part upwards that equals the weight and a part to the side that gives 2.6 m/s²');
  H.formula(s, 'B1_part2_eq_tilt', ['a: speeding up to the side', 'θ (theta): the angle. g = 9.81 m/s²'], 5.7, 5.2, 7.03, 1.25, { fs: 25, split: 3.0, size: 16 });
  D.deeper(s, 'B1.G16', 'From a path to the motors');

  s = D.slide(
    'Title only',
    'Four loops, one inside the other',
    null,
    `CASCADED CONTROL (5 min)
This is the main slide of B1.4. Most drones with four propellers work like this, from the toy to the delivery drone.

READ IT FROM LEFT TO RIGHT. Each box compares what it wants with what a sensor says, multiplies the difference by a gain, and gives the result as an order to the next box. This is the P controller of A2.5, four times.

LIFT takes a shorter way. The speed loop for up and down gives its order directly to the mixer. Only the movement to the side needs an angle and a turning rate.

RULE: each loop must be clearly faster than the loop around it. Otherwise the outer one gives new orders before the old ones are carried out, and everything swings. A2.6 has the same rule for motors: position, speed, current.

WHY FOUR LOOPS and not one? 1 Each one is simple. 2 Each one can be tested alone: first the rate, then the angle, then the speed, then the position. 3 Each one can have a limit. In the exercise: at most 28.6 degrees for each of the two angles, and 1.5 m/s in each direction.

THE NUMBERS are those of our exercise. The open autopilot PX4 has the same four loops: position P, velocity PID, attitude P, rate PID.`,
  );
  {
    const c = [
      ['Position', 'Where am I?', 'satellites, camera', '50 / s', X.INK],
      ['Speed', 'How fast?', 'satellites, inertial sensor', '50 / s', X.G],
      ['Angle', 'How do I lean?', 'inertial sensor', '250 / s', X.T],
      ['Rate', 'How fast do I turn?', 'gyroscope', '250 / s', X.A],
      ['Mixer', 'Which motor?', 'four motors', '250 / s', X.S],
    ];
    const o = ['speed', 'angle', 'turning rate', 'torque'];
    D.txt(s, 'Each box gives an order to the next one:', { x: 0.6, y: 1.35, w: 5, h: 0.4, fontSize: 17 });
    // the lift goes from the speed loop directly to the mixer
    D.line(s, 4.1, 1.82, 4.1, 2.38, { w: 2.5, color: X.A });
    D.line(s, 4.1, 1.82, 11.66, 1.82, { w: 2.5, color: X.A });
    D.line(s, 11.66, 1.82, 11.66, 2.38, { arrow: 1, w: 2.5, color: X.A });
    D.txt(s, 'lift: directly to the mixer', { x: 7.6, y: 1.42, w: 4, h: 0.36, fontSize: 15, color: X.A, align: 'right' });
    for (let i = 0; i < 5; i++) {
      const x = 0.6 + i * 2.52,
        r = c[i];
      box(s, r[0], r[1], x, 2.4, 1.95, 1.3, r[4], { fs: 21, fs2: 14 });
      if (i < 4) {
        D.line(s, x + 1.98, 3.05, x + 2.49, 3.05, { arrow: 1, w: 3, color: X.INK });
        D.txt(s, o[i], { x: x + 1.5, y: 1.88, w: 1.5, h: 0.45, fontSize: 15, color: X.G, align: 'center', valign: 'bottom' });
      }
      D.txt(s, r[2], { x: x - 0.22, y: 3.78, w: 2.4, h: 0.35, fontSize: 14, color: X.G, align: 'center' });
      D.txt(s, r[3], { x, y: 4.13, w: 1.95, h: 0.4, fontSize: 18, bold: true, align: 'center', color: r[4] });
    }
    rows(
      s,
      [
        ['Outer loops', 'They know the goal. They may be slower.', X.INK],
        ['Inner loops', 'They keep the balance. They must never be late.', X.A],
      ],
      0.6,
      4.8,
      12.13,
      0.72,
      0.13,
      2.6,
      { f1: 19, f2: 18 },
    );
  }
  src(s, `The same structure in an open autopilot: ${D.cite('px4_controllers')}.`, 0.6, 6.6, 8);
  D.deeper(s, 'B1.G15', 'Attitude control');

  s = D.slide(
    'Title only',
    'One order travels through the loops',
    null,
    `ONE ORDER WITH NUMBERS (4 min)
The drone of the exercise hovers at rest. The new goal is 1 metre to the right. Calculate the first moment on the board, line by line.

POSITION: 1 m x 1.2 = 1.2 m/s.
SPEED: 1.2 m/s are missing, x 2.5 = 3.0 m/s^2. Divided by 9.81 this is 0.306 rad = 17.5 degrees. (The program uses the angle itself instead of the arc tangent. The exact value is 17.0 degrees.)
ANGLE: 17.5 degrees are missing, x 8 = 140 degrees per second.
RATE: 140 degrees per second = 2.45 rad/s are missing, x 25 per second = 61 rad/s^2. This is a wanted angular acceleration. Torque = moment of inertia x angular acceleration: 0.0035 kg m^2 x 61 = 0.21 N m.
MIXER: four propellers share the torque, each with a lever arm of 0.12 m: 0.214 / (4 x 0.12) = 0.446 N more on the left and less on the right: 1.23 + 0.446 = 1.67, 1.23 - 0.446 = 0.78 N.

4 milliseconds later the two inner loops calculate again, with a new measurement. The two outer ones wait 20 milliseconds. The drone has begun to turn, so the last order is already smaller. The first four numbers in the third column are the gains of the exercise.`,
  );
  D.table(
    s,
    [
      ['Loop', 'What is missing', 'Times its gain', 'Order to the next loop'],
      ['**Position**', '1 m to the right', '× 1.2', 'fly at **1.2 m/s**'],
      ['[[g|Speed]]', '1.2 m/s', '× 2.5', 'speed up with 3.0 m/s²: lean **17.5°**'],
      ['[[t|Angle]]', '17.5°', '× 8', 'turn at 140° = **2.45 rad per second**'],
      ['[[a|Rate]]', '2.45 rad/s', '× 25 × 0.0035', 'inertia 0.0035 kg m²: torque **0.21 N m**'],
      ['[[s|Mixer]]', '0.21 N m', '÷ (4 × 0.12 m)', '0.45 N: left two **1.67 N**, right two **0.78 N**'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.9, 2.9, 2.2, 5.13], fs: 19, rowH: [0.55, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'A moment later the drone has begun to turn, and the last order is smaller. The two inner loops calculate again after **4 milliseconds**, the two outer ones after 20.', { x: 0.6, y: 5.8, w: 12.1, h: 0.8, fontSize: 18 });

  // PowerPoint chart from B1_part2_animations_quadrotor.py ch, key "inner"
  s = D.slide(
    'Text left',
    'Why the inner loops must hurry',
    [
      'The same drone and the same order: fly one metre to the side. Only the number of corrections per second is different.',
      '**250 per second:** it leans over and back, without swinging.',
      '**25 per second:** the first signs of trembling.',
      '**10 per second:** each correction comes too late, and the swings grow. 1.35 seconds after the order the drone has turned over.',
      'You know this from A2: an old measurement makes a controller swing.',
    ],
    `LATE CORRECTIONS (4 min)
The curves are simulated with the drone of the exercise (0.5 kg, the motors need about 25 ms to react). They show the lean in the direction of the goal, with a sign. "Turned over" means: the axis of the drone is more than 75 degrees away from the vertical, in any direction.

WHY? After a correction with 10 updates per second the drone goes on turning for 100 milliseconds without a new look. So it turns too far, the next correction is too late again, and the swings grow.

THE LIMIT for this drone, calculated with a simplified model (B1.G15): about 14 corrections per second. Below this number the smallest disturbance grows. A real autopilot stays far away from the limit: the rate loop of PX4 runs 400 times per second as delivered, and up to 2,000 can be chosen (documentation of version 1.18).

CONSEQUENCE FOR SOFTWARE: the inner loops run on a small computer that does nothing else. A large computer with a camera and a neural network may be late from time to time. This is the topic of the slide "Two computers in one drone".`,
  );
  const i0 = J.inner['250'].t.findIndex((q) => q >= 0),
    cut = (k) => J.inner[k].a.slice(i0);
  lines(
    s,
    J.inner['250'].t.slice(i0),
    [
      ['250 per second', cut('250'), 's'],
      ['25 per second', cut('25'), 't'],
      ['10 per second', cut('10'), 'a'],
    ],
    5.7,
    1.35,
    7.03,
    5.1,
    {
      title: 'Lean towards the goal in degrees (below 0: away from it)',
      xt: 'Time after the order (s)',
      xu: 0.5,
      x0: 0,
      x1: 2.5,
      lo: -60,
      hi: 60,
      unit: 20,
      ls: 2.75,
      alt: 'Line chart: with 250 corrections per second the lean rises to 15 degrees and returns, with 25 it trembles a little, with 10 it swings more and more and the drone turns over',
    },
  );
  src(s, 'Simulated with the drone of the exercise.', 5.7, 6.55, 6);
  D.deeper(s, 'B1.G15', 'Where is the limit?');

  // equation: pow. PowerPoint chart from B1_part2_animations_quadrotor.py ch, key "disc"
  s = D.slide(
    'Text left',
    'Staying in the air costs power',
    [
      'A robot on wheels can stand still without power. A drone cannot: it must throw air down all the time.',
      'The larger the area of the propellers, the less power. Twice the diameter: half the power.',
      'Weight is expensive. Twice the mass needs **2.8 times** the power.',
      'The formula gives the smallest possible power. Real propellers and motors need about twice as much, small ones more.',
    ],
    `HOVER POWER (4 min)
THE FORMULA: A is the area of all propellers together, rho the density of the air (1.225 kg/m^3), m g the weight.

THE DIAMETERS in the chart are 5, 10, 15, 20 and 28 inches, rounded to whole centimetres.

EXAMPLE: 1 kg, four propellers of 10 inches = 25.4 cm: A = 4 x pi x 0.127^2 = 0.203 m^2.
(1 x 9.81)^3 = 944. 2 x 1.225 x 0.203 = 0.497. 944 / 0.497 = 1900. Square root: 43.6 W.

CHECK with a real machine: DJI Mini 5 Pro: 19.52 Wh in at most 36 minutes (flying at 6 m/s): 33 W for 0.25 kg. This is 130 W for each kilogram. (Calculated from the data sheet.)

THE POWER OF THREE: twice the mass: 2^1.5 = 2.8.

ON MARS the air has about one percent of our density. The helicopter Ingenuity flew there 72 times from 2021 to 2024. It weighed 1.8 kg and had two rotors on one axis, each 1.2 metres in diameter. B1.G17 calculates its power.`,
  );
  bar(s, J.disc.map((q) => Math.round(q[0] * 2.54) + ' cm'), J.disc.map((q) => q[1]), [HX.a], 5.7, 1.35, 7.03, 3.75, {
    dir: 'col',
    gap: 60,
    title: 'Smallest possible power for 1 kg, by diameter of the four propellers',
    fmt: '0" W"',
    hi: 105,
    alt: 'Bar chart: ideal hover power for one kilogram: 87 W with 13 cm propellers, 44 W with 25 cm, 29 W with 38 cm, 22 W with 51 cm, 16 W with 71 cm',
  });
  H.formula(s, 'B1_part2_eq_pow', ['m g: weight. ρ: density of the air.', 'A: area of all propellers'], 5.7, 5.25, 7.03, 1.2, { fs: 19, split: 3.1, size: 16 });
  src(s, 'Calculated for 5, 10, 15, 20 and 28 inches. Air: 1.225 kg/m³.', 5.7, 6.55, 7);
  D.deeper(s, 'B1.G17', 'Derivation, and Mars');

  // PowerPoint chart from B1_part2_animations_quadrotor.py ch, key "bat"
  s = D.slide(
    'Text left',
    'A larger battery? Only up to a point',
    [
      'You want to fly longer and take a larger battery. But the battery must be **carried**, and this costs power.',
      'At first the flight becomes much longer. Then the gain gets smaller. At the top the battery weighs twice as much as the rest of the drone.',
      'With an even larger one the flight is **shorter**.',
      'Real drones stay far to the left of the top. A heavy drone is expensive and dangerous, and needs stronger motors.',
    ],
    `BATTERY AND FLIGHT TIME (3 min)
THE CALCULATION: drone without battery 0.8 kg, four propellers of 10 inches (25.4 cm), propellers and motors together 50 percent efficient, battery with 200 Wh per kilogram.
0.4 kg: 42 minutes. 0.8 kg: 54. 1.6 kg: 59. 2.4 kg: 58.
From 0.8 to 1.6 kg the battery is twice as heavy and expensive, and we gain 5 minutes.

The top at "twice the rest" does not depend on the propellers or on the efficiency. B1.G17 shows why.

In practice wind, cold and a reserve for the way home take their part.

WHAT ELSE HELPS? Larger propellers. Less weight. Wings (in a few slides). A cable from the ground. A station that changes the battery.

In A5.3 we had the same question for a robot on wheels. There a heavy battery costs much less, because the floor carries it.`,
  );
  lines(s, J.bat.m, [['Flight time', J.bat.t, 'a']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Flight time in minutes',
    xt: 'Mass of the battery (kg). The rest of the drone weighs 0.8 kg',
    xu: 0.4,
    xf: '0.0',
    x0: 0,
    x1: 3,
    lo: 0,
    hi: 70,
    unit: 10,
    alt: 'Line chart: flight time rises to 59 minutes at a battery of 1.6 kg and then falls slowly',
  });
  big(s, 5.7, 5.4, 2.25, '42 min', 'battery 0.4 kg', X.S, 1.1);
  big(s, 8.09, 5.4, 2.25, '59 min', 'battery 1.6 kg', X.OK, 1.1);
  big(s, 10.48, 5.4, 2.25, '58 min', 'battery 2.4 kg', X.A, 1.1);
  D.deeper(s, 'B1.G17', 'The best battery');

  // animation: B1_part2_animations_quadrotor.py, part "fail"
  s = D.slide(
    'Text left',
    'What if one propeller stops?',
    [
      'A car with a flat tyre stops at the side of the road. A quadrotor with one dead propeller turns over in **a third of a second**.',
      'One corner has no lift, and the opposite corner still pushes up.',
      'So never fly above people. Keep the space below the drone free.',
      'With eight propellers the other seven can take over. With six it depends on their order.',
    ],
    `ONE FAILURE (3 min)
The drone hovers at a height of 1.7 m. The simulation switches off propeller 1. After 0.31 seconds the drone is tilted by 75 degrees. There the simulation ends, and from then on the animation only lets it fall.

SIX PROPELLERS: Du and others (2015) show that a common arrangement with six loses the full control when one propeller fails. It can still fly if turning is given up. With eight the full control can remain.

RESEARCH shows that even a quadrotor can be saved: give up the control of turning, let the machine spin, and steer it with the propellers that are left (Mueller and D'Andrea, 2014). Normal drones do not have this.

SAFETY: this is a "single point of failure": one part breaks, everything is lost. Let the class count them in a quadrotor: four motors, four propellers, the battery, its plug, the computer, the gyroscope.

QUESTION: "Which robots of today fall when they are switched off?" Drone, humanoid, robot dog. Not: wheels, tracks, boat. For the first three an emergency stop does not make the place safe: nobody may be under or beside them.`,
  );
  await H.fig(s, G + 'B1_part2_slide22_topic4_fail.gif', 'Animation: a drone hovers with four propellers, a second one turns over and falls after one propeller stops', {
    key: 'Tilted by 75° after **0.31 s**, in our simulation.',
    src: `Six and eight propellers: ${D.cite('du2015')}. Saving a quadrotor: ${D.cite('mueller2014')}.`,
  });

  s = D.slide(
    'Title only',
    'Two computers in one drone',
    null,
    `DIVISION OF WORK (3 min)
The small computer keeps the machine in the air. It has only this job, so it can keep its timing. The large computer has the camera, the neural network and Linux. If its program crashes, the small one goes on: it still has the gyroscope and the motors.

WHAT HAPPENS THEN must be set before. PX4 waits a short time for a new order. Then it does what the pilot has chosen: hold the position, land, or give the control back to the pilot (parameters COM_OF_LOSS_T and COM_OBL_RC_ACT). To hold a position it needs satellites or a camera of its own.

THE CONNECTION between the two is a serial cable or a network cable. The messages have a fixed form: MAVLink, or topics of ROS 2 (C1).

This division is found in most robots: a small real-time controller below, a large computer above (C1, C2.6).

OPEN AUTOPILOTS: PX4 is popular in research and has a good connection to ROS 2. ArduPilot also steers planes, boats, rovers and submarines. Both can run on your laptop together with a simulator, without any hardware. A very good student project.

QUESTION: "Which of the four loops could run on the large computer?" Position, perhaps speed. Angle and rate should not.`,
  );
  {
    const y = 1.4,
      h = 3.45;
    D.card(s, 0.6, y, 4.55, h);
    D.txt(s, 'Companion computer', { x: 0.85, y: y + 0.12, w: 4.1, h: 0.45, fontSize: 21, bold: true, color: X.T });
    D.txt(s, ['Linux, ROS 2', '- camera and map', '- neural networks', '- decides where to fly'], { x: 0.85, y: y + 0.65, w: 4.1, h: 1.9, fontSize: 18, paraSpaceAfter: 4 });
    D.txt(s, 'may be late', { x: 0.85, y: y + 2.75, w: 4.1, h: 0.5, fontSize: 18, bold: true, color: X.G });
    D.line(s, 5.25, y + 1.5, 7.0, y + 1.5, { arrow: 1, w: 4, color: X.INK });
    D.txt(s, 'orders:', { x: 5.2, y: y + 0.6, w: 1.85, h: 0.4, fontSize: 17, align: 'center' });
    D.txt(s, '“fly there”', { x: 5.2, y: y + 0.95, w: 1.85, h: 0.4, fontSize: 17, bold: true, align: 'center' });
    D.card(s, 7.1, y, 3.55, h);
    D.txt(s, 'Flight controller', { x: 7.35, y: y + 0.12, w: 3.2, h: 0.45, fontSize: 21, bold: true, color: X.S });
    D.txt(s, ['A small microcontroller', '- the four loops', '- the gyroscope', '- the mixer'], { x: 7.35, y: y + 0.65, w: 3.2, h: 1.9, fontSize: 18, paraSpaceAfter: 4 });
    D.txt(s, 'has only this job', { x: 7.35, y: y + 2.75, w: 3.2, h: 0.5, fontSize: 18, bold: true, color: X.A });
    D.line(s, 10.75, y + 1.5, 11.45, y + 1.5, { arrow: 1, w: 4, color: X.INK });
    box(s, 'Four motors', null, 11.5, y + 0.85, 1.23, 1.3, X.A, { fs: 16 });
  }
  rows(
    s,
    [['If the large one fails', 'the small one goes on flying. What it does then, you set before the flight.', X.T]],
    0.6,
    5.05,
    12.13,
    0.75,
    0.1,
    3.2,
    { f1: 18, f2: 18 },
  );
  D.txt(s, 'Two open programs for the flight controller: **PX4** and **ArduPilot**. Both also run in a simulator on your laptop.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 17 });
  src(s, `${cites('px4_hitl', 'ardupilot_sitl')}.`, 0.6, 6.6, 10);

  s = D.slide(
    'Title only',
    'What if …? Decide before the flight',
    null,
    `FAILSAFE (3 min)
Ask the class for each line first: "What would you do?" Then show the right column.

THE TABLE IS ONE EXAMPLE: a drone with satellites over a free field. Another drone or another place needs other answers.

RADIO LOST: often the drone climbs to a safe height, flies home and lands. Ask: "Is there a bridge or a tower on the direct way home?" The Turkish rules (SHT-İHA, article 18) demand one of two abilities: fly by itself to a place that was chosen before the flight, on a way that does not pass over inhabited places, or end the flight. If the authority has named an office for such reports, the pilot must tell it at once.
SATELLITES LOST: it does not know where home is. So it holds its height and comes down slowly.
BATTERY: 20 and 10 percent are examples. The pilot sets the limits: the way home needs energy, too, and more against the wind.
LARGE COMPUTER SILENT: hovering needs a known position. Without it the drone can only keep its height or land.

The answers on the slide are common choices, not the only ones. PX4 and ArduPilot let you choose each of them.

This holds for every robot: write down what it does when something is missing (E3).`,
  );
  D.table(
    s,
    [
      ['What if …', 'Example: a drone over a free field'],
      ['… the radio is silent?', 'Climb to a safe height, fly home on a way without houses, land'],
      ['… there are no satellites?', 'Do not fly home. Hold the height, then come down slowly'],
      ['… the battery is at 20%?', 'Fly home. At 10%: land here'],
      ['… the companion computer is silent?', 'Stop, hover, wait for the pilot'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.9, 7.23], fs: 19, rowH: [0.55, 0.78, 0.78, 0.78, 0.78] },
  );
  D.card(s, 0.6, 5.35, 12.13, 1.0);
  D.txt(s, 'Such a rule is called a **failsafe**: the robot follows it by itself when something is missing. Set it before the first flight.', { x: 0.85, y: 5.35, w: 11.65, h: 1.0, fontSize: 19, valign: 'middle' });

  // picture: B1_part2_pictures_air.py, part "wings"
  s = D.slide(
    'Title only',
    'Propellers, wings, or both',
    null,
    `THREE KINDS OF FLYING ROBOTS (3 min)
MULTIROTOR: any drone that is carried by several propellers. A quadrotor has four of them.

FIXED WING: the wing bends the air down while the plane moves forwards. The motor only pushes against the drag, which is a small part of the weight. So a plane flies much farther with the same battery. But below a certain speed the wing does not carry it any more.

VTOL means vertical take-off and landing: it starts like a drone and flies like a plane. The change between the two is the difficult moment. And one of the two, wing or lifting propellers, is always dead weight.

In the pictures: orange is the force that carries the machine, blue is the air.

QUESTION: "Which of them does a bird resemble?" Its wings carry it and push it forwards, and it can land on a branch.`,
  );
  D.img(s, A + 'B1_part2_topic4_wings.png', 0.6, 1.4, 12.13, 3.63, 'Three flying robots: a drone carried by its propellers, a plane carried by its wing, and a machine that starts with propellers and then flies with its wing');
  rows(
    s,
    [
      ['A propeller', 'must work every second, also when the drone stands still in the air.', X.S],
      ['A wing', 'carries for less energy, but only as long as the plane moves.', X.OK],
    ],
    0.6,
    5.2,
    12.13,
    0.65,
    0.1,
    2.2,
    { f1: 18, f2: 18 },
  );

  s = D.slide(
    'Title only',
    'Which one for which task?',
    null,
    `CHOOSING (3 min)
Cover the last row and let the class find examples.

EXAMPLES: look at a wind turbine blade: multirotor. A gas pipeline of 80 km: fixed wing or VTOL. Spraying an orchard in the Çukurova: large multirotor, because it must hover and turn between the trees. A missing person in the Taurus mountains: multirotor with a thermal camera, or a VTOL for a large area.

LANDING a small plane: on a runway, in a net, or on its belly in soft grass.

We give no flight times here, because they depend on size, load and wind. A small multirotor of 2025 flies for about half an hour (DJI Mini 5 Pro: at most 36 minutes, says the maker). The wing flies longer with the same battery, because it only works against the drag.`,
  );
  D.table(
    s,
    [
      ['', 'Multirotor', 'Fixed wing', 'VTOL: both'],
      ['**Stands still in the air**', 'Yes', 'No', 'Yes, for a short time'],
      ['**Start and landing**', 'A few square metres', 'Runway, catapult or net', 'A few square metres'],
      ['**Way with one battery**', 'Short', 'Long', 'Long'],
      ['**Difficult**', 'Energy', 'Landing', 'The change in the air'],
      ['**Good for**', 'Look closely, film, spray', 'Large areas, long lines', 'Far away, without a runway'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.95, 2.95, 3.05, 3.18], fs: 18, rowH: [0.5, 0.75, 0.75, 0.75, 0.75, 0.75] },
  );
  D.txt(s, 'Ask first: must it stand still in the air? Then: how far must it fly?', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 19 });

  s = D.slide(
    'Title only',
    'Before you fly: the rules in Türkiye',
    null,
    `RULES (4 min)
SOURCE: the official text of the instruction SHT-İHA of the civil aviation authority (SHGM), 2026. Rules change. Read the original before your first flight.

WHAT WE READ THERE (December 2026)
P0: flights without a commercial purpose, by day, within sight, at most 120 m high and 3,000 m away (article 15). From the age of 10 (article 17).
P1: commercial flights with the same limits of height and distance, at night only with suitable equipment. From 18.
P2: beyond sight, autonomous flights, flights over people and crowds, higher risk. From 18, with a health certificate of at least class 3 (article 15), and only within a licensed operator (article 19). An autonomous flight is one that was programmed before and runs without the pilot. It also needs an authorisation of the authority (article 7).
THREE THINGS belong together: the licence of the pilot, the registration of the user, and the place. A finished course alone does not allow you to fly.
THE PLACE (article 12): the authority publishes a map with zones. In a green zone no permission is needed, within the height and the conditions of the zone. Every other area counts as restricted. Look at the map before each flight.
Flights only inside closed rooms are outside the scope of the instruction (article 2). The propellers are as dangerous there as outside: a net between the drone and the people.

TOYS (articles 4, 8, 11, 15). A “simple” drone needs no licence and no registration, but only if BOTH conditions are true: it is built so that it cannot leave a cylinder with a radius of 10 m and a height of 20 m, AND its mass and its technical features are not above those of the class M0. A small mass alone is not enough: a drone below 500 g that is no such toy follows the rules of M0.
DO NOT CONFUSE: software keeps every ordinary drone inside a cylinder of the same size as long as the registration of its user is not verified (article 23). This does not make it a toy. The exemption is not for it.

Remote identification (article 23): a drone that must be registered sends its identity, its position and its state while it flies.
The old papers İHA-0 to İHA-3 stay valid if the training for the new licence is finished by 31 July 2027 (article 29).
Registration and applications: platform İHATTYS. Until the authority announces that it is open, the old ways are used, too (temporary article 1).

This slide is no legal advice. The university may have rules of its own.

DISCUSSION: "A robot vacuum cleaner needs no licence. The pilot of a drone with the same weight does. Why?" Think of the energy of a fall, and of aeroplanes.`,
  );
  [
    ['P0', 'Amateur', 'By day, within sight, at most 120 m high. From the age of 10.', X.OK],
    ['P1', 'Commercial', 'Flights for business. The same limits, at night only with suitable equipment. From 18.', X.T],
    ['P2', 'Beyond sight', 'Also autonomous flights, and flights over people. From 18, with a health check, for a licensed operator.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.4, 3.89, 2.2);
    D.txt(s, r[0], { x: x + 0.25, y: 1.5, w: 1.2, h: 0.7, fontSize: 34, bold: true, color: r[3] });
    D.txt(s, r[1], { x: x + 1.3, y: 1.5, w: 2.45, h: 0.7, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.25, y: 2.3, w: 3.45, h: 1.2, fontSize: 17 });
  });
  rows(
    s,
    [
      ['Where?', 'Green zones on the official map need no permission. All other places do.', X.INK],
      ['Where to apply', 'Registration and permissions: the platform İHATTYS.', X.INK],
      ['Old papers', 'İHA-0 to İHA-3 stay valid if the new training is finished by **31 July 2027**.', X.INK],
    ],
    0.6,
    3.78,
    12.13,
    0.64,
    0.12,
    2.7,
    { f1: 18, f2: 17 },
  );
  D.txt(s, 'Rules change. **Read the original text** before your first flight.', { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 18 });
  src(s, `${D.cite('shgm_sht_iha')}, read in December 2026. No legal advice.`, 0.6, 6.65, 10);

  // ════════════════ B1.5
  D.section('B1.5 Tracks, water, space', 'B1.5');

  // animation: B1_part2_animations_ground_and_water.py, part "o5"
  s = opener(
    'B1.5',
    'Mud, waves, deep water, space',
    ['Soft ground swallows wheels. Water carries everything, but it moves. Below the surface there is no radio and hardly any light. And in space there is nothing to push against.'],
    'About 45 minutes',
    `Transition slide. (1 min)
A small underwater robot with a cable. Collect with the class: what is different down there? Write the answers on the board and check them again at the slide "What is missing down there".

Ask: "Why does this robot have a cable?" Most students say: electricity. The other reason is information: radio does not work in sea water.

E5 continues with robots in fields, under water and in space, and with their missions.`,
  );
  await D.fit(s, G + 'B1_part2_slide26_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: an underwater robot with a lamp and a cable, small fish pass below it');

  // equation: press. PowerPoint chart, drawn by this script
  s = D.slide(
    'Text left',
    'Tracks: a road that the robot brings along',
    [
      'Snowshoes carry you over soft snow. Your weight is the same, but it presses on **more area**.',
      'A track does the same. It lays a road down in front of the robot and picks it up behind. In our example it presses **15 times less** than four wheels.',
      'So robots for ruins, fields and bomb disposal often have tracks. They also cross gaps and climb steps.',
    ],
    `GROUND PRESSURE (4 min)
Pressure = weight / area. All are examples with round numbers.
Car: 1,500 kg on four areas of 150 cm^2: 14,715 N / 600 cm^2 = 25 N/cm^2. This is about the air pressure in the tyre, 2.4 bar.
Robot, 50 kg, four wheels with 20 cm^2 each: 490 N / 80 cm^2 = 6.1.
Person, 75 kg, on one foot of 200 cm^2: 3.7.
Robot, 50 kg, two tracks of 60 cm x 10 cm: 490 N / 1,200 cm^2 = 0.4.

DEMONSTRATION: press the flat hand and then one finger with the same force into a sponge.

FARMING: heavy machines press the soil together, and plants grow badly in it. Light robots and wide tracks help.

THE AREA MUST REALLY TOUCH the ground. A stiff track on a single stone touches it with a few square centimetres.

DISADVANTAGES of tracks: heavy, loud, many parts, and what the next slide shows.`,
  );
  bar(s, ['Car', 'Robot 50 kg, four wheels', 'Person on one foot', 'Robot 50 kg, two tracks'], [24.5, 6.1, 3.7, 0.4], [HX.t], 5.7, 1.35, 7.03, 3.75, {
    title: 'Pressure on the ground in newtons per square centimetre',
    fmt: '0.0',
    hi: 29,
    alt: 'Bar chart: ground pressure, car 24.5, wheeled robot 6.1, person 3.7, tracked robot 0.4 newtons per square centimetre',
  });
  H.formula(s, 'B1_part2_eq_press', ['m g: weight', 'A: area that touches the ground'], 5.7, 5.25, 7.03, 1.2, { fs: 20, split: 3.4, size: 16 });
  src(s, 'Calculated for four examples with round numbers.', 5.7, 6.55, 7);

  // animation: B1_part2_animations_ground_and_water.py, part "skid"
  s = D.slide(
    'Text left',
    'A track scrapes in every curve',
    [
      'A track cannot be steered. To turn, one side runs faster than the other, as with the two wheels of part 1.',
      'But a track is **long**. Its front and its rear must slide sideways. The red arrows show it: the farther from the middle, the faster they scrape.',
      'This wears the track, tears the grass, costs energy, and makes the **odometry** wrong: a part of the turn is lost by slipping.',
    ],
    `SLIDING IN CURVES (3 min)
The arrows are calculated: the speed of each point of the track over the ground while the robot turns on the spot. In the middle nothing is left. At the ends only a movement to the side remains.

On the right two wheels: each one touches the ground at one place, on the axle. It only rolls.

DEMONSTRATION: turn a long eraser on the desk about its middle: hard. Turn it standing on its small side: easy.

ODOMETRY: tracked robots use a larger, measured value for the distance b between the sides, and the gyroscope for the direction. B1.G6 of part 1 has the numbers: the tracks say 90 degrees, the robot has turned by 60.`,
  );
  await H.fig(s, G + 'B1_part2_slide28_topic5_skid.gif', 'Animation: a tracked robot turns on the spot, red arrows show how its tracks scrape sideways, next to it a robot with two wheels that only roll', {
    key: 'Take the distance from the tracks, and the direction from the **gyroscope**.',
  });

  // animation: B1_part2_pictures_water_space.py, part "float"
  s = D.slide(
    'Text left',
    'What holds a boat up?',
    [
      'A boat pushes water aside. The water pushes back upwards. This force is the **buoyancy**. It is as large as the **weight of the water that was pushed aside**.',
      'Put a box into the boat. It sinks in a little more, pushes more water aside, and floats again.',
      'One litre of fresh water weighs one kilogram. So a boat of 60 kg always pushes 60 litres aside, whatever its shape.',
    ],
    `FLOATING (3 min)
This is the law of Archimedes. It costs no energy: the boat floats with its motor off. Compare with the drone.

DEMONSTRATION: press an empty bowl into a bucket of water. The deeper you press it, the stronger it pushes back.

QUESTION: "A steel ship floats, a steel nail sinks. Why?" The ship is hollow. Together with the air inside it pushes aside as much water as it weighs, long before it is under water.

In the animation the boat weighs 20 kg, each box 20 kg.

GO DEEPER: B1.G18 shows when a boat stays upright.`,
  );
  await H.fig(s, G + 'B1_part2_topic5_float.gif', 'Animation: a boat of 20 kg gets two boxes of 20 kg. Each time it sinks in until the water that it pushes away weighs as much as the boat and its load', {
    key: 'It sinks in until the pushed water weighs as much as the boat.',
  });
  D.deeper(s, 'B1.G18', 'Forces in water');

  // animation: B1_part2_animations_ground_and_water.py, part "boat"
  s = D.slide(
    'Text left',
    'A boat does not go where it points',
    [
      'A car drives where its nose points. A boat does not: current and wind carry it to the side.',
      'So a boat has two directions. **Heading:** where the nose points. **Course:** where it really goes. A drone in the wind has both, too.',
      'The left boat always points at the goal. It is carried away and arrives in a long curve.',
      'The right boat aims **against the current**. Its course is a straight line.',
    ],
    `HEADING AND COURSE (3 min)
The river flows from top to bottom with 0.6 m/s. Both boats make 1.0 m/s through the water, the river is 3 metres wide (a model boat). Without current both would need 3.0 s.

HOW DOES THE ROBOT KNOW the current? It needs two velocities, each with size and direction: over the ground (from satellites), and through the water. Current = velocity over the ground minus velocity through the water. A speed sensor or the motors give only the speed forwards. With the direction of the compass this is the whole velocity only if the boat does not slide sideways through the water, and only if the sensor was calibrated. In a curve or in side wind a boat does slide. Then it must measure both parts, forwards and to the side, for example with sound. The DIFFERENCE between two sensors is a third measurement. The two directions alone are not enough: a current from the front changes only the speed.

THE RULES OF PART 1 (pure pursuit) assume that the vehicle goes where the nose points. On the water the program must use the course, or it must learn the current with an I part (A2).

Robot boats measure depth and water quality and clean harbours. They have satellites, radio and sun: the easiest place for a robot on the water.`,
  );
  await H.fig(s, G + 'B1_part2_slide29_topic5_boat.gif', 'Animation: two boats cross a river, one always points at the goal and is carried away, the other aims upstream and goes straight', {
    key: 'Pointing at the goal: 4.69 s. Aiming against the current: **3.75 s**.',
  });

  // picture: B1_part2_pictures_water_space.py, part "aim". equation: aim
  s = D.slide(
    'Text left',
    'How far against the current?',
    [
      'Draw the two speeds one after the other: first the speed of the boat through the water, then the current.',
      'The part of the first arrow that points upstream must be as long as the current. Then nothing is left to the side.',
      'Here this needs an angle of **37°**. The boat crosses with 0.8 m/s instead of 1.0.',
      'If the current is faster than the boat, no angle helps.',
    ],
    `THE ANGLE (3 min)
Do it with arrows on the board: 1.0 m/s is 10 cm, 0.6 m/s is 6 cm.

sin(angle) = 0.6 / 1.0, so 37 degrees. Across: cos(37) = 0.8 m/s. Time for 3 m: 3 / 0.8 = 3.75 s.

THE SAME for a drone in a side wind and for a plane that lands: pilots call it the crab angle.

If the current is exactly as fast as the boat, it would have to point straight against the current and would not cross at all.

EXERCISE ALOUD: current 0.5 m/s: 30 degrees, 0.87 m/s across. It is in "Check yourself".`,
  );
  await H.fig(s, A + 'B1_part2_topic5_aim.png', 'Three arrows make a triangle: 1.0 m/s through the water at 37 degrees upstream, 0.6 m/s of current, and 0.8 m/s straight across');
  H.formula(s, 'B1_part2_eq_aim', null, 5.7, 5.05, 7.03, 1.4, { fs: 18 });

  // animation: B1_part2_pictures_water_space.py, part "neutral"
  s = D.slide(
    'Text left',
    'Under water: weigh nothing',
    [
      'A submarine is completely under water. So the water that it pushes aside is always its own volume.',
      'A robot of 12 kg with a volume of **12 litres** weighs nothing there. It stays at its depth without any motor.',
      '0.2 litres less, and it sinks. 0.2 litres more, and it rises. In a pool one adds or removes small pieces of metal until it stays.',
    ],
    `NEUTRAL BUOYANCY (3 min)
The three bodies start at rest at the same depth. All weigh 12 kg. The movement is calculated without the drag of the water, so in reality it is a little slower.

SALT WATER is about 2.5 percent denser. A robot that weighs nothing in the pool is pushed up in the sea like by a balloon that carries 0.3 kg. One brings small weights along.

MOST UNDERWATER ROBOTS are made a little too light on purpose: if everything fails, they come up.

FISH do it with a gas bladder. Divers do it with their vest.`,
  );
  await H.fig(s, G + 'B1_part2_topic5_neutral.gif', 'Animation: three bodies of 12 kg under water. The one with 11.8 litres sinks, the one with 12.0 litres stays, the one with 12.2 litres rises', {
    key: 'Weight = buoyancy: no motor is needed to stay at one depth.',
  });

  // animation: B1_part2_animations_ground_and_water.py, part "buoy"
  s = D.slide(
    'Text left',
    'Standing upright without a motor',
    [
      'Weight pulls down at the centre of mass. Buoyancy pushes up at the middle of the volume.',
      '**Floats above, battery below:** when the robot tilts, the two forces turn it back. It stands up by itself.',
      '**The other way round:** the smallest push turns it over.',
      'So the body does a job that otherwise needs a sensor, a program and energy.',
    ],
    `RIGHTING ITSELF (3 min)
The movement is calculated: 12 kg, the two points 6 cm apart, one short push from the side. Left: back to upright. Right: the orange flag points down at the end.

NUMBERS: tilted by 30 degrees, the two forces make 3.5 N m. (12 x 9.81 x 0.06 x sin 30.)

COMPARE WITH THE DRONE: a heavy battery hanging below a drone does NOT keep it upright. Many students believe this. In the air the lift turns together with the body, so there is no torque that turns it back. Under water the buoyancy always points up.

THE IDEA returns in B1.8: let the body do the work.`,
  );
  await H.fig(s, G + 'B1_part2_slide30_topic5_buoy.gif', 'Animation: two underwater robots are pushed, the one with floats on top returns to upright, the other one turns over', {
    key: 'Floats at the top, heavy parts at the bottom.',
  });
  D.deeper(s, 'B1.G18', 'The righting moment');

  // animation: B1_part2_pictures_water_space.py, part "thrusters"
  s = D.slide(
    'Text left',
    'Six propellers, every direction',
    [
      'This robot does not have to lean. Four propellers lie flat at the corners, turned by 45°. Two more push up and down.',
      '**Forwards:** all four push forwards. **To the left:** two push forwards, two backwards. **Turning:** one side forwards, the other side backwards.',
      'You know the pattern from the mecanum wheels in part 1. Here it works in water, and the propellers can also push backwards.',
    ],
    `THRUSTERS (3 min)
Let the class predict the four bars before each movement.

EACH PROPELLER pushes at 45 degrees. For "forwards" the parts to the side cancel out. For "to the left" the parts forwards cancel out. A mixer, as in the drone, calculates the orders.

WITH FOUR FLAT AND TWO VERTICAL propellers the robot controls forwards, sideways, up, turning, and leaning to one side. Tilting the nose is left to floats and battery (last slide). With eight propellers it can control all six movements.

WHY NOT FOR DRONES? A drone needs most of its push against its weight. A robot that weighs nothing can use its propellers for moving alone.`,
  );
  await H.fig(s, G + 'B1_part2_topic5_thrusters.gif', 'Animation: an underwater robot from above moves forwards, to the left, turns and rises. Bars show the orders to the four corner propellers and the two vertical ones', {
    key: 'The body weighs nothing, so its propellers are only for **moving**.',
  });

  s = D.slide(
    'Title only',
    'What is missing down there',
    null,
    `THE UNDERWATER WORLD (3 min)
Compare with the list from the beginning of the topic.

RADIO: sea water conducts electricity and swallows radio waves, for WLAN within centimetres.

SOUND travels far, at about 1,500 metres per second. For 1 km there and back: 1.3 seconds. And it carries only some hundred to some thousand bits per second. A photo of 200 kB at 5,000 bits per second takes more than 5 minutes.

POSITION: from the last satellite signal at the surface, then odometry. The "wheel" of a submarine is a sensor that sends sound to the sea floor and measures the speed over the ground (Doppler log).

LIGHT: red disappears first, then everything is blue-green. In muddy harbour water one sees 30 cm.

FOR COMPUTER SCIENTISTS this is the hardest test of autonomy: no internet, no operator, no restart.`,
  );
  D.table(
    s,
    [
      ['On land', 'Under water', 'What helps'],
      ['**Radio, WLAN**', 'Gone after a short way', 'A cable, or sound: slow, a few thousand bits per second'],
      ['**Satellites**', 'Not below the surface', 'Come up from time to time, odometry in between'],
      ['**Wheels that count**', 'No contact with the ground', 'Sound from the sea floor measures the speed'],
      ['**Camera**', 'Some metres, 30 cm in mud', 'Lamps, and pictures made with sound (sonar)'],
      ['**A quick call for help**', '1 km and back: 1.3 seconds', 'Decide alone'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.9, 3.7, 5.53], fs: 18, rowH: [0.5, 0.78, 0.78, 0.78, 0.78, 0.78] },
  );
  src(s, `Overview: ${D.cite('paull2014')}. The 1.3 seconds: 2 km at 1,500 m/s.`, 0.6, 6.4, 10);

  // picture: B1_part2_pictures_water_space.py, part "pressure"
  s = D.slide(
    'Text left',
    'Every ten metres: one bar more',
    [
      'The air above us presses with about 1 bar. Under water every 10 metres add **one more bar**.',
      'At 100 metres the water presses on a small window as if **800 kg** stood on it.',
      'So the electronics sit in thick round housings. Motors and cables are often filled with oil: then the pressure inside and outside is equal.',
    ],
    `PRESSURE (2 min)
A window with a diameter of 10 cm has 78.5 cm^2. At 100 metres the water presses with 9.8 bar more than the air inside: 98 N on each square centimetre. Together 7,700 N, the weight of 785 kg.

WHY ROUND? A sphere or a tube carries the pressure with the whole wall. A flat box bends inwards.

WHY OIL? Oil can hardly be compressed. If a housing is full of oil, the wall can be thin.

QUESTION: "What is the pressure at the foot of a dam, 40 metres deep?" 5 bar.`,
  );
  await H.fig(s, A + 'B1_part2_topic5_pressure.png', 'Pressure at the surface 1 bar, at 10 metres 2 bar, at 40 metres 5 bar, at 100 metres 11 bar. A window of 10 cm carries about 800 kg at 100 metres', {
    key: 'Pressure in bar = 1 + depth in metres / 10.',
  });

  s = D.slide(
    'Title only',
    'Three kinds of underwater robots',
    null,
    `ROV, AUV, GLIDER (2 min)
ROV: remotely operated vehicle. A pilot sits on the ship. The cable brings energy and live pictures. The cable can also get caught.
AUV: autonomous underwater vehicle. It follows a planned path for some hours or days, and comes back with a map.
GLIDER: also an AUV, but without a propeller that turns all the time. The next slide shows how it moves.

The numbers of the glider are from the data sheet of the Teledyne Slocum Sentinel (2024).

QUESTION: "Which one for a crack in a dam? For a map of the sea floor? For the temperature of the whole Black Sea?" ROV, AUV, glider.`,
  );
  [
    ['ROV', 'with a cable', ['A person steers it from the ship.', '**Good at:** looking closely, repairing', '**Time:** as long as you like'], X.A],
    ['AUV', 'with a propeller, without a cable', ['It follows a planned path alone.', '**Good at:** maps of the sea floor', '**Time:** hours to days'], X.T],
    ['Glider', 'with wings and a pump', ['It sinks and rises, and glides forwards.', '**Good at:** measuring an ocean', '**Time:** more than a year'], X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.4, 3.89, 4.0);
    s.addShape(S.rect, { x, y: 1.4, w: 3.89, h: 0.12, fill: { color: r[3] }, objectName: 'Colour bar' });
    D.txt(s, r[0], { x: x + 0.25, y: 1.65, w: 3.4, h: 0.6, fontSize: 28, bold: true, color: r[3] });
    D.txt(s, r[1], { x: x + 0.25, y: 2.25, w: 3.4, h: 0.4, fontSize: 17, color: X.G });
    D.txt(s, r[2], { x: x + 0.25, y: 2.8, w: 3.45, h: 2.5, fontSize: 18, paraSpaceAfter: 8 });
  });
  D.txt(s, 'The names stand for “remotely operated vehicle” and “autonomous underwater vehicle”. A glider is an AUV, too.', { x: 0.6, y: 5.6, w: 12.1, h: 0.45, fontSize: 17 });
  src(s, `Glider: ${D.cite('slocum_sentinel')}, “more than 18 months”.`, 0.6, 6.55, 9);

  // animation: B1_part2_animations_ground_and_water.py, part "glide"
  s = D.slide(
    'Text left',
    'The glider: forwards without a propeller',
    [
      'A pump moves some oil out of the hull or back into it. Oil outside: more volume, and the glider **rises**. Oil inside: less volume, and it **sinks**.',
      'Its wings turn both into a way forwards, like a paper plane.',
      'The pump works only at the turning points. So the battery lasts for more than a year, at 0.4 m/s.',
      'It steers by moving its battery: to the front, and the nose goes down.',
    ],
    `THE UNDERWATER GLIDER (3 min)
In the animation the violet dot at the rear is the oil: large means outside. The black part is the battery.

NUMBERS (Teledyne Slocum Sentinel, data sheet 2024): to a depth of 1,000 m, 171 kg, average speed 0.75 knots = 0.39 m/s, more than 18 months with lithium batteries. This model also has small propellers for special cases, for example a strong current. The normal way of moving does not need them.

At the surface it reads its position from satellites and sends its data. Then it dives again for some hours, alone.

SLOW IS CHEAP: the drag grows with the square of the speed. Half the speed: a quarter of the energy for each metre.

QUESTION: "Could a robot in the air do the same?" Birds glide in warm rising air. A robot plane has learned to find it (Reddy and others, 2018).`,
  );
  await H.fig(s, G + 'B1_part2_slide32_topic5_glide.gif', 'Animation: an underwater glider sinks and rises in a zigzag and moves forwards without a propeller', {
    key: 'The way is long, because the glider is **slow** and uses little energy.',
    src: `${cites('slocum_sentinel', 'webb2001')}.`,
  });
  D.deeper(s, 'B1.G18', 'The angle of the glide');

  // animation: B1_part2_pictures_water_space.py, part "orbit"
  s = D.slide(
    'Text left',
    'In space it falls, and misses the Earth',
    [
      'A space station flies at a height of about 400 km. The Earth still pulls it with **89%** of the force on the ground.',
      'So it falls, all the time. But it also moves sideways, with **7.7 km per second**. While it falls, the round Earth curves away below it.',
      'The robot, the astronaut and the screwdriver inside fall in the same way. So they float beside each other.',
    ],
    `FALLING AROUND THE EARTH (4 min)
Most students say: "Up there is no gravity." Calculate: the distance from the centre of the Earth is 6,771 km instead of 6,371 km. (6371 / 6771)^2 = 0.89.

THE ANIMATION is an old thought experiment of Newton: throw a ball from a very high tower, faster and faster. In the picture the tower is as high as a quarter of the radius of the Earth, much higher than a space station, so that you can see the difference. The three paths are calculated.

NUMBERS for 400 km: speed 7.67 km/s, one round 92 minutes.

DEMONSTRATION: drop a bottle of water with a hole. While it falls, no water comes out. Bottle and water fall together.

FOR ROBOTS: nothing holds the robot in its place, and nothing stops it. The next slide asks how it moves.`,
  );
  await H.fig(s, G + 'B1_part2_topic5_orbit.gif', 'Animation: a ball is thrown from a very high tower three times. Too slow, it lands. Faster, it lands later. Fast enough, it falls all the way around the Earth', {
    key: 'One round at a height of 400 km takes **92 minutes**.',
    src: 'Calculated. The tower is drawn much higher than a space station flies.',
  });

  // animation: B1_part2_pictures_water_space.py, part "space"
  s = D.slide(
    'Text left',
    'How does it move and turn out there?',
    [
      'There is no floor and no air to push against. The robot must push against something that it **brings along**.',
      '**Throw gas away:** the robot moves the other way. When the gas stops, it glides on. To stop, it needs gas in the other direction.',
      '**Turn a wheel inside:** the body turns the other way. When the wheel stops, the body stops. This needs only electricity.',
    ],
    `MOVING IN SPACE (5 min)
DEMONSTRATION: sit on a swivel chair, feet off the floor, and turn your arms quickly to one side: the chair turns the other way. Throw a heavy ball: the chair rolls back. A second person stands behind the chair, so that it cannot tip over. (With a turning bicycle wheel it is clearer, but then the wheel needs handles on its axle, and the fingers stay away from the spokes.)

GAS: with 1 kg of gas at 5 m/s a robot of 100 kg gets 5 cm/s. Real jets are much faster than 5 m/s. The gas is used up one day.

THE WHEEL (reaction wheel): a small wheel turns very often for a small turn of the body. In B1.G19 a wheel of 200 g turns a cube of 10 kg by 90 degrees in 5 seconds, with 3,000 turns per minute.

ASTROBEE: three cube robots, 32 cm wide, fly inside the International Space Station. There is air inside, so they use fans. They film, carry sensors and help with experiments.

AN ARM ON A SATELLITE: when the arm moves to the left, the satellite moves to the right. B1.G19 has a picture of it.

HISTORY: do not forget rovers on wheels on the Moon and on Mars. There the ground is back, and part 1 holds.`,
  );
  await H.fig(s, G + 'B1_part2_topic5_space.gif', 'Animation: left, a robot in space lets gas flow to the left and glides to the right. Right, a wheel inside a satellite turns to the right and the body turns to the left by 90 degrees', {
    key: '**Astrobee**, a robot inside the space station, has air around it: it uses fans.',
    src: `${cites('astrobee_page', 'bualat2015')}.`,
  });
  D.deeper(s, 'B1.G19', 'Wheels and arms in space');

  // ════════════════ B1.6
  D.section('B1.6 Mobile manipulators', 'B1.6');

  // animation: B1_part2_title_picture_and_animations_3d.py, part "o6"
  s = opener(
    'B1.6',
    'An arm that can move',
    ['An arm on a table waits until the work comes to it. An arm on a moving body goes to the work. This is the body for homes, shops, hospitals and laboratories.'],
    'About 25 minutes',
    `Transition slide. (1 min)
A Spot with an arm (rendered from an open model). The body moves up, down and to the side. The hand stays at the same point in the room, and the feet, too. The joint angles are calculated with the inverse kinematics of A2.3.

Hold your arm out, look at your fingertip, and move your body: your finger can stay.

Ask: "How many joints does this robot have?" 12 in the legs, 6 in the arm, 1 in the gripper. This is the topic: MORE joints than the hand needs.`,
  );
  await D.fit(s, G + 'B1_part2_slide33_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot dog with an arm moves its body while its hand stays at the same point');

  // pictures: B1_part2_title_picture_and_animations_3d.py, part "stills"
  s = D.slide(
    'Title only',
    'Four bodies that can go and grasp',
    null,
    `FOUR EXAMPLES (4 min)
A robot with an arm on a moving body is called a MOBILE MANIPULATOR. Ask first: "What is each one good at? Where would it get stuck?"

STRETCH (Hello Robot; the picture shows Stretch 3): a pole and a telescope arm that goes up, down, out and in. Few motors, light, gentle. The newer Stretch 4 (2026) weighs 46 kg, drives on three omni wheels and carries 2.5 kg with the arm extended (manufacturer).

TIAGO (PAL Robotics): a base, a body that can be raised, an arm with 7 joints. A common research robot in Europe.

SPOT WITH ARM (Boston Dynamics): climbs stairs and opens doors.

G1 (Unitree): a humanoid with two arms.

THE PATTERN: the more a body can do, the more it costs, and the harder it is to control. In a home most things stand on tables and shelves, so a lift, a pole and a telescope arm solve many tasks.`,
  );
  {
    const c = [
      ['B1_part2_slide34_topic6_stretch.png', 'Pole and telescope', 'Stretch 3', ['Light, gentle', 'No stairs, small loads'], X.S],
      ['B1_part2_slide34_topic6_tiago.png', 'Base with an arm', 'TIAGo', ['Table and shelf', 'Needs flat floors'], X.A],
      ['B1_part2_slide34_topic6_spot.png', 'Dog with an arm', 'Spot', ['Stairs, doors', 'Must always balance'], X.P],
      ['B1_part2_slide13_topic3_g1.png', 'Humanoid', 'G1', ['Two arms, our tools', 'Can fall'], X.T],
    ];
    for (let i = 0; i < 4; i++) {
      const x = 0.6 + i * 3.08,
        r = c[i];
      D.card(s, x, 1.35, 2.89, 5.05);
      await D.fit(s, A + r[0], x + 0.2, 1.5, 2.49, 2.75, 'Rendering of ' + r[2]);
      D.txt(s, r[1], { x: x + 0.2, y: 4.35, w: 2.55, h: 0.4, fontSize: 18, bold: true, color: r[4] === X.P ? 'A8690B' : r[4] });
      D.txt(s, r[2], { x: x + 0.2, y: 4.74, w: 2.55, h: 0.32, fontSize: 15, color: X.G });
      D.txt(s, ['**+** ' + r[3][0], '**−** ' + r[3][1]], { x: x + 0.2, y: 5.15, w: 2.55, h: 1.15, fontSize: 17, paraSpaceAfter: 4 });
    }
  }
  src(s, `${cites('stretch4_page', 'tiago_page', 'g1_page')}. Robot models: ${D.cite('menagerie')}.`, 0.6, 6.55);

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "hand"
  s = D.slide(
    'Text left',
    'The base moves, the hand stays',
    [
      'To bring a cup to **any place, in any direction**, a hand in general needs six independent movements. A mobile manipulator has more: the arm **and** the base.',
      'So the same place of the hand can be reached with **many postures**. The pale robots show two of them.',
      'The robot can choose the best one: away from obstacles, or with a bent arm that can still move in every direction.',
      'You do the same when you carry a full cup down the stairs.',
    ],
    `REDUNDANCY (4 min)
More independent movements than the task needs: this is called redundancy. It depends on the task. For "a camera looks at a point" fewer than six are enough, and an arm with six joints is redundant. In A2 it was the elbow of the arm with seven joints. Here it is the whole robot.

THE ANIMATION is flat: the place of the hand has two coordinates, and the robot has three movements for it (the base and two joints). One more than needed. The base rolls 25 cm forwards and backwards, the hand stays within a fraction of a millimetre. Calculated with the inverse kinematics of an arm with two links of 40 and 38 cm. The cup is always within its reach. If the base rolled farther away, the hand would have to let go.

COUNT: a base with two driven wheels brings 2 movements (forwards, turning), a base with omni wheels 3, a body that can be raised 1, an arm 7. TIAGo: 2 + 1 + 7 = 10 for a task that needs 6.

WHY SIX? A cup in the room has three coordinates and three angles. Six joints are needed if all six are free to choose, and they must be arranged well: six joints with parallel axes cannot leave their plane.

B4 (whole-body motion) shows how a program uses all joints together.`,
  );
  await H.fig(s, G + 'B1_part2_slide35_topic6_hand.gif', 'Animation: a base with an arm rolls forwards and back while the hand holds a cup at the same point', {
    key: 'More movements than the task needs: this is **redundancy**.',
  });

  s = D.slide(
    'Title only',
    'Park first, or move everything together?',
    null,
    `TWO WAYS (2 min)
PARK FIRST is used most: the navigation brings the base near the table, then only the arm moves. Two teams can work on it separately.

TOGETHER: the program calculates base and arm at the same time. It is needed when the arm alone is too short for the movement.

THE DOOR: the handle moves on a circle with a radius of about 80 cm. An arm on a parked base cannot follow it to the end. So the base must drive while the hand pulls. Let a student open the classroom door without moving the feet.

B4 (whole-body motion) treats this problem in detail.`,
  );
  D.table(
    s,
    [
      ['', 'First park, then grasp', 'Base and arm together'],
      ['**The problem**', 'Two small ones', 'One large one'],
      ['**The movement**', 'Slow, with a stop', 'Fluent'],
      ['**The program**', 'Two known programs, one after the other', 'All joints in one calculation'],
      ['**Good for**', 'Taking things from tables and shelves', 'Doors, drawers, wiping a long table'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.6, 4.7, 4.83], fs: 19, rowH: [0.55, 0.78, 0.78, 0.78, 0.78] },
  );
  D.txt(s, '**Try it:** open a door without moving your feet. The handle moves on a circle, and your arm is soon too short.', { x: 0.6, y: 5.45, w: 12.1, h: 0.8, fontSize: 19 });

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "err"
  s = D.slide(
    'Text left',
    'The hand gets the errors of the base',
    [
      'The navigation says: “arrived”. This means: within some centimetres and degrees. For driving this is very good.',
      'For grasping it is not. The arm makes the error of the angle larger. The orange points of the hand spread more than the points of the base.',
      'A better map does not help much. **Look again when you are near.** A camera on the hand sees the cup relative to the hand, and the old errors no longer matter.',
    ],
    `ERRORS OF THE BASE (4 min)
Simulation: 60 attempts. The base stops with a random error of 2 cm forwards, 2 cm to the side and 2 degrees. The green circle has a radius of 7 cm.

THE PRINCIPLE: measure relative to the thing you want, not relative to the building. People do the same: you walk roughly to the table and then look at the cup.

Steering the hand by a camera is called visual servoing (B2.7).

AN ORDER THAT WORKS: drive near, look, correct the base if necessary, look again, reach, feel the contact (A3.1), close.`,
  );
  await H.fig(s, G + 'B1_part2_slide36_topic6_err.gif', 'Animation: a robot stops sixty times at the same place, the points of its hand spread more than the points of its base', {
    key: 'Drive near, then look again with the camera on the hand.',
  });

  // equations: hand1, hand
  s = D.slide(
    'Text left',
    'How errors add up',
    [
      'An error of 2° at the base becomes 2.8 cm at the end of an arm of 80 cm.',
      'The base is also 2 cm beside its place. If both errors always had the same direction, the sum would be 4.8 cm.',
      'If two typical errors are **independent**, add their squares and take the root: 3.4 cm.',
      'A handle needs ±1.5 cm. The hand gets this close in only **one of three** attempts.',
    ],
    `ADDING ERRORS (3 min)
INDEPENDENT means: one error does not tell you anything about the other. If the base always stops too far to the left AND turned to the left, for example because of a wrong wheel, this rule is wrong. Then add them directly.

DEMONSTRATION: walk 3 steps forwards and 4 steps to the side. You are 5 steps away, not 7. The same calculation.

"TYPICAL ERROR" means the standard deviation: about two thirds of all attempts lie within this distance, one third farther away. We assume a normal distribution around the right place, and we look only at the error to the side. With 3.4 cm, 34 percent lie within 1.5 cm. After a second look with 0.5 cm: more than 99 percent.

The 60 random attempts of the animation give 3.0 cm.

GO DEEPER: B1.G20 does it for every position of the arm.`,
  );
  H.formula(s, 'B1_part2_eq_hand1', ['from the angle: 2° × π / 180°', '= 0.035 radians'], 5.7, 1.35, 7.03, 1.45, { fs: 21, split: 3.9, size: 17 });
  H.formula(s, 'B1_part2_eq_hand', ['together with the 2.0 cm', 'of the base'], 5.7, 3.0, 7.03, 1.45, { fs: 21, split: 3.9, size: 17 });
  big(s, 5.7, 4.65, 3.4, '34%', 'of the attempts within 1.5 cm, with 3.4 cm of error', X.A, 1.6);
  big(s, 9.33, 4.65, 3.4, '99.7%', 'after a second look with 0.5 cm of error', X.OK, 1.6);
  src(s, 'Calculated: errors to the side, normal distribution.', 5.7, 6.55, 7);
  D.deeper(s, 'B1.G20', 'From base to hand');

  s = D.slide(
    'Title only',
    '“Bring me a glass of water”',
    null,
    `THE CHAIN (4 min)
Read the steps aloud and ask: "Which one is the most difficult?" There is no agreement, and this is the point.

This slide is also a map of the course:
1 D3 (language). 2 C4 (maps). 3 C5. 4 B1.6 and B4. 5 C3 and D1 (perception). 6 B2. 7 C3. 8 B2. 9 A3. 10 A2. 11 and 12 E2, E3 (people, safety).

WHY HOMES ARE HARDER THAN FACTORIES: every home is different, things are transparent, soft and wet, people and animals walk around. In a factory one would build a machine that pours water. In a home the kitchen stays as it is.

It is a good slide to come back to at the end of the semester.`,
  );
  [
    'Understand the wish',
    'Know where the kitchen is',
    'Drive there',
    'Open the door',
    'Find a clean glass',
    'Grasp it without breaking it',
    'Find the tap',
    'Turn it on',
    'Notice when the glass is full',
    'Carry it without spilling',
    'Find the person',
    'Hand it over safely',
  ].forEach((t, i) => {
    const x = 0.6 + (i % 4) * 3.08,
      y = 1.4 + Math.floor(i / 4) * 1.4;
    D.card(s, x, y, 2.89, 1.22);
    D.dot(s, x + 0.15, y + 0.3, 0.62, [X.T, X.S, X.A][Math.floor(i / 4)], String(i + 1), { fs: 19 });
    D.txt(s, t, { x: x + 0.9, y, w: 1.9, h: 1.22, fontSize: 17, valign: 'middle' });
  });
  D.txt(s, 'Twelve steps for one glass. Each step can go wrong, and then the whole task fails. **How often does it work?** Guess before the next slide.', { x: 0.6, y: 5.75, w: 12.1, h: 0.75, fontSize: 19 });

  // PowerPoint chart, drawn by this script
  s = D.slide(
    'Text left',
    'Twelve steps that work 95 times out of 100',
    [
      'Say that each step works in 95% of the cases **in which all steps before it have worked**. This sounds good. But 0.95 × 0.95 × … twelve times is only **54%**.',
      'There are two ways out. Make every step better: this is hard.',
      'Or **notice the failure and try again**. With one more try for each step the glass arrives in 97 of 100 cases. This holds only if nothing is broken and the new try does not repeat the old mistake.',
    ],
    `THE CALCULATION (3 min)
0.95^12 = 0.54. 0.99^12 = 0.89. 0.999^12 = 0.988. Almost half of the glasses are lost.

WHY "IF ALL STEPS BEFORE HAVE WORKED"? Then the product is exact, also when the steps depend on each other. If the 95% are measured for each step alone, the product holds only if the steps are independent. Often they are not: a dirty camera spoils several steps at once.

WITH ONE MORE TRY: a step fails only if both tries fail. If the second try also works in 95 percent of the cases in which the first one has failed: 0.05 x 0.05 = 0.0025. So it works in 99.75 percent, and the chain in 0.9975^12 = 97 percent.

THIS ASSUMES two things: the robot notices each failure, and a failure does no damage. A broken glass cannot be tried again. And the two tries must be independent: a robot that looks at the same wrong place again fails again. A new look with the camera can help. A wrong model of the glass stays wrong.

FOR SOFTWARE: a program for a robot is mostly about what happens when a step fails. C6 and C1.6 show the tools for it.`,
  );
  bar(s, ['Every step works in 95%', 'in 99%', 'in 99.9%', 'in 95%, with one more try'], [54, 89, 98.8, 97], [HX.s], 5.7, 1.35, 7.03, 4.2, {
    title: 'How often the whole chain works, in percent',
    fmt: '0.#',
    hi: 118,
    alt: 'Bar chart: twelve steps in a row work in 54 percent of the cases if each step works in 95 percent, 89 with 99 percent, 98.8 with 99.9 percent, 97 with 95 percent and one more try',
  });
  D.card(s, 5.7, 5.7, 7.03, 0.85);
  D.txt(s, 'A robot that **notices its failures** beats a slightly better robot.', { x: 5.95, y: 5.7, w: 6.55, h: 0.85, fontSize: 18, valign: 'middle' });

  // ════════════════ B1.8
  D.section('B1.8 Soft, modular, tiny', 'B1.8');

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "o8"
  s = opener(
    'B1.8',
    'What else can a body be?',
    ['No bones, no wheels, no fixed shape. Many of these robots live in laboratories. But some of their ideas already pack fruit and look into the human body.'],
    'About 25 minutes',
    `Transition slide. (1 min)
A snake with many equal segments. The body follows the way of the head.

Ask: "What is such a robot good for?" Collapsed houses, pipes, and in a small version the inside of the human body.

THE COMMON IDEA of this topic: move work from the program into the body. A soft hand does not need to know the exact shape of an apple. You have seen this idea already: the floats of the underwater robot.`,
  );
  await D.fit(s, G + 'B1_part2_slide38_topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a snake robot with many segments moves along a winding path');

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "soft"
  s = D.slide(
    'Text left',
    'Soft arms: one number instead of ten joints',
    [
      'Take a rubber tube with two chambers. Pump air into the left one: the left side becomes longer, and the tube **bends to the right**.',
      'It has no joints. If it bends evenly, one number describes its shape: the **curvature**. The arm is a piece of a circle.',
      'A soft arm is light and gentle. But it is weak, it sags under a load, and rubber gets old. For exact work a robot still needs stiff links.',
    ],
    `SOFT ROBOTS (4 min)
The animation is calculated with "constant curvature": length 40 cm, curvature between -5.6 and +5.6 per metre.

EXAMPLE: curvature 5 per metre means a circle with a radius of 20 cm. Angle of the tip = 5 x 0.4 = 2 rad = 115 degrees. The arc of pure pursuit in part 1 has the same geometry.

LONGER ARMS are built from two or three such pieces in a row.

HOW IS IT DRIVEN? Compressed air, water or cables. The pump usually stands beside the robot: "soft robot" often means a soft arm and a hard box. (A4.6 has air muscles.)

MEDICINE: an endoscope is a soft arm with cables, and one of the most useful examples.

GO DEEPER: B1.G21 calculates the tip, for one piece and for several.`,
  );
  await H.fig(s, G + 'B1_part2_slide39_topic8_soft.gif', 'Animation: a soft arm bends to the left and to the right, two bars show the air pressure, the tip moves on a curve', {
    key: 'Curvature = 1 / radius of the circle.',
    src: `Overview of soft robots: ${D.cite('rus2015')}.`,
  });
  D.deeper(s, 'B1.G21', 'Where is the tip?');

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "grip"
  s = D.slide(
    'Text left',
    'The same command, three shapes',
    [
      'How does a hard gripper grasp a pear? A camera finds the shape, a program plans the contact points, and the fingers must meet them.',
      'A soft gripper gets one command: **pressure on**. The fingers bend until something is in the way. Then they lie down around it.',
      'The program does not know the shape of the pear. The rubber follows it.',
      'Such grippers pack fruit and other food today.',
    ],
    `SOFT GRIPPERS (3 min)
The fingers are simulated: every small piece wants to bend by the same angle, and the object pushes back. The command is the same in the three pictures.

DEMONSTRATION: press a hard ruler and then a sponge against your face. The sponge adapts.

ANOTHER SOFT GRIPPER: a balloon filled with coffee powder. Press it onto the object, suck the air out, and it becomes hard (Brown and others, 2010). Everybody can build it with a balloon, coffee and a syringe.

WHAT IS LOST? The robot does not know where the object is in the hand. To place it exactly, or to screw it in, a hard gripper is better. B2 has more, A4.7 compares grippers.`,
  );
  await H.fig(s, G + 'B1_part2_slide40_topic8_grip.gif', 'Animation: a gripper with two soft fingers closes around a ball, a box and a pear with the same command', {
    key: 'Unknown shapes: soft. Exact positions and large forces: hard.',
    src: `Overview of soft grippers: ${D.cite('shintake2018')}.`,
  });

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "snake"
  s = D.slide(
    'Text left',
    'How can something move without legs?',
    [
      'A snake makes waves with its body. Why does it move forwards?',
      'Its belly slides easily **forwards** and badly **to the side**, like a skate on ice. Every bend of the body pushes against the ground, and the snake moves.',
      'With a smooth belly the same waves lead nowhere. Look at the lower snake.',
      'You know this rule from the wheel: rolling yes, sideways no. Many snake robots have **small wheels** under the belly.',
    ],
    `SNAKES (4 min)
THE SIMULATION: 24 pieces, a wave runs through the body. Above: the ground resists 10 times more to the side than along the body. After 9 seconds the snake has moved by 2.3 body lengths. Below: the same resistance in all directions. In this model its centre does not move at all.

DEMONSTRATION: ice skates or cross-country skis. You push to the side and glide forwards.

REAL SNAKES: Hu and others (2009) measured the friction of snakes. On a cloth that is rough for the scales the coefficient was 0.11 forwards, 0.14 backwards and 0.20 to the side. On smooth fibreboard it was nearly the same in all directions, and there the snakes did not get forwards. (The factor 10 of our simulation is much larger than the factor 2 of the real snake.)
ROBOTS: Hirose built snake robots with small passive wheels (review: Hirose and Mori, 2004).

THE SAME IDEA SWIMS: a thin thread in a thick liquid also resists more to the side than along its length. Bacteria move like this.

GOOD FOR: narrow and long places. BAD: slow, many motors, difficult to control.`,
  );
  await H.fig(s, G + 'B1_part2_slide41_topic8_snake.gif', 'Animation: two snake robots make the same wave, the one with scales moves forwards, the one with a smooth belly stays at its place', {
    key: 'The same waves for 9 seconds: 2.3 body lengths, and 0.0.',
    src: `Snakes: ${D.cite('hu2009')}. Snake robots with wheels: ${D.cite('hirose2004')}.`,
  });
  D.deeper(s, 'B1.G21', 'The friction of a snake');

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "mod"
  s = D.slide(
    'Text left',
    'Robots made of robots',
    [
      'What if a robot is made of many equal small ones? Each cube has its own motor, battery and computer, and can hold on to its neighbours.',
      'Six cubes come to a gap. Three become a **bridge**, the others roll over it. Then the bridge follows.',
      'The dream: one box of cubes builds the robot that is needed today. A broken cube is replaced.',
      'The reality: each cube is weak, and the connections are difficult.',
    ],
    `MODULAR ROBOTS (3 min)
The cubes in the animation roll over each other: each one turns about the common edge with its neighbour. The way is calculated with a simple rule: follow the surface, always to the right.

A REAL EXAMPLE: the M-Blocks from MIT (Romanishin and others, 2013) are cubes with a wheel inside. The wheel turns fast, is braked suddenly, and the cube jumps around its edge. Magnets catch it. It is the reaction wheel of the space robot, used on the floor.

FOR COMPUTER SCIENTISTS this is distributed computing that you can touch: no cube knows the whole. How do they agree who moves next? How do they notice that one is broken? (E1)

WHERE THE IDEA IS USED: many robot arms are built from the same joint module in two or three sizes.`,
  );
  await H.fig(s, G + 'B1_part2_slide42_topic8_mod.gif', 'Animation: six cubes roll over each other, three of them form a bridge over a gap and the others cross it', {
    key: 'Good: one part in large numbers. Difficult: strong connections.',
    src: `Cubes that jump with a wheel inside: ${D.cite('romanishin2013')}.`,
  });

  s = D.slide(
    'Title only',
    'Copy the idea, not the animal',
    null,
    `LEARNING FROM ANIMALS (4 min)
Go through the rows. Always the same question: what is the PRINCIPLE, and what is only a detail of the animal?

BIRD: the first planes that carried people had fixed wings. The bird's wing does two jobs, carrying and pushing. Machines separate them: wing and motor.

GECKO: its toes have very many tiny hairs that come close to the wall, so that weak forces between molecules add up (Autumn and others, 2002). They hold only when pulled in one direction, so the foot comes off easily. With such pads a person has climbed a glass wall (Hawkes and others, 2015).

SALAMANDER: a rhythm in the spinal cord drives walking and swimming. A robot with the same rhythm program walks and swims (Ijspeert and others, 2007).

ANT: no ant knows the plan (E1).

LIMITS: animals have no wheels, no steel and no batteries that can be changed. So nature shows what is possible. It does not show what is best for a machine.

QUESTION: "Which animal would you copy for cleaning windows?"`,
  );
  D.table(
    s,
    [
      ['Animal', 'Copy of the shape', 'The idea behind it', 'What became of it'],
      ['**Bird**', 'Wings that flap', 'A curved wing carries', 'Fixed wings'],
      ['**Gecko**', 'Feet with five toes', 'Very many tiny contacts', 'Pads that hold on glass'],
      ['**Salamander**', 'Four legs and a tail', 'A rhythm drives all joints', 'A robot that walks and swims'],
      ['**Octopus**', 'Eight arms', 'Soft material adapts by itself', 'Soft grippers'],
      ['**Ant**', 'Six thin legs', 'Many simple helpers', 'Swarms of robots (E1)'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.0, 2.8, 3.8, 3.53], fs: 17.5, rowH: [0.5, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  D.txt(s, 'Ask: which **idea** does the work, and which part is only the shape?', { x: 0.6, y: 5.85, w: 12.1, h: 0.45, fontSize: 19 });
  src(s, `Gecko: ${cites('autumn2002', 'hawkes2015')}. Salamander: ${D.cite('ijspeert2007')}. Soft grippers: ${D.cite('shintake2018')}.`, 0.6, 6.6);

  // picture: B1_part2_pictures_arms_small.py, part "cubes"
  s = D.slide(
    'Text left',
    'Ten times smaller: another world',
    [
      'An ant falls from a table and walks on. A person would not. The laws of nature are the same, but **other forces win**.',
      'Make a cube ten times smaller. Its surface becomes 100 times smaller, its weight 1,000 times.',
      'So for each gram there is ten times more surface. Everything that acts on the **surface** becomes important: air, friction, sticking, the skin of water.',
    ],
    `SCALING (3 min)
A CUBE OF WATER: 10 cm: 1 kg, surface 600 cm^2, 0.6 cm^2 for each gram. 1 cm: 1 g, 6 cm^2. 1 mm: 1 mg, 0.06 cm^2, so 60 cm^2 for each gram.

EXAMPLES: dust sticks to the wall, a stone does not. A drop of water on a leaf is round, a cup of water becomes a puddle. An insect can walk on water, and it can drown in a drop.

UPWARDS it works the other way round: an elephant needs thick legs, and a robot of 50 metres, as in films, would break under its own weight. (A5.2: a beam that is twice as large in every direction is too weak for its own weight sooner.)

THE FORMULA on the slide is only this: volume grows with the third power of the size, surface with the second.`,
  );
  await H.fig(s, A + 'B1_part2_topic8_cubes.png', 'Three cubes of water: 10 cm, 1 kg, 0.6 cm² of surface for each gram. 1 cm, 1 g, 6 cm². 1 mm, 1 mg, 60 cm²', {
    key: 'Ten times smaller: weight is ten times less important than surface.',
  });

  s = D.slide(
    'Title only',
    'The world of a robot of one millimetre',
    null,
    `TINY ROBOTS (3 min)
WHERE DOES THE ENERGY COME FROM? A battery stores energy in its volume. Ten times smaller: 1,000 times less energy. So it must come from outside.

WATER feels thick for a tiny swimmer. When it stops moving, it stops at once: a bacterium glides less than the size of an atom (Purcell, 1977). B1.G21 has the number that describes this.

A COMPUTER ON BOARD: in 2025 Lassiter and others showed robots as large as a single-celled paramecium, a fraction of a millimetre, with a computer, a memory and sensors on board. So it is possible, but it is still research.

RESEARCH: magnetic screws of a fraction of a millimetre, moved by a magnetic field from outside. They are meant for medicine: to bring a drug to one place (review: Nelson and others, 2010).

IN USE TODAY: a capsule with a camera that patients swallow (Iddan and others, 2000). It is about 2.5 cm long and drifts along with the food.

QUESTION: "Why is there no fly that carries a battery and flies for an hour?"`,
  );
  D.table(
    s,
    [
      ['', 'What becomes difficult', 'What helps'],
      ['**Energy**', 'A battery is 1,000 times smaller when the robot is 10 times smaller', 'Energy from outside: magnets, light, sound'],
      ['**Moving parts**', 'Gears stick, dust is as large as a tooth', 'One solid piece that bends or turns'],
      ['**Water**', 'Feels as thick as honey, and drops hold the robot', 'Swim like a screw'],
      ['**Computer**', 'Hardly any space for it', 'The computer stays outside. First tiny ones on board: 2025'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.2, 5.4, 4.53], fs: 18, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  D.card(s, 0.6, 5.65, 12.13, 0.85);
  D.txt(s, 'In use today: a **capsule with a camera** that patients swallow. It is 2.5 cm long and drifts along with the food.', { x: 0.85, y: 5.65, w: 11.65, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, `${cites('nelson2010', 'iddan2000', 'purcell1977', 'lassiter2025')}.`, 0.6, 6.6, 9.5);
  D.deeper(s, 'B1.G21', 'Swimming in thick water');

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'B1');
  const IC = [];

  s = D.slide(
    'Title only',
    'Which body for which job?',
    null,
    `THE WHOLE LECTURE IN ONE GAME (5 min)
Groups of three, four minutes. For each job: which body, why, and what will be its largest problem?

If you read alone: write one line for each job before you go on. The next slide has one possible answer for each.

There is more than one good answer. Look for the best REASON.

THE ORDER of the three questions: first the ground, then the distance, then the load. The software comes last.`,
  );
  [
    ['The dust in the office', 'Every night, flat floor, cables on the ground.', md.MdCleaningServices],
    ['A collapsed house', 'Dark, narrow, everything can move.', md.MdHomeWork],
    ['200,000 olive trees', 'Count them, and find the sick ones.', md.MdPark],
    ['A crack in a dam', '40 metres below the surface, muddy water.', md.MdWaterDrop],
    ['The table after dinner', 'Plates, glasses, a sleeping cat.', md.MdDinnerDining],
    ['Reading 80 gauges', 'Every day, in a refinery with steel stairs.', md.MdSpeed],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 3) * 4.12,
      y = 1.35 + Math.floor(i / 3) * 2.3;
    IC.push([r[2], x + 3.2, y + 1.42]);
    D.card(s, x, y, 3.89, 2.1);
    D.dot(s, x + 0.2, y + 0.2, 0.62, [X.S, X.A, X.OK, X.T, X.INK, X.G][i], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: x + 1.0, y: y + 0.2, w: 2.75, h: 0.62, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.22, y: y + 0.97, w: 3.0, h: 1.05, fontSize: 17 });
  });
  for (const q of IC) await D.icon(s, q[0], q[1], q[2], 0.5, 'B9C4CD', 'Icon');
  D.txt(s, '**Three questions, in this order:** What is the ground like? How far, how long? How heavy is the load?', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Title only',
    'One possible answer for each job',
    null,
    `ANSWERS (3 min)
1. Two driven wheels: cheap and easy to steer. A humanoid would clean worse.
2. Tracks or a snake robot. With a cable, because radio does not go through rubble well. In practice teams bring several different robots.
3. A plane, because the plantation is large. For a closer look at single trees: a multirotor. Also check the rules.
4. An ROV: live pictures and energy through the cable. Holding still in the current is the hard part.
5. A mobile manipulator. The hardest job on the list: see the glass of water.
6. A robot dog, because of the stairs. Or 80 fixed cameras! Always ask whether the job needs a robot at all.`,
  );
  D.table(
    s,
    [
      ['Job', 'A good body', 'Its largest problem'],
      ['**1** The dust in the office', 'Two driven wheels', 'Cables and thresholds'],
      ['**2** A collapsed house', 'Tracks or a snake, with a cable', 'No map, and everything moves'],
      ['**3** 200,000 olive trees', 'A plane with a camera', 'Wind, landing, permission'],
      ['**4** A crack in a dam', 'An ROV with a cable', 'Muddy water, the current'],
      ['**5** The table after dinner', 'A base with an arm', 'Glasses, and the cat'],
      ['**6** Reading 80 gauges', 'A robot dog, or 80 fixed cameras', 'The cost of every reading'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.0, 4.2, 3.93], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  D.txt(s, 'Number 6 has two answers on purpose: some jobs need **no robot**.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 19 });

  // animation: B1_part2_animations_mobile_manipulation_soft_robots_recording.py, part "ex2"
  s = D.slide(
    'Text left',
    'This week in simulation: your first flight',
    [
      'A drone of half a kilogram takes off, visits three corners of a square, and comes back to the middle. Every four seconds it gets a new goal.',
      'You tune its autopilot. Then come wind and a parcel that the program does not know about.',
      '**1.** Write down your guess: how far must it lean to fly to a corner? The first flight starts by itself.',
      '**2.** Unzip **B1_2_first_flight.zip**. Open **worlds/first_flight.wbt** in Webots.',
      '**3.** A **control panel** opens in your browser. Put it beside the Webots window.',
    ],
    `THE EXERCISE (2 min)
Tested with Webots R2027a. Open the world once on your own computer before the lecture. The first flight is experiment 1 and starts as soon as the world is open. So ask for the guess before that: 5, 20 or 45 degrees? If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser. The README explains everything.

THE BOARD above the floor shows the flight from above, and how far the drone leans to the side: grey is wanted, orange is real. The panel shows the same.

WHAT IS CLOSE TO REALITY: the motors need time (after 25 ms they have done 63% of a change), the push grows with the square of the propeller speed, the body can turn over, and the parcel makes the drone heavier and slower to turn. WHAT IS NOT: position and angles are known exactly, the air near the ground is not disturbed, and the wind is a constant force.

After 20 seconds the console prints a table: overshoot, distance from the goal at the end, the time after which the drone stayed within 10 cm of the goal, largest tilt. Then the simulation holds the drone in the air. A real drone would have to land.

If the computer is slow, the simulation runs slower than real time. The result is the same.

FOR FAST STUDENTS: numbers 7 to 9 in the panel. One motor stops after ten seconds, the slowest inner loop that still flies, and a goal that moves on a circle (PATH = "circle"). Those who want to program write a path of their own in the function goal_at in fly.py.

A REAL AUTOPILOT AT HOME: PX4 and ArduPilot run in a simulator on a laptop, with their original software.`,
  );
  await H.fig(s, G + 'B1_part2_slide46_simulation_ex2.gif', 'Recording from the simulation: a small drone flies to the corners of a square, a board shows its path and how far it leans', {
    src: 'Exercise in Webots R2027a.',
  });

  // pictures: B1_part2_panel_picture.py
  s = D.slide(
    'Text left wide',
    'The control panel: predict, run, compare',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'The drone appears on a map. Below it a curve shows how far it should lean to the side, and how far it really leans.',
      'Every finished flight becomes a line in a table, with your prediction beside it.',
      'Under **Your own values** you can move all numbers yourself.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line.

THE MAP: the nose of the drone points to the right, so its left side is at the top. The wind of experiment 5 comes from the top of the map.

THE CURVE: above 0 the drone leans to its right. The orange curve follows the grey one a little later. This is the delay of the angle loop.

"Fast" at the top runs the simulation as fast as the computer can. "Real time" is better for watching.

Whoever prefers the program changes the same numbers at the top of fly.py, saves the file, and resets the simulation. The panel never changes the file.`,
  );
  await D.fit(s, A + 'B1_part2_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks how far the drone must lean to fly to the next corner, offers 5, 20 or 45 degrees, and has a button Run.');

  s = D.slide(
    'Text left',
    'The program: four loops and their numbers',
    [
      'This is the heart of **fly.py**, shortened. You have met every line on the slide “One order travels through the loops”.',
      'The numbers stand at the top of the program, each with its unit. Change one, save the file, and reset the simulation.',
      'Four are the gains of the loops. **KI_SPEED** adds the I part of A2: it adds up a lasting error, but only up to a limit. **INNER_RATE** says how often the two inner loops run.',
    ],
    `THE PROGRAM (2 min)
In the file the first four lines are a loop over x, y and z. Here only one direction is shown.

SIGNS: the program uses x forwards, y to the left. To fly to the left the drone must lean to the left, which is a negative angle about the x axis. This is the minus sign that you see in the file.

LIMITS in the file: at most 1.5 m/s in each direction, at most 0.5 rad (28.6 degrees) for each of the two angles, together up to 39.6 degrees towards a corner. The memory of the I part is limited to 2 m, so the I part can add at most 2 m x KI_SPEED. In the file the memory also stays at 0 while KI_SPEED is 0, so it begins empty when you move the slider.

THE MIXER is in tools.py, function motors(). It cuts each motor at 0 and 5 N. The program in B1.G14 is more careful: it gives up turning first.

Also at the top: WIND and LOAD, the disturbances of experiments 5 and 6, MOTOR_OFF, the time when the front left motor stops (None: never), and PATH, the way of the goal: "corners" or "circle".`,
  );
  D.code(
    s,
    `speed = KP_POSITION * (goal - position)
error = speed - measured_speed
memory = clip(memory + error / 50, 2.0)  # limit: 2 m
push  = KP_SPEED * error + KI_SPEED * memory
angle = push / 9.81
rate  = KP_ANGLE * (angle - measured_angle)
turn  = KP_RATE * (rate - measured_rate)
motors(lift, turn)            # the mixer`,
    5.7,
    1.35,
    7.03,
    2.7,
    15,
  );
  D.table(
    s,
    [
      ['In fly.py', 'Start value', 'In fly.py', 'Start value'],
      ['**KP_POSITION**', '1.2 per second', '**KI_SPEED**', '0.0 per s²'],
      ['**KP_SPEED**', '2.5 per second', '**INNER_RATE**', '250 per second'],
      ['**KP_ANGLE**', '8 per second', '**WIND**', '0.0 m/s'],
      ['**KP_RATE**', '25 per second', '**LOAD**', '0.0 kg'],
    ],
    { x: 5.7, y: 4.25, w: 7.03, colW: [1.85, 1.65, 1.8, 1.73], fs: 15, rowH: 0.46 },
  );

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers 1 to 6 are the numbers in the panel. In the program the same experiments are the changes in the second column. Everything else stays as delivered. Write the prediction down before each run. For number 1 this means: before the world is opened, because this flight starts by itself. A wrong prediction is the interesting one.

WHAT THE CONSOLE PRINTS, for each goal: how far the drone flew past it, the distance at the end of its four seconds, the time after which it stayed within 10 cm, and the largest tilt (the angle between the axis of the drone and the vertical). "Crash" means: a tilt above 75 degrees, or lower than 6 cm later than 2 seconds after the start.

HINT for number 5: the wind pushes the drone with 1.2 m/s^2. The two outer loops push back with KP_POSITION x KP_SPEED for every metre. The panel asks for this calculation, too. It comes two slides later. Try it alone first.

If students work alone, tell them to stop here. The results are on the next slide.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Change in fly.py', 'Write down before you run it'],
      ['**1  As delivered**', 'nothing', 'How far must it lean?'],
      ['**2  A stronger position loop**', 'KP_POSITION = 4.0', 'More gain: does it arrive earlier?'],
      ['**3  Slow corrections**', 'INNER_RATE = 10', 'Ten corrections per second. Enough?'],
      ['**4  A weaker angle loop**', 'KP_ANGLE = 2.0', 'The outer loops are unchanged. Does it matter?'],
      ['**5  Wind**', 'WIND = 5.0, then also KI_SPEED = 2.0', 'Where does it hang in the wind?'],
      ['**6  A parcel of 100 g**', 'LOAD = 0.1, then also KI_SPEED = 2.0', 'How far does it sink?'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 4.2, 4.33], fs: 18, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  D.txt(s, 'After each run the console prints how far the drone flew past the goal, and how far away it was at the end.', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 17 });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (4 min)
All values measured in Webots R2027a with the exercise world. The largest value of all goals, unless a range is given.

1. 2 cm past the goal, at most 0.5 cm beside it at the end, largest tilt 22 degrees. After 2.1 s at the latest it stays within 10 cm of its goal.
2. 35 cm past, up to 7 cm beside, 28 degrees. It does not arrive earlier: it needs up to 3.3 s to stay within 10 cm. The position loop has become as fast as the speed loop inside it. It gives new orders before the old ones are carried out.
3. Crash after 6.5 s. For the first 4 seconds the drone only climbs, so it does not have to lean. At 4.0 s comes the first goal to the side, and 2.5 s later the drone has turned over. (In the slide "Why the inner loops must hurry" it took 1.35 s after the order. That was another flight in another simulation: 1 metre in one direction. Here the goal is 1 metre to the left and 1 metre forwards.) With 14 per second the drone did not crash in the 20 seconds, but it leaned by up to 58 degrees. This is no proof that 14 is enough. With 12 it crashed. Our calculation with a simplified model says: the limit is about 14. (The program can only use whole steps of 4 ms: 14 per second becomes 13.9.)
4. 35 cm past, up to 24 cm beside, 15 degrees. The outer loops are the same as in number 1. A slow inner loop spoils the work of the outer ones.
5. It hangs 40 cm beside the goal, 25 degrees. (The panel also says 41 cm past: the wind blows the drone past the third corner.) With KI_SPEED = 2: 9 cm past, 3 to 6 cm beside, 30 degrees.
6. 65 cm too low, 2 cm past, 22 degrees. With KI_SPEED = 2: 10 cm past, 3 to 8 cm beside, 25 degrees.

THE I PART removes the lasting error, as with the arm in A2.5. It needs some seconds, and the four seconds between two goals are not quite enough.
IT MUST BE ALLOWED TO ADD ENOUGH: at most 2 m x KI_SPEED. The wind needs 1.2 m/s^2, the parcel 1.96 m/s^2. With KI_SPEED = 2 the I part can add 4 m/s^2. With 0.5 it can add only 1.0: with the parcel the drone then stays 32 cm too low, for ever (measured).`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Flies past the goal', 'Beside it at the end', 'Why'],
      ['**1** As delivered', '2 cm', '[[k|0.5 cm]]', 'Each loop is faster than the one around it'],
      ['**2** KP_POSITION = 4.0', '[[a|35 cm]]', 'up to 7 cm', 'Orders come before the old ones are done'],
      ['**3** INNER_RATE = 10', '[[a|crash]] after 6.5 s', '', 'Each correction comes too late'],
      ['**4** KP_ANGLE = 2.0', '[[a|35 cm]]', 'up to 24 cm', 'The inner loop is slower than the outer ones'],
      ['**5** Wind, and with I part', '', '[[a|40 cm]], then 3 to 6 cm', 'P alone keeps an error. The I part removes most of it'],
      ['**6** Parcel, and with I part', '', '[[a|65 cm]] too low, then 3 to 8 cm', 'The same, downwards'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 2.2, 3.33, 3.6], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  src(s, 'Measured in Webots R2027a with the world of the exercise.', 0.6, 6.45, 9);

  // equation: cas
  s = D.slide(
    'Text left',
    'Calculate the wind before you fly',
    [
      'The wind pushes with 0.6 N on 0.5 kg. This is 1.2 m/s².',
      'The two outer loops push back: for every metre of error 1.2 × 2.5 = 3 m/s².',
      'The drone comes to rest where both are equal: 1.2 / 3 = **0.40 m** beside the goal. The simulation shows the same 40 cm.',
      'Now the parcel: it pulls with 0.98 N. The program pushes back as if the drone still had 0.5 kg: 0.5 × 3 = 1.5 N for every metre. 0.98 / 1.5 = **0.65 m** too low.',
    ],
    `THE LASTING ERROR (4 min)
WHY DO THE TWO GAINS MULTIPLY? One metre of error gives 1.2 m/s of wanted speed. The drone does not move, so all of it is missing. Times 2.5: 3 m/s^2.

THE FORCE OF THE WIND in our model: 0.12 N for each m/s: 0.12 x 5 = 0.6 N.

THE ANGLE: to hold against 1.2 m/s^2 the drone leans by 7 degrees against the wind. The stronger the wind, the larger this angle. A real drone can estimate the wind from it.

It is the arm of A2.5 that hangs a little too low. Only the machine is different: a P controller needs an error to push.

TWO WAYS AGAINST IT: larger gains make it smaller, but it never disappears (experiment 2 shows the limit). The I part adds up the error. It removes it if it may add enough: in the program at most 2 m x KI_SPEED.

FOR LATER: measure the wind and give it to the controller directly (feedforward, A2 and A6).`,
  );
  H.formula(s, 'B1_part2_eq_cas', null, 5.7, 1.35, 7.03, 1.9, { fs: 20 });
  big(s, 5.7, 3.45, 3.4, '40 cm', 'beside the goal, calculated and measured', X.A, 1.45);
  big(s, 9.33, 3.45, 3.4, '65 cm', 'too low with the parcel, calculated and measured', X.A, 1.45);
  D.card(s, 5.7, 5.1, 7.03, 1.35);
  D.txt(s, 'A P controller needs an error to push. The **I part** adds up the error and can remove it, if its limit is high enough.', { x: 5.95, y: 5.1, w: 6.55, h: 1.35, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask five students to complete the sentences.

Then go back to the picture "Every body answers two questions" and let the class answer them once more.

ONE SENTENCE FOR THE WHOLE OF B1: the body decides which problems the software has.

NEXT, B2: the arm and its hand. How does a robot reach, grasp and push, and how do we teach it?`,
  );
  takeaway(s, [
    ['B1.3', 'Walking is falling and catching yourself. The place of the next foot decides where the robot goes.', X.A],
    ['B1.4', 'A drone moves by leaning. Four loops keep it in the air, and the inner ones must never be late.', X.S],
    ['B1.5', 'In water a body can weigh nothing and stand upright by itself. In space it needs something to push away.', X.T],
    ['B1.6', 'The hand gets the errors of the base. Drive near, then look again.', X.G],
    ['B1.8', 'A good body saves software. Copy the idea of nature, not its shape.', X.INK],
  ]);

  H.quiz(
    [
      {
        name: 'legs and drones',
        ask: [
          'A robot dog is pushed and moves at 0.8 m/s. Its body is 60 cm above the ground. How long must its step be?',
          'A robot has legs of 25 cm. At which speed does running begin? (Froude number 0.5)',
          'A drone leans 20° to the left. How strongly does it speed up, and where to?',
          'You double the mass of a drone and keep the propellers. How much more power does it need to hover?',
        ],
      },
      {
        name: 'water, space and arms',
        ask: [
          'In which order do you test the four loops of a drone, and why?',
          'An underwater robot of 20 kg should stay at its depth and stand upright, without motors. What do you do?',
          'A boat makes 1.0 m/s, the current from the side 0.5 m/s. Where must it aim to go straight across?',
          'The base stops with an error of 1°. The hand is 90 cm away. How large is the error there, and what helps?',
        ],
      },
    ],
    [
      '√(0.6 / 9.81) = 0.25 s. 0.8 × 0.25 = **0.20 m** in front of the body.',
      '√(0.5 × 9.81 × 0.25) = **1.1 m/s**.',
      '9.81 × tan 20° = **3.6 m/s²**, to the left.',
      '2^1.5 = **2.8 times**.',
      '**Rate, angle, speed, position.** Each loop needs the one inside it. First tests **without propellers**.',
      'A volume of **20 litres** in fresh water. Floats at the top, battery at the bottom.',
      '0.5 / 1.0 = sin 30°: **30° against the current**. It crosses with 0.87 m/s.',
      '0.9 m × 1° × π / 180° = **1.6 cm** to the side. Look again with a camera on the hand.',
    ],
    `ANSWERS (4 min)
1. sqrt(h / g) = sqrt(0.6 / 9.81) = 0.247 s. 0.8 x 0.247 = 0.20 m.
2. v = sqrt(0.5 x 9.81 x 0.25) = 1.1 m/s.
3. a = 9.81 x tan(20) = 3.6 m/s^2. To the left, because the propellers pull along the axis of the drone.
4. The power grows with the mass to the power of 1.5.
5. From the inside to the outside. The first tests (which motor turns, which way) are done without propellers.
6. Weight = weight of the pushed water. In sea water a little less volume, or small weights.
7. Across: cos(30) = 0.87 m/s.
8. 1 degree = 0.0175 rad.`,
  );

  D.terms(
    [
      ['Cost of transport', 'Energy divided by weight and distance. It compares machines of every kind and has no unit.', 'B1'],
      ['Support area', 'The area inside a rubber band around everything that touches the ground. Also called the support polygon.', 'B1.3'],
      ['Static walking', 'Walking in which the centre of mass is always above the support area. The robot can stop at any moment.', 'B1.3'],
      ['Dynamic walking', 'Walking as a series of falls. Each fall is stopped by the next foot.', 'B1.3'],
      ['Capture point', 'The place where the foot must land so that the body comes to rest above it.', 'B1.3'],
      ['Gait', 'The order and the rhythm in which the legs move, for example walk, trot or gallop.', 'B1.3'],
      ['Quadrotor', 'A drone with four propellers. It moves by changing their speeds.', 'B1.4'],
      ['Underactuated', 'With fewer motors than possible movements. A quadrotor has four motors for six movements.', 'B1.4'],
      ['Mixer', 'The part of a program that turns wishes such as lift and turning into one order for each motor.', 'B1.4'],
      ['Cascaded control', 'Control loops inside each other. The outer one gives orders to the inner one, which must be faster.', 'B1.4'],
      ['Failsafe', 'What a robot does by itself when something is missing, for example the radio or the battery.', 'B1.4'],
      ['Fixed wing, VTOL', 'A plane carried by its wing. VTOL: a machine that starts like a drone and flies like a plane.', 'B1.4'],
      ['Heading, course', 'The heading is where the nose points. The course is where the vehicle really goes.', 'B1.5'],
      ['Buoyancy', 'The push of water upwards. It is as large as the weight of the water that the body pushes aside.', 'B1.5'],
      ['ROV, AUV', 'Underwater robots: with a cable and a pilot (ROV), or alone and without a cable (AUV).', 'B1.5'],
      ['Reaction wheel', 'A wheel inside a spacecraft. When it speeds up, the body turns the other way.', 'B1.5'],
      ['Mobile manipulator', 'A robot with an arm on a moving body.', 'B1.6'],
      ['Soft robot', 'A robot made of soft material that bends instead of turning in joints.', 'B1.8'],
    ],
    `WORDS
For repetition at home, or for a quick quiz: read an explanation aloud, the class names the word.

The same words, with their Turkish names, are in the glossary of the book.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['collins2005', 'spot_datasheet', 'dji_mini5', 'g1_page', 'pratt2006', 'kram1997', 'alexander1989', 'vukobratovic2004', 'kajita2003', 'dicarlo2018', 'tan2018', 'hwangbo2019', 'rudin2022', 'px4_controllers', 'px4_parameters', 'du2015', 'mueller2014', 'px4_hitl', 'ardupilot_sitl', 'shgm_sht_iha', 'nasa_ingenuity', 'paull2014', 'slocum_sentinel', 'webb2001', 'reddy2018', 'astrobee_page', 'bualat2015', 'stretch4_page', 'tiago_page', 'rus2015', 'shintake2018', 'brown2010', 'hu2009', 'hirose2004', 'romanishin2013', 'autumn2002', 'hawkes2015', 'ijspeert2007', 'nelson2010', 'iddan2000', 'purcell1977', 'lassiter2025'],
      },
      {
        head: 'Go deeper',
        ids: ['kajita2001', 'koolen2012', 'englsberger2015', 'wieber2016', 'caron2015', 'mcgeer1990', 'westervelt2003', 'grizzle2014', 'spong2005', 'hildebrand1965', 'bonnaerens2019', 'mahony2012', 'johansen2013', 'lee2010', 'brescianini2020', 'mellinger2011', 'kaufmann2023', 'fossen2021', 'rudnick2004', 'umetani1989', 'dubowsky1993', 'webster2010'],
      },
      {
        head: 'To read next',
        ids: [['tedrake_underactuated', 'Free online, with programs: walking and flying'], ['alexander2002', 'How animals move'], ['braitenberg1984', 'A small book about simple bodies']],
      },
      { head: 'Exercise, robot models, icons', ids: ['webots_github', 'menagerie', 'material_icons'], lines: ['Drone, world and board of the exercise: made for this course'] },
      {
        head: 'Made for this course',
        lines: ['Pictures, animations and charts, with the robot models and icons named above. Walking, the step after a push, the drone, the boats, the orbit, the soft fingers, the snake and the cubes are calculated. The gait pictures show typical examples'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv, or on the page itself.

ROBOT MODELS: Unitree G1 and Go2, Boston Dynamics Spot, Hello Robot Stretch 3, PAL TIAGo, Skydio X2, from the MuJoCo Menagerie. Each model has its own licence, listed there.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════ Go deeper
  D.deepOpener(
    [
      ['B1.G11', 'The falling pendulum and the capture point', 'Where the ground may push, and which step stops a fall'],
      ['B1.G12', 'Walking as a hybrid system', 'Swing, impact, and a map from step to step that decides about stability'],
      ['B1.G13', 'Gaits and the Froude number', 'Duty factor, phase, and the same gait at another size'],
      ['B1.G14', 'The equations of a quadrotor', 'Rigid body, control allocation, motors at their limit'],
      ['B1.G15', 'Attitude control, and how fast it must be', 'The slowest possible inner loop, rotation errors, tilt first'],
      ['B1.G16', 'From a path to four motors', 'Differential flatness, and flying a circle without delay'],
      ['B1.G17', 'Power in the air', 'Momentum theory, the best battery, flying forwards'],
      ['B1.G18', 'Forces on a vehicle in water', 'Added mass, drag, turning over, gliding'],
      ['B1.G19', 'Floating in space', 'Reaction wheels, and an arm that turns its own base'],
      ['B1.G20', 'From base error to hand error', 'Covariance, and the probability of a hit'],
      ['B1.G21', 'Soft arms, snakes and tiny swimmers', 'Constant curvature, friction, the Reynolds number'],
    ],
    `GO DEEPER
Eleven items for readers who want the equations, the limits and the literature. They need vectors, matrices, derivatives and simple differential equations (A0).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

B1.G1 to B1.G10 are in part 1. Whole-body control of legged robots continues in B4.`,
  );

  // ──────────────── G11
  s = D.deep(
    'B1.G11',
    'Text left',
    'The equation of the falling body',
    [
      'This item gives you the balance of a walking robot in equations: where the ground may push, which step stops a fall, and how step follows step.',
      'Model: the whole mass in one point at a **constant height** h, legs without mass. The ground pushes at the point p.',
      'The force of the ground must go through p and through the mass. Otherwise it would turn the body.',
    ],
    `THE LINEAR INVERTED PENDULUM
DERIVATION: the force has the parts F_x and F_z. Constant height: F_z = m g. No turning of the body: F_x / F_z = (x - p) / h. With F_x = m x'' the equation follows.

The constant height makes the equation LINEAR. A real pendulum with a stiff leg has sin(theta) instead and moves on an arc. Bent knees of robots around 2000 come from this assumption.

ω = sqrt(g / h) = 3.30 per second for 0.9 m, 5.7 per second for 0.3 m. Small robots fall faster. The part of the solution that grows is e^(ωt): 2.7 times in 0.30 s. A body that starts at rest beside p also has the part that shrinks. Its distance becomes cosh(ω t) = 1.5 times as large in the first 0.30 s.

THE CART POLE (A6) is a relative: near the upright position its pole falls with the same kind of equation. But its mass moves on an arc, and one pushes the cart with a force. Here one chooses p directly. In three dimensions x and y are independent of each other, which is the practical advantage of the model (Kajita and others, 2001).

The sinh part contains the speed at the start. The next slides use the sum and the difference of the two parts.`,
  );
  H.formula(s, 'B1_part2_eq_pend', ['x: the body, h: its height', 'p: the point where the ground pushes'], 5.7, 1.35, 7.03, 1.45, { fs: 24, split: 3.2, size: 16 });
  H.formula(s, 'B1_part2_eq_sol', null, 5.7, 3.0, 7.03, 1.45, { fs: 17 });
  D.txt(s, ['A spring pulls a mass back. Here the sign is the other way round: the farther x is from p, the stronger the push **away** from it.', 'For h = 0.9 m the falling part becomes 2.7 times as large every 0.30 s.'], { x: 5.7, y: 4.65, w: 7.03, h: 1.8, fontSize: 17, paraSpaceAfter: 8 });
  src(s, `${D.cite('kajita2001')}.`, 5.7, 6.55, 6);

  // picture: B1_part2_pictures_legs.py, part "zmp"
  s = D.deep(
    'B1.G11',
    'Text left',
    'Where the ground may push',
    [
      'The ground pushes at many points of the sole. The mean of these points, weighted by the force, is the **centre of pressure** p.',
      'The ground can only push. So p **cannot leave the support area**. For flat feet p is also the “zero moment point”.',
      'At rest p lies under the body. To speed up to the right, p must lie to the left of it.',
      'Body above the ankle, sole 10 cm longer to the front: a push of up to **0.33 m/s** can be stopped without a step.',
    ],
    `CENTRE OF PRESSURE AND ZERO MOMENT POINT
THE LIMIT: with p at most d away from the body, the acceleration is at most g d / h: 9.81 x 0.10 / 0.9 = 1.09 m/s^2. The friction must be able to give this: at least 1.09 / 9.81 = 0.11, else the foot slips although p is inside the area. A body with the speed v and the ground pushing at the toe comes to rest above the toe if v = ω d = 3.30 x 0.10 = 0.33 m/s.

THE NAME: at this point the horizontal turning moment of the ground forces is zero. Vukobratovic introduced it. As long as the point lies INSIDE the area, the sole does not tip. If it reaches the edge, the foot begins to turn about this edge.

THE LIMITS: p inside the area is necessary, not enough. The foot can still slip or turn about the vertical axis. All conditions of one flat foot together are the contact wrench cone (Caron and others, 2015). On stairs or with hands on a rail there is no single flat ground. Then one calculates with the friction cones of all contacts (A5.G1 has the tipping condition, B4 the general case).

STATIC WALKING is the special case without acceleration: p lies under the centre of mass, so the centre of mass itself must stay above the support area.`,
  );
  await H.fig(s, A + 'B1_part2_G11_pressure.png', 'Two standing bodies. Without acceleration the point p lies under the centre of mass. With acceleration to the right, p lies to the left of it');
  H.formula(s, 'B1_part2_eq_zmp', null, 5.7, 5.3, 7.03, 1.15, { fs: 20 });
  src(s, `${cites('vukobratovic2004', 'wieber2016', 'caron2015')}.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G11',
    'Text left',
    'The capture point: control only what falls',
    [
      'Combine position and speed into ξ = x + v/ω. This is the **capture point**.',
      'ξ runs away from p. The body x follows ξ. If the ground pushes exactly at ξ, then ξ stands still, and x comes to rest above it.',
      'So the robot must control only ξ, the part that falls. The other part returns alone.',
      'If one step is not enough, take several.',
    ],
    `DIVERGENT COMPONENT OF MOTION
CHECK the second equation: d/dt (x + v/ω) = v + (ω^2 / ω)(x - p) = ω (x + v/ω - p). The third one is the definition of ξ, solved for v.

NAMES: capture point (Pratt and others), extrapolated centre of mass (biomechanics), divergent component of motion (Englsberger and others, also in three dimensions).

THE TABLE uses the model with a sole (Koolen and others, 2012). d is the largest distance between ξ and the ankle that can still be stopped with N steps:
d_0 = r, d_N = r + (l + d_(N-1) - r) e^(-ωT)
with r = 0.10 m from the ankle to the toe, l = 0.70 m longest step, T = 0.4 s for one step, h = 0.9 m. d = 0.10, 0.29, 0.34, 0.35 m. Times ω = 3.30 per second this is the speed in the table (body above the ankle).

The gain from more and more steps is small. Faster steps help more: with T = 0.3 s one step stops 1.19 m/s instead of 0.95.

LIMITS OF THE MODEL: constant height, no arms, no turning of the body. People also swing their arms.`,
  );
  H.formula(s, 'B1_part2_eq_dcm', null, 5.7, 1.35, 7.03, 1.25, { fs: 18 });
  D.table(
    s,
    [
      ['Steps allowed', 'Largest speed that can be stopped'],
      ['None, only the sole', '0.33 m/s'],
      ['One', '0.95 m/s'],
      ['Two', '1.11 m/s'],
      ['As many as needed', '1.17 m/s'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [3.2, 3.83], fs: 18, rowH: [0.5, 0.56, 0.56, 0.56, 0.56] },
  );
  D.txt(s, 'Height 0.9 m, sole 10 cm in front of the ankle, longest step 70 cm, 0.4 s for each step.', { x: 5.7, y: 5.75, w: 7.03, h: 0.7, fontSize: 16, color: X.G });
  src(s, `${cites('koolen2012', 'englsberger2015')}. Table: calculated.`, 5.7, 6.55, 6);

  // equation: rule. PowerPoint chart from B1_part2_chart_data.py, key "foot"
  s = D.deep(
    'B1.G11',
    'Text left',
    'A whole walk from one rule',
    [
      'To keep walking, put the foot a fixed distance b **behind** the capture point. S is the wanted step length, T the time of a step.',
      'For S = 0.55 m and T = 0.5 s this gives b = 13 cm.',
      'In the third step a push adds 0.4 m/s. The rule answers with one long step of 83 cm. After that the speed returns.',
      'A robot that always steps the same distance ahead of its body gets faster and faster.',
    ],
    `STABILITY BY FOOT PLACEMENT
WHY IT WORKS: at the start of each step ξ - p = b. At its end ξ - p = b e^(ωT). The next foot is again b behind ξ, so the step length is b e^(ωT) - b = S. Whatever happened before, the falling part is back at its value after ONE step. The other part, x - v/ω - p, shrinks by the factor e^(-ωT) = 0.19 while one foot stands. With the next foot p jumps forwards, and it is large again. In the steady walk it goes from -0.68 m to -0.13 m in every step. After a push it is different from this, and the DIFFERENCE from the steady walk shrinks to 19% with every step. So the speed is normal again after about three steps.

b = 0.55 / (e^(3.30 x 0.5) - 1) = 0.55 / 4.21 = 0.13 m.

THE COMPARISON: the foot is always placed 27.5 cm in front of the body, as in the undisturbed walk. The push is never corrected, because the program does not look at the speed.

LIMITS: the long step of 83 cm must be possible. If not, shorten the time T, or spread the correction over several steps.

This rule, with an estimate of x and v, is the core of many walking controllers. The rest of the robot is told to make it possible.`,
  );
  lines(s, K.foot.t, [['foot from the rule', K.foot.rule, 'k'], ['same step every time', K.foot.same, 'a']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Speed of the body in m/s. Push after 1.25 s', xt: 'Time (s)', xu: 0.5, x1: 4.5, lo: 0, hi: 4, unit: 1, ls: 2.5, alt: 'Line chart: the push lifts the speed from 1.0 to 1.4 m/s. With the rule it returns to its normal swing within about three steps, without it the speed grows beyond 4 m/s within two seconds',
  });
  H.formula(s, 'B1_part2_eq_rule', ['S: step length', 'T: time of a step'], 5.7, 5.45, 7.03, 1.0, { fs: 18, split: 4.6, size: 15 });
  src(s, 'Simulated with the linear inverted pendulum, height 0.9 m.', 5.7, 6.55, 6);

  // ──────────────── G12
  s = D.deep(
    'B1.G12',
    'Text left',
    'Between the steps it swings, at each step it jumps',
    [
      'This item gives you the language in which walking is proved to be stable: a system with two kinds of time.',
      '**Swing:** one foot stands, and the body moves as an ordinary differential equation.',
      '**Impact:** the other foot lands. In this moment the speeds jump, the positions do not.',
      'Such a system is called **hybrid**. A walk is a closed orbit through both parts: after each step the robot is in the same state again.',
    ],
    `HYBRID SYSTEMS
x is the state: angles and speeds of all joints. u are the motor torques. S is the set of states in which the swinging foot touches the ground. Δ is the map that gives the state just after the impact.

THE IMPACT MAP follows from the balance of momentum with three assumptions: the foot does not bounce, it does not slip, and the old standing foot leaves the ground without a pull. Δ also exchanges the names of the two legs, so that the same equations can be used again.

EVERY IMPACT COSTS ENERGY: the part of the speed that points into the new leg is lost.

The pendulum of B1.G11 has no impact: its legs have no mass, and the height is constant.

OTHER HYBRID SYSTEMS in robotics: a hand that makes and breaks contact (B3), a bouncing ball, a gear box.

Review of models and open problems: Grizzle and others (2014).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.1);
  D.eq(s, 'B1_part2_eq_hyb', 5.85, 1.35, { fs: 21, w: 6.73, h: 2.1 });
  rows(
    s,
    [
      ['f, g', 'the movement while one foot stands', X.S],
      ['S', 'all states in which the other foot touches the ground', X.INK],
      ['Δ', 'the jump of the speeds at the impact', X.A],
      ['u', 'the torques of the motors', X.T],
    ],
    5.7, 3.65, 7.03, 0.6, 0.1, 1.2, { f1: 18, f2: 17 },
  );
  src(s, `${cites('grizzle2014', 'westervelt2003')}.`, 5.7, 6.55, 6);

  // animation: B1_part2_pictures_legs.py, part "wheel"
  s = D.deep(
    'B1.G12',
    'Text left',
    'The simplest walker: a wheel without a rim',
    [
      'Take a wheel and remove the rim. On a gentle slope it “walks” from spoke to spoke. Each spoke is a pendulum on its head.',
      'At each impact it loses speed. The turning speed Ω is multiplied by cos 2α. 2α is the angle between two spokes.',
      'With 12 spokes this is 0.866: one quarter of the energy is lost in every step.',
      'The slope gives it back. A steady gait begins when loss and gain are equal.',
    ],
    `THE RIMLESS WHEEL
THE FACTOR: the angular momentum about the NEW contact point does not change at the impact. Before it is m l^2 Ω cos(2α), after it m l^2 Ω. So the factor is cos(2α) for a wheel with its whole mass in the centre. cos(30 degrees) = 0.866, squared 0.75.

GAIN PER STEP: the centre sinks by 2 l sin(α) sin(γ), γ is the angle of the slope.

THE ANIMATION: spokes of 1 m, slope 4 degrees, whole mass in the centre. It starts too slowly and approaches the steady gait: 1.46 rad/s after each impact.

McGeer (1990) built walking machines with legs and knees that walk down a gentle slope without a motor and without a program. Collins and others (2005) replaced the slope by small motors: their walker needs as little energy as a person (cost of transport 0.2).

A LESSON FOR DESIGN: many small steps lose less than a few large ones. With 24 spokes the factor is 0.966 and only 7 percent of the energy is lost.`,
  );
  await H.fig(s, G + 'B1_part2_G12_wheel.gif', 'Animation: a wheel without a rim walks down a slope of 4 degrees from spoke to spoke, a curve shows how its turning speed approaches a steady gait');
  H.formula(s, 'B1_part2_eq_impact', ['+ after, − before the impact'], 5.7, 5.05, 7.03, 1.3, { fs: 23, split: 3.6, size: 16 });
  src(s, `${D.cite('mcgeer1990')}. Animation: calculated.`, 5.7, 6.55, 6);

  // equation: map. PowerPoint chart from B1_part2_chart_data.py, key "ret"
  s = D.deep(
    'B1.G12',
    'Text left',
    'From step to step: the return map',
    [
      'Look only once per step, just after the impact. The whole walk becomes a sequence of numbers. The rule from one to the next is the **return map** (Poincaré map).',
      'Where the line crosses the diagonal, the next step equals the last one: the steady gait.',
      'It is stable if the line is **less steep** than the diagonal. Here the slope is 0.75: every step removes a quarter of the deviation.',
      'The lines begin where the wheel just gets over its next spoke. On a slope below 1.08° there is no steady gait.',
    ],
    `STABILITY OF A GAIT
WHY Ω SQUARED? In the square the map is a straight line. The steady value is Ω^2 = c^2 G / (1 - c^2) with c = cos(2α) and G = 4 g sin(α) sin(γ) / l. For 4 degrees: 1.46 rad/s, for 2 degrees: 1.03 rad/s.

GETTING OVER THE TOP: after the impact the wheel must climb by l (1 - cos(α - γ)). It needs Ω^2 > 2 g (1 - cos(α - γ)) / l. For 4 degrees: 0.60 rad/s, so Ω^2 = 0.36, for 2 degrees 0.50. The lines in the chart begin there. A wheel that starts slower falls back and comes to rest on two spokes. The smallest slope with a steady gait is 1.08 degrees.

FOR A REAL ROBOT the state has many numbers. The derivative of the return map is a matrix. The gait is stable if all its eigenvalues are smaller than 1 in size. One calculates it by simulating one step from states close to the orbit.

ORBITAL STABILITY: the robot returns to the same movement, but it may be a little earlier or later than without the disturbance. For walking this is what we want.`,
  );
  // from large to small, so that the missing points stand at the end of a line
  const back = (q) => [...q].reverse().filter((v) => v !== null);
  lines(s, back(K.ret.x), [['slope 4°', back(K.ret['4']), 'k'], ['slope 2°', back(K.ret['2']), 't'], ['the same as before', back(K.ret.x), 'g']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Square of the turning speed after the next impact', xt: 'Square of the turning speed after this impact (rad²/s²)', xu: 1, xf: '0', x1: 4, lo: 0, hi: 4, unit: 1, ls: 2.5, alt: 'Chart: two straight lines with the slope 0.75, for a floor of 4 and 2 degrees, cross the diagonal at 2.13 and 1.06',
  });
  H.formula(s, 'B1_part2_eq_map', null, 5.7, 5.45, 7.03, 1.0, { fs: 18 });
  src(s, 'Calculated: spokes of 1 m, 30° apart, mass in the centre.', 5.7, 6.55, 6);

  s = D.deep(
    'B1.G12',
    'Title only',
    'Three ways to give a robot a stable gait',
    null,
    `FROM ANALYSIS TO DESIGN
VIRTUAL CONSTRAINTS: the motors force the joints to follow functions of one angle θ, for example the angle of the standing leg. y is the error of this rule. If the functions are chosen so that the impact does not destroy the rule, the whole robot behaves like a system with ONE angle, and its stability can be checked with a map like the one of the wheel. This is the method of hybrid zero dynamics (Westervelt, Grizzle, Koditschek, 2003).
ITS CONDITIONS: a robot that moves in a plane, with one joint without a motor (the ankle or the point of the foot). θ must grow during the whole step. The motors keep y = 0 and also its derivative at 0, and the impact must lead from this set back into this set. With more joints without motors the map has more than one number.

ENERGY SHAPING: a passive walker needs a slope. Motors can change the potential energy so that the flat floor feels like the slope (Spong and Bullo, 2005). A second term brings the energy back to its wanted value.

OPTIMISATION AND LEARNING: choose the gait by trajectory optimisation (C7), or let reinforcement learning find it (D2). There is then usually no proof. Stability is tested in simulation with many disturbances.

WHAT THE ROBOTS OF TODAY USE: mostly model predictive control and learned policies. The ideas of orbit, phase and return map are still used to understand and to test them.

B4 continues with robots that use all their joints.`,
  );
  D.table(
    s,
    [
      ['Idea', 'What the motors do', 'What you can prove', 'Source'],
      ['**Virtual constraints**', 'All joints follow functions of one angle, for example that of the standing leg', 'A stable orbit, from a map with one number', D.cite('westervelt2003')],
      ['**Energy shaping**', 'They change the energy so that a flat floor feels like a slope', 'The passive gait also exists on the flat floor', D.cite('spong2005')],
      ['**Optimise or learn**', 'What a search or a neural network has found', 'Usually nothing. Test with many pushes', D.cite('hwangbo2019')],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.6, 4.3, 3.2, 2.03], fs: 16, rowH: [0.5, 1.1, 1.0, 1.0] },
  );
  H.formula(s, 'B1_part2_eq_virt', ['y: the error that the motors remove, θ: the angle of the standing leg.', 'If y stays 0, a robot in a plane with one free joint moves like a system with one angle.'], 0.6, 5.25, 12.13, 1.2, { fs: 21, split: 4.6, size: 16 });

  // ──────────────── G13
  // picture: B1_part2_pictures_legs.py, part "phases"
  s = D.deep(
    'B1.G13',
    'Text left',
    'Two numbers for each leg',
    [
      'This item gives you a way to write every gait as a short row of numbers, and to compare robots of different size.',
      '**Duty factor** β: the part of the cycle in which the foot stands. In a walk β is usually above 0.5, in a run below.',
      '**Phase**: when the foot lands, as a part of the cycle, counted from the left hind foot.',
      'Trot: both numbers are 0.5. The diagonal legs have the same phase.',
    ],
    `DUTY FACTOR AND PHASE
THE ROWS in the picture, phases for left hind, left front, right hind, right front:
Walk: 0, 0.25, 0.5, 0.75 with β = 0.75. Three feet stand at every moment.
Trot: 0, 0.5, 0.5, 0 with β = 0.5.
Gallop: 0, 0.48, 0.12, 0.60 with β = 0.27: a typical example. There is a time without any foot on the ground.

SYMMETRICAL GAITS: left and right do the same, half a cycle apart. Then two numbers describe the whole gait: β and the phase between front and hind foot of the same side. Hildebrand drew horses and many other animals into this plane (1965).

WALK AND RUN: with two legs and β > 0.5 both feet stand together for a moment. With β < 0.5 there is a flight phase. There are exceptions: in "grounded running" people bounce as in a run, but with β = 0.51 (Bonnaerens and others, 2019). β tells you about the contact, not about the forces.

IN PROGRAMS this is the "gait scheduler": a clock from 0 to 1 and, for each leg, phase and duty factor. Learned walking programs often get the same clock as an input.`,
  );
  await H.fig(s, A + 'B1_part2_G13_phases.png', 'Bars for walk, trot and gallop: which foot stands during which part of the cycle. Duty factors 0.75, 0.5 and 0.27');
  H.formula(s, 'B1_part2_eq_duty', ['time on the ground / time of one cycle'], 5.7, 5.35, 7.03, 1.1, { fs: 20, split: 2.8, size: 16 });
  src(s, `${cites('hildebrand1965', 'bonnaerens2019')}. Bars: typical examples.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G13',
    'Text left',
    'The same gait at another size',
    [
      'On its arc over the foot the body needs a force m v²/ℓ. Only gravity can give it. The ratio of the two is the **Froude number**.',
      'Two bodies with the same shape and the same Froude number move in the same way: same angles, same duty factor. This is **dynamic similarity**.',
      'So tests with a small robot tell you something about a large one. Compare them at equal Fr, not at equal speed.',
    ],
    `DYNAMIC SIMILARITY
DERIVATION: the equations of motion contain lengths, times and g. Measure lengths in leg lengths l and times in sqrt(l / g). Then g disappears, and the speed becomes v / sqrt(g l) = sqrt(Fr). Everything without a unit (angles, duty factor, cost of transport, step length / leg length) can depend only on the shape and on Fr.

LIMITS: springs in the legs bring a second number. Air resistance and the strength of the material do not scale in the same way.

EVIDENCE: Kram and others (1997) let people walk with a part of their weight taken away. The change from walking to running came at lower speed. The Froude number was 0.45 with the full weight, 0.56 at 50% and 40%, but 0.83 at 20% and 1.13 at 10%. So the similarity breaks down when gravity is small. One reason that the authors discuss: the swinging legs push, too, and this part does not become smaller.

ON THE MOON gravity is 17% of ours. With 0.5 running would begin at 0.85 m/s, a slow walk on the Earth. The measurements at 20% and 10% say that the number is higher there. With 0.83 it would be 1.1 m/s. So the row in the table is a lower estimate.

Fr = 1 is the limit at which a stiff leg would lose the ground above the foot: 3.0 m/s for a leg of 0.9 m.`,
  );
  H.formula(s, 'B1_part2_eq_froude', null, 5.7, 1.35, 7.03, 1.45, { fs: 23 });
  D.table(
    s,
    [
      ['Running begins (Fr = 0.5)', 'Leg', 'Gravity', 'Speed'],
      ['Person', '0.90 m', '9.81 m/s²', '2.1 m/s'],
      ['Robot dog', '0.30 m', '9.81 m/s²', '1.2 m/s'],
      ['Small robot dog', '0.25 m', '9.81 m/s²', '1.1 m/s'],
      ['Person on the Moon', '0.90 m', '1.62 m/s²', '0.85 m/s *'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [3.0, 1.2, 1.45, 1.38], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  src(s, `* Probably more, see notes. ${cites('alexander1989', 'kram1997')}. Speeds: calculated.`, 5.7, 6.55, 7);

  // ──────────────── G14
  // picture: B1_part2_pictures_air.py, part "frames"
  s = D.deep(
    'B1.G14',
    'Text left',
    'Frames, numbers and signs',
    [
      'This item gives you the complete equations of a quadrotor, with signs that fit the exercise.',
      'Body frame: x forwards, y left, z up. Rotations are positive by the right-hand rule: **roll** about x leans to the right, **pitch** about y puts the nose down, **yaw** about z turns left.',
      'R is the rotation matrix from the body to the world. Its third column is the pull axis.',
      'The numbers of the propellers and their directions are a choice. Write them down once.',
    ],
    `CONVENTIONS
WHY SO CAREFUL? Most first crashes come from a wrong sign or a wrong number of a propeller. PX4 and most papers from aviation use x forwards, y RIGHT, z DOWN. Then pitch positive means nose UP, and yaw positive means a turn to the right. ROS uses x forwards, y left, z up, as here.

THE DRONE OF THE EXERCISE: mass 0.5 kg, arms: l = 0.12 m forwards and to the side, moments of inertia 0.0035, 0.0035, 0.006 kg m^2, thrust 1.362e-5 N per (rad/s)^2, drag torque 2e-7 N m per (rad/s)^2, motor lag 25 ms.

HOVER: 1.23 N for each propeller, 300 rad/s, 2,865 turns per minute.

THE PROPELLER TURNS LEFT, so the air pushes the body to the RIGHT. This is why propellers 1 and 4, which turn left, have a minus in the last row of the matrix (two slides later).`,
  );
  await H.fig(s, A + 'B1_part2_G14_frames.png', 'A quadrotor from above with x forwards, y to the left and z up. Propellers 1 and 4 turn to the left, 2 and 3 to the right', {
    key: 'Papers from aviation often use y to the right and z down. Check before you copy a formula.',
  });

  s = D.deep(
    'B1.G14',
    'Text left',
    'Force and torque: the rigid body',
    [
      'The propellers give one force F along the pull axis R e_z, and a torque τ. Nothing else can be ordered.',
      'Position: the force acts only in **one direction of the body**. So a sideways acceleration needs another R.',
      'Orientation: three torques for three angles. This part is fully actuated and fast.',
      'So the system has the form of a cascade: torque → rotation → force direction → position.',
    ],
    `THE EQUATIONS OF MOTION
FIRST LINE: Newton for the centre of mass in the world frame. e_z = (0, 0, 1). c is a linear drag coefficient, w the wind. In the exercise c = 0.12 N per m/s. At higher speeds the drag grows with the square.

SECOND LINE: [ω]x is the skew-symmetric matrix of the turning rate ω, measured in the body frame by the gyroscope. J is the inertia matrix. The term ω x Jω is zero when the drone turns about one main axis only, and small in slow flight.

LEFT OUT: the angular momentum of the propellers, the bending of the blades (it gives a drag that is linear in the speed), the disturbed air between the propellers and near the ground. Mahony, Kumar and Corke (2012) discuss them.

COUNT: position and orientation have 6 degrees of freedom, F and τ are 4 inputs. Two are missing: this is the underactuation of the main slide.`,
  );
  H.formula(s, 'B1_part2_eq_trans', null, 5.7, 1.35, 7.03, 1.35, { fs: 20 });
  H.formula(s, 'B1_part2_eq_rot', null, 5.7, 2.9, 7.03, 1.35, { fs: 20 });
  rows(
    s,
    [
      ['p, w', 'position of the centre of mass, wind', X.INK],
      ['ω, J', 'turning rate in the body frame, inertia matrix', X.INK],
      ['c', 'drag of the air for each m/s', X.INK],
    ],
    5.7, 4.45, 7.03, 0.58, 0.1, 1.3, { f1: 17, f2: 16.5 },
  );
  src(s, `${D.cite('mahony2012')}.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G14',
    'Text left',
    'Control allocation: the matrix of the mixer',
    [
      'Each propeller gives a force f_i and a small torque c f_i about its own axis. Here c = 1.47 cm.',
      'Stack everything into a matrix. It has **full rank**: every wish (F, τ) has exactly one answer.',
      'Its inverse is the mixer. The signs are those of the column of the propeller.',
      'With six or eight propellers there are many answers. Then one chooses, for example the one with the smallest forces.',
    ],
    `CONTROL ALLOCATION
c = drag torque coefficient / thrust coefficient = 2e-7 / 1.362e-5 = 0.0147 m. This small lever is why turning is weak: l / c = 0.12 / 0.0147 = 8.2.

THE INVERSE in numbers (columns F, τ_x, τ_y, τ_z):
1: 0.25, 2.08, -2.08, -17.0
2: 0.25, -2.08, -2.08, 17.0
3: 0.25, 2.08, 2.08, 17.0
4: 0.25, -2.08, 2.08, -17.0

MORE PROPELLERS: the matrix is 4 x n. The pseudo-inverse gives the smallest sum of squares. It does not know the limits of the motors; for that one solves a small quadratic program or goes through a list of priorities (review: Johansen and Fossen, 2013).

FULL RANK IS NOT ENOUGH: a propeller can only push. Du and others (2015) show that a hexacopter with alternating directions cannot hover with full control after one failure, although its matrix still has rank 4. What counts is whether hovering lies INSIDE the set of reachable forces and torques.

ROTOR SPEED: f = k Ω^2, so the order for the motor is the root of f / k.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.6);
  D.eq(s, 'B1_part2_eq_alloc', 5.85, 1.35, { fs: 18, w: 6.73, h: 2.6 });
  H.formula(s, 'B1_part2_eq_inv', null, 5.7, 4.15, 7.03, 1.25, { fs: 19 });
  D.txt(s, 'ℓ = 0.12 m. Propellers 1 and 4 turn left, so the air turns the body to the right: a **minus** in the last row.', { x: 5.7, y: 5.55, w: 7.03, h: 0.9, fontSize: 17 });
  src(s, `${cites('johansen2013', 'du2015')}.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G14',
    'Text left',
    'When a motor reaches its limit',
    [
      'A propeller gives between 0 and f_max. The inverse matrix does not know this.',
      'The program keeps an order of importance: first **leaning**, then **lift**, then **turning**.',
      'It moves the lift up or down until the leaning part fits between the limits. What is left over is for turning.',
      'The mixer of the exercise cuts each motor alone. Near the limit this changes all four wishes at once.',
    ],
    `A MIXER WITH PRIORITIES
TEST with the drone of the exercise (f_max = 5 N):
F = 4.9 N, a strong wish to lean (τ_x = 0.9 N m) and to turn (τ_z = 0.05 N m). The leaning part alone is +/-1.875 N, more than the 1.23 N of hovering. The program raises the lift to 7.5 N, keeps the leaning, and gives the turning nothing: 3.75, 0, 3.75, 0 N.

Cutting each motor gives 2.25, 0.20, 3.95, 0 N instead: the leaning torque is only 0.72 N m, and the drone also gets a pitch torque of 0.18 N m that was not wanted.

RAISING THE LIFT to keep the control while the drone falls or lands is called "air mode" in some autopilots. On the ground it must be off, otherwise the drone jumps.

LEAN before LIFT: losing height for a moment is less dangerous than losing the control of the tilt.

PX4 and ArduPilot use the same idea with more cases.`,
  );
  D.code(
    s,
    `L, C = 0.12, 0.0147
S = np.array([[ 1, -1,  1, -1],    # roll
              [-1, -1,  1,  1],    # pitch
              [-1,  1,  1, -1]])   # yaw

def mix(F, tx, ty, tz, fmax=5.0):
    lean = np.array([tx, ty]) @ S[:2] / (4 * L)
    lean *= min(1, fmax / max(np.ptp(lean), 1e-9))
    lift = np.clip(F / 4, -lean.min(),
                   fmax - lean.max())
    f = lift + lean
    yaw = tz / (4 * C) * S[2]
    room = np.where(yaw > 0, fmax - f, f)
    k = min(1, np.min(room / np.maximum(abs(yaw),
                                        1e-9)))
    return f + k * yaw`,
    5.7, 1.35, 7.03, 5.1, 14.5,
  );

  // ──────────────── G15
  s = D.deep(
    'B1.G15',
    'Text left',
    'Two loops and a motor that needs time',
    [
      'This item gives you the limits of the inner loops: how large the gains may be, how often they must run, and how to compare two orientations.',
      'One axis: the angle loop orders a turning rate, the rate loop orders an acceleration, and the motor follows with the time constant T.',
      'If the program ran without a break, the loop would be stable for **K_A T < 1**. Here K_A T = 8 × 0.025 = 0.2.',
      'So the motor alone is not the problem. The problem is the time between two corrections.',
    ],
    `THE CONTINUOUS LOOP
Third-order polynomial: with Routh's test a_2 a_1 > a_3 a_0, here K_R > T K_R K_A. K_R cancels: with a motor of first order the gain of the rate loop could be as large as you like. On a real machine a further delay, the bending of the arms, and the noise of the gyroscope limit it.

POLES for our numbers (K_A = 8, K_R = 25, T = 0.025 s): -12.1 and -14.0 +/- 21.6 i, per second. The rate loop swings a little (damping 0.54).

WITHOUT THE MOTOR LAG: poles of s^2 + K_R s + K_R K_A. For K_R = 4 K_A both are equal: the limit without swinging. This is where the rule "inner loop at least four times faster" comes from. Here K_R / K_A = 3.1.

A1.G7 and A6 have the delay limit of one integrator: gain x delay < π/2. Our loop has two integrators and a motor, so the number is different.`,
  );
  H.formula(s, 'B1_part2_eq_loop', null, 5.7, 1.35, 7.03, 1.35, { fs: 16.5 });
  H.formula(s, 'B1_part2_eq_routh', null, 5.7, 2.9, 7.03, 1.35, { fs: 19 });
  rows(
    s,
    [
      ['K_A = 8 /s', 'angle loop: 1 rad of error orders 8 rad/s', X.T],
      ['K_R = 25 /s', 'rate loop: 1 rad/s of error orders 25 rad/s²', X.A],
      ['T = 25 ms', 'the motor has done 63% of a change after T', X.S],
    ],
    5.7, 4.45, 7.03, 0.58, 0.1, 1.9, { f1: 17, f2: 16.5 },
  );

  // equation: samp. PowerPoint chart from B1_part2_chart_data.py, key "eig"
  s = D.deep(
    'B1.G15',
    'Text left',
    'How often must the inner loops run?',
    [
      'Between two corrections the order stays constant. Angle, rate and acceleration after the time h follow from the matrix exponential.',
      'The loop is stable if every eigenvalue of A_h − B_h K is smaller than 1 in size.',
      'The curve crosses 1 at **13.6 corrections per second**. This fits the exercise: 10 crash, 25 survive.',
      'With a motor of 50 ms the limit is 23, with K_R = 50 it is 28 per second.',
    ],
    `THE SAMPLED LOOP
z = (angle, rate, acceleration). Between two corrections: z' = A z + B u with u constant (zero-order hold). A_h = e^(A h), B_h = the integral of e^(A s) B over one interval. The feedback u = -K z with K = (K_R K_A, K_R, 0).

VALUES: 250 per second: 0.954 per interval. This looks close to 1, but there are 250 intervals in a second: after one second 0.954^250 = 0.00001 is left. 25 per second: 0.850, after one second 0.017. 15: 0.965. 12: 1.05. 10: 1.14, so a disturbance grows by the factor 3.6 every second.

THE MODEL is linear, with a motor whose FORCE follows the order with T. The program of the exercise calculates the motor SPEED in steps of 4 ms and squares it, and it can only correct after whole steps: 14 per second becomes 250 / 18 = 13.9. So its limit is close to 13.6, not exactly there.

NOT INCLUDED: the time that the program needs, delays of the sensor bus, the limits of the motors, the outer loops. Each of them moves the limit up. So take at least ten times the calculated limit.

THE CHART begins at 8 per second. Above 35 per second the size of the largest eigenvalue grows again. The loop does not become worse: there are more intervals in each second.

PX4 (documentation of version 1.18) runs the rate loop 400 times per second as delivered. 100 to 2,000 can be chosen.`,
  );
  lines(s, K.eig.r, [['largest eigenvalue', K.eig.a, 'a'], ['limit: 1', K.eig.r.map(() => 1), 'g']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Size of the largest eigenvalue. Below 1: stable', xt: 'Corrections per second', xu: 10, xf: '0', x0: 0, x1: 60, lo: 0.7, hi: 1.3, unit: 0.1, fmt: '0.0', ls: 2.75, alt: 'Line chart: the largest eigenvalue falls from 1.27 at 8 corrections per second, crosses 1 at 13.6 and reaches 0.83 at 35',
  });
  H.formula(s, 'B1_part2_eq_samp', null, 5.7, 5.45, 7.03, 1.0, { fs: 21 });
  src(s, `Calculated for the drone of the exercise. Rates of an autopilot: ${D.cite('px4_parameters')}.`, 5.7, 6.55, 6.4);

  s = D.deep(
    'B1.G15',
    'Text left',
    'The error between two orientations',
    [
      'Up to about 30° you may subtract roll and pitch. For a flip or a fast curve this fails: the three angles depend on each other, and at 90° two of them are the same.',
      'Compare the **rotation matrices** instead. R is the real one, R_d the wanted one. The drone turns **against** the error e_R, so there is a minus sign.',
      'Its length is the sine of the angle. So at 180° it is zero, although the drone hangs on its head.',
    ],
    `ATTITUDE CONTROL ON SO(3)
The symbol after the bracket (the "vee map") takes the three numbers out of a skew-symmetric matrix. CHECK THE SIGN: R turned by +10 degrees about z, R_d = 1: e_R = (0, 0, sin 10 degrees). The torque must be negative.

e_ω is the error of the turning rate in the body frame. The law on the slide holds for a wanted orientation that stands still: then e_ω = ω. If it moves, e_ω = ω - R^T R_d ω_d, and the torque gets a feedforward part for the wanted turning.

Lee, Leok and McClamroch (2010) prove that the error goes to zero exponentially for all starting errors below 180 degrees, as long as the first turning rate is not too large.

NO CONTINUOUS FEEDBACK CAN DO BETTER THAN "ALMOST ALWAYS": the space of rotations has no point from which everything flows into the goal without another point of rest. The point of rest is unstable, so noise is enough to leave it. But it can be left slowly: use the angle itself (as on the next slide), not the sine.

QUATERNIONS: q and -q are the same orientation. A program that forgets this sometimes turns the long way round. Multiply the error by the sign of its first number.

A2.G2 has the logarithm of a rotation, A2.G8 the quaternions.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.5);
  D.eq(s, 'B1_part2_eq_eR', 5.85, 1.35, { fs: 16, w: 6.73, h: 1.5 });
  D.table(
    s,
    [
      ['Description', 'Good', 'Watch out'],
      ['Roll, pitch, yaw', 'Easy to read', 'At 90° of pitch one freedom is lost'],
      ['Rotation matrix', 'Works everywhere', 'Error of the sine: zero at 180°'],
      ['Quaternion', 'Four numbers, fast', 'q and −q are the same orientation'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [2.0, 1.95, 3.08], fs: 16.5, rowH: [0.5, 0.75, 0.75, 0.75] },
  );
  src(s, `${D.cite('lee2010')}.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G15',
    'Text left',
    'First the tilt, then the direction',
    [
      'The tilt decides where the drone flies and whether it falls. The direction of the nose hardly matters. And turning is 14 times slower than leaning.',
      'So split the error: first turn the **pull axis** z to the wanted one, on the shortest way. What is left is a turn about z.',
      'Give the first part a large gain and the second a small one.',
      'The program uses the angle, not its sine. So it also works on the head.',
    ],
    `TILT-PRIORITISED CONTROL
14 TIMES: the same change of the propeller forces (0.3 N each) gives 41 rad/s^2 of leaning and 2.9 rad/s^2 of turning. (8.2 times less torque, and a moment of inertia that is 1.7 times larger.)

THE PROGRAM: z and zd are the third columns of R and Rd. Their cross product is the axis, arctan2 of sine and cosine gives the angle up to 180 degrees. If both axes are opposite, the axis is not defined: we take the x axis of the body. After the first rotation only a turn about z is missing; its angle stands in the first column of the remaining rotation.

ROTVEC(v) is the rotation about the axis v by the angle |v|: scipy.spatial.transform.Rotation.from_rotvec(v).as_matrix().

The result is the wanted turning rate in the BODY frame, the order for the rate loop. Limit it before you use it.

TESTED for random orientations: with these rates the error goes to zero from every start, also from upside down.

Brescianini and D'Andrea (2020) give the same split with quaternions and a proof. The attitude controller of PX4 also treats yaw with lower weight.`,
  );
  D.code(
    s,
    `def rates(R, Rd, k_tilt=8.0, k_yaw=2.0):
    z, zd = R[:, 2], Rd[:, 2]
    axis = np.cross(z, zd)
    s, c = np.linalg.norm(axis), z @ zd
    if s > 1e-9:
        tilt = axis / s * np.arctan2(s, c)
    else:                   # same or opposite
        tilt = R[:, 0] * (0 if c > 0 else np.pi)
    rest = (rotvec(tilt) @ R).T @ Rd
    turn = np.arctan2(rest[1, 0], rest[0, 0])
    return (k_tilt * R.T @ tilt
            + np.array([0, 0, k_yaw * turn]))`,
    5.7, 1.35, 7.03, 4.1, 15,
  );
  D.card(s, 5.7, 5.65, 7.03, 0.8);
  D.txt(s, 'R, Rd: rotation matrices, body to world. The result is the order for the rate loop.', { x: 5.95, y: 5.65, w: 6.55, h: 0.8, fontSize: 16, valign: 'middle' });
  src(s, `${D.cite('brescianini2020')}.`, 5.7, 6.55, 6);

  // ──────────────── G16
  s = D.deep(
    'B1.G16',
    'Text left',
    'Four curves determine everything',
    [
      'This item gives you the way from a wanted path p(t) to tilt, turning rate and the four motors, without a search.',
      'Choose the position p(t) and ψ(t), the level direction for the nose. All other quantities follow by **derivatives**. Such a system is called **differentially flat**.',
      'The acceleration plus gravity gives the pull vector t. Its length is the lift for each kilogram, its direction the tilt.',
      'So planning means: find smooth curves for four numbers.',
    ],
    `DIFFERENTIAL FLATNESS OF THE QUADROTOR
Shown for quadrotors by Mellinger and Kumar (2011). Flat outputs: x, y, z, ψ.

THE CHAIN, step by step:
1. z_B = t / |t|. With x_C = (cos ψ, sin ψ, 0): y_B = z_B x x_C, divided by its length, x_B = y_B x z_B. These are the columns of R.
2. ω is the vector in R^T R' (R' = derivative of R). It needs the jerk and ψ'.
3. ω' from the snap and from ψ'', together with the lower derivatives.
4. τ = J ω' + ω x J ω.
5. F and τ into the inverse matrix of B1.G14. Then check that each force lies between 0 and f_max.

So the path must be four times differentiable. A corner with a finite speed needs an infinite torque.

CHECK with the main slide: only acceleration a to the side: t = (a, 0, g). tan(tilt) = a / g.

WHAT ψ MEANS: x_C is level. The nose x_B is the projection of x_C onto the plane of the propellers. Seen from above, the nose points along ψ only if the drone is level, or leans only forwards or only to the side. Example: pull axis (0.5, 0.5, 0.71) and ψ = 0. Seen from above the nose points to -18 degrees. In the same way the rate about z_B is NOT ψ'. Also with a constant ψ a leaning drone that changes its lean must turn about z_B. So take all three rates from R^T R'.

SINGULAR POINTS: t = 0, a free fall. Then the tilt is not defined, and the propellers stand still. Also a pull axis that is parallel to the wanted direction of the nose.

WITH DRAG that is linear in the speed the quadrotor is still flat; the formula for t gets one more term.

A car (part 1) is flat, too: position of the rear axle as a curve gives direction, speed and steering angle.`,
  );
  H.formula(s, 'B1_part2_eq_flat', null, 5.7, 1.35, 7.03, 1.45, { fs: 18 });
  D.table(
    s,
    [
      ['Derivative of p(t)', 'What it determines'],
      ['1st: speed', 'drag of the air'],
      ['2nd: acceleration', 'lift and **tilt**'],
      ['3rd: jerk', 'the **turning rate**'],
      ['4th: snap', 'the **torque**, so the motors'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [3.0, 4.03], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, 'Then J gives the torque, B1.G14 the four forces.', { x: 5.7, y: 6.0, w: 7.03, h: 0.45, fontSize: 17 });
  src(s, `${D.cite('mellinger2011')}.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G16',
    'Text left',
    'How fast may the circle be?',
    [
      'The part of the jerk at right angles to the pull axis z_B gives the turning rates about x and y. The third one, about z_B, comes from RᵀṘ.',
      'With this you can check a path **before** the flight: is there enough lift, is the tilt allowed, can the motors turn the drone fast enough?',
      'On a circle the acceleration grows with v², the jerk with v³. At low speed the turning rate does almost the same.',
    ],
    `FROM JERK TO TURNING RATE
x_B, y_B, z_B are the axes of the body in the world frame. Differentiate F z_B = m t: the change of the length goes along z_B, the change of the direction is F (ω x z_B). This gives h.

THE TABLE: circle of radius 1 m, constant speed, height constant. Acceleration v^2 / r, pull sqrt(g^2 + a^2), jerk v^3 / r^2.
Turning rate = jerk / pull = v^3 / (r^2 sqrt(g^2 + a^2)). As long as a is small against g, the root is nearly g, and the rate grows with the third power. From 1 to 3 m/s the jerk becomes 27 times as large, the rate 20 times.
2 m/s: 4.0 m/s^2, 22.2 degrees, 1.08 times the weight, 0.76 rad/s.
At constant height the pull axis moves on a cone. At 3 m/s it turns with 2.03 rad/s, 116 degrees per second.

TIME SCALING: a path is too fast? Fly it slower by the factor k in time. Speed / k, acceleration / k^2, jerk / k^3, snap / k^4. The shape stays the same. This is the simplest way to make a path possible.

The exercise limits each of the two angles (to the side, forwards) to 0.5 rad = 28.6 degrees. If both are at their limit, the axis leans by 39.6 degrees: arccos(cos 0.5 x cos 0.5).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.3);
  D.eq(s, 'B1_part2_eq_jerk', 5.8, 1.35, { fs: 15.5, w: 6.83, h: 1.3 });
  D.table(
    s,
    [
      ['Circle, radius 1 m', '1 m/s', '2 m/s', '3 m/s'],
      ['Acceleration', '1.0 m/s²', '4.0 m/s²', '9.0 m/s²'],
      ['Tilt', '6°', '22°', '43°'],
      ['Pull / weight', '1.01', '1.08', '1.36'],
      ['Turning rate of the pull axis', '6 °/s', '43 °/s', '116 °/s'],
      ['One round', '6.3 s', '3.1 s', '2.1 s'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [3.1, 1.3, 1.3, 1.33], fs: 17, rowH: [0.48, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  src(s, `Formula: ${D.cite('mellinger2011')}. Table: calculated.`, 5.7, 6.55, 6.4);

  // picture: B1_part2_pictures_air.py, part "circle"
  s = D.deep(
    'B1.G16',
    'Text left',
    'Look ahead: tell each loop what comes',
    [
      'A cascade of P controllers follows a moving goal only with a lag. At 1 m/s on a circle our drone is on average 86 cm away from its goal.',
      'You know the path. So give the speed loop the **wanted speed** and the angle loop the **wanted acceleration** as well. This is feedforward (A2).',
      'The loops now only correct small errors: 4 cm.',
      'The path itself: polynomials with the smallest **snap** through a few points need calm motors.',
    ],
    `FEEDFORWARD IN THE CASCADE
SIMULATED with the drone of the exercise (same gains, same limits), circle of 1 m radius, 1 m/s. Mean distance from the goal in the last six of 19 seconds: 86 cm with the position only, 31 cm with the speed, 4 cm with speed and acceleration. In the exercise (number 9) the drone first takes off and then enters the circle: 85 cm.

Position only: the drone needs an error to get an order. On a circle it flies a smaller circle and stays behind. With the speed it is pushed outwards, because the loop does not know that it must lean inwards.

MINIMUM SNAP: each piece of the path is a polynomial of degree 7. The integral of the squared snap is quadratic in its coefficients, the conditions at the points are linear: a quadratic program (C7), solved within milliseconds. The turning of the nose gets its own, smaller penalty.

FASTER THAN THIS: racing drones fly at the limit of their motors. There one plans the time-optimal path, uses model predictive control, or learns the controller. In 2023 a learned controller won races against human champions (Kaufmann and others).`,
  );
  await H.fig(s, A + 'B1_part2_G16_circle.png', 'Three flights on a circle. Mean distance from the goal: 86 cm with the position only, 31 cm with the speed, 4 cm with speed and acceleration');
  H.formula(s, 'B1_part2_eq_snap', ['smallest snap between', 'given points and times'], 5.7, 4.95, 7.03, 1.45, { fs: 18, split: 3.9, size: 16 });
  src(s, `Snap: ${D.cite('mellinger2011')}. Racing: ${D.cite('kaufmann2023')}. Flights: simulated.`, 5.7, 6.55, 6.4);

  // ──────────────── G17
  // picture: B1_part2_pictures_air.py, part "tube"
  s = D.deep(
    'B1.G17',
    'Text left',
    'Momentum theory: the tube of air',
    [
      'This item gives you the smallest possible power for hovering, the best battery, and the best speed.',
      'The propeller is a thin disc that pushes air down. The air passes it with the speed v. Far below it moves with **2v**.',
      'Push = kilograms of air per second × 2v. Power = push × v.',
      'Solved for v and inserted, this gives the formula of the main slide, P = √((m g)³ / (2 ρ A)).',
    ],
    `DERIVATION
Mass flow through the disc: ρ A v. Speed far below: w. Push F = ρ A v w (momentum). Power = F v (work of the disc) = 1/2 ρ A v w^2 (energy of the air). Divide: v = w / 2.

A is the area of ALL propellers together. Four small ones of 25.4 cm have the area of one of 51 cm.

EXAMPLE 1 kg, A = 0.203 m^2: v = sqrt(9.81 / (2 x 1.225 x 0.203)) = 4.4 m/s at the disc, 8.9 m/s far below. P = 9.81 x 4.4 = 43.6 W.

ASSUMPTIONS: the push is spread evenly over the disc, no swirl, no friction of the blades, no influence between the propellers.

FIGURE OF MERIT = ideal power / real power of the propeller. Together with the losses of motor and electronics about half of the battery power remains for the air in a good machine, less in a small one.

NEAR THE GROUND the air cannot flow away freely, and less power is needed. A drone feels this as a cushion.`,
  );
  await H.fig(s, A + 'B1_part2_G17_tube.png', 'A tube of air through a propeller: at rest far above, speed v and area A at the propeller, speed 2v and half the area far below');
  H.formula(s, 'B1_part2_eq_mom', null, 5.7, 5.1, 7.03, 1.35, { fs: 16 });
  src(s, `${D.cite('mahony2012')}.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G17',
    'Text left',
    'Real machines, Mars, and the best battery',
    [
      'The ideal power is a limit. Real machines need more: friction of the blades, motors, electronics, and the computer.',
      'On Mars the air has about 1% of our density. Gravity is weaker, but a helicopter still needs about twice the ideal power that it needs on Earth, and very fast blades.',
      'The best battery weighs **twice the rest** of the drone. This does not depend on propellers or losses.',
    ],
    `NUMBERS
SMALL DRONE: DJI Mini 5 Pro: 19.52 Wh in 36 minutes: 33 W for 0.25 kg. (Data sheet. The area of its propellers is not given there, so we cannot calculate the ideal value.)

THE COLUMN "REAL" mixes conditions: our example is an assumption, DJI gives the flight time for flying at 6 m/s (which needs less than hovering), NASA the average of whole flights.

INGENUITY: 1.8 kg, two rotors on one axis, each 1.2 m in diameter with two blades, gravity 3.71 m/s^2. For one disc of 1.13 m^2 and a density between 0.015 and 0.02 kg/m^3 the ideal power is 94 to 81 W. On Earth it would be 45 W. NASA gives about 350 W on average in flight. The blades turn about 2,400 times per minute. Their tips move at 150 m/s, more than half the speed of sound there. The difference to the ideal value has several causes: friction of the blades, two rotors that disturb each other, motors and electronics, wind and manoeuvres.

BEST BATTERY: energy ~ b, power ~ (m + b)^1.5, so time ~ b (m + b)^(-1.5). Derivative: (m + b)^(-1.5) - 1.5 b (m + b)^(-2.5) = 0, so m + b = 1.5 b, b = 2 m.
The curve is flat near the top: with b = m you already have 92 percent of the best time.

If heavier batteries also need heavier motors and arms, the best value is smaller.`,
  );
  D.table(
    s,
    [
      ['', 'Mass', 'Ideal', 'Real'],
      ['Our example, propellers of 25 cm', '1 kg', '44 W', '88 W if half is lost'],
      ['DJI Mini 5 Pro', '0.25 kg', 'not known', '33 W (6 m/s)'],
      ['Ingenuity, on Mars', '1.8 kg', '81 to 94 W', '350 W (mean)'],
      ['The same rotor on Earth', '1.8 kg', '45 W', '–'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.83, 1.0, 1.3, 1.9], fs: 16.5, rowH: [0.48, 0.65, 0.6, 0.6, 0.6] },
  );
  H.formula(s, 'B1_part2_eq_batt', ['t: flight time, b: battery,', 'm: all the rest'], 5.7, 4.65, 7.03, 1.6, { fs: 20, split: 4.4, size: 16 });
  src(s, `Real values: ${cites('dji_mini5', 'nasa_ingenuity')}. Ideal: calculated.`, 5.7, 6.55, 6.4);

  // equation: glau. PowerPoint chart from B1_part2_chart_data.py, key "forward"
  s = D.deep(
    'B1.G17',
    'Text left',
    'Flying forwards needs less than hovering',
    [
      'A drone that moves meets more fresh air in each second. So it must push each kilogram of air less, and the power falls.',
      'At high speed the drag of the body wins, and the power rises again.',
      'In our example the least power is at **8.3 m/s**: best for a long time in the air.',
      'The least energy for each metre is at **13.3 m/s**: best for a long way.',
    ],
    `POWER IN FORWARD FLIGHT
GLAUERT'S FORMULA: the mass flow is ρ A times the size of the total speed at the disc, not only v. v_i is on both sides, so one iterates. θ is the tilt. The propellers must carry the weight and pull against the drag D = 1/2 ρ (drag area) V^2: F = sqrt((m g)^2 + D^2), tan θ = D / (m g).

THE EXAMPLE: 1.2 kg, four propellers of 25.4 cm, drag area of the body 0.02 m^2, friction power of the blades P_blades = 25 W x (1 + 4.65 (V / U)^2). The form and the number 4.65 are an assumption, too. U = 60 m/s is the speed of the blade tips. Hover 82 W. At 8.3 m/s 66 W. At 13.3 m/s 6.1 J for each metre. Both curves are flat there: 1 m/s more or less changes almost nothing. These numbers are assumptions for a machine of this size, not data of a product.

HOW TO FIND THE BEST RANGE in the chart: draw a line from zero that touches the curve.

WIND: against the wind the best speed for the way is higher. With a headwind of 5 m/s one should fly faster through the air than without.

COST OF TRANSPORT at the best speed: 6.1 / (1.2 x 9.81) = 0.52 for the air power alone. With the losses of the motors about 1.0. This is of the same size as the 1.36 of the DJI drone on the slide "What does one metre cost?".`,
  );
  lines(s, K.forward.V, [['power', K.forward.P, 'a']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Power for the air in watts, drone of 1.2 kg', xt: 'Speed through the air (m/s)', xu: 5, xf: '0', x1: 20, lo: 0, hi: 200, unit: 50, alt: 'Line chart: power falls from 82 W when hovering to 66 W at 8.3 m/s and then rises steeply',
  });
  H.formula(s, 'B1_part2_eq_glau', null, 5.7, 5.45, 7.03, 1.0, { fs: 16 });
  src(s, `Calculated for an example. Model: ${D.cite('mahony2012')}.`, 5.7, 6.55, 6.4);

  // ──────────────── G18
  s = D.deep(
    'B1.G18',
    'Text left',
    'The equation of motion in water',
    [
      'This item gives you the forces on boats, submarines and gliders, and the numbers that decide whether they stay upright.',
      'The form is the same as for an arm in A2.G11: inertia, Coriolis terms, drag, and weight.',
      'Two things are new. **Added mass:** a body that speeds up must also speed up the water around it. **Restoring forces:** weight and buoyancy together.',
      'All speeds ν are written in the frame of the body. η is position and orientation.',
    ],
    `FOSSEN'S FORM
This is the standard form for ships and underwater vehicles (Fossen, 2021). ν has six numbers: three speeds and three turning rates.

ADDED MASS of a sphere: half the mass of the pushed water. Our robot of 12 litres as a sphere: 6 kg more, so it feels like 18 kg when it speeds up. For a flat plate that moves broadside it can be many times its own mass. In the air the same effect is 800 times smaller and is left out.

M_A is not the same in every direction. A long body has little added mass forwards and much to the side. This makes a torpedo want to turn across its way: it needs fins.

THE CURRENT: in a river that flows evenly, everywhere and at all times with the same velocity, write ν relative to the water. Then drag and added mass are right, too. Waves and eddies need more terms.

THE SIGN: drag stands on the left side with a plus. As a force on the body it is -D(ν) ν: against the motion.

DRAG D(ν): partly linear, mostly with the square of the speed. The next slide has numbers.

THRUSTERS: τ = B f, with one column for each propeller, as in B1.G14. With the four corner propellers and two vertical ones B has rank 5: pitch is missing.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.5);
  D.eq(s, 'B1_part2_eq_foss', 5.8, 1.35, { fs: 17, w: 6.83, h: 1.5 });
  rows(
    s,
    [
      ['M_A', 'added mass: a sphere carries half of its water with it', X.A],
      ['C(ν) ν', 'Coriolis and centripetal terms, from both masses', X.INK],
      ['D(ν) ν', 'drag of the water', X.T],
      ['g(η)', 'weight minus buoyancy, and the righting moment', X.S],
      ['τ', 'propellers and rudders', X.INK],
    ],
    5.7, 3.05, 7.03, 0.58, 0.1, 1.5, { f1: 17, f2: 16.5 },
  );
  src(s, `${D.cite('fossen2021')}.`, 5.7, 6.55, 6);

  s = D.deep(
    'B1.G18',
    'Text left',
    'Drag: slow is cheap',
    [
      'The drag grows with the **square** of the speed. The power grows with the third power, the energy for each metre with the square.',
      'So half the speed needs a quarter of the energy for the same way. This is why gliders are slow.',
      'It has a limit: the electronics need power all the time. The slower the robot, the longer it needs them.',
      'The formula holds for fast flow. For tiny robots see B1.G21.',
    ],
    `NUMBERS
A robot with a cross-section of 0.05 m^2 (25 cm in diameter) and the drag coefficient 0.8 (an open frame with cables; a smooth torpedo has about 0.1 to 0.2).

THE BEST SPEED with a constant power P_0 for the electronics: energy for each metre = P_0 / v + k v^2 with k = 1/2 ρ C A = 20. The derivative is zero at v^3 = P_0 / (2 k). With 20 W: v = 0.79 m/s. With 2 W: 0.37 m/s. The propeller losses are left out here.

COMPARE: Slocum Sentinel: 0.39 m/s on average (data sheet).

ADDED MASS does not appear at constant speed. It matters when the robot starts, stops and holds its place in waves.

FOR THE CONTROLLER: because of this drag a boat is not linear. At double speed the same change of the propeller has another effect on the speed.`,
  );
  H.formula(s, 'B1_part2_eq_drag', ['F: against the motion', 'A: cross-section', 'C: shape, V: volume'], 5.7, 1.35, 7.03, 1.35, { fs: 16.5, split: 4.85, size: 14 });
  D.table(
    s,
    [
      ['Speed', 'Drag', 'Power', 'Energy for 1 km'],
      ['0.25 m/s', '1.25 N', '0.3 W', '1.25 kJ'],
      ['0.5 m/s', '5 N', '2.5 W', '5 kJ'],
      ['1.0 m/s', '20 N', '20 W', '20 kJ'],
      ['2.0 m/s', '80 N', '160 W', '80 kJ'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.6, 1.6, 1.6, 2.23], fs: 18, rowH: [0.5, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(s, 'Example: cross-section 0.05 m², C = 0.8, without the losses of the propellers.', { x: 5.7, y: 5.95, w: 7.03, h: 0.45, fontSize: 16, color: X.G });
  src(s, 'Calculated.', 5.7, 6.55, 6);

  // picture: B1_part2_pictures_water_space.py, part "ship"
  s = D.deep(
    'B1.G18',
    'Text left',
    'When does a boat stay upright?',
    [
      'Under water the rule is simple: B, the middle of the volume, must be above G, the centre of mass.',
      'A **boat** may have G above B. When it tilts, the pushed water moves to the lower side, and B moves with it.',
      'Small tilts: the buoyancy passes through a fixed point M, the **metacentre**. The boat is stable if M is above G.',
      'BM grows with the **square of the width** W. Half as wide: BM four times smaller. D is the depth under water.',
    ],
    `RIGHTING MOMENT
UNDER WATER: τ = -m g d sin(φ) with d = distance from G up to B. 12 kg, 6 cm: 3.5 N m at 30 degrees, against the tilt.

ON THE SURFACE: BM = I / V, the second moment of the water line area divided by the pushed volume. For a box of width W and draught D: BM = W^2 / (12 D). K is the keel, KB = D / 2.

THE SIGN: the tilt φ and the moment τ are counted in the same direction. If M is above G, GM is positive and τ is negative: it acts against the tilt. If M is below G, GM is negative and τ makes the tilt larger: the boat does not stay upright.
HOW FAR does it go then? The formula does not say it. A boat with a slightly negative GM can come to rest at an angle, or turn over completely. For this one needs the righting arm at large angles.

THE EXAMPLE in the picture: W = 0.30 m, D = 0.10 m, G at the water line (KG = 0.10 m): KB = 0.05, BM = 0.075, GM = 0.025 m: stable. With half the width BM = 0.019 m, GM = 0.05 + 0.019 - 0.10 = -0.031 m: it does not stay upright.

HIGHEST CENTRE OF MASS: 0.125 m above the keel. So a mast with a camera on a small robot boat needs a check.

TWO HULLS (catamaran): much water line area far from the middle, so a very large BM. This is why many robot boats have two hulls.

The formula holds for small angles, up to about 10 degrees. For larger ones one calculates the curve of the righting arm.`,
  );
  await H.fig(s, A + 'B1_part2_G18_ship.png', 'A box-shaped boat upright and tilted by 12 degrees. The centre of buoyancy B moves to the lower side, the vertical line through B meets the axis of the boat in the metacentre M above G');
  H.formula(s, 'B1_part2_eq_meta', null, 5.7, 5.05, 7.03, 1.4, { fs: 17 });
  src(s, `Method: ${D.cite('fossen2021')}. Picture: calculated.`, 5.7, 6.55, 6);

  // picture: B1_part2_pictures_water_space.py, part "glide"
  s = D.deep(
    'B1.G18',
    'Text left',
    'The angle of a glider',
    [
      'At constant speed three forces cancel out: weight minus buoyancy, lift, and drag.',
      'So the angle γ of the way depends only on the ratio of drag and lift. A better wing glides flatter.',
      'The speed depends on the pump: more difference between weight and buoyancy, more speed.',
      'With γ = 26° the glider needs lift = 2 × drag. For 1,000 m down and up it moves 4 km forwards.',
    ],
    `GLIDING
tan(26 degrees) = 0.49, lift / drag = 2.05. A sailplane reaches 40 to 60. An underwater glider does not need more: the flatter the way, the longer it takes to go down and up, and the fewer profiles of temperature and salt it measures.

ONE DIVE to 1,000 m and back with 0.35 m/s forwards: it sinks with 0.17 m/s, 3.3 hours, 4.1 km.

THE PUMP: the Slocum Sentinel changes its volume by up to 1.7 litres to each side. S is the area of the wings, C_L the lift coefficient, V the volume.

ENERGY: the pump works against the pressure of the water: at 1,000 m 100 bar x 1 litre = 10 kJ, once for each dive. 25 kWh are 90 MJ. For the pump alone this is enough for thousands of dives. The electronics need energy, too.

UP is the mirror image: buoyancy is larger than weight, and the wing works on its other side.

Webb and others (2001) describe the Slocum, Rudnick and others (2004) the use of gliders in ocean research.`,
  );
  await H.fig(s, A + 'B1_part2_G18_glide.png', 'Forces on an underwater glider: weight minus buoyancy down, lift at right angles to its way, drag against its way. The way goes down at 26 degrees');
  H.formula(s, 'B1_part2_eq_glide', null, 5.7, 5.05, 7.03, 1.4, { fs: 18 });
  src(s, `${cites('webb2001', 'rudnick2004', 'slocum_sentinel')}.`, 5.7, 6.55, 6.4);

  // ──────────────── G19
  s = D.deep(
    'B1.G19',
    'Text left',
    'A wheel that turns the body',
    [
      'This item gives you the two effects that make robots in space different: every inner movement moves the base, and the order of the movements matters.',
      'Without a torque from outside the **angular momentum** stays the same. If it is zero, wheel and body turn in opposite directions.',
      'The body turns by the ratio of the moments of inertia. A light wheel must turn very often.',
      'Three wheels on three axes turn the body in every direction.',
    ],
    `REACTION WHEELS
Ω is the speed of the wheel relative to the body. The body is a cube of 10 kg with 30 cm edges: 10 x 0.3^2 / 6 = 0.15 kg m^2. The wheel: 0.2 kg, radius 4 cm, a solid disc: 0.5 x 0.2 x 0.04^2 = 0.00016 kg m^2. Relative to the body: (0.15 + 0.00016) / 0.00016 = 938.5 turns.

3,000 turns per minute: the body makes 3.2 turns per minute = 19 degrees per second. 90 degrees in 4.7 s, without the time for speeding up and braking.

SATURATION: a small but steady torque from outside (sunlight, a rest of air, the changing pull of the Earth) makes the wheel faster and faster. At its limit it must be braked while gas jets or magnetic coils hold the body: "momentum dumping".

FOUR WHEELS are often used: any one may fail.

ON THE GROUND: the cubes on the slide "Robots made of robots" use a wheel that is braked suddenly. The same effect turns a falling cat: it moves its front and rear half in the right order.`,
  );
  H.formula(s, 'B1_part2_eq_wheel', null, 5.7, 1.35, 7.03, 1.45, { fs: 18 });
  D.table(
    s,
    [
      ['Example', 'Value'],
      ['Body: cube, 10 kg, 30 cm', '0.15 kg m²'],
      ['Wheel: 0.2 kg, radius 4 cm', '0.00016 kg m²'],
      ['Turns of the wheel for one turn of the body', 'about 940'],
      ['Wheel at 3,000 turns per minute', 'body: 19° per second'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [4.5, 2.53], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  src(s, 'Calculated.', 5.7, 6.55, 6);

  // animation: B1_part2_pictures_water_space.py, part "arm"
  s = D.deep(
    'B1.G19',
    'Text left',
    'An arm that turns its own base',
    [
      'When the arm moves, the satellite moves. The common centre of mass stays where it is.',
      'The speed of the hand therefore depends on all masses. The Jacobian of A2.G9 becomes the **generalised Jacobian** J*.',
      'The angle of the base depends on the **way** of the arm, not only on its end. After one closed loop of the joints the base is turned by 12°.',
      'So a robot can turn itself by moving its arm in loops, without gas and without a wheel.',
    ],
    `FREE-FLOATING SPACE ROBOTS
THE EXAMPLE: base 20 kg, a cube with 50 cm edges, two links of 60 and 50 cm with 4 and 3 kg, in a plane. Everything is at rest at the beginning. The joint angles go once around a rectangle. The base swings by up to 58 degrees and ends at -12 degrees.

THE REASON: "angular momentum = 0" cannot be integrated to an equation between the angles. It is a nonholonomic condition, like the wheel that does not slide (B1.G2). A parking car uses the same effect: a closed loop of steering and driving moves it sideways.

J* = J_m - J_b H_b^-1 H_m: J_m is the Jacobian of an arm on a fixed base, H_b the inertia of the whole system, H_m the coupling between arm and base (Umetani and Yoshida, 1989). J* can lose rank at places where the arm on a fixed base has no problem: dynamic singularities.

FREE-FLYING robots hold the base with jets while the arm works. This costs gas (Dubowsky and Papadopoulos, 1993).

Astrobee holds on to a rail with its small arm while it works: then the station is its base.`,
  );
  await H.fig(s, G + 'B1_part2_G19_arm.gif', 'Animation: a satellite with an arm of two links. The arm moves its two joints once around a loop, the base swings and ends turned by 12 degrees');
  H.formula(s, 'B1_part2_eq_gjac', null, 5.7, 5.1, 7.03, 1.35, { fs: 15.5 });
  src(s, `${cites('umetani1989', 'dubowsky1993')}. Animation: calculated.`, 5.7, 6.55, 6.4);

  // ──────────────── G20
  // picture: B1_part2_pictures_arms_small.py, part "ellipse"
  s = D.deep(
    'B1.G20',
    'Text left',
    'The error of the hand is an ellipse',
    [
      'This item gives you the error of the hand for every posture, and the chance that a grasp succeeds.',
      'P is the covariance of the base: position and direction. J says how the hand moves when the base is a little wrong.',
      'The error of the angle acts only **across** the arm. So the cloud of the hand is an ellipse: 2 cm along the arm, 3.4 cm across.',
      'Approach the handle so that the short axis points along the direction in which the gripper is tight.',
    ],
    `PROPAGATION OF THE COVARIANCE
φ is the direction from the base to the hand in the room, l the distance. For φ = 0: P_hand = diag(σ_x^2, σ_y^2 + l^2 σ_θ^2): 2.0 cm and sqrt(2.0^2 + 2.79^2) = 3.43 cm.

The picture has 500 random attempts. The inner ellipse is one standard deviation, the outer two. In two dimensions only 39 percent of the points lie inside the first and 86 percent inside the second.

A LONGER ARM: at 1.2 m the part from the angle is 4.2 cm. Working close to the body is more exact, for robots as for people.

IF THE NAVIGATION gives a full covariance (B1.G4), with terms outside the diagonal, use it: the ellipse then tilts.

THE ERRORS OF THE ARM ITSELF (joint zero positions, bending) come on top: a second term J_q P_q J_q^T.`,
  );
  await H.fig(s, A + 'B1_part2_G20_ellipse.png', '500 random attempts: the points of the base form a circle of 2 cm, the points of the hand 80 cm in front an ellipse of 2 cm along and 3.4 cm across the arm');
  H.formula(s, 'B1_part2_eq_cov', null, 5.7, 5.1, 7.03, 1.35, { fs: 18 });
  src(s, 'Simulated: 2 cm, 2 cm, 2°, distance 80 cm.', 5.7, 6.55, 6);

  // equation: perf. PowerPoint chart from B1_part2_chart_data.py, key "hit"
  s = D.deep(
    'B1.G20',
    'Text left',
    'How often does the grasp succeed?',
    [
      'The gripper allows an error of ±a to the side. For a normal distribution with the standard deviation σ the chance of a hit is the error function.',
      'With a = 1.5 cm: 34% for the error of the navigation, 62% if both errors are halved, 99.7% after a look with 0.5 cm.',
      'A wider gripper helps in the same way: only the ratio a / σ counts.',
      'For 99.7% you need a = 3σ.',
    ],
    `THE CHANCE OF A HIT
Three cases, a = 1.5 cm, distance 80 cm:
Base with 2 cm and 2 degrees: σ = 3.43 cm, 33.8 percent.
Base with 1 cm and 1 degree: σ = 1.72 cm, 61.8 percent.
Measured with the camera on the hand, 0.5 cm: 99.7 percent.

ASSUMED: the errors scatter around the right place. A fixed offset, for example from a wrong wheel, comes on top.

SEVERAL DIRECTIONS: if the depth and the height must also fit, multiply the chances (for independent errors).

HOW MUCH IS A SECOND LOOK WORTH? In the chain of twelve steps a grasp with 62 percent spoils everything. With 99.7 percent it is one of the good steps.

REAL ERRORS have more large values than the normal distribution: a wrong map, a person in front of the laser. Then the calculated 99.7 percent are too good. Measure the success rate itself, with enough attempts: 20 out of 20 only shows that the rate is above 86 percent (one-sided, with 95 percent confidence: 0.05^(1/20) = 0.86).

D2.9 and C2.G19 have more on tests.`,
  );
  bar(s, ['Base: 2 cm, 2°', 'Base: 1 cm, 1°', 'Camera on the hand: 0.5 cm'], K.hit.map((q) => q[1]), [HX.s], 5.7, 1.35, 7.03, 3.75, {
    title: 'Attempts within ±1.5 cm to the side, in percent',
    fmt: '0.#',
    hi: 118,
    alt: 'Bar chart: 33.8 percent with 2 cm and 2 degrees, 61.8 percent with 1 cm and 1 degree, 99.7 percent with 0.5 cm',
  });
  H.formula(s, 'B1_part2_eq_perf', ['a: allowed error to the side', 'σ: standard deviation'], 5.7, 5.25, 7.03, 1.2, { fs: 19, split: 4.0, size: 16 });
  src(s, 'Calculated, normal distribution, distance 80 cm.', 5.7, 6.55, 6);

  // ──────────────── G21
  // picture: B1_part2_pictures_arms_small.py, part "pieces"
  s = D.deep(
    'B1.G21',
    'Text left',
    'Constant curvature: where is the tip?',
    [
      'This item gives you the geometry of soft arms, the reason why snakes move, and the number that rules swimming.',
      'One piece with the length ℓ and the curvature κ is an arc. The matrix T gives position and direction of its tip.',
      'An arm of several pieces: **multiply the matrices**, as with the links in A2.G3.',
      'Careful in a program: for κ → 0 the formula divides by zero. Use the series: the tip is at (κℓ²/2, ℓ).',
    ],
    `PIECEWISE CONSTANT CURVATURE
FRAME: the arm starts upwards along y, positive curvature bends it to the right (towards x), as in the animation.

EXAMPLE: κ = 5 per metre, l = 0.4 m: κ l = 2 rad = 115 degrees. x = (1 - cos 2) / 5 = 28 cm, y = sin 2 / 5 = 18 cm.

IN THREE DIMENSIONS each piece has a second number: the plane in which it bends. And a third one if it can become longer. Webster and Jones (2010) collect the formulas, also from pressures or cable lengths to κ.

THE SINGULARITY AT κ = 0 is only in this description. In three dimensions the plane of the bending is not defined for a straight arm. Other parameters (the two components of the curvature) avoid it.

WHEN IT FAILS: gravity and contact bend the arm unevenly. Then one uses more pieces, a rod model (Cosserat), or a model learned from measurements.`,
  );
  await H.fig(s, A + 'B1_part2_G21_pieces.png', 'Left: one soft piece of 0.40 m with a curvature of 5 per metre. Right: three pieces with curvatures 3, −4 and 6 per metre form an S');
  D.card(s, 5.7, 4.95, 7.03, 1.5);
  D.eq(s, 'B1_part2_eq_pcc', 5.85, 4.95, { fs: 15.5, w: 6.73, h: 1.5 });
  src(s, `${D.cite('webster2010')}.`, 5.7, 6.55, 6);

  // picture: B1_part2_pictures_arms_small.py, part "segment"
  s = D.deep(
    'B1.G21',
    'Text left',
    'Why a snake needs unequal friction',
    [
      'Split the speed of each piece into a part along the body (t) and a part across (n). The ground resists with c_t and c_n.',
      'The snake is slow, so the sum of all forces and of all torques is zero. This gives the speed of the whole body at every moment.',
      'If c_n = c_t, the first sum contains only the speed of the centre of mass. So the centre **cannot move**, whatever the body does.',
      'With c_n = 10 c_t our wave moves the snake by 2.3 body lengths in 9 s.',
    ],
    `A MODEL WITH RESISTANCE PROPORTIONAL TO SPEED
This is the model of the animation: 24 pieces, a given wave of the angles, three unknowns at every moment (two speeds and one turning rate), three equations.

THE PROOF for equal friction is the last formula: the integral of v over the body is the body length times the speed of its centre. It must be zero at all times.

DRY FRICTION is different: its size does not depend on the speed. With equal dry friction in all directions a snake can move a little, because the direction of the force does not depend linearly on the speed. Hu and others (2009) used this kind of friction and measured on real snakes: forwards least, backwards more, to the side most. They also saw that snakes lift the curves of the body to put more weight on the good places.

WHEELS under the belly make c_n very large and c_t very small. Then "no sliding to the side" becomes a condition as in B1.G1.

In water the same form holds for a thin thread at small Reynolds numbers, with c_n of about 2 c_t.`,
  );
  await H.fig(s, A + 'B1_part2_G21_segment.png', 'One piece of a snake robot from above with the directions along and across the body, its speed and the friction against it');
  H.formula(s, 'B1_part2_eq_fric', null, 5.7, 4.65, 7.03, 0.9, { fs: 14.5 });
  H.formula(s, 'B1_part2_eq_iso', null, 5.7, 5.65, 7.03, 0.85, { fs: 14.5 });
  src(s, `${cites('hu2009', 'hirose2004')}.`, 5.7, 6.6, 6);

  s = D.deep(
    'B1.G21',
    'Text left',
    'The Reynolds number: swimming without gliding',
    [
      'Re compares two forces of the water: inertia and viscosity. v is the speed, ℓ the size, ν the viscosity of water: 10⁻⁶ m²/s.',
      'A large Re: the swimmer glides on after a stroke. A very small Re: it stops at once, as if in honey.',
      'Then only the shape of the stroke counts, not its speed. A stroke that is the same forwards and backwards leads nowhere: the **scallop theorem**.',
      'So tiny swimmers turn a screw or send waves along a thread.',
    ],
    `LIFE AT LOW REYNOLDS NUMBER
The famous lecture by Purcell (1977). At Re << 1 the inertia drops out of the equations of the flow. They become linear and without time. Play a stroke backwards, and every movement is undone. A scallop that opens slowly and closes fast only moves to and fro.

THREE WAYS OUT: a screw (it never comes back), a wave along a flexible body, two hinges that move in a cycle (Purcell's swimmer).

THE TABLE: person 1 m/s, 1.7 m. Small fish 0.1 m/s, 3 cm. Magnetic screw 1 mm/s, 0.3 mm. Bacterium 30 µm/s, 2 µm. Orders of magnitude.

A MICROROBOT in the body is mostly a screw with a magnet, turned by a field from outside (Nelson and others, 2010). The controller is a loop around the body: camera or ultrasound measures the position, coils set the field.

IN THE AIR the same number decides how good a wing is: small wings at low Re glide badly. This is one reason why small drones use so much power.`,
  );
  H.formula(s, 'B1_part2_eq_reyn', ['inertia of the water', 'divided by its viscosity'], 5.7, 1.35, 7.03, 1.4, { fs: 25, split: 3.2, size: 17 });
  D.table(
    s,
    [
      ['Swimmer', 'Size', 'Re'],
      ['Person', '1.7 m', 'about 2,000,000'],
      ['Small fish', '3 cm', 'about 3,000'],
      ['Magnetic screw', '0.3 mm', 'about 0.3'],
      ['Bacterium', '2 thousandths of a mm', 'about 0.0001'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.4, 2.5, 2.13], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  src(s, `${cites('purcell1977', 'nelson2010')}. Table: calculated, orders of magnitude.`, 5.7, 6.55, 6.4);

  await D.save(path.join(__dirname, '../decks/B1_2_Legs_Wings_and_Fins.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
