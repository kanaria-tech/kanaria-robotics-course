// A4, part 1: "Where is the muscle?"
//   node A4/A4_part1_deck.js      builds decks/A4_1_Where_Is_the_Muscle.pptx
// Numbers: A4_part1_numbers.py. Charts: A4_part1_chart_data.json, A4_part1_numbers.json. Pictures: see the "made by" comments and README.md.
const fs = require('fs'),
  path = require('path');
const NAME = 'Where is the muscle?';
const H = require('../lib/head.js')('A4', NAME, 1, 'A4_part1_title_picture.jpg');
const { D, pres, X, A, G, S, opener, cites, src, lines, big, box, HX } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'A4_part1_chart_data.json'), 'utf8'));
const Q = JSON.parse(fs.readFileSync(path.join(__dirname, 'A4_part1_numbers.json'), 'utf8'));
const AMBER = 'B9770E';
const hot = (I) => J.heat.t.map((t) => +(25 + I * I * 1.2 * 5.2 * (1 - Math.exp(-t / 26))).toFixed(1)),
  push = (g) => J.gv.map((v) => +(8 * g * (1 - (v * g) / 48)).toFixed(1)); // values outside the axis are clipped by PowerPoint
const bars = (s, title, labels, values, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, [{ name: title, labels, values }], {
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
    valAxisMaxVal: o.hi || Math.max(...values) * 1.16,
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || 'General',
    dataLabelFontSize: 16,
    dataLabelFontBold: true,
    showLegend: false,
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
  const k = o.split || 3.0;
  D.eq(s, 'A4_part1_eq_' + eq, 5.8, y, { fs: o.eq || 24, w: k - 0.1, h });
  D.txt(s, text, { x: 5.7 + k + 0.1, y, w: 7.03 - k - 0.3, h, fontSize: o.fs || 15.5, valign: 'middle', paraSpaceAfter: 4 });
};
const key = (s, text, y, h, fs = 18) => {
  D.card(s, 5.7, y, 7.03, h);
  D.txt(s, text, { x: 5.95, y, w: 6.55, h, fontSize: fs, valign: 'middle' });
};

// a number and its unit stay on one line
const nb = (t) =>
  typeof t === 'string'
    ? t.replace(/(\d) (?=(?:A|V|W|Nm|N|m|mm|kg|g|s|ms|Ω|µF|µs|mH|°C|m\/s|rad\/s|kg m²|J|%)(?![\w]))/g, '$1\u00a0')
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
      'Introduction to Robotics, lecture A4, part 1',
      'Motors, drivers, gears, and how to choose them',
      'Adana Alparslan Türkeş Science and Technology University',
    ],
    `WELCOME (3 min)
The picture shows the muscle of a robot, pulled apart. From left to right: a cup with magnets that turns, a ring of coils that stands still, a small gear wheel on the shaft, a ring gear with three planet wheels, and the disc that finally moves the arm or the wheel. The parts were drawn for this course.

Ask: "Which of these parts makes the force?" Usually someone says the gear. It is the coils and the magnets. The gear trades speed for force.

HOW A4 IS DIVIDED
Part 1, this deck: from the battery to the wheel. Motors, the electronics that switch them, gears, and one complete calculation (A4.1 to A4.4).
Part 2: joints that are soft on purpose, muscles of air and oil, hands, and mechanisms that need no motor (A4.5 to A4.8).

TWO LAYERS
The main slides need only school maths. No reader has to have held a motor before. The violet buttons lead to "Go deeper" at the end: motor equations, heat, field-oriented control, gear theory, load cycles. In class, use them only when somebody asks.

Every topic is its own PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for today',
    null,
    `QUESTIONS (2 min)
Total: about 190 minutes. Opening 15, A4.1 45, A4.2 30, A4.3 40, A4.4 35, exercise and take-home sentences 15, the two quiz slides 10. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the opening, A4.1 and A4.2 (90 minutes), then A4.3, A4.4, the exercise and the quiz (100 minutes).

SHORT VERSION (about 80 minutes): the start, the door and the chain; in A4.1 the brushed motor cut open, the line, heat and the table; in A4.2 the four switches and the pulses; in A4.3 the lever, the gear motor and backlash; A4.4 complete.

LINK TO A2: there we gave the arm "a torque of up to 12 Nm" and did not ask where it comes from. Today we ask.

THE EXERCISE of this week: choose the gear of a delivery robot. With a small ratio the motor becomes too hot, with a large one the robot crawls.`,
  );
  H.roadmap(s, [
    ['A4.1', 'What makes the force?', 'Magnets, coils and current. Four kinds of motor. Why heat sets the limit', '45 min', X.A],
    ['A4.2', 'What does the driver do?', 'It switches a strong current with a weak signal, thousands of times per second', '30 min', X.T],
    ['A4.3', 'Why does almost every robot need gears?', 'A lever that turns. Three kinds of gear cut open, play, heavy rotors', '40 min', X.S],
    ['A4.4', 'Which motor and which gear do I need?', 'One robot on a ramp, calculated from the wheel to the battery', '35 min', X.G],
  ]);
  D.txt(s, '**This week in simulation:** choose the gear for a delivery robot that has to climb a ramp.', { x: 0.6, y: 5.8, w: 12.1, h: 0.5, fontSize: 17 });

  D.courseMap(
    'A4',
    `COURSE MAP (1 min)
A4 gives the robot its muscles. The motors return in mobile robots (B1), arms (B2) and walking robots. A5 puts them into a frame and connects the battery. A6 explains why control loops tremble. In simulation (C2) and robot learning (D2) the numbers of today, torque limits and rotor inertia, decide if a policy also works on the real robot.

Units, slopes and square roots are taught slowly in A0. This deck repeats what it needs.`,
  );

  // animation made by A4/A4_part1_more_figures.py, part "door"
  s = D.slide(
    'Text left',
    'Force and torque: open a door',
    [
      'A **force** is a push or a pull. It is measured in newtons (N). A bar of chocolate, 100 g, pulls your hand down with 1 N.',
      'A **torque** is the turning effect of a force. It counts how hard you push and how far from the axis: force times distance, in newton metres (Nm).',
      'Push a door at the handle and it is easy. Push near the hinge, and the same torque needs four times the force.',
    ],
    `FORCE AND TORQUE (4 min)
DEMONSTRATION with the door of the lecture room: one student pushes at the handle with one finger. Then the finger goes close to the hinge. Everybody sees the difference.

Read the numbers: 10 N at 0.8 m, 20 N at 0.4 m, 40 N at 0.2 m. The torque is 8 Nm each time.

100 g weigh 0.98 N on Earth, we say 1 N.

The distance is measured at a right angle to the force. If you push in the direction of the hinge, the door does not move, however hard you push. That is the "lever arm" from school. A2.8 used the same rule for the shoulder of the arm.

Ask: "Which torque do you need to hold a bottle of 1.5 kg with an arm stretched out to 0.7 m?" 1.5 x 9.81 x 0.7 = 10 Nm.`,
  );
  await H.fig(s, G + 'A4_part1_intro_torque_door.gif', 'Animation: a door seen from above is pushed at 0.8, 0.4 and 0.2 metres from the hinge with 10, 20 and 40 newtons; the torque is 8 newton metres each time', {
    key: 'Wheels and joints turn. So motors and gears are described by their **torque**, and we meet newton metres on almost every slide of today.',
  });

  // animation made by A4/A4_part1_more_figures.py, part "chain"
  s = D.slide(
    'Text top',
    'From the battery to the floor',
    ['Five parts move a robot. The energy goes in as electricity and comes out as movement. In every part, some of it becomes heat.'],
    `THE CHAIN (3 min)
Walk along the picture. The battery stores energy. The driver is a board with electronic switches; it decides how much current flows, and through which wire. The motor makes torque from the current. The gear makes the movement slower and the torque larger. The wheel pushes against the floor.

An arm has the same chain. Instead of the wheel there is the next link of the arm.

Ask: "Where in this chain does the program of the robot come in?" At the driver. The program sends a small number, the driver turns it into a strong current.

At the end of A4.4 we come back to this picture and write the watts at every arrow.`,
  );
  await D.fit(s, G + 'A4_part1_intro_chain.gif', 0.6, 2.1, 12.13, 3.74, 'Animation: battery, driver board, motor, gear pair and wheel in a row; dots show the current, the motor gear turns three times as fast as the output gear');
  D.txt(s, '**A4.1** is about the motor, **A4.2** about the driver, **A4.3** about the gear. In **A4.4** we choose all of them for one robot.', {
    x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 18,
  });

  // picture made by A4/A4_part1_pictures_chart_data_and_recording.py, part "png"
  s = D.slide(
    'Text left',
    'The robot of today has a hill to climb',
    [
      'A small delivery robot weighs 20 kg and carries 20 kg. It has to climb a ramp of 12 degrees with 1 metre per second.',
      'It has a battery of 24 volts and two equal motors, one for each rear wheel.',
      'All examples of this lecture belong to this robot and this motor. In the exercise it drives in the simulation, so you can check every number.',
    ],
    `THE RUNNING EXAMPLE (2 min)
Introduce the robot once, and well. The same motor, with the same numbers, stands in every chart, in the exercise and in the book.

The robot and its motor are invented. The numbers are typical for a small motor of this size: A4.G2 compares them with a real data sheet.

Ask for a guess, and write the guesses on the board: "Which of the two is harder for the motor, the hill or the speed?" We answer in A4.4.

12 degrees is a steep ramp. Ramps for wheelchairs are much flatter.`,
  );
  await H.fig(s, A + 'A4_part1_slide33_topic4_ramp.png', 'A loaded robot on a ramp of 12 degrees with its weight of 392 newtons and the force of 82 newtons along the ramp', {
    key: 'The question of today: **which motor and which gear** does this robot need? In A4.4 we can answer it.',
  });

  // ════════════════════════════════════════════════ A4.1
  D.section('A4.1 Motors', 'A4.1');

  // animation made by A4/A4_part1_title_picture_and_opener_animations.py, part "o1"
  s = opener(
    'A4.1',
    'What makes the force?',
    ['One effect from the physics lesson: a wire with a current is pushed when it lies in a magnetic field. A motor repeats this many times per turn.'],
    'About 45 minutes',
    `Transition slide (1 min).
The animation shows a brushless motor. The dark cup with the magnets slides over the ring of coils and turns. The two do not touch.

Ask: "Where does the current flow: in the part that turns or in the part that stands still?" In this motor in the part that stands still. We will see why that is an advantage.`,
  );
  await D.fit(s, G + 'A4_part1_slide04_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a rotor cup with magnets slides over a stator with coloured coils and turns');

  // picture made by A4/A4_part1_pictures_chart_data_and_recording.py, part "png"
  s = D.slide(
    'Text left',
    'A magnetic field pushes a wire with current',
    [
      '**Current** is the flow of electricity through a wire, in amperes (A). The **voltage** pushes it, in volts (V). The **resistance** of the wire holds it back, in ohms (Ω).',
      'Put the wire between two magnets and send a current through it. The wire is pushed to the side, at a right angle to the field and to the wire.',
      'Turn the current round, and the push turns round.',
    ],
    `THE BASIC EFFECT (3 min)
DEMONSTRATION without equipment, right hand: thumb = current, index finger = magnetic field, middle finger = force. All three at right angles. Let the whole class do it.

DEMONSTRATION with a strip of aluminium foil and a strong magnet, prepared by the teacher: connect the foil to a laboratory supply with its current limit at 2 A. The strip moves when the current is switched on. Do not connect foil to a battery: that is almost a short circuit.

THE THREE WORDS: water in a pipe. The pressure is the voltage, the amount of water per second is the current, and a narrow pipe is a large resistance. Current = voltage / resistance.

In the picture: the circle is the wire seen from its end, the dot means that the current comes towards you. Field to the right, current towards you, force up.

A strong motor needs strong magnets, much wire in the field, and much current.`,
  );
  await H.fig(s, A + 'A4_part1_slide05_topic1_fbi.png', 'A wire between two magnets, seen from its end; the force on it points upwards');
  formula(s, 'fbi', ['**B** strength of the magnetic field, **I** current, **l** length of the wire in the field', 'Twice the current gives twice the force.'], 4.75, 1.5, { eq: 26, split: 2.8 });

  // picture made by A4/A4_part1_more_figures.py, part "loop"
  s = D.slide(
    'Text left',
    'From a push to a turn',
    [
      'Bend the wire to a loop. On one side the current comes towards you, on the other side it goes away. One side is pushed up, the other one down. The loop turns.',
      'Field, wire and radius are fixed when the motor is built. They become one number in the data sheet, the **torque constant K**.',
      'Our motor has K = 0.05 Nm per ampere. With 4 A it gives 0.2 Nm, with 20 A it gives 1 Nm.',
    ],
    `TORQUE CONSTANT (3 min)
Torque = force x radius, twice, because the loop has two sides. All of this is hidden in K.

Make the numbers feel real: 0.2 Nm is a bar of chocolate (100 g) at the end of a stick of 20 cm. 1 Nm is the same bar on a stick of 1 m. Our ramp will need 4.1 Nm at each wheel. That is 1.7 kg on a stick of 25 cm.

So the motor alone is too weak, by a factor of about 20. We will need a gear.

EXACTLY: one single loop gives its full torque only when it lies along the field, and less at every other angle. T = K I is the average of a motor with several loops whose current changes at the right moment. The next slides show how.

This formula is the most important one of the lecture. In the rest of the course, "command a torque" means "command a current".`,
  );
  await H.fig(s, A + 'A4_part1_topic1_loop.png', 'A loop of wire between two magnets, seen from its end; one side is pushed up, the other down, so the loop turns');
  formula(s, 'tk', ['**T** torque, **K** torque constant, **I** current', 'While the robot drives, **the current is the only thing you can change**.'], 4.9, 1.45, { eq: 26, split: 2.8 });

  // animation made by A4/A4_part1_cut_open_animations.py, part "brushed"
  s = D.slide(
    'Text left',
    'Inside a brushed motor',
    [
      'The simplest motor has two magnets that stand still. Between them turns the **rotor**: an iron core with coils of copper wire on a shaft.',
      'The current must reach coils that turn. Two pieces of carbon, the **brushes**, press on a copper ring that is cut into pieces. This ring is called the commutator.',
      'Connect a battery and the motor runs. It is found in toys, electric toothbrushes and car windows.',
    ],
    `BRUSHED MOTOR, CUT OPEN (3 min)
Let the loop run twice. First name the parts that stand still (housing, magnets, brushes), then the parts that turn (coils, iron, copper ring, shaft).

If you have an old toy motor, open it and hand it round: two small metal tabs, bend them, and the cap comes off. All parts of the picture are there.

The iron in the middle is not decoration. It leads the magnetic field through the coils and makes the field much stronger.

The wheel motor of the TurtleBot3 Burger is of this type. In its manual the word is "cored": the coils sit on an iron core.`,
  );
  await H.fig(s, G + 'A4_part1_topic1_brushed_open.gif', 'Animation: a brushed motor cut open; magnets and brushes stand still, coils, iron core and copper ring turn with the shaft', {
    key: 'Weak points: **the brushes wear out**, they make sparks and dust, and the heat is made in the coils, deep inside.',
    src: `${cites('xl430_manual', 'hughes2019')}. Own drawing.`,
  });

  // animation made by A4/A4_part1_motor_animations.py, part "brush"
  s = D.slide(
    'Text left',
    'The brushes turn the current round',
    [
      'After a quarter turn the loop stands upright, and the two pushes no longer turn it. Beyond this point the same current would turn it back.',
      'At this moment the brush slides to the next piece of the copper ring, and the current in the loop **changes its direction**. So the push always goes the right way.',
      'One loop gives a jerky torque. With three loops it stays between 87% and 100% of the maximum.',
    ],
    `COMMUTATION (3 min)
Watch one single wire in the animation. On the right side it always has a dot (current towards us) and is pushed up. When it passes the top, it gets a cross and is pushed down on the left side.

The chart: one loop gives a torque that is sometimes zero. Three loops: the lowest value is 86.6 percent of the highest. Real motors have more loops.

LINK TO SOFTWARE: the copper ring is a mechanical if-statement. The brushless motor replaces it by a real one.

Ask: "What happens if you swap the two wires at the battery?" The motor turns the other way.`,
  );
  await H.fig(s, G + 'A4_part1_slide06_topic1_brush.gif', 'Animation: cross-section of a brushed motor with three loops, force arrows on the wires, and the torque during one turn', {
    key: '**Changing the direction of the current at the right angle** is called commutation. Every motor needs it. Only the way it is done is different.',
  });

  s = D.slide(
    'Text left',
    'A turning motor pushes back',
    [
      'Turn a motor by hand and it makes a voltage, like the dynamo of a bicycle. It does the same while the battery drives it. This voltage works against the battery and is called **back-EMF**.',
      '**Blocked:** no voltage pushes back. 24 V / 1.2 Ω = 20 A flow.',
      '**On the ramp:** the driver gives the motor 19.1 V. Of these, 15 V push back.',
      '**Running free:** almost 24 V push back. Hardly any current is left.',
      'So the load decides the current: a loaded motor slows down, and more current flows.',
    ],
    `BACK-EMF (5 min)
EMF stands for electromotive force, an old word for voltage.

Calculate with the class, with U = 24 V, R = 1.2 ohm, K = 0.05:
Blocked: 24 / 1.2 = 20 A.
Our robot on the ramp, with the gear that we will choose: the motor turns with 300 rad/s, back-EMF 15 V, wire 4.1 V (3.4 A x 1.2 ohm). Together 19.1 V. The driver gives only 19 of the 24 volts.
Running free: 480 rad/s x 0.05 = 24 V. Current almost zero.

DEMONSTRATION: connect two small toy motors with each other, without a battery. Turn one by hand, the other one turns too.

EVERYDAY: when a refrigerator starts, the light may flicker. At standstill a motor takes the greatest current.

IN ROBOTS: a blocked gripper, or a robot that pushes against a wall, takes the maximum current for as long as you let it.`,
  );
  s.addChart(
    pres.charts.BAR,
    [
      { name: 'for the current in the wire', labels: ['Blocked, 24 V', 'On the ramp, 19.1 V', 'Running free, 24 V'], values: [24, 4.1, 0] },
      { name: 'back-EMF of the turning motor', labels: ['Blocked, 24 V', 'On the ramp, 19.1 V', 'Running free, 24 V'], values: [0, 15, 24] },
    ],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 3.75,
      barDir: 'bar', barGrouping: 'stacked', chartColors: [HX.a, HX.s], barGapWidthPct: 45, ...D.chartFonts,
      catAxisLabelFontSize: 16, catAxisLabelColor: X.INK, valAxisLabelFontSize: 13, catAxisOrientation: 'maxMin',
      valAxisMinVal: 0, valAxisMaxVal: 24, valAxisMajorUnit: 4, valAxisLabelPos: 'high', showValue: false,
      showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK,
      showTitle: true, title: 'Where the voltage goes (volts)', titleFontSize: 15, titleColor: X.INK,
      altText: 'Stacked bars: blocked, 24 volts for the wire; on the ramp, 4.1 volts for the wire and 15 volts back-EMF; running free, 24 volts back-EMF',
      objectName: 'Voltage',
    },
  );
  formula(s, 'back', ['**U** voltage at the motor, **R** = 1.2 Ω, **ω** speed in radians per second (one turn is 6.28)', '**K** = 0.05 as in torque = K · current'], 5.25, 1.35, { eq: 22, split: 2.9, fs: 15 });

  // chart data: A4_part1_chart_data.json, key "ts"
  s = D.slide(
    'Text left',
    'One line describes the motor',
    [
      'The last two formulas together give a straight line. You find it in many data sheets.',
      '**Left end:** the motor is blocked. This is the **stall torque**, 1 Nm for our motor.',
      '**Right end:** the motor runs free, with about 4,600 turns per minute.',
      'More load moves you along the line to the left. Less voltage shifts the whole line down.',
    ],
    `TORQUE-SPEED LINE (4 min)
The two ends for our motor: 1.0 Nm at 20 A when blocked, 4,580 turns per minute without load.

Ask: "The motor drives a wheel, and I press my hand on the wheel. In which direction do we move on the line?" To the left: slower, more torque, more current.

Ask: "The battery is almost empty, 18 instead of 24 volts. What happens to the line?" It moves down, parallel. Both ends shrink to three quarters. In the exercise the students see that the robot mainly loses speed.

Power is torque times speed. It is zero at both ends and greatest in the middle: 120 W at 2,290 turns per minute. The curve is in A4.G1.

ATTENTION when you buy: an advertisement may show the torque of the left end and the speed of the right end, as if you could have both at the same time.

Real motors bend away from the straight line at high currents, because the iron is saturated.`,
  );
  lines(s, J.ts.rpm, [['Torque at 24 volts', J.ts.T, 'a']], 5.7, 1.3, 7.03, 4.1, {
    title: 'Torque (Nm) at 24 volts', xt: 'Speed (turns per minute)', xu: 1000, xf: '#,##0', x1: 4600, lo: 0, hi: 1, unit: 0.25, fmt: '0.00',
    alt: 'Straight line from 1.0 newton metre at standstill to zero at about 4600 turns per minute',
  });
  key(s, 'You cannot use the left end for long: **the motor would burn.** The next two slides show how fast.', 5.55, 1.0);
  D.deeper(s, 'A4.G1', 'The line, derived');
  src(s, cites('lynch2017', 'hughes2019') + '. Own calculation.', 5.7, 6.66, 7.03);

  s = D.slide(
    'Text left',
    'How long can the motor give 0.5 Nm?',
    [
      'The current heats the copper wire. The heat grows with the **square** of the current: twice the torque means four times the heat.',
      'The wire is covered with a thin layer of plastic, its **insulation**. In our motor it may reach 125 °C. Above that it ages quickly, and one day the motor fails.',
      '**Think first:** the motor starts at 25 °C and gets 10 A. How long does it last?',
    ],
    `PREDICT (2 min)
Let the class vote with raised hands: seconds, a minute, ten minutes. Then go to the next slide.

Heat in the wire: I² x R. With 4 A: 16 x 1.2 = 19 W. With 10 A: 100 x 1.2 = 120 W, as much as a soldering station or two old light bulbs, in a few grams of copper.

125 °C is the limit that makers print for many small motors. The insulation does not melt at 126 °C. A rule of thumb says that every 10 °C more cut its life in half. A4.G3 has the details.`,
  );
  big(s, 5.7, 1.35, 3.4, '0.2 Nm, 4 A', '19 watts of heat', X.S, 1.35);
  big(s, 9.33, 1.35, 3.4, '0.5 Nm, 10 A', '120 watts of heat', X.A, 1.35);
  [['A', 'About 5 seconds'], ['B', 'About one minute'], ['C', 'For ever: 0.5 Nm is only half of the stall torque']].forEach((r, i) => {
    D.card(s, 5.7, 2.95 + i * 0.95, 7.03, 0.8);
    D.dot(s, 5.9, 3.05 + i * 0.95, 0.6, X.DK, r[0], { fs: 19 });
    D.txt(s, r[1], { x: 6.75, y: 2.95 + i * 0.95, w: 5.8, h: 0.8, fontSize: 18, valign: 'middle' });
  });
  D.txt(s, 'heat = current × current × resistance', { x: 5.7, y: 5.95, w: 7.03, h: 0.45, fontSize: 18, bold: true, align: 'center' });
  src(s, cites('maxon_ec60', 'medinger2000') + '.', 5.7, 6.66, 7.03);

  // chart data: calculated above with 1.2 ohm, 5.2 K/W, 26 s
  s = D.slide(
    'Text left',
    'Heat sets the limit of a motor',
    [
      'With 10 A the limit is reached after **4.5 seconds**. Answer A was right.',
      'With 4 A the wire becomes hot, but it stays just below 125 °C, for hours. This is the **continuous current**. It gives the **continuous torque**, here 0.2 Nm.',
      'So a motor has two torques: a large one for a moment and a small one for the whole day. Here the ratio is five.',
    ],
    `HEAT (5 min)
The chart is calculated with one temperature for the winding: 5.2 degrees for each watt in the long run, time constant 26 seconds, resistance 1.2 ohm.
2 A: 50 °C. 4 A: 125 °C. 6 A: 125 °C after 15 seconds. 10 A: after 4.5 seconds. 20 A: after 1.1 seconds.

MUSCLES ARE SIMILAR: you can jump from a crouch, but you cannot hold the crouch for ten minutes.

THIS IS USEFUL: a robot dog that jumps, or an arm that accelerates, may use the large torque for a moment. A4.4 calculates how often.

A MOTOR THAT HOLDS A WEIGHT does not move, so it does no work in the sense of physics. But it needs current, so it makes heat. Therefore many arms have a brake for holding.

The curves are for a driver that holds the current constant. The model is simple. A4.G3 adds the housing, the resistance that grows with temperature, and the magnets.`,
  );
  lines(
    s, J.heat.t,
    [['10 A', hot(10), 'a'], ['6 A', hot(6), 'p'], ['4 A, continuous', hot(4), 's'], ['2 A', hot(2), 'g'], ['Limit', J.heat.t.map(() => 125), 'i']],
    5.7, 1.35, 7.03, 4.15,
    { title: 'Temperature of the winding in °C', xt: 'Time (s)', xu: 10, xf: '0', x1: 60, lo: 0, hi: 200, unit: 50,
      alt: 'Line chart: at 2 amperes the winding reaches 50 degrees, at 4 amperes 125 degrees, at 6 amperes it crosses 125 degrees after 15 seconds, at 10 amperes after 4.5 seconds' },
  );
  key(s, 'When you compare motors, compare the torque they can give **for ever**, not the stall torque.', 5.65, 0.95);
  D.deeper(s, 'A4.G3', 'Heat in detail');
  src(s, 'Own calculation: constant current, constant resistance, one temperature for the winding.', 5.7, 6.66, 7.03);

  // animation made by A4/A4_part1_cut_open_animations.py, part "bldc"
  s = D.slide(
    'Text left',
    'Brushless: the magnets turn, the coils stand still',
    [
      'Turn the motor inside out. Now the magnets sit on the rotor, and the coils stand still around it.',
      'The current no longer has to reach a part that turns. No brushes, no sparks, no carbon dust.',
      'The coils touch the housing, so their heat leaves more easily. The same size gives more continuous torque.',
      'But the copper ring is gone. **Electronics must now switch the current.**',
    ],
    `BRUSHLESS MOTOR, CUT OPEN (3 min)
Compare with the cut-open brushed motor: there the coils turned and the magnets stood still. Here it is the other way round.

Three colours are three groups of coils, called phases. The brightness shows how much current flows. All coils of one colour have the same brightness, because the same current flows through them one after the other. This motor has 12 coils and 10 magnets. Here two neighbours always belong to one group, and they are wound in opposite directions, because a north pole and a south pole pass them at almost the same time.

The green board carries a sensor that measures the angle of the rotor.

INNER AND OUTER ROTOR: here the magnets are inside. In many drone motors and in the title picture the magnets sit in a cup around the coils. The radius is larger, so the same force gives more torque.

Names: BLDC (brushless DC) and PMSM (permanent magnet synchronous motor) are close relatives. The difference is the shape of the back-EMF. In robotics the words are often mixed.

Drones, most modern robot arms, robot dogs and electric cars use this principle. Some electric cars use motors without magnets.`,
  );
  await H.fig(s, G + 'A4_part1_topic1_bldc_open.gif', 'Animation: a brushless motor cut open; the rotor with red and blue magnets turns, the coils in three colours stand still, and each colour becomes bright and dark in its turn', {
    key: 'Three wires instead of two, and a sensor for the angle. The computer does the work of the brushes.',
    src: `${cites('hughes2019')}. Own drawing.`,
  });

  // animation made by A4/A4_part1_motor_animations.py, part "bldc"
  s = D.slide(
    'Text left',
    'The field runs ahead of the magnet',
    [
      'Three groups of coils receive three currents, one third of a turn apart. Together they make one magnetic field that **turns**.',
      'The magnet follows this field. If both pointed the same way, there would be no torque. The torque is greatest when the field is **a quarter turn ahead** (in this drawing with two poles).',
      'To keep this lead, the driver must know the angle of the rotor: from a sensor, or calculated from the back-EMF.',
    ],
    `THE TURNING FIELD (4 min)
Follow the yellow arrow: the sum of the three coils. It always has the same length and turns evenly.

DEMONSTRATION with a compass needle and a bar magnet: move the magnet around the compass. The needle follows. If the magnet is far ahead, the needle is pulled strongly.

Take two fingers: one is the magnet, the other the field. Let the class keep the "field" finger a quarter turn ahead while both go round.

The motor in the drawing has two poles. Real motors have more, so the field goes round several times for one turn of the shaft. The motor on the slide before has ten poles: five turns of the field for one turn of the shaft. The quarter turn is then counted in turns of the field (electrical degrees): 90 of these are only 18 degrees of the shaft.

What happens when the driver loses the angle? The motor trembles, or runs backwards for a moment.`,
  );
  await H.fig(s, G + 'A4_part1_slide10_topic1_bldc.gif', 'Animation: a stator with six coils in three colours, a magnet that turns, and three wave-shaped currents', {
    key: 'A **brushless motor** without a driver does nothing. Connected to a battery, it holds still and gets hot.',
  });

  // animation made by A4/A4_part1_motor_animations.py, part "step"
  s = D.slide(
    'Text left',
    'The stepper counts its steps',
    [
      'A **stepper motor** has many small teeth. When one pair of coils is switched on, the nearest teeth jump into line. Then comes the next pair. A common type makes **200 steps per turn**.',
      'So it can position without a sensor: 100 pulses are half a turn. Many 3D printers work this way.',
      'It does not report back. In the animation, a simple motor with 15° per step, the load is too heavy for a moment. The rotor loses a tooth, the program goes on counting, and **the position stays wrong**.',
    ],
    `STEPPER (3 min)
The animation is a simulation of a rotor with six teeth and eight coils: 15 degrees per step. Look at the small swinging after each step. This makes the typical noise.

At the end the program believes 225 degrees, the rotor is at 165. The difference is 60 degrees, one tooth. Lost steps come in whole teeth. A second error is smaller: under a load that it can still carry, the rotor hangs back a little, here by less than 15 degrees, and returns when the load goes away.

This is an open loop, as in A1 and A2: a command without a check.

What helps: a stronger motor than necessary; a switch at the end of the path (the homing from A3.1); or an encoder on the shaft.

It also takes its full current while it stands still, so it gets hot at rest. And its torque falls quickly with speed.

MICROSTEPPING: with currents between full and zero the rotor stops between two steps. Finer and quieter, but not stronger.`,
  );
  await H.fig(s, G + 'A4_part1_slide11_topic1_step.gif', 'Animation: a stepper motor with six teeth follows the coils; during an overload it loses a tooth and stays behind', {
    key: '360° / 200 = **1.8° per step**. Good for printers and small tables. Rarely used for legs and arms, where unexpected loads are normal.',
  });

  // picture made by A4/A4_part1_pictures_chart_data_and_recording.py, part "png" (also used by part 2)
  s = D.slide(
    'Text left',
    'A servo is a team in one box',
    [
      'In robotics a **servo** is a box with a motor, a gear, an angle sensor and a small computer. You send it an angle, and it moves there.',
      'Simple ones understand one signal and send nothing back. Smart ones share one cable and report angle, speed, load and temperature.',
      'The wheel motor of the TurtleBot3 Burger is a smart servo. Its maker calls it an actuator.',
    ],
    `SERVO (3 min)
The picture shows the parts of a modern robot joint: rotor, coils, gear, output. "Actuator" is the general word for a part that moves something.

Values from the manual of the DYNAMIXEL XL430-W250 (ROBOTIS): 57.2 g, gear 258.5 : 1, stall torque 1.4 Nm at 11.1 V and 1.3 A, 57 turns per minute without load, 4096 steps per turn. The manual says that the stall torque is different from the continuous output.

Let the students estimate the motor inside: 57 rpm x 258.5 = 14,700 turns per minute; 1.4 Nm / 258.5 = 5.4 thousandths of a newton metre (without losses). A tiny and very fast motor.

The controllers inside: PID for the position, PI for the speed. Both calculate the duty cycle directly. The manual describes no current loop for this model; other servos have one.

Where the word comes from: Latin servus, the servant.

Convenient, but closed: you use the controller that the maker has chosen.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.5);
    await D.fit(s, A + 'A4_part1_slide12_topic1_act.png', 5.9, 1.85, 4.6, 2.9, 'Exploded view of an actuator: rotor, stator with coils, sun gear, ring gear, planets, output disc');
    [['magnets, turn', 5.85, 1.42], ['coils', 7.55, 1.42], ['gear', 9.0, 1.72], ['output', 9.85, 1.72]].forEach((q) => D.txt(s, q[0], { x: q[1], y: q[2], w: 1.6, h: 0.3, fontSize: 14, bold: true }));
    [['Sensor', 'measures the angle', X.S], ['Computer', 'compares and corrects', X.T], ['Driver', 'switches the current', X.A]].forEach((q, i) =>
      box(s, q[0], q[1], 10.72, 1.6 + i * 1.05, 1.8, 0.9, q[2], { fs: 14.5, fs2: 12 }),
    );
  }
  big(s, 5.7, 5.1, 2.25, '258.5 : 1', 'ratio of the gear inside', X.S, 1.35);
  big(s, 8.09, 5.1, 2.25, '1.4 Nm', 'when blocked, at 11.1 V', X.A, 1.35);
  big(s, 10.48, 5.1, 2.25, '57 g', 'the complete box', X.INK, 1.35);
  src(s, cites('xl430_manual') + '.', 5.7, 6.55, 7);

  s = D.slide(
    'Title only',
    'Four kinds of motor, side by side',
    null,
    `SUMMARY OF A4.1 (3 min)
Cover the last column and let the students decide.

Quick questions:
"A window opener that moves twice a day?" Brushed motor.
"A drone?" Brushless, often without a sensor: the driver calculates the angle from the back-EMF.
"A cutting machine that follows a drawing?" Stepper, or brushless with an encoder if it must be fast.
"A student project with six joints and four weeks of time?" Smart servos.

What you command is different: a brushed motor gets a voltage, a brushless motor three currents, a stepper steps, a servo an angle.

HOW TO READ A REAL DATA SHEET is shown line by line in A4.G2.`,
  );
  D.table(
    s,
    [
      ['Kind', 'Who switches the current?', 'Good at, weak at', 'Typical place'],
      ['**Brushed**', 'The brushes', 'Cheap, two wires. The brushes wear out', 'Toys, pumps, car windows'],
      ['**Brushless**', 'A driver that knows the angle', 'Strong for its size. Needs more electronics', 'Drones, arms, legs, wheels'],
      ['**Stepper**', 'A driver that counts', 'Positions without a sensor. Can lose steps, hot at rest', '3D printers, small machines'],
      ['**Servo**', 'Its own electronics', 'All in one box, quick to use. The controller is closed', 'Teaching robots, small arms'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.6, 3.1, 4.6, 2.83], fs: 17, rowH: [0.46, 0.78, 0.78, 0.78, 0.78] },
  );
  D.txt(s, ['**In all four, current makes torque, and its square makes heat.**', 'A servo is a system: inside sits a brushed or a brushless motor.'], { x: 0.6, y: 5.45, w: 12.1, h: 0.85, fontSize: 18, paraSpaceAfter: 3 });
  D.deeper(s, 'A4.G2', 'Reading a data sheet');

  // ════════════════════════════════════════════════ A4.2
  D.section('A4.2 Drivers', 'A4.2');

  // animation made by A4/A4_part1_title_picture_and_opener_animations.py, part "o2"
  s = opener(
    'A4.2',
    'What does the driver do?',
    ['The pin of a processor gives a few thousandths of an ampere. The motor wants up to twenty. Between the two sits the motor driver, in short: the driver.'],
    'About 30 minutes',
    `Transition slide (1 min).
On the left an arrow turns evenly. On the right are its three shadows on three axes, each one third of a turn apart. These are the three currents of a brushless motor. One simple thing on the left, three complicated curves on the right.

Keep this picture in mind. Field-oriented control, later in this topic, looks at the arrow and leaves the shadows to the electronics.`,
  );
  await D.fit(s, G + 'A4_part1_slide14_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a rotating arrow and its three projections as wave-shaped curves');

  s = D.slide(
    'Text left',
    'Switch fully on or fully off',
    [
      'A **transistor** is a tap for current that is moved by a weak signal.',
      'Half open, it gives the motor half of the voltage. But it takes the other half itself and becomes a heater.',
      'Fully off, no current flows. Fully on, almost no voltage is lost. In both cases there is almost no heat.',
      'So a driver switches fully on and fully off, very often.',
    ],
    `SWITCH INSTEAD OF HALF OPEN (3 min)
Calculation: the motor needs 12 V and 10 A, the battery has 24 V.
Half open: the transistor takes the other 12 V x 10 A = 120 W.
Switch: a good transistor of the type MOSFET has about 5 thousandths of an ohm when it is on: 10 squared x 0.005 = 0.5 W, but only half of the time: 0.25 W.
Almost 500 times less heat. Every single switching also costs a little energy; this comes two slides later.

EVERYDAY: old dimmers and old model railways used the first method and became hot. A modern dimmer for LEDs, a phone charger and an electric car use the second one.

DEMONSTRATION: switch the light in the lecture hall on and off quickly. If you could do it 100 times per second, it would look darker.

For software people: a "motor output" of a microcontroller is a digital pin with a timer.`,
  );
  [
    ['Tap half open', '120 W', 'of heat. The part needs a cooler and a fan', X.A],
    ['Switch, on or off', '0.25 W', 'of heat. A part as small as a fingernail stays cool', X.OK],
  ].forEach((r, i) => {
    const x = 5.7 + i * 3.63;
    D.card(s, x, 1.35, 3.4, 3.9);
    D.txt(s, r[0], { x: x + 0.2, y: 1.45, w: 3, h: 0.4, fontSize: 19, bold: true });
    s.addShape(S.rect, { x: x + 0.3, y: 2.55, w: 2.8, h: 0.34, fill: { color: X.G }, line: { type: 'none' }, objectName: 'Pipe' });
    s.addShape(S.rect, { x: x + 0.3, y: 2.62, w: i ? 2.8 : 1.4, h: 0.2, fill: { color: X.P }, line: { type: 'none' }, objectName: 'Current' });
    if (!i) s.addShape(S.rect, { x: x + 1.7, y: 2.68, w: 1.4, h: 0.08, fill: { color: X.P }, line: { type: 'none' }, objectName: 'Weak current' });
    s.addShape(S.roundRect, { x: x + 1.55, y: i ? 2.05 : 2.35, w: 0.3, h: 0.42, rectRadius: 0.04, fill: { color: r[3] }, line: { type: 'none' }, objectName: 'Valve' });
    D.txt(s, r[1], { x: x + 0.2, y: 3.3, w: 3, h: 0.75, fontSize: 38, bold: true, color: r[3] });
    D.txt(s, r[2], { x: x + 0.2, y: 4.1, w: 3.0, h: 1.0, fontSize: 15.5 });
  });
  key(s, 'Example: 12 V and 10 A for the motor, battery 24 V, transistor 0.005 Ω when it is on.', 5.45, 1.05, 16);

  // animation made by A4/A4_part1_motor_animations.py, part "hb"
  s = D.slide(
    'Text left',
    'Four switches turn the current round',
    [
      'One switch can turn a motor on. To drive backwards, the current must flow the other way. Four switches in the shape of an H can do it: an **H-bridge**.',
      '**1 and 4** on: forwards. **2 and 3** on: backwards.',
      '**3 and 4** on: the two wires of the motor are connected. The turning motor makes its own current and brakes.',
      '**All off:** it rolls out.',
      'Two switches on the same side would connect the battery to itself: a short circuit.',
    ],
    `H-BRIDGE (4 min)
Let the animation go through all four states. Ask before each one: "What will the motor do?"

BRAKING: the motor is a generator now. In the animation it was running backwards, driven by a current from right to left. Its own current flows the other way, from left to right, and so it brakes. The arrow above the motor shows it. The current goes round through switches 3 and 4. It becomes smaller with the speed and ends when the rotor stands still.
Nothing goes back to the battery in this state. The energy of the movement becomes heat, almost all of it in the winding. At full speed the first current is large: 24 V / 1.2 ohm = 20 A. So a good driver limits it with short pulses.

DEMONSTRATION: a small motor from a toy, without a battery. Turn the shaft with open wires, then with the two wires touching each other. The braking is clearly felt.

SHORT CIRCUIT: even in correct operation there is a dangerous moment. When one switch of a side closes and the other opens, both could conduct for a very short time. Therefore the driver waits a little between the two. This is the dead time; A4.G4 shows what it costs.

A brushless motor has three wires. It needs three half bridges, so six switches.`,
  );
  await H.fig(s, G + 'A4_part1_slide16_topic2_hb.gif', 'Animation: a bridge of four switches with a motor in the middle; the current flows forwards, then backwards; while the motor brakes, its own current flows the other way round; the last state is a short circuit', {
    key: 'A brushless motor has three wires and needs **six switches**, two for each wire.',
  });

  // animation made by A4/A4_part1_motor_animations.py, part "pwm"
  s = D.slide(
    'Text left',
    'Short pulses act like a lower voltage',
    [
      'The switches know only on and off. So the driver changes the share of the time: 25% on, 75% off. This is **pulse width modulation**, PWM.',
      'The motor does not jerk, because its winding is a coil. In a coil the current can only change gradually. It rises slowly and falls slowly. In the pauses it flows on in a circle, through the two lower switches.',
      'The motor feels the **average**: 25% of 24 V act like 6 V, 75% act like 18 V.',
    ],
    `PWM (5 min)
The animation is a simulated circuit: 24 V, 1.2 ohm, a coil of 1.2 millihenry, blocked motor, only 1,000 pulses per second so that one can see something. The dotted lines are the averages on which the current settles: 5, 15 and 10 A. It needs some milliseconds to get there.

Look at the lower curve, and think away the small teeth: after a change, the average of the current comes closer to its new value, and in each millisecond the distance shrinks by 63 percent. A controller can be faster only with extra voltage.

WHERE DOES THE CURRENT FLOW IN THE PAUSE? Switches 3 and 4 are on, as in "brake" on the slide before. The coil keeps the current going through this circle. So the motor sees 24 V or 0 V, and the average is duty x 24 V. A bridge that switches between +24 V and -24 V gives (2 x duty - 1) x 24 V.

BACKWARDS: programs often send a number between -1 and 1. The sign chooses the pair of switches, the size is the duty cycle.

EVERYDAY: a child on a swing. Short pushes, smooth movement.

LINK TO A2.5: the output of the PID controller was a torque. In the end it becomes this share, and it is limited to 100%. That is the limit that caused the windup.

LINK TO A3.3: the coil is a low-pass filter.

Ask: "What happens at 100 percent?" The full 24 V. A robot that is already at 100 percent on the ramp has no reserve for corrections.`,
  );
  await H.fig(s, G + 'A4_part1_slide17_topic2_pwm.gif', 'Animation: voltage pulses of different width and the smooth current that they produce');
  formula(s, 'pwm', ['The **duty cycle** (duty) is a number between 0 and 1. The program sends this number, and a sign for the direction.'], 5.15, 1.25, { eq: 20, split: 3.7 });

  s = D.slide(
    'Text left',
    'How often per second should it switch?',
    [
      'With slow switching the current goes up and down like a saw, and the torque trembles. This is called **ripple**.',
      'At 20,000 pulses per second our motor has a ripple of only 0.25 A.',
      'Coils vibrate a little with every pulse. Below about 20,000 per second people can hear a whistle.',
      'Every switching costs a little energy. If it is much faster, the driver gets hot.',
    ],
    `PWM FREQUENCY (2 min)
The worst case is a duty cycle of 50 percent: ripple = U / (4 L f), with L = 1.2 mH. 1 kHz: 5 A. 5 kHz: 1 A. 20 kHz: 0.25 A. 50 kHz: 0.1 A. The derivation is in A4.G4.
The animation on the slide before shows this ripple at 1 kHz (4.9 A, because its circuit includes the resistance).

A motor with a small inductance (many flat motors and drone motors) needs a higher frequency for the same smoothness.

New transistors made of gallium nitride lose less energy per switching. They allow higher frequencies and smaller drivers.

DEMONSTRATION: play a tone of 5, 10, 15 and 18 kHz from a tone generator app. Ask who still hears it. Younger people usually hear higher tones.`,
  );
  bars(s, 'Ripple of the current, up and down (amperes)', ['1,000 per second', '5,000', '20,000', '50,000'], [5, 1, 0.25, 0.1], 5.7, 1.35, 7.03, 4.0, {
    fmt: 'General" A"', alt: 'Bar chart: 5 amperes at 1000 pulses per second, 1 at 5000, 0.25 at 20000, 0.1 at 50000',
  });
  key(s, 'So a driver works with about **20,000 pulses per second**: smooth, not audible, and still cool.', 5.5, 1.05);
  D.deeper(s, 'A4.G4', 'Ripple, dead time, braking');
  src(s, 'Own calculation for the motor of the example: 24 V, 1.2 mH, duty cycle 50%.', 5.7, 6.66, 7.03);

  s = D.slide(
    'Text left',
    'Two ways to feed three wires',
    [
      '**Six-step control:** the driver divides the circle into six sections and connects two of the three wires in each. Three small magnetic sensors are enough. But the field jumps by 60 degrees each time, and the torque trembles.',
      '**Field-oriented control (FOC):** the driver calculates three smooth currents, thousands of times per second. The field turns evenly and the torque stays constant. For this it must know the angle of the rotor at every moment.',
    ],
    `SIX SECTIONS AGAINST FOC (3 min)
The chart: torque over one turn of the field, calculated for a motor with wave-shaped back-EMF. Six-step control: between 87 and 100 percent. FOC with the same average: constant.

Six-step control was the standard for decades. The method is still used in fans, pumps, electric scooters and power tools.

For robots slow movement is the difficult one. When a drone propeller turns with 10,000 turns per minute, its mass smooths everything. When a robot arm moves with 1 degree per second, each jump of the torque can be seen at the hand.

Some motors are built for six-step control: their back-EMF has a flat top, and then the torque is much smoother. A4.G6 explains this, and a second source of trembling, cogging.`,
  );
  lines(s, J.ripple.a, [['Six-step control', J.ripple.six, 'p'], ['FOC, three smooth currents', J.ripple.foc, 's']], 5.7, 1.35, 7.03, 4.1, {
    title: 'Torque in percent of the maximum', xt: 'Angle of the field (degrees)', xu: 60, xf: '0', x1: 360, lo: 70, hi: 105, unit: 5,
    alt: 'Line chart: with six-step control the torque varies between 87 and 100 percent, with FOC it is constant',
  });
  key(s, 'Fans, pumps and power tools often use six-step control. **Arms, legs and slow wheels** move more smoothly with FOC.', 5.6, 0.95);
  D.deeper(s, 'A4.G6', 'Why the torque trembles');
  src(s, `Own calculation for wave-shaped back-EMF and ideal currents. Method: ${cites('hughes2019')}.`, 5.7, 6.66, 7.03);

  // animation made by A4/A4_part1_motor_animations.py, part "foc"
  s = D.slide(
    'Text left',
    'FOC: look from the magnet',
    [
      'Three currents that change all the time are hard to control. So **sit on the magnet and turn with it**.',
      'From there the field of the coils is an arrow that stands still. Its part along the magnet, **d**, makes no torque. Its part across the magnet, **q**, makes all of it.',
      'The controller keeps d at zero, sets q, and turns the result back into three currents.',
    ],
    `FIELD-ORIENTED CONTROL (5 min)
DEMONSTRATION: one student sits on a swivel chair and is turned slowly. A second one walks around the chair at the same speed, always at the right hand of the first. For the class both are turning. For the student on the chair the other one always stands at the same place. That is FOC.

Go through the three parts of the animation: outside, three waves. In the middle, magnet and arrow turn together. On the right, two calm bars. In the middle of the animation more torque is requested: on the left all three waves become larger, on the right a single bar grows.

This is the idea of A2.1: choose the frame in which the problem becomes simple. The turning back is a rotation matrix.

The mathematics, the loop step by step and the tuning are in A4.G5. An open library to try it is SimpleFOC.`,
  );
  await H.fig(s, G + 'A4_part1_slide20_topic2_foc.gif', 'Animation: three wave-shaped currents on the left, a turning magnet with its axes in the middle, two constant bars on the right', {
    key: 'With FOC the program orders **a torque**, and the driver delivers it. Walking robots depend on this.',
    src: cites('hughes2019', 'skuric2022', 'simplefoc_docs') + '.',
  });
  D.deeper(s, 'A4.G5', 'FOC: the mathematics');

  s = D.slide(
    'Text top',
    'Three loops, one inside the other',
    ['The driver can also hold a speed or an angle. Each loop gives an order to the next one inside. The inner loop has to be the fastest, because the current changes within a millisecond.'],
    `CASCADE (4 min)
Repeat from A2.6: each loop gives an order to the next inner one, and each inner loop must be clearly faster than the outer one.

The rates in the picture are examples; they differ from driver to driver. What counts is the order: the current loop is the fastest.

WHERE DO LEARNED PROGRAMS CONNECT? In the work of Rudin and others, a neural network that lets a robot dog walk runs 50 times per second. It outputs target angles for the joints. A simple controller turns them into torques, and the current loop makes the torque real. The network depends on these inner loops.

Ask: "Which of the loops needs which sensor?" Position: encoder. Speed: the difference of two encoder values (noise, see A3.3). Current: a small resistor or a magnetic sensor in the driver.`,
  );
  {
    const b = [
      ['Position loop', 'about 1,000 per second', X.T],
      ['Speed loop', 'some thousands', X.T],
      ['Current loop', '10,000 and more', X.A],
      ['Switches and motor', 'PWM', X.DK],
    ];
    b.forEach((r, i) => {
      const x = 1.75 + i * 2.85;
      box(s, r[0], r[1], x, 2.95, 2.3, 1.15, r[2], { fs: 16.5, fs2: 13 });
      if (i < 3) D.line(s, x + 2.33, 3.5, x + 2.82, 3.5, { arrow: true, w: 2.5, color: X.INK });
    });
    D.line(s, 0.7, 3.5, 1.7, 3.5, { arrow: true, w: 2.5, color: X.INK });
    D.txt(s, 'target angle', { x: 0.55, y: 2.95, w: 1.15, h: 0.5, fontSize: 14, bold: true, align: 'center' });
    ['speed', 'torque', 'voltage'].forEach((t, i) => D.txt(s, t, { x: 1.75 + 2.3 + i * 2.85 - 0.2, y: 2.62, w: 0.95, h: 0.3, fontSize: 14, color: X.G, align: 'center' }));
    [[2.9, 5.6, 'encoder: angle'], [5.75, 5.1, 'encoder: speed'], [8.6, 4.6, 'current sensor']].forEach((r, i) => {
      D.line(s, 11.45 - i * 0.35, 4.12, 11.45 - i * 0.35, r[1], { w: 2.5, color: X.S });
      D.line(s, 11.45 - i * 0.35, r[1], r[0], r[1], { w: 2.5, color: X.S });
      D.line(s, r[0], r[1], r[0], 4.15, { w: 2.5, color: X.S, arrow: true });
      D.txt(s, r[2], { x: r[0] + 0.15, y: r[1] - 0.32, w: 2.2, h: 0.3, fontSize: 14, bold: true, color: X.S });
    });
  }
  D.txt(s, '**A walking program for a robot dog may run only 50 times per second.** It can do so because these faster loops work underneath it.', { x: 0.6, y: 5.95, w: 12.1, h: 0.6, fontSize: 18 });
  src(s, `50 per second: ${cites('rudin2022')}. The other rates are examples.`);

  s = D.slide(
    'Title only',
    'What a good driver protects you from',
    null,
    `THE DRIVER PROTECTS (3 min)
Go through the table. Each row is a real way to damage hardware.

BRAKING PUSHES CURRENT BACK: when the robot brakes or rolls down the ramp, the motor is a generator. When a robot brakes electrically, and its motor board can send the energy back, the voltage rises. Then the battery must be able to take this energy, or something else must, for example a brake resistor. Electric cars gain range in this way. Many laboratory power supplies cannot take the energy: the voltage rises, and the supply or the driver switches off. Not every braking sends something back. With switches 3 and 4 of the H-bridge all the energy becomes heat in the motor. And very slow braking takes a little energy instead of giving it (A4.G10). A typical puzzle in student laboratories: "It always fails when the arm moves DOWN quickly." A4.G4 calculates this for our robot.

THE WATCHDOG: if the program hangs, the last command would stay active. Good drivers demand a new command every few milliseconds. If none comes, they stop the motor. Switch this function on.

A practical hint for projects: choose a driver with good documentation first, then the motor.`,
  );
  D.table(
    s,
    [
      ['What happens', 'Without protection', 'What the driver does'],
      ['**The wheel is blocked**', 'Full current until the winding burns', 'Limits the current to a value that you set'],
      ['**The motor warms up**', 'You notice it when it smells', 'Follows the temperature and reduces the torque'],
      ['**The robot brakes or rolls downhill**', 'The voltage of the supply rises', 'Sends the energy to the battery or a brake resistor'],
      ['**The program hangs**', 'The last command stays active', 'Stops when no new command arrives in time'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.7, 4.0, 4.43], fs: 17, rowH: [0.46, 0.75, 0.75, 0.75, 0.75] },
  );
  D.txt(s, '**Set these before the first run:** the current limit, the direction, and the time after which silence means stop.', { x: 0.6, y: 5.6, w: 12.1, h: 0.6, fontSize: 18 });
  D.deeper(s, 'A4.G4', 'Ripple, dead time, braking');

  // ════════════════════════════════════════════════ A4.3
  D.section('A4.3 Gears', 'A4.3');

  // animation made by A4/A4_part1_title_picture_and_opener_animations.py, part "o3"
  s = opener(
    'A4.3',
    'Why does almost every robot need gears?',
    ['An electric motor turns thousands of times per minute, with little torque. A robot joint needs the opposite. The gear changes one into the other.'],
    'About 40 minutes',
    `Transition slide (1 min).
The animation shows a planetary gear, a common gear in robots. The white shaft in front belongs to the motor. The orange wheel in the centre is the sun, the yellow ones are the planets. The teal plate behind them is the output. The motor shaft turns four times for one turn of the plate.

Ask: "Who has used a gear today?" Bicycle, electric toothbrush, coffee grinder, lift, car, clock.`,
  );
  await D.fit(s, G + 'A4_part1_slide23_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a planetary gear turns, the sun fast, the planets and the carrier slowly');

  // animation made by A4/A4_part1_more_figures.py, part "lever"
  s = D.slide(
    'Text left',
    'A gear is a lever that turns',
    [
      'With a long lever you can lift a heavy stone. Your hand moves far, and the stone moves a little: you give distance and get force.',
      'Two gear wheels do the same, all the way round. Where the teeth touch, both wheels feel **the same force**. But the large wheel has the longer lever, so its torque is larger.',
      'It also turns more slowly, because its circle is longer.',
    ],
    `LEVER (4 min)
DEMONSTRATION: the door again. Pushing at the handle is the large wheel, pushing near the hinge is the small wheel.

Count in the animation: the small wheel goes round three times while the large one goes round once. 36 teeth divided by 12 teeth = 3. Tooth by tooth, neither wheel can skip one.

Ask: "The large wheel turns the other way. How do you get the old direction back?" With a third wheel between them. It does not change the ratio.

Ask: "Can a gear make power?" No. Torque goes up by three, speed goes down by three, the product stays the same. In reality a little is lost as friction.`,
  );
  await H.fig(s, G + 'A4_part1_topic3_gear_lever.gif', 'Animation: a gear with 12 teeth drives one with 36 teeth; the same force acts where they touch, the large wheel has a lever three times as long and turns three times slower', {
    key: 'The **gear ratio** says how many turns of the motor make one turn of the output. Here it is 3, written 3 : 1.',
  });

  s = D.slide(
    'Text left',
    'What a gear of 30 does to our motor',
    [
      'It divides the speed by 30 and multiplies the torque by 30.',
      'A part is lost as friction. The **efficiency** says how much remains. Our gear has 80%.',
      'At the wheel we get 0.2 × 30 × 0.8 = **4.8 Nm**. That is enough for the ramp, which needs 4.1 Nm.',
    ],
    `NUMBERS (3 min)
Do this calculation on the board.
Continuous torque: 0.2 Nm x 30 x 0.8 = 4.8 Nm.
Stall torque: 1 Nm x 30 x 0.8 = 24 Nm.
Speed without load: 480 rad/s / 30 = 16 rad/s, about 150 turns per minute. With a wheel of 10 cm radius: 1.6 m/s.

WHERE IS THE FRICTION? Between the teeth, in the bearings and in the grease.

80 percent is realistic: a maker of planetary gears lists 81 percent for its gears with two stages and ratios from 12 to 26 (maxon GP 42 C). One stage has 90, three stages 72, four stages 64 percent.

Ask: "Where do the missing 20 percent go?" Into heat, in the gear.

LINK TO A2.8: torque = transposed Jacobian x force. A gear is the simplest Jacobian: one number.`,
  );
  D.table(
    s,
    [
      ['', 'At the motor', 'At the wheel'],
      ['**Continuous torque**', '0.2 Nm', '**4.8 Nm**'],
      ['**Stall torque**', '1 Nm', '24 Nm'],
      ['**Speed without load**', '480 rad/s (4,600 per minute)', '16 rad/s (150 per minute)'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.03, 2.5, 2.5], fs: 16, rowH: [0.45, 0.6, 0.6, 0.85] },
  );
  formula(s, 'gT', ['**η** efficiency, **G** gear ratio'], 4.2, 1.15, { eq: 24, split: 3.2 });
  key(s, 'The gear does not make the motor stronger. **It gives up speed for torque.**', 5.55, 0.95);
  D.deeper(s, 'A4.G9', 'Efficiency, back-driving');
  src(s, `Efficiency of two stages, 81%: ${cites('maxon_gp42')}.`, 5.7, 6.66, 7.03);

  // chart data: A4_part1_chart_data.json, key "gv"
  s = D.slide(
    'Text left',
    'The same motor with three gears',
    [
      'Each line is our motor with another gear. The dark line is the push that each wheel needs on the ramp: 41 N.',
      '**Gear 10** is fast. It crosses the dark line at 2.3 m/s, but there it needs 10 A. Much too hot.',
      '**Gear 60** is strong and stays cool. But more than 0.7 m/s is not possible on the ramp.',
      '**Gear 30** lies between them: 1.3 m/s with 3.4 A.',
    ],
    `GEAR RATIO (3 min)
Read the chart together. Horizontal: speed of the robot. Vertical: force of one wheel when the motor uses its full 24 volts.
Gear 10 crosses at 2.35 m/s with 10.2 A.
Gear 30 crosses at 1.33 m/s with 3.4 A.
Gear 60 crosses at 0.73 m/s with 1.7 A.
Gear 100, not in the chart, would reach only 0.46 m/s.

On this chart gear 10 looks like the best one: it climbs at more than 2 metres per second. The heat is not in the picture. This is the trap of the exercise.

Newtons at the wheel: torque divided by the radius of the wheel, 0.1 m.`,
  );
  lines(s, J.gv, [10, 30, 60].map((g, i) => ['Gear ' + g, push(g), ['a', 's', 't'][i]]).concat([['Needed on the ramp', J.gv.map(() => 40.8), 'i']]), 5.7, 1.35, 7.03, 4.15, {
    title: 'Force of one wheel (newtons), motor at 24 volts', xt: 'Speed of the robot (m/s)', xu: 0.5, xf: '0.0', x1: 3, lo: 0, hi: 500, unit: 100,
    alt: 'Line chart: force over speed for gears 10, 30 and 60; the ramp needs 41 newtons',
  });
  key(s, 'A chart of force and speed does not show the heat. **Check the current too.**', 5.65, 0.95);
  src(s, 'Own calculation: motor of the example, efficiency 80%, wheel radius 0.1 m.', 5.7, 6.66, 7.03);

  // animation made by A4/A4_part1_cut_open_animations.py, part "gear"
  s = D.slide(
    'Text left',
    'Inside a gear motor',
    [
      'Motor and gear often share one housing. The most common gear in it is the **planetary gear**.',
      'The motor turns the small wheel in the centre, the **sun**. Around it roll three wheels, the **planets**. Outside stands the **ring** with teeth on its inner side.',
      'The planets are held by a star-shaped part, the carrier. It is the output shaft.',
      'Three planets share the force, so the gear can be small.',
    ],
    `PLANETARY GEAR, CUT OPEN (3 min)
Name the parts from the inside to the outside: sun, planets, ring. Then the carrier.

Input and output lie on the same line. This is practical in a robot: motor, gear and wheel sit one behind the other.

With two simple wheels all the force goes through one or two teeth. With three planets it is shared by three places. That is why the gear can be small and light for its torque.

Ask: "The counter says four turns of the motor for one turn of the output. Can you see why?" The answer comes on the next slide.`,
  );
  await H.fig(s, G + 'A4_part1_topic3_gearmotor_open.gif', 'Animation: a gear motor cut open; the orange sun turns fast, three yellow planets roll between sun and ring, the teal carrier with the output shaft turns slowly', {
    key: 'Example: the motors of the MIT Cheetah, a robot dog, have a planetary gear with one stage.',
    src: `${cites('garcia2020', 'wensing2017')}. Own drawing.`,
  });

  // animation made by A4/A4_part1_gear_animations.py, part "planet"
  s = D.slide(
    'Text left',
    'Count the turns of a planetary gear',
    [
      'The sun has 18 teeth, the ring has 54. The ring stands still. Watch the marks: the sun goes round four times while the carrier goes round once. The ratio is 4.',
      'One such **stage** usually gives between 3 and 10. For more, several stages stand one behind the other: 5 and then 6 make 30.',
      'Every stage adds friction and a small gap between the teeth.',
    ],
    `COUNTING (3 min)
Let the class count: the mark on the sun goes round four times while the mark on the carrier goes round once.

Where does the "1 +" in the formula come from? The planets themselves travel around the sun. Imagine standing on the carrier during one turn. From there you see the ring turn once backwards, and the sun 54/18 = 3 times forwards. But the ring really stands still. So add the one turn of the carrier to both: 0 for the ring, 3 + 1 = 4 for the sun. A4.G8 derives it, also for a turning ring.

Any of the three parts can be the input, the output or the fixed one. Automatic gearboxes of cars use this: they hold a different part each time.

Ask: "Which ratio do you get with 12 teeth on the sun and 60 on the ring?" 1 + 60/12 = 6.`,
  );
  await H.fig(s, G + 'A4_part1_slide25_topic3_planet.gif', 'Animation: planetary gear with sun, three planets, ring and carrier, with counters for the turns of the sun and the carrier');
  formula(s, 'plan', ['**Z** is the number of teeth.', 'Here: 1 + 54 / 18 = 4'], 5.15, 1.25, { eq: 22, split: 3.6 });
  D.deeper(s, 'A4.G8', 'Where the ratios come from');

  // animation made by A4/A4_part1_gear_animations.py, part "harm"
  s = D.slide(
    'Text left',
    'Strain wave gear: a cup that bends',
    [
      'An oval disc turns inside a thin steel cup with teeth and bends it. Around the cup stands a stiff ring with **two teeth more**.',
      'The teeth touch only at the two ends of the oval. After one turn of the oval, the cup has moved by two teeth.',
      'One stage gives ratios from 30 to 160, with **no gap between the teeth**. This gear sits in the joints of most collaborative arms.',
    ],
    `STRAIN WAVE GEAR (4 min)
Let the class watch the mark on the cup: the oval turns quickly, the cup creeps slowly backwards.

The drawing: 60 teeth on the cup, 62 on the ring, ratio 30. With 200 and 202 teeth the ratio is 100.

DEMONSTRATION: take a paper cup and press it into an oval from the inside with two fingers. Turn the fingers. The oval wanders around, the cup itself hardly turns.

History: C. Walton Musser filed the patent in 1955. The wheels of the Moon car of the Apollo missions had such gears with a ratio of 80.

WEAK POINTS: a hard hit can make the cup jump by some teeth, or damage it. It is a little elastic, like a spring. It is expensive. And it is hard to turn from the output side. This matters in part 2.

The gear is widely known by the brand name Harmonic Drive.`,
  );
  await H.fig(s, G + 'A4_part1_slide26_topic3_harm.gif', 'Animation: strain wave gear, an oval turns inside a flexible toothed cup, the cup creeps slowly backwards');
  formula(s, 'harm', ['**flex** is the cup. The drawing has fewer teeth, 60 and 62: its ratio is 30.'], 5.15, 1.25, { eq: 20, split: 4.1 });
  D.deeper(s, 'A4.G8', 'Where the ratios come from');
  src(s, `${cites('harmonicdrive_gears', 'garcia2020')}. Invention: ${cites('musser1959')}. Moon car (notes): ${cites('nasa_lrv')}.`, 5.7, 6.55, 7.03);

  // animation made by A4/A4_part1_gear_animations.py, part "cyclo"
  s = D.slide(
    'Text left',
    'Cycloidal gear: a disc that wobbles',
    [
      'A disc with waves at its edge sits on an off-centre shaft. When the shaft turns, the disc wobbles and rolls along a ring of pins.',
      'It has **one wave less** than there are pins. After one turn of the shaft it has moved on by one wave, in the other direction.',
      'Many pins share the force. One maker allows five times the rated torque in an emergency stop. This gear carries the lower joints of **large industrial arms**.',
    ],
    `CYCLOIDAL GEAR (3 min)
Look at the centre of the disc: it moves on a small circle. Then look at the mark: it goes slowly backwards.

How does the slow rotation get out, if the disc wobbles? Through the holes. The pins of the output plate sit in holes that are larger than the pins, exactly by the wobble.

The drawing: 12 pins, 11 waves, ratio 11, with the opposite direction. Industrial ones combine it with a first planetary stage and reach 30 to more than 300.

To avoid vibration, many of these gears use two discs that wobble in opposite directions.

Data from Nabtesco: hysteresis below one minute of arc, up to 500 percent of the rated torque in emergency stops, ratios from 30 to above 300 with two stages.

A PROJECT for students: the disc can be printed in plastic with a 3D printer.`,
  );
  await H.fig(s, G + 'A4_part1_slide27_topic3_cyclo.gif', 'Animation: cycloidal gear, a disc with eleven waves wobbles inside a ring of twelve pins');
  formula(s, 'cyc', ['12 pins and 11 waves: the shaft turns 11 times for one turn of the disc.'], 5.15, 1.25, { eq: 20, split: 3.6 });
  src(s, `${cites('nabtesco_cycloidal', 'garcia2020')}.`, 5.7, 6.55, 7.03);

  // animation made by A4/A4_part1_gear_animations.py, part "other"
  s = D.slide(
    'Text top',
    'When the motor sits somewhere else',
    ['A motor in the hand must be carried by the elbow, and both by the shoulder. So many designers move the motors towards the body and send the force along the arm.'],
    `BELT, CABLE, SCREW, RACK (3 min)
Belt: a toothed belt runs quietly, needs no oil and forgives small errors. It can stretch a little.

Cable: steel wire or strong plastic fibre. It can only pull, so one needs two for each joint, or a spring. Our own fingers work like this: the strong muscles are in the forearm. DEMONSTRATION: hold your forearm with the other hand and move your fingers. You feel the muscles there. Robot hands copy this, see part 2.

Ball screw: turns rotation into a straight, strong, precise movement. One turn moves the nut by only a few millimetres.

Rack: a gear wheel on a straight toothed bar. For long distances, for example robots that drive along a wall in a factory.

Ask: "What does a screw do when the power is lost?" With much friction it holds the load without current. A ball screw has little friction and runs back: it needs a brake. A4.G9 calculates the border.`,
  );
  await D.fit(s, G + 'A4_part1_slide28_topic3_other.gif', 0.6, 2.2, 6.9, 3.6, 'Animation: a toothed belt, a cable over pulleys, a screw with a nut, and a rack with a gear wheel');
  H.rows(
    s,
    [
      ['Belt', '3D printers, wrists of light arms. Quiet, needs no oil', X.S],
      ['Cable', 'Hands and very light arms. Can only pull', X.A],
      ['Screw', 'Lifting columns. Slow, straight, very strong', X.T],
      ['Rack', 'Long straight ways, robots that drive along a wall', X.G],
    ],
    7.75, 2.25, 4.98, 0.78, 0.13, 1.15, { f1: 17, f2: 14.5 },
  );
  D.txt(s, '**Every gram less at the hand** makes the motors behind it smaller. The human hand is built in the same way: its strong muscles are in the forearm.', { x: 0.6, y: 5.95, w: 12.1, h: 0.65, fontSize: 18 });

  // animation made by A4/A4_part1_gear_animations.py, part "back"
  s = D.slide(
    'Text left',
    'Backlash: a small gap between the teeth',
    [
      'Between two teeth there must be a little air, or the gear would jam. This gap is called **backlash**.',
      'When the direction changes, the motor first crosses the gap. During this time **nothing happens at the output**. Then the teeth hit the other side.',
      'A controller pushes, sees no movement, pushes harder, and then it is too much. The arm trembles around its target.',
    ],
    `BACKLASH (3 min)
DEMONSTRATION: a bicycle. Turn the pedal backwards a little and then forwards. For a moment there is no force.

In the animation the driving wheel changes its direction. The lower curve is the output: flat pieces, although the input moves. The gap is drawn much too large.

Calculation: 0.1 degree = 0.00175 rad, times 1 m = 1.7 mm. A planetary gear with two stages from a catalogue has 0.8 degrees: 14 mm at one metre. At the rim of a wheel of 10 cm radius it is 1.4 mm, no problem.

Where does the controller go wrong? The integrator (A2.5) collects error while the gap is being crossed. The result is a slow oscillation of constant size, a limit cycle. A6.G9 calculates with play and dry friction in a gear.

HOW TO FIND IT: lay the arm down on a support, disconnect the power, and check that nothing moves any more. An emergency stop is not enough. Then hold the motor side and move the output gently by hand. With backlash it moves freely for a little way. Never put your hands on an arm that trembles under power: it can jump.

DEMONSTRATION without risk: a gear motor from a toy, without a battery.

WHAT HELPS: a gear without backlash, a second encoder behind the gear, or a load that always presses to the same side.

SIMULATION: many simulated robots have gears without any backlash. A program that learned there can tremble on the real robot.`,
  );
  await H.fig(s, G + 'A4_part1_slide29_topic3_back.gif', 'Animation: two teeth with a gap between them; the driving gear changes direction and the driven one waits');
  big(s, 5.7, 5.15, 3.4, '0.8° of backlash', '= 14 mm at the end of an arm of 1 m. A planetary gear with two stages', X.A, 1.35);
  big(s, 9.33, 5.15, 3.4, 'below 0.017°', '= 0.3 mm. Accuracy of strain wave gears (one minute of arc)', X.OK, 1.35);
  src(s, `${cites('maxon_gp42', 'harmonicdrive_gears')}.`, 5.7, 6.6, 7.03);

  // picture made by A4/A4_part1_more_figures.py, part "push"
  s = D.slide(
    'Text left',
    'How heavy does the robot feel when you push it?',
    [
      'The motors are switched off. You push the robot from behind, and the wheels turn. The wheels turn the gears, and the gears turn the motors, only much faster.',
      'So you also have to speed up the two rotors. Each one weighs only about 250 g.',
      'Three robots of 40 kg are the same, except for the gear: 10, 30 and 100. You push each one with 20 N for 2 seconds.',
      '**Think first:** how much difference does the gear make?',
    ],
    `PREDICT (2 min)
Friction is left out, to see one effect alone.

Let the class vote: "no difference that one could feel", "a little", "the robot with gear 100 feels more than twice as heavy".

Many people say: 250 g against 40 kg cannot matter. Do not correct them yet.

The rotor has an inertia of 0.00005 kg m². That is a steel cylinder with a diameter of 4 cm and a length of 2.5 cm: 0.5 x 0.25 kg x (0.02 m)².`,
  );
  await H.fig(s, A + 'A4_part1_topic3_push_start.png', 'Three equal robots with gear 10, 30 and 100 stand on a line, each one is pushed with the same force', {
    key: 'How far does each robot roll in 3 seconds? Write down three numbers.',
  });

  // animation made by A4/A4_part1_more_figures.py, part "push"
  s = D.slide(
    'Text left',
    'The rotor counts with the square of the ratio',
    [
      'With gear 100 the robot feels like **140 kg**. The two rotors add 100 kg: their **reflected inertia**.',
      'The rotor turns 100 times as fast as the wheel. And the torque for it comes back through the gear 100 times larger. Together: 100 × 100.',
      'With a small ratio and little friction the robot follows your hand easily: it is **backdrivable**. With a large ratio it is heavy to speed up, and friction adds to that.',
    ],
    `REFLECTED INERTIA (5 min)
This is the most important slide of A4.3 for walking robots, robots that work with people, and force control.

Calculation for one rotor: 0.00005 kg m² x G² / r², with r = 0.1 m. Gear 10: 0.5 kg. Gear 30: 4.5 kg. Gear 100: 50 kg. Two motors: 1, 9 and 100 kg.
Way after 3 s without friction: 1.95 m, 1.63 m, 0.57 m.

DEMONSTRATION: a toy car with a flywheel motor (push it forward and it runs on). It is a light toy, but it feels strangely heavy when one starts to push it.

START AND MOTION: inertia counts only while the speed changes. Whether a joint starts to move at all depends on friction, and seen from outside the friction of the motor is multiplied by the ratio. This experiment has no friction.

SAFETY: at the same speed, an arm with a large ratio hits harder, because its rotors have to be stopped too.

LEARNING IN SIMULATION: this inertia is a parameter of the robot model. In MuJoCo it is called "armature". If it is missing, the simulated legs are too quick.

A4.G7 has the derivation and the ratio that gives the fastest start.`,
  );
  await H.fig(s, G + 'A4_part1_topic3_push.gif', 'Animation: after the same push the robot with gear 10 has rolled 1.95 metres, with gear 30 1.63 metres, with gear 100 0.57 metres');
  formula(s, 'ref', ['**J** inertia of the rotor: how hard it is to make it turn faster', '**G** gear ratio'], 5.15, 1.25, { eq: 24, split: 3.2 });
  D.deeper(s, 'A4.G7', 'Best ratio, armature');
  src(s, 'Own calculation without friction: 40 kg, two rotors of 5 · 10⁻⁵ kg m², wheel radius 0.1 m.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Which gear for which robot?',
    null,
    `SUMMARY OF A4.3 (3 min)
Cover the last row and let the class guess.

The numbers come from makers (maxon, Harmonic Drive, Nabtesco). The words "good" and "sensitive" are a rough judgement, there are exceptions in every column.

QUESTION: "Why not build a robot without gears?" It exists. Direct drive motors with a large diameter turn tables and camera stands. They are silent and easy to push. But for the same torque they are heavy and need much current.

A COMPROMISE: a flat motor with a large diameter and one planetary stage. The robot dog MIT Cheetah has a ratio of 5.8. This idea opens part 2.

A4.G9 compares measured efficiencies and explains why some gears cannot be pushed backwards at all.`,
  );
  D.table(
    s,
    [
      ['', 'Planetary', 'Strain wave', 'Cycloidal'],
      ['**Ratio**', '3 to 10 per stage', '30 to 160 in one stage', '30 to 300 with a first stage'],
      ['**Backlash**', '0.6° to 1° in a common type', 'none between the teeth', 'very small'],
      ['**Hard hits**', 'good', 'sensitive, the cup is thin', 'very good'],
      ['**Pushing by hand**', 'often easy with one stage', 'hard', 'hard'],
      ['**Price**', 'low', 'high', 'high'],
      ['**Typical place**', 'Wheels, robot dogs', 'Collaborative arms', 'Large industrial arms'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 3.1, 3.3, 3.33], fs: 16.5, rowH: [0.45, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(s, '**Decide first:** should the joint be stiff and exact, or light and gentle? The gear follows from the answer.', { x: 0.6, y: 5.8, w: 12.1, h: 0.45, fontSize: 18 });
  D.deeper(s, 'A4.G9', 'Efficiency, back-driving');
  src(s, `${cites('maxon_gp42', 'harmonicdrive_gears', 'nabtesco_cycloidal', 'garcia2020', 'wensing2017')}.`);

  // ════════════════════════════════════════════════ A4.4
  D.section('A4.4 Choosing a motor', 'A4.4');

  // animation made by A4/A4_part1_title_picture_and_opener_animations.py, part "o4"
  s = opener(
    'A4.4',
    'Which motor and which gear do I need?',
    ['A robot, a ramp, a battery. We do the whole calculation together, with a pencil. It takes five steps.'],
    'About 35 minutes',
    `Transition slide (1 min).
The robot on the slide has the wrong gear: the thermometer reaches the red end before the robot reaches the top, and it rolls back.

This topic is one connected calculation. Do it on the board, with the class. Each step is one or two slides.

If you have little time, do only this topic together with the torque-speed line and the heat from A4.1.`,
  );
  await D.fit(s, G + 'A4_part1_slide32_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a delivery robot climbs a ramp, its motor becomes hot, and it rolls back');

  // picture made by A4/A4_part1_pictures_chart_data_and_recording.py, part "png"
  s = D.slide(
    'Text left',
    'Step 1: what does the wheel need?',
    [
      'Start at the wheel. The motor comes later.',
      '**Force:** robot and load weigh 40 kg. On a ramp of 12° a part of this weight pulls them down: 82 N. Each of the two driven wheels must push with 41 N.',
      '**Torque:** the wheel has a radius of 0.1 m. 41 N × 0.1 m = **4.1 Nm**.',
      '**Speed:** 1 m/s divided by 0.1 m = **10 rad/s**, about 95 turns per minute.',
    ],
    `STEP 1 (4 min)
On the board:
F = m g sin(12°) = 40 x 9.81 x 0.208 = 81.6 N.
Torque per wheel = 81.6 / 2 x 0.1 = 4.08 Nm.
Speed of the wheel = v / r = 1 / 0.1 = 10 rad/s = 95 turns per minute.
Power per wheel = 4.08 x 10 = 40.8 W. Check: 81.6 N x 1 m/s = 81.6 W for both. Correct.

A radian: the wheel has rolled one radius. 2 pi radians are one turn.

WHAT WE LEAVE OUT for now: rolling resistance. For a hard floor we assume 1.5 percent of the weight, 6 N. On a carpet or on grass it is much more. Acceleration: 40 N more to reach 1 m/s in one second. A door sill. Step 4 comes back to this.

We keep the clean numbers so that the simulation can confirm them.

Ask: "What is worse for the motor: twice the load or twice the angle?" Almost the same, for small angles.`,
  );
  await H.fig(s, A + 'A4_part1_slide33_topic4_ramp.png', 'A loaded robot on a ramp of 12 degrees with its weight and the force along the ramp');
  formula(s, 'ramp', ['**m** mass, **g** = 9.81 m/s², **α** angle of the ramp'], 4.9, 0.95, { eq: 18, split: 4.6, fs: 15 });
  D.txt(s, 'Two numbers for each wheel: **4.1 Nm and 10 rad/s.**', { x: 5.7, y: 6.0, w: 7.03, h: 0.5, fontSize: 18, align: 'center' });

  s = D.slide(
    'Text left',
    'Step 2: two limits for the gear ratio',
    [
      'Our motor gives 0.2 Nm for ever. The gear has an efficiency of 80%.',
      '**From below: heat.** The gear must turn 0.2 Nm into 4.1 Nm. With a smaller ratio than **26** the motor becomes too hot.',
      '**From above: voltage.** The motor turns G times as fast as the wheel. The faster it turns, the more it pushes back, and there are only 24 V. With a larger ratio than **42** the robot is too slow.',
    ],
    `STEP 2 (5 min)
LOWER LIMIT: G >= 4.08 / (0.2 x 0.8) = 25.5, so 26.

UPPER LIMIT: the voltage must be enough: 24 V >= K G w + R I, with I = 4.08 / (G x 0.8 x 0.05). With G = 42 the current is 2.4 A, and the wire needs 2.9 V. So 21.1 V remain for the speed: 21.1 / (0.05 x 10) = 42. The current depends on G, so one has to try, or solve a quadratic equation: 0.5 G + 122.4 / G = 24 gives G = 42.2. A quick estimate without the wire gives 480 / 10 = 48.

LINK TO SOFTWARE: this is a search with two conditions and one variable. With 50 motors and 30 gears in a table, a program of ten lines finds all the solutions.

LINK TO THE EXERCISE: the students look for the window by trying. The question there is easier: a run counts when the robot arrives. The ramp is only 4 m long, so smaller gears arrive, too. Larger gears arrive as well, but with less than 1 m/s.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.35);
  D.txt(s, 'Not too hot', { x: 5.95, y: 1.45, w: 6.5, h: 0.4, fontSize: 18, bold: true, color: X.A });
  D.eq(s, 'A4_part1_eq_gmin', 5.95, 1.85, { fs: 24, w: 6.5, h: 1.15 });
  D.txt(s, '4.1 Nm at the wheel, 0.2 Nm at the motor, 80% remain', { x: 5.95, y: 3.1, w: 6.5, h: 0.45, fontSize: 15.5, color: X.G });
  D.card(s, 5.7, 3.9, 7.03, 2.55);
  D.txt(s, 'Not too slow', { x: 5.95, y: 4.0, w: 6.5, h: 0.4, fontSize: 18, bold: true, color: X.T });
  D.eq(s, 'A4_part1_eq_gmax', 5.95, 4.4, { fs: 24, w: 6.5, h: 1.15 });
  D.txt(s, 'The wire takes 2.9 V at gear 42. We found it by trying: gear 40 needs 23.1 V, gear 42 needs 23.9 V, gear 43 needs 24.3 V.', { x: 5.95, y: 5.6, w: 6.5, h: 0.75, fontSize: 15.5, color: X.G });

  // picture made by A4/A4_part1_pictures_chart_data_and_recording.py, part "png"
  s = D.slide(
    'Text left',
    'The window for the gear: 26 to 42',
    [
      'Between the two limits lies a window. We choose **gear 30** and check it.',
      '**Current:** 4.1 Nm / (30 × 0.8 × 0.05) = 3.4 A. Allowed are 4 A.',
      '**Voltage:** the motor turns with 300 rad/s and pushes back with 15 V. The wire needs 4.1 V. Together 19.1 V, and the battery has 24 V.',
      'Both conditions are fulfilled.',
    ],
    `THE WINDOW (4 min)
WHAT IF THE WINDOW IS EMPTY? Then this motor cannot do the job with any gear. One needs more power.

A quick test before everything else: does the motor have enough power? We need 41 W at the wheel, 51 W before the gear. Our motor at 0.2 Nm and about 380 rad/s delivers 77 W. So there is a window.

Ask: "The customer now wants 2 m/s. What happens to the window?" The upper limit falls to 16, the lower one stays at 26. The window is closed: this motor cannot climb the ramp for ever at 2 m/s. In the exercise the motor survives a short ramp with 2 m/s as the order, but it climbs with 1.84 m/s at most. That is experiment 4.`,
  );
  await H.fig(s, A + 'A4_part1_slide34_topic4_window.png', 'Number line of gear ratios: below 26 too hot, from 26 to 42 good, above 42 too slow');
  big(s, 5.7, 3.5, 3.4, '3.4 A of 4 A', 'current with gear 30', X.OK, 1.3);
  big(s, 9.33, 3.5, 3.4, '19.1 V of 24 V', 'voltage with gear 30', X.OK, 1.3);
  key(s, '**No window?** Then no gear can help. You need a motor with more power, or a robot that weighs less.', 5.05, 1.2);

  s = D.slide(
    'Text left',
    'Step 3: the whole day, not one moment',
    [
      'A robot does not climb all day. In this example a delivery takes one minute: 5 s over a door sill, 10 s on the ramp, 45 s on the flat.',
      'Heat grows with the square of the current. So we take the average of the squares, then the root. This is the **effective current**, or RMS current.',
      'The peak is twice the continuous current. The effective current is only 2.7 A.',
      '**Then always check the hottest moment:** here the winding goes up and down between 41 and 108 °C. The limit is 125 °C.',
    ],
    `STEP 3 (4 min)
The example is invented, for one motor.
Squares x time: 64 x 5 + 11.56 x 10 + 0.36 x 45 = 452. Divided by 60 = 7.5. Root = 2.7 A.
We also calculated the temperature for this cycle, repeated again and again: the winding goes up and down between 41 and 108 degrees. It never reaches 125.

Why not the plain average? It is 1.7 A. It hides the heat of the peak.

WHY THE SECOND CHECK? The effective current gives only the average temperature, here 72 degrees. The hottest moment lies above it, here at 108. How far above depends on the size of the peak and on its length. A short time does not make it safe: 10 A for only 2 seconds, then 11 seconds of rest, give 3.9 A effective, and the winding still reaches 142 degrees. A4.G10 shows one more case, and a quick way to check.

LINK TO MACHINE LEARNING: it is the same root mean square as in the error measure RMSE. It punishes large values.

TWO MORE LIMITS for the peak: the magnets lose strength when the current is far too high, and the gear has its own maximum torque.`,
  );
  bars(s, 'Current of one motor during one delivery (amperes)', ['door sill, 5 s', 'ramp, 10 s', 'flat, 45 s'], [8, 3.4, 0.6], 5.7, 1.35, 7.03, 3.5, {
    dir: 'col', col: HX.a, fs: 15, hi: 9.5, fmt: 'General" A"', alt: 'Column chart of the current during one delivery: 8, 3.4 and 0.6 amperes',
  });
  D.card(s, 5.7, 5.0, 4.4, 1.5);
  D.eq(s, 'A4_part1_eq_rms', 5.8, 5.0, { fs: 17, w: 4.2, h: 1.5 });
  big(s, 10.33, 5.0, 2.4, '2.7 A', 'effective. The continuous current is 4 A', X.OK, 1.5);
  D.deeper(s, 'A4.G10', 'A load cycle in detail');
  src(s, 'Example with invented times. Own calculation with the heat model of A4.1.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Step 4: how much reserve is left?',
    [
      'A real floor adds friction, a battery gets empty, and somebody will add a camera. So we need a **reserve**.',
      'A larger ratio saves current but needs more voltage.',
      'With gear 30 the reserve of current is 17%. Friction on a hard floor takes about half of it.',
      '**Use the voltage of the almost empty battery**, here 21 V. With gear 40 the robot is then too slow, and gear 35 has nothing left.',
    ],
    `STEP 4 (4 min)
Reserve of current = 4 A / needed current - 1. Reserve of voltage = 21 V / needed voltage - 1. We round a reserve down. With the full 24 V the last column would say 48, 35, 25, 14 and 4 percent. That looks better than it is in the evening.

Rolling resistance of 1.5 percent of the weight: 5.9 N for the whole robot. Then each wheel needs 4.37 instead of 4.08 Nm, and the reserve falls from 17 to 9 percent.

For a first design we plan 50 percent, because not everything has been calculated. This number is a choice, no law. Our motor cannot give this in both columns at the same time. With gear 40 the current has 56 percent, but 21 V are too little: it needs 23.1 V, and the robot becomes slower than 1 m/s.

THE WINDOW AGAIN: with 21 V it reaches only from 26 to 35. With rolling resistance as well, from 28 to 34. Gear 30 lies in all of them.

So for the clean ramp gear 30 is a good choice. For a real product we would take a stronger motor. Say this openly to the class: the answer depends on how much of the world is in the calculation.

Seven lithium cells: about 29 V when full, 21 V when almost empty.`,
  );
  D.table(
    s,
    [
      ['Gear', 'Current', 'Reserve of current', 'Reserve of voltage, battery at 21 V'],
      ['20', '5.1 A', '[[a|too hot]]', '30%'],
      ['26', '3.9 A', '1%', '18%'],
      ['**30**', '**3.4 A**', '**17%**', '**10%**'],
      ['35', '2.9 A', '37%', '0%'],
      ['40', '2.5 A', '56%', '[[a|too slow]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [0.9, 1.33, 2.2, 2.6], fs: 17, rowH: [0.72, 0.48, 0.48, 0.52, 0.48, 0.48] },
  );
  key(s, 'For this ramp gear 30 is fine. For a product we would plan **50% more torque** than calculated. That needs a stronger motor.', 4.75, 1.45);
  src(s, 'Own calculation without friction. The 50% are our choice for a first design.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text top',
    'Where do 65 watts go?',
    ['Back to the chain of the beginning, now with numbers: one of the two motors, gear 30, on the ramp at 1 metre per second. **Power** is measured in watts (W). It is force times speed, or torque times speed of rotation.'],
    `THE CHAIN WITH NUMBERS (3 min)
BATTERY AND DRIVER: 19.1 V x 3.4 A = 65 W go into the motor.
MOTOR: 14 W heat the copper wire (3.4 squared x 1.2 ohm). 51 W arrive at the shaft: 0.17 Nm at 300 radians per second, that is about 2,900 turns per minute.
GEAR: friction takes 20 percent, 10 W. 41 W arrive at the wheel: 4.1 Nm at 10 radians per second.
WHEEL: 41 N push the robot, with 1 m/s. That is 41 W again.

Together 63 percent of the electrical power lift the robot.

A detail for the curious: the battery gives only 2.7 A, although 3.4 A flow in the motor. The driver takes 24 V x 2.7 A = 65 W and gives 19.1 V x 3.4 A = 65 W. It exchanges voltage for current, as a gear exchanges speed for torque.

Ask: "What has the gear changed, if the power is the same before and after it, apart from the friction?" Only the ratio of torque and speed.`,
  );
  {
    const st = [
      ['Battery', '24 V, 2.7 A', X.DK, ''],
      ['Driver', '19.1 V, 3.4 A', X.T, '65 W'],
      ['Motor', '0.17 Nm\n2,900 per minute', X.A, '51 W'],
      ['Gear 30 : 1', '4.1 Nm\n95 per minute', X.S, '41 W'],
      ['Wheel', '41 N\n1 m/s', X.DK, '41 W'],
    ];
    st.forEach((r, i) => {
      const x = 0.6 + i * 2.52;
      box(s, r[0], r[1], x, 3.05, 2.05, 1.3, r[2], { fs: 19, fs2: 15 });
      if (i < 4) D.line(s, x + 2.09, 3.7, x + 2.47, 3.7, { arrow: true, w: 3, color: X.INK });
      if (r[3]) D.txt(s, '**' + r[3] + '**', { x, y: 2.58, w: 2.05, h: 0.4, fontSize: 20, align: 'center' });
    });
    [['14 W', 'heat in the copper wire', 6.66], ['10 W', 'friction in the gear', 9.18]].forEach((r) => {
      D.line(s, r[2] - 0.01, 4.4, r[2] - 0.01, 4.95, { arrow: true, w: 4, color: X.A });
      D.txt(s, ['[[a|' + r[0] + ']]', r[1]], { x: r[2] - 1.2, y: 5.0, w: 2.4, h: 0.75, fontSize: 16, align: 'center' });
    });
  }
  D.txt(s, '**63% of the electricity lift the robot.** The rest becomes heat, and this heat decided which gear we could take.', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Step 5: which motor would you buy?',
    null,
    `STEP 5, QUESTION (4 min)
Three motors with a similar price. The numbers are invented, but typical. Give the class three minutes in pairs. The robot needs 4.1 Nm and 10 rad/s at each wheel, for ever.

Remind them of the rules: torque at the wheel = torque of the motor x ratio x efficiency. Torque that the motor needs = 4.08 / (ratio x efficiency). On the torque-speed line the speed falls with the load: speed = speed without load x (1 - needed torque / stall torque). Speed of the wheel = speed of the motor / ratio.

Do not show the next slide before two or three pairs have given an answer with a reason.`,
  );
  const cat = [
    ['', 'Motor A', 'Motor B', 'Motor C'],
    ['**The advertisement says**', '“35 Nm!”', '“120 watts”', '“quiet and smooth”'],
    ['**Continuous torque of the motor**', '0.05 Nm', '0.20 Nm', '0.60 Nm'],
    ['**Stall torque of the motor**', '0.5 Nm', '1.0 Nm', '3.0 Nm'],
    ['**Speed without load, at 24 V**', '1,000 rad/s', '480 rad/s', '250 rad/s'],
    ['**Gear and efficiency**', '100 : 1, 70%', '30 : 1, 80%', '10 : 1, 90%'],
    ['**Weight with gear**', '0.4 kg', '0.9 kg', '1.6 kg'],
  ];
  D.table(s, cat, { x: 0.6, y: 1.4, w: 12.13, colW: [3.73, 2.8, 2.8, 2.8], fs: 18, rowH: [0.46, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55] });
  D.txt(s, ['Our robot needs **4.1 Nm and 10 rad/s** at each wheel.', 'Calculate for each motor: the continuous torque at the wheel (torque × ratio × efficiency), and the speed at the wheel **on the ramp**, from its torque-speed line.'], { x: 0.6, y: 5.32, w: 12.1, h: 1.25, fontSize: 18, paraSpaceAfter: 4 });
  src(s, 'The three motors are invented for this exercise.');

  s = D.slide(
    'Title only',
    'Step 5: B fits, and C fits differently',
    null,
    `STEP 5, ANSWER (3 min)
A: at the wheel 0.05 x 100 x 0.7 = 3.5 Nm continuous. Not enough. The 35 Nm of the advertisement are the stall torque. On the ramp the motor needs 4.08 / 70 = 0.058 Nm. Speed: 1,000 x (1 - 0.058 / 0.5) / 100 = 8.8 rad/s. Also not enough.
B: 0.2 x 30 x 0.8 = 4.8 Nm. On the ramp 0.17 Nm: 480 x (1 - 0.17 / 1.0) / 30 = 13.3 rad/s. This is our motor. Little reserve.
C: 0.6 x 10 x 0.9 = 5.4 Nm. On the ramp 0.453 Nm: 250 x (1 - 0.453 / 3.0) / 10 = 21.2 rad/s. A bit more reserve.

With the almost empty battery, 21 V, the three speeds are 7.5, 11.2 and 18.0 rad/s. B and C still fit.

WHY BOTH AT ONCE? The largest torque and the largest speed of a motor belong to different points of its line. So we check the speed at the torque that is needed.

C is heavier. Its small ratio can make the robot easier to push by hand, for example when the battery is empty. But that depends on two more numbers, and the table has neither of them: the inertia of the rotor and the friction. Motor C is larger, so its rotor is probably heavier, too. Ask the seller, or push one and measure.

So B or C, depending on what else you want. A good answer names the reason.

WHAT ELSE TO LOOK FOR IN THE DATA SHEET: which voltage are the values valid for? At which temperature? With a cooling plate or free in the air? Is the gear included?`,
  );
  D.table(
    s,
    [
      ['At each wheel', 'Motor A', 'Motor B', 'Motor C'],
      ['**Continuous torque** (needed: 4.1 Nm)', '[[a|3.5 Nm]]', '4.8 Nm', '5.4 Nm'],
      ['**Speed on the ramp, at 24 V** (needed: 10 rad/s)', '[[a|8.8 rad/s]]', '13.3 rad/s', '21.2 rad/s'],
      ['**For our robot**', 'Too weak and too slow', 'Fits, with little reserve', 'Fits. Heavier, with a small ratio'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.73, 2.8, 2.8, 2.8], fs: 18, rowH: [0.48, 0.75, 0.75, 0.85] },
  );
  D.txt(
    s,
    ['**“35 Nm” was the stall torque behind the gear.** The motor can give it only for a moment, and only at rest.', 'Ask the seller: for how long? At which voltage? At the motor or behind the gear?'],
    { x: 0.6, y: 4.75, w: 12.1, h: 1.2, fontSize: 19, paraSpaceAfter: 6 },
  );
  D.deeper(s, 'A4.G2', 'Reading a data sheet');
  src(s, 'The three motors are invented for this exercise.');

  s = D.slide(
    'Title only',
    'Six frequent mistakes',
    null,
    `MISTAKES (3 min)
Read the left column and let the students explain why it is a mistake.

1. The stall torque is in the title of many online shops.
2. The arm does not move, so it does no work in the sense of physics. But current is needed all the time, and it makes heat. A gear with much friction helps to hold.
3. An arm stretched out needs the greatest torque. The motor of the wrist must be carried by the elbow, the motors of wrist and elbow by the shoulder. So begin at the hand and calculate towards the base.
4. Seven lithium cells give 29 V when full and 21 V when almost empty. The robot must also climb in the evening.
5. To reach 1 m/s in one second our robot needs 40 N more, half as much as the ramp.
6. Emergency stops, falls and collisions break teeth. The gear has its own highest torque in the data sheet.

A good habit: a small table in the project report with the columns "needed", "available", "reserve in percent".`,
  );
  D.table(
    s,
    [
      ['Mistake', 'Better'],
      ['Comparing the stall torques of two motors', 'Compare the torques that they can give for ever'],
      ['“The arm only holds the weight, so it needs no power”', 'Holding needs current and makes heat. Use a brake or a counterweight'],
      ['Calculating with the arm in a comfortable position', 'Take the worst one: stretched out, fully loaded, with all motors on it'],
      ['Calculating with a full battery', 'Take the voltage of the almost empty battery'],
      ['Forgetting to accelerate', 'Force = part of the weight along the ramp + mass × acceleration'],
      ['Forgetting the limit of the gear', 'Hits break teeth. The data sheet names the highest torque'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.5, 6.63], fs: 17.5, rowH: [0.46, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**Write three columns into every design:** needed, available, reserve.', { x: 0.6, y: 5.9, w: 12.1, h: 0.45, fontSize: 18 });

  // ════════════════════════════════════════════════ EXERCISE AND WRAP-UP
  D.section('Exercise and wrap-up', 'A4');

  // picture made by A4/A4_part1_more_figures.py, part "startpicture"
  s = D.slide(
    'Text left',
    'This week in simulation: climb the ramp',
    [
      'The robot of this lecture stands in front of its ramp with 20 kg of load and **gear 10**.',
      '**1.** Unzip A4_1_climb_the_ramp.zip. **Write down your guess first:** does the robot arrive with gear 10?',
      '**2.** Open worlds/ramp.wbt in Webots. This run starts by itself, and a **control panel** opens in your browser.',
      '**3.** Choose another gear, in the panel or as GEAR in climb.py.',
      '**4.** Find the ratios that arrive, and look at their speed. Then compare with our window.',
    ],
    `THE EXERCISE (2 min)
The picture shows two runs a moment after the start: above gear 10, below gear 30. Do not tell what happens next. The recording comes after the predictions. The first run is experiment 1, and it starts as soon as the world is open. So the guess must be on paper before that.

The three curves of each motor: speed, current, temperature. Red line: 125 degrees, the driver switches the motor off.

The motor is three lines of Python in the program: current from voltage and back-EMF, torque from the current. The students can read the formulas of today in the code. Webots then calculates the movement of the robot.

Nothing is collected and nothing is graded.

One more line follows in the program: when the wheel turns the motor, for example when the robot slips back, the friction in the gear helps to brake. Then the torque at the wheel is divided by the efficiency, not multiplied (A4.G9).

What the simulation simplifies: the rotor is a disc on the axle. Its inertia is the ratio squared times the inertia of the rotor, times 0.8, because the torque that speeds up the rotor does not go through the gear. This is right while the motor drives. When the robot rolls back, the disc should be heavier; the simulation leaves this out. A second model without Webots (A4_part1_check_ramp_model.py) gives the same outcome of all 13 runs, times within 0.15 s, and the current on the ramp within 0.1 A, with one exception: gear 20 with 2 m/s has 4.8 A there and 5.1 A in Webots. The total heat is 4 to 14 percent lower there for the gears that arrive, because its tyres are simpler and need less current at the start. The exercise leaves out iron losses and the friction of the bearings, and the current limit of a real driver. The motor has only one temperature, that of the winding.

Please open the exercise once on your own computer before the lecture.`,
  );
  await H.fig(s, A + 'A4_part1_simulation_start.png', 'Two equal robots with gear 10 and gear 30 stand in front of a ramp, below them the empty charts of speed, current and temperature');
  D.code(s, 'motor_speed = GEAR * wheel_speed\ncurrent = (voltage - K * motor_speed) / RESISTANCE\ntorque_at_wheel = K * current * GEAR * EFFICIENCY', 5.7, 5.55, 7.03, 1.12, 14);

  // picture: A4_panel_pictures.py, part1
  s = D.slide(
    'Text left wide',
    'The control panel: four numbers',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'It draws the temperature of the wire. Each finished run puts one mark on a map: its gear, its hottest temperature, and its speed on the ramp.',
      'Under **Your own values** you can change the four numbers yourself. They also stand at the top of the program **climb.py**.',
    ],
    `THE PANEL (2 min)
Show it once live, after the class has written down its guess for experiment 1: the run with gear 10 starts as soon as the world is open. Then show a gear that is in none of the six experiments, for example 25 under "Your own values", and wait for the result line. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

"Fast" at the top runs the simulation faster than real time.

THE PROGRAM: controllers/climb/climb.py. The four values at the top have the same names as in the table on this slide. Whoever prefers the program changes them there, saves the file, and loads the world again. The panel never changes the file.

THE MAP below the temperature curve shows only runs with the same speed, load and battery. A green dot arrived, and the number beside it is its speed on the ramp in m/s. A red cross did not arrive. A dot alone does not say that the gear lies in the window of A4.4: gear 100 arrives, but with 0.46 m/s.`,
  );
  D.table(
    s,
    [
      ['In climb.py', 'Start value', 'What it is'],
      ['**GEAR**', '10', 'Motor turns for one turn of the wheel'],
      ['**SPEED**', '1.0 m/s', 'The speed that we want'],
      ['**LOAD**', '20 kg', 'The robot itself weighs 20 kg, too'],
      ['**BATTERY**', '24 V', 'Highest voltage at the motor'],
    ],
    { x: 0.6, y: 4.0, w: 6.1, colW: [1.35, 1.2, 3.55], fs: 14.5, rowH: 0.46 },
  );
  await D.fit(s, A + 'A4_part1_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks whether the robot arrives at the top with gear 10, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `EXPERIMENTS (2 min)
The numbers are the same in the README, in the control panel and here.

Let the students write their predictions down before they open the world, because the run with gear 10 starts by itself. For the other experiments the panel asks before each run. The results are on the next slides; show them in the next lecture, or at the end of the exercise.

In the control panel an experiment is chosen from a list. In the program the same values stand at the top of climb.py: GEAR, SPEED, LOAD, BATTERY. Set the other values back after each experiment.

The panel has two more tasks. Number 7: find the window with your own gears. Number 8: add an I part to climb.py, so that the robot keeps the speed that we ordered.

LOAD = 60 means 60 kg of load and 20 kg of robot: 80 kg, twice the total mass of before.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Setting', 'Think first'],
      ['**1**', 'As delivered: gear 10', 'Does the robot arrive?'],
      ['**2**', 'Gear 5', 'What happens at the foot of the ramp?'],
      ['**3**', 'Gear 30, then gear 100', 'Which one is faster? Which one stays cooler?'],
      ['**4**', 'Speed 2 m/s, with gear 30, 20 and 15', 'Which of the three is the fastest? What does it cost?'],
      ['**5**', 'Gear 30, speed 1 m/s, load 20 kg, then 60 kg', 'Twice the total mass: how much more heat?'],
      ['**6**', 'Gear 40, load 20 kg, battery 24 V, then 18 V', 'What does a weak battery take away: force or speed?'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.7, 4.9, 5.53], fs: 18, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '**7  Find the window:** which gears arrive, which ones almost keep 1 m/s, and which one would you buy?', { x: 0.6, y: 5.95, w: 12.1, h: 0.45, fontSize: 18 });

  // recording made by A4/A4_part1_pictures_chart_data_and_recording.py, part "ex"
  s = D.slide(
    'Text left',
    'Two runs: gear 10 and gear 30',
    [
      '**Gear 10:** on the ramp the motor needs 10.2 A, as calculated. After 5.5 s the winding has 125 °C. The driver switches off, and the robot rolls back.',
      '**Gear 30:** 3.4 A, again as calculated. The robot is at the top after 5.9 s, and the winding has 41 °C.',
      'We ordered 1 m/s. On the ramp the robot drives with 0.65 m/s in the first run and with 0.96 m/s in the second.',
    ],
    `THE RECORDING (2 min)
Two recordings at about the real speed.

WHY NOT 1 m/s? The program gives the voltage for the wanted speed without load, and a P controller adds a part for the error. So there is torque only when there is an error between the wanted and the real speed (A2.5). With gear 10 the motor needs much current, so the error is large. An I part would remove it. This is number 8 in the control panel. With our own I part gear 30 climbs with 1.00 m/s and arrives after 5.7 s. For gear 10 it is no help: the motor is too hot after 4.8 s.

Values measured in Webots R2027a, December 2026.`,
  );
  await H.fig(s, G + 'A4_part1_slide38_simulation_ex1.gif', 'Recording: the robot with gear 10 gets too hot and rolls back, with gear 30 it reaches the top');
  key(s, 'The window counts for the speed that you want. **A simple controller needs an error to push**, so it stays below that speed.', 5.6, 1.0);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
All values measured in Webots R2027a with the exercise world, repeated in December 2026.

1. Gear 10 passes half of the ramp with about 10 A. After 5.5 s the winding has 125 degrees and the driver switches off.
2. Gear 5 is even worse. The ramp needs 20.4 A, the program gives 14.6 A at rest. The robot comes 0.4 m up the ramp and stops after 2.9 s. Then it stands still: 14.6 A are too little to climb, and the friction in the gear keeps it from slipping back. The motor is blocked, and all its electricity becomes heat. After 4.2 s the winding is too hot, the driver switches off, and the robot rolls back.
3. Gear 30: 5.9 s, 41 degrees. Gear 100: 12.2 s, 28 degrees.
4. We ordered 2 m/s. Gears 15 and 20 need 3.2 and 3.3 s, but the winding reaches 71 and 53 degrees. Gear 30 needs 4.2 s. On the ramp none of them drives with 2 m/s: 1.84, 1.79 and 1.33 m/s. So the best gear depends on the speed that is wanted.
5. Heat in the wires: 594 instead of 180 joules, 3.3 times as much. In each second of the climb it is four times as much, but a part of the heat comes from starting and from the flat part.
6. With 18 V and gear 40 the robot needs 7.3 instead of 5.8 s. The ramp needs the same current as before, so this run loses only speed. The greatest torque of the motor at rest falls too, by a quarter, but the ramp does not need it. With gear 30 one hardly notices the weak battery (6.0 s).

Ask: "Which gear would you buy, and why not the fastest one?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Time to the top', 'Hottest', 'What it shows'],
      ['**1**  Gear 10', 'too hot after 5.5 s', '125 °C', 'Strong, but only for some seconds'],
      ['**2**  Gear 5', 'too hot after 4.2 s', '125 °C', 'Stands on the ramp, the motor is blocked'],
      ['**3**  Gear 30, then 100', '5.9 s, 12.2 s', '41 °C, 28 °C', 'A large ratio is cool and slow'],
      ['**4**  2 m/s, gear 30, 20, 15', '4.2 s, 3.3 s, 3.2 s', '39, 53, 71 °C', 'The best gear depends on the speed you want'],
      ['**5**  Gear 30, load 60 kg', '6.1 s', '78 °C', 'Twice the mass, 3.3 times the heat'],
      ['**6**  Gear 40, 18 V', '7.3 s instead of 5.8 s', '34 °C', 'Less voltage: the same current, less speed'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.3, 2.9, 1.9, 4.03], fs: 17, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**Gear 10 was strong enough for five seconds.** A longer ramp needs a larger gear.', { x: 0.6, y: 5.85, w: 12.1, h: 0.45, fontSize: 19 });
  src(s, 'Measured with the exercise in Webots R2027a, December 2026.');

  s = D.slide(
    'Text left',
    'The window, found by the simulation',
    [
      'Each column is one run on the ramp of the exercise. On the left the motor gets hot. On the right the robot gets slow.',
      'Our calculation said 26 to 42. It asks for **1 m/s, on a ramp without an end**. The charts ask only: does the robot arrive on these 4 metres?',
      'So gear 15 arrives, too: at the top its motor is not too hot yet. And gear 100 arrives, but it climbs with only 0.46 m/s.',
      '**Both are right.** They answer two different questions.',
    ],
    `THE RESULT AS A CHART (2 min)
Values of the exercise, Webots R2027a:
Gear 15: 81 degrees, 6.5 s, 0.84 m/s on the ramp. 20: 58, 6.1 s, 0.91. 25: 47, 6.0 s, 0.94. 30: 41, 5.9 s, 0.96. 40: 35, 5.8 s, 0.98. 45: 33, 5.9 s, 0.95. 50: 32, 6.4 s, 0.86. 60: 31, 7.6 s, 0.73. 100: 28, 12.2 s, 0.46. Gear 10 reaches 125 degrees and never arrives, so it is not in the charts. The map in the control panel shows the same picture with the runs of the students (number 7).

THE TWO EDGES ARE DIFFERENT. The lower one, 26, comes from heat, and heat needs time. On an endless ramp gear 20 reaches 187 degrees (too hot), gear 30 stays at 97. The upper one, 42, comes from the voltage and from the speed that we ordered. It does not depend on the length of the ramp: above 42 the robot stays below 1 m/s with this battery on every ramp of 12 degrees. If less speed is enough, a larger ratio is allowed.

Between 25 and 40 hardly anything changes. A good design sits in the middle of such a flat region. If the load or the battery changes a little, nothing bad happens.

A NICE DISCUSSION: a test that is too short is a frequent mistake in machine learning too. A program walks for 10 seconds in the simulation, and falls after a minute on the robot.`,
  );
  {
    const g = ['15', '20', '25', '30', '40', '60', '100'];
    const o = { dir: 'col', fs: 14, xt: 'Gear ratio' };
    bars(s, 'Hottest temperature of the winding (°C)', g, [81, 58, 47, 41, 35, 31, 28], 5.7, 1.3, 7.03, 2.6, { ...o, col: HX.a, hi: 98, fmt: '0', alt: 'Columns: 81 degrees with gear 15 down to 28 degrees with gear 100' });
    bars(s, 'Time to the top (seconds)', g, [6.5, 6.1, 6.0, 5.9, 5.8, 7.6, 12.2], 5.7, 3.95, 7.03, 2.6, { ...o, col: HX.s, hi: 14.5, fmt: '0.0', alt: 'Columns: 6.5 seconds with gear 15, 5.8 with gear 40, 12.2 with gear 100' });
  }
  src(s, 'Measured with the exercise in Webots R2027a, December 2026.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask four students to say the sentences in their own words.

The sentence above all others: current makes torque, and its square makes heat.

NEXT, part 2: what if the robot has to be gentle? Motors that feel, springs inside the joints, muscles of air, hands, and machines that walk without any computer.`,
  );
  H.takeaway(
    s,
    [
      ['A4.1', 'Current makes torque, speed makes voltage, and the square of the current makes heat. Heat decides what a motor can do for ever.', X.A],
      ['A4.2', 'A driver switches fully on or off, thousands of times per second. With field-oriented control the program orders a torque and gets it.', X.T],
      ['A4.3', 'A gear gives up speed for torque. A large ratio makes a joint strong, but also heavy: the rotor counts with the square of the ratio.', X.S],
      ['A4.4', 'Start at the wheel. Torque and speed give a window for the gear. Then check the heat of the whole day and the reserve.', X.G],
    ],
    1.1,
    1.25,
  );

  H.quiz(
    [
      {
        name: 'motors and drivers',
        ask: [
          'A motor for 24 V has a winding of 1.2 Ω. Which current flows when it is blocked? How much heat is that?',
          'A joint needs three times the torque. How much more heat does the same motor make?',
          'What do the brushes do in a brushed motor? Who does this work in a brushless one?',
          'The duty cycle is 0.25 at 24 V. Which voltage does the motor feel? Why does it not jerk?',
        ],
      },
      {
        name: 'gears and choosing',
        ask: [
          'A planetary gear has 12 teeth on the sun and 60 on the ring. The ring stands still. What is its ratio?',
          'Why is it so hard to push an arm with a gear of 100 : 1 by hand?',
          'An arm works well when it moves up. When it moves down quickly, the laboratory power supply switches off. Why?',
          'An arm holds 10 kg at 0.5 m. The motor can give 0.4 Nm for ever, the gear has 80%. Which ratio do you need at least?',
        ],
      },
    ],
    [
      '24 V / 1.2 Ω = **20 A**. Heat: 20² × 1.2 = **480 W**, a small stove.',
      'Three times the current, so **nine times** the heat.',
      'They change the direction of the current at the right angle. In a brushless motor the **driver** does it.',
      '0.25 × 24 V = **6 V**. The winding is a coil: its current can only change gradually.',
      '1 + 60 / 12 = **6**.',
      'The hand must also speed up the rotor, which counts 100 × 100 times. The friction adds to that.',
      'The motor works as a generator. The supply cannot take the energy, and its voltage rises.',
      '10 × 9.81 × 0.5 = 49 Nm. Divided by 0.4 × 0.8: at least 153.3 : 1, for example **154 : 1**, without the weight of the arm.',
    ],
    `ANSWERS (4 min)
1. 24 V / 1.2 ohm = 20 A. Heat: 20 x 20 x 1.2 = 480 W. A small stove.
2. Three times the torque needs three times the current: nine times the heat.
3. They change the direction of the current in the coils at the right angle. In a brushless motor the driver does it with electronic switches, and it must know the angle of the rotor.
4. 0.25 x 24 = 6 V. The winding is a coil, and in a coil the current can only change gradually.
5. 1 + 60/12 = 6.
6. Friction and inertia. Seen from outside, the friction of the motor is multiplied by 100, and the gear adds its own. To speed the arm up, the hand must also speed up the rotor, and its inertia counts with the square of the ratio: 100 x 100 = 10,000 times.
7. The motor works as a generator. The energy goes back to the supply. The supply cannot take it, the voltage rises, and it switches off. A battery that may be charged, or a brake resistor, helps.
8. Force = 10 x 9.81 = 98 N, torque 98 x 0.5 = 49 Nm. Divided by 0.4 x 0.8 = 153.3. So the ratio must be at least 153.3 : 1. We round up: 154 : 1 is a possible answer. This is without the weight of the arm and without a reserve.`,
  );

  D.terms(
    [
      ['Force', 'A push or a pull, in newtons (N). 100 g weigh about 1 N.', 'A4.1'],
      ['Torque', 'The turning effect of a force: force times the length of the lever, in newton metres (Nm).', 'A4.1'],
      ['Current', 'The flow of electricity through a wire, in amperes (A). The voltage, in volts (V), pushes it.', 'A4.1'],
      ['Torque constant K', 'How many newton metres a motor makes from one ampere. The same number links speed and back-EMF.', 'A4.1'],
      ['Rotor', 'The part of a motor that turns.', 'A4.1'],
      ['Brushed motor', 'A motor in which sliding pieces of carbon switch the current mechanically.', 'A4.1'],
      ['Commutation', 'Changing the direction of the current in the coils at the right angle of the rotor.', 'A4.1'],
      ['Back-EMF', 'The voltage that a turning motor makes itself. It works against the battery and grows with speed.', 'A4.1'],
      ['Stall torque', 'The torque of a blocked motor at full voltage. Only for a moment.', 'A4.1'],
      ['Continuous torque', 'The torque that a motor can give for hours without getting too hot. It belongs to the continuous current.', 'A4.1'],
      ['Brushless motor', 'A motor with magnets that turn and coils that stand still. Electronics switch the current.', 'A4.1'],
      ['Stepper motor', 'A motor that moves in small steps of equal size, usually without a sensor.', 'A4.1'],
      ['Servo', 'Motor, gear, angle sensor and controller in one box. It receives an angle.', 'A4.1'],
      ['Motor driver', 'Also called driver. The electronics between processor and motor. It switches a strong current with a weak signal.', 'A4.2'],
      ['Transistor', 'An electronic switch without moving parts.', 'A4.2'],
      ['H-bridge', 'Four switches that send the current through a motor in both directions.', 'A4.2'],
      ['Pulse width modulation', 'PWM: switching on and off very fast. The share of the time that is on sets the average voltage.', 'A4.2'],
      ['Duty cycle', 'The share of the time in which the switch is on, from 0 to 1.', 'A4.2'],
      ['Ripple', 'The small up and down of the current caused by switching.', 'A4.2'],
      ['Field-oriented control', 'FOC: controlling the three currents of a brushless motor as seen from the turning magnet.', 'A4.2'],
      ['Gear ratio', 'How many turns of the motor make one turn of the output.', 'A4.3'],
      ['Efficiency', 'The part of the power that remains after the losses.', 'A4.3'],
      ['Planetary gear', 'A gear with a sun in the centre, planets around it and a ring outside.', 'A4.3'],
      ['Strain wave gear', 'A gear with a thin steel cup that an oval bends. Large ratio, no gap between the teeth.', 'A4.3'],
      ['Cycloidal gear', 'A gear with a disc that wobbles inside a ring of pins.', 'A4.3'],
      ['Backlash', 'The gap between the teeth. When the direction changes, the output waits.', 'A4.3'],
      ['Reflected inertia', 'The resistance of the rotor against changes of speed, as felt behind the gear. It grows with the square of the ratio.', 'A4.3'],
      ['Backdrivable', 'Easy to turn from the output side, for example by hand.', 'A4.3'],
      ['Effective current', 'The constant current that would make the same heat (RMS current).', 'A4.4'],
      ['Power', 'Energy per second, in watts (W). Force times speed, or torque times speed of rotation.', 'A4.4'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'Motors and drivers', ids: ['hughes2019', 'xl430_manual', 'maxon_ec60', 'medinger2000', 'skuric2022', 'simplefoc_docs', 'rudin2022'] },
      { head: 'Gears', ids: ['garcia2020', 'maxon_gp42', 'harmonicdrive_gears', 'musser1959', 'nasa_lrv', 'nabtesco_cycloidal', 'wensing2017'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures and animations. The gears are drawn from the real shapes of the teeth',
          'The delivery robot, its motor and the three motors of step 5 are invented. The numbers are typical',
          'Exercise world: Webots R2027a, Cyberbotics',
        ],
      },
      { head: 'Go deeper', ids: ['mujoco_dcmotor', 'park1929', 'vanderbroeck1988', 'harnefors1998', 'jeong1991', 'wang2015', 'wensing2017', 'pasch1984', 'roos2006'] },
      { head: 'To read next', ids: [['lynch2017', 'Free PDF from the authors. Chapter 8.9: motors, gears and friction'], ['corke2023', 'The chapter on the control of joints'], ['katz_driver', 'Open hardware of a robot dog']] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or on the page of the maker.

Figures and animations were drawn, simulated or rendered for this course.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A4.G1', 'The torque-speed line, derived', 'Two equations, power, efficiency, time constants'],
      ['A4.G2', 'Reading a real data sheet', 'Line by line, and three names for one constant'],
      ['A4.G3', 'Heat in detail', 'Hot copper, housing, and what else can fail'],
      ['A4.G4', 'Inside the driver', 'Ripple, dead time, energy that comes back'],
      ['A4.G5', 'Field-oriented control', 'Clarke, Park, the loop, gains, limits'],
      ['A4.G6', 'Why the torque trembles', 'Six-step control and cogging'],
      ['A4.G7', 'Reflected inertia and the best ratio', 'Derivation, fastest start, armature'],
      ['A4.G8', 'Where gear ratios come from', 'Willis equation, difference of teeth'],
      ['A4.G9', 'Efficiency and back-driving', 'Losses per stage, self-locking, measured values'],
      ['A4.G10', 'Sizing with a load cycle', 'Six phases, and why the RMS rule is not enough'],
    ],
    `GO DEEPER
Ten items for readers who choose, drive or control motors. They need derivatives, square roots and, for A4.G5, rotation matrices (A0, A2).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide. Part 2 of A4 continues with A4.G11.`,
  );

  // ──────────────── G1
  s = D.deep(
    'A4.G1',
    'Text left',
    'Two equations describe a DC motor',
    [
      'This item derives the line of the data sheet and tells how fast a motor can react.',
      '**Electrical:** the voltage U feeds the resistance R, the inductance L of the winding, and the back-EMF Kω.',
      '**Mechanical:** the torque KI drives the load, covers friction and speeds up the rotor with inertia J.',
      'Why the same K in both? The back-EMF takes the electrical power K·ω·I, and the shaft gives the mechanical power K·I·ω. Energy is conserved, so they are equal.',
    ],
    `EQUATIONS
Setting both derivatives to zero gives the steady state: I = (U - K w) / R and T = K I, which is the straight line on the next slide.

K in Nm/A and K in V per rad/s have the same number only in SI units. In data sheets the two often stand in different units, see A4.G2.

A brushless motor with FOC follows equations of the same form for its q axis, with a cross term (A4.G5). The numbers need care: with phase values that keep the amplitude, the torque is 3/2 p lambda x i_q and the back-EMF p lambda x speed, so the two constants differ by the factor 3/2. The power is 3/2 u_q i_q, and energy is conserved again.

Limits of the model: iron saturates at high current (K falls), iron losses grow with speed, brushes have a voltage drop of their own, R grows with temperature (A4.G3).

MuJoCo has an actuator that uses this model, with a document that derives it.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A4_part1_eq_g1u', 5.9, 1.35, { fs: 24, w: 6.6, h: 1.35 });
  D.card(s, 5.7, 2.85, 7.03, 1.35);
  D.eq(s, 'A4_part1_eq_g1t', 5.9, 2.85, { fs: 24, w: 6.6, h: 1.35 });
  D.table(
    s,
    [
      ['Our motor', 'Value'],
      ['R, L', '1.2 Ω, 1.2 mH'],
      ['K', '0.05 Nm/A = 0.05 V per rad/s'],
      ['J', '5 · 10⁻⁵ kg m²'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [2.2, 4.83], fs: 16, rowH: 0.45 },
  );
  src(s, `${cites('lynch2017', 'mujoco_dcmotor')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G1',
    'Text left',
    'The line, its power and its efficiency',
    [
      'At constant speed and current the derivatives are zero. What remains is a line with the slope −K²/R.',
      '**Power** Tω is a parabola. Its top is at half of the no-load speed: 120 W without friction, 118 W with it. There about half of the electricity becomes heat.',
      '**Efficiency** is best far to the right. Friction needs a small current I₀ even without load. With I₀ = 0.2 A the best value is 81%, at 4,100 turns per minute.',
    ],
    `POWER AND EFFICIENCY
Without friction the efficiency would be K w / U, a straight line up to 100 percent at the no-load speed. The friction pulls it down to zero at the right end.

Maximum of the efficiency: write efficiency = (I - I0)(U - R I) / (U I), set the derivative to zero: I = sqrt(I0 x I_stall) = sqrt(0.2 x 20) = 2 A. Then efficiency = (1 - sqrt(I0 / I_stall))^2 = (1 - 0.1)^2 = 81 percent.

Our working point on the ramp: 3.4 A, 300 rad/s at 19.1 V. Without I0 the efficiency of the motor is 15 / 19.1 = 79 percent.

I0 = 0.2 A is an assumption for this chart, and both curves contain it: the power at the shaft is (K I - K I0) x speed. Its top is 117.6 W at 2,270 turns per minute, the speed without load is 4,540. The main slides and the exercise leave I0 out: 120 W at 2,290, and 4,580.

DESIGN RULE that follows: choose the gear so that the motor turns fast in normal work.`,
  );
  lines(s, Q.g1.rpm, [['Power (W)', Q.g1.P, 'k'], ['Efficiency (%)', Q.g1.eff, 'a']], 5.7, 1.3, 7.03, 3.75, {
    title: 'Power and efficiency at 24 volts', xt: 'Speed (turns per minute)', xu: 1000, xf: '#,##0', x1: 4600, lo: 0, hi: 120, unit: 30,
    alt: 'Two curves over speed: the power has its top of 118 watts at 2270 turns per minute, the efficiency its top of 81 percent at 4100',
  });
  D.card(s, 5.7, 5.2, 3.4, 1.25);
  D.eq(s, 'A4_part1_eq_g1line', 5.75, 5.2, { fs: 20, w: 3.3, h: 1.25 });
  D.card(s, 9.33, 5.2, 3.4, 1.25);
  D.eq(s, 'A4_part1_eq_g1eff', 9.38, 5.2, { fs: 17, w: 3.3, h: 1.25 });
  src(s, `Own calculation, I₀ assumed. ${cites('hughes2019')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G1',
    'Text left',
    'How fast can it react, and how good is it?',
    [
      'The two equations contain two time constants.',
      '**Electrical, L/R:** after this time the current has come 63% of the way to its new value. A torque controller needs extra voltage to be faster.',
      '**Mechanical, JR/K²:** the same for the speed of the free motor after a voltage step.',
      'The **motor constant** Kₘ = K/√R tells how much torque one watt of heat gives.',
    ],
    `TIME CONSTANTS AND MOTOR CONSTANT
Our motor: L/R = 1.0 ms, J R / K^2 = 5e-5 x 1.2 / 0.0025 = 24 ms. Km = 0.05 / sqrt(1.2) = 0.046 Nm per root watt.
maxon EC 60 flat (values of the data sheet): 0.188 / 0.307 = 0.61 ms; 1210 g cm2 x 0.307 / 0.0534^2 = 13 ms; Km = 0.096.

Heat P gives the torque T = Km x sqrt(P).

Winding a motor with thinner wire and more turns changes K and R together: K doubles, R becomes four times as large, Km stays. So the winding only fits the motor to a voltage. Torque per heat is decided by magnets, copper volume and size.

With current control the mechanical time constant loses its meaning, because the driver raises the voltage as needed. The acceleration is then limited by K x I_max / J.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'A4_part1_eq_g1tau', 5.8, 1.35, { fs: 19, w: 6.8, h: 1.45 });
  D.table(
    s,
    [
      ['', 'Our motor', 'maxon EC 60 flat'],
      ['**L/R**', '1.0 ms', '0.6 ms'],
      ['**JR/K²**', '24 ms', '13 ms'],
      ['**K/√R** (Nm per √W)', '0.046', '0.096'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [2.63, 2.0, 2.4], fs: 17, rowH: 0.52 },
  );
  key(s, 'More turns of thinner wire change K and R together. **K/√R stays the same**, so it compares motors fairly.', 5.35, 1.1, 16.5);
  src(s, `Right column calculated from the data sheet: ${cites('maxon_ec60')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G2
  s = D.deep(
    'A4.G2',
    'Text left',
    'A data sheet, line by line',
    [
      'This item shows which lines of a data sheet you need, with a real brushless motor.',
      'Start with the **nominal torque**. That is the continuous one, valid at 25 °C and with the cooling of the maker.',
      'The stall torque is 15 times as large. It says nothing about daily work.',
      'Check the numbers: 24 V / 0.307 Ω = 78 A, and 78 A × 0.0534 Nm/A = 4.2 Nm.',
    ],
    `DATA SHEET
maxon EC 60 flat, 24 V, part number 411678, values on the product page in December 2026 (the page says that this version can no longer be ordered).

Checks: 24 V / 0.307 ohm = 78.2 A. 78.2 x 0.0534 = 4.18 Nm. 24 V x 179 rpm/V = 4,300 rpm, a little less with friction: 4,240. 4.18 / 0.28 = 15.

In the operating range diagram of such a sheet, the area for continuous work ends at the nominal torque. The area to the right is for short overload.

Thermal lines: winding to housing 3.8 K/W, housing to air 2.49 K/W with the maker's mounting. With a plastic holder the second number gets much worse. A4.G3 uses these lines.

Our invented motor has a similar K (0.05) and a similar continuous torque (0.2 Nm), but a rotor with less than half of the inertia and a higher resistance.`,
  );
  D.table(
    s,
    [
      ['Line', 'EC 60 flat, 24 V', 'What it is for'],
      ['No-load speed', '4,240 rpm', 'Largest gear ratio'],
      ['**Nominal torque**', '**0.28 Nm at 5.4 A**', 'Smallest gear ratio'],
      ['Stall torque', '4.18 Nm at 78 A', 'Short peaks'],
      ['Torque constant', '53.4 mNm/A', 'From current to torque'],
      ['Resistance', '0.307 Ω', 'Heat'],
      ['Rotor inertia', '1,210 g cm²', 'Reflected inertia'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.95, 2.53, 2.55], fs: 15.5, rowH: [0.45, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'First question for every number: **for how long, and at which temperature?**', 5.6, 0.85);
  src(s, `${cites('maxon_ec60')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G2',
    'Text left',
    'One constant, three names, and a factor of 1.15',
    [
      '**Kₜ** in Nm/A and **Kₑ** in V per rad/s are the same number in SI units. **KV** in rpm/V is the inverse in other units.',
      'A hobby motor with “1000 KV” has K = 0.0095 Nm/A. The V stands for volt, not for kilovolt.',
      'With three wires, ask how voltage and current were counted. With the first value of the table instead of the second, the torque is 13% too small.',
    ],
    `UNITS AND CONVENTIONS
60 / (2 pi x 179) = 0.0533: the two lines of the data sheet agree.

For a motor with wave-shaped back-EMF, p pole pairs and flux linkage lambda:
Voltage between two wires, amplitude per rad/s: sqrt(3) p lambda.
Torque per ampere of phase amplitude (the i_q of most FOC programs with the amplitude-invariant transform): 1.5 p lambda.
Ratio: 1.5 / sqrt(3) = 0.866, the inverse is 1.155. A program that calculates current = torque / K with the first value orders 0.866 of the current that is needed: 13 percent too little torque. Correct by the factor 1.155.

With RMS currents another factor of sqrt(2) appears, with the power-invariant transform sqrt(3/2).

Reliable method: measure. Turn the motor with a drill at a known speed, and look at the voltage between two wires with an oscilloscope. For this the motor is clamped, its wires go only to the oscilloscope, and hands, hair and sleeves stay away from the drill and the shaft. Or let the motor hold a known weight on a lever, and read the current from the driver. Then a stop stands just below the weight, and nobody has a hand or a foot under it.

K_t measured at high current is smaller than K_e, because the iron saturates.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A4_part1_eq_g2kv', 5.9, 1.35, { fs: 21, w: 6.6, h: 1.35 });
  D.table(
    s,
    [
      ['How K was measured', 'Factor'],
      ['Voltage between two wires, amplitude', '1'],
      ['Torque per ampere, amplitude of one phase (FOC)', '0.87'],
      ['Torque per ampere, RMS of one phase', '1.22'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [5.33, 1.7], fs: 16.5, rowH: 0.5 },
  );
  key(s, 'Torque wrong by such a factor? **Check the convention** before the hardware.', 5.2, 1.1);
  src(s, `For wave-shaped back-EMF. ${cites('mujoco_dcmotor', 'hughes2019')}. Factors: own calculation.`, 5.7, 6.55, 7.03);

  // ──────────────── G3
  s = D.deep(
    'A4.G3',
    'Text left',
    'Hot copper has more resistance',
    [
      'This item makes the heat model good enough for a real design.',
      'The winding is one body with heat capacity C. It loses heat through the thermal resistance Rₜₕ.',
      'Copper gains 0.39% of resistance per degree. From 25 to 125 °C that is **39%**.',
      'We use 1.2 Ω, the value of the **hot** winding. Cold it has 0.86 Ω, and blocked at 24 V it takes 28 A for a moment. If 1.2 Ω were the cold value, 4 A would end at 188 °C, and only 3.3 A would be allowed.',
    ],
    `ONE BODY, GROWING RESISTANCE
Our motor: C = 5 J/K, R_th = 5.2 K/W, time constant 26 s.

R25 = 1.2 / 1.39 = 0.863 ohm. Two different experiments: the table holds the CURRENT constant, as a driver with a current loop does. A cold blocked motor directly at 24 V takes 24 / 0.863 = 27.8 A and gives 1.39 Nm; both fall as it warms up. The main slides and the exercise use 1.2 ohm all the time, so their stall current is 20 A.
Time to 125 °C with growing resistance: 6 A 18 s (instead of 15 s), 10 A 5.4 s (4.5), 20 A 1.25 s (1.06). The simple model of the main slides is on the safe side by 15 to 20 percent.

If 1.2 ohm were the value at 25 °C: end temperature = 25 + I²R R_th / (1 - 0.0039 I² R R_th) = 188 °C at 4 A. The continuous current is then sqrt(100 / (5.2 x 1.2 x 1.39)) = 3.395 A. An allowed current is rounded down: 3.3 A.

There is a runaway: when 0.0039 x I² x R25 x R_th reaches 1, no end temperature exists any more.

MEASURE IT: resistance is a thermometer. Many drivers estimate the winding temperature from voltage and current at standstill.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.4);
  D.eq(s, 'A4_part1_eq_g3ode', 5.9, 1.35, { fs: 22, w: 6.6, h: 1.4 });
  D.card(s, 5.7, 2.9, 7.03, 0.95);
  D.eq(s, 'A4_part1_eq_g3r', 5.9, 2.9, { fs: 20, w: 6.6, h: 0.95 });
  D.table(
    s,
    [
      ['Time to 125 °C', 'Constant 1.2 Ω', 'Resistance grows'],
      ['6 A', '15 s', '18 s'],
      ['10 A', '4.5 s', '5.4 s'],
      ['20 A', '1.1 s', '1.2 s'],
    ],
    { x: 5.7, y: 4.1, w: 7.03, colW: [2.2, 2.4, 2.43], fs: 16.5, rowH: 0.48 },
  );
  src(s, `${cites('mujoco_dcmotor')}. Own calculation with constant current.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G3',
    'Text left',
    'The housing warms up slowly',
    [
      'A real motor has at least two bodies. The winding is small and warms up in seconds. The housing is heavy and needs minutes.',
      'In the chart both models have the same total resistance to the air. With 6 A one body reaches 125 °C after 15 s, two bodies after 143 s. Two things help: the housing, and a heavier winding. With the light winding of the first model it would be 101 s.',
      'So a short overload is less dangerous than the simple model says. But a motor that has worked for an hour starts from a warm housing and has **much less reserve**.',
    ],
    `TWO BODIES
Winding to housing 1.7 K/W, housing to air 3.5 K/W, together 5.2 K/W as before. Winding 15.3 J/K (about 40 g of copper) instead of 5 J/K. We chose it so that the winding against the housing has the same time constant as the simple model, 26 s. With 5 J/K and the same housing, 6 A reach 125 °C after 101 s. Housing 120 J/K, time constant 420 s. The numbers are invented for the comparison.

10 A: two bodies reach 125 °C after 17 s, one body after 4.5 s.

REAL MOTOR (maxon EC 60 flat): winding to housing 3.8 K/W, time constant 40 s; housing to air 2.49 K/W, time constant 90 s; winding at most 125 °C.

The simple model of the exercise puts all the resistance behind a very small mass, about 13 g of copper. It is pessimistic for short overloads, and that is good for a first design.

COOLING HELPS MOST at the housing: bolting the motor to an aluminium frame changes the 3.5 K/W, not the 1.7 K/W. The part between winding and housing is decided by the maker.`,
  );
  lines(s, Q.g3.t, [['Winding, one body', Q.g3.one, 'p'], ['Winding, two bodies', Q.g3.w, 'a'], ['Housing, two bodies', Q.g3.h, 's'], ['Limit', Q.g3.t.map(() => 125), 'i']], 5.7, 1.35, 7.03, 4.2, {
    title: 'Temperature at 6 A in °C', xt: 'Time (s)', xu: 60, xf: '0', x1: 300, lo: 0, hi: 200, unit: 50,
    alt: 'Line chart: the winding of the simple model passes 125 degrees after 15 seconds, the winding of the model with a housing after 143 seconds, the housing is then at 58 degrees',
  });
  key(s, 'Good drivers calculate the temperature **all the time**, also when the motor rests.', 5.65, 0.8, 17);
  src(s, `Own simulation, invented values. A real motor: ${cites('maxon_ec60')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G3',
    'Title only',
    'What else can fail?',
    null,
    `OTHER LIMITS
INSULATION: the 10-degree rule is a rule of thumb, not a law. Insulation classes used in industry allow different temperatures; small motors for robots often have 125 or 155 °C as their limit.

MAGNETS: rare-earth magnets lose a little field when they are hot and get it back when they cool. They lose it permanently when they are hot and the opposing field of the coils is large. A hot motor is therefore more sensitive to current peaks. The data sheet or the maker names the peak current.

STANDSTILL: with FOC at rest, the arrow of the current stands still. In the worst position one phase carries the full amplitude the whole time. Its heat is twice the average of a turning motor (amplitude squared against half of the amplitude squared). Reduce the continuous torque for joints that hold.

SATURATION: twice the current no longer gives twice the torque, but still four times the heat.

GEAR: grease becomes thin or thick with temperature, and plastic gears soften.`,
  );
  D.table(
    s,
    [
      ['Part', 'What happens', 'What to do'],
      ['**Insulation**', 'Rule of thumb: 10 °C more halve its life', 'Keep the winding well below its limit'],
      ['**Magnets**', 'Hot magnets lose field, and a large current peak can weaken them for ever', 'Respect the peak current'],
      ['**One phase at standstill**', 'It can get twice the average heat', 'Allow less torque at rest'],
      ['**Iron**', 'Saturates: more current, hardly more torque', 'Read the torque curve, not only K'],
      ['**Gear**', 'Has its own torque and temperature limits', 'Compare them with the stall torque'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 4.9, 4.33], fs: 17, rowH: [0.46, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'Factor 2: the square of the amplitude is twice the mean square of a wave.', { x: 0.6, y: 5.85, w: 12.1, h: 0.45, fontSize: 17 });
  src(s, `${cites('medinger2000', 'mujoco_dcmotor', 'hughes2019')}. Standstill: own calculation.`);

  // ──────────────── G4
  s = D.deep(
    'A4.G4',
    'Text left',
    'The ripple of the current, derived',
    [
      'This item calculates what a driver does to the current, and what comes back from the motor.',
      'While the switch is on, the coil sees U minus the average voltage DU. The current rises for the time D/f with the slope (1 − D)U/L.',
      'The product is the ripple. It is largest at D = 0.5.',
      'For less ripple: more inductance or a higher frequency. Flat motors have little inductance, so they need more pulses per second.',
    ],
    `RIPPLE
Assumptions: the resistance is neglected during one period, the back-EMF is constant, and the bridge switches between plus U and 0.

Our motor at 20 kHz: D = 0.5 gives 24 / (4 x 0.0012 x 20,000) = 0.25 A from the lowest to the highest value. D = 0.25 gives 0.19 A.
If the bridge switches between plus U and minus U (all four switches), the ripple is twice as large at the same frequency.

A three-phase bridge with symmetric PWM shows two pulses per period to the motor. Its ripple is smaller than this formula.

Heat of the ripple: a triangle of height dI has the effective value dI / sqrt(12). 0.25 A gives 0.07 A: nothing compared with 4 A. At 1 kHz it would be 1.4 A.

WHERE TO MEASURE: sample the current in the middle of a pulse. There the measured value is the average.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'A4_part1_eq_g4rip', 5.9, 1.35, { fs: 23, w: 6.6, h: 1.45 });
  D.txt(s, '**D** duty cycle, **U** voltage of the battery, **L** inductance, **f** pulses per second', { x: 5.7, y: 2.9, w: 7.03, h: 0.4, fontSize: 15, color: X.G, align: 'center' });
  await D.fit(s, G + 'A4_part1_slide17_topic2_pwm.gif', 5.7, 3.35, 7.03, 3.1, 'Animation: voltage pulses of different width and the current that rises and falls like a saw');
  src(s, 'Simulated circuit with 1,000 pulses per second: 24 V, 1.2 Ω, 1.2 mH.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G4',
    'Text left',
    'Dead time: the pause that costs voltage',
    [
      'When the two switches of a half bridge change places, the driver keeps both off for a moment. Otherwise they would short-circuit the battery.',
      'During this pause the direction of the current decides the voltage. On average a little voltage is lost, always against the current.',
      'A bridge with two halves loses up to 0.48 V in our example. That is the voltage for **0.4 A**.',
    ],
    `DEAD TIME
Lost voltage per half bridge = U x dead time x frequency = 24 x 0.5e-6 x 20,000 = 0.24 V.

Small commands of the voltage therefore produce no current at all. In a robot arm this looks like friction: slow movements stick and jump.

WITH A CURRENT LOOP the integrator corrects the error, but it has to jump each time the current changes its sign. In a three-phase motor this happens six times per turn of the field, and the torque trembles six times.

COMPENSATION: add the lost voltage with the sign of the measured current (Jeong and Park, 1991). Near zero current the sign is uncertain, so most drivers use a smooth transition there.

Transistors made of gallium nitride need a shorter dead time.`,
  );
  D.table(
    s,
    [
      ['Example', 'Value'],
      ['Battery', '24 V'],
      ['Pause at each change', '0.5 µs'],
      ['Pulses per second', '20,000'],
      ['Lost in one half bridge', '24 V × 0.5 µs × 20,000 = **0.24 V**'],
      ['Current that 0.48 V would drive', '0.48 V / 1.2 Ω = **0.4 A**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.0, 4.03], fs: 17, rowH: 0.54 },
  );
  key(s, 'It looks like **friction in the joint**: small commands do nothing. A good driver adds the lost voltage again.', 4.9, 1.35);
  src(s, `Compensation: ${cites('jeong1991')}. Values: own example.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G4',
    'Text left',
    'Energy that comes back when a robot brakes',
    [
      'Our robot rolls down the ramp at 1 m/s and holds its speed with the motors. The ramp delivers 82 W. After the losses in gears and copper, **54 W** of electricity come back, if the driver sends them back.',
      'A battery takes them, if its electronics allow charging. Many laboratory supplies cannot. Then only the capacitor at the input of the driver is left.',
      'With 1,000 µF the voltage rises from 24 to 30 V in **3 milliseconds**.',
    ],
    `REGENERATION
WHEN DOES ENERGY COME BACK? Two things must be true. The driver must keep a way to the battery open. And the back-EMF must be larger than the voltage that the current needs in the wire, so that voltage times current is negative. Here: 15 V - 2.6 V = 12.4 V at 2.18 A.
A short circuit of the motor (switches 3 and 4 of the H-bridge) brakes too, but sends nothing back: all the energy becomes heat in the winding. Very slow braking sends nothing back either, because the back-EMF is too small (A4.G10).

THE RULE FOR EVERY ROBOT: when a robot brakes electrically, and its motor board can send the energy back, the voltage rises. Then the battery must be able to take this energy, or something else must.

Per motor: 40.8 W at the wheel, x 0.8 = 32.6 W at the shaft, torque 0.109 Nm, current 2.18 A, copper loss 5.7 W, 26.9 W electrical. Both: 54 W.
We used the same efficiency of 80 percent for the way back. A4.G9 explains why it is often a little lower.

Energy of the capacitor between 24 and 30 V: 0.5 x 0.001 x (900 - 576) = 0.162 J. Divided by 54 W = 3 ms.

BRAKE RESISTOR: a switch connects it when the voltage passes a threshold, for example 28 V. For 54 W: R = 28 x 28 / 54 = 14.5 ohm or less, and it must survive 54 W for the whole descent.

ALSO A FULL BATTERY is a problem: a lithium battery at its highest voltage must not be charged. A robot that starts at the top of a hill with a full battery needs a brake resistor too.

LABORATORY: use a supply that is built to take energy back, or a brake resistor with its own switching circuit, rated for the power. Never connect a battery in parallel to a supply: if their voltages differ, a large current flows that nothing limits. Braking more gently lowers the peak, but on a long descent the energy still comes.`,
  );
  {
    const t = Array.from({ length: 41 }, (_, i) => i * 0.25),
      u = t.map((x) => +Math.sqrt(576 + (2 * 53.9 * x * 1e-3) / 1e-3).toFixed(2));
    lines(s, t, [['Voltage at the driver', u, 'a'], ['Limit of many small drivers (example)', t.map(() => 36), 'i']], 5.7, 1.35, 7.03, 3.8, {
      title: 'Voltage of a 1,000 µF capacitor that receives 54 W', xt: 'Time (ms)', xu: 2, xf: '0', x1: 10, lo: 20, hi: 45, unit: 5,
      alt: 'Curve: the voltage rises from 24 volts to 30 volts in 3 milliseconds and passes 36 volts after 6.7 milliseconds',
    });
  }
  formula(s, 'g4cap', ['A switch and a **brake resistor** of about 14 Ω turn the 54 W into heat.'], 5.25, 1.2, { eq: 19, split: 3.7 });
  src(s, 'Own calculation: 82 N, 1 m/s, gear 30, efficiency 80%.', 5.7, 6.55, 7.03);

  // ──────────────── G5
  s = D.deep(
    'A4.G5',
    'Text left',
    'Two steps from three currents to two',
    [
      'This item gives what you need to write or tune a current controller.',
      '**Clarke:** the three phase currents add up to zero, so two numbers are enough. They are the components α and β of one arrow, in axes that stand still. The arrow turns.',
      '**Park:** a rotation by the electrical angle θ gives d along the magnet and q across it.',
      'θ is the angle of the rotor times the number of **pole pairs**. With 7 pairs, one turn of the rotor is 7 turns of the field.',
    ],
    `CLARKE AND PARK
The Clarke transform here keeps the amplitude: an amplitude of 4 A in the phases gives a length of 4 A for the arrow. Another version keeps the power and has the factor sqrt(2/3). Mixing them gives a torque that is wrong by 22 percent.

Example for the exercise in class: theta = 40 degrees and a pure q current of 4 A gives i_alpha = -2.57 A, i_beta = 3.06 A. With the angle of the arrow at 40 degrees instead (d axis at -50 degrees) one finds i_alpha = 3.06 A, i_beta = 2.57 A.

The Park transform is a rotation matrix from A2, applied with the opposite sign of the angle: from the fixed frame into the turning one. R. H. Park published the idea in 1929 for large generators.

Zero sum: with three current sensors, checking the sum is a simple test of the sensors. It does not find a broken wire, because the currents in the other two wires still add up to zero. A broken wire shows as a phase without current.`,
  );
  await D.fit(s, A + 'A4_part1_G5_axes.png', 5.7, 1.3, 7.03, 2.95, 'Three directions of the coils at 120 degrees; the axes alpha and beta that stand still; the axes d and q that turn with the magnet by the angle theta');
  D.card(s, 5.7, 4.35, 3.4, 2.1);
  D.eq(s, 'A4_part1_eq_g5clarke', 5.8, 4.35, { fs: 16, w: 3.2, h: 2.1 });
  D.card(s, 9.33, 4.35, 3.4, 2.1);
  D.eq(s, 'A4_part1_eq_park', 9.4, 4.35, { fs: 15, w: 3.26, h: 2.1 });
  src(s, `${cites('park1929', 'hughes2019')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G5',
    'Text left',
    'Torque, and what a wrong angle costs',
    [
      'The torque is proportional to the flux λ of the magnet, the number p of pole pairs and the **q current**.',
      'The second term exists only when the inductances along d and q differ, as in motors with buried magnets. Then a negative d current adds torque.',
      'The program orders only q current, and the angle is wrong by δ. Then a motor without the second term keeps only cos δ of its torque: 98.5% at 10 degrees, 87% at 30. At 90 degrees there is none, and beyond that the torque changes its direction.',
    ],
    `TORQUE EQUATION AND ANGLE ERROR
Factor 3/2: it belongs to the transform that keeps the amplitude.

Most flat robot motors have magnets on the surface: L_d is about L_q, the second term disappears, and i_d = 0 gives the most torque per ampere.

THE COSINE has three conditions: the target of d is zero, the inductances along d and q are equal, and the current keeps its size. With a d current, as in field weakening, an error of the angle turns a part of d into q or takes a part of q away. Example: d = -3 A and q = 4 A. An error of 30 degrees leaves 49 percent of the torque if it goes to one side, and gives 124 percent if it goes to the other side.

ANGLE ERROR: 10 electrical degrees are only 1.4 mechanical degrees at 7 pole pairs. That is why the encoder of a brushless motor has to be calibrated against the magnets after assembly. The driver sends a d current, the rotor aligns, and the driver stores the angle. The rotor jumps when it aligns: the joint must be free to move, without a load, and hands stay away.

DELAY acts like an angle error: at 4,240 rpm and 7 pole pairs the field turns 178 degrees per millisecond. A delay of 0.1 ms is already 18 degrees. Drivers therefore calculate the angle for the moment at which the voltage will act. A6.3 shows what a delay does to a control loop.

TYPICAL FAILURE in projects: two motor wires were exchanged. The field then turns against the rotor, and the motor trembles or runs away.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A4_part1_eq_g5torque', 5.9, 1.35, { fs: 23, w: 6.6, h: 1.35 });
  bars(s, 'Torque that remains with a wrong angle (percent)', ['0°', '10°', '20°', '30°', '45°', '60°', '90°'], [100, 98.5, 94, 86.6, 70.7, 50, 0], 5.7, 2.85, 7.03, 3.6, {
    dir: 'col', col: HX.t, fs: 15, hi: 115, fmt: '0', xt: 'Error of the electrical angle', alt: 'Columns for a pure q current: 100 percent without an error, 98.5 at 10 degrees, 87 at 30, 50 at 60, 0 at 90',
  });
  src(s, `${cites('hughes2019', 'skuric2022')}. Chart: own calculation for target d = 0 and equal inductances.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G5',
    'Text top',
    'The current loop, step by step',
    ['The driver repeats these steps many thousands of times per second. Two PI controllers, one for d and one for q, see almost constant values. So they can hold them without a lasting error.'],
    `THE LOOP AND ITS GAINS
For one axis the motor is R and L in series. Choose Kp = wb L and Ki = wb R: the zero of the controller cancels the pole of the winding, and the closed loop is a first-order low-pass with the bandwidth wb (Harnefors and Nee, 1998).

L and R are the values of ONE phase. As an example we take the numbers of our DC motor; for a data sheet with values between two wires take half of them.

Example: 1 kHz bandwidth, wb = 6,283 rad/s. Kp = 6283 x 0.0012 = 7.5 V/A. Ki = 6283 x 1.2 = 7,540 V/(A s).
Rule of thumb: bandwidth at most one tenth of the sampling frequency.

Cross terms: the d voltage contains -we Lq iq and the q voltage we (Ld id + lambda). A good driver adds them (decoupling). Without them the loops disturb each other at high speed.

IN A PROGRAM: integral = integral + Ki x error x sample time. The new voltage acts one to one and a half samples later, and this delay is the reason for the rule of one tenth. If the arrow of both voltages is longer than the limit, shorten it, keep its direction, and stop both integrators (anti-windup, A2.5). Store the zero of the electrical angle once after assembly.

Two currents are measured, the third follows from the zero sum.

At standstill the student can test the loop: ask for a small d current step and look at the answer. The rotor does not move, if the stored angle is right. If it is wrong, the rotor turns. So the joint is free, without a load, and hands stay away.`,
  );
  {
    const st = [
      ['Measure', 'two currents, the angle', X.S],
      ['Clarke, Park', 'gives d and q', X.T],
      ['Two PI', 'target d = 0, target q', X.T],
      ['Turn back', 'to three phases', X.T],
      ['PWM', 'six switches', X.A],
    ];
    st.forEach((r, i) => {
      const x = 0.6 + i * 2.52;
      box(s, r[0], r[1], x, 2.45, 2.05, 1.2, r[2], { fs: 17, fs2: 14 });
      if (i < 4) D.line(s, x + 2.09, 3.05, x + 2.47, 3.05, { arrow: true, w: 2.5, color: X.INK });
    });
    D.line(s, 11.7, 3.7, 11.7, 4.1, { w: 2.5, color: X.INK });
    D.line(s, 11.7, 4.1, 1.62, 4.1, { w: 2.5, color: X.INK });
    D.line(s, 1.62, 4.1, 1.62, 3.7, { w: 2.5, color: X.INK, arrow: true });
    D.txt(s, 'motor turns, currents change', { x: 4.7, y: 4.13, w: 4, h: 0.34, fontSize: 14, color: X.G, align: 'center' });
  }
  D.card(s, 0.6, 4.65, 5.9, 1.65);
  D.eq(s, 'A4_part1_eq_g5gain', 0.75, 4.65, { fs: 22, w: 5.6, h: 1.65 });
  D.card(s, 6.75, 4.65, 5.98, 1.65);
  D.txt(s, ['P gain and I gain of our motor for a loop with a bandwidth of 1,000 Hz (6,283 rad/s):', '**7.5 V/A** and **7,540 V/(A s)**'], { x: 6.95, y: 4.75, w: 5.6, h: 1.45, fontSize: 17, valign: 'middle', paraSpaceAfter: 5 });
  src(s, `Gains: ${cites('harnefors1998')}. An open implementation: ${cites('simplefoc_docs')}.`);

  s = D.deep(
    'A4.G5',
    'Text left',
    'More speed than the battery allows',
    [
      '**Space vector modulation:** the common point of the three coils is free. Shift all three voltages together, and a phase reaches 13.9 V instead of 12 V: 15.5% more.',
      '**Field weakening:** at the voltage limit a negative d current works against the magnet. The motor needs less voltage and turns faster, with less torque.',
      '**Without a sensor:** at higher speed the angle can be estimated from the back-EMF. At standstill there is none, so most joints have an encoder.',
    ],
    `LIMITS OF THE VOLTAGE
Sine PWM: amplitude of the phase voltage U/2 = 12 V. Space vector modulation: U / sqrt(3) = 13.86 V. Ratio 2/sqrt(3) = 1.155 (van der Broeck, Skudelny and Stanke, 1988).

Simple way to do it: calculate the three voltages, subtract the average of the largest and the smallest one from all three. The voltages between the wires do not change.

FIELD WEAKENING: the voltage limit is a circle, the current limit too: id squared + iq squared must not be larger than Imax squared. So a d current leaves less room for q: iq is at most sqrt(Imax squared - id squared). With a limit of 5 A, 3 A along d leave 4 A along q, not 2 A. The magnet still makes its full back-EMF; the d current only cancels a part of it. If the driver switches off at high speed under field weakening, the full back-EMF appears and can be higher than the battery voltage. The switches must survive this.

SENSORLESS: works in drones and fans. A robot joint has to give a reliable torque at standstill, so it usually has an encoder. There are also methods for standstill: they add a small voltage with a high frequency and use the difference between L_d and L_q.`,
  );
  bars(s, 'Largest voltage of one phase from 24 volts', ['Three sine waves', 'Space vector modulation'], [12, 13.9], 5.7, 1.35, 7.03, 2.5, { fmt: '0.0" V"', hi: 16, alt: 'Bars: 12 volts with sine waves, 13.9 volts with space vector modulation' });
  D.card(s, 5.7, 4.0, 7.03, 1.25);
  D.eq(s, 'A4_part1_eq_g5weak', 5.9, 4.0, { fs: 21, w: 6.6, h: 1.25 });
  D.txt(s, 'The voltages of both axes together must stay inside a circle (here L is the same along d and q). **ωₑ** is the electrical speed. A negative d current makes the second bracket smaller.', { x: 5.7, y: 5.4, w: 7.03, h: 0.85, fontSize: 16 });
  src(s, `${cites('vanderbroeck1988', 'hughes2019')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G6
  s = D.deep(
    'A4.G6',
    'Text left',
    'Six-step control: where the 13% come from',
    [
      'This item explains the two regular disturbances of the torque in a brushless motor.',
      'With six-step control the field stands still for 60 degrees while the rotor moves on. The angle between them runs from 60 to 120 degrees.',
      'So the torque follows the cosine of the error, which is at most 30 degrees: between 100% and 86.6%, on average 95.5%.',
      'This is true for a wave-shaped back-EMF. A motor with a **flat top** of 120 degrees gives an almost constant torque.',
    ],
    `SIX-STEP TORQUE
cos 30 degrees = 0.866. Average: (3/pi) x 1 = 0.955. Frequency: six times per electrical turn; with 7 pole pairs 42 times per turn of the rotor.

Motors made for six-step control have windings and magnets that give a trapezoidal back-EMF. In reality its top is rounded, and the current needs time to change from one phase to the next. During this time the torque dips (commutation ripple), more at high speed.

The reverse mistake: driving a trapezoidal motor with sine currents gives a ripple too, because the harmonics of the back-EMF meet the sine.

Hall sensors that are glued a few degrees wrong make the six sections unequal. This gives an additional trembling at a lower frequency.`,
  );
  lines(s, J.ripple.a, [['Six-step control', J.ripple.six, 'p'], ['FOC, three smooth currents', J.ripple.foc, 's']], 5.7, 1.35, 7.03, 3.6, {
    title: 'Torque in percent, wave-shaped back-EMF', xt: 'Electrical angle (degrees)', xu: 60, xf: '0', x1: 360, lo: 70, hi: 105, unit: 5,
    alt: 'Line chart: six arcs between 87 and 100 percent, and a constant line at 95.5 percent',
  });
  D.card(s, 5.7, 5.1, 7.03, 1.3);
  D.eq(s, 'A4_part1_eq_g6six', 5.9, 5.1, { fs: 21, w: 6.6, h: 1.3 });
  src(s, `Own calculation. ${cites('hughes2019')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G6',
    'Text left',
    'Cogging: trembling without any current',
    [
      'Disconnect the wires of a brushless motor and turn it by hand: it moves in small steps. The magnets prefer positions in front of the iron teeth. This is **cogging**.',
      'The number of steps per turn is the least common multiple of slots and poles. A high number usually means weak and fine steps.',
      'Cogging depends only on the angle. So a driver can measure it once, store it in a table and work against it.',
    ],
    `COGGING
Least common multiple of the number of slots and the number of magnet poles: 12 and 14: 84. 12 and 10: 60. 12 and 8: 24.
The rule gives the number of periods per turn. The amplitude depends on the shape of teeth and magnets; as a tendency a higher number goes with a smaller amplitude.

DEMONSTRATION: a drone motor in the hand of each group, without a propeller and with its three wires open and connected to nothing. Count the steps of one turn. If two wires touch each other, the motor also brakes itself, and that hides the steps.

DESIGN: skewed slots or magnets, special tooth shapes, or no iron teeth at all (slotless and coreless motors), with less torque for the same size.

COMPENSATION: turn the motor very slowly under position control, forwards and backwards, and record the q current over the angle. The average of the two directions is cogging, half of the difference is friction. MuJoCo can simulate cogging in its DC motor model.`,
  );
  bars(s, 'Periods of cogging in one turn of the rotor', ['12 slots, 14 poles', '12 slots, 10 poles', '12 slots, 8 poles'], [84, 60, 24], 5.7, 1.35, 7.03, 3.3, { fmt: '0', hi: 100, alt: 'Bars: 84 periods with 12 slots and 14 poles, 60 with 10 poles, 24 with 8 poles' });
  key(s, 'Six-step control trembles **with** current, cogging **without**. To tell them apart, disconnect the wires and turn the motor by hand.', 4.85, 1.35);
  src(s, `${cites('mujoco_dcmotor', 'hughes2019')}. Numbers: own calculation.`, 5.7, 6.55, 7.03);

  // ──────────────── G7
  s = D.deep(
    'A4.G7',
    'Text left',
    'Why the ratio is squared',
    [
      'This item derives reflected inertia and finds the ratio for the fastest start.',
      'The rotor turns with Gω. Its energy is ½J(Gω)² = ½(JG²)ω². Seen from the output it is a body with inertia **JG²**.',
      'At a wheel with radius r it acts like a mass of JG²/r².',
      'A real one: the rotor of an EC 60 flat behind a gear of 100 gives 1.2 kg m². That is 1.2 kg at the end of a rod of 1 m.',
    ],
    `DERIVATION
Energy way: on the slide. Torque way: output acceleration a means rotor acceleration G a, torque at the rotor J G a, at the output G times as much: J G^2 a.

Numbers: maxon EC 60 flat rotor 1,210 g cm² = 1.21e-4 kg m². Times 100² = 1.21 kg m².

The rotor of the gear itself also counts (the wave generator of a strain wave gear turns with the motor). Data sheets give this number for the input side; add it to J before squaring.

GEAR 100 AGAINST 6: 10,000 / 36 = 278 times the inertia for the same rotor.

For several stages, the first one counts most: the inertia of the wheels behind it is divided by its ratio squared.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A4_part1_eq_g7e', 5.9, 1.35, { fs: 23, w: 6.6, h: 1.35 });
  D.table(
    s,
    [
      ['Gear', 'Two rotors', 'Robot of 40 kg'],
      ['10', '1 kg', '41 kg'],
      ['30', '9 kg', '49 kg'],
      ['60', '36 kg', '76 kg'],
      ['100', '100 kg', '140 kg'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.3, 2.8, 2.93], fs: 17, rowH: 0.5 },
  );
  key(s, 'These are the rotors of our robot. **In a collision this mass adds to that of the arm**, unless something soft lies between them.', 5.6, 0.9, 16.5);
  src(s, `${cites('lynch2017', 'maxon_ec60')}. Own calculation.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'A4.G7',
    'Text left',
    'The ratio for the fastest start',
    [
      'A small ratio gives little force. A large ratio spends the torque on its own rotor. Between them lies a best value.',
      'Without friction it is the ratio at which **the reflected inertia of the rotor equals that of the load**.',
      'Our robot, 20 kg per motor: G = 63. Gear 30 reaches 78% of the best acceleration, and it is faster at full speed.',
      'With a load on the ramp the best value moves up.',
    ],
    `BEST RATIO
a(G) = (T G / r) / (m + J G² / r²), T = motor torque, m = mass per motor. Derivative zero: J G² / r² = m, G = r sqrt(m / J) = 0.1 x sqrt(20 / 5e-5) = 63.2.

Values with T = 0.2 Nm and 100 percent efficiency: gear 10: 0.98 m/s², 30: 2.45, 63: 3.16, 100: 2.86.

The curve is flat near the top: between 40 and 100 the loss is below 10 percent. So this rule gives a region, and speed, heat and impacts decide inside it.

With a constant load force F on the output the condition changes: the best ratio is larger, because first the force has to be carried. Pasch and Seering (1984) treat this case and the case in which the arm's own motor is part of the load.

For motors that accelerate all the time, like in a robot for sorting, this number matters. For our delivery robot the ramp matters more.`,
  );
  lines(s, Q.g7.G, [['Acceleration (m/s²)', Q.g7.a, 's']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Acceleration on the flat (m/s²), 0.2 Nm per motor', xt: 'Gear ratio', xu: 20, xf: '0', x1: Math.max(...Q.g7.G), lo: 0, hi: 4, unit: 1,
    alt: 'Curve: the acceleration rises to 3.2 metres per second squared at gear 63 and falls slowly after it',
  });
  D.card(s, 5.7, 5.25, 7.03, 1.2);
  D.eq(s, 'A4_part1_eq_g7best', 5.9, 5.25, { fs: 21, w: 6.6, h: 1.2 });
  src(s, `${cites('pasch1984')}. Chart: own calculation without losses.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G7',
    'Text left',
    'Contact, learning and the word “armature”',
    [
      'When a leg hits the ground, the rotor has to stop as well. At the same speed the peak force grows with the reflected inertia. So many robot dogs use large flat motors with small ratios.',
      'A simulator needs the reflected inertia as a parameter of the joint. In MuJoCo it is **armature = JG²**. A program that learned without it orders movements that the real motor cannot follow.',
    ],
    `CONTACT AND SIMULATION
Wensing and others (2017) describe the actuator of the MIT Cheetah: large gap radius, small ratio (5.8 to 1), and a measure for how well an actuator gives way in an impact.

MuJoCo: joint attribute "armature", in kg m² for a hinge. The documentation of its DC motor model describes how it follows from rotor inertia and gear.

Example: maxon EC 60 rotor 1.21e-4 kg m². Ratio 6: 0.0044 kg m². Ratio 100: 1.21 kg m².

Many published robot models have armature values that were tuned by hand or measured. Check them before you train: order of size, unit, and whether the wave generator is included.

Side effect: armature makes the simulation numerically more stable, which is why some models contain more of it than the real robot. That is a deviation one should know.`,
  );
  D.table(
    s,
    [
      ['', 'Ratio 6', 'Ratio 100'],
      ['**The same rotor**', '0.0044 kg m²', '1.21 kg m²'],
      ['**Force from the current**', 'usable', 'hidden by friction'],
      ['**Impact**', 'rotor gives way', 'teeth carry the hit'],
      ['**Heat when holding**', 'high', 'low'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.73, 2.1, 2.2], fs: 16.5, rowH: [0.46, 0.6, 0.6, 0.6, 0.6] },
  );
  D.code(s, '<joint name="knee" armature="0.0044"/>', 5.7, 4.55, 7.03, 0.6, 17);
  D.txt(s, 'Rotor of an EC 60 flat (1.21 · 10⁻⁴ kg m²) behind a ratio of 6.', { x: 5.7, y: 5.25, w: 7.03, h: 0.6, fontSize: 15, color: X.G });
  src(s, `${cites('wensing2017', 'mujoco_dcmotor', 'maxon_ec60')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G8
  s = D.deep(
    'A4.G8',
    'Text left',
    'One equation for all planetary gears',
    [
      'This item derives the ratios from one idea: look at the gear from the carrier.',
      'From there the planets only turn on the spot. Sun and ring are two normal wheels that turn in opposite directions. That gives the **Willis equation**.',
      'Hold one of the three parts still, and read off the ratio.',
    ],
    `WILLIS EQUATION
(w_sun - w_carrier) / (w_ring - w_carrier) = - Z_ring / Z_sun.

Ring fixed (w_ring = 0): w_sun / w_carrier = 1 + Z_ring / Z_sun = 4.
Carrier fixed: w_sun / w_ring = - Z_ring / Z_sun = -3.
Sun fixed: w_ring / w_carrier = 1 + Z_sun / Z_ring = 1.33.

GEOMETRY: Z_ring = Z_sun + 2 Z_planet: 18 + 2 x 18 = 54. For three equal planets at equal distances (Z_sun + Z_ring) must be divisible by 3: 72 / 3 = 24.

Two stages one behind the other multiply: 5 x 6 = 30.

A HYBRID CAR uses the three connections at the same time: engine, generator and wheels each hold one part.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A4_part1_eq_g8willis', 5.9, 1.35, { fs: 23, w: 6.6, h: 1.35 });
  D.table(
    s,
    [
      ['Stands still', 'Input, output', 'Ratio with 18 and 54 teeth'],
      ['Ring', 'sun, carrier', '1 + 54/18 = **4**'],
      ['Carrier', 'sun, ring', '−54/18 = **−3**, turns the other way'],
      ['Sun', 'ring, carrier', '1 + 18/54 = **1.33**'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.6, 1.8, 3.63], fs: 16.5, rowH: 0.52 },
  );
  key(s, 'Two conditions for the teeth: ring = sun + 2 × planet, and sun + ring can be divided by the number of planets. Here: 54 = 18 + 36 and 72 / 3 = 24.', 5.2, 1.25, 16);
  src(s, `${cites('lynch2017')}. Own derivation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G8',
    'Text left',
    'Small differences make large ratios',
    [
      'Strain wave and cycloidal gears follow the same equation. Their only “planet” is almost as large as the ring.',
      'After one turn of the input it has moved on by the **difference of the teeth**.',
      'The oval of a strain wave gear touches at two ends. So the difference must be an even number, and it is usually 2. The cycloidal disc needs only 1.',
      'If the ring is the output, the ratio grows by one and the direction changes.',
    ],
    `DIFFERENCE OF TEETH
Willis with the oval as the carrier: (w_cup - w_oval) / (w_ring - w_oval) = Z_ring / Z_cup. Positive, because both wheels have inner contact.
Ring fixed: w_oval / w_cup = - Z_cup / (Z_ring - Z_cup).
200 and 202 teeth: -100. Our drawing 60 and 62: -30.
Cup fixed, ring as output: Z_ring / (Z_ring - Z_cup) = +101 or +31.

Cycloid: 11 waves, 12 pins: -11.

WHY EVEN? The teeth must fit at both ends of the oval at the same time. Half of the ring must then have a whole number of teeth more than half of the cup. The patent of Musser says it in general: the difference is equal to the number of places where the cup is pressed outwards, or a multiple of it. A multiple such as 4 is possible, but he writes that many advantages get lost.

Why is there a lower limit for the strain wave gear? A small ratio means few teeth, so a large difference in diameter. The cup would have to bend too far. Its life is limited by bending twice in each turn of the input.

WHY MANY TEETH CARRY THE LOAD: the two circles are almost equal in size, so near the contact many teeth are close together. In a normal gear only one or two pairs touch.`,
  );
  D.table(
    s,
    [
      ['', 'Strain wave', 'Cycloidal'],
      ['**Teeth outside**', '202', '12 pins'],
      ['**Teeth of the moving part**', '200', '11 waves'],
      ['**Difference**', '2', '1'],
      ['**Ratio, ring fixed**', '−200/2 = **−100**', '−11/1 = **−11**'],
      ['**Ratio, ring is the output**', '202/2 = **101**', '12/1 = **12**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.73, 2.2, 2.1], fs: 17, rowH: 0.56 },
  );
  key(s, 'The minus sign says: **the output turns against the input.** The program must know this.', 5.0, 1.25);
  src(s, `${cites('musser1959', 'nabtesco_cycloidal')}. Own derivation.`, 5.7, 6.55, 7.03);

  // ──────────────── G9
  s = D.deep(
    'A4.G9',
    'Text left',
    'Every stage costs',
    [
      'This item shows how much power gears lose, and when they can no longer be pushed backwards.',
      'The chart shows one family of planetary gears from a catalogue. Each stage keeps about 90% of what it gets: 0.9 × 0.9 = 0.81, then 0.73, then 0.66.',
      'These are the largest values, at full load. A part of the friction does not depend on the load. With a small load the efficiency is **much lower**.',
    ],
    `EFFICIENCY PER STAGE
maxon GP 42 C, part numbers 203113 (one stage) and others, product pages read in December 2026: 90, 81, 72 and 64 percent for one to four stages. Backlash without load: 0.6, 0.8, 1.0 and 1.0 degrees.

FRICTION WITHOUT LOAD: seals, bearings and grease need a torque even when the output is free. Seen from the output it is multiplied by the ratio. The motor alone, a maxon EC 60 flat, needs 482 mA to run at its no-load speed. That is 0.026 Nm, or 2.6 Nm behind a ratio of 100. This value contains losses that grow with speed. How hard a joint is to move from rest must be measured. The arm lies on a support, its power is disconnected, and somebody has checked it; an emergency stop is not enough. Then pull at the output with a spring scale until it moves.

GREASE gets stiff in the cold, and the friction grows. Robots that work outdoors in winter need another grease or a warm-up.

MODEL for a simulator: torque = efficiency x G x motor torque - constant friction - viscous friction x speed.`,
  );
  bars(s, 'Largest efficiency of a planetary gear (percent)', ['1 stage', '2 stages', '3 stages', '4 stages'], [90, 81, 72, 64], 5.7, 1.35, 7.03, 2.85, { dir: 'col', col: HX.s, fmt: '0', hi: 105, fs: 15, alt: 'Columns: 90, 81, 72 and 64 percent for one to four stages' });
  D.table(
    s,
    [
      ['Stages', 'Largest efficiency', 'Backlash without load'],
      ['1', '90%', '0.6°'],
      ['2', '81%', '0.8°'],
      ['3', '72%', '1.0°'],
      ['4', '64%', '1.0°'],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [1.63, 2.6, 2.8], fs: 15, rowH: 0.42 },
  );
  src(s, `${cites('maxon_gp42')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G9',
    'Text left',
    'Pushing a gear from the wrong side',
    [
      'The friction torque in the teeth depends on the load. When the output drives, the same loss is subtracted from a smaller input. In a simple model the backward efficiency is 2 − 1/η.',
      'At η = 80% it is 75%. At **50% it is zero**: in this model the gear is self-locking, and no push at the output moves it.',
      'That is useful for a lift, and bad for a hand that should feel a touch. For safety use a brake: vibration can loosen a gear that locks itself.',
    ],
    `BACKWARD EFFICIENCY
Simple model: loss P proportional to the transmitted torque, the same in both directions. Forwards: out = in x eta, so loss = out (1/eta - 1). Backwards the output side gives "out", the loss is the same: back = out - out (1/eta - 1), divided by out: 2 - 1/eta.

0.9: 0.89. 0.8: 0.75. 0.7: 0.57. 0.6: 0.33. 0.5: 0.

This is an estimate with one assumption: the losses are equal in both directions. The friction at rest can be larger than in motion. If a machine depends on holding, ask the maker for the static value. Wang and Kim (2015) treat the efficiency of geared transmissions in both directions and show that the direction of the power flow matters for legged robots.

A ball screw with 90 percent runs back; a trapezoidal screw with less than 50 percent holds. For safety never rely on self-locking alone: vibration can loosen it. Lifts for people have a brake.

For the exercise robot rolling down: we used 0.8 for simplicity; the model gives 0.75, so about 6 percent less energy comes back.`,
  );
  {
    const e = Array.from({ length: 51 }, (_, i) => 50 + i);
    lines(s, e, [['Backwards', e.map((x) => +(100 * (2 - 100 / x)).toFixed(1)), 'a'], ['Equal in both directions', e, 'i']], 5.7, 1.35, 7.03, 3.75, {
      title: 'Backward efficiency (percent)', xt: 'Forward efficiency (percent)', xu: 10, xf: '0', x0: 50, x1: 100, lo: 0, hi: 100, unit: 20,
      alt: 'Curve: the backward efficiency is zero at a forward efficiency of 50 percent, 75 percent at 80 and 100 at 100',
    });
  }
  formula(s, 'g9back', ['**η** is the efficiency forwards. Below 50% the formula gives a negative number: the gear holds.'], 5.25, 1.2, { eq: 23, split: 3.2 });
  src(s, `${cites('wang2015')}. Chart: simple model with equal losses.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G9',
    'Text left',
    'Three types at a ratio of about 100',
    [
      'A review of robot gears compares products with a ratio near 100.',
      'In its examples planetary gears have the best efficiency, but they need several stages and are long. The strain wave gear is the lightest. The cycloidal gear is stiff and strong.',
      'In 2018 cycloidal gears with a planetary first stage had over 60% of the market for robot gears, says the review.',
    ],
    `COMPARISON
Efficiency ranges from the review of Garcia and others (Frontiers in Robotics and AI, 2020, open access): planetary 84 to 94 percent, strain wave 70 to 84 percent, cycloidal 74 to 87 percent, for ratios near 100. They are maker's values and best cases of selected products, and the products have different torques. So this is no ranking at equal torque.

Our maxon example has only 72 percent with three stages. This shows how wide "planetary" is: a precise gear for a robot arm and a compact catalogue gear are different products.

ELASTICITY: a strain wave gear behaves like a spring. Between motor encoder and joint there is a small twist. Arms with these gears often have a second encoder at the output, and some measure the twist to know the torque.

NEW DEVELOPMENTS in the review: gears with two rings of almost equal size (Wolfrom principle), magnetic gears without touching teeth, and lighter strain wave gears made of plastic.`,
  );
  D.table(
    s,
    [
      ['', 'Planetary', 'Strain wave', 'Cycloidal'],
      ['**Efficiency**', '84–94%', '70–84%', '74–87%'],
      ['**Strong point**', 'low losses', 'light, exact', 'stiff, survives hits'],
      ['**Weak point**', 'long, backlash', 'elastic, wears', 'heavy, torque to start'],
      ['**Typical robot**', 'wheels, legs', 'collaborative arms', 'large industrial arms'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.63, 1.7, 1.8, 1.9], fs: 15.5, rowH: [0.46, 0.55, 0.75, 0.75, 0.75] },
  );
  key(s, 'Compare gears at **the same ratio, torque and load**.', 5.0, 1.2);
  src(s, `${cites('garcia2020')}. Makers’ values, products of different torque.`, 5.7, 6.55, 7.03);

  // ──────────────── G10
  s = D.deep(
    'A4.G10',
    'Text left',
    'A whole delivery, phase by phase',
    [
      'This item sizes the motor for a cycle of 60 seconds instead of one point.',
      'For each phase we calculate force, torque, current and voltage, with friction and acceleration.',
      'On the ramp the motor needs 3.6 A and 19.4 V. Over the whole cycle the effective current is only **1.5 A**, and the winding reaches 55 °C.',
      'Gear 20 is possible, too: 92 °C and 16.6 V on the ramp. Gear 40 needs 23.3 V there. An almost empty battery has only 21 V.',
    ],
    `LOAD CYCLE
Robot 40 kg, rolling resistance 1.5 percent of the weight (5.9 N), top speed 1 m/s, start and brake in one second, ramp of 12 degrees 10 m long, gear 30, efficiency 0.8, two motors. The rotor inertia is included in the start.

Values come from source/A4/A4_part1_numbers.py.

While braking the current is negative: the motor works as a generator. At 1 m/s each motor can give 16 W back, if its driver has a way for them. Below 0.1 m/s the back-EMF is smaller than the 1.45 V that the current needs in the wire. From there on the motor takes a little energy to brake.

RMS 1.53 A. Winding between 30 and 55 °C in the repeated cycle.

WHICH LIMIT COMES FIRST? A smaller ratio needs more current but less voltage. Gear 20: 5.5 A and 16.6 V on the ramp, 92 °C. Gear 15 gets too hot: 145 °C. A larger ratio stays cool, but the voltage ends it: gear 40 needs 23.3 V. More load also needs more voltage: 80 kg with gear 30 need 23.8 V, and there the heat is the first limit (the last slide of this item).

A ramp of 100 m would be another cycle: 100 s at 3.64 A is constant load for this winding, and it is still allowed, because 3.64 A is below 4 A.

ORDER OF WORK for a real project: 1. cycle, 2. ratio window from the worst phase, 3. RMS, 4. temperature for the longest phase, 5. peak against the limits of gear, driver and magnets, 6. reserve.`,
  );
  D.table(
    s,
    [
      ['Phase', 'Time', 'Force of the robot', 'Current per motor'],
      ['Start', '1 s', '46 N', '2.2 A'],
      ['Flat', '20 s', '6 N', '0.2 A'],
      ['**Ramp, 12°**', '**10 s**', '**88 N**', '**3.6 A**'],
      ['Flat', '14 s', '6 N', '0.2 A'],
      ['Brake', '1 s', '−34 N', '−1.2 A'],
      ['Wait', '14 s', '0', '0'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.7, 1.1, 2.13, 2.1], fs: 16.5, rowH: 0.5 },
  );
  D.card(s, 5.7, 5.1, 7.03, 1.35);
  D.eq(s, 'A4_part1_eq_g10rms', 5.9, 5.1, { fs: 21, w: 6.6, h: 1.35 });
  src(s, 'Invented cycle, own calculation: gear 30, efficiency 80%, rolling resistance 1.5% of the weight.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A4.G10',
    'Text left',
    'The cycle in the map of the motor',
    [
      'Draw every phase into a map of speed and torque. Start and brake are lines, because the speed changes.',
      'Everything must lie below the line of the battery voltage. Points above the continuous torque are allowed for a short time.',
      'The **effective point** (effective torque at average speed) must lie inside the area for continuous work.',
      'A larger ratio moves the points of flat and ramp to the right and down. Start and brake must be calculated again, because the rotor counts more. The point for waiting stays at zero.',
    ],
    `MAP OF THE MOTOR
The same six phases as on the slide before, for gear 30. The effective point: 1.53 A x 0.05 = 0.077 Nm at the average speed of 2,150 turns per minute (45 m in 60 s).

Three gears compared for this cycle: gear 20: effective current 2.29 A, winding up to 92 °C. Gear 30: 1.53 A, 55 °C. Gear 40: 1.16 A, 42 °C, but the voltage on the ramp is 23.3 V. A battery with 21 V cannot give it.

WHY CALCULATE START AND BRAKE AGAIN? A part of the torque speeds up the rotor itself, and this part grows with the ratio. So the points do not simply slide along a curve. Braking torque of the motor: 0.078 Nm with gear 20, 0.061 with gear 30, 0.054 with gear 40. Twice the ratio needs far more than half of the torque.

A smaller battery voltage moves the line to the left. Draw the line for the empty battery, not for the full one.

MATCHING MOTOR AND GEAR IN SOFTWARE: put a catalogue into a table, calculate cycle and limits for each pair, remove the forbidden ones, sort by weight. Roos and others (2006) describe such a method and plot the allowed ratios over the load.`,
  );
  await H.fig(s, A + 'A4_part1_G10_points.png', 'Map of the motor: torque over speed with the lines of 24 and 21 volts, the continuous torque, the six phases and the effective point', {});
  key(s, 'This cycle heats the winding to 92 °C with gear 20, 55 °C with gear 30 and 42 °C with gear 40. But gear 40 needs 23.3 V on the ramp.', 5.55, 0.95, 16);
  src(s, `Own calculation. Method: ${cites('roos2006')}.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'A4.G10',
    'Text left',
    'Where the effective current misleads',
    [
      'Load the robot with 60 kg instead of 20 kg. On the ramp each motor now needs 7.3 A.',
      'Over the whole minute the effective current is 3.1 A. The rule says: allowed, below 4 A.',
      'But the winding reaches **145 °C** at the end of the ramp. The effective current gives only the **average** temperature, here 83 °C. The hottest moment lies above it.',
      'A short time does not make it safe. With 10 A for 2 s and then 11 s of rest, the effective current is 3.9 A, and the winding reaches 142 °C.',
    ],
    `LIMIT OF THE RMS RULE
80 kg in total, gear 30, the same cycle. Ramp: 175 N, 8.75 Nm per wheel, 7.3 A per motor. RMS 3.06 A.

The voltage is also at its limit: 7.29 A x 1.2 ohm + 15 V = 23.75 V. A full battery can do it, an almost empty one with 21 V cannot.

REASON: the RMS value gives the average temperature of the repeated cycle, 25 + 3.06 x 3.06 x 1.2 x 5.2 = 83 °C. The real temperature goes up and down around it. How far up depends on the current squared times the time, so on the size of the peak as well as on its length. There is no share of the time constant below which the rule is always safe: in the second example the work lasts 2 s, less than a tenth of 26 s, and the winding still passes the limit by 17 degrees.

A QUICK CHECK ON PAPER: the winding is never hotter than its average temperature plus the heat of one whole cycle divided by C. For 10 A, 2 s and 11 s: the average is 121 °C, the heat 10 x 10 x 1.2 x 2 = 240 J, and 240 / 5 = 48 degrees. Together 169 °C. If this sum stays below the limit, the cycle is allowed. If not, it proves nothing yet: calculate the temperature step by step with the differential equation of A4.G3.

With a two-body motor (A4.G3) the winding would stay cooler in this example. The simple model is on the safe side.

In the exercise, experiment 5 has the same total mass. There the ramp is short, and the winding stays at 78 °C.`,
  );
  bars(s, 'One minute with 80 kg: is it allowed?', ['Effective current, percent of 4 A', 'Winding, percent of the allowed rise'], [77, 120], 5.7, 1.35, 7.03, 2.9, { fmt: '0"%"', hi: 145, alt: 'Bars: the effective current uses 77 percent of the limit, the temperature rise of the winding 120 percent' });
  D.table(
    s,
    [
      ['Check', '80 kg', '10 A for 2 s', 'Limit'],
      ['Effective current', '3.1 A', '3.9 A', '4 A'],
      ['Hottest moment', '[[a|145 °C]]', '[[a|142 °C]]', '125 °C'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [2.43, 1.5, 1.7, 1.4], fs: 17, rowH: 0.5 },
  );
  D.txt(s, '**Always calculate both:** the effective current and the hottest moment.', { x: 5.7, y: 6.08, w: 7.03, h: 0.42, fontSize: 15.5 });
  src(s, `Own calculation. Method: ${cites('roos2006')}.`, 5.7, 6.55, 7.03);

  await D.save(require('path').join(__dirname, '../decks/A4_1_Where_Is_the_Muscle.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
