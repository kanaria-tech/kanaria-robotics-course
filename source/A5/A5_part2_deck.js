// Lecture A5, part 2: Ready for the real world?
// Main part for newcomers, "Go deeper" (A5.G11 to A5.G21) at the end.
// Every number is computed in A5/A5_part2_numbers.py, A5_part2_battery_simulation.py, A5_part2_robot_file_tests.py
// or in the script of the picture.
const fs = require('fs'),
  path = require('path');
const NAME = 'Ready for the real world?';
const H = require('../lib/head.js')('A5', NAME, 2, 'A5_part2_title_picture.jpg');
const { D, pres, X, A, G, S, src, opener, lines, big, box, rows, fig, formula, cites, HX } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'A5_part2_chart_data.json'), 'utf8'));
const P = 'A5_part2_';
const eq = (n) => P + 'eq_' + n;
const bar = (s, labels, vals, cols, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, [{ name: o.name || 'value', labels, values: vals }], {
    x, y, w, h,
    barDir: o.dir || 'bar',
    chartColors: cols,
    barGapWidthPct: 45,
    ...D.chartFonts,
    catAxisLabelFontSize: 14,
    valAxisLabelFontSize: 13,
    valAxisMinVal: o.lo ?? 0,
    valAxisMaxVal: o.hi,
    valAxisMajorUnit: o.unit,
    valAxisLabelFormatCode: '#,##0',
    showValue: true,
    dataLabelFontSize: 15,
    dataLabelFormatCode: o.fmt || '#,##0',
    dataLabelColor: X.INK,
    showLegend: false,
    showTitle: true,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: o.alt,
    objectName: o.title,
  });
const strs = (a) => a.map(String);

(async () => {
  let s;
  // a row of cards: [head, text, colour]
  const cards = (list, x, y, w, h, o = {}) => {
    const gap = 0.16,
      cw = (w - gap * (list.length - 1)) / list.length;
    list.forEach((q, i) => {
      const cx = x + i * (cw + gap);
      D.card(s, cx, y, cw, h);
      D.txt(s, q[0], { x: cx + 0.18, y: y + 0.12, w: cw - 0.3, h: o.hh || 0.42, fontSize: o.f1 || 18, bold: true, color: q[2] || X.INK, valign: 'middle' });
      D.txt(s, q[1], { x: cx + 0.18, y: y + (o.hh || 0.42) + 0.2, w: cw - 0.32, h: h - (o.hh || 0.42) - 0.3, fontSize: o.f2 || 15, paraSpaceAfter: 5 });
    });
  };
  const note = (text, x, y, w, h, o = {}) => {
    D.card(s, x, y, w, h, o.dark ? { fill: X.DK } : undefined);
    D.txt(s, text, { x: x + 0.25, y, w: w - 0.45, h, fontSize: o.fs || 17, valign: 'middle', color: o.dark ? X.W : X.INK });
  };

  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture A5, part 2', 'Energy, people, weather, and one file', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture: a humanoid robot (Unitree G1) stands in the rain with an umbrella and a nearly empty battery.

Ask: "What would break first, if you put our laboratory robot in front of the building now and came back tomorrow?" Collect answers on the board. Compare them with the list at the end of A5.4.

HOW A5 IS DIVIDED
Part 1: does it stand, does it bend, does it break? (A5.1, A5.5, A5.2, A5.7)
Part 2, this deck: energy for a whole day (A5.3), people, water and heat (A5.4), and the file that describes a robot (A5.6).

TWO LAYERS
The slides up to "Sources" are for everybody. School maths is enough, and nothing about electricity has to be known. The slides after "Go deeper" (A5.G11 to A5.G21) are for readers who want derivations, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 210 minutes, if every slide is shown. Suggested split over two sessions.
Session 1 (about 110 minutes): opening, A5.3, the exercise and the first four questions. This is everything that the exercise needs.
Session 2 (about 100 minutes): A5.4, A5.6, the other questions and the wrap-up.

SHORT VERSION (90 minutes): from A5.3 the three units, large current, 42 volts, the power list, the best speed, the way home and the safety slides; from A5.4 the gaps, the padding, the IP code, the cable loop, the heat animation and the checklist; from A5.6 the tree, the three descriptions, the link and the joint as text, the three mistakes and the seven tests.
Do not leave out the slides "What can go wrong in a battery?", "Charge it safely" and "Swollen, hot, smoking". Students handle these batteries in projects.

THE RUNNING EXAMPLE is a courier robot: 40 kg, a battery of 36 watt-hours, a computer that is always on. The same robot drives in the exercise.

WHAT THEY NEED: multiplying and dividing.`,
  );
  [
    ['A5.3', 'How long will it run?', 'Batteries, currents, best speed, the way home, safe charging', '80 min', X.A],
    ['A5.4', 'Would you let it out into the rain, among people?', 'Gaps, padding, water, dust and heat', '50 min', X.S],
    ['A5.6', 'How do you describe a robot in a file?', 'Links, joints, three descriptions of each part, tests', '40 min', X.T],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.3;
    D.card(s, 0.6, y, 12.13, 1.14);
    D.txt(s, r[0], { x: 0.85, y, w: 1.2, h: 1.14, fontSize: 26, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, r[1], { x: 2.1, y: y + 0.17, w: 8.9, h: 0.42, fontSize: 20, bold: true });
    D.txt(s, r[2], { x: 2.1, y: y + 0.62, w: 8.9, h: 0.36, fontSize: 16, color: X.G });
    D.txt(s, r[3], { x: 11.1, y, w: 1.4, h: 1.14, fontSize: 16, color: X.G, align: 'right', valign: 'middle' });
  });
  D.txt(s, '**This week in simulation:** a courier robot must come home before its battery is empty. You write the function that decides when it turns round.', { x: 0.6, y: 5.45, w: 12.1, h: 0.9, fontSize: 18 });

  s = D.slide(
    'Title only',
    'A first day outside',
    null,
    `THE STORY (3 min)
An invented story. Tell it, and stop after each event: "What went wrong? Who could have known it before?" The answers are on the next slide.

09:00 The battery shows 100 percent. In the laboratory this was enough for four hours.
10:30 It is minus five degrees. The same battery now gives less, and the software was never told.
11:15 A child puts a hand into the hinge of the lid. The lid stops. Was that luck or design?
12:00 Rain. Water runs along the camera cable into the housing. An hour later the camera is dead.
14:00 A new gripper has been mounted. In the simulator the arm shakes wildly. The part was exported in millimetres.

The three colours lead to the three topics.`,
  );
  {
    const E = [
      ['09:00', 'Battery full', 'The screen says 100%. In the laboratory this was enough for four hours.', X.A],
      ['10:30', 'Minus 5 degrees', 'The same battery gives less. The program does not know it.', X.A],
      ['11:15', 'A curious child', 'A small hand is in the hinge of the lid. The lid stops. Luck?', X.S],
      ['12:00', 'Rain', 'Water runs along a cable into the housing. The camera fails.', X.S],
      ['14:00', 'A new gripper', 'The simulated arm shakes. The part was drawn in millimetres.', X.T],
    ];
    D.line(s, 0.9, 2.35, 12.4, 2.35, { color: X.G, w: 4 });
    E.forEach((q, i) => {
      const x = 0.6 + i * 2.45;
      D.dot(s, x + 0.95, 2.13, 0.44, q[3], '', {});
      D.txt(s, q[0], { x, y: 1.45, w: 2.33, h: 0.5, fontSize: 22, bold: true, color: q[3], align: 'center' });
      D.card(s, x, 2.85, 2.33, 2.3);
      D.txt(s, q[1], { x: x + 0.15, y: 2.95, w: 2.05, h: 0.4, fontSize: 17, bold: true });
      D.txt(s, q[2], { x: x + 0.15, y: 3.4, w: 2.05, h: 1.7, fontSize: 15 });
    });
    note('On this day no algorithm was wrong. **What must be right, so that a robot survives its first day outside?**', 0.6, 5.5, 12.13, 0.95, { fs: 20 });
  }

  s = D.slide(
    'Title only',
    'What could we have known before?',
    null,
    `BEFORE THE DAY (3 min)
Go through the list from top to bottom. Each line is one part of this lecture. All five checks can be made at a desk or in a yard, on the day before.

THE LAST LINE: a robot file is read by the simulator, the planner and the controller. One wrong unit reaches all three.

Ask: "Which of these checks could a program make, every night, without a person?" The first two (energy) and the last one (file). The other three need hands.`,
  );
  D.table(
    s,
    [
      ['What happened', 'Check on the day before', 'Topic'],
      ['Battery “full”, but not for four hours', 'Add up all watts, divide the energy by them', '[[a|A5.3]]'],
      ['Less energy in the cold', 'Plan with a cold battery and a reserve', '[[a|A5.3]]'],
      ['A hand in the hinge', 'Find the smallest gap in every movement', '[[s|A5.4]]'],
      ['Water in the housing', 'A paper towel in the box, ten minutes of water', '[[s|A5.4]]'],
      ['The simulated arm shakes', 'Seven short tests of the robot file', '[[t|A5.6]]'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.7, 6.0, 1.43], fs: 18, rowH: [0.55, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'Each check takes minutes. The repair after the first day takes weeks.', { x: 0.6, y: 5.85, w: 12.1, h: 0.6, fontSize: 19, bold: true });

  D.courseMap(
    'A5',
    `WHERE WE ARE (1 min)
A5 is the last lecture about the body. Part 1 was about forces, part 2 is about everything else that a robot needs outside.

CONNECTIONS: motors and their heat come from A4. The robot file is used in C1 (ROS), C2 (simulation) and C5 (planning). Laws and measured limits for contact with people come in E3. How to choose the parts of a whole robot is the project of E4.`,
  );

  // ════════════════ A5.3
  D.section('A5.3 Energy', 'A5.3');

  s = opener(
    'A5.3',
    'How long will it run?',
    ['A robot without a cable lives on a budget. In this part you learn to calculate it: what a battery holds, what the robot takes out, and how much must be left for the way home.'],
    'About 80 minutes',
    `Transition slide.
A robot drives away from its charger while the battery empties. On the way back the picture fills the battery again. A real robot is not that lucky: the way back also costs energy.

Ask: "Who looks at the battery of the phone at noon and thinks about the evening?" Everybody plans energy every day.`,
  );
  await D.fit(s, G + P + 'slide04_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a battery with five cells empties while a small robot drives away, then it fills again');

  s = D.slide(
    'Text left',
    'What happens inside a battery?',
    [
      'A lithium battery has two sides. Between them small charged atoms can move, the **lithium ions** (violet).',
      'When the robot drives, the ions move to the right side. When it charges, they come back.',
      'The electrons (yellow) cannot take this way. They must go through the wire, and there they turn the motor.',
      'The **separator** in the middle keeps both sides apart. If it is damaged, both sides can touch, and the stored energy comes out as heat.',
    ],
    `INSIDE THE CELL (3 min)
Watch the animation: violet are the ions, yellow the electrons in the wire. First they drive the motor, then the charger pushes everything back.

THE SEPARATOR is a thin plastic film with very small pores. Ions may pass, electrons may not. A nail, a fall or too much heat can damage it. The slide "What can go wrong in a battery?" comes back to this.

THE NOBEL PRIZE in Chemistry 2019 went to John Goodenough, M. Stanley Whittingham and Akira Yoshino for the development of this battery.

WORDS: one such unit is a cell. A battery, or pack, is made of several cells.`,
  );
  await fig(s, G + P + 'slide05_topic3_ion.gif', 'Animation: lithium ions move from graphite to metal oxide while electrons drive a motor, then a charger pushes them back', {
    key: 'Ions inside, electrons outside. **The motor sits in the way of the electrons.**',
    src: 'Drawn for this course. History: ' + D.cite('nobel_chem2019') + '.',
  });

  s = D.slide(
    'Text left',
    'Why does a battery get old?',
    [
      'Each charge leaves traces. A thin layer grows inside the cell and holds some of the lithium for ever.',
      'After some hundred to some thousand charges only 80% of the capacity is left. Then the battery counts as **old**.',
      'It still works, but it holds less and is weaker under load.',
      'The cards show what a battery does not like.',
    ],
    `AGEING (3 min)
Vetter and others describe the processes: a layer on the graphite takes lithium out of the game, particles crack, contacts get worse. High temperature, a very full or very empty cell and large currents make it faster.

The limit of 80 percent is a convention of manufacturers. The battery is not broken at 79 percent.

FOR A ROBOT: do not let it stand on the charger at 100 percent for the whole weekend. Many chargers have a setting for 80 percent.

Ask: "Your phone offers to stop charging at 80 percent. Why?" Now they know.`,
  );
  {
    [
      ['Hot', 'In the sun behind glass, next to a motor', X.A],
      ['Full for weeks', 'Always on the charger at 100%', X.T],
      ['Empty for weeks', 'In a cupboard, a small load still connected', X.S],
      ['Very fast', 'Large currents, above all when charging in the cold', X.INK],
    ].forEach((q, i) => {
      const x = 5.7 + (i % 2) * 3.6,
        y = 1.35 + Math.floor(i / 2) * 1.95;
      D.card(s, x, y, 3.43, 1.78);
      D.txt(s, q[0], { x: x + 0.22, y: y + 0.15, w: 3.0, h: 0.5, fontSize: 21, bold: true, color: q[2] });
      D.txt(s, q[1], { x: x + 0.22, y: y + 0.7, w: 3.0, h: 0.95, fontSize: 16 });
    });
    note('Store a battery **cool and about half full**.', 5.7, 5.3, 7.03, 0.95, { fs: 20 });
  }
  src(s, cites('vetter2005', 'preger2020') + '.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G13', 'charging and ageing');

  s = D.slide(
    'Text left',
    'Volts, ampere-hours, watt-hours',
    [
      'Think of a water tank on a hill.',
      'The **voltage** (volt, V) is the height of the hill. The **charge** (ampere-hours, Ah) is the water in the tank.',
      'Only both together tell you how much work the water can do. This is the **energy**, in **watt-hours** (Wh).',
      'So compare batteries by watt-hours. 20 Ah at 3.6 V are 72 Wh. 20 Ah at 12 V are 240 Wh, more than three times as much.',
    ],
    `UNITS (3 min)
E energy in watt-hours, U voltage in volts, Q charge in ampere-hours.
Example TurtleBot3 Burger, data sheet: 11.1 V, 1800 mAh, so 11.1 x 1.8 = 19.98 Wh.

THE CURRENT, in amperes, is how much water flows per second. One ampere for one hour is one ampere-hour.

THE POWER BANK: its label says 20,000 mAh, but at the 3.6 V of its cells. A battery with 12 V and 20 Ah has more than three times the energy. This is why airlines, too, ask for watt-hours.

LIMIT OF THE PICTURE: the hill of a real battery gets lower while the tank empties. That comes a few slides later.`,
  );
  await fig(s, A + P + 'topic3_tank.png', 'Drawing: a water tank on a hill. The water is the charge, the height is the voltage, a pipe leads down to a water wheel, the motor', {});
  formula(s, eq('wh'), null, 5.7, 5.12, 2.6, 1.3, { fs: 25 });
  formula(s, eq('whn'), null, 8.45, 5.12, 4.28, 1.3, { fs: 21 });
  src(s, 'Example: ' + D.cite('tb3_manual') + ', data sheet of the TurtleBot3.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Watts or watt-hours?',
    [
      '**Watt** (W) says how fast energy flows out now. **Watt-hour** says how much there is. Watts are like litres per minute, watt-hours like litres.',
      'Energy divided by power gives the time. With 36 watt-hours, a robot that needs 66 watts runs for 0.55 hours.',
      'It also works backwards: energy divided by time gives the average power, as for TurtleBot3 and Spot in the table.',
    ],
    `POWER AND ENERGY (3 min)
t = E / P. 36 Wh / 66 W = 0.545 h = 33 minutes.

TurtleBot3 Burger: 19.98 Wh, expected operating time 2 h 30 min: 8.0 W on average. That is the whole robot with its small computer, laser and motors.
Spot: 564 Wh, average run time 90 min: 376 W.

THE MOST COMMON MISTAKE in project reports is to mix up W and Wh. A check: "for how long?" makes sense with watts. "How many are left?" makes sense with watt-hours.

Ask: "A lamp of 10 W burns for 3 hours. How many watt-hours?" 30.`,
  );
  formula(s, eq('run'), null, 5.7, 1.35, 2.3, 1.45, { fs: 26 });
  formula(s, eq('runn'), null, 8.16, 1.35, 4.57, 1.45, { fs: 21 });
  D.table(
    s,
    [
      ['', 'Battery', 'Runs for', 'Needs'],
      ['TurtleBot3 Burger, 1 kg', '20 Wh', '2.5 h', '**8 W**'],
      ['Courier, 40 kg (exercise)', '36 Wh', '33 min', '**66 W**'],
      ['Robot dog Spot, 32.7 kg', '564 Wh', 'about 1.5 h', '**376 W**'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [3.0, 1.3, 1.4, 1.33], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6] },
  );
  note('Spot needs 47 times as much power as the small TurtleBot3.', 5.7, 5.6, 7.03, 0.8);
  src(s, cites('tb3_manual', 'spot_datasheet') + ', data sheets. Watts calculated from them.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'How heavy is the energy?',
    [
      'A robot carries its battery all day. So the next question is: how many watt-hours fit into one kilogram?',
      'Two lithium types are common in robots. **NMC** is named after nickel, manganese and cobalt. **LFP** contains iron and phosphate. NMC cells hold almost twice as much per kilogram.',
      'But a battery is more than its cells. Housing, wires, electronics: the battery of Spot holds 108 Wh per kilogram.',
      'When you plan a robot, calculate with the finished **pack**.',
    ],
    `ENERGY PER KILOGRAM (3 min)
Typical ranges for cells after Battery University: NMC 150 to 220 Wh/kg, LFP 90 to 120 Wh/kg. The bars show the middle of each range: 185 and 105.
Single good cells reach more. The data sheet of the Molicel P45B gives 242 Wh/kg.
Spot: 564 Wh and 5.2 kg, 564 / 5.2 = 108 Wh/kg for the finished battery.

EXAMPLE: 500 Wh need 2.3 to 3.3 kg of NMC cells or 4.2 to 5.6 kg of LFP cells. As a finished battery like that of Spot: 4.6 kg.

Ask: "Why does a drone fly for only half an hour?" It has to carry its battery, and a heavier battery needs more power. More about this in B1.`,
  );
  bar(s, ['Finished battery of Spot', 'LFP cells, typical', 'NMC cells, typical'], [108, 105, 185], [HX.a, HX.s, HX.t], 5.7, 1.35, 7.03, 3.6, {
    hi: 200, unit: 50, title: 'Energy in one kilogram, in watt-hours', alt: 'Bar chart: NMC cells 185, LFP cells 105, the finished battery of the robot Spot 108 watt-hours per kilogram',
  });
  note('500 Wh weigh about **2.7 kg** as NMC cells, but **4.6 kg** as a finished battery like the one of Spot.', 5.7, 5.2, 7.03, 1.15);
  src(s, cites('bu205', 'spot_datasheet') + '. Bars for cells: middle of the usual range.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'NMC or LFP?',
    [
      'More energy per kilogram is only one wish. Lifetime and safety count, too.',
      'In a large test, LFP cells lived several times as long as NMC cells.',
      'A drone must be light. A robot in a warehouse can carry some kilograms more, and its battery lasts longer.',
      'Which type would you take for the courier?',
    ],
    `CHOOSING (3 min)
FULL CHARGES: Preger and others tested commercial cells for years. They add up all the charge that has passed through the cell and divide it by the capacity on the label. So two half charges count as one full charge, and "500" always means the same amount of charge. Until 80 percent of the capacity is left, they give 2,500 to 9,000 such full charges for LFP cells and 200 to 2,500 for NMC cells. The wide ranges come from different temperatures and currents. Many LFP values are extrapolated, because the cells had not reached 80 percent.

TEMPERATURE: Golubkov and others heated three types of cells until they destroyed themselves. The cell began to heat itself at 195 °C (LFP), 168 °C (NMC) and 149 °C (a mixture with much cobalt). A single test with small round cells, so take the order, not the exact degrees.

"CALM" DOES NOT MEAN HARMLESS: LFP cells also reached about 400 °C in this test, and they released gas that can burn.

THE COURIER: 40 kg, drives on the ground, works every day: LFP fits well. 36 Wh would weigh only some hundred grams either way.`,
  );
  D.table(
    s,
    [
      ['', '[[t|NMC]]', '[[s|LFP]]'],
      ['Voltage of one cell', '3.6 V', '3.2 V'],
      ['Energy per kilogram', '150 to 220 Wh', '90 to 120 Wh'],
      ['Full charges, counted by the charge that passed, until 80% is left (partly estimated)', '200 to 2,500', '2,500 to 9,000'],
      ['Heats itself above (one test)', '168 °C', '195 °C'],
      ['Fits well', 'drone, humanoid', 'warehouse, hospital'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.1, 1.93, 2.0], fs: 16.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  note('Light, or long-lived. **You cannot have everything.**', 5.7, 5.4, 7.03, 0.9);
  src(s, cites('bu205', 'preger2020', 'golubkov2014') + '.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G14', 'when a cell runs away');

  s = D.slide(
    'Text left',
    'How fast do you empty it? The C-rate',
    [
      'The **C-rate** compares the current with the size of the battery. For a cell of 4.5 Ah, 1C is 4.5 amperes: empty in one hour. 2C is 9 amperes: half an hour.',
      'Our courier drives with about **2C**. Uphill at 2 m/s it needs nearly 7C.',
      'The data sheet names the largest C-rate. More than that makes the battery hot.',
    ],
    `C-RATE (2 min)
66 W / 36 Wh = 1.8 per hour: 1.8C. 237 / 36 = 6.6C.
Dividing watts by watt-hours is a good estimate. The definition uses amperes and ampere-hours: a battery with 9 Ah gives 1C at 9 A. Under load the voltage is a little lower than on the label, so the current is a little larger than the estimate.

EXAMPLE CELL (data sheet, December 2026): Molicel P45B, 4.5 Ah, largest continuous current 45 A, and the current must stop when the cell reaches 80 °C. That is 10C.

CHARGING has a C-rate as well, and it is usually smaller. The same cell: standard 4.5 A (1C), at most 13.5 A (3C), and charging must stop when the cell itself reaches 70 °C. This is a limit for the cell. The air around it may have 0 to 60 °C while it charges.

Ask: "A battery has 2.5 Ah and allows 8C. What is the largest current?" 20 A.`,
  );
  {
    [
      ['1C', 'empty in 60 min', 'a robot that watches', 1, X.S],
      ['2C', 'empty in 30 min', 'the courier, flat road', 0.5, X.T],
      ['7C', 'empty in 9 min', 'the courier, uphill at 2 m/s', 0.143, X.A],
      ['10C', 'empty in 6 min', 'a power tool', 0.1, X.INK],
    ].forEach((q, i) => {
      const y = 1.35 + i * 1.02;
      D.card(s, 5.7, y, 7.03, 0.9);
      D.txt(s, q[0], { x: 5.9, y, w: 0.95, h: 0.9, fontSize: 26, bold: true, color: q[4], valign: 'middle' });
      s.addShape(S.roundRect, { x: 6.95, y: y + 0.3, w: 2.7 * q[3], h: 0.3, rectRadius: 0.05, fill: { color: q[4] }, line: { type: 'none' }, objectName: 'Time ' + q[0] });
      D.txt(s, ['**' + q[1] + '**', q[2]], { x: 9.85, y: y + 0.05, w: 2.8, h: 0.8, fontSize: 14.5, valign: 'middle' });
    });
    note('Estimate: watts divided by watt-hours. Courier: 66 / 36 = 1.8, about 2C.', 5.7, 5.5, 7.03, 0.9);
  }
  src(s, 'Power tool cell with 10C: ' + D.cite('molicel_p45b') + ', data sheet.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'A large current pushes the voltage down',
    [
      'Every battery has a small **resistance** inside, R. The current I has to pass it, and this costs voltage.',
      'The chart shows a battery of 36 volts. With 5 amperes the curve falls slowly. With 60 amperes it lies **4 to 5 volts lower** all the time.',
      'Most devices need a lowest voltage, here 30 volts. With the small current it is reached after 97% of the charge, with the large one after 83%.',
      'So a battery can be too weak although it is not empty.',
    ],
    `VOLTAGE UNDER LOAD (4 min)
U voltage at the plug, U0 voltage without load, I current, R inner resistance.
The pack: ten cells in a row, two rows, as on the slide after the next. One cell 15 milliohm (Molicel P45B, data sheet, measured with direct current at half charge), ten in a row and two side by side: 10 x 0.015 / 2 = 0.075 ohm. 5 A cost 0.4 V, 60 A cost 4.5 V. Our model uses this one value from full to empty. In a real cell it changes with the charge and the temperature, and it is largest when the cell is almost empty.
The curve without load is a typical one, drawn for this course. It is not from a data sheet. A real cell warms up under load, and then its resistance falls a little.

THE HEAT: 60 A x 60 A x 0.075 ohm = 270 W inside the battery. With 5 A only 2 W.

IN THE EXERCISE this happens at 2 m/s: the battery switches off 47 m from home, and the gauge still shows 4.5 Wh.`,
  );
  lines(s, strs(J.sag.q), [['5 A', J.sag['5'], 's'], ['60 A', J.sag['60'], 'a'], ['lowest voltage', J.sag.q.map(() => 30), 'g']], 5.7, 1.35, 7.03, 3.85, {
    title: 'Voltage of a 36 V battery while it empties', xt: 'Used, in percent', xu: 20, xf: '0', x0: 0, x1: 100, lo: 26, hi: 42, unit: 4, fmt: '0',
    alt: 'Line chart: with 5 amperes the voltage falls from 41.6 to 30 volts after 97 percent, with 60 amperes it lies 4 to 5 volts lower and reaches 30 volts after 83 percent',
  });
  formula(s, eq('sag'), ['[[s|U]] voltage at the plug', 'U₀ without load, [[a|I]] current, R resistance', '60 A × 0.075 Ω = **4.5 V**'], 5.7, 5.3, 7.03, 1.15, { fs: 23, split: 2.7, size: 14.5 });
  src(s, 'Own calculation. Resistance of one cell: ' + D.cite('molicel_p45b') + '.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G11', 'a cell as a circuit');

  s = D.slide(
    'Text left',
    'Why does the computer restart?',
    [
      'A motor that stands still takes far more current than one that turns. So the moment of starting is the hardest one for the battery.',
      'In the morning the voltage dips to 10 volts. The computer needs 9, so all is well.',
      'In the afternoon the battery is lower. The same dip now goes **below 9 volts for 41 milliseconds**. The computer restarts.',
      'The report says: “The program crashes, but only in the afternoon.” The fault is not in the program.',
    ],
    `BROWN-OUT (3 min)
Own simulation: battery of three cells in a row, together with plug and cable 0.13 ohm, two motors that start at the same moment (1.1 ohm each), computer 20 W. Full 12.6 V, low 10.8 V. Lowest voltage 9.98 and 8.49 V. The 9 V limit is an example; look at the data sheet of your converter.

HOW TO FIND IT: record the voltage at least 1,000 times per second, or use a voltmeter with a "min" key. A log with one value per second does not see 41 milliseconds.

REMEDIES: accelerate more gently in software (free), shorter and thicker cables, start the motors one after the other, an own voltage converter with a capacitor for the computer, a larger battery.

Ask: "Which of these five would you try first?" The one in software: it takes ten minutes and shows whether the idea is right.`,
  );
  lines(s, J.dip.t.map((v) => String(v + 50)), [['full battery', J.dip.full, 's'], ['low battery', J.dip.low, 'a'], ['computer needs', J.dip.t.map(() => 9), 'g']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Voltage when two motors start together', xt: 'Time in milliseconds, the motors start at 50', xu: 50, xf: '0', x0: 0, x1: 400, lo: 8, hi: 13, unit: 1, fmt: '0',
    alt: 'Line chart: when the motors start the voltage of the full battery dips from 12.4 to 10 volts, that of the low battery from 10.5 to 8.5 volts, below the 9 volts that the computer needs',
  });
  note('First remedy, free of charge: **let the software start the motors more gently.**', 5.7, 5.45, 7.03, 0.95);
  src(s, 'Own simulation with example values.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G15', 'cables, fuses, capacitor');

  s = D.slide(
    'Text left',
    'Cells in a row and side by side',
    [
      'One NMC cell has 3.6 volts. If you connect cells **in a row**, the voltages add up. This is called series, S.',
      'If you connect them **side by side**, the ampere-hours add up. This is called parallel, P.',
      'A pack called **10S2P** has ten cells in a row, and two such rows side by side: 20 cells, 36 volts, 9 ampere-hours, 324 watt-hours.',
      'Buy such a pack finished, with its protection board and its charger. Welding cells yourself is dangerous.',
    ],
    `SERIES AND PARALLEL (3 min)
With the example cell (3.6 V, 4.5 Ah, 16.2 Wh): voltage 10 x 3.6 = 36 V, charge 2 x 4.5 = 9 Ah, energy 20 x 16.2 = 324 Wh. The cells weigh at most 20 x 70 g = 1.4 kg.

QUICK EXERCISE: "I need 14.4 V and 9 Ah. How many of these cells?" 4S2P, 8 cells.

WHY NOT BUILD IT YOURSELF: a slip of the screwdriver between two contacts is a short circuit. There is no switch inside a cell that you could turn off. Too much heat while soldering damages the separator. Two rows that are not equally full push a large current into each other when they are connected. In this course we only calculate packs. We buy them.`,
  );
  {
    const cell = (x, y, c, w = 0.5, h = 0.82) => {
      s.addShape(S.roundRect, { x, y: y + 0.08, w, h, rectRadius: 0.06, fill: { color: c }, line: { type: 'none' }, objectName: 'Cell' });
      s.addShape(S.rect, { x: x + w / 2 - 0.1, y, w: 0.2, h: 0.09, fill: { color: X.G }, line: { type: 'none' }, objectName: 'Cell contact' });
    };
    D.card(s, 5.7, 1.35, 4.35, 1.6);
    D.txt(s, '**In a row (S):** voltages add up', { x: 5.9, y: 1.42, w: 4, h: 0.35, fontSize: 15 });
    [0, 1, 2, 3].forEach((i) => {
      cell(5.95 + i * 0.78, 1.88, X.S);
      if (i < 3) D.line(s, 6.45 + i * 0.78, 2.35, 6.73 + i * 0.78, 2.35, { w: 3 });
    });
    D.txt(s, '14.4 V', { x: 9.0, y: 2.0, w: 1.0, h: 0.6, fontSize: 18, bold: true, color: X.S, valign: 'middle' });
    D.card(s, 10.2, 1.35, 2.53, 1.6);
    D.txt(s, '**Side by side (P)**', { x: 10.35, y: 1.42, w: 2.3, h: 0.35, fontSize: 15 });
    [0, 1].forEach((i) => cell(10.45 + i * 0.6, 1.88, X.T));
    D.txt(s, '9 Ah', { x: 11.75, y: 2.0, w: 0.95, h: 0.6, fontSize: 18, bold: true, color: X.T, valign: 'middle' });
    D.card(s, 5.7, 3.1, 7.03, 2.25);
    D.txt(s, '**10S2P:** ten in a row, two rows', { x: 5.9, y: 3.15, w: 5, h: 0.35, fontSize: 15 });
    [0, 1].forEach((r) =>
      [...Array(10).keys()].forEach((i) => {
        cell(5.95 + i * 0.52, 3.6 + r * 0.86, r ? X.T : X.S, 0.38, 0.62);
        if (i < 9) D.line(s, 6.33 + i * 0.52, 3.98 + r * 0.86, 6.47 + i * 0.52, 3.98 + r * 0.86, { w: 2.5 });
      }),
    );
    D.line(s, 5.82, 3.98, 5.82, 4.84, { w: 2.5 });
    D.line(s, 5.82, 3.98, 5.95, 3.98, { w: 2.5 });
    D.line(s, 5.82, 4.84, 5.95, 4.84, { w: 2.5 });
    D.line(s, 11.01, 3.98, 11.14, 3.98, { w: 2.5 });
    D.line(s, 11.01, 4.84, 11.14, 4.84, { w: 2.5 });
    D.line(s, 11.14, 3.98, 11.14, 4.84, { w: 2.5 });
    D.txt(s, ['36 V', '9 Ah'], { x: 11.4, y: 3.75, w: 1.2, h: 1.2, fontSize: 21, bold: true, color: X.A, valign: 'middle' });
    note('20 cells × 16.2 Wh = **324 Wh**', 5.7, 5.5, 7.03, 0.9, { fs: 20 });
  }
  src(s, 'Example cell with 3.6 V and 4.5 Ah: ' + D.cite('molicel_p45b') + ', data sheet.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'A “36 V battery” has 42 V when it is full',
    [
      'The 36 volts on the label are an average. A full NMC cell has 4.2 volts, an empty one 2.5.',
      'So ten cells in a row swing between **42 and 25 volts**.',
      'Everything connected must survive this range. A converter “for at most 40 V” fails with the full battery.',
      'Leave some room: braking motors push the voltage up even further.',
    ],
    `THE RANGE (2 min)
10 x 4.2 = 42 V. 10 x 2.5 = 25 V. In practice one stops earlier, at about 3.0 V per cell, because the cell then lives longer.

BRAKING: a motor that brakes works as a generator. If the battery is full, the energy has no place to go, and the voltage rises. Lecture A4 shows this for motor drivers.

FOR LFP: 3.2 V on average, 3.65 V full. A pack with twelve LFP cells in a row has 38.4 V on its label and 43.8 V when it is full.

Ask: "A converter accepts 10 to 30 V. Which battery may you connect: 3S, 6S or 8S?" 3S has 12.6 V when full, 6S has 25.2 V, 8S has 33.6 V. So 3S (never below 10 V, please) and 6S.`,
  );
  big(s, 5.7, 1.35, 2.25, '42 V', 'full: 10 × 4.2 V', X.A, 1.9);
  big(s, 8.09, 1.35, 2.25, '36 V', 'on the label: 10 × 3.6 V', X.S, 1.9);
  big(s, 10.48, 1.35, 2.25, '25 V', 'empty: 10 × 2.5 V', X.T, 1.9);
  D.table(
    s,
    [
      ['Cells in a row', 'Label', 'Full', 'Typical use'],
      ['3S', '10.8 V', '12.6 V', 'small robot'],
      ['6S', '21.6 V', '25.2 V', 'drone, small arm'],
      ['13S', '46.8 V', '54.6 V', 'the “48 V” class'],
    ],
    { x: 5.7, y: 3.5, w: 7.03, colW: [1.7, 1.2, 1.2, 2.93], fs: 16, rowH: [0.48, 0.55, 0.55, 0.55] },
  );
  note('Plan with the **full** and with the **empty** battery.', 5.7, 5.8, 7.03, 0.65);
  src(s, 'Voltages of one cell: ' + D.cite('molicel_p45b') + ', data sheet.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Why do larger robots use 48 volts?',
    [
      'With four times the voltage, the same power needs a **quarter of the current**.',
      'The heat in a cable grows with the current squared: only **one sixteenth** remains.',
      'Why not 400 volts? They can kill. A standard for electronic devices calls up to 60 volts direct voltage safe to touch when dry.',
      'A full “48 V” battery with 13 cells in a row has 54.6 volts.',
    ],
    `48 VOLTS (2 min)
Example: 480 W through a cable with 20 milliohm (there and back).
12 V: 40 A, heat 40 x 40 x 0.02 = 32 W. 24 V: 20 A, 8 W. 48 V: 10 A, 2 W.

THE 60 V: the standard IEC 62368-1 for electronic devices calls direct voltage up to 60 V a source that everybody may touch in normal operation. Other standards have other limits for wet surroundings, which are lower. Laws for vehicles have their own values.

"SAFE TO TOUCH" IS NOT "SAFE": a wrench across the contacts of a 48 V battery makes a current of hundreds of amperes, melts metal and burns the hand. The danger here is the current through the metal, not through the body. Take off rings and watches before you work on a battery.`,
  );
  D.table(
    s,
    [
      ['480 W with', 'Current', 'Heat in the cable'],
      ['12 V', '40 A', '32 W'],
      ['24 V', '20 A', '8 W'],
      ['48 V', '10 A', '[[k|2 W]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.3, 2.1, 2.63], fs: 19, rowH: [0.55, 0.68, 0.68, 0.68] },
  );
  note('**Safe to touch does not mean safe.** A tool across the contacts melts and burns. Take off rings and watch, and take the battery out before you work.', 5.7, 4.3, 7.03, 1.7, { fs: 18 });
  src(s, 'Cable with 20 mΩ. Limit of 60 V: IEC 62368-1, explained in ' + D.cite('ul_62368') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The weakest cell decides',
    [
      'No two cells are exactly equal. After some months one is behind the others.',
      'Charging must stop when the **first** cell is full. Driving must stop when the **first** cell is empty. So the whole pack is only as good as its weakest cell.',
      'In the picture on the left, cell 3 is 18% behind. Only 82% of the pack can be used.',
      '**Balancing** helps: the full cells lose a little, until the slow one has caught up.',
    ],
    `BALANCING (3 min)
Left: charging stops at cell 1, driving stops at cell 3, although all cells are healthy. 0.82 x 9 Ah = 7.4 Ah.
Right: the small yellow zigzags are resistors. They turn the surplus of the full cells into heat. After that all four are equal.

This is called passive balancing, and it is slow. Many packs do it near the end of charging, as in our picture. Then a robot that is always taken off the charger at 90 percent may never be balanced. Other boards balance also while the battery rests: the maker of the pack sets this in the board (example: technical reference manual of the chip BQ76952, Texas Instruments, section 10.1). So look into the manual, and make a complete charge from time to time if the maker asks for it.

WHY STOP AT THE FIRST: a cell that is too full gets hot and can catch fire. A cell that is too empty is damaged and may fail at the next charge.`,
  );
  await fig(s, G + P + 'slide10_topic3_bms.gif', 'Animation: without balancing charging stops at the first full cell and driving at the first empty cell, with balancing all four cells are full and empty together', {
    key: 'One cell that is behind makes the whole battery small. **Balancing helps it to catch up.**',
  });

  s = D.slide(
    'Text left',
    'The board that watches the cells',
    [
      'Every lithium battery needs a small protection board, the **battery management system** (BMS).',
      'It measures the voltage of each cell, the current and the temperature. If one value is wrong, it opens a switch, and the battery is off.',
      'This is good for the battery, but hard for the robot: it goes dark at once, perhaps on a staircase.',
      'So the robot should ask the BMS all the time and find a safe place **before** the switch opens.',
    ],
    `BATTERY MANAGEMENT (3 min)
Go through the three reasons in the picture.

TALKING TO THE ROBOT: a good BMS reports voltage, current, temperature and state of charge over a data line (A3). The state of charge in percent is an estimate. How it is made: A5.G12.

NEVER USE A LITHIUM BATTERY WITHOUT THIS BOARD. Finished batteries have it inside. Packs for model aircraft often do not! They need a special charger that watches each cell, and somebody who watches the charger.

Ask: "What should a walking robot do when the BMS warns?" Sit down. That is why it needs a warning minutes before.`,
  );
  await fig(s, A + P + 'topic3_board.png', 'Drawing: four cells in a row, a protection board that measures every cell and opens the switch between battery and robot. Three reasons: a cell too full or too empty, too much current, too hot or too cold', {
    key: 'A warning minutes before is worth more than a perfect switch.',
  });
  D.deeper(s, 'A5.G12', 'how full is it?');

  s = D.slide(
    'Text left',
    'Where does the power go?',
    [
      'Write a list, as for shopping. Everything that needs power gets a line. Then add up.',
      'Our courier needs 26 watts to roll along a flat road at walking speed. But **40 watts are always on**: computer, laser scanner, cameras, radio, motors that wait.',
      'They run while the robot drives, and also while it stands at a red light.',
      'Predict: how long does the battery of 36 watt-hours last if the courier only stands still?',
    ],
    `THE POWER LIST (3 min)
The list is our own example with realistic sizes: 22 + 8 + 4 + 2 + 4 = 40 W always on, 26 W for driving at 1 m/s on a flat road. Total 66 W.
ANSWER to the question: 36 / 40 = 0.9 h = 54 minutes. It is on the next slide.

IS THIS TYPICAL? For many small wheeled robots, yes: the parts that are always on take a large share. Mei and others measured this on a research robot and used it to plan its speed. For a walking robot or a drone the motors dominate.

HOW TO GET THE NUMBERS: put a power meter for direct current between battery and robot. Switch on one thing after the other and write down the difference. Data sheets often give only the largest value.

PART-TIME WORKERS: an arm that needs 200 W but moves only 10 percent of the time counts as 20 W.`,
  );
  bar(s, ['Driving, 1 m/s', 'Waiting motors, lamps', 'Radio', 'Cameras', 'Laser scanner', 'Computer'], [26, 4, 2, 4, 8, 22], [HX.t, HX.s, HX.s, HX.s, HX.s, HX.a], 5.7, 1.35, 7.03, 3.95, {
    hi: 30, unit: 10, title: 'Power of the courier robot, in watts', alt: 'Bar chart: computer 22 watts, laser scanner 8, cameras 4, radio 2, waiting motors 4, driving 26',
  });
  note('40 W always on + 26 W for driving = **66 W**', 5.7, 5.5, 7.03, 0.9, { fs: 21 });
  src(s, 'Example values of this course. Measured on a real robot: ' + D.cite('mei2006') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'What does a better computer cost? Minutes',
    [
      'Standing still, the courier lasts 54 minutes. Driving, it lasts 33.',
      'Now somebody wants a larger neural network. It needs a larger computer, 60 watts more. The time falls to **17 minutes**. Half of the run time is gone.',
      'So each model has a price in minutes. Ask for this price before you choose the model.',
      'Cheaper ideas: run the large network only when something moves. Take fewer pictures per second. Use a smaller model.',
    ],
    `THE PRICE OF A MODEL (3 min)
36 / 40 = 0.90 h = 54 min. 36 / 66.2 = 33 min. With 60 W more: 36 / 126.2 = 17 min.

FOR THE CLASS: "Your new network finds two percent more weeds, but needs 25 W more. Do you take it?" 36 / 91.2 = 24 minutes instead of 33. The robot sees more and drives a quarter less. On a field it finds fewer weeds per charge. So the right measure is weeds per charge, not percent in the test.

SENDING PICTURES TO A SERVER saves computing power, but the radio needs power, too, and the answer comes later or not at all.

LINK: how to make networks smaller is a topic of D4.2.`,
  );
  bar(s, ['Driving, computer +60 W', 'Driving, computer +25 W', 'Driving', 'Standing still'], [17, 24, 33, 54], [HX.a, HX.t, HX.s, HX.g], 5.7, 1.35, 7.03, 3.6, {
    hi: 60, unit: 20, title: 'Run time of the courier, in minutes', alt: 'Bar chart: standing still 54 minutes, driving 33, driving with 25 watts more 24, driving with 60 watts more 17',
  });
  note('Compare robots by **work per charge**, for example parcels or weeds. A slightly better model that halves the run time is a worse robot.', 5.7, 5.2, 7.03, 1.2, { fs: 17 });
  src(s, 'Calculated for the courier robot of this course.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'What does one kilometre cost?',
    [
      'A courier is paid for distance. So we ask: how many watt-hours for one **kilometre**?',
      'This is power divided by speed. 1 metre per second is 3.6 kilometres per hour.',
      'The result: 18.4 watt-hours. But look where they go. **11.1 of them feed the parts that are always on.** Only 7.3 move the robot.',
      'Predict: is it cheaper to drive at half the speed?',
    ],
    `ENERGY PER DISTANCE (3 min)
E / d = P / v. With P in watts and v in m/s this gives joules per metre; divided by 3.6 it is watt-hours per kilometre.
66.3 / 3.6 = 18.4 Wh/km (66.3 W before rounding to 66). Always on: 40 / 3.6 = 11.1. Driving: 26.3 / 3.6 = 7.3.

IN SMALL STEPS: 1,000 m at 1 m/s take 1,000 s = 0.278 h. 0.278 h x 66.3 W = 18.4 Wh.

ANSWER to the question, on the next slide: no. At 0.5 m/s the kilometre takes twice as long, and the 40 W are paid twice as long: 28.1 Wh.

For comparison of robots with different mass one divides by the weight, too: the cost of transport, A5.G16.`,
  );
  formula(s, eq('epm'), null, 5.7, 1.35, 2.4, 1.5, { fs: 26 });
  formula(s, eq('epmn'), null, 8.26, 1.35, 4.47, 1.5, { fs: 21 });
  {
    const k = 7.03 / 18.4;
    s.addShape(S.rect, { x: 5.7, y: 3.65, w: 11.1 * k, h: 0.95, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Always on 11.1 Wh' });
    s.addShape(S.rect, { x: 5.7 + 11.1 * k, y: 3.65, w: 7.3 * k, h: 0.95, fill: { color: X.T }, line: { type: 'none' }, objectName: 'Driving 7.3 Wh' });
    D.txt(s, 'always on: 11.1 Wh', { x: 5.7, y: 3.65, w: 11.1 * k, h: 0.95, fontSize: 19, bold: true, color: X.W, align: 'center', valign: 'middle' });
    D.txt(s, 'driving: 7.3 Wh', { x: 5.7 + 11.1 * k, y: 3.65, w: 7.3 * k, h: 0.95, fontSize: 19, bold: true, color: X.W, align: 'center', valign: 'middle' });
    D.txt(s, 'One kilometre at 1 m/s, flat road: 18.4 Wh', { x: 5.7, y: 3.15, w: 7.03, h: 0.4, fontSize: 17, bold: true });
  }
  note('A slow robot pays for its computer longer.', 5.7, 5.2, 7.03, 0.95, { fs: 20 });
  src(s, 'Calculated for the courier robot of this course.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'There is a best speed',
    [
      'If the robot crawls, the parts that are always on empty the battery while little happens (orange). If it races, the motors do (violet).',
      'Between them lies the cheapest kilometre. For the courier it is at about **1.4 metres per second**, a brisk walk: 17.0 watt-hours.',
      'At 0.5 metres per second one kilometre costs 28.1 watt-hours, 65% more.',
      'The more the computer needs, the higher is this speed. It is the cheapest speed, not always the safest. In the exercise you compare four speeds.',
    ],
    `BEST SPEED (4 min)
The sum of a falling and a rising curve has a lowest point.
Model of the courier (the same as in the exercise): driving force = 40 kg x 9.81 x 0.03 for rolling + 4 v² for air and everything else that grows with speed. Motors and gears pass on 60 percent. Always on: 40 W.
0.5 m/s: 28.1 Wh/km. 1 m/s: 18.4. 1.44 m/s: 17.0. 2 m/s: 18.4.
28.1 / 17.0 = 1.65.

PEOPLE DO THE SAME: the body also burns energy while standing. Ralston measured in 1958 that people walk by themselves near the speed that costs the least energy per metre.

THE MINIMUM IS FLAT: between 1 and 2 m/s the price changes by only 8 percent. So choose the speed that is safest in this range.

Ask: "The robot gets a computer with 100 W instead of 40. Where does the best speed go?" To 1.96 m/s. Derivation: A5.G16.`,
  );
  lines(s, strs(J.speed.v), [['sum', J.speed.all, 'k'], ['always on', J.speed.comp, 'a'], ['driving', J.speed.mot, 't']], 5.7, 1.35, 7.03, 4.0, {
    title: 'Energy for one kilometre, in watt-hours', xt: 'Speed in metres per second', xu: 0.5, xf: '0.0', x0: 0, x1: 2.5, lo: 0, hi: 50, unit: 10, fmt: '0',
    alt: 'Line chart: the share of the parts that are always on falls with the speed, the share of driving rises, the sum has its lowest point of 17 watt-hours at 1.4 metres per second',
  });
  note('Driving slowly does not always save energy.', 5.7, 5.5, 7.03, 0.9, { fs: 20 });
  src(s, 'Calculated for the courier robot. Walking people: ' + D.cite('ralston1958') + '.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G16', 'best speed, derived');

  s = D.slide(
    'Text left',
    'The label tells only half of the story',
    [
      'The label says 36 watt-hours. That is a new battery at 20 °C that is emptied to the end.',
      'The robot lives in another world. We keep 10% as a reserve. After some hundred charges 80% of the capacity is left. In the cold perhaps three quarters of this come out.',
      'What remains is 19.4 watt-hours, **little more than half**. The courier drives 18 minutes instead of 33.',
      'So plan with the old battery on a cold day.',
    ],
    `PLANNING VALUE (2 min)
36 x 0.9 = 32.4. 32.4 x 0.8 = 25.9. 25.9 x 0.75 = 19.4 Wh. 19.4 / 36 = 54 percent. 19.4 / 66.2 = 0.29 h = 18 minutes.

The three factors are planning values of this course. How much a cell gives in the cold depends on its type and on the current; look at the data sheet or measure it.

BUY LARGER: if the robot needs 36 Wh on its worst day, the battery must have 36 / 0.54 = 67 Wh on its label.

Ask: "Your laptop promises 12 hours. How many do you get?" The same game.`,
  );
  bar(s, ['... on a cold day (× 0.75)', '... after some hundred charges (× 0.8)', 'With 10% reserve (× 0.9)', 'On the label'], [19.4, 25.9, 32.4, 36], [HX.a, HX.p, HX.t, HX.s], 5.7, 1.35, 7.03, 3.9, {
    hi: 40, unit: 10, fmt: '0.0', title: 'Energy that you can plan with, in watt-hours', alt: 'Bar chart: 36 watt-hours on the label, 32.4 with reserve, 25.9 when old, 19.4 on a cold day',
  });
  note('Need 36 Wh on the worst day? Then buy **67 Wh**.', 5.7, 5.45, 7.03, 0.95, { fs: 20 });
  src(s, 'The three factors are planning values of this course.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'In the cold the battery switches off early',
    [
      'The gauge counts the watt-hours that went out. It does not know that the battery is cold.',
      'In a cold battery everything moves more slowly. Less energy comes out, and the resistance is higher. The voltage falls earlier.',
      'The orange curve ends while the gauge still shows **more than 10 watt-hours**. On a hill it ends even earlier.',
      'And one strict rule: **never charge a lithium battery below 0 °C**, unless its data sheet allows it. Metal can grow inside the cell and damage it for ever.',
    ],
    `COLD (3 min)
The curves come from the battery model of the exercise (six cells in a row, 36 Wh, the courier at 66 W on a flat road). "Cold" means there: 25 percent less capacity and a resistance that is 2.4 times as high. The electronics switch off at 3.0 V per cell, 18 V in total.
Warm: 35.1 Wh come out. Cold: 24.8 Wh, the gauge shows 11.2. On a hill (119 W) the voltage falls earlier: in experiment 5 of the exercise the battery switches off on the hill, and the gauge shows 13.4.

CHARGING IN THE COLD: lithium then settles as metal on the graphite instead of moving into it (lithium plating). The cell loses capacity, and the metal can later cause a short circuit. Waldmann and others give an overview. Good batteries refuse to charge below 0 °C. The data sheet of our example cell allows charging from 0 to 60 °C, discharging from -40 to 60 °C.

IN PRACTICE: keep the battery warm before the start. While it works it warms itself.`,
  );
  lines(s, strs(J.cold.x), [['warm', J.cold.warm, 's'], ['cold', J.cold.cold, 'a'], ['switches off', J.cold.x.map(() => 18), 'g']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Voltage of the courier battery while driving', xt: 'Taken out, in watt-hours', xu: 6, xf: '0', x0: 0, x1: 36, lo: 16, hi: 26, unit: 2, fmt: '0',
    alt: 'Line chart: the warm battery falls to the switch-off voltage of 18 volts after 35 watt-hours, the cold battery already after 25',
  });
  note('Below 0 °C: **bring it inside, let it get warm, then charge.**', 5.7, 5.45, 7.03, 0.95, { fs: 19 });
  src(s, 'Curves: battery model of the exercise. Charging: ' + cites('waldmann2018', 'molicel_p45b') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Charging is part of the working day',
    [
      'A robot that charges does not work. So its share of working time counts.',
      'Spot runs for 90 minutes. After 50 minutes of charging its battery is at 80%, but it is full only after 2 hours.',
      'So it can be wise to drive away at 80%. The share of working time rises from 43% to 59%.',
      'Changing the battery takes only minutes. But you need a second battery, a charger beside the robot, and a person or a machine.',
    ],
    `CHARGING TIME (3 min)
Data sheet of Spot at 25 °C: 80 percent in 50 minutes, 100 percent in 2 hours; average run time 90 minutes.
Full charge: 90 / (90 + 120) = 43 percent. To 80 percent: 0.8 x 90 = 72 minutes of work, 72 / (72 + 50) = 59 percent. Change in 3 minutes (our assumption): 90 / 93 = 97 percent.
HOW MANY BATTERIES? Two are enough if the empty one is full again before the next change. The data sheet names 60 minutes on the separate charger, and the robot runs for 90. If a charge takes longer than the robot runs, you need a third battery, or the 97 percent are not reached. (Data sheet of Spot, read in December 2026.)
In a shift of 8 hours: 3.4, 4.7 and 7.7 hours of work. The way to the charger is not counted.

WHY IS THE LAST PART SLOW? Near the end the voltage of the cells must not rise any more. So the charger gives less and less current. Like filling a glass to the brim. A5.G13 shows the curves.

Ask: "Five robots or two robots and ten batteries?" There is no general answer. Count the price of robots, batteries and people.`,
  );
  D.table(
    s,
    [
      ['Spot', 'Works', 'Charges', 'Share of work'],
      ['charge to 100%', '90 min', '120 min', '43%'],
      ['charge to 80%', '72 min', '50 min', '**59%**'],
      ['change the battery', '90 min', '3 min', '**97%**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.5, 1.35, 1.45, 1.73], fs: 17, rowH: [0.55, 0.68, 0.68, 0.68] },
  );
  {
    const m = 7.03 / 122;
    D.txt(s, 'One round with 80%, in minutes', { x: 5.7, y: 4.2, w: 7.03, h: 0.35, fontSize: 15, bold: true });
    s.addShape(S.rect, { x: 5.7, y: 4.6, w: 72 * m, h: 0.7, fill: { color: X.S }, line: { type: 'none' }, objectName: 'Works 72 minutes' });
    s.addShape(S.rect, { x: 5.7 + 72 * m, y: 4.6, w: 50 * m, h: 0.7, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Charges 50 minutes' });
    D.txt(s, 'works 72', { x: 5.7, y: 4.6, w: 72 * m, h: 0.7, fontSize: 18, bold: true, color: X.W, align: 'center', valign: 'middle' });
    D.txt(s, 'charges 50', { x: 5.7 + 72 * m, y: 4.6, w: 50 * m, h: 0.7, fontSize: 18, bold: true, color: X.W, align: 'center', valign: 'middle' });
  }
  note('72 / (72 + 50) = **59%** of the time at work', 5.7, 5.55, 7.03, 0.85, { fs: 19 });
  src(s, D.cite('spot_datasheet') + ', data sheet. Changing in 3 minutes: assumed.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G13', 'the best moment to stop');

  s = D.slide(
    'Text left',
    'Plan the way home, piece by piece',
    [
      'The way home can cost more than the way out. Our street goes downhill at the beginning, so it goes **uphill at the end**.',
      'Cut the way home into pieces. Each piece has its own power. Flat: 66 watts. Uphill: 119 watts.',
      'For each piece: power times metres, divided by speed and by 3600. Then add up, and add a reserve.',
      'The robot turns round when the gauge falls below this sum. In the exercise you write exactly this function.',
    ],
    `THE WAY HOME (4 min)
E = P d / (3600 v): E in watt-hours, P in watts, d in metres, v in metres per second. 3600 because an hour has 3600 seconds.

THE EXAMPLE is the street of the exercise at 1 m/s. The robot is 700 m from home. 400 m uphill: 119 x 400 / 3600 = 13.2 Wh. 300 m flat: 66 x 300 / 3600 = 5.5 Wh. Sum 18.7, with a reserve of 3 Wh: 21.7 Wh.
The first 400 m downhill cost only 40 W: 4.4 Wh. The same piece uphill costs three times as much.

IN THE EXERCISE the hill is 400 m long and the street has 1,200 m. Your program does this calculation for every place on the way. The two cases in the code: is the robot still on the hill, or already behind it? min() and max() do this in one line.

HOW LARGE A RESERVE? Head wind, an old battery, a detour, a person who stands in the way. A5.G16 calculates it from 100,000 simulated trips.`,
  );
  await fig(s, A + P + 'topic3_way_home.png', 'Drawing: the robot is 700 metres from home. 300 metres flat cost 5.5 watt-hours, 400 metres uphill 13.2, with a reserve of 3 the sum is 21.7 watt-hours', {});
  formula(s, eq('way'), ['[[a|E]] energy in Wh, P power in W', 'd distance in m, v speed in m/s', '3600 seconds are one hour'], 5.7, 4.75, 7.03, 1.65, { fs: 25, split: 2.9, size: 16 });
  src(s, 'Values of the courier robot at 1 m/s, hill of 8%.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G16', 'how large a reserve?');

  s = D.slide(
    'Text left',
    'What can go wrong in a battery?',
    [
      'Lithium batteries are in every phone, and nearly always nothing happens. But when something happens, it is fast.',
      'The danger is **heat that makes more heat**. Above a certain temperature a cell begins to heat itself. Then it can hardly be stopped, and it heats its neighbours. This is called thermal runaway.',
      'Four common causes: a short circuit, too much charge, damage, and heat from outside.',
      'You can do something against all four. The next slides say what.',
    ],
    `THERMAL RUNAWAY (3 min)
Go through the picture from left to right.
SHORT CIRCUIT: metal joins plus and minus, for example a wrench, a ring, a loose screw in the housing, keys in the same bag. The current is limited only by the small inner resistance.
TOO FULL: a wrong charger, or a charger without protection.
DAMAGE: a fall or a nail damages the separator. It can also happen days later.
HEAT FROM OUTSIDE: a car in the summer sun, a battery next to a hot motor.

Feng and others describe the chain of reactions. In the test of Golubkov and others the self-heating began at 149 to 195 °C, and single cells reached more than 800 °C.

HOW MUCH ENERGY: the pack with 324 Wh could lift a car of 1.2 tonnes almost 100 m high.

This slide is not meant to frighten. It explains the rules on the next one.`,
  );
  await fig(s, A + P + 'topic3_danger.png', 'Drawing: short circuit, too much charge, damage and heat from outside make a cell hot. Then it heats itself faster and faster: fire, poisonous smoke, and the next cell', {
    key: 'The rules on the next slides are made to stop the chain **before** the orange box.', fs: 17,
    src: cites('feng2018', 'golubkov2014') + '.',
  });
  D.deeper(s, 'A5.G14', 'when a cell runs away');

  s = D.slide(
    'Title only',
    'Charge it safely, at home and in the laboratory',
    null,
    `CHARGING RULES (3 min)
Do not skip this slide if students work with lithium batteries.
The rules follow the advice of the UK Department for Transport, the National Fire Chiefs Council and the London Fire Brigade for electric bicycles. Their batteries are of the same kind and size as those of robots.

FOR THE LABORATORY: one fixed place for charging, on stone, tiles or metal, nothing that burns near it, a smoke detector above it, not in front of the only door. A note on the wall: who is charging what, since when, which telephone number.

CHARGERS: the right voltage is not enough. The charger must be made for this type and this number of cells. A charger for LFP and one for NMC look the same.

MAINS VOLTAGE: never open a charger. Inside is 230 V, and its capacitors stay charged after you pull the plug.

MODEL AIRCRAFT PACKS without a protection board need a balancing charger and a person who stays in the room.

Ask: "Who has charged a phone under the pillow?" Now you know why the instructions forbid it.`,
  );
  D.table(
    s,
    [
      ['', '[[k|Do]]', '[[a|Do not]]'],
      ['**Charger**', 'The one that belongs to this battery', 'Another one “with the same plug”'],
      ['**Place**', 'Stone or metal, nothing near that burns', 'Sofa, bed, the way to the only exit'],
      ['**Time**', 'While you are awake and in the room', 'During the night, or when you are away'],
      ['**Temperature**', 'Let a hot or a cold battery reach room temperature first', 'Cover it, or charge it below 0 °C'],
      ['**Work on the robot**', 'Arm on a support, battery out, contacts covered', 'Tools or rings near open contacts'],
      ['**Repair**', 'Buy a new pack from the maker', 'Open a pack or a charger, solder on cells'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 5.2, 4.53], fs: 17, rowH: [0.45, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  src(s, 'After ' + D.cite('govuk_ebike') + ', written with the National Fire Chiefs Council and the London Fire Brigade.', 0.6, 6.55, 12.1);

  s = D.slide(
    'Title only',
    'Swollen, hot, smoking: what do you do?',
    null,
    `WARNING SIGNS (3 min)
READ THE CARDS FROM LEFT TO RIGHT. One sign of the left card is enough. Then only the left card counts, also if the battery fell before.

SWOLLEN: gas has formed inside. Do not press, do not pierce, do not charge. The battery belongs to a collection point for batteries, never in the household waste: lithium batteries start fires in waste trucks and recycling plants. Ask the shop or the city where the collection point is. Tell them that it is damaged.

AFTER A FALL: damage inside cannot be seen. A cell can catch fire later without warning. Do not use it and do not charge it. Carry it only if three things are true: it is cool, it shows no warning sign (not swollen, not leaking, no smell, no sound), and you can carry it without danger. Then take it outside carefully and put it on stone, away from people and from everything that burns. Have it checked by the maker, or replace it. If one of the three is not true, the other two cards count.

WITH A WARNING SIGN (swollen, leaking, too hot, smell): switch the charger off if you can do it safely. Take the battery outside only if it is not smoking and not getting hotter. If you are not sure, do not touch it: everybody out, and call 112. In the laboratory the person who is responsible decides.

SMOKE MEANS: the fire has already started. A hiss, a cracking sound or a battery that gets hotter quickly means that it can start at any moment: do the same. The smoke is poisonous. Everybody out, close the door, call 112. This number works in Türkiye and in the whole European Union. Say "lithium battery". Do not go back for the robot, and do not try to put it out. Do not open the door again to look: gas without flames can collect in the room, and with fresh air it can explode (A5.G14). Leave this to the fire brigade.

FOR TEACHERS: practise the sentence for the telephone once: where, what, how many people.`,
  );
  cards(
    [
      ['It smokes, burns or hisses', ['**Or it gets hotter quickly.** The smoke is poisonous.', '**Everybody out. Close the door. Stay out. Call 112, say “lithium battery”.**'], X.A],
      ['It looks or smells wrong', ['Swollen, leaking, much too hot, a strange smell', '**Stop using it. Keep people away. Unplug the charger only if this is safe. Tell the teacher.**'], 'B9770E'],
      ['It fell, or it was in a crash', ['You cannot see the damage inside. It may catch fire later.', '**Do not use or charge it. Is it cool, without warning signs, and safe to carry? Then put it outside on stone, and replace it.**'], X.T],
    ],
    0.6, 1.35, 12.13, 3.55, { f1: 22, f2: 20, hh: 0.6 },
  );
  note('**Check the left card first.** Old or damaged batteries go to a **collection point**, never into the waste bin.', 0.6, 5.2, 12.13, 0.95, { fs: 19 });
  src(s, 'After ' + D.cite('govuk_ebike') + '.', 0.6, 6.55, 12.1);

  s = D.slide(
    'Text left',
    'May the robot fly with you?',
    [
      'Teams travel to competitions. The battery decides whether the robot may come along.',
      'What counts are the **watt-hours**: volts times ampere-hours.',
      'Spare batteries travel in the **cabin**, never in the checked suitcase, each with covered contacts.',
      'The rules change often. Ask the airline before each trip.',
    ],
    `AIR TRAVEL (2 min)
State of December 2026, after the guidance document of IATA for passengers. For lithium-ion batteries: up to 100 Wh allowed; more than 100 up to 160 Wh only with the approval of the airline, at most two spare ones for a device; above 160 Wh only as dangerous goods with the cargo. There is also a limit for the number of batteries. Power banks have stricter rules: at most two, none above 100 Wh. The document is dated 31 March 2026. Single airlines and countries can be stricter.
All these batteries must have passed the transport tests of the United Nations (UN 38.3). A pack that somebody welded at home has no such test. Leave it at home.

EXAMPLES: TurtleBot3 20 Wh, courier 36 Wh: cabin. The pack with 324 Wh and the battery of Spot with 564 Wh: cargo, by a company that knows the rules.

FOR THE TEAM: ask by e-mail, print the answer and take the data sheet of the battery with you.`,
  );
  D.table(
    s,
    [
      ['Lithium-ion battery', 'In the cabin?', 'Examples'],
      ['up to 100 Wh', '[[k|yes]]', 'TurtleBot3 (20 Wh), courier (36 Wh)'],
      ['above 100, up to 160 Wh', '[[t|only if the airline agrees]]', 'large camera, small arm'],
      ['above 160 Wh', '[[a|no, only as special cargo]]', 'our 324 Wh pack, Spot (564 Wh)'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.0, 2.4, 2.63], fs: 16.5, rowH: [0.55, 0.85, 0.85, 0.85] },
  );
  note('Power banks have stricter rules. A pack made at home has no transport test: **it does not fly.**', 5.7, 4.85, 7.03, 1.2, { fs: 18 });
  src(s, 'State of December 2026: ' + D.cite('iata_lithium2026') + '. ' + D.cite('tb3_manual') + '; ' + D.cite('spot_datasheet') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Keep mains voltage out of the robot',
    [
      'The socket in the wall has 230 volts. This can kill, and a robot that moves and gets wet is the worst place for it.',
      'So the border runs at the charger. It stands beside the robot, closed and bought. **Only low voltage enters the robot.**',
      'If a part of your project needs mains voltage, a qualified electrician does this part.',
      'Inside the robot there are a fuse, a main switch and the emergency stop.',
    ],
    `MAINS VOLTAGE (2 min)
For a student project the rule has no exception: buy the charger or the power supply, closed and with a safety mark. Do not open it, do not extend its mains side.

THE FUSE protects the cable, not the computer. It sits as close to the battery as possible, because the piece of cable before the fuse is not protected. A5.G15 calculates what happens without it.

THE MAIN SWITCH takes the battery off for repair and transport. The EMERGENCY STOP is something else: it begins to stop the movement at once, but no robot stands still at once. At 1 m/s, with brakes that slow it down by 2 m/s every second, it still drives 1 x 1 / (2 x 2) = 0.25 m, and more if it reacts late. The emergency stop is an additional measure and replaces no other protection (E3). It does not separate the robot from the battery, so it is not enough for a repair. A robot needs both.

Ask: "Your robot stands in its charging station outside, in the rain. Where should the charger be?" Inside a dry housing, high above the ground, and only low voltage comes out.`,
  );
  {
    const y = 1.6;
    D.card(s, 5.7, 1.35, 7.03, 3.1);
    box(s, 'Socket', '230 V', 5.95, y + 0.55, 1.45, 1.1, X.A, { fs: 17 });
    box(s, 'Charger', 'bought, closed', 7.95, y + 0.55, 1.75, 1.1, X.INK, { fs: 17 });
    box(s, 'Robot', '42 V', 10.75, y + 0.55, 1.7, 1.1, X.S, { fs: 17 });
    D.line(s, 7.4, y + 1.1, 7.95, y + 1.1, { w: 4, color: X.A });
    D.line(s, 9.7, y + 1.1, 10.75, y + 1.1, { w: 4, color: X.S });
    D.line(s, 10.22, 1.55, 10.22, 4.3, { w: 3, color: X.G, dash: 'dash' });
    D.txt(s, 'mains voltage ends here', { x: 6.1, y: 3.75, w: 3.95, h: 0.4, fontSize: 16, bold: true, color: X.A, align: 'right' });
    D.txt(s, 'low voltage', { x: 10.4, y: 3.75, w: 2.1, h: 0.4, fontSize: 16, bold: true, color: X.S });
  }
  note(['**Fuse** near the battery: protects the cable.', '**Main switch:** battery off for repair and transport.', '**Emergency stop:** for danger. The robot still needs some way to stop.'], 5.7, 4.65, 7.03, 1.75, { fs: 17 });
  D.deeper(s, 'A5.G15', 'cables, fuses, capacitor');

  // ════════════════ A5.4
  D.section('A5.4 People and places', 'A5.4');

  s = opener(
    'A5.4',
    'Would you let it out into the rain, among people?',
    ['A robot in a cage only has to do its work. A robot among people must also be harmless when somebody is curious or tired. And it must survive rain, dust and sun.'],
    'About 50 minutes',
    `Transition slide.
A robot with a round roof stands in the rain and blinks. The drops run off: no edge, no gap, no place where a small finger could stay.

Ask: "Look at a pram or a toy car. What do you see?" No sharp edges, no gaps, no small parts, easy to wash.

BORDER TO E3: here we speak about the design. Laws, standards and measured limits for contact between people and robots come in lecture E3. If you build a robot for people, you need both.`,
  );
  await D.fit(s, G + P + 'slide16_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: rain falls on a small robot with a round roof, the drops run off');

  s = D.slide(
    'Text left',
    'Gaps: large, or none at all',
    [
      'Wherever two parts move towards each other, somebody will put a finger one day. So we plan for the finger.',
      'There are two safe answers. The gap stays **so large everywhere** that the finger has room. Or there is **no gap**, because it is covered.',
      'The dangerous sizes lie between: a finger gets in, and then the gap closes.',
      'For one finger of an adult the standard for machines asks for at least 25 millimetres. A hand, an arm or a head needs more.',
    ],
    `PINCH POINTS (3 min)
The value of 25 mm for a finger comes from the standard ISO 13854. It is made for adults and for machines, and it has further conditions and values for other parts of the body. We show only this one number to explain the idea. If you design a product, get the standard itself; many universities have access. For children other values can be necessary.

DEMONSTRATION: a door. Where does it pinch? At the side of the handle everybody is careful. At the hinge few people are. That is why kindergartens cover the hinges.

LOOK FOR IT IN ROBOTS: elbows that fold completely, a lift that comes down to its base, wheels under a housing, belts, the gripper itself.

THE SECOND DESIGN: near an ordinary hinge the gap is always small, whatever the angle. So here the hinge sits higher, and both links are parallel when the joint is closed.

THREE WAYS: limit the joint so that it never closes completely, and cover the corner at the hinge. Set the links side by side, so that they pass each other, with room between them: two edges that pass closely cut like scissors. Cover the joint with a soft sleeve.

IF NOTHING HELPS: limit the force. That is a topic of A5.G17 and E3.`,
  );
  await fig(s, G + P + 'slide17_topic4_gap.gif', 'Animation: a closing joint catches a finger at 8 millimetres, leaves room at 25 millimetres, and a covered joint lets nothing in', {
    key: 'Either the finger has room, or it cannot get in.', fs: 20,
    src: 'Value for one finger: ' + D.cite('iso13854-2017') + '. Drawing of this course.',
  });

  s = D.slide(
    'Text left',
    'Look at the whole movement',
    [
      'This robot has a square top that turns. It stands beside a wall. When it is parked straight, the gap is 75 millimetres. That looks safe.',
      'But the corners reach further than the sides. At 45 degrees only **13 millimetres** are left.',
      'So the question is always: what is the **smallest** gap during the whole movement?',
      'A program can answer it. It moves the robot model through all positions and measures. With the wall 2 centimetres further away, 33 millimetres stay free.',
    ],
    `THE SMALLEST GAP (3 min)
Top: a square of 300 mm. Its sides are 150 mm from the axis, its corners 212 mm. Wall at 225 mm from the axis: gap 75 mm when straight, 225 - 212 = 13 mm at 45 degrees. Below 25 mm between about 26 and 64 degrees. Wall at 245 mm: 95 mm and 33 mm.

FOR SOFTWARE PEOPLE: this is a loop over the joint angles with a function "distance between two bodies" inside. Simulators and planners have such a function (C5). For an arm with six joints one cannot try all positions. Then one takes many random ones and the positions of the real program. That is a test, not a proof.

A ROUND TOP has the same gap in all positions. Many mobile robots are round for this reason. They also turn in a narrow corridor without touching the wall.

Ask: "Which simple change to the robot solves the problem without moving the wall?" Round corners, or a round top.`,
  );
  await fig(s, G + P + 'topic4_turn.gif', 'Animation in top view: a square top turns beside a wall. The gap shrinks from 75 millimetres to 13 millimetres at 45 degrees, below the 25 millimetres that a finger needs', {
    key: 'The parked robot looks safe. **The turning robot decides.**', fs: 19,
    src: 'Own calculation. Limit for one finger: ' + D.cite('iso13854-2017') + '.',
  });

  s = D.slide(
    'Text left',
    'Padding buys time',
    [
      'A robot arm hits you at 1 metre per second, as hard as a **mass of 4 kilograms**. How large is the force? This depends on **how long** the stop takes.',
      'With a hard cover it is over after 23 milliseconds. The force reaches 548 newtons, like the weight of 56 kilograms.',
      'With soft foam it takes 63 milliseconds, and the force reaches **200 newtons**.',
      'The foam needs room: it is pressed in by 2 centimetres. A thin rubber skin does not help much.',
    ],
    `PADDING (3 min)
The model: a mass of 4 kg meets a spring, without damping. The 4 kg are our assumption: the EFFECTIVE MASS of the arm at the point that touches. It is usually not the weight of the arm and not that of one link. The next slide says more. Hard: 75,000 N/m. Peak force 548 N, contact 23 ms, pressed in by 7.3 mm. Soft: 10,000 N/m. 200 N, 63 ms, 20 mm.
548 N / 9.81 = 56 kg.
These are values of a simple model to compare two covers. They are not limits. Which force is allowed on which part of the body: E3.

TELL IT WITH AN EGG: it breaks on the table and survives on a folded towel.

LINK TO SOFTWARE: the controller sees the collision in the motor current and needs perhaps 10 to 20 ms to react. With the hard cover the peak comes after 12 ms, and the stop mostly comes too late. With the padding the peak comes after 31 ms. There is time to react. Mechanics buys time for software.`,
  );
  await fig(s, G + P + 'slide18_topic4_pad.gif', 'Animation: a mass of 4 kg hits an arm, with a hard cover the force reaches 548 newtons, with soft padding only 200', {
    key: 'Same mass, same speed, **a little more than a third of the force**.', fs: 19,
    src: 'Own calculation: mass and spring, without damping.',
  });

  s = D.slide(
    'Text left',
    'Slower, lighter, softer',
    [
      'One short formula shows three ways to make the hit gentle.',
      '**Slower** is the strongest one: half the speed gives half the force. For **lighter** and **softer**, only a quarter of the mass or of the stiffness gives half the force.',
      'So start with the speed near people.',
      'This is why arms that work beside people are light and often move slowly.',
    ],
    `THE FORMULA (3 min)
F largest force in newtons, v speed in m/s, k stiffness of the contact in N/m, m mass in kg.
Hard cover: 1 x sqrt(75,000 x 4) = 548 N.
Half the speed: 274 N. A quarter of the mass: 274 N. A quarter of the stiffness: 274 N.

It comes from energy: the movement energy m v² / 2 goes completely into the spring, F² / (2 k). Lecture A4 (A4.G11) derives it for a gripper finger that meets a table.

WHICH MASS? The EFFECTIVE MASS at the point that touches: how heavy the arm feels when you push it at this point, in this direction. It depends on the place, on the direction and on the position of all joints. All links that must move along count, but not with their full mass. Example: a straight bar that turns about one end and hits with its tip counts with one third of its mass. So never put the mass of one link into the formula without thinking. Large gear ratios make the effective mass larger, because the motors turn along. A mobile robot that drives straight into something counts with its whole mass. A5.G17 shows how the mass of the person comes in.

Ask: "Our courier has 40 kg and drives at 1 m/s. It meets a wall with the soft padding. Which force?" sqrt(10,000 x 40) = 632 N, but only if the foam can be pressed in by 63 mm. Our pad is 2 to 3 cm thick. It would be flat long before the robot stands still, and then the force is much larger. For heavy robots padding alone is not enough. They must see people and drive slowly.`,
  );
  formula(s, eq('pad'), ['[[a|F]] largest force, v speed', '[[s|k]] stiffness of the contact', 'm effective mass, here 4 kg'], 5.7, 1.35, 7.03, 1.6, { fs: 28, split: 3.2, size: 17 });
  D.table(
    s,
    [
      ['Change', 'Force'],
      ['as before, hard cover', '548 N'],
      ['half the speed', '274 N'],
      ['a quarter of the mass', '274 N'],
      ['a quarter of the stiffness', '274 N'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [4.6, 2.43], fs: 18, rowH: [0.45, 0.5, 0.5, 0.5, 0.5] },
  );
  note('First slower. Then lighter. Then softer.', 5.7, 5.8, 7.03, 0.65, { fs: 20 });
  D.deeper(s, 'A5.G17', 'hit and clamp');

  s = D.slide(
    'Text left',
    'The same force on a sharp edge',
    [
      'You can press 200 newtons with a flat hand on your arm. With the edge of a metal sheet it would cut you.',
      'What counts for the skin is the force on **each square centimetre**, the pressure.',
      'A round cover spreads the force over 80 square centimetres. An edge of 1 millimetre puts it on half a square centimetre. That is 160 times as much pressure.',
      'So look for edges, screw heads and corners, above all at the height of heads and hands.',
    ],
    `PRESSURE (2 min)
Pressure = force / area. 200 N / 80 cm² = 2.5 N per cm². An edge 1 mm wide and 5 cm long: 0.1 x 5 = 0.5 cm², 200 / 0.5 = 400 N per cm². 400 / 2.5 = 160.
The same idea as ground pressure in part 1 (A5.5), now for skin.

HOW TO LOOK: arm down on a support, power disconnected, checked. Then walk around the robot with a soft cloth in your hand and wipe over every part. Where the cloth gets caught, a sleeve or a finger will, too.

THE HEIGHT: the edge of a table for adults is at the height of the eyes of a small child. Kneel down once and look at your robot from there.

LIMITS for pressure on the parts of the body are in ISO/TS 15066 and in the new edition of ISO 10218. E3 speaks about them.`,
  );
  await fig(s, A + P + 'topic4_edge.png', 'Drawing: 200 newtons press on an arm, on the left through a wide round cover with 2.5 newtons per square centimetre, on the right through a sharp edge with 400', {
    key: 'Wipe over the robot with a cloth. **Where the cloth gets caught, a sleeve will, too.**', fs: 19,
    src: 'Own calculation.',
  });

  s = D.slide(
    'Text left',
    'Two digits against dust and water',
    [
      'On many devices you find a code such as **IP 54**. It says what the housing keeps out.',
      'The **first digit** is for solid things, from large to small: hands, fingers, wires, dust. The **second digit** is for water: drops, splashes, a jet, a bath.',
      'A larger digit does not always include the smaller one. A bath tests slow water, a jet tests fast water. IP 67 alone does not promise anything about a jet.',
      'An X means: no statement. IPX4 says nothing about dust.',
    ],
    `IP CODE (3 min)
The code comes from the standard IEC 60529. READ IP 54 like this: a little dust may come in but does no harm, and splashes do no harm. IP 65: no dust, and a water jet does no harm. IP 67: no dust, and a short bath does no harm. The first digit also says whether fingers or tools can touch dangerous parts inside. The four scenes in the animation are examples of this course in our own words. The exact tests (which water, how long, how deep) are in the standard.

READ THE SMALL PRINT: "IP 54 with all covers closed". One plug without its cap, and the code is no longer true.

OVER TIME: rubber seals get hard. After some years outside the housing may no longer keep what the label says.

THE JET: many people clean outdoor machines with a high-pressure cleaner. That is stronger than the jet of digit 5.

Ask: "Why not make every robot IP 68?" It gets heavier, more expensive, hard to open, and the heat stays inside. The slides about heat come back to this.`,
  );
  await fig(s, G + P + 'slide19_topic4_ip.gif', 'Animation: four scenes for IP 20, IP 54, IP 65 and IP 67 with dust, rain, a water jet and a bath', {
    key: 'First digit: **dust**. Second digit: **water**.', fs: 21,
    src: 'After ' + D.cite('iec60529-2013') + ', in our own words. The exact tests are in the standard.',
  });

  s = D.slide(
    'Text left',
    'Which robot needs which code?',
    [
      'Start with the place. What will meet the robot there: fingers, dust, rain, a hose?',
      'Then choose the lowest code that is enough. Each step costs money and makes repair and cooling harder.',
      'The robot dog Spot has IP 54: rain is no problem, a water jet is.',
      'And our courier in the city?',
    ],
    `CHOOSING (3 min)
The table is a first idea for a class discussion, not a rule. For a real product the place, the cleaning and the customer decide.

THE COURIER: IP 54 for rain and dust. If the owner cleans it with a hose, IP 65.

HOSPITAL: people wipe the robot with wet cloths many times a day. So splashes matter although it never rains.

VINEYARD: dust in summer, rain in autumn, mud always, and somebody will use the hose.

A TRICK QUESTION for the class: "The robot drives through a puddle of 20 cm. Which code?" The parts below the water line need 7 for the second digit. The parts above need only 4. One robot can have zones with different codes.`,
  );
  D.table(
    s,
    [
      ['Place', 'What comes', 'First idea'],
      ['Laboratory, office', 'curious fingers', 'IP 20'],
      ['Hospital', 'wet cloths, all day', 'IP 54'],
      ['City, all weather', 'rain, dust, splashes', 'IP 54'],
      ['Vineyard, building site', 'mud, then the water hose', 'IP 65'],
      ['Wheel motor in a puddle', 'under water for a moment', 'IP 67'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.6, 3.03, 1.4], fs: 16.5, rowH: [0.5, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  note('Take the lowest code that is **enough**.', 5.7, 5.4, 7.03, 0.95, { fs: 20 });
  src(s, 'Suggestions of this course. Spot: ' + D.cite('spot_datasheet') + ', data sheet.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Water follows the cable',
    [
      'Water rarely comes through the wall of a housing. It comes along the **cable**. It runs down on the outside, reaches the hole and goes in.',
      'Help costs nothing. Let the cable come from below, or give it a **loop** that hangs lower than the hole. The water falls off at the lowest point.',
      'Look at the lamps and cameras on the walls of houses. A good electrician makes such a loop everywhere.',
    ],
    `THE LOOP (2 min)
Left: the cable comes from above, and the water follows it into the box. Right: the cable hangs in a loop, and the water drips off at its lowest point.

This loop is called a drip loop. It is not the same loop as in part 1 (A5.7): there the loop gives the cable room to move. One loop can do both jobs.

ON A ROBOT "BELOW" CAN CHANGE: an arm turns its boxes around, a robot dog falls over. There you need plugs with a seal.

Ask: "Your robot has twelve cables that go into the main box. What would you change first?" Bring them together to one place at the lower side.`,
  );
  await fig(s, G + P + 'slide20_topic4_drip.gif', 'Animation: water runs along a cable from above into the box; with a loop in the cable the water drips off below', {
    key: 'The lowest point of the cable lies **below** the hole.', fs: 20,
  });

  s = D.slide(
    'Text left',
    'A closed box breathes',
    [
      'A box with a good seal stands outside for some weeks. Then you open it, and there is water inside. How?',
      'By day the air inside gets warm. It needs more room and leaves through the smallest leak.',
      'In the evening it cools and shrinks. Now the box **sucks** air in, and also the rain drop on the seal.',
      'This happens each day. A box of 10 litres that cools from 60 to 15 °C draws in 1.35 litres of air.',
    ],
    `BREATHING (3 min)
At constant pressure the volume of air is proportional to its absolute temperature: 273 + degrees Celsius. 60 °C are 333 K, 15 °C are 288 K. 10 litres x (1 - 288 / 333) = 1.35 litres.

IF THE BOX WERE PERFECTLY TIGHT: the pressure inside would fall by 137 hPa, about 14 percent. On a lid of 200 cm² this is a force of 274 N. It pulls at the seal every evening, until one day the seal gives way.

THE SECOND EFFECT IS DEW: damp air inside meets a cold wall, and drops form on it, as on a cold bottle. The amounts are small, but the water has no way out. A5.G19 calculates both effects.

THE CAMERA behind a window: dew on the inside of the glass. The picture is soft in the morning and sharp at ten o'clock. The team searches for the error in the neural network.`,
  );
  await fig(s, G + P + 'topic4_breath.gif', 'Animation: by day warm air leaves the box through a small leak; in the evening the air cools, shrinks and sucks water into the box', {
    key: 'A box that is **nearly** tight collects water. It needs a way to breathe, but only for air.', fs: 18,
    src: 'Own calculation with the gas law.',
  });
  D.deeper(s, 'A5.G19', 'pressure and dew');

  s = D.slide(
    'Text left',
    'How to keep a box dry',
    [
      'Five simple things help together. None of them is enough alone.',
      '**1** A lid like a roof, with a seal that is pressed all round. **2** A thin coat of varnish on the board. **3** A small hole at the lowest point. **4** A vent: air passes, drops do not. **5** Plugs on the lower side, cables with a loop.',
      'The vent is a thin sheet with very small pores, as in a rain jacket.',
      'Number 3 is for simple boxes. A box that must be tight has no hole, but a vent.',
    ],
    `A DRY BOX (3 min)
Go through the five numbers in the picture.

THE SEAL lies in a groove and is pressed by enough screws. It must not be twisted or stretched. Silicone from the tube holds, but you cannot open the box again without destroying it.

THE COAT is called conformal coating. Leave out plugs, buttons and the contacts of sensors. It is a second defence. Do not use it as an excuse for an open box.

HOLE OR VENT? A small hole at the lowest point lets water out, and also dust and insects in. It is right for a box with a low IP code, for example a cover against rain. For IP 65 or IP 67 use a vent with a membrane; one can buy it as a screw.

THE BOARD should not lie on the bottom of the box. Two centimetres of distance save it if some water gets in.`,
  );
  await fig(s, A + P + 'topic4_dry_box.png', 'Drawing of a housing with five numbers: lid like a roof with a seal, varnish on the board, small hole at the lowest point, vent, plugs below with a cable loop', {
    key: 'Water will get in one day. **Give it a way out.**', fs: 20,
  });

  s = D.slide(
    'Text left',
    'Test it with a paper towel',
    [
      'You can test a housing at home, without a laboratory. Take the electronics **and the battery** out first.',
      'Put a dry paper towel into the box and close it as later, with all cables.',
      'Let water run over it for ten minutes. Dry the outside, then open it. A wet spot shows the leak.',
      'Repair and repeat, before the expensive board goes in.',
    ],
    `THE TOWEL TEST (2 min)
This test does not replace the test of the standard. It finds the large mistakes, and most mistakes are large.

DETAILS THAT MATTER: use the real cables, because water comes along the cable. Turn the box as it will stand on the robot. Dry the outside before you open the lid, or the drops from the lid spoil the result. Food colour in the water makes small spots visible.

NOT IN THE SHOWER WITH ELECTRONICS: no battery, no charger, no cable to the mains near the water.

A SECOND TEST for the breathing: warm the closed, empty box in the sun, then pour cold water over it. This is harder than rain.

Ask: "What would you write into the test report?" Box, date, position, cables, how long, where it was wet, photo.`,
  );
  rows(
    s,
    [
      ['1  Empty', 'Electronics and battery out, paper towel in', X.A],
      ['2  Close', 'As later, with all cables and plugs', X.T],
      ['3  Water', 'From all sides, ten minutes', X.S],
      ['4  Dry', 'First the outside, then open the lid', X.S],
      ['5  Look', 'A wet spot shows the leak', X.INK],
    ],
    5.7, 1.35, 7.03, 0.72, 0.1, 1.75, { f1: 18, f2: 17 },
  );
  note('One towel, ten minutes. It finds the large mistakes.', 5.7, 5.6, 7.03, 0.85, { fs: 19 });

  s = D.slide(
    'Text left',
    'Dust is slower than water',
    [
      'Water can stop a robot in an hour. Dust often needs some weeks. It gets everywhere, and it stays.',
      'On the window of a camera or a laser scanner it makes the robot **blind**. The cards show three more places.',
      'So a robot in a field or a workshop needs a cleaning plan, like a car.',
    ],
    `DUST (2 min)
Dust comes out when the robot itself works: a mower, a saw, a robot on a dry field.

SOFTWARE THAT NOTICES: compare the sharpness of pictures of the same place, or the number of laser points that come back, over days. If they fall slowly, ask a person to wipe. A robot can also refuse to start.

FILTERS: a fan in a dusty place needs a filter, and a filter that is never cleaned is worse than none, because then no air comes through.

METAL DUST conducts. In a workshop it can cause a short circuit on a board. There the box must be closed.

Ask: "Which part of your robot would you clean first, and how do you reach it?" If the answer is "I must take off twelve screws", change the design.`,
  );
  cards([['Window', 'The robot sees less each day. Wipe it, and let the program check it.', X.T], ['Fan and fins', 'The heat stays inside. Clean the filter.', X.A]], 5.7, 1.35, 7.03, 1.75, { f1: 19, f2: 16.5 });
  cards([['Bearings', 'Dust works like sandpaper. Use closed ones.', X.S], ['Plugs', 'A contact fails now and then. Put caps on open plugs.', X.INK]], 5.7, 3.26, 7.03, 1.75, { f1: 19, f2: 16.5 });
  note('If cleaning needs twelve screws, it will not happen.', 5.7, 5.25, 7.03, 1.1, { fs: 20 });

  s = D.slide(
    'Text left',
    'Heat needs a way out',
    [
      'Now the box is closed, and water and dust stay outside. But the heat stays inside. The computer in the box makes 10 watts all day.',
      'We calculated two boxes. In the closed plastic box the chip reaches **96 °C** after an hour. Air and plastic hardly let heat pass.',
      'In the second box the chip **touches** the aluminium wall, and the wall has fins. The chip stays at 37 °C.',
      'So bring hot parts to a metal wall. Do not leave them in the middle of the air.',
    ],
    `HEAT (4 min)
The animation is a real calculation of heat conduction in a cross-section: 200 x 128 mm, 10 W, surroundings 25 °C, walls 4 mm thick. Outside 10 W per m² and degree. The metal box differs in three points: metal instead of plastic, a metal block from the chip to the wall, and fins that make the cooling at this wall 3.5 times as strong. The exact numbers depend on these assumptions. The large difference does not.

Left after 10, 30, 60 minutes: 63, 87, 96 °C, in the end 99. Right: 32, 36, 37.

THE THIN LAYER BETWEEN CHIP AND WALL matters: use a soft pad or paste that conducts heat. Air between them would spoil everything.

MOTORS need the same: a motor in a holder of printed plastic can soften its own holder (A5.2).

Ask: "And a fan?" A fan needs a hole, and the hole lets water and dust in. One can use a fan inside a closed box to stir the air, and that helps a little.`,
  );
  await fig(s, G + P + 'slide21_topic4_heat.gif', 'Animation: a 10 watt chip heats a closed plastic box to 96 degrees within an hour, in an aluminium box with contact to the finned wall it stays at 37 degrees', {
    key: 'Hot parts belong **on the metal wall**.', fs: 20,
    src: 'Own simulation of heat conduction with example values.',
  });
  D.deeper(s, 'A5.G18', 'heat as resistances');

  s = D.slide(
    'Text left',
    'How hot will it get?',
    [
      'One number is enough for an estimate: the **thermal resistance**, in degrees per watt.',
      'The plastic box has 7.4. With 10 watts the chip is 74 degrees hotter than the air outside.',
      'The metal box has 1.2. Even 30 watts give just 36 degrees.',
      'Then add the air outside, on a hot day 40 °C.',
    ],
    `ESTIMATE (3 min)
ΔT temperature difference between chip and outside air, P power that becomes heat, R_th thermal resistance in degrees per watt. It works like the electrical resistance: heat flows instead of current.
Plastic box: (99.2 - 25) / 10 = 7.4. Metal box: (37.2 - 25) / 10 = 1.2.
The numbers in the table are final temperatures, after some hours.

HOW TO GET R_th: from a data sheet of a heat sink, or by measuring. Let the computer work with full load, wait until the temperature stands still, subtract the air temperature, divide by the watts from your power meter.

NEARLY ALL ELECTRICAL POWER OF A COMPUTER BECOMES HEAT. So the 22 W from the power list are 22 W of heat.

Ask: "20 W, 3 degrees per watt, 35 °C outside. How hot?" 35 + 60 = 95 °C. Too hot.`,
  );
  formula(s, eq('heat'), ['[[a|ΔT]] how much hotter than the air outside', 'P heat in watts', '[[s|R]] thermal resistance in °C per watt'], 5.7, 1.35, 7.03, 1.5, { fs: 26, split: 2.9, size: 16.5 });
  D.table(
    s,
    [
      ['Air outside, heat', '25 °C, 10 W', '40 °C, 10 W', '40 °C, 30 W'],
      ['plastic, 7.4 °C/W', '99 °C', '114 °C', '[[a|far too hot]]'],
      ['metal, 1.2 °C/W', '37 °C', '52 °C', '76 °C'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [2.38, 1.55, 1.55, 1.55], fs: 16, rowH: [0.8, 0.7, 0.7] },
  );
  note('Measure it: full load, wait, degrees above the air divided by watts.', 5.7, 5.55, 7.03, 0.85, { fs: 17.5 });
  src(s, 'Thermal resistance as a method: ' + D.cite('bergman2016') + '. Values: own simulation.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'A hot computer becomes slow',
    [
      'A processor protects itself. When it gets too hot, it works more slowly and makes less heat. This is called **throttling**. A Raspberry Pi begins at 80 °C.',
      'In our simulation the air is 40 °C warm. After 12 minutes the computer reaches its limit. In the end it runs at only **75% of its speed**.',
      'On a cool day in the laboratory you never see this. Outside, the network gives fewer pictures per second and the robot reacts later.',
      'So write the chip temperature into the log.',
    ],
    `THROTTLING (3 min)
Own simulation with example values: 3 W when idle, 12 W more at full speed, 3.5 °C per watt, heat storage 150 J per degree. The speed falls evenly from 100 percent at 80 °C to 30 percent at 85 °C.
25 °C outside: the chip stays at 77 °C and never throttles. 40 °C outside: 80 °C after about 12 minutes, in the end 82 °C and 75 percent of the speed. With a better way out for the heat (2.2 °C/W) it stays at 73 °C also at 40 °C outside.

THE DOCUMENTATION of the Raspberry Pi says: between 80 and 85 °C the processor cores are slowed down step by step. Other computers have other limits. Look at the documentation of yours.

A DIFFICULT FAULT: it appears only on hot days, after a quarter of an hour, outside. In the laboratory everything is fine. Delay also makes controllers unstable (A2.5).

TEST BEFORE THE FIRST DAY: let the real program run for an hour in a warm room and record the temperature. Stay with the robot. Do not wrap it in cardboard or a blanket: that is a fire risk.`,
  );
  lines(s, strs(J.thr_t), [['25 °C outside', J.thr250.s, 's'], ['40 °C outside', J.thr400.s, 'a']], 5.7, 1.35, 7.03, 3.95, {
    title: 'Speed of the computer, in percent', xt: 'Minutes after the start', xu: 10, xf: '0', x0: 0, x1: 60, lo: 0, hi: 110, unit: 20, fmt: '0',
    alt: 'Line chart: at 25 degrees outside the computer keeps 100 percent of its speed, at 40 degrees it falls after 12 minutes and stays at 75 percent',
  });
  note('A fault that only appears outside, on hot days, after a quarter of an hour: **look at the temperature first.**', 5.7, 5.45, 7.03, 0.95, { fs: 17 });
  src(s, 'Own simulation with example values. 80 °C: ' + D.cite('rpi_thermal') + ', documentation.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The sun heats the box, too',
    [
      'At noon in summer the sun brings about 1,000 watts to each square metre.',
      'The lid of our courier has 0.2 square metres. A dark lid takes in about 180 watts. That is **more than four times** as much as all its electronics make.',
      'A white lid reflects most of the light. About 50 watts remain.',
      'So the colour of the lid is part of the cooling. A second roof with air below it is even better.',
    ],
    `SUN (2 min)
1,000 W/m² is a usual value for full sun on a surface that faces it. Lid 0.5 x 0.4 m = 0.2 m²: 200 W arrive. A dark paint takes in about 90 percent: 180 W. A white paint about 25 percent: 50 W. The values for paints vary; textbooks on heat transfer have tables.
180 / 40 = 4.5.

NOT ALL OF IT REACHES THE COMPUTER: a part goes back into the air from the hot lid. A gap between lid and box keeps most of it away.

THE COLOUR AGAIN: white gets dirty. A lid full of dust is no longer white.

THE BATTERY suffers as well. Do not leave it in a closed car in summer. That is one of the four causes on the slide "What can go wrong in a battery?".

Ask: "Which colour would you give a robot that works in the snow?" Then the sun is welcome, and people must see it: orange.`,
  );
  await fig(s, A + P + 'topic4_sun.png', 'Drawing: the sun shines on two robots with 40 watts of electronics. The dark lid takes in 180 watts, the white lid 50', {
    key: 'A white lid saves 130 watts of heat. It costs a can of paint.', fs: 19,
    src: 'Own estimate: 1,000 W/m², dark paint 90%, white paint 25%, after ' + D.cite('bergman2016') + '.',
  });

  s = D.slide(
    'Text left',
    'How warm may a handle be?',
    [
      'The metal wall now gives the heat away. But people touch it.',
      'Metal at 51 °C can burn the skin after **one minute**. For a whole working day even 43 °C is too much.',
      'Plastic feels less hot, because its heat flows into the skin more slowly.',
      'So give the robot cool places for hands and warm places for heat.',
    ],
    `TOUCHING WARM SURFACES (2 min)
The two values are examples from CENELEC Guide 29 for healthy adult skin and uncoated metal: 51 °C for a contact of one minute, 43 °C for eight hours and longer. The guide has many more values for other materials and times. Use it, and the standard ISO 13732-1, when you design a product.
Children and old people have thinner skin.

DEMONSTRATION: touch the metal leg and the wooden top of a table. Both have the temperature of the room, but the metal feels colder. It takes the heat of your hand away faster. With hot things it is the same in the other direction.

ANOTHER WAY: a thin plastic grid in front of the fins. Air passes, fingers do not.`,
  );
  big(s, 5.7, 1.35, 3.43, '51 °C', 'metal, one minute: the skin can burn', X.A, 1.75);
  big(s, 9.3, 1.35, 3.43, '43 °C', 'metal, eight hours: already too much', X.T, 1.75);
  cards([['Hands', 'Handle, buttons, edges: plastic or rubber, cool', X.S], ['Heat', 'Fins at the back or below, marked, behind a grid', X.A]], 5.7, 3.3, 7.03, 1.75, { f1: 20, f2: 17 });
  note('Decide early **where people will touch the robot**.', 5.7, 5.3, 7.03, 1.0, { fs: 19 });
  src(s, D.cite('cenelec29-2007') + ', Guide 29: two example values, healthy adult skin, uncoated metal.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Every solution creates a new problem',
    [
      'The seal keeps water out and heat in. The metal wall cools and burns. The fan cools and lets dust in.',
      'This is normal in design. There is only a **good compromise**.',
      'Next year another team will ask why.',
      'In machine learning it is accuracy against speed. A person has to choose.',
    ],
    `COMPROMISES (2 min)
PLAY IT AS A GAME: read the left column, the class finds what it hurts.
Then ask: "How would you decide for a robot in a kindergarten? And for one on a building site?"

IN A PROJECT REPORT the most useful paragraph says what was NOT done and why.

LINK TO AI: with two goals there is a border of best compromises. On this border one goal only gets better if the other gets worse. It is called the Pareto front. No algorithm can say which point on it is right. That depends on what you want.`,
  );
  D.table(
    s,
    [
      ['You want', 'So you take', 'New problem'],
      ['No water inside', 'a tight box', 'the heat stays inside'],
      ['Less heat', 'a fan', 'a hole for dust and water'],
      ['A gentle touch', 'thick padding', 'larger, hard to clean'],
      ['A long run time', 'a larger battery', 'more mass, a harder hit'],
      ['Easy repair', 'many lids', 'more places for leaks'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.1, 2.2, 2.73], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  note('Write down **what you decided and why**.', 5.7, 5.6, 7.03, 0.85, { fs: 19 });

  s = D.slide(
    'Title only',
    'The evening before the first day outside',
    null,
    `CHECKLIST (2 min)
Compare it with the list that the class made on the first slide. What did they forget? What did we forget?

HOW TO USE IT: print it. Two people, one reads, the other checks and answers. Pilots work like this, although they know everything by heart. The first line is a calculation.

POWER OFF, for lines 2 to 4, in this order: arm down on a support, because it can fall when its motors have no current. Battery out. Then check that nothing moves and no lamp is on. An emergency stop is not enough (part 1, "Looking for the cause").
POWER ON, for the last two lines: nobody stands near the moving parts.

ENERGY: include the cold and the age. WATER: the towel, before the electronics go in. CABLES: without power you see and feel a cable that is loose, broken or too tight (part 1, A5.7). Whether picture and signals are good can only be seen with the power on. So check them during the hour of the next test, while the robot moves. GAPS: the whole movement. Do not lift a heavy arm by hand: let a program measure the smallest gap in the model ("Look at the whole movement"). HEAT: one hour with the real program, not with a test program. STOP: drive slowly, press it, and measure how far the robot still rolls. No robot stops at once, and with its full load it rolls further. When the button is released, the robot must not start again by itself. A stop button that was never tested is decoration.

ONE LINE IS MISSING ON PURPOSE: who is responsible tomorrow, and which telephone number does he or she have? The class should find it.`,
  );
  D.table(
    s,
    [
      ['Check', 'How', 'Good if'],
      ['**Energy**', 'Calculate the way home: old, cold battery', 'the reserve is still there'],
      ['**Water**', 'Power off. Empty housing, paper towel, ten minutes', 'the towel is dry'],
      ['**Dust, cables**', 'Power off. Wipe the windows, bend each cable (A5.7)', 'nothing is loose, broken or tight'],
      ['**Gaps, edges**', 'Power off. Move light parts by hand, use a cloth', 'nothing pinches, nothing catches'],
      ['**Heat, signals**', 'Power on, people away. Work for 1 hour, warm place', 'full speed, good picture and signals'],
      ['**Emergency stop**', 'Power on, people away. Press it at low speed', 'it stops within the planned way'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.5, 5.7, 3.93], fs: 17.5, rowH: [0.5, 0.64, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  note('**Power off:** arm down on a support, battery out, checked. An emergency stop is not enough.', 0.6, 5.85, 12.13, 0.7, { fs: 18 });

  // ════════════════ A5.6
  D.section('A5.6 The robot description file', 'A5.6');

  s = opener(
    'A5.6',
    'How do you describe a robot in a file?',
    ['A simulator, a planner and a learning program all need the same thing: a text file that says which parts there are, how they are connected, and what they weigh.'],
    'About 40 minutes',
    `Transition slide.
The robot comes apart and goes together again. The file does the same: it lists the parts and says where each one is attached to the one before.

The robot is the UR5e of Universal Robots, from a public model. In lecture A2 we calculated where its hand is. The lengths for that calculation stand in such a file.

LINK TO C2.4: there we built a robot in the Webots editor and met shape, collision shape and mass. Here is the file format that most programs can read.

Ask: "You want to send a friend the building plan of a toy crane, but only as a text message. What must you write?" Parts, sizes, connections, directions of movement. That is a robot file.`,
  );
  await D.fit(s, G + P + 'slide23_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot arm separates into its seven parts and goes together again');

  s = D.slide(
    'Text left',
    'How can a file describe a robot as a tree?',
    [
      'The usual robot file knows only two kinds of things. **Links** are the stiff parts. **Joints** connect two links: a **parent** and a **child**.',
      'You begin with one link, the root: for an arm it is the base. Each joint hangs a new link on one that is already there.',
      'The result is a tree, as in computer science. An arm is one long branch. A humanoid has five: arms, legs, head.',
      'Each joint says where it sits **on its parent**.',
    ],
    `THE TREE (3 min)
Point at the coloured parts and at the boxes: grey base, teal shoulder, violet upper arm, orange forearm. The three wrist parts are small.

A QUICK TEST: seven links, six joints. In a tree there is always one joint less than links. Every link except the root has exactly one parent.

A MOBILE ROBOT is a tree as well: the body is the root; wheels, laser and camera are its children. Sensors are links, too. So the program knows where the camera sits (A3 calls this the extrinsic calibration).

THE FILE DESCRIBES THE ROBOT AS A TREE. The real robot can have loops of bars. That is the next slide.

Ask: "What is the root of a humanoid?" Usually the hip or the chest. It is not fixed to the world.`,
  );
  await D.fit(s, A + P + 'slide24_topic6_links.png', 5.7, 1.45, 3.75, 4.9, 'The UR5e arm with each link in its own colour');
  {
    const L = [['base', X.G], ['shoulder', X.S], ['upper arm', X.T], ['forearm', X.A], ['wrist 1', X.S], ['wrist 2', X.T], ['wrist 3', X.A]],
      Jn = ['shoulder pan', 'shoulder lift', 'elbow', 'wrist 1', 'wrist 2', 'wrist 3'];
    L.forEach((q, i) => {
      const y = 1.35 + i * 0.77;
      box(s, q[0], '', 9.75, y, 1.45, 0.42, q[1], { fs: 14.5 });
      if (i < 6) {
        D.line(s, 10.47, y + 0.42, 10.47, y + 0.77, { arrow: true, w: 2.5 });
        D.txt(s, Jn[i], { x: 10.65, y: y + 0.41, w: 2.0, h: 0.36, fontSize: 14, color: X.G, valign: 'middle' });
      }
    });
    D.txt(s, ['**Boxes:** links', '**Arrows:** joints'], { x: 11.35, y: 1.3, w: 1.45, h: 0.7, fontSize: 14 });
  }
  src(s, 'Model: UR5e, ' + D.cite('menagerie') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'What about bars that form a loop?',
    [
      'In A4.8 we met grippers, knees and ankles whose bars form a **closed loop**. Such a loop does not fit into a tree: one link would need two parents.',
      'So one joint has to be left out. In URDF another joint can copy an angle. This is right for a parallel gripper. But the missing joint carries no force.',
      'Other formats can close the loop: SDF (Gazebo) and MJCF (MuJoCo).',
      'Decide this before you draw: does your robot have a loop, and do its forces matter?',
    ],
    `LOOPS (3 min)
Left: four bars (one is the ground) and four joints: a loop. Right: the same bars in a file that knows only trees. Joint 4 is missing, and the two ends do not know each other.

COPYING AN ANGLE is called "mimic" in URDF. It can only copy with a factor and an offset. This is right for a parallel gripper whose fingers move together. The four bars of the picture need a curve, so there a copied angle is only roughly right. It is not enough if you want to know the forces, for example for the ankle of a humanoid.

SDF lets a link be the child of two joints. MJCF starts with a tree and adds a condition that holds two points together. A4.G24 compares the three. Chignoli and others suggest an extension of URDF for loops.

REMEMBER: the file is a tree, the robot need not be one.`,
  );
  await fig(s, A + P + 'topic6_loop.png', 'Drawing: left four bars and four joints in a closed loop; right the same in a robot file: three joints, a tree with two branches, the fourth joint is missing', {
    key: 'The **file** is a tree. The robot need not be one.', fs: 20,
    src: D.cite('chignoli2024') + '. More in A4.8 and A4.G24.',
  });

  s = D.slide(
    'Text left',
    'Four kinds of joints',
    [
      'Nearly all robots are described with four kinds of joints.',
      '**Fixed** does not move at all. It holds cameras and brackets. **Revolute** turns between two limits, like an elbow. **Continuous** turns without end, like a wheel. **Prismatic** slides, like a drawer.',
      'A shoulder, a ball in a socket? Take three revolute joints at the same point.',
      'Predict: which joints does the front wheel of a car have?',
    ],
    `JOINT TYPES (3 min)
URDF knows two more: floating (free in all six directions, for a robot that flies or walks) and planar (sliding on a plane). Many programs do not support them.

THE FRONT WHEEL OF A CAR: a revolute joint for steering and a continuous one for rolling. Between them is a link without any shape. Such a helper is called a dummy link.

A TURTLEBOT3 BURGER: two continuous joints for the wheels. The ball at the back, the laser and the boards are fixed. In many models the ball is just a slippery sphere.

IN THE CLASSROOM: let the students find all four: door (revolute), drawer (prismatic), chair wheels (continuous twice), lamp on the ceiling (fixed).`,
  );
  await fig(s, G + P + 'slide27_topic6_joints.gif', 'Animation: a fixed camera, an elbow that swings between two limits, a wheel that turns, a lift that slides up and down', {});
  D.table(
    s,
    [
      ['In the file', 'Moves', 'Example'],
      ['fixed', 'not at all', 'camera on a bracket'],
      ['revolute', 'turns, with limits', 'elbow, lid'],
      ['continuous', 'turns without end', 'wheel, fan'],
      ['prismatic', 'slides, with limits', 'lift, drawer, gripper'],
    ],
    { x: 5.7, y: 4.0, w: 7.03, colW: [1.9, 2.5, 2.63], fs: 16, rowH: [0.45, 0.48, 0.48, 0.48, 0.48] },
  );
  src(s, 'Drawn for this course.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Limits and units: small numbers, large damage',
    [
      'A joint also needs its **limits**: how far, how fast, how strong. A planner believes them.',
      'The file contains no units. It expects metres, kilograms, seconds and **radians**.',
      '90 degrees are 1.57 radians. If you write 90, the joint may turn 14 times around, and no program complains.',
      'A sliding joint has its limits in metres.',
    ],
    `UNITS (3 min)
Radians: 180 degrees are 3.14. So degrees x 3.14 / 180. 90 degrees = 1.57 rad. 90 rad = 90 / 6.28 = 14.3 turns.

THE SAME FIELD, TWO UNITS: "upper" means radians for a turning joint and metres for a sliding one.

EFFORT AND VELOCITY: the largest torque in newton metres (or force in newtons) and the largest speed in radians per second (or metres per second). Tola and Corke tested 322 public robot files with the usual reader of ROS. 11 could not be read, three of them because the limits were not complete.

A FAMOUS CASE: the space probe Mars Climate Orbiter was lost in 1999, because one program gave the push of the engines in pound-seconds and the next one expected newton-seconds. One pound-second is 4.45 newton-seconds.

GOOD HABIT: write the unit into the name of a variable: length_mm, mass_kg.`,
  );
  D.table(
    s,
    [
      ['Value', 'Unit in the file', 'Right', 'Often written'],
      ['length of 425 mm', 'metres', '0.425', '[[a|425]]'],
      ['angle of 90°', 'radians', '1.57', '[[a|90]]'],
      ['mass of 850 g', 'kilograms', '0.85', '[[a|850]]'],
      ['way of a drawer, 30 cm', 'metres', '0.30', '[[a|30]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.55, 1.7, 1.2, 1.58], fs: 17, rowH: [0.55, 0.66, 0.66, 0.66, 0.66] },
  );
  note('**Metres, kilograms, seconds, radians.** The file does not remind you.', 5.7, 4.9, 7.03, 1.3, { fs: 20 });
  src(s, 'Files with errors: ' + D.cite('tola2024') + '. Mars probe: ' + D.cite('nasa_mco') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Every part is described three times',
    [
      'Lecture C2.4 showed it in the simulator, here it is in the file.',
      'The **visual shape** is for the eye: many triangles, colours, screws. The **collision shape** is for touching and for planning: a few boxes and cylinders, because it is tested thousands of times per second.',
      'Mass, centre of mass and **inertia** are for the physics. You cannot see them at all.',
      'So a robot can look perfect and still be wrong. The picture proves nothing about the other two.',
    ],
    `THREE DESCRIPTIONS (3 min)
All three pictures show the same public model of the UR5e. Left what we see. Middle the simple shapes for the collision. Right a box for each part with the same mass and the same inertia. If such a box is much larger than the part, the numbers are wrong. Many simulators can show these boxes.

WHY SIMPLE COLLISION SHAPES: a planner asks "does it touch?" a million times (C5). Two cylinders need a handful of calculations, two fine meshes need thousands.

TYPICAL MISTAKES: no collision shape: the part goes through everything. The fine mesh as collision shape: the simulation crawls. Collision shapes that overlap at the start: the robot trembles or jumps (C2.4).

LINK TO LEARNING: a program that learns in simulation sometimes finds gaps in the simple shapes and leans on something that does not exist. Show the collision shapes while you watch the learned behaviour.`,
  );
  await fig(s, A + P + 'slide25_topic6_three.png', 'Three pictures of the same arm: the detailed surface, the simple collision shapes in violet, the boxes for mass and inertia in orange', {});
  cards(
    [
      ['Visual shape', ['**for the eye**', 'fine surface with colours'], X.INK],
      ['Collision shape', ['**for touching**', 'cylinders, boxes, balls'], X.T],
      ['Mass, inertia', ['**for the physics**', 'one mass, one centre, six numbers'], X.A],
    ],
    5.7, 4.55, 7.03, 1.8, { f1: 17.5, f2: 15 },
  );
  src(s, 'Model: UR5e, ' + D.cite('menagerie') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'A link as text',
    [
      'The most common format is **URDF**, the Unified Robot Description Format. It is plain text (XML) that you can open in every editor.',
      'Here is the forearm of the arm. You see its three descriptions one below the other.',
      'The visual shape is in another file, a **mesh**: a surface made of triangles. It was drawn in millimetres, so the line has a scale of 0.001.',
      'The collision shape is a cylinder. The last block has the mass, its centre and the inertia.',
    ],
    `READING A LINK (3 min)
Go through it line by line. The numbers for mass, centre and inertia are those of the public model of the UR5e, rounded.
"xyz" in the inertial block: the centre of mass lies 19.6 cm along the forearm.
The inertia has six numbers. The first three say how hard it is to turn the part about x, y and z. The other three are zero here, because the part is nearly symmetric.
In URDF a cylinder lies along z, with its middle at the origin. So the collision block also needs an origin.

Ask, with the slide open: "About which axis is this part easiest to turn?" z, because izz is the smallest number. It is the long axis of the forearm.

XACRO: a large robot has much repeated text. ROS has a small macro language with variables and "include". Most of the public robot files in the study of Tola and Corke (95 percent) were made with it.`,
  );
  D.code(
    s,
    '<link name="forearm">\n  <visual>\n    <geometry>\n      <mesh filename="forearm.stl"\n            scale="0.001 0.001 0.001"/>\n    </geometry>\n  </visual>\n  <collision>\n    <origin xyz="0 0 0.20"/>\n    <geometry>\n      <cylinder radius="0.05" length="0.40"/>\n    </geometry>\n  </collision>\n  <inertial>\n    <origin xyz="0 0 0.196"/>\n    <mass value="2.275"/>\n    <inertia ixx="0.031" iyy="0.031" izz="0.004"\n             ixy="0" ixz="0" iyz="0"/>\n  </inertial>\n</link>',
    5.7, 1.35, 7.03, 5.05, 14,
  );
  src(s, 'Mass and inertia: UR5e, ' + D.cite('menagerie') + ', rounded.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G21', 'a program that checks it');

  s = D.slide(
    'Text left',
    'A joint as text',
    [
      'The joint hangs the forearm on the upper arm. Read it like a sentence:',
      '“The elbow turns. Its parent is the upper arm, its child the forearm. It sits 42.5 centimetres along the upper arm and 13.1 to the side. It turns about y, half a turn in both directions.”',
      'The **origin** says where, the **axis** says about which line, the **limit** says how far.',
      'With links and joints you can now read the file of any robot arm.',
    ],
    `READING A JOINT (3 min)
"origin": position x, y, z in metres on the parent, then three angles in radians, roll, pitch, yaw. All angles are zero here.
"axis": y. The direction of the axis also decides what plus means. With "0 -1 0" the joint turns the other way.
"limit": -3.14 to 3.14 rad, at most 150 Nm, at most 3.14 rad/s, that is 180 degrees per second.

Ask, with the slide open:
"Which link is the parent?" upper_arm.
"What do you change if the upper arm gets 10 cm longer?" 0.425 becomes 0.525. And the mesh, the mass and the inertia of the upper arm!
"What happens if you write upper = 180?" The joint may turn 28 times around. No error message.

LANGUAGE MODELS can write such files, quickly and nearly right. Typical mistakes are invented inertia values and exchanged axes. So: let them write, then test.`,
  );
  D.code(
    s,
    '<joint name="elbow" type="revolute">\n\n  <parent link="upper_arm"/>\n  <child  link="forearm"/>\n\n  <origin xyz="0 -0.131 0.425"\n          rpy="0 0 0"/>\n\n  <axis xyz="0 1 0"/>\n\n  <limit lower="-3.14" upper="3.14"\n         effort="150" velocity="3.14"/>\n\n</joint>',
    5.7, 1.35, 7.03, 5.05, 17,
  );
  src(s, 'After the UR5e in ' + D.cite('menagerie') + ', written as URDF.', 5.7, 6.55, 7.03);
  D.deeper(s, 'A5.G20', 'positions and angles');

  s = D.slide(
    'Title only',
    'From the drawing to the file: six steps',
    null,
    `FROM CAD TO THE FILE (3 min)
CAD is the program in which the parts of the robot are drawn.

1. GROUP: everything that is screwed together becomes one link. A housing with 60 screws is one link, not 61. This is the most important decision, and no program takes it for you.
2. AXES: draw a line for each joint and put a coordinate system on it.
3. MATERIAL: give every part its material. Otherwise the program calculates with water or with steel. Motors and other bought parts are often hollow drawings: write the weight from the data sheet.
4. EXPORT: the plug-in writes the meshes and the file.
5. SIMPLIFY: meshes with 500,000 triangles make everything slow. Some thousand per link are enough for the eye. Boxes and cylinders are enough for the collision.
6. TEST: the slides after the next ones.

HAS SOMEBODY DONE IT ALREADY? For many commercial robots a file exists: in the ROS packages of the maker or in collections such as the MuJoCo Menagerie. In the study of Tola and Corke 16 of 30 makers offered a file for at least one of their robots.`,
  );
  [
    ['1', 'Group', 'Everything that is screwed together is one link', X.S],
    ['2', 'Axes', 'A line for each joint, with a direction', X.S],
    ['3', 'Material', 'Each part gets its material, motors get their real weight', X.A],
    ['4', 'Export', 'The plug-in writes the meshes and the file', X.T],
    ['5', 'Simplify', 'Fewer triangles, simple collision shapes', X.T],
    ['6', 'Test', 'Seven short tests. Never skip this step', X.A],
  ].forEach((q, i) => {
    const x = 0.6 + (i % 3) * 4.1,
      y = 1.35 + Math.floor(i / 3) * 2.05;
    D.card(s, x, y, 3.93, 1.88);
    D.dot(s, x + 0.2, y + 0.2, 0.55, q[3], q[0], { fs: 20 });
    D.txt(s, q[1], { x: x + 0.95, y: y + 0.2, w: 2.8, h: 0.55, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, q[2], { x: x + 0.2, y: y + 0.9, w: 3.55, h: 0.9, fontSize: 17 });
  });
  note('Look first: **perhaps the maker of the robot already offers a file.**', 0.6, 5.6, 12.13, 0.85, { fs: 19 });

  s = D.slide(
    'Text left',
    'Which program writes the file?',
    [
      'For most drawing programs there is a plug-in. Many are made by volunteers. Look at the date of the last change before you choose one.',
      'A first simulation needs no drawing: write the file by hand, and you understand every line.',
      'The fine shapes can come later. The physics does not need them.',
    ],
    `PROGRAMS (2 min)
State of December 2026. The documentation of ROS 2 has a list of exporters and says clearly that the ROS team does not test them. Among them: exporters for SolidWorks, Fusion 360 and Creo, onshape-to-robot, tools for FreeCAD and Blender.

BY HAND: this course recommends it for the first robot. Use a box for the body, cylinders for the wheels, the measured mass, and the inertia formula of the box. Such a robot drives in the simulator like the real one, it only looks simple.

Ask: "What would you lose if your robot in the simulator is made of boxes?" Pictures for a camera. If the program must recognise the robot itself in camera pictures, the look matters.`,
  );
  D.table(
    s,
    [
      ['You have', 'A way to the file'],
      ['SolidWorks, Fusion 360, Creo', 'plug-ins (“URDF exporter”)'],
      ['Onshape', 'onshape-to-robot, a Python program'],
      ['FreeCAD, Blender', 'free tools, see the list'],
      ['a robot you can buy', 'the maker, or a collection'],
      ['no drawing', '**boxes and cylinders, by hand**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.1, 3.93], fs: 17, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  note('Start with boxes. **Make it right first, then pretty.**', 5.7, 5.45, 7.03, 0.95, { fs: 20 });
  src(s, 'List of programs, December 2026: ' + D.cite('ros_urdf_exporters') + ', ROS 2 documentation.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Three mistakes without an error message',
    [
      '**Millimetres.** The mesh was drawn in millimetres, the file expects metres. The part becomes a thousand times too large, and you see only a grey wall: you stand inside it.',
      '**Wrong axis.** “Up” is z in one program and y in another. The elbow turns sideways.',
      '**Wrong origin.** The mesh was drawn somewhere in space. The forearm floats beside the arm.',
      'The computer does exactly what the file says. It does not know what you meant.',
    ],
    `THE THREE CLASSICS (3 min)
Real pictures of the UR5e model. All three arms get the same movement. Middle: only the axis of the elbow was changed from y to x. Right: only the origin of the drawn forearm was moved by about 20 cm. One line each time.

MILLIMETRES ALSO REACH THE INERTIA: lengths 1,000 times too large mean an inertia that is 1,000,000 times too large. If the program calculates the mass from the volume, a gripper of half a kilogram weighs half a million tonnes. This is why the arm in our story shakes.

HOW TO FIND THEM: move one joint at a time, slowly, from its lower to its upper limit. Does it turn about the right line, and in the right direction? Compare with the real robot. Six joints, two minutes.`,
  );
  await fig(s, G + P + 'slide29_topic6_err.gif', 'Animation: a correct arm, an arm whose elbow turns around the wrong axis, and an arm whose forearm floats beside its joint', {});
  D.table(
    s,
    [
      ['Mistake', 'You see', 'Change'],
      ['Millimetres', 'a wall, or nothing', 'scale="0.001 0.001 0.001"'],
      ['Wrong axis', 'it turns sideways', '<axis xyz="0 1 0"/>'],
      ['Wrong origin', 'a part floats', '<origin> of the visual shape'],
    ],
    { x: 5.7, y: 4.85, w: 7.03, colW: [1.65, 2.2, 3.18], fs: 14.5, rowH: [0.38, 0.41, 0.41, 0.41] },
  );
  src(s, 'Model: UR5e, ' + D.cite('menagerie') + '.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'How hard is it to turn? The inertia',
    [
      'Mass says how hard it is to push something. **Inertia** says how hard it is to turn it. C2.4 introduced it.',
      'It grows with the square of the size. For a filled cube of 1 kilogram and 10 centimetres it is 0.0017.',
      'In many files you find “1 1 1”, because somebody needed a number. For our cube this is **600 times too much**. It hardly turns.',
      'A value that is far too small is dangerous in another way: the simulation can become unstable, and the screen shows “not a number”.',
    ],
    `INERTIA (3 min)
I inertia in kg m², m mass in kg, a edge of the cube in m. 1/6 x 1 x 0.1² = 0.00167. 1 / 0.00167 = 600.
A filled cube of 1 kg with an inertia of 1 would have edges of 2.45 m.

For a box with the sides a, b, c, about the axis along c: m (a² + b²) / 12. For a cylinder about its long axis: m r² / 2. These two are enough for a first model.

THE ANIMATION: the first two cubes are calculated: the same torque of 0.0025 Nm for three seconds. The right one makes a full turn, the wrong one turns by 0.6 degrees. The third is only a drawing of what an unstable simulation looks like.

The orange letters in the third picture mean "not a number". The calculation has gone beyond all limits.

ABOUT WHICH AXIS? Here about an axis through the middle of the cube.

HOW EXACT? We tried it with the lid of A5.G21: 20 percent more or less inertia changes the time of its fall by only 2.4 percent. With “1 1 1” it is more than twice the time. Three tests for the numbers of a file are in C2.G6.`,
  );
  await fig(s, G + P + 'slide30_topic6_iner.gif', 'Animation: a cube with the right inertia turns, one with a value 600 times too large hardly moves, one with a far too small value trembles and disappears', {});
  formula(s, eq('iner'), null, 5.7, 4.9, 2.4, 1.5, { fs: 24 });
  formula(s, eq('inern'), null, 8.26, 4.9, 4.47, 1.5, { fs: 19 });
  src(s, 'Left and middle: calculated. Right: drawing of an unstable simulation.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Seven short tests before you trust the file',
    null,
    `TESTS (3 min)
Let the class guess what each test finds, before you uncover the right column.

1. LOAD: does the program read the file without a message? It finds typing mistakes, and some impossible numbers.
2. LOOK: is the robot as large as it should be? Put a person or a box of 1 m beside it.
3. MOVE: every viewer has sliders for the joints. Go slowly to both limits, and look where the part goes. The numbers of the limits are not enough: with a reversed axis a lid also turns by 90 degrees, but down into the robot. For the real robot: does +10 degrees mean the same direction in both worlds? Test this with a very small and slow movement. Everybody stands outside the reach of the robot, and one person has a hand on the emergency stop.
4. STAND: put the robot 5 cm above the floor, without motors. It must fall, touch the floor and lie still.
5. WEIGH: add up all masses, put the robot on scales. More than 5 percent difference: search. Often motors, screws and cables are missing.
6. BOX: show the inertia boxes. Each must be about as large as its part.
7. DRIVE: give all wheels the same torque or move the arm along a known path. Compare with a calculation or with the real robot. For an arm: measure from the base to the tip in two different positions, in the file and on the real robot. Choose positions in which the real arm lies on a firm support. Read the angles, disconnect the power, check, and only then go near with the tape measure.

LET THE COMPUTER DO IT: tests 1, 4, 5 and 6 can run after every change of the file, like the tests of any other program.`,
  );
  D.table(
    s,
    [
      ['Test', 'How', 'It finds'],
      ['**1  Load**', 'Open it in the simulator, read every message', 'wrong names, missing brackets'],
      ['**2  Look**', 'Put a box of 1 metre beside it', 'millimetres, floating parts'],
      ['**3  Move**', 'Each joint slowly to both limits', 'wrong axes, wrong limits'],
      ['**4  Stand**', 'Let it fall from 5 cm, without motors', 'missing collision shapes, overlaps'],
      ['**5  Weigh**', 'Add up the masses, weigh the robot', 'forgotten motors, grams'],
      ['**6  Box**', 'Show the inertia boxes', 'copied or wrong inertia'],
      ['**7  Drive**', 'A short known movement, compare', 'what the others have missed'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 5.5, 4.43], fs: 17, rowH: [0.46, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.deeper(s, 'A5.G21', 'a program that checks it');

  s = D.slide(
    'Text left',
    'Which test finds which mistake?',
    [
      'We tried it. A small courier robot got eleven planted mistakes, one after the other. Each time a program ran all seven tests.',
      'No single test finds more than five. Together they find all eleven.',
      '“1 1 1” and kg mm² pass every test except the box. The robot loads, stands and drives as if nothing were wrong. C2 saw the same with another robot.',
      'One wheel without a collision shape, or too high: the robot still stands. Only driving shows it.',
    ],
    `MEASURED (3 min)
Simulation in MuJoCo with a robot of 40 kg: body, four wheels, a lid. The program is source/A5/A5_part2_robot_file_tests.py. A green hook: the number of this test leaves the range that is right for this robot. The first two mistakes stop the program at the start, so the other tests could not run.

A TWELFTH MISTAKE, not in the picture: the axis of the lid points the wrong way, and the lid opens down into the robot. Our first program missed it in all seven tests, because it looked only at the limits 0 and 90 degrees. Now test 3 also asks where the lid is at both limits, and finds it. So a test must look at the place of the part, too.

DRIVE finds most, five of eleven: the wrong axis, the wheels without collision shape, the single wheel without it, the wheel that sits too high, and the wrong mass. The right robot drives 0.88 m in two seconds, as calculated.

A PROGRAM IS NOT A PERSON: it compares numbers with the plan of this robot (size, axes, limits, masses). A mistake that nobody thought of can pass.

WHY DOES IT STAND ON THREE WHEELS? The centre of mass is exactly over the line between two opposite wheels. The body touches nothing and tilts by only 0.1 degrees. When it drives, it turns to the side.

WHY DOES THE LID NOT SHOW? Its inertia only matters when the lid moves. When we let the open lid fall shut, it took 1.31 seconds instead of 0.59. So each part has to move in some test.

Ask: "Which three tests would you run automatically?" Load, weigh and box need no person and find five of the eleven.`,
  );
  await fig(s, A + P + 'topic6_matrix.png', 'Table: eleven planted mistakes and seven tests. Load finds two, look one, move two, stand one, weigh one, box two, drive five. Every mistake is found by at least one test', {
    key: 'A file that loads and stands can still be wrong.', fs: 19,
    src: 'Own test in MuJoCo with eleven planted mistakes.',
  });
  D.deeper(s, 'A5.G21', 'the program behind it');

  s = D.slide(
    'Text left',
    'URDF and its relatives',
    [
      'URDF is simple, and nearly every program reads it. But it describes only one robot: no world, no closed loops.',
      'So the simulators have their own formats. **SDF** describes whole worlds, **MJCF** is strong in contacts, **USD** comes from animated films.',
      'Each conversion loses some details.',
      'So choose **one file as the truth** and let a program make the others.',
    ],
    `FORMATS (2 min)
One does not have to learn all of them. It is enough to know that they exist. C2.4 compares them from the side of the simulator, A4.G24 for closed loops.

URDF: in this course for ROS (C1).
SDF: Gazebo. MJCF: MuJoCo. USD: NVIDIA Isaac Sim, developed at Pixar for films.
WEBOTS has its own format (.wbt, .proto) and a converter from URDF.

ONE TRUTH: if two people change two formats by hand, there will soon be two different robots with the same name. Put the file under version control, and let the seven tests run after every change.

FOR LEARNING one often needs thousands of slightly different robots: a script changes lengths and masses and writes the files. This is called domain randomisation (C2.3).`,
  );
  D.table(
    s,
    [
      ['Format', 'Home', 'Closed loops', 'Strong point'],
      ['URDF', 'ROS', '[[a|no]]', 'read everywhere'],
      ['SDF', 'Gazebo', '[[k|yes]]', 'worlds with sensors'],
      ['MJCF', 'MuJoCo', '[[k|as a condition]]', 'contacts, learning'],
      ['USD', 'Isaac Sim', '[[k|yes]]', 'realistic pictures'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.2, 1.5, 2.0, 2.33], fs: 17, rowH: [0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  note('**One file is the truth.** A program makes the others.', 5.7, 5.1, 7.03, 1.05, { fs: 20 });
  src(s, 'Overview of the formats: ' + D.cite('tola2024') + '. To begin: ' + D.cite('ros_urdf_tutorial') + ', tutorials of ROS 2.', 5.7, 6.55, 7.03);

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'A5');

  s = D.slide(
    'Text left',
    'This week in simulation: home in time',
    [
      'A courier robot must come back before its battery is empty. You decide when it turns round.',
      '**1.** Write down your guess first: it turns round when half of the energy is gone. Does it come home?',
      '**2.** Unzip **A5_2_home_in_time.zip** and open **worlds/home_in_time.wbt** in Webots. The first run starts by itself.',
      '**3.** Choose the experiments in the **control panel** in your browser.',
      '**4.** If you like to program, write a better **turn_back** in **courier.py**.',
      'Nothing is collected and nothing is graded.',
    ],
    `THE EXERCISE (3 min)
The recording shows the program as delivered. Teal is the charge on the way out, red on the way home. It stops before the hill: let the class vote, "Does it come home?" The answer comes three slides later. The first 400 m go downhill. So the way home ends with a climb, and at 1 m/s this climb needs three times as much energy: 13.2 Wh instead of 4.4. Say this only after the vote.

A MODEL WORLD: 1 m in the picture is 100 m in reality, 1 s is 1 min. The robot does not really roll, it is moved along the street. What is calculated is the energy: rolling, hill, air, the parts that are always on, and a battery of six cells with an inner resistance.

The next slide shows the control panel. The README has the data sheet of the robot, all results and one possible solution at its end. Look at it last.

Please open the exercise once on your own computer before the lecture. Measured in Webots R2027a on a Mac.`,
  );
  await D.fit(s, G + P + 'slide33_simulation_ex2.gif', 5.7, 1.35, 7.03, 2.75, 'Recording: the courier robot drives down the street, turns round at half of its energy and is on its way home. The film stops before the hill and asks: does it come home?');
  D.code(
    s,
    'def turn_back(charge, distance):\n    """charge   : Wh, what the gauge shows\n       distance : m from home"""\n    return charge < BATTERY / 2\n    # half of the energy for each way.\n    # Sounds fair, doesn\'t it?',
    5.7, 4.25, 7.03, 2.2, 15,
  );

  // picture: A5_panel_pictures.py, part2
  s = D.slide(
    'Text left wide',
    'The control panel: choose a rule and a day',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the values for you.',
      'It draws the **gauge over the way** and the voltage of one battery cell. Below 3.0 volts the battery switches off.',
      'The rule **plan** is a finished better rule. Can your **turn_back** do the same?',
    ],
    `THE PANEL (2 min)
FIRST THE GUESSES, THEN THE WORLD: the first run starts by itself as soon as the world is open. So show the next slide first, and let everybody write down the six guesses. Then come back to this slide and open the world.

Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser. "Fast" at the top runs the simulation faster than real time.

TWO WAYS TO WORK: the panel is for people who do not want to program. There the better rule can be chosen: RULE = plan. In the program, courier.py, the same values stand at the top. Whoever wants to write the rule changes the function turn_back, saves the file, chooses turn_back() in the panel and presses "Run with these values". If it gets as far as "plan" and comes home with 3 Wh, it is as good.

THE GAUGE OVER THE WAY: to the right means away from home, down means less energy. The voltage curve makes a step down where the hill begins, because the current is larger there. This is the inner resistance (A5.3).

The panel never changes the file.`,
  );
  D.table(
    s,
    [
      ['In courier.py', 'Start value', 'What it is'],
      ['**RULE**', 'turn_back', 'your function, or the finished plan'],
      ['**RESERVE**', '3 Wh', 'as delivered, only plan uses it'],
      ['**SPEED**', '1 m/s', '0.3 to 3 m/s'],
      ['**LOAD**', '0 kg', 'parcels'],
      ['**COLD**', 'False', 'a winter day, −10 °C'],
      ['**BATTERY**', '36 Wh', 'when it is full'],
    ],
    { x: 0.6, y: 3.85, w: 6.1, colW: [1.5, 1.35, 3.25], fs: 14.5, rowH: 0.38 },
  );
  await D.fit(s, A + P + 'exercise_panel_first.png', 7.1, 1.35, 5.63, 5.2, 'Control panel in the browser: experiment 1 is open. It asks whether half of the energy for each way is fair and where the robot will stop, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `PREDICT (3 min)
Every student writes down six short predictions before the world is opened, because the first run starts by itself: home or not, and roughly how far. The questions are the same as in the README and in the control panel. The results are on the next slide. Do not show it yet.

EXPERIMENT 2 needs the better rule. Its idea is the slide "Plan the way home, piece by piece": for the piece on the flat road and for the piece on the hill, watts x metres / speed / 3600, add both, add the reserve. In the control panel the better rule can be chosen without programming (RULE = plan).

HINT FOR THE RULE: how many metres of the way home are flat? max(0, distance - 400). And how many are uphill? min(distance, 400).

THE POWER at each speed is in the README: 66 W flat and 119 W uphill at 1 m/s.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Setting', 'Think first'],
      ['**1  Half and half**', 'as delivered', 'Half for each way: is that fair? Where will it stop?'],
      ['**2  A better rule**', 'calculate the way home, reserve 3 Wh', 'How far does it get now?'],
      ['**3  Speed**', 'SPEED = 0.5, then 1.5, then 2.0 (number 2 was at 1.0)', 'Which speed gets farthest and still comes home?'],
      ['**4  Parcels**', 'LOAD = 20', 'The rule does not know about them. Where does the robot stop?'],
      ['**5  Winter**', 'COLD = True', 'Does it come home? The gauge does not feel the cold.'],
      ['**6  A winter reserve**', 'COLD = True, reserve 10, then 14 Wh', 'Which reserve is enough? How much shorter is the trip?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 4.4, 4.83], fs: 17.5, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  note('Write down: home or not, how far? Then run it. **From 3 on, keep the better rule.**', 0.6, 6.1, 12.13, 0.65, { fs: 18 });

  s = D.slide(
    'Title only',
    'Six experiments: what we measured',
    null,
    `RESULTS (4 min)
All values measured in Webots R2027a with the exercise world, battery 36 Wh, reserve 3 Wh if nothing else is written.

1. The way back is not as cheap as the way out. The battery switches off 309 m from home. Farthest point 1,136 m.
2. Home after 27 minutes with 3.0 Wh left, farthest point 818 m. Exactly it is 2.97 Wh, a little less than the reserve: the robot asks its rule every 1.2 s, and between two questions it drives on. At 3 m/s up to 0.19 Wh can be missing.
BATTERY OFF means: the electronics have switched the battery off, because the voltage of a cell has fallen to 3.0 V. The gauge then still shows 1.4 Wh in experiment 1, 4.5 Wh at 2 m/s and 13.4 Wh in the cold. Of these 13.4 Wh, 9 are not there at all: in our model a cold battery gives 27 of its 36 Wh. Of the other 4.4, about 1.3 have become heat inside the battery, and 3 are still there, but the voltage is too low to take them out at this power.
3. At 1.5 m/s it gets farther than at 1.0 or at 0.5: this is close to the best speed. At 2.0 m/s it stops 47 m before the door: the large current pushes the voltage down, and the gauge still shows 4.5 Wh. With a reserve of 5 Wh it comes home (826 m, 14 minutes).
4. The rule does not know about the parcels. Battery off 103 m from home; farthest point 790 m.
5. The gauge shows 13.4 Wh when the robot stops, 317 m from home.
6. With a reserve of 14 Wh it comes home, but only gets 520 m far instead of 818: 36 percent less. With 10 Wh it stops 114 m before the door, with 13 Wh 28 m, with 13.5 Wh 13 m. The 14 Wh are only just enough: with 1.1 m/s in place of 1.0 the robot stops 29 m before the door.

A SIMPLE MODEL: six cells with an inner resistance. When the voltage falls, the current must rise for the same power, and this pushes the voltage down even more. So the end comes quickly. A real battery also warms itself, and the robot rolls worse in the cold. So never take a reserve from a simulation without a test on the road.

THE QUESTION BEHIND IT: should the reserve be fixed, or should the robot know its load and the temperature? The second is better, and it needs only a few more lines.

Ask: "Who got farthest and still came home?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Farthest point', 'Result', 'Why'],
      ['**1  Half and half**', '1,136 m', '[[a|battery off, 309 m from home]]', 'the hill comes at the end'],
      ['**2  A better rule**', '818 m', '[[k|home, 3.0 Wh left]]', 'each piece has its own price'],
      ['**3  Speed 0.5 / 1.5 / 2.0**', '526 / **913** / 878 m', '[[k|home / home]] / [[a|off at 47 m]]', 'best speed; large current'],
      ['**4  Parcels**', '790 m', '[[a|battery off, 103 m from home]]', 'the rule does not know the load'],
      ['**5  Winter**', '818 m', '[[a|battery off, gauge at 13.4 Wh]]', 'a cold battery switches off early'],
      ['**6  Winter, 10 / 14 Wh**', '628 / 520 m', '[[a|off at 114 m]] / [[k|home]]', 'over a third of the way is lost'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 2.4, 3.3, 3.33], fs: 17, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  note('The way home is not the way out backwards: **the first 400 m downhill are now the last 400 m uphill.**', 0.6, 6.05, 12.13, 0.65, { fs: 18 });

  s = D.slide(
    'Text left',
    'The gauge over the way',
    [
      'The chart shows experiments 1 and 2. To the right means away from home, down means less energy.',
      'On the way out both robots do the same (teal). On the first 0.4 kilometres it falls slowly, because the road goes downhill.',
      'The orange robot turns at half. On the way home the hill is expensive, and the line ends 309 metres before the door.',
      'The green robot turns earlier. It meets the hill with enough energy and comes home with 3 watt-hours.',
    ],
    `READING THE CHART (2 min)
The board in the simulation draws the same curves while the robot drives.
Follow one curve with the finger: out from left to right, then home from right to left.

The steeper a line, the more energy each metre needs. At 1 m/s it is 11 Wh per kilometre downhill (40 W), 18 on the flat road (66 W) and 33 uphill (119 W).

Ask: "Where would the line of a robot in the cold end?" At 13 Wh, in the middle of the hill: the battery switches off, although the gauge is not at zero.

Ask: "How would the picture look at 0.5 m/s?" All lines steeper, because each metre costs more.`,
  );
  lines(s, J.trip.x.map((v) => String(v / 1000)), [['way out', J.trip.half_out, 's'], ['home, turned at half', J.trip.half_home, 'a'], ['home, better rule', J.trip.rule_home, 'k']], 5.7, 1.35, 7.03, 4.3, {
    title: 'Energy in the gauge, in watt-hours', xt: 'Distance from home in kilometres', xu: 0.2, xf: '0.0', x0: 0, x1: 1.2, lo: 0, hi: 36, unit: 6, fmt: '0',
    alt: 'Line chart: on the way out the gauge falls slowly from 36 to 18 watt-hours at 1,136 metres. The battery of the robot that turns there switches off 309 metres before home. The robot that turns at 818 metres comes home with 3 watt-hours',
  });
  note('The last 400 metres cost **13 watt-hours**. The first 400 cost only 4.', 5.7, 5.75, 7.03, 0.7);
  src(s, 'Same battery model as in the exercise.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Three sentences to take home',
    null,
    `SUMMARY (2 min)
Go back to the list on the board from the beginning: "What would break first, if we put our robot in front of the building?" Which guesses were right? What would you do differently now?

THE WHOLE OF A5 IN ONE SENTENCE: the body decides what the software has to do. A robot that stands well, is stiff enough, has enough energy and keeps the water out needs only a normal program.

NEXT LECTURES: C1 and C2 use the robot file. E3 comes back to people and safety, with laws and measured limits. E4 chooses all parts of a robot.`,
  );
  H.takeaway(
    s,
    [
      ['A5.3', 'Count watt-hours, not percent. Add up what is always on, and plan the way home for an old battery on a cold day.', X.A],
      ['A5.4', 'Gaps large or covered, a loop in every cable, a way out for heat and for water. Test it on the evening before.', X.S],
      ['A5.6', 'A robot file is a tree of links and joints, and each part is described three times. Looking right is not enough: test it.', X.T],
    ],
    1.35, 1.55,
  );

  H.quiz(
    [
      {
        name: 'energy',
        ask: [
          'A battery has 14.8 V and 5 Ah. The robot needs 37 W. How long does it run?',
          'You need 36 V and 9 Ah. One cell has 3.6 V and 4.5 Ah. How many cells, and how are they connected?',
          'The computer restarts whenever the robot starts to drive, but only in the afternoon. Why? What do you try first?',
          'A battery fell from the table. It looks normal. What do you do with it?',
        ],
      },
      {
        name: 'people, weather and the file',
        ask: [
          'A field robot is cleaned with a water hose. It has IP 67. Is that enough?',
          'A computer makes 20 W of heat, the box has 3 °C per watt, outside it is 35 °C. How hot does the chip get?',
          'In the simulator the forearm weighs 2,275 kg. What happened?',
          'A filled cube has 2 kg and an edge of 30 cm. What is its inertia?',
          'A robot file loads, looks right and stands on the floor. Which mistake can still be in it?',
        ],
      },
    ],
    [
      '14.8 × 5 = 74 Wh, 74 / 37 = **2 hours**',
      '10 in a row, 2 side by side: **20 cells, 10S2P**',
      'The current of the motors pushes the voltage down. First: **start more gently**.',
      'Do not use or charge it. Only if it is cool, has no warning sign and is safe to carry: outside, on stone. Then replace it.',
      'Not proven. The 7 is about a bath. For the jet it needs a 5 or 6 as well.',
      '35 + 20 × 3 = 95 °C. Too hot: it will slow down.',
      'Grams instead of kilograms. **2.275** would be right.',
      '1/6 × 2 × 0.3 × 0.3 = **0.03 kg m²**',
      'A wrong **inertia**, a wrong mass, an axis or a limit.',
    ],
    `ANSWERS (4 min)
1. E = U Q = 74 Wh. t = E / P = 2 h.
2. 36 / 3.6 = 10 in a row, 9 / 4.5 = 2 side by side.
3. A motor that starts takes a large current. In the afternoon the voltage is lower, so the same dip goes below the limit of the computer. First the free remedy: accelerate more gently. Then record the voltage, thicker cables, an own converter for the computer, a larger battery.
4. Damage inside cannot be seen, and it can catch fire later. Carry it only if it is cool, shows no warning sign and is safe to carry: outside, on stone, away from people and from everything that burns. Collection point. If it smokes, hisses or gets hotter quickly: everybody out, 112.
5. The digits for bath and jet are different tests. A device can have both: IP 65 / IP 67.
6. ΔT = P R = 60 °C. The computer will throttle before it gets there. A better way out for the heat is needed.
7. 2,275 g were written as 2275.
8. 1/6 x 2 x 0.09 = 0.03 kg m².
9. The slide with the eleven planted mistakes: weigh, box, move and drive find what load, look and stand do not.`,
  );

  D.terms(
    [
      ['Voltage', 'How strongly a battery pushes, in volts (V). In our picture the height of the water tank.', 'A5.3'],
      ['Charge', 'How much is in the battery, in ampere-hours (Ah). In our picture the water.', 'A5.3'],
      ['Energy', 'The work that can be done with it, in watt-hours (Wh): voltage times charge.', 'A5.3'],
      ['Power', 'How fast energy flows, in watts (W).', 'A5.3'],
      ['Cell, pack', 'A cell is the smallest unit, about 3.6 V. A pack is a finished battery of many cells.', 'A5.3'],
      ['NMC, LFP', 'Two types of lithium cells. NMC is lighter, LFP lives longer and heats itself only at a higher temperature.', 'A5.3'],
      ['C-rate', 'Current compared with the size of the battery. 1C empties it in one hour.', 'A5.3'],
      ['Series, parallel', 'Cells in a row: voltages add up. Cells side by side: ampere-hours add up.', 'A5.3'],
      ['Battery management system', 'The board that watches every cell and switches the battery off before damage.', 'A5.3'],
      ['Balancing', 'Makes all cells of a pack equally full.', 'A5.3'],
      ['Thermal runaway', 'Reactions inside a cell heat it faster and faster until it is destroyed. Its gas is poisonous and can burn or explode.', 'A5.3'],
      ['Short circuit', 'Metal joins plus and minus directly. A very large current flows.', 'A5.3'],
      ['IP code', 'Two digits that say how well a housing keeps out dust and water.', 'A5.4'],
      ['Drip loop', 'A cable that hangs lower than its hole, so that water falls off.', 'A5.4'],
      ['Thermal resistance', 'How many degrees hotter something gets for each watt of heat.', 'A5.4'],
      ['Throttling', 'A hot processor works more slowly to protect itself.', 'A5.4'],
      ['Link', 'A stiff part of a robot in its file.', 'A5.6'],
      ['Joint', 'Connects a parent link with a child link and says how the child may move.', 'A5.6'],
      ['URDF', 'Unified Robot Description Format, the most common robot file. It describes a robot as a tree.', 'A5.6'],
      ['Mesh', 'A surface made of triangles.', 'A5.6'],
      ['Visual and collision shape', 'One is drawn, the other one touches.', 'A5.6'],
      ['Origin', 'Position and angles of a joint or a shape, given on its parent.', 'A5.6'],
      ['Radian', 'The unit for angles in robot files. 180 degrees are 3.14.', 'A5.6'],
      ['Inertia', 'How hard it is to turn a part. It grows with the square of the size.', 'A5.6'],
    ],
    `WORDS (1 min)
For looking up. All words of this part with the topic where they are explained.`,
  );

  D.sources(
    [
      {
        head: 'Energy',
        ids: [['tb3_manual', 'TurtleBot3'], ['spot_datasheet', 'Battery, run time, charging, IP 54'], ['molicel_p45b', 'One cell'], 'bu205', 'vetter2005', 'preger2020', 'waldmann2018', 'golubkov2014', 'feng2018', ['bugryniec2024', 'Gas of a battery'], 'mei2006', 'ralston1958', ['govuk_ebike', 'Safe charging, warning signs, fire'], ['iata_lithium2026', 'Air travel'], ['ul_62368', 'Limit of 60 V'], 'nobel_chem2019'],
      },
      {
        head: 'People, water, heat',
        ids: [['iso13854-2017', 'One value: gap for a finger'], 'iec60529-2013', ['cenelec29-2007', 'Two values for warm metal'], 'bergman2016', 'rpi_thermal'],
      },
      {
        head: 'The robot file',
        ids: ['tola2024', 'chignoli2024', 'ros_urdf_exporters', 'ros_urdf_tutorial', ['nasa_mco', 'Wrong units']],
      },
      {
        head: 'Go deeper',
        ids: ['plett2015', ['prysmian_fault', 'Limit of 160 °C'], ['littelfuse_fuseology', 'Fuses'], 'hu2012', 'plett2004', 'charnov1976', 'haddadin2009', 'iso15066-2016', 'alduchov1996', 'traversaro2016', 'featherstone2008'],
      },
      { head: 'Robot models and programs', ids: [['menagerie', 'UR5e of Universal Robots, G1 of Unitree']], lines: ['Exercise world: Webots R2027a, Cyberbotics', 'Tests of robot files: MuJoCo, Google DeepMind'] },
      { head: 'Made for this course', lines: ['All pictures, animations, charts and calculated values. The robot models belong to their makers.'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, in a library catalogue or on the page of the organisation.

Standards (ISO, IEC) are protected by copyright. We cite single values and explain ideas in our own words. For a product you need the standard itself.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A5.G11', 'A battery cell as a circuit', 'Resistances, the slow part of the voltage, the largest power'],
      ['A5.G12', 'How full is the battery?', 'Counting, looking at the voltage, Kalman filter'],
      ['A5.G13', 'Charging and ageing', 'Constant current and voltage, the best moment to stop'],
      ['A5.G14', 'When a cell runs away', 'Energy, measured temperatures, neighbours'],
      ['A5.G15', 'Cables, fuses and a capacitor', 'Short circuit, one fuse for each cable, holding the voltage'],
      ['A5.G16', 'Best speed and reserve', 'Derivation, cost of transport, simulated trips'],
      ['A5.G17', 'Hit and clamp', 'Reduced mass, why speed alone does not help at a wall'],
      ['A5.G18', 'Heat as a network of resistances', 'Convection, radiation, sun, fan, time constant'],
      ['A5.G19', 'Pressure and dew in a closed box', 'Gas law, dew point'],
      ['A5.G20', 'Positions and angles in a robot file', 'Origin, roll, pitch, yaw, order of the turns'],
      ['A5.G21', 'A program that checks a robot file', 'Tree, masses, inertia boxes, and what it cannot find'],
    ],
    `GO DEEPER
Eleven items for readers who want derivations, limits and literature. They need derivatives, some electricity and some programming.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide. A5.G1 to A5.G10 are in part 1.`,
  );

  // ──────────────── G11
  s = D.deep(
    'A5.G11',
    'Text left',
    'A cell as a circuit',
    [
      'This item gives you a model of a battery that is good enough for planning and for simulation.',
      '**U₀** is the voltage of the resting cell. It depends on how full it is. **R₀** acts at once: wires, contacts, liquid.',
      '**R₁** and **C₁** together stand for the slow part: the ions need time to spread. The voltage U₁ grows and fades within seconds to minutes.',
      'One such pair is often enough for a robot. The values change with charge, temperature and age.',
    ],
    `EQUIVALENT CIRCUIT
U = U0 - I R0 - U1, with C1 dU1/dt = I - U1 / R1. I is positive when the cell is emptied. Time constant R1 C1.

Hu, Li and Peng compared twelve such models on real cells. For NMC cells the model with one RC pair was their best compromise; for LFP cells one adds hysteresis, because the resting voltage depends on whether the cell was charged or emptied before.

Plett derives the model and shows how to measure all values from pulses.

FOR A PACK of n_s cells in a row and n_p side by side: U0 times n_s, resistances times n_s / n_p, the capacitor C1 times n_p / n_s (so the time constant stays the same), plus cables, plugs and the protection board. These often add as much as the cells.

LIMITS OF THE MODEL: no temperature inside, no ageing, no differences between cells. For very large currents the resistance itself depends on the current.`,
  );
  await fig(s, A + P + 'G11_circuit.png', 'Circuit: a source U0, a resistance R0 that acts at once, a pair of R1 and C1 for the slow part, and a motor as the load', {});
  formula(s, eq('g11u'), null, 5.7, 4.3, 7.03, 1.6, { fs: 19 });
  src(s, cites('hu2012', 'plett2015') + '.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G11',
    'Text left',
    'Measure the resistance with one step',
    [
      'Switch a load on and record the voltage. The first jump shows R₀, the slow part R₁ and the time constant.',
      'The chart is calculated for a cell with 13.5 A: 202 mV at once, then up to 135 mV more within some minutes.',
      'On a robot two readings are enough. Example: 24.6 V at 2 A and 23.1 V at 14 A give **125 mΩ** for battery, plugs and cables together.',
      'Repeat it every month. If the value has doubled, **check plugs and cables first**, then the battery. The largest power on paper is **P**: 216 W for our cell, far beyond its safe limit.',
    ],
    `ONE STEP
Cell of the chart: U0 = 3.72 V, R0 = 15 mOhm, R1 = 10 mOhm, C1 = 3000 F, time constant 30 s. The load is on from 30 to 180 s of the chart. Just after switching on 3.518 V, just before switching off 3.383 V, just after it 3.586 V. 13.5 x 0.015 = 0.2025 V, 13.5 x 0.010 = 0.135 V.

LARGEST POWER: P = I (U0 - I R0) is largest at I = U0 / (2 R0). For our cell with its average voltage of 3.6 V this gives 216 W at 120 A. This is a limit of the circuit, not of the cell: the voltage would be halved, and the other half of the power would heat the cell. The data sheet allows 45 A, and only until the cell reaches 80 °C. Then the cell gives 132 W and makes 30 W of heat. The heat, not the circuit, sets the limit.

THE VALUE HAS GROWN: this measurement sees the whole way of the current. A loose or dirty plug, a bad crimp, a switch or a damaged cable can be the reason, and such a place gets hot. Look there first, with the battery disconnected. Then measure the voltage with the same two currents directly at the plug of the battery. Only if the value is high there, too, it is the battery (or its protection board).

MEASURING ON THE ROBOT: R = (voltage before - voltage after) / (current after - current before) = (24.6 - 23.1) / (14 - 2) = 0.125 ohm. Two readings that have settled contain the slow part, too. Compare only values taken at a similar charge and temperature. Choose two states that last some seconds, for example standing and driving at a constant speed. Read voltage and current at the same moment. Use the display of the battery management system or a power meter. Do not short-circuit anything, and do not measure inside the pack.`,
  );
  lines(s, J.step.t.map((v) => String(v + 30)), [['voltage of the cell', J.step.v, 's']], 5.7, 1.35, 7.03, 3.3, {
    title: 'Voltage of one cell, load of 13.5 A from 30 to 180 s', xt: 'Time in seconds', xu: 30, xf: '0', x0: 0, x1: 330, lo: 3.3, hi: 3.8, unit: 0.1, fmt: '0.0',
    alt: 'Line chart: the voltage jumps from 3.72 to 3.52 volts when the load starts, then falls slowly to 3.38; when the load ends it jumps up to 3.59 and rises slowly back',
  });
  formula(s, eq('g11r'), null, 5.7, 4.85, 4.45, 1.5, { fs: 18 });
  formula(s, eq('g11p'), null, 10.3, 4.85, 2.43, 1.5, { fs: 19 });
  src(s, 'Own calculation, method after ' + D.cite('plett2015') + '.', 5.7, 6.55, 7.03);

  // ──────────────── G12
  s = D.deep(
    'A5.G12',
    'Text left',
    'Two ways to know the charge',
    [
      'The battery has no window. This item shows how the percent on the display are made.',
      '**Counting:** add up the current that flows out. It is smooth, but each small error of the sensor adds up. An error of 0.1 A over 8 hours is 9% of a 9 Ah pack.',
      '**Looking:** the resting voltage tells how full the cell is. For NMC 1% changes it by 8 mV. For LFP the curve is nearly **flat**: 1 mV.',
      'An error of 5 mV is then an error of 5%. So an LFP gauge has to rely on counting, and it can be far wrong.',
    ],
    `COUNTING AND LOOKING
Counting (Coulomb counting): z is the state of charge between 0 and 1, I the current in A, Q the capacity in the same units: with seconds, use ampere-seconds (1 Ah = 3,600 As).
0.1 A x 8 h = 0.8 Ah, 0.8 / 9 = 8.9 percent.

LOOKING: slopes of our typical curves between 40 and 60 percent: NMC 8.3 mV per percent, LFP 1.0 mV per percent. A voltage error of 5 mV means 0.6 percent for NMC, 5 percent for LFP. Under load one must first add I R, and the slow part, too.

The curves are typical shapes, drawn for this course. Real ones are measured with very small currents, for each type of cell.

WHY LFP GAUGES GO WRONG: the voltage gives only a weak hint. In addition the resting voltage of LFP depends on whether the cell was charged or emptied before (hysteresis). So a wrong start value or a wrong capacity stays unnoticed for a long time.

WHY MANUALS ASK FOR A FULL CHARGE: at the upper end the LFP curve rises steeply. There the counter can be set to 100 percent.`,
  );
  lines(s, strs(J.ocv.s), [['NMC', J.ocv.nmc, 't'], ['LFP', J.ocv.lfp, 's']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Resting voltage of one cell, typical curves', xt: 'State of charge in percent', xu: 20, xf: '0', x0: 0, x1: 100, lo: 2.4, hi: 4.4, unit: 0.4, fmt: '0.0',
    alt: 'Line chart: the NMC curve rises from 2.6 to 4.2 volts, the LFP curve stays nearly flat at 3.3 volts between 20 and 90 percent',
  });
  formula(s, eq('g12c'), ['[[s|z]] state of charge, 0 to 1', 'I current, Δt time step, Q capacity'], 5.7, 5.25, 7.03, 1.15, { fs: 22, split: 3.4, size: 15 });
  src(s, 'Curves drawn for this course. Method: ' + D.cite('plett2004') + '.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G12',
    'Text left',
    'Counting and looking together',
    [
      'The same idea as for the position of a robot: counting drifts, looking corrects. A **Kalman filter** does both.',
      'It predicts the voltage from its own estimate and compares it with the measured one. The difference corrects the charge. After the first measurements its line lies on the true one.',
      'In our simulation the start is wrong by 20 points of 100 and the current sensor by 0.1 A. After 150 minutes counting is wrong by 26 points, the filter by less than one.',
      'But the filter had a perfect model of the cell. A real one is old, cold, and different.',
    ],
    `EXTENDED KALMAN FILTER
State: charge z and slow voltage U1. Prediction: counting, and the RC pair. Measurement: U = U0(z) - I R0 - U1. The slope dU0/dz enters the gain K. Where the curve is flat, K becomes small, and the filter nearly only counts. That is the problem of LFP.

SIMULATION: NMC cell of 4.5 Ah, true start 90 percent, assumed start 70 percent, current sensor 0.1 A too high, noise of the voltage 5 mV, one step each 10 s. After 150 minutes: true 12.3, counting -13.3, filter 12.2 percent. Counting even gives a negative charge.

OUR FILTER USES THE SAME MODEL AS THE SIMULATED CELL. This is the best case. With a wrong capacity, resistance or temperature the error is some percent. Plett's three papers treat this, and also how the filter learns capacity and resistance.

The Kalman filter itself is explained in C3.3.`,
  );
  lines(s, strs(J.kal.t), [['true', J.kal.true, 'k'], ['counted', J.kal.cnt, 'a'], ['filter', J.kal.kal, 't']], 5.7, 1.35, 7.03, 3.75, {
    title: 'State of charge in percent, simulation', xt: 'Time in minutes', xu: 30, xf: '0', x0: 0, x1: 150, lo: -20, hi: 100, unit: 20, fmt: '0',
    alt: 'Line chart: the counted charge starts 20 percent too low and drifts further away to minus 13 percent, the filter follows the true charge from 90 to 12 percent',
  });
  formula(s, eq('g12k'), null, 5.7, 5.25, 7.03, 1.15, { fs: 20 });
  src(s, 'Own simulation, method after ' + D.cite('plett2004') + '.', 5.7, 6.55, 7.03);

  // ──────────────── G13
  s = D.deep(
    'A5.G13',
    'Text left',
    'Constant current, then constant voltage',
    [
      'This item explains why the last part of charging is slow, and when to drive away.',
      'First the charger holds the **current**. The voltage rises. At 4.2 V per cell it must not rise further. From then on the charger holds the **voltage**, and the current fades.',
      'In our simple model the change comes at 86%, after 52 minutes. The rest takes 25 more.',
      'A fast charge reaches 4.2 V earlier, because I R is larger. So more of the charge falls into the slow part.',
    ],
    `CC-CV
Simulation: cell of 4.5 Ah, 1C = 4.5 A, total resistance while charging 30 mOhm, slow effects included, stop at 0.05C. 80 percent after 48 minutes, change at 86 percent, end after 77 minutes at 99 percent. Real cells are often slower at the end, because their resistance grows with the charge.

AGEING: Vetter and others name the reasons. A high voltage and a high temperature make the layer on the graphite grow. Very fast charging, above all in the cold, deposits metallic lithium (Waldmann and others). Preger and others tested commercial cells: 200 to 2,500 full charges for NMC and 2,500 to 9,000 for LFP until 80 percent of the capacity is left. A full charge is counted here by the charge that has passed (equivalent full cycle): charge that passed / capacity on the label. Most of the LFP values are estimated from the trend, because these cells had not yet fallen to 80 percent.

ENERGY OVER THE LIFE: with this way of counting the ageing is already inside, so do not subtract it again. A pack with 324 Wh gives about 162 kWh in 500 full charges and 972 kWh in 3,000, if we take the voltage on the label. An old pack only needs more rounds for the same energy. Divide the price by this number, and an expensive long-lived battery can be the cheaper one.`,
  );
  lines(s, strs(J.cccv.t), [['charge in percent', J.cccv.s, 's'], ['current, in percent of 4.5 A', J.cccv.i.map((v) => (v * 100) / 4.5), 'a']], 5.7, 1.35, 7.03, 4.3, {
    title: 'Charging one cell with 1C, simple model', xt: 'Time in minutes', xu: 10, xf: '0', x0: 0, x1: 80, lo: 0, hi: 110, unit: 20, fmt: '0',
    alt: 'Line chart: the charge rises in a straight line to 86 percent in 52 minutes while the current is constant, then the current fades and the charge creeps towards 99 percent after 77 minutes',
  });
  src(s, cites('vetter2005', 'waldmann2018', 'preger2020') + '. Curve: own calculation.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G13',
    'Text left',
    'The best moment to stop charging',
    [
      'The robot works, drives to the charger, charges up to the share **s**, and works again. Which s gives the most work per day?',
      'W is the share of the time at work: working time divided by the whole round.',
      'With the two data points of Spot and 5 minutes for the way, the best stop is at **80%**: 57% of the time at work, against 42% with a full charge.',
      'Biologists know the same rule: a bee leaves a flower before it is empty. It is called the marginal value theorem.',
    ],
    `THE MARGINAL VALUE THEOREM
W(s) = T_r s / (T_r s + t_c(s) + t_w): T_r run time with a full battery (90 min), t_c charging time to s, t_w time for the way.
Setting the derivative to zero: stop when the gain per minute of charging has fallen to the average gain of the whole round. The longer the way, the longer one should stay.

ASSUMPTION ABOUT THE CURVE: the data sheet gives only two points, 80 percent in 50 minutes and 100 percent in 2 hours. We took a straight line to 80 percent and then a curve that fades. Because of the bend at 80 percent the best point stays there for ways between about 1 and 20 minutes. With a measured curve the best point would move smoothly.
Way 5 min: 56.7 percent at s = 0.8, 41.9 at s = 1. Way 20 min: 50.7 and 39.1.

AS A FORMULA: for a smooth curve the best s fulfils s t_c'(s) = t_c(s) + t_w. At a bend, and at 100 percent, one has to compare the values.

NOT IN THE FORMULA: the robot must never arrive empty (add the reserve), the way to the charger costs energy, too, and charging between 20 and 80 percent is kinder to the battery.

Charnov (1976) derived the rule for animals that search for food.`,
  );
  lines(s, strs(J.stop.s), [['way 5 minutes', J.stop.w5, 's'], ['way 20 minutes', J.stop.w20, 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Share of the time at work, in percent', xt: 'Stop charging at (percent)', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 70, unit: 10, fmt: '0',
    alt: 'Line chart: the share of working time rises with the charge up to a highest point at 80 percent and then falls, 57 percent for a way of 5 minutes and 51 percent for 20 minutes',
  });
  formula(s, eq('g13w'), null, 5.7, 5.25, 7.03, 1.15, { fs: 21 });
  src(s, cites('charnov1976', 'spot_datasheet') + '. Shape of the charging curve assumed.', 5.7, 6.55, 7.03);

  // ──────────────── G14
  s = D.deep(
    'A5.G14',
    'Text left',
    'The energy is enough to heat the cell',
    [
      'This item shows why a burning battery cannot be put out like paper.',
      'A cell with 16.2 Wh holds 58 kJ in 70 grams. If all of it became heat, the cell would get about **830 degrees** hotter. The chemical reactions add more.',
      'In a test three small cells were heated slowly, until they began to heat themselves.',
      'Part of the oxygen comes from the cell. So a blanket does not stop it.',
    ],
    `ENERGY AND TEMPERATURE
58.3 kJ / (0.070 kg x 1.0 kJ/(kg K)) = 833 K. The heat capacity of 1 kJ/(kg K) is a rounded value for such cells, and all losses are neglected. So this is an estimate of the size, not a prediction.

THE TEST: Golubkov and others (2014) put cylindrical cells of size 18650 into a closed reactor with argon and heated them. At least three tests per type. The mixed cathode with much cobalt had 9.9 Wh, the NMC cell 5.7 Wh, the LFP cell 3.5 Wh. So part of the difference comes from the energy, not from the chemistry alone. The LFP cell ran away much more slowly: its gas came out in 30 seconds instead of less than one.

THE CHAIN after Feng and others: layer on the graphite breaks down, separator melts, both sides touch, the cathode gives off oxygen, the liquid burns.

THE GAS contains hydrogen and carbon monoxide: it is poisonous, and it can burn. Three things can happen. It catches fire at once. It catches fire later, when it meets a spark or a hot part. Or it does not burn at all. The second case is the most dangerous one in a closed room: the gas collects, and when somebody opens a door, fresh air comes in and the mixture can explode. LFP cells release gas without flames more often than NMC cells (review of Bugryniec and others, 2024). So no flames does not mean no danger.

That is why the rule is: out, close the door, stay out, 112.`,
  );
  formula(s, eq('g14t'), null, 5.7, 1.35, 7.03, 1.3, { fs: 20 });
  D.table(
    s,
    [
      ['Test with small cells', 'Mixed, much cobalt', 'NMC', 'LFP'],
      ['Heats itself from', '149 °C', '168 °C', '195 °C'],
      ['Highest temperature', '853 °C', '678 °C', '404 °C'],
      ['Gas set free', '265 mmol', '149 mmol', '50 mmol'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [2.3, 1.93, 1.4, 1.4], fs: 16, rowH: [0.55, 0.62, 0.62, 0.62] },
  );
  note('LFP: later and cooler, but **not harmless**. Its gas can burn, too.', 5.7, 5.45, 7.03, 0.95, { fs: 18 });
  src(s, D.cite('golubkov2014') + ', cells with different energy. ' + cites('feng2018', 'bugryniec2024') + '.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G14',
    'Text left',
    'From one cell to the whole pack',
    [
      'When one cell runs away, the design of the pack decides whether the neighbours follow.',
      'Makers leave space between the cells, insulate them, and lead the gas away from the next cell and from people.',
      'Before transport each type must pass tests of the United Nations, **UN 38.3**.',
      'This is one more reason to buy packs and not to build them.',
    ],
    `PROPAGATION
A pack like ours with 324 Wh holds 1.2 MJ of electrical energy. If the cells touch each other, the heat of one can bring the next one above its limit. The danger grows with the energy per volume and with the state of charge. A half-full cell sets free less energy; this is one reason why batteries are often shipped partly charged. The guidance of IATA recommends spare batteries with less than 25 percent for the flight.

WHAT A ROBOT DESIGNER DECIDES
1. The place: not between the motors, not in the crash zone at the front, reachable without tools for the fire brigade or the user.
2. A fixed, hard case around the pack. The battery must not be the bumper.
3. A way for gas out of the robot, away from people.
4. The temperature of the battery in the log, with an alarm.
5. A fuse close to the battery.

For a product, standards for batteries and for the type of machine apply. E3 speaks about the way through them.`,
  );
  rows(
    s,
    [
      ['Place', 'Away from motors and from the front', X.S],
      ['Case', 'Hard and fixed. The battery is not the bumper', X.T],
      ['Gas', 'A way out that does not point at people', X.A],
      ['Sensor', 'Battery temperature in the log, with an alarm', X.S],
      ['Fuse', 'Close to the battery', X.INK],
    ],
    5.7, 1.35, 7.03, 0.75, 0.11, 1.5, { f1: 18, f2: 17 },
  );
  note('Pack of 324 Wh: **1.2 megajoules**.', 5.7, 5.7, 7.03, 0.7, { fs: 18 });
  src(s, cites('feng2018', 'iata_lithium2026') + '.', 5.7, 6.55, 7.03);

  // ──────────────── G15
  s = D.deep(
    'A5.G15',
    'Text left',
    'What a short circuit does to a cable',
    [
      'This item calculates why the fuse belongs near the battery.',
      'A cable of our 36 V pack is crushed, and both wires touch. Now only small resistances limit the current: almost **500 amperes**.',
      'After **0.19 seconds** a copper wire of 1.5 mm² has 160 °C, the limit for common PVC insulation. Above this a fire can start.',
      'The right fuse stops the current earlier. It must sit where the cable begins: it protects only what comes after it.',
    ],
    `SHORT CIRCUIT
42 V / (0.075 + 0.010) ohm = 494 A. 0.010 ohm stands for a short piece of cable and the contact, so the cable is crushed close to the battery. We used the same 494 A for all three wires, to compare them. Further away the wire itself limits the current: 1 m of 1.5 mm² there and back has 0.023 ohm. The power is 20.8 kW, most of it inside the pack. A good protection board switches off within a fraction of a millisecond to some milliseconds. The fuse is the second defence, if the board fails.

HEATING OF THE WIRE, all heat stays in the copper: dT/dt = rho(T) J² / (c density), with rho = 0.0175 ohm mm²/m at 20 °C, 0.39 percent more per degree, c x density = 3.45 MJ/(m³ K). 1.5 mm²: 0.194 s. 2.5 mm²: 0.539 s. 6 mm²: 3.10 s. These are allowed times, so the table rounds them down. The calculation gives the temperature of the copper, not of the insulation. Makers of cables allow at most 160 °C for a conductor with PVC insulation in a short circuit. What happens above this depends on the cable: the insulation gets soft and is damaged, and it can catch fire.

494 A IS AN EXAMPLE, not the largest current. If the cables touch directly at the plug, the same model gives 42 / 0.075 = 560 A, and the wire of 1.5 mm² has only 0.15 s. In the first moment a real pack can give even more: the data sheet of the cell names 7 milliohm for alternating current and 15 for direct current.

IN NORMAL USE: 1 m of cable means 2 m of copper, there and back. 1.5 mm² has 23 milliohm: 20 A cost 0.47 V and 9.3 W.

DO NOT TRY THIS. A short circuit of a lithium battery is dangerous in any form. All values here are calculated.`,
  );
  formula(s, eq('g15i'), null, 5.7, 1.35, 7.03, 1.35, { fs: 21 });
  D.table(
    s,
    [
      ['Copper wire', 'Loss at 20 A, 1 m there and back', 'At 494 A it reaches 160 °C after'],
      ['1.5 mm²', '9.3 W', '[[a|0.19 s]]'],
      ['2.5 mm²', '5.6 W', '0.53 s'],
      ['6 mm²', '2.3 W', '3.1 s'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [1.7, 2.6, 2.73], fs: 16, rowH: [0.75, 0.55, 0.55, 0.55] },
  );
  note('Calculated, **not to be tried**. A short circuit of a battery is always dangerous.', 5.7, 5.5, 7.03, 0.9, { fs: 17 });
  src(s, 'Own calculation: all heat stays in the copper. Limit: ' + D.cite('prysmian_fault') + '.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G15',
    'Text left',
    'One fuse for each cable size',
    [
      'The current divides, and the cables get thinner. A thin cable behind a large fuse is not protected: it can burn while the fuse still holds.',
      'So wherever a thinner cable begins, a smaller **fuse** begins, too.',
      'The value lies between two limits: above the largest normal current, below what the cable can carry for ever.',
      'Motors and computer get separate branches from the battery. Then the dip of the motors reaches the computer less.',
    ],
    `FUSES
Order from the battery: fuse, main switch, distribution. Behind it one branch per group.

CHOOSING needs three things from the data sheet of the fuse. (1) Its nominal current: above the normal current, below what the cable can carry for ever. Example: the computer takes 22 W at 36 V = 0.6 A, for a moment 2 A, so one looks at fuses around 3 A. (2) The time until the current has really stopped. A fuse melts first, then an arc burns inside for a moment, and only then the current is zero. The curves in many data sheets show only the melting. So look for the total clearing time or the clearing I²t, and take its largest value. It must be below what the cable can stand, at every fault current from the smallest to the largest. For 1.5 mm² our model allows 47,000 A²s. (3) The largest current that it can interrupt at this direct voltage. It must be above the largest short-circuit current of the pack. Ask the maker of the pack for this value: our 494 A are only an example, and at the plug it can be more. For a real robot a person with experience checks all this. Look at the voltage of the fuse, too: a fuse for 32 V, as in cars, is not made for a battery of 42 V. The arc may not go out.

DOES THE REST GO ON WHEN ONE BRANCH HAS A FAULT? Only if the small fuse has cleared the fault before the main fuse melts and before the protection board opens. So the clearing I²t of the small fuse must be below the melting I²t of the main fuse. This is called coordination. A protection board often opens within milliseconds, and then the whole robot is dark. So plan for this case, too.

SLOW AND FAST: motors take a multiple of their current when they start. A fast fuse would blow. There are slow fuses with a curve of current over time in their data sheet.

THE EMERGENCY STOP should take away the power of the motors, and leave the computer and the brakes working. How this is done in a safe way: A4 and E3.

THE ELECTRICAL DRAWING of a whole robot is part of E4.`,
  );
  await fig(s, A + P + 'G15_fuse.png', 'Drawing: battery, fuse close to it, main switch, then three branches: motors, computer with its own converter and fuse, sensors with their own small fuse', {
    key: 'Largest normal current **< fuse <** what the cable can carry. And it must stop a short circuit **in time**, at this voltage.', fs: 19,
    src: 'Drawn for this course. Melting, arc, clearing: ' + D.cite('littelfuse_fuseology') + '. A whole robot: E4.',
  });

  s = D.deep(
    'A5.G15',
    'Text left',
    'How long can a capacitor help?',
    [
      'A capacitor in front of the converter of the computer can bridge a dip. How large must it be?',
      'Its energy is C U² / 2. So the difference of the **squares** of the voltages counts.',
      'The table shows it for 25 W during 0.1 s: a large part at 12 V, a small one at 36 V.',
      'So a wide input range is worth more than a large capacitor. A diode in front keeps the motors from taking the charge.',
    ],
    `HOLD-UP TIME
C = 2 P t / (U1² - U2²). 2 x 25 x 0.1 = 5 J. 5 / (121 - 81) = 0.125 F. 5 / (1296 - 400) = 0.0056 F.

THE OTHER SIDE: when the battery is connected, an empty capacitor looks like a short circuit. 10 mF at 42 V through 50 milliohm would start with 840 A: a loud spark that burns the plug. So larger robots charge the capacitors first through a resistor. With 100 ohm the current starts at 0.42 A, the time constant is 1 s, and after 5 s only 0.3 V are missing. Then the main contact closes. Many motor drivers and battery boards do this by themselves.

SAFETY: a capacitor keeps its charge after the battery is gone. Wait, measure, then touch.`,
  );
  formula(s, eq('g15c'), ['[[a|C]] capacity in farads', 'P power, t time to bridge', 'U₁ voltage before, U₂ lowest voltage'], 5.7, 1.35, 7.03, 1.6, { fs: 25, split: 3.0, size: 16 });
  D.table(
    s,
    [
      ['25 W for 0.1 s', 'From', 'To', 'Capacitor'],
      ['small robot, 3S', '11 V', '9 V', '[[a|125 mF]]'],
      ['larger robot, 10S', '36 V', '20 V', '[[k|5.6 mF]]'],
    ],
    { x: 5.7, y: 3.2, w: 7.03, colW: [2.9, 1.2, 1.2, 1.73], fs: 18, rowH: [0.55, 0.7, 0.7] },
  );
  note('Use the voltage range first, then the capacitor.', 5.7, 5.45, 7.03, 0.9, { fs: 19 });
  src(s, 'Own calculation, without losses of the converter.', 5.7, 6.55, 7.03);

  // ──────────────── G16
  s = D.deep(
    'A5.G16',
    'Text left',
    'The best speed, derived',
    [
      'The energy per metre has three parts: the base load P₀ divided by v, rolling (constant), and air and losses that grow with v².',
      'Set the derivative to zero. Rolling, mass and slope **disappear**: they cost energy, but do not move the best speed.',
      'The cube root makes the result robust: eight times the base load only doubles the best speed.',
      'To compare robots, divide by the weight. This **cost of transport** is 0.16 for the courier at its best speed.',
    ],
    `DERIVATION
E/d = P0 / v + (c_r m g + k v²) / eta. Derivative: -P0 / v² + 2 k v / eta = 0, so v³ = P0 eta / (2 k).
P0 = 40 W, eta = 0.6, k = 4 N/(m/s)²: v³ = 3, v = 1.44 m/s. P0 = 100 W: 1.96. P0 = 320 W: 2.88.

ON THE HILL the best speed is the same, as long as the efficiency is constant. Real motors are not constant: at a steep hill the current, and with it the loss in the winding, grows. Then one should drive slower uphill. Downhill, where the force becomes negative, the formula does not hold.

COST OF TRANSPORT = E / (m g d) = P / (m g v), without a unit. Courier: 0.26 at 0.5 m/s, 0.169 at 1 m/s, 0.156 at 1.44 m/s. Walking robots and animals: B1.

PEOPLE: Ralston (1958) found the lowest energy per metre near the speed that people choose by themselves. The reason is the same: the body has a base load.

Mei and others use such a power model to plan which robots drive where, and how fast.`,
  );
  formula(s, eq('g16e'), null, 5.7, 1.35, 7.03, 1.35, { fs: 22 });
  formula(s, eq('g16v'), null, 5.7, 2.85, 7.03, 1.35, { fs: 21 });
  D.table(
    s,
    [
      ['Base load', 'Best speed', 'Energy per kilometre'],
      ['40 W', '1.44 m/s', '17.0 Wh'],
      ['100 W', '1.96 m/s', '26.7 Wh'],
      ['320 W', '2.88 m/s', '51.7 Wh'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [2.1, 2.2, 2.73], fs: 16, rowH: [0.47, 0.5, 0.5, 0.5] },
  );
  src(s, cites('ralston1958', 'mei2006') + '. Values: courier robot.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G16',
    'Text left',
    'How large should the reserve be?',
    [
      'The plan for the way home is never exact. Rolling, wind, motor and battery all differ a little from the data sheet.',
      'So we let the computer drive 100,000 trips from 700 metres, each with slightly different values. The chart shows how many end on the road.',
      'With 3 Wh of reserve **3.3%** do not come home, with 4 Wh 0.7%, with 5 Wh 0.1%.',
      'Which number is right? That is not a question for mathematics. What does it cost to fetch the robot?',
    ],
    `MONTE CARLO
Assumed scatter, normal distributions: rolling resistance 12 percent, air and speed losses 10, efficiency 5, capacity 4 percent of 36 Wh. Way home from 700 m: 300 m flat and 400 m uphill, plan 18.7 Wh. The reserve must cover the extra energy and the missing capacity. Standard deviation of both together 1.6 Wh.
Reserve for 90, 95, 99, 99.9 percent: 2.1, 2.7, 3.8, 5.1 Wh.
The battery model with falling voltage is not in this calculation. At large power it needs an extra reserve, as experiment 3 shows.

INDEPENDENT ERRORS add up less than one fears: the variances (the squares of the standard deviations) are added, not the errors themselves. But a cold day changes capacity and rolling together. Then the errors are not independent, and the reserve is too small.

BETTER THAN A LARGER RESERVE: measure on the way out. If the robot needed 10 percent more than planned, multiply the plan for the way home by 1.1. This finds errors that act on the way out, too, such as rolling or air. It does not find everything: downhill our courier needs 40 W with or without parcels, and the gauge does not feel a cold battery. So load and temperature have to be measured in another way.`,
  );
  lines(s, strs(J.res.x), [['trips that do not come home', J.res.p, 'a']], 5.7, 1.35, 7.03, 4.0, {
    title: 'Trips that end on the road, in percent', xt: 'Reserve in watt-hours', xu: 1, xf: '0', x0: 0, x1: 8, lo: 0, hi: 60, unit: 10, fmt: '0',
    alt: 'Line chart: without reserve about half of the trips do not come home, with 2 watt-hours 11 percent, with 3 watt-hours 3.3 percent, with 5 watt-hours 0.1 percent',
  });
  note('Measure on the way out: some errors, not all, show there.', 5.7, 5.5, 7.03, 0.9, { fs: 18 });
  src(s, 'Own simulation with assumed scatter.', 5.7, 6.55, 7.03);

  // ──────────────── G17
  s = D.deep(
    'A5.G17',
    'Text left',
    'A free hit: both masses count',
    [
      'A person who is hit can move away. So not the whole mass of the robot counts, but the **reduced mass** μ of robot and body part.',
      'The courier has 40 kg. Against a hand and forearm that move freely (4 kg) μ is only 3.6 kg. Against a wall μ is the whole 40 kg.',
      'With the same contact at 1 m/s the force is 270 N for the free arm and **894 N** at the wall.',
      'So the wall behind the person is as important as the robot.',
    ],
    `REDUCED MASS
Energy that has to go into the contact: mu v² / 2, with mu = m_R m_H / (m_R + m_H). For a linear spring k: F = v sqrt(k mu).
40 kg and 4 kg: mu = 3.64 kg. k = 20,000 N/m (an example): F = 270 N, energy 1.8 J. Wall: mu = 40 kg, F = 894 N, 20 J.
Standing adult, 75 kg, hit at the trunk: mu = 26 kg, 722 N. In reality the trunk is softer, and the person takes a step.

For an arm the mass m_R is not simply the mass of a link. It depends on the position of the arm and on the direction of the hit, and it is called the effective mass. The 4 kg on the main slide are an example value.

These numbers explain the influence of the masses. They are no limits and no proof of safety. ISO/TS 15066 has a similar model with values for parts of the body, and the new ISO 10218-2 takes it over.

Haddadin and others measured robots against crash-test dummies. For a free head the mass of the robot soon stops to matter, the speed decides. For a clamped head the mass matters fully.

The derivation of F = v sqrt(k m) for a gripper finger is in A4.G11.`,
  );
  lines(s, strs(J.clamp.v), [['person can move away', J.clamp.free, 's'], ['person at a wall', J.clamp.wall, 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Largest force in newtons, robot of 40 kg', xt: 'Speed in metres per second', xu: 0.5, xf: '0.0', x0: 0, x1: 1.5, lo: 0, hi: 1400, unit: 200, fmt: '#,##0',
    alt: 'Line chart: both forces grow in proportion to the speed; at 1 metre per second 270 newtons for a person who can move away and 894 at a wall',
  });
  formula(s, eq('g17f'), null, 5.7, 5.25, 7.03, 1.15, { fs: 21 });
  src(s, cites('haddadin2009') + '. Contact of 20,000 N/m, body part of 4 kg: example values.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G17',
    'Text left',
    'The clamp: slow does not mean safe',
    [
      'After the hit the robot may keep pushing. Its speed is zero, and the formula for the hit says nothing.',
      'Now the force comes from the **motors**. With 12 Nm at wheels of 10 cm radius the courier pushes with 120 N.',
      'The person cannot get out. So the standards set lower limits for the clamp.',
      'Stopping alone can keep the hand caught. Plan before how the person gets free.',
    ],
    `TWO KINDS OF CONTACT
ISO/TS 15066 distinguishes a short contact, where the body part can move away (transient), and a contact in which it is clamped (quasi-static). For the short one higher values are allowed. The values themselves are in the standard.

12 Nm / 0.10 m = 120 N, if the wheels do not slip. With a gear and good tyres it can be much more.

WHAT HELPS
1. Current limit in the motor driver: works also when the main program hangs.
2. Contact detection: motor current larger than expected, or a soft bumper with a switch.
3. Reaction: decide in the design how the person gets free, and test it. A small way back can help, but only if nobody stands behind the robot. Motors off can help, if people can then push the robot away. But without motor power an arm can fall and a vehicle on a slope can roll: there a brake is needed. A robot that only locks its brakes keeps the hand clamped.
4. Design: gaps large or closed (main slide), no place where a body part fits between robot and wall.

For an arm: joint torque divided by the lever arm, the distance from the joint at a right angle to the force. Close to the joint the force is many times larger. So an elbow can clamp harder than a hand with the same torque.`,
  );
  D.table(
    s,
    [
      ['', 'Hit', 'Clamp'],
      ['How long', 'some milliseconds', 'until somebody acts'],
      ['Force comes from', 'mass and speed', 'motors'],
      ['Slower helps', '[[k|yes, in proportion]]', '[[a|no]]'],
      ['Padding helps', '[[k|yes]]', 'only spreads the force'],
      ['Best remedy', 'drive slowly', 'limit the torque, plan the way out'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.9, 2.4, 2.73], fs: 16.5, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  note('12 Nm / 0.1 m = **120 N**', 5.7, 5.45, 7.03, 0.95, { fs: 18 });
  src(s, 'The two kinds of contact: ' + cites('iso15066-2016', 'haddadin2009') + '.', 5.7, 6.55, 7.03);

  // ──────────────── G18
  s = D.deep(
    'A5.G18',
    'Text left',
    'Heat flows through a chain of resistances',
    [
      'This item lets you calculate the temperature in a box on paper.',
      'Each step of the way costs degrees. The resistances add up like electrical ones.',
      'For a box of 20 × 13 × 10 cm: 1.07 inside, 0.13 for 3 mm of plastic, 0.71 outside. With 10 W the air in the box gets 19 degrees warmer, in the sun 33.',
      'The wall itself hardly matters. The largest resistance is the small chip in still air. So connect it to the wall.',
    ],
    `NETWORK
Area 2 (0.2 x 0.128 + 0.2 x 0.1 + 0.128 x 0.1) = 0.117 m². h inside 8, outside 12 W/(m² K) (typical for slow air, radiation included). Plastic k = 0.2 W/(m K), 3 mm: L / (k A) = 0.13 K/W. Aluminium of 2 mm: 0.00009 K/W, nothing.
Sum 1.91 K/W: 19 K with 10 W, in the shade. In the sun 20 W more enter at the outer wall (next slide). They pass only the last resistance: 10 x 1.20 + 30 x 0.71 = 33 K.
CHIP TO AIR: 10 cm² of surface with h = 10 would mean 100 K/W, 1000 K with 10 W. So a chip without a heat sink cannot give 10 W to still air. This is why the board and the heat sink spread the heat first.

THE SIMULATION OF THE MAIN SLIDE: cross-section of 200 x 128 mm, 100 mm deep, squares of 2 mm, walls of 4 mm (plastic 0.2 or aluminium 200 W/(m K)), air inside with an effective conductivity of 0.5 W/(m K) that stands for the slow movement of the air (air at rest has 0.026), outside h = 10 W/(m² K), at the finned wall 35.

WHY IT HAS 7.4 K/W: the simulation is a cross-section (heat leaves only through four of the six walls) and the still air inside has a low conductivity. A box of the same size in three dimensions is a little better. The order stays the same: the air inside is the problem, not the plastic.

Textbook for all of this: Bergman and others.`,
  );
  await fig(s, A + P + 'G18_network.png', 'Network: chip, air inside, wall inside, wall outside, air outside, connected by resistances 1.07, 0.13 and 0.71 kelvin per watt; radiation in parallel at the outside, the sun heats the outer wall', {});
  formula(s, eq('g18r'), null, 5.7, 4.05, 7.03, 1.35, { fs: 18 });
  D.txt(s, 'Values in kelvin per watt. L thickness, k conductivity, A area; h grows with the speed of the air.', { x: 5.7, y: 5.55, w: 7.03, h: 0.75, fontSize: 15.5, color: X.G });
  src(s, 'Method: ' + D.cite('bergman2016') + '. Values calculated for this box.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G18',
    'Text left',
    'Radiation, sun, fan and time',
    [
      '**Radiation:** a painted wall gives away as much heat as still air takes. Blank metal gives a tenth. So paint the heat sink.',
      '**Sun:** on this small box twice as much as the computer.',
      '**Fan:** the air may get 5 degrees warmer. That needs little air.',
      '**Time:** a metal box of 1.5 kg needs 34 minutes for 63% of the way. So test for an hour or more.',
    ],
    `NUMBERS
RADIATION: h_r = 4 eps sigma T³, sigma = 5.67e-8 W/(m² K⁴), T = 300 K. eps 0.9 (paint, any colour!): 5.5. eps 0.1 (blank aluminium): 0.6. In the infrared white and black paint are equal. In sunlight they are not. So white paint is the best choice outside: it reflects the sun and radiates the heat.

SUN: 0.0256 m² of lid, 1000 W/m², absorbs 80 percent: 20 W, twice as much as the computer in this small box.

FAN: P = density x c x volume per second x dT. 10 / (1.2 x 1005 x 5) = 1.66 l/s = 6 m³ per hour. A small 40 mm fan gives this only if the air has a free way in and out.

TIME CONSTANT: 1.5 kg x 900 J/(kg K) x 1.5 K/W = 2025 s = 34 min. After three time constants 95 percent of the end value are reached: about an hour and 40 minutes.

LINK: this is the same first-order behaviour as a motor or a capacitor (A2).`,
  );
  D.table(
    s,
    [
      ['Question', 'Formula', 'Our box'],
      ['Radiation, painted', 'h = 4 ε σ T³', '5.5 W/(m² K)'],
      ['Radiation, blank', 'ε = 0.1, not 0.9', '0.6 W/(m² K)'],
      ['Sun, 80% taken in', '0.8 × 1,000 W/m² × area', '20 W'],
      ['Air for 10 W', 'V = P / (ρ c ΔT)', '1.7 litres/s'],
      ['Time constant', 'τ = R C', '34 minutes'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.75, 2.35, 1.93], fs: 15.5, rowH: [0.48, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  note('White paint reflects the sun **and** radiates heat.', 5.7, 5.4, 7.03, 0.95, { fs: 18 });
  src(s, 'Formulas: ' + D.cite('bergman2016') + '. Values calculated for this box.', 5.7, 6.55, 7.03);

  // ──────────────── G19
  s = D.deep(
    'A5.G19',
    'Text left',
    'The pressure in a tight box',
    [
      'If a box is perfectly tight, the air cannot get out. Then the **pressure** follows the temperature, measured in kelvin.',
      'The box is closed at 60 °C and cools to 15 °C: the pressure falls by 14%, that is 137 hPa.',
      'On a lid of 200 cm² this is a force of **274 N**, as if 28 kg stood on it. It pulls water through the smallest gap in the seal.',
      'A vent with a membrane keeps both sides equal. Then the seal only has to stop drops, not pressure.',
    ],
    `GAS LAW
p / T is constant in a closed volume. 288.15 / 333.15 = 0.865. 1013 hPa x 0.865 = 876 hPa. Difference 137 hPa = 13,700 N/m². x 0.02 m² = 274 N. 274 / 9.81 = 28 kg.

If the box is closed at 15 °C and heated to 60, it is under pressure instead: 1171 hPa, 158 hPa more than outside.

A SUDDEN CHANGE is the worst case: a hot robot drives into a cold river or is washed with cold water. The pressure falls within a minute, and the water stands in front of the seal at this moment. This is why the towel test with a warm box is harder.

VENTS are made of a plastic film with pores smaller than a micrometre. Air passes slowly, drops do not, because the material repels water. The data sheet gives the air flow for a pressure difference. For ten litres that cool in ten minutes one needs about 0.14 litres per minute.

HEIGHT: a robot in an aeroplane or on a mountain has the same problem. 1,000 m of height mean about 110 hPa.`,
  );
  formula(s, eq('g19p'), null, 5.7, 1.35, 7.03, 1.5, { fs: 24 });
  big(s, 5.7, 3.05, 2.25, '876 hPa', 'inside, after cooling', X.S, 1.6);
  big(s, 8.09, 3.05, 2.25, '137 hPa', 'less than outside', X.T, 1.6);
  big(s, 10.48, 3.05, 2.25, '274 N', 'on a lid of 200 cm²', X.A, 1.6);
  note('Cooling in ten minutes: the vent must pass about **0.14 litres per minute**.', 5.7, 4.9, 7.03, 1.4, { fs: 18 });
  src(s, 'Own calculation with the gas law.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G19',
    'Text left',
    'When do drops form?',
    [
      'Air can hold only a certain amount of water, and cold air much less than warm air.',
      'Somebody closes the box on a summer day: 25 °C, 60% humidity. The air holds 13.8 grams of water per cubic metre.',
      'In the closed box this is the most that air can hold at 16.2 °C. Below that, drops form on the coldest surface.',
      'At 5 °C a box of 10 litres loses 70 milligrams, one or two drops. That is enough for fog on a camera window. A bag of drying agent takes it up.',
    ],
    `DEW POINT
Magnus formula with the coefficients of Alduchov and Eskridge: e_s = 6.1094 hPa x exp(17.625 T / (243.04 + T)), T in °C. Water per volume: e / (461.5 J/(kg K) x T in kelvin).
25 °C and 60 percent: 13.8 g/m³. In a closed box the water per cubic metre stays the same until drops form, at 16.2 °C.
THE DEW POINT of the weather report is meant for free air, where the pressure stays the same and the air shrinks. For 25 °C and 60 percent it is 16.7 °C, half a degree higher. 30 °C and 70 percent: 23.9 °C. 20 °C and 50 percent: 9.3 °C.
From 10 litres, cooled to 10, 5, 0 °C: 44, 70, 89 mg.

THE REAL PROBLEM IS THE REPETITION: a breathing box brings in new damp air every evening. In a hundred days some grams collect, if nothing leaves.

WHAT HELPS: close the box in a dry room. A bag of silica gel takes up about a tenth to a third of its weight; 10 g are enough for the first filling, not for a leaking box. A heater of 1 W at the camera window keeps the glass a little warmer than the air. A vent lets water vapour out when the sun shines.

THE COLDEST SURFACE is where the drops form. Choose it: a metal plate at the bottom, below the board.`,
  );
  lines(s, strs(J.dew.T), [['the most that air can hold', J.dew.sat, 's'], ['60% of it', J.dew.h60, 't'], ['closed box', J.dew.T.map((t, i) => (t <= 25 ? Math.min(13.8, J.dew.sat[i]) : null)), 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Water in the air, in grams per cubic metre', xt: 'Temperature in °C', xu: 10, xf: '0', x0: 0, x1: 40, lo: 0, hi: 55, unit: 10, fmt: '0',
    alt: 'Line chart: the largest amount of water in air rises from 5 grams per cubic metre at 0 degrees to 51 at 40 degrees. The closed box stays at 13.8 grams from 25 degrees down to 16.2 degrees, then it follows the curve down, because drops form',
  });
  formula(s, eq('g19e'), ['[[s|e]] largest vapour pressure', 'T in °C'], 5.7, 5.25, 7.03, 1.15, { fs: 19, split: 4.3, size: 15 });
  src(s, 'Formula: ' + D.cite('alduchov1996') + '.', 5.7, 6.55, 7.03);

  // ──────────────── G20
  s = D.deep(
    'A5.G20',
    'Text left',
    'What the six numbers of an origin mean',
    [
      'This item connects the robot file with the matrices of A2.7.',
      '**xyz** is the position of the child frame, measured on the parent. **rpy** are three turns: roll about x, pitch about y, yaw about z, all about the **fixed** axes of the parent, in this order.',
      'As matrices the first turn stands on the right. A point of the child becomes a point of the parent with one line.',
      'For a turning joint, one more turn follows: by the joint angle about the axis.',
    ],
    `THE CONVENTION
R = R_z(yaw) R_y(pitch) R_x(roll). Fixed axes in the order x, y, z are the same as moving axes in the order z, y, x. Both descriptions are found in books, and both are right.

A JOINT IN FULL: turning joint p_parent = t + R Rot(axis, q) p_child, sliding joint p_parent = t + R (p_child + q axis), fixed joint p_parent = t + R p_child. The axis is given in the frame of the joint, after R. A common mistake is to give it in the frame of the parent.

ORIGIN APPEARS FOUR TIMES in a file: in the joint, in the visual shape, in the collision shape and in the inertial block. The last three are measured from the frame of the link, and that is the frame of the joint which carries it. The inertial origin is the centre of mass; its rpy turns the axes of the inertia matrix.

NEAR A PITCH OF 90 DEGREES roll and yaw turn about the same line (gimbal lock, A2.7). The file is still right, but a program that writes rpy may print strange pairs of numbers.

Featherstone shows how a program walks through such a tree and calculates the movement.`,
  );
  formula(s, eq('g20r'), null, 5.7, 1.35, 7.03, 1.15, { fs: 22 });
  formula(s, eq('g20p'), null, 5.7, 2.65, 7.03, 1.0, { fs: 22 });
  D.code(
    s,
    '<joint name="camera_mount" type="fixed">\n  <parent link="body"/>\n  <child  link="camera"/>\n  <origin xyz="0.30 0 0.50"\n          rpy="0 0.3491 1.5708"/>\n</joint>',
    5.7, 3.8, 7.03, 2.6, 16,
  );
  src(s, 'Trees of links in programs: ' + D.cite('featherstone2008') + '.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G20',
    'Text left',
    'The order of the turns matters',
    [
      'The camera of the last slide is pitched down by 20° and looks to the left (yaw 90°).',
      'A point 1 metre in front of it is then to the left of the robot and **lower** than the camera. That is right.',
      'With the opposite order the same numbers give z = 0.50: the camera looks to the left, but not down.',
      'So test each sensor with some known points before you trust it.',
    ],
    `EXAMPLE
roll 0, pitch 20° = 0.3491 rad, yaw 90° = 1.5708 rad.
R_z R_y R_x (1, 0, 0) = R_z (cos 20°, 0, -sin 20°) = (0, 0.940, -0.342). Plus (0.30, 0, 0.50): (0.30, 0.94, 0.158).
Opposite order R_x R_y R_z (1, 0, 0): yaw first gives (0, 1, 0), pitch about y leaves it unchanged: (0.30, 1.00, 0.50).

DEGREES INSTEAD OF RADIANS: rpy = "0 20 90" would be read as 20 rad = 65.9 degrees and 90 rad = 116.6 degrees (after full turns are removed). Again no error message.

CAMERA FRAMES: many programs use a second frame for the picture: z forward, x to the right, y down. Between the body of the camera (x forward) and this optical frame lies rpy = "-1.5708 0 -1.5708". In ROS such a link is often called "..._optical_frame".

THE TEST: put three balls at measured places, not in one line, and let the program say where they are. One ball is not enough: a ball straight ahead does not move in the picture when the roll angle is wrong.`,
  );
  D.table(
    s,
    [
      ['Point 1 m in front of the camera', 'x', 'y', 'z'],
      ['Right: yaw · pitch · roll', '0.30', '0.94', '[[k|0.16]]'],
      ['Opposite order', '0.30', '1.00', '[[a|0.50]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.85, 1.0, 1.0, 1.18], fs: 17, rowH: [0.55, 0.7, 0.7] },
  );
  cards([['Unit', '20 and 90 in degrees are read as 66° and 117°', X.A], ['Order', 'Some programs use other orders', X.T], ['Sign', 'Positive pitch looks down, because y points left', X.S]], 5.7, 3.55, 7.03, 1.95, { f1: 18, f2: 14.5 });
  note('Three balls at measured places, not in one line, find all three.', 5.7, 5.7, 7.03, 0.7, { fs: 18 });
  src(s, 'Own calculation.', 5.7, 6.55, 7.03);

  // ──────────────── G21
  s = D.deep(
    'A5.G21',
    'Text left',
    'A program that checks the tree',
    [
      'The reader of a simulator finds typing mistakes. This item adds two small tests of our own in Python.',
      'The first one asks: is it a tree? Every name must exist, no link may have two parents, and there must be exactly one root.',
      'Is that enough? No. A loop **beside** the root passes these three tests. So the program walks up from every link and remembers where it has been.',
      'We tried it on good files and on files with a loop, two parents, two roots or a wrong name. It found each of them.',
    ],
    `THE TREE TEST
The whole program is source/A5/A5_part2_check_robot_file.py. It has some lines more: it also finds two links with the same name, a joint without parent or child, and values that are missing or are not numbers: mass, all six values of the inertia, and effort and velocity of a limit. Start it with --test to see it on planted mistakes, or with the name of your own file.

THE LOOP BESIDE THE ROOT: links a, b, c; joints b to c and c to b. Only a has no parent, so there is exactly one root. No link has two parents. The number of joints is one less than the number of links. All simple tests pass, and it is still not a tree. A check that passes for a wrong input is no check. So always try it on a wrong file.

TRIED ON: a right tree, a loop beside the root, all links in a loop, a link with two parents, two roots, an empty file, a wrong name.

The program needs a URDF file. If you work with xacro, create the URDF first.`,
  );
  D.code(
    s,
    'links = [l.get("name") for l in robot.findall("link")]\nparent = {}\nfor j in robot.findall("joint"):\n    p, c = (j.find(t).get("link")\n            for t in ("parent", "child"))\n    for name in (p, c):\n        if name not in links:\n            print("unknown link:", name)\n    if c in parent:\n        print("two parents:", c)\n    parent[c] = p\nif sum(n not in parent for n in links) != 1:\n    print("there must be exactly one root")\nfor name in links:          # walk up to the root\n    seen = set()\n    while name in parent and name not in seen:\n        seen.add(name)\n        name = parent[name]\n    if name in seen:\n        print("loop at:", name)\n        break',
    5.7, 1.35, 7.03, 5.1, 14,
  );
  src(s, 'Complete program: source/A5/A5_part2_check_robot_file.py.', 5.7, 6.55, 7.03);

  s = D.deep(
    'A5.G21',
    'Text left',
    'A program that checks the numbers',
    [
      'The second test turns every inertia into a box (C2.G6). A person sees at once whether “lid: 1.73 m” can be right.',
      'It also adds up the masses and asks about limits above a full turn.',
      'For the right column of the table a program must move the robot, or a person must look.',
      'The strongest test is to let a part swing. Our lid falls shut in 0.59 s. With “1 1 1” it needs 1.31.',
    ],
    `THE NUMBER TEST
The three eigenvalues a, b, c of the inertia matrix, from small to large, are the main values. They must be positive, and a + b must be at least c. The longest side of the box is sqrt(6 / m (b + c - a)). C2.G6 explains why. The factor 0.999 allows rounding, because for a flat plate a + b is exactly c. All six values must be in the file. If one is missing, the lines on the slide stop with an error of Python. The whole program says which one it is.

WHAT IS CERTAIN, WHAT IS A HINT: a wrong name, a loop and an impossible inertia are errors. The size of a box, the total mass and a limit above a full turn are only hints: a person decides.

RESULT ON THE ELEVEN PLANTED MISTAKES: the two programs find a wrong name, an impossible inertia, a limit in degrees, "1 1 1" and kg mm², and with a pair of scales the wrong mass. They do not find the drawing in millimetres, the wrong axis, the missing collision shapes and the wheel that sits too high.

THE SWING: the lid (2 kg, 0.6 m long, hinge at its edge) is opened to 80 degrees and let go, without friction. Right file 0.59 s, with an inertia of 1 kg m² 1.31 s. On a real robot take a video, and remember that friction also makes it slower.

IDENTIFICATION: the numbers can also be calculated from measured torques and movements. Traversaro and others show how to keep them physically possible while doing so.`,
  );
  D.code(
    s,
    'm = float(i.find("mass").get("value"))\nt = i.find("inertia")\nxx, yy, zz, xy, xz, yz = (float(t.get(k))\n    for k in "ixx iyy izz ixy ixz iyz".split())\na, b, c = np.linalg.eigvalsh(\n    [[xx, xy, xz], [xy, yy, yz], [xz, yz, zz]])\nif m <= 0 or a <= 0 or a + b < 0.999 * c:\n    print(name, "cannot exist")\nelse:\n    side = math.sqrt(6 / m * (b + c - a))\n    print(name, "box up to", round(side, 2), "m")',
    5.7, 1.35, 7.03, 2.95, 14,
  );
  D.table(
    s,
    [
      ['Finds', 'Does not find'],
      ['wrong names, loops, two roots', 'an axis in the wrong direction'],
      ['impossible inertia; “1 1 1” as a strange box', 'a missing collision shape'],
      ['limits in degrees, the total mass', 'a drawing in millimetres'],
    ],
    { x: 5.7, y: 4.5, w: 7.03, colW: [3.5, 3.53], fs: 15.5, rowH: [0.42, 0.48, 0.48, 0.48] },
  );
  src(s, D.cite('traversaro2016') + '. Fall of the lid: own simulation in MuJoCo, without friction.', 5.7, 6.55, 7.03);

  await D.save(path.join(__dirname, '../decks/A5_2_Ready_for_the_Real_World.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
