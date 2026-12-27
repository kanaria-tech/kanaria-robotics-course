// E8.2 "Which parts do I need?"
module.exports = async (H, L) => {
  const { D, X, A, G, md, W, opener } = H;
  let s;
  D.section('Which parts do I need?', 'E8.2');
  s = opener('E8.2', 'Which parts do I need?', ['We choose the parts in a fixed order. Each choice is a small calculation, and each one gets a reserve.'], 'About 55 minutes', `E8.2 (55 min)
In the picture the parts of Bookworm lie beside each other on a table.
Motors, batteries and sensors are explained in A4, A5.3 and A3. Here we choose.`);
  await D.fit(s, A + 'E8_topic2_opener.png', 7.3, 1.2, 5.4, 5.0, 'The parts of Bookworm on a table: two plates, two wheels, two motors, battery, computer, motor driver, converter, fuse, switch, ball for the back, two sensors');

  s = D.slide('Title only', 'Begin with the load, not with the shop', null, `THE ORDER (3 min)
Why not begin with the computer? Because the computer decides almost nothing about the motor, but the load decides the motor, the battery and the frame.
Then comes the loop at the bottom: the battery that you choose has a weight, too. So you go through the row a second time with better numbers. Two rounds are usually enough.
QUESTION: "Which part did you want to buy first?" Most groups say: the computer or the camera.`);
  const steps = [
    ['1', 'Load', 'two books, 1 kg', X.S],
    ['2', 'Weight', 'of everything', X.S],
    ['3', 'Wheel', 'steps, floor', X.A],
    ['4', 'Motor', 'torque and turns', X.A],
    ['5', 'Battery', 'voltage, current', X.P],
    ['6', 'Computer', 'and sensors', X.T],
    ['7', 'Frame', 'holds all this', X.G],
  ];
  steps.forEach(([n, h, t, col], i) => {
    const x = 0.6 + i * 1.75;
    D.card(s, x, 1.6, 1.6, 2.5);
    D.dot(s, x + 0.42, 1.78, 0.76, col, n, { fs: 24, color: col === X.P ? X.INK : W });
    D.txt(s, h, { x: x + 0.05, y: 2.66, w: 1.5, h: 0.42, fontSize: 19, bold: true, align: 'center' });
    D.txt(s, t, { x: x + 0.08, y: 3.1, w: 1.44, h: 0.8, fontSize: 15.5, align: 'center', color: X.G });
  });
  D.txt(s, 'Then go through the row **once more**: the battery and the frame have a weight, too.', { x: 0.6, y: 4.35, w: 12.1, h: 0.45, fontSize: 19 });
  L.key(s, 'Each part is chosen for the parts **before** it. So a mistake at the beginning is expensive, and a cheap scale is a good first tool.', 5.2, 1.0, 19);

  s = D.slide(
    'Text left',
    'How heavy will it be?',
    [
      'Write a list and guess each weight. Later put the real part on a kitchen scale and correct the list.',
      'Half of our robot is load. This is a good sign: the robot carries, and does not only move itself.',
      'Something is always missing on the list: cables, screws, a second plate. So calculate with **one quarter more**.',
    ],
    `THE WEIGHT LIST (3 min)
The numbers: books 1.00, plates, caster, driver, sensors, cables and screws 0.60, wheels 0.08, motors 0.20, battery 0.16, computer 0.02, tape sensor 0.01. Together 2.07 kg. The picture puts plates and wheels together: 0.68.
"One quarter more" is our own rule for a first guess. The random robots of the exercise are between 0 and 25% heavier than their list. E4.1 suggests 30% while everything is still an idea, and less when the parts have been weighed.
EXERCISE: each group writes the list for its own robot on sheet 2. A telephone weighs about 200 g, a full bottle of half a litre about 500 g.`,
  );
  await H.fig(s, A + 'E8_topic2_weight.png', 'Bar with the weights: two books 1.00 kg; plates, wheels, cables 0.68; motors 0.20; battery 0.16; computer and sensors 0.03; together 2.07 kg', {
    cap: 'Bookworm, calculated from the weights of example parts',
    key: 'The list now, the scale later. The difference is the first lesson about your own robot.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'What one wheel has to do on the ramp',
    [
      'The ramp is the hardest moment. The robot must lift its own weight a little with every centimetre.',
      'Together both wheels push with **2.17 N**: 1.77 N against the slope and 0.40 N because rolling costs something. That is 1.085 N for each wheel.',
      'The motor turns the wheel. The larger the wheel, the more **torque** it needs: force times radius.',
    ],
    `FORCE TIMES RADIUS (4 min)
Weight: 2.07 kg × 9.81 = 20.3 N. The ramp is 10 cm high and 115 cm long, so 10/115 = 8.7% of the weight pulls backwards: 1.77 N. Rolling costs about 2% of the weight: 0.40 N (0.406). Together 2.17 N, for each wheel 1.085 N.
Torque: 1.085 N × 0.04 m = 0.0434 N m. Data sheets often use mNm (thousandths of a newton metre) or kg cm. 43.4 mNm = 0.44 kg cm.
The ramp has an angle of 5°, a little steeper than the limit for wheelchairs in A5.1.
Torque is explained in A4.1. The whole calculation with symbols is in E8.G1.
QUESTION: "What happens to the torque if we take wheels of 120 mm in place of 80 mm?" It grows by one half.`,
  );
  await H.fig(s, A + 'E8_topic2_ramp.png', 'Bookworm on a ramp, seen from the side. Weight 20.3 N downwards, force of 1.085 N for each wheel along the ramp, wheel radius 4 cm', {});
  H.formula(s, 'E8_eq_wheel', '**M** torque, **F** force of one wheel, **r** radius.\n1.085 N × 0.04 m = 0.043 N m = **43 mNm**', 5.7, 5.3, 7.03, 1.2, { fs: 26, split: 2.3, size: 17 });
  D.deeper(s, 'E8.G1', 'Motor with reserves');

  s = D.slide(
    'Text left',
    'How fast must the wheel turn?',
    [
      'The sentence says: 6 m in at most 30 s. That is at least **0.20 m/s**.',
      'But the robot starts softly and brakes softly, and some robots are slower than on paper. So we choose **0.35 m/s**.',
      'With each turn a wheel of 80 mm rolls 25 cm. For 35 cm in one second it needs 1.4 turns. In one minute: **84 turns** (rpm).',
    ],
    `FROM THE SENTENCE TO THE TURNS (3 min)
Do it on the board, one arrow after the other. This is the second number for the motor. The first one was the torque.
6 m / 30 s = 0.20 m/s. This would be right only for a robot that has its full speed from the first moment to the last.
We choose 0.35 m/s: the way then takes about 17 s, and on paper the robot arrives after 18 s. The rest is reserve. It is a choice, not a result.
One turn: 3.14 × 8 cm = 25.1 cm. 35 / 25.1 = 1.39 turns in a second, times 60 = 83.6 turns in a minute.
EXERCISE: "How many turns with a wheel of 65 mm?" 103 rpm. A small wheel needs less torque and more turns.
rpm means revolutions per minute.`,
  );
  await H.fig(s, A + 'E8_topic2_turns.png', 'A wheel of 8 cm rolls 25 cm with one turn. Below: 6 m in 30 s is 0.20 m/s, we choose 0.35 m/s, for the motor this is 84 rpm', {
    key: 'A small wheel must turn faster, a large wheel needs more torque.',
  });

  s = D.slide('Title only', 'Five numbers in the data sheet of a motor', null, `READING THE SHEET (4 min)
The motor is an example, but its numbers lie close to a real data sheet: 126 turns per minute, 1 A and 4.2 kg cm at stall.
Stall means: the shaft is held and cannot turn. This is the largest torque, and at the same time the motor only makes heat.
The stall current is NOT the largest current that can flow. It is the value at 12 V. A full pack has 12.6 V: 1.05 A. And when the program brakes hard, it drives the motor against its own movement: in experiment 4 one middle motor took 1.5 A for a moment.
A maker of such motors recommends at most a quarter of the stall current as a general rule. The sheet of a motor can also name a largest torque for long work: then this number counts.
The last line is a kind reminder: many cheap motors have no counter. Then the program does not know how far the wheel has turned.
EXERCISE: find a motor on the internet and fill in the five numbers. Which one is missing? Often it is the current.`);
  L.table(
    s,
    [
      ['In the sheet', 'Our motor', 'What it says', 'Take care'],
      ['Voltage', '12 V', 'All other numbers are for this voltage', 'Our battery has 11.1 V: a little less of everything'],
      ['Turns without load', '126 rpm', 'The fastest turning, with nothing to do', 'Under load it is slower'],
      ['Stall torque', '410 mNm', 'The shaft is held', 'Only for a moment. It gets hot'],
      ['Stall current', '1.0 A', 'The current when the shaft is held', 'Larger with a full battery or hard braking'],
      ['Counter (encoder)', 'yes', 'Tells the program how far it turned', 'Many cheap motors have none'],
    ],
    [2.5, 1.6, 4.1, 3.93],
    { fs: 17, rowH: 0.7 },
  );
  L.key(s, 'Needed: **43 mNm** and **84 turns per minute** (rpm). This motor has reserve in both.', 5.75, 0.75);
  H.src(s, 'Example motor of our shop, close to ' + H.cites('openimpulse_jga25') + '. Advice about the stall current: ' + H.cites('pololu_25d'));

  s = D.slide('Text top', 'Three motors, one job', ['Bookworm with 80 mm wheels needs **43 mNm** at each wheel and **84 rpm** for 0.35 m/s. The battery allows **5 A**. Which motor do you buy?'], `PREDICT FIRST (2 min)
Give one minute. Then a show of hands: slow, middle, fast.
Many people take the slow one, because it is the strongest. Others take the fast one, because it is strong AND fast, and only 6 euros more.
Ask for a reason, not only for a name.
All three have the same size and almost the same weight. The difference is inside: gears, and in the fast one a stronger winding.`);
  L.table(
    s,
    [
      ['Motor, 12 V', 'Turns without load', 'Torque when held', 'Current when held'],
      ['**Slow**, 18 euros', '33 rpm', '1,270 mNm', '0.9 A'],
      ['**Middle**, 18 euros', '126 rpm', '410 mNm', '1.0 A'],
      ['**Fast**, 24 euros', '500 rpm', '730 mNm', '5.0 A'],
    ],
    [3.6, 2.9, 2.9, 2.73],
    { y: 2.55, fs: 20, rowH: 0.7 },
  );
  L.key(s, 'Make your choice, and write down **why**. The simulator gives the answer on the next slide.', 5.75, 0.8);
  H.src(s, L.EUR);

  s = D.slide('Title only', 'The middle one does the job', null, `THE ANSWER (3 min)
These are three runs in the simulator (experiment 4 of the exercise), with full power at the start.
Slow: 33 rpm with a wheel of 80 mm is 0.14 m/s. It climbs well and arrives after 50.5 s. Allowed are 30 s.
Middle: 18.5 s. The 3.1 A are the largest current of the battery during the whole run. They flow while the robot brakes: then the program drives the motors against their movement, and one motor takes 1.5 A, more than its stall current. At the start it is 1.8 A for both motors and the computer.
Fast: at the start both motors stand still, so both want almost their full current. Together 8.0 A, and 4.0 A in each motor: this is also more than our motor driver allows for a moment (3.5 A). With the tape this list costs 159 euros, more than we have. The protection board of the battery allows 5 A and switches off after a hundredth of a second.
With a soft start (the program takes one second to reach the speed) the fast motor also arrives. But if both wheels are held, the battery switches off again. If only ONE wheel is stuck, it does not: 4.3 A are below its limit of 5 A. The battery stays on, and this motor and its driver get hot. So the program must stop when a wheel does not turn. In our test with 60 random robots and without a soft start, it switched off 60 times.`);
  [
    ['Slow', 'arrives after 50.5 s', 'It is the strongest one, and too slow. Allowed are 30 s.', X.G],
    ['Middle', 'arrives after 18.5 s', 'Enough torque, enough turns. At most 3.1 A from the battery, and 1.5 A in one motor.', X.OK],
    ['Fast', 'the battery switches off', 'At the start both motors want 8.0 A together. The battery allows 5 A. The robot moves less than 1 cm.', X.A],
  ].forEach(([h, big, t, col], i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 1.45, 3.91, 3.55);
    D.txt(s, h, { x: x + 0.3, y: 1.6, w: 3.3, h: 0.45, fontSize: 20, bold: true, color: X.G });
    D.txt(s, big, { x: x + 0.3, y: 2.1, w: 3.4, h: 1.1, fontSize: 27, bold: true, color: col, valign: 'middle' });
    D.txt(s, t, { x: x + 0.3, y: 3.3, w: 3.35, h: 1.6, fontSize: 18 });
  });
  L.key(s, 'A motor must pass **three questions**: enough torque? enough turns? not too much current for the battery **and** for the driver of each motor?', 5.25, 1.05, 20);
  H.src(s, 'Own simulation, experiment 4 of the exercise: full power at the start');

  s = D.slide(
    'Text left',
    'A battery is more than its label',
    [
      '“6 V” is the voltage of four small cells **without work**. As soon as a current flows, some of the voltage is lost inside the battery, in its plugs and in the switch.',
      'We write all these losses as one number, the **internal resistance** R.',
      'A computer that gets too little voltage switches off and starts again.',
    ],
    `VOLTAGE UNDER LOAD (4 min)
Read the lower line slowly: at 1 A the four cells have only 4.9 V left, at 1.4 A only 4.46 V. Our example computer needs 4.5 V.
The pack of 7.4 V loses only 0.15 V for each ampere.
Where 1.10 ohm comes from: one fresh alkaline cell has 0.15 to 0.30 ohm. Four of them have 0.6 to 1.2 ohm, and holder, plugs and switch add something. A cold or half empty cell has more.
E4.2 shows the same dip for a robot of 24 V, A5.3 explains the battery.
QUESTION: "Why does a robot often fail exactly when it starts to drive?" Because the motors take the most current when they stand still.`,
  );
  await H.fig(s, A + 'E8_topic2_battery.png', 'Chart: battery voltage over current. The pack of 7.4 V stays above 6.6 V up to 5 A. The four small cells fall below 4.5 V at 1.4 A, and there the computer starts again', {});
  H.formula(s, 'E8_eq_cell', '**U** voltage under load, **U₀** at rest, **I** current.\nFour cells at 1.4 A: 6.0 − 1.10 × 1.4 = 4.46 V', 5.7, 5.45, 7.03, 1.0, { fs: 24, split: 2.6, size: 16 });
  H.src(s, 'Example values. Resistance of a fresh cell: ' + H.cites('energizer_e91'), 5.7, 6.55, 7.03);
  D.deeper(s, 'E8.G2', 'Battery and voltage dip');

  s = D.slide(
    'Text left',
    'The cheapest list meets the ramp',
    [
      'Our cheapest list costs **90 euros**: plastic motors, four small cells. On paper its motors are strong enough for the ramp.',
      'On the flat floor it drives. At the ramp the motors take more current, the voltage falls below 4.5 V, and the computer starts again. And again.',
      'It looks like a mistake in the program. It is the **battery**.',
    ],
    `THE ROBOT THAT STARTS AGAIN (3 min)
Let the animation run twice. The first time look at the robot, the second time at the curve.
Each time the voltage touches the red line, the computer forgets everything and starts again after one second. The motors rest, the voltage recovers, the robot tries again. We stopped the simulation after eight restarts.
On paper: torque 69% of what is there, voltage dip 148% of what is allowed. The budgets of the exercise show this before you buy.
QUESTION: "Which part would you change?" The battery, not the motors: the same motors with a pack of 7.4 V climb the ramp. This list costs 110 euros.`,
  );
  await H.fig(s, G + 'E8_topic2_restart.gif', 'The robot reaches the ramp and stops. Below it the battery voltage falls to 4.5 V, jumps back to 6 V and falls again', {
    src: 'Own simulation, experiment 2 of the exercise',
  });

  s = D.slide('Title only', 'On paper, and with unequal parts', null, `SIXTY ROBOTS OF EACH LIST (4 min)
One point is one robot. All robots in a row have the same list of parts, but their parts differ a little: up to 25% heavier, a battery between 20 and 100% full, motors of 85 to 105% strength, wheels that differ by some tenths of a per cent. These differences are our own assumptions, written in parts.py.
On paper every list in this picture does its job. With unequal parts the first one fails 59 times.
Look at line 3 and line 5: much better motors, a better battery and larger wheels for 29 euros more do not help at all. The robots drive to the side, because their wheels are not equal. A tape on the floor for 8 euros helps all of them.
QUESTION: "Which list would you buy?" The list for 118 euros did everything in our simulation. We still choose the one for 147 euros. Plastic gears and plastic shafts under 2 kg wear out, and the simulator knows nothing about wear: this is a judgement, not a result. And the plastic motors need more current: up to 1.5 A for about two seconds on the ramp, and 2.1 A when a wheel is held. Our driver allows 1.3 A for a long time.
Robots 1 to 10 of each list were driven again with the last version of the program, with the same result. The others are from the version before.`);
  const y1 = await L.wide(s, A + 'E8_topic2_sixty.png', 'Six rows of 60 points. Cheapest list, only 2 m: 1 of 60 arrives. Pack of 7.4 V, only 2 m: 60. The same for the whole task: 25. With a tape: 60. Metal motors and pack of 11.1 V: 25. With a tape: 60', 1.3, 11.6);
  L.key(s, 'Robots from the same list are not equal. The tape for 8 euros helped more than better motors, battery and wheels for 29.', y1 + 0.08, 0.62, 16.5);
  H.src(s, 'Own simulation, 60 random robots for each list. Prices are examples.');

  s = D.slide(
    'Text left',
    'How much reserve is enough?',
    [
      'Each point is a list of parts. To the right, the motor has less and less reserve on paper.',
      'If the ramp needs up to **half** of the torque, all our random robots are strong enough. At 80% only about one in four is.',
      'But a motor cannot give its full torque **and** its full turns at the same time. So add **two shares**, at the voltage of **your** battery:',
      '**needed torque / torque when held**\n**+ needed turns / turns without load**\n**= at most 85%**',
    ],
    `A RULE FOR THE RESERVE (3 min)
600 random robots for each point, with the same spread as before. The calculation asks only one question: are the motors strong enough to start on the ramp? At 60% still 98.5% are, at 66% about 80%.
Why two shares: without load a motor turns fastest and gives no torque. When it is held it gives most torque and does not turn. In between it gives a part of both. 100% would be exactly on this line (E8.G1), and nothing would be left for a heavy robot or a weak battery.
Bookworm: the sheet is for 12 V, our battery has 11.1 V, so all values are 7.5% smaller. 43 of 379 mNm is 11%, 84 of 117 rpm is 72%. Together 83%.
The 85% is from experiment 9 of the exercise: this rule judges 43 of 48 lists correctly. "Twice the torque" alone: 22 of 48.
One maker is stricter and recommends at most a quarter of the stall current as a general rule.
A4.4 explains the three words needed, available, reserve.`,
  );
  await H.fig(s, A + 'E8_topic2_reserve.png', 'Chart: share of robots that are strong enough for the ramp, over the share of the torque that is needed on paper. Up to 50% all robots; at 80% about a quarter; at 100% almost none', {
    key: 'Bookworm: 43 of 379 mNm is 11%, 84 of 117 rpm is 72%. Together **83%**.',
    src: 'Own calculation, 600 random robots for each point',
  });
  D.deeper(s, 'E8.G1', 'Motor with reserves');

  s = D.slide('Title only', 'Which computer?', null, `THE COMPUTER (3 min)
A4 and D4.1 explain the difference. For the first robot there is a simple test: does it need a camera, a map or a network? If not, a microcontroller is enough.
The times until it works again (1 s and 20 s) are the values of our exercise. Measure your own.
350 mA and 800 mA are the values of the maker for the bare board of a Zero 2 W and of a Raspberry Pi 5.
Many robots use both: the microcontroller counts the wheels and drives the motors, the Linux computer plans. This is a good step for version 3.
A trap: people switch a Linux computer off by pulling the plug. Its memory card can be damaged. A microcontroller does not mind.`);
  [
    ['Microcontroller board', X.T, ['One program, and nothing else', 'Works about one second after switching on', 'Counts wheels and drives motors without gaps', 'Needs little current', 'From 5 dollars'], 'Enough for versions 1 and 2'],
    ['Small Linux computer', X.S, ['Many programs, camera, network, ROS 2', 'Needs many seconds until it works', 'May be busy when a wheel needs it', '350 to 800 mA only for the board', '15 to 78 dollars'], 'When the robot needs a camera or a map'],
  ].forEach(([h, col, list, end], i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.4, 5.95, 4.05);
    D.txt(s, h, { x: x + 0.3, y: 1.5, w: 5.3, h: 0.5, fontSize: 22, bold: true, color: col });
    D.txt(s, list.map((q) => '- ' + q), { x: x + 0.3, y: 2.05, w: 5.4, h: 2.6, fontSize: 18, paraSpaceAfter: 5 });
    D.txt(s, end, { x: x + 0.3, y: 4.78, w: 5.4, h: 0.5, fontSize: 18, bold: true });
  });
  L.key(s, 'Many robots use **both**: the small one drives the wheels, the large one plans (C1.1, D4.1).', 5.65, 0.75);
  H.src(s, 'Prices and currents, December 2026: ' + H.cites('pico2_page', 'rpi_zero2w', 'rpi_power', 'notebookcheck_pi2026'));

  s = D.slide('Title only', 'Do the signal voltages fit?', null, `A FAULT THAT DESTROYS PARTS (3 min)
The most usual way to break a new computer board: a sensor for 5 V answers into an input that allows only 3.3 V.
Two resistors help. They share the 5 V like two people share a way: one third is lost at the first resistor, two thirds arrive.
5 × 2 / (1 + 2) = 3.33 V.
Only for signals. A motor or a sensor is never supplied through such resistors.
Better: a sensor that works with 3.3 V from the beginning. Then the question does not come up.
Look at the wheel counters, too: some need 3.5 V or 5 V as their supply, and then their signals have the same voltage. They need two resistors as well.
This is also the reason for the interface sheet of E4.2: for each plug write the voltage on both sides.`);
  await L.wide(s, A + 'E8_topic2_volts.png', 'Left, wrong: a sensor that answers with 5 V is connected to a computer that allows 3.3 V. Right: a resistor of 1 kΩ in the wire and a resistor of 2 kΩ to the minus side make 3.3 V out of 5 V', 1.35, 12.13);
  L.key(s, 'Before you connect two parts, write down **both** voltages. If they differ, stop and ask.', 5.35, 0.8);
  H.src(s, 'Examples: sensor for 5 V ' + H.cites('sparkfun_hcsr04') + '; computer with signals of 3.3 V ' + H.cites('pico2w_datasheet'));

  s = D.slide('Title only', 'How does it find its way?', null, `COUNTING OR SEEING (3 min)
Above: the robot only counts the turns of its wheels. B1.2 calls this odometry. Each robot believes that it drives straight. Its wheels are not equal, so it slowly turns.
Below: the same robots, but a small sensor strip sees a dark tape on the floor.
25 of 60 arrive above, 60 of 60 below.
The small waves behind the ramp: there one motor has no more reserve and cannot steer well for a moment.
QUESTION: "When is counting enough?" For short ways: 60 of 60 robots arrived after 2 m. And for people who calibrate their wheels, see E8.4.
A small remark about costs: a tape on the floor is allowed in few libraries. Ask first, and use a tape that comes off without marks.`);
  const y2 = await L.wide(s, A + 'E8_topic2_tracks.png', 'Two pictures of the corridor from above with the ways of 60 robots. Counting its wheels: the ways spread like a fan, 25 of 60 arrive. Following a tape: almost one line, 60 of 60 arrive', 1.25, 11.4);
  L.key(s, 'A small error grows with every metre. A sensor that **looks at the world** takes it back again.', y2 + 0.1, 0.62);
  H.src(s, 'Own simulation, plastic motors and pack of 7.4 V, 60 random robots');

  s = D.slide('Title only', 'Buy, print or cut?', null, `THE FRAME AND THE HOLDERS (3 min)
A5.2 explains the ways to make a part. Here is the choice for a first robot.
The two plates: wood or plastic of 3 to 4 mm, cut with a saw or by a laser in a workshop for everybody. A cardboard model before that costs nothing and shows whether the hands reach the switch.
Print only what you cannot buy: the holder of the motor, the holder of the sensor.
Printed parts from PLA become soft at about 60 °C. So no PLA in a car in summer, and no PLA directly at a hot motor.
A printed gear is a nice project and a bad start.`);
  L.table(
    s,
    [
      ['Part', 'Our choice', 'Why'],
      ['Motor, wheel, battery, plugs', '**Buy**', 'Cheaper and better than anything we can make'],
      ['Two plates of the frame', '**Cut** from wood or plastic, 3 to 4 mm', 'Ready in one hour, easy to change'],
      ['Holder of motor or sensor', '**Print**, or a bought angle', 'Has exactly your size'],
      ['Gears, round shafts', '**Buy**', 'Must be exact and hard'],
      ['First model of everything', '**Cardboard**', 'Costs nothing, shows what does not fit'],
    ],
    [4.0, 4.3, 3.83],
    { fs: 18, rowH: 0.68 },
  );
  L.key(s, 'Build a **cardboard model** first. Can you reach the switch? Can you take the battery out?', 5.7, 0.8);
  D.deeper(s, 'E8.G6', 'Printed parts that fit');

  s = D.slide('Title only', 'The shopping list of Bookworm', null, `THE LIST (2 min)
147 euros together: 36 + 8 + 35 + 16 + 16 + 36 = 147. The board and the tape sensor cost 8 euros each, the two drivers 8 euros each.
The third column is the important one. A list with "motor, 12 V" helps nobody. A list with "12 V, 126 rpm, with counter" lets another person buy a different motor that also works.
All prices are examples of our own shop in the exercise. The next slide shows real prices that we found.
Not on the list: tools, soldering iron, multimeter, postage. Many schools and libraries have a workshop with tools for everybody.
The list with plastic motors and a pack of 7.4 V costs 118 euros with the tape sensor.
THE DRIVER is chosen for ONE motor. A middle motor that is held takes 1.05 A with a full battery (12.6 V), perhaps for many seconds. When it brakes hard, 1.5 A for a moment. So 1.3 A for a long time and 3.5 A for a moment are enough. A small driver with 1.0 A for each motor is not.
THE BATTERY: 3 A for a long time, and its board switches off at 5 A. Both wheels held and the computer: about 2.1 A.
THE FUSE AND THE WIRES: give these numbers to the person who knows it (1.05 A, 2.1 A, 3 A, 5 A) and choose them together. We give no table.
We advised to keep one fifth in reserve: 147 + 29 = 176 euros. So ask for 180.`);
  L.table(
    s,
    [
      ['Part', 'The number that counts', 'Euros'],
      ['2 gear motors with counters', '12 V, 126 rpm without load, 0.41 N m when held', '36'],
      ['2 wheels', '80 mm, a hub that fits the shaft of the motor', '8'],
      ['Battery pack with charger', '11.1 V, 2.6 Ah, 3 A for a long time, protection board', '35'],
      ['2 motor drivers, one for each motor', '1.3 A for a long time, 3.5 A for a moment, signals of 3.3 V', '16'],
      ['Microcontroller board, tape sensor', 'both work with signals of 3.3 V', '16'],
      ['Distance sensor, converter, switch, fuse, plates, ball, cables, screws', 'fuse and wires: chosen with a person who knows', '36'],
    ],
    [4.6, 6.33, 1.2],
    { fs: 17, rowH: 0.62 },
  );
  L.key(s, 'Together **147 euros**. Write the number that counts, not only the name. Then another shop is possible, too.', 6.0, 0.62, 17);
  H.src(s, L.EUR);

  s = D.slide('Title only', 'What such parts cost', null, `PRICES THAT WE FOUND (2 min)
These are pages of makers and shops that we opened on 27 December 2026. The price of 12.90 dollars stands in a sheet of 11 November 2026. Prices are in US dollars, without tax and postage. They will be different when you read this.
We name the source so that the numbers can be checked. This is no advice to buy there.
Look at the first line: the same kind of motor costs four times as much in another shop. The expensive one comes with a longer data sheet. Both can be the right choice.
The second line is important for our exercise. Its cheap motor is INVENTED: it allows 9 V and has a counter. The real motor of this line allows 3 to 6 V and has no counter. With a pack of 7.4 V (full: 8.4 V) it gets too much, except when the program limits the power.
The driver of line 4 is a small board with the chip DRV8876: 4.5 to 37 V, 1.3 A for a long time without cooling, 3.5 A for less than a second. It limits the current by itself, and it switches off when it gets too hot. You need one for each motor.
For ready battery packs with charger we did not find a price page that we could cite. Our 35 euros is an assumption.`);
  L.table(
    s,
    [
      ['Kind of part', 'US dollars', 'Source'],
      ['Gear motor, 12 V, metal, with counter', '12.90 to 53.95', H.cites('seeed_jga25', 'pololu_4885')],
      ['Gear motor, plastic, without counter', '2.95', H.cites('adafruit_3777')],
      ['Pair of wheels, 80 mm', '11.95', H.cites('pololu_3691')],
      ['Driver for **one** motor (we need two)', '8.15', H.cites('pololu_4036')],
      ['Microcontroller board', 'from 5', H.cites('pico2_page')],
      ['Distance sensor: sound, or light', '5.25, or 22.95', H.cites('sparkfun_hcsr04', 'pololu_3415')],
    ],
    [5.3, 2.4, 4.43],
    { fs: 17, rowH: 0.62 },
  );
  L.key(s, 'The cheap motor of our exercise is **invented**. The real one in line 2 allows only 6 V. Read the sheet first.', 5.75, 0.62, 17.5);
  H.src(s, 'Seen on 27 December 2026, without tax and postage. Prices change.');

  s = D.slide('Title only', 'Six checks before you order', null, `BEFORE YOU PRESS "BUY" (2 min)
Go through the list with one other person. The person who wrote the list does not see its mistakes.
Checks 1, 2 and the battery space are done by the exercise of today for its own shop. For real parts put your numbers into the file parts.py. The other checks are yours.
Check 2, for Bookworm: the held current of one motor is 1.0 A at 12 V, so 1.05 A with a full battery (12.6 V). The driver allows 1.3 A for a long time. Both motors and the computer: about 2.1 A. The battery allows 3 A for a long time.
Check 5: the shaft of the motor has a diameter and often a flat side. The wheel must fit exactly this shaft. This is the most usual wrong order.
Check 6: the second small parts travel in the same box. Ordered later, they cost two weeks.`);
  H.check(s, [
    '**Torque and turns:** both shares together at most 85%, at the voltage of your battery?',
    '**Current**, with a **full** battery: does the driver allow the held current of one motor, and the battery that of both?',
    '**Voltage:** written down for both sides of each plug?',
    '**Space:** does everything fit into the cardboard model, and can a hand reach the switch?',
    '**Wheel and shaft:** the same diameter, the same shape?',
    '**Spare parts:** a spare driver, a spare sensor, plugs, fuses, in the same box?',
  ]);
  L.key(s, 'Then ask one person who has not worked on the list: “What is missing?”', 5.55, 0.8);
};
