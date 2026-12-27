// Deck E4, part e: Go deeper, E4.G1 to E4.G10
module.exports = async (H, J, L) => {
  const { D, X, A, G, S, md, src, lines, big, HX } = H;
  const { bar, key, keyR, AMB } = L;
  let s;
  const c = (t, fill, color) => ({ t: String(t), fill, color, align: 'center' });
  // the sentence that says what the reader gets, over the whole width
  const gets = (s, t) => D.txt(s, '//' + t + '//', { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G });

  D.deepOpener(
    [
      ['E4.G1', 'Budgets in detail', 'Uncertain parts, two kinds of margin, growth, late rounds'],
      ['E4.G2', 'The electrical drawing and its protection', 'A drawing of the courier, cables, fuses, first measurements'],
      ['E4.G3', 'Voltage dips, ground and noise', 'Where false voltages come from, with numbers'],
      ['E4.G4', 'Faults that come and go', 'How many good runs are enough?'],
      ['E4.G5', 'Reliability numbers', 'Rates, chains, pairs, and an MTBF from own data'],
      ['E4.G6', 'When to replace a part', 'And why this does not help against bad luck'],
      ['E4.G7', 'FMEA with care', 'What the product hides, and a way without it'],
      ['E4.G8', 'Fault trees with numbers', 'Smallest sets of faults, importance, a program'],
      ['E4.G9', 'Software parts, data and updates', 'What a list holds, a folder with a fingerprint, A and B'],
      ['E4.G10', 'One way of testing for the whole course', 'From the promise to the report'],
    ],
    `GO DEEPER
From here on the slides are for readers who want details. They use formulas, and each item starts with one sentence that says what you get. In class, show at most one of them.`,
  );

  // ───────────────────────────── G1
  s = D.deep(
    'E4.G1',
    'Text left',
    'Errors in one direction add up, random ones partly cancel',
    [
      '//Here you get the calculation behind the margin of E4.1.//',
      'Each part has two kinds of error. The **shift**: on average parts are heavier than planned. The **spread**: some are lighter, some heavier.',
      'Shifts add up directly: 18.6 kg become 21.2 kg.',
      'Independent spreads add up like the sides of a right triangle: the root of the sum of squares. Together only **1.6 kg**. If all errors pointed the same way, it would be 3.3 kg.',
      'So the margin is needed mostly for the shift.',
    ],
    `MARGIN BY FORMULA
Model of E4.1: each part gets its own random factor with the median 1.08 and a spread of 16% (lognormal). Its mean is 1.08 x exp(0.16²/2) = 1.094. In addition two forgotten things of 0.45 kg on average.
MEAN: 18.6 x 1.094 + 0.9 = 21.2 kg.
SPREAD (standard deviation): root of the sum of (mass x 1.094 x 0.161)² + 2 x 0.45² = 1.57 kg. The chart shows laser (0.2 kg), camera (0.2 kg) and router (0.3 kg) as one bar: root of the sum of their three squares, 0.07 kg. Our simulation with 40,000 couriers gives the same two numbers: 21.2 and 1.57.
FULLY DEPENDENT ERRORS: 18.6 x 1.094 x 0.161 = 3.3 kg. This happens if one cause acts on all parts, for example a catalogue without screws, or one person who always rounds down.
The rule of the squares needs errors that are not correlated. If two errors a and b are, the square of the sum gets one more part: 2 x covariance(a, b). With full correlation the spreads add up directly. The assumptions are ours; use your own list of finished projects to find better ones.`,
  );
  bar(s, ['Frame', 'Battery', 'Wheels, bumpers', 'Cover', 'Motors, gears', 'Cables, plugs, screws', 'Laser, camera, router', 'Computer', 'Forgotten things'], [6.0, 3.8, 2.4, 2.2, 2.0, 1.2, Math.hypot(0.2, 0.2, 0.3), 0.3].map((v) => +(v * 1.0939 * 0.1610).toFixed(2)).concat([0.64]), 5.7, 1.35, 7.03, 4.0, {
    title: 'Spread of each part (kg)',
    colors: [HX.g, HX.p, HX.g, HX.g, HX.a, HX.i, HX.s, HX.t, HX.i],
    fmt: '0.00',
    max: 1.3,
  });
  big(s, 5.7, 5.45, 3.42, '1.6 kg', 'root of the sum of squares', X.OK, 1.1);
  big(s, 9.31, 5.45, 3.42, '3.3 kg', 'if one cause moves all parts', X.A, 1.1);
  src(s, 'Own calculation with our own assumptions, see the notes.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G1',
    'Title only',
    'Always say: 30% of what?',
    null,
    `TWO DEFINITIONS
MARGIN ON THE ESTIMATE: reserve divided by the estimate. An estimate of 18.6 kg with 30% on top gives 24.2 kg.
MARGIN OF THE LIMIT: reserve divided by the limit. The NASA Software Engineering Handbook uses this form for computer resources: (available - estimated use) / available. 30% margin means: use at most 70%. On the estimate this is 1/0.7 - 1 = 43% more.
THE COURIER: 18.6 of 30 kg. The reserve is 11.4 kg. This is 61% of the estimate and 38% of the limit. Both are right.
PRACTICE: write the reserve in kilograms, watts or milliseconds, and the percentage with its base.
The table of NASA Goddard for computing time: 50% at the start, 30% at launch.`,
  );
  D.table(
    s,
    [
      ['Way of counting', 'Formula', 'Courier: 18.6 of 30 kg', '“30%” means'],
      ['On top of the estimate', '(limit − estimate) ÷ estimate', '11.4 ÷ 18.6 = **61%**', 'Plan with 1.30 times the estimate'],
      ['Part of the limit', '(limit − estimate) ÷ limit', '11.4 ÷ 30 = **38%**', 'Use at most 70%. This is 1.43 times the estimate'],
    ],
    { x: 0.6, y: 1.5, w: 12.13, colW: [2.8, 3.5, 2.8, 3.03], fs: 18, rowH: [0.6, 1.15, 1.15] },
  );
  key(s, 'Same robot, same reserve, two percentages. Write down the reserve itself, **11.4 kg**, and say what your percentage refers to.', 4.9, 1.1, 20);
  src(s, 'The second form is used by ' + D.cite('nasa_margins') + ', Software Engineering Handbook.');

  s = D.deep(
    'E4.G1',
    'Text left',
    'How much does one more kilogram cost?',
    [
      'The total mass m stands on both sides of the equation: m₀ is load and electronics, a the share of frame and motors, b·T the share of the battery for T hours.',
      'So one kilogram more in m₀ makes the robot heavier by the **growth factor** 1 ÷ (1 − a − bT).',
      'For our walking robot it is 2.0 at 4 hours and 5.3 at 12 hours.',
      'Near the wall every small error of the estimate becomes a large one.',
    ],
    `GROWTH FACTOR
VALUES (example): a = 0.35, b = 4 W/kg / 104 Wh/kg = 0.0385 per hour.
T = 2, 4, 8, 12, 16 h: factor 1.7, 2.0, 2.9, 5.3, 28.9.
The rounds of the animation are a geometric series: 1 + q + q² + ... with q = a + bT. It has a finite sum for q < 1. The wall is q = 1: T = 0.65 / 0.0385 = 16.9 h.
ROLLING ROBOT of E4.1: a = 0.08, b = 0.00226. Factor at 8 h: 1.11.
USE: 100 grams of electronics cost 290 grams of robot at 8 hours. Aircraft engineers use such growth factors in the first design.
The model is linear. In reality a frame does not become heavier in proportion, and motors come in steps.`,
  );
  bar(s, ['2 h', '4 h', '8 h', '12 h', '16 h'], [1.74, 2.02, 2.92, 5.31, 28.89], 5.7, 1.35, 7.03, 3.9, { col: true, title: 'Growth factor of the walking robot', xt: 'Hours of walking with one charge', colors: [HX.k, HX.k, HX.p, HX.a, HX.a], fmt: '0.0', max: 32, gap: 45 });
  D.card(s, 5.7, 5.4, 7.03, 1.1);
  D.eq(s, 'E4_eq_spiral', 5.8, 5.4, { fs: 18, w: 6.8, h: 1.1 });
  src(s, 'Own calculation with example values.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G1',
    'Text left',
    'The average hides the late rounds',
    [
      'A computer has 50 milliseconds for one round. At a load of 80% the average round takes 40. This sounds fine.',
      'But 13 of 100 rounds take longer than 50. The **99th percentile** is the time that 99 of 100 rounds do not exceed. Here it is 67 milliseconds.',
      'So report three numbers: average, 99th percentile, and the share that is too late.',
      'Measure them on the robot, with all programs running and a warm computer.',
    ],
    `PERCENTILES
SIMULATION of E4.1: six tasks, durations with a lognormal spread of 0.42, cycle 50 ms, 400,000 rounds.
60% load: average 30.0 ms, median 29.1, 99th percentile 49.9, late 1.0%.
80% load: average 40.0 ms, median 38.8, 99th percentile 66.6, late 13%.
WHAT IS NOT IN THE MODEL: in a real system a late round pushes the next one, unless it is dropped. Then the load grows. Decide what happens with a late round: skip it, or stop the robot?
In A3 a constant delay was planned into the controller. A random one is harder: plan with the 99th percentile, and add a rule for the rest.
How to measure times in ROS 2: C1.`,
  );
  D.table(
    s,
    [
      ['Limit: 50 ms', 'Load 60%', 'Load 80%'],
      ['Average', '30 ms', '40 ms'],
      ['Half of the rounds are quicker than', '29 ms', '39 ms'],
      ['99 of 100 rounds are quicker than', '**50 ms**', '**67 ms**'],
      ['Too late', '1 of 100', '**13 of 100**'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [3.83, 1.6, 1.6], fs: 19, rowH: [0.6, 0.72, 0.72, 0.72, 0.72], align: ['left', 'right', 'right'] },
  );
  keyR(s, 'Plan with the **99th percentile**, and decide what a late round means.', 5.3, 1.0, 20);
  src(s, 'Own simulation, 400,000 rounds.', 5.7, 6.62, 7.03);

  // ───────────────────────────── G2
  s = D.deep(
    'E4.G2',
    'Title only',
    'The electrical drawing of the courier',
    null,
    `THE DRAWING
Here you get an overview drawing of the power side of a small robot, and the rules for its cables and fuses. It shows the idea and is no plan for building. For robots up to 24 V. A qualified person must check the drawing before anything is built.
READ IT FROM LEFT TO RIGHT. The order is the one of A5.G15: battery, main fuse F0, main switch, distribution. One branch for each group: motors, computer, sensors. Each branch has its own fuse, chosen for its cable.
STOP CONTACT: it opens only the motor branch. Computer and sensors stay on, so the robot knows what happens and can report it. When the contact is open, the motor board has no supply, so it cannot brake any more. How the wheels then stop must be planned: a brake that closes without current, or a contact that opens a fixed time after the braking has started. The planned time is written down and measured. This belongs to the safety design (E3).
CONVERTERS: they make a steady voltage for computer and sensors, also when the battery voltage dips. Three voltages: 19 V for the computer, 12 V for laser and router, and 5 V for the camera, which comes from the computer through the USB cable (interface sheet in E4.2).
RETURN WIRES: each branch has its own way back to one STAR POINT. Why: E4.G3.
SIGNALS: the encoder cables leave the motors on another way than the motor cables.
NOT IN THE DRAWING: brakes, charger plug, energy that comes back while braking (A4.G4), pre-charge for large capacitors (A5.G15).
A real drawing also has: name and cross-section of each cable, plug and pin numbers, fuse values, version and date.
F0 sits as close to the battery as possible: the piece of wire between battery and F0 has no protection of its own. Where a thinner wire begins, a smaller fuse protects it: F1, F2, F3.`,
  );
  gets(s, 'Here you get one drawing and its rules. A qualified person checks such a drawing before it is built.');
  D.img(s, A + 'E4_G2_drawing.png', 0.6, 1.7, 12.13, 4.875, 'Electrical drawing: battery, main fuse, main switch, three branches with a fuse each, stop contact before the motor board, converters to 19 and 12 volts, camera on the USB cable of the computer, return wires to one star point, signal cables');

  s = D.deep(
    'E4.G2',
    'Text left',
    'Four questions before you choose a cable',
    [
      '**1  Heat:** does it carry the largest normal current without getting too warm? The data sheet of the cable says so, for its bundle and its surroundings.',
      '**2  Voltage:** how much is lost on the way there **and back**?',
      '**3  Fault:** does it survive a short circuit until the fuse has opened?',
      '**4  Movement:** is it made for bending, and does it fit into the plug?',
      'The thickest answer wins. **A qualified person checks it.**',
    ],
    `CHOOSING A CABLE
Copper has a resistance of about 0.0175 ohm for 1 metre with 1 mm² at room temperature. When it is warm, the value is higher (about 0.4% for each °C).
There and back: 1 m of distance is 2 m of wire.
RESISTANCE of 1 m there and back: 0.5 mm² 70 milliohm, 0.75 mm² 47, 1.5 mm² 23, 2.5 mm² 14.
LOSS AT 10 A: 0.70 V, 0.47 V, 0.23 V, 0.14 V. Heat in the cable: 7.0 W, 4.7 W, 2.3 W, 1.4 W.
Plugs come on top. An old or loose contact can have more resistance than the whole cable.
The largest of the four cross-sections counts, and a person who has learned it checks your answer.
The chart answers only question 2. A cable can have a small voltage loss and still be too thin for question 1 or 3. We give no table of allowed currents here: they depend on insulation, bundle, temperature and rules of the country. Take them from the data sheet of your cable.`,
  );
  bar(s, ['0.5 mm²', '0.75 mm²', '1.5 mm²', '2.5 mm²'], [0.7, 0.47, 0.23, 0.14], 5.7, 1.35, 7.03, 3.7, { title: 'Question 2: voltage lost at 10 A, 1 m there and back (V)', colors: [HX.a, HX.p, HX.k, HX.k], fmt: '0.00', max: 0.85 });
  H.rows(
    s,
    [
      ['Not in the chart', 'Heat, short circuit, bending. Look into the data sheet of the cable', X.A],
      ['Do not forget', 'Plugs and switches have a resistance too', X.INK],
    ],
    5.7,
    5.2,
    7.03,
    0.58,
    0.1,
    2.2,
    { f1: 16.5, f2: 15.5 },
  );
  src(s, 'Own calculation, copper at room temperature: 0.0175 ohm for 1 m with 1 mm².', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G2',
    'Title only',
    'You bring the currents, a qualified person chooses the fuse',
    null,
    `WHAT YOU PREPARE, AND WHAT YOU DO NOT DECIDE (continues A5.G15, same rule as in E8)
A fuse protects the wire behind it. Its value depends on the wire and on the currents. A person who has learned this work chooses fuse and wire. WE GIVE NO FUSE VALUES, and the currents below are not fuse values.
1. LARGEST CURRENT THAT FLOWS FOR A LONG TIME, wire by wire along the drawing, at the LOWEST battery voltage (20 V), because a converter takes more current when the voltage is low. This is the courier with the small motors and the robot computer. All powers are measured at the battery, so the losses of the converters are inside.
Motor branch (F1): 28 N x 1.2 m/s / 0.5 = 67.2 W with the full push of the motors, and 4 W for the motor board and small things: 71.2 W / 20 V = 3.56 A.
Computer branch (F2): computer 25 W and the camera on its USB cable 2 W: 27 W / 20 V = 1.35 A.
Sensor branch (F3): laser scanner 3 W and router 3 W: 6 W / 20 V = 0.30 A.
Common wire (F0): the sum, 104.2 W / 20 V = 5.21 A.
If your data sheet gives the power BEHIND a converter, divide by the efficiency first: 25 W behind a converter with 85% are 29 W at the battery.
2. SHORT AND RARE CURRENTS: the start of the motors, and a blocked wheel. Both can be many times larger than the normal current. Record the starts of your own robot. Take the current of a blocked motor from its data sheet, and let the motor board limit it. Never block a wheel by hand. The model of E4.G3 gives peaks between 15 and 38 A, but it has no load and other assumptions: it does not replace your recording.
3. THE WIRE: type, cross-section, length, bundle and warmest place of the THINNEST wire behind the fuse. The fuse must open before this wire gets too hot.
4. THE BATTERY: highest voltage and short-circuit current. The fuse must be able to interrupt this current, and it must be made for direct current at this voltage. A5.G15 calculates about 490 A for a full 36 V pack.
A FUSE DOES NOT PROTECT PEOPLE, and it is no emergency stop.`,
  );
  D.table(
    s,
    [
      ['You bring', 'Where it comes from', 'Courier'],
      ['**1  Normal current** in each wire', 'Power ÷ **lowest** battery voltage, here 20 V', 'Motors 3.56 A, computer 1.35 A, sensors 0.30 A, together 5.21 A'],
      ['**2  Start and blocked motor**', 'Your own recording, data sheet', 'Many times larger'],
      ['**3  Thinnest wire** behind the fuse', 'Data sheet: type, cross-section', 'Not chosen yet'],
      ['**4  Battery**', 'Data sheet: highest voltage, short-circuit current', 'Not chosen yet'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.7, 4.6, 3.83], fs: 18, rowH: [0.55, 1.0, 0.7, 0.7, 0.7] },
  );
  key(s, 'A fuse protects the **wire behind it**. A **person who has learned it** chooses the fuse. These currents are no fuse values.', 5.3, 1.1, 19);
  src(s, 'Own calculation. Power at the battery: motors at full push 71.2 W, computer and camera 27 W, laser and router 6 W.');

  s = D.deep(
    'E4.G2',
    'Title only',
    'The first start: compare each value with the plan',
    null,
    `COMMISSIONING
This continues the five checks of E4.2 with numbers. Write the expected value BEFORE you measure.
RESISTANCE between plus and minus, battery and all other supplies out, fuses in, main switch on: the value depends on the devices. What counts: it is not close to zero, and it does not change when you move the cables.
RETURN WIRE: from the star point to each device: 1 m of 1.5 mm² has 12 milliohm. A normal hand-held meter cannot show such a small value. With the battery out, a laboratory supply with a current limit sends a known current through this one wire, and the meter shows the voltage along it.
CURRENT AT REST: robot computer 25 W and other electronics 12 W, together 37 W at 25 V: 1.5 A. (The robot of today with the small board: 20 W, 0.8 A.)
LOWEST VOLTAGE AT THE START: recorded with at least 1,000 values per second. The model says 23.8 V for the thick cable and the soft start.
WHEEL PULSES: the robot stands firmly on a stand, hands away. One wheel stands still while the other motors run: its counter must stay at zero. Then disconnect the motor power (battery out, plug of the motor branch pulled, electronics on again) and check with a slow command that nothing moves. Only now turn this wheel ten times by hand: the counter must show ten turns. The emergency stop is not enough: never touch a wheel while a motor could get power.
STOP, robot on the stand, hands away: how long does the wheel turn after the button was pressed? No wheel stops at once. Compare with the time in the safety design (E3). It must stay off until a person resets it.
Keep the sheet with the robot. After a repair, do it again and compare.`,
  );
  D.table(
    s,
    [
      ['Measure', 'Plan for the courier', 'What a difference means'],
      ['Ohms between plus and minus, battery out', 'Not close to zero, and steady', 'Short circuit, or a loose strand'],
      ['Current at rest', '37 W at 25 V: **1.5 A**', 'More: something is wrong or forgotten'],
      ['Lowest voltage at the start', '**23.8 V**', 'Lower: thin cable, bad plug, old battery'],
      ['Pulses of a wheel that stands, other motors on', '**0**', 'Noise in the encoder cable'],
      ['Time from the stop button to a standing wheel', 'From the safety design (E3)', 'Do not drive'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.9, 3.6, 3.63], fs: 17.5, rowH: [0.55, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'Write the plan **before** you measure, and repeat it after each repair. Robot on a stand, hands away. **Power disconnected and checked** before you touch it.', 5.8, 0.85, 18);

  // ───────────────────────────── G3
  s = D.deep(
    'E4.G3',
    'Text left',
    'How low does the voltage fall?',
    [
      '//Here you get the model behind the restart of E4.2.//',
      'A motor board switches the battery on and off quickly. **d** is the share of time in which it is on.',
      'The turning motors make a voltage e of their own. At the start e is 0, so the current is largest.',
      'The battery gives only d times the motor current. So with a **soft start** the current stays small.',
    ],
    `MODEL
Im: current of the motors. Rm: their resistance (four motors with 2.4 ohm side by side: 0.6 ohm). e: voltage that the turning motors produce. R: resistance on the way. I0: current of the electronics, 1.5 A. U0: 25 V.
The first equation is Ohm's law for the average values, the energy balance of the chopper gives battery current = d x Im. The inductance of the motors and the losses of the board are left out.
HOW e GROWS, without load: de/dt = (d x U - e) / 0.11 s, from e = 0 at the start. U depends on the current, so the program solves both equations together in small steps. The motor current is never negative here: this motor board does not brake.
AT THE START with d = 1 and e = 0: Im = (25 - 0.25 x 1.5) / (0.6 + 0.25) = 29.0 A. Battery current 30.5 A. U = 25 - 0.25 x 30.5 = 17.4 V.
RESULTS: thin at once 17.4 V (39 ms below 19 V); thin and soft 21.7 V; thick at once 22.0 V; thick and soft 23.8 V. Largest battery current: 30.5, 13.2, 38.1 and 14.8 A.
WITH LOAD the motors speed up more slowly, and the dip lasts longer.
A battery model with constant resistance is good for short times.
THIS MODEL IS ONLY FOR THE START. If a robot brakes electrically and its motor board can send the energy back, the voltage RISES (A4.G4), and the battery or something else must be able to take this energy. The model leaves this out.`,
  );
  D.table(
    s,
    [
      ['Lowest voltage at the plug', 'Full power at once', 'Within 0.3 s'],
      ['Thin cable, 0.25 ohm', c('**17.4 V**', X.A, X.W), c('21.7 V')],
      ['Thick cable, 0.08 ohm', c('22.0 V'), c('**23.8 V**', '1F7A45', X.W)],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [3.03, 2.1, 1.9], fs: 18, rowH: [0.62, 0.8, 0.8] },
  );
  D.card(s, 5.7, 3.95, 7.03, 2.45);
  D.eq(s, 'E4_eq_dip', 5.8, 4.0, { fs: 17, w: 6.8, h: 1.1 });
  D.txt(s, ['Im: motor current, Rm: motors (0.6 Ω), R: the way', 'U₀: battery (25 V), I₀: electronics (1.5 A)', 'The computer needs 19 V'], { x: 5.95, y: 5.15, w: 6.5, h: 1.15, fontSize: 16, align: 'center', paraSpaceAfter: 3 });
  src(s, 'Own model, four motors with 2.4 ohm each, without load. How e grows: see the notes.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G3',
    'Text left',
    'The return wire is not zero volts',
    [
      'We like to call minus “zero volts”. But the return wire has a resistance too.',
      'Motors and sensor share one return wire, 1 metre with 1.5 mm². The motors send 10 amperes through it. So its end is lifted by **0.12 volts**.',
      'A distance sensor that sends 1 volt for each metre is now wrong by **12 centimetres**, and only while the motors work.',
      'Give each group its own return to one common point, the **star point**.',
    ],
    `SHARED RETURN WIRE
CALCULATION: 0.0175 ohm mm²/m x 1 m / 1.5 mm² = 11.7 milliohm. 10 A x 11.7 milliohm = 0.117 V.
An analogue sensor gives its value as a voltage against its own minus. The computer measures against ITS minus. The difference between the two is the error.
HOW DO YOU SEE IT? The value of the sensor changes when the motors work, although nothing moves. Measure the voltage between the two minus points.
WHAT HELPS: own return wires to one star point; differential measurement (two wires); digital sensors. The last ones tolerate more, but not everything.
THE METAL FRAME: connect it to minus at one point, and do not use it as a return wire. For devices with mains voltage, protective earth has its own strict rules: a qualified person.
Many cables between two devices can form a ring. Then a current flows in the ring (ground loop). Ott (2009) treats all this in detail.`,
  );
  await H.fig(s, A + 'E4_G3_ground.png', 'Two circuits: with a shared return wire 10 amperes of the motors lift the minus of the sensor by 0.12 volts, with separate return wires it stays at zero', {
    src: 'Own calculation, 1 m of copper with 1.5 mm². More: ' + D.cite('ott2009') + '.',
    key: 'The error comes and goes **with the motors**.',
  });

  s = D.deep(
    'E4.G3',
    'Title only',
    'Noise has four ways into your signal',
    null,
    `FOUR WAYS
Ask for the way before you try a remedy: a shield does nothing against a shared wire.
SHARED WIRE: the last slide.
ELECTRIC FIELD: two wires side by side are a small capacitor. When the voltage of one jumps, a small current flows into the other. A shield that is connected to ground catches it. It matters most for signals from weak sources.
MAGNETIC FIELD: a loop catches changing magnetic fields. The next slide has numbers. A thin copper shield that is connected at one end does little against slow magnetic fields.
RADIO: long cables work as antennas, USB 3 disturbs 2.4 GHz (E4.2). Metal housings, filters, distance.
TEST which way it is. Make each change with the power disconnected and checked, fix the new part so that nobody has to hold it, step back, and only then let the motors run on the stand.
Fault goes away with a separate battery for the sensor: shared wire.
Fault becomes smaller with a grounded sheet of metal between the cables, covered with insulation and fixed: electric field.
Fault changes when you twist or move the cable: magnetic field.
Order of the design: source first (slower switching, short motor cables), then the way, then the receiver.`,
  );
  D.table(
    s,
    [
      ['Way', 'How it works', 'What helps', 'Quick test'],
      ['**Shared wire**', 'Current of one part changes the voltage of the other', 'Own return wires', 'Give the sensor its own battery'],
      ['**Electric field**', 'A voltage jumps, a small current flows into the neighbour', 'A shield connected to ground, distance', 'Fix a grounded, insulated metal sheet between them'],
      ['**Magnetic field**', 'A current changes, a loop catches a voltage', 'Twisted wires, small loops, distance', 'Twist the wires, or move them'],
      ['**Radio**', 'A cable works as an antenna', 'Metal housing, filter, distance', 'Move the antenna'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.1, 3.9, 3.2, 2.93], fs: 17, rowH: [0.55, 0.85, 0.85, 0.85, 0.7] },
  );
  key(s, 'Find the **way** first. Make each change with the **power disconnected**, then step back and let the motors run.', 5.65, 0.85, 19);
  src(s, 'After ' + D.cite('ott2009') + ', in our own words.');

  s = D.deep(
    'E4.G3',
    'Text left',
    'The area between two wires catches noise',
    [
      'A current that changes makes a changing magnetic field. In a loop of wire this creates a voltage u.',
      'M tells how strongly the two cables are coupled. It grows with the length L and with the gap w between your two wires. It falls with the distance d.',
      'Our example: half a metre side by side, 5 amperes switched in 100 billionths of a second.',
      '**Twisting** makes many small loops. Neighbours have opposite signs, so they cancel. Only a small rest stays.',
    ],
    `INDUCTION
FORMULA for a long straight wire beside a flat loop: M = mu0 L / (2 pi) x ln((d + w) / d), with mu0 = 4 pi x 10^-7 H/m.
NUMBERS: L = 0.5 m, w = 1 cm. d = 2 cm: M = 40.5 nH, u = 40.5e-9 x 5 / 100e-9 = 2.0 V. d = 10 cm: M = 9.5 nH, 0.48 V.
TWISTED: if one half-turn of 1 cm length is left over: 1/50 of the straight pair, 0.04 V. In a real cable the twist is not perfect.
The return wire of the motor cable is not in the model. If the two motor wires lie side by side or are twisted, their fields cancel partly, and the result is smaller. So twist the motor cable too.
The spike lasts only as long as the current changes. A filter that is slower than the spike but quicker than the signal removes it.
MOVING FARTHER AWAY helps much at first and less later: from 2 to 10 cm a quarter, from 10 to 20 cm a half.`,
  );
  await H.fig(s, A + 'E4_G3_loop.png', 'Two parallel wires 2 cm beside a motor cable catch 2.0 volts, at 10 cm 0.5 volts, twisted wires at 2 cm about 0.04 volts', {});
  D.card(s, 5.7, 5.72, 7.03, 0.82);
  D.eq(s, 'E4_eq_loop', 5.8, 5.72, { fs: 15, w: 6.8, h: 0.82 });
  src(s, 'Own calculation, straight wire beside a flat loop, see the notes.', 5.7, 6.62, 7.03);

  // ───────────────────────────── G4
  s = D.deep(
    'E4.G4',
    'Text left',
    'How many good runs show that a repair works?',
    [
      '//Here you get a number for step 5 of the search: prove it.//',
      'A fault came in 1 of 5 runs. After the repair, five runs are good. Is it gone?',
      'With the old fault, this still happens in **33 of 100 cases**.',
      'You need **14 good runs**. Then an unrepaired robot would pass in fewer than 5 of 100 cases.',
    ],
    `RUNS UNTIL YOU MAY BELIEVE IT
FORMULA: the chance of n good runs in spite of the fault is (1 - p)^n. It shall be at most 5%: n = ln 0.05 / ln(1 - p), rounded up.
p = 0.5: 5 runs. 0.2: 14. 0.1: 29. 0.05: 59. For small p this is about 3/p, the rule of three of A1.3.
FIVE GOOD RUNS: 0.8^5 = 0.33.
CAREFUL WITH THE WORDS: 14 good runs do not prove that the fault is gone. They would be rare if nothing had changed. Perhaps the fault only became less frequent.
DECIDE THE NUMBER BEFORE YOU START. If you repeat until 14 good runs come in a row, you will see them one day, also with the fault.
CONDITIONS: the runs are independent and as difficult as before. If you test after lunch with a cool computer, the fault of the morning may stay away by itself.
A RARE FAULT: make it more frequent first, for example with many door sills, a warm room or a half-empty battery. Stay inside the limits of the data sheets, and never heat or shake a battery.
THE STRONGEST EVIDENCE: take the repair out and the fault comes back; put it in and it goes. Do this twice, with the power disconnected for each change. Do it only for a fault that cannot hurt anybody, never for brakes or an emergency stop among people.
You must know the old frequency. So count BEFORE you repair (step 1 in E4.2).`,
  );
  D.table(
    s,
    [
      ['Before the repair the fault came in', 'Good runs in a row that you need'],
      ['1 of 2 runs', c('5')],
      ['1 of 5 runs', c('**14**')],
      ['1 of 10 runs', c('29')],
      ['1 of 20 runs', c('59')],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [4.0, 3.03], fs: 19, rowH: [0.8, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 4.9, 7.03, 1.6);
  D.eq(s, 'E4_eq_again', 5.8, 4.95, { fs: 17, w: 6.8, h: 0.95 });
  D.txt(s, 'p: share of runs with the fault, n: good runs that you need', { x: 5.95, y: 5.95, w: 6.5, h: 0.45, fontSize: 16, align: 'center', valign: 'middle' });
  src(s, 'Own calculation. The runs must be independent.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G4',
    'Text left',
    'Halving with a doubtful test',
    [
      'Halving trusts every answer. If the fault comes only in 1 of 5 runs, a bad version often looks good.',
      'One **bad** run is certain. A **good** run is only a hint. So repeat each test, and call a version good only after many good runs.',
      'With 23 runs for each version, seven tests lead to the right change in at least 95 of 100 searches.',
    ],
    `BISECT WITH A FAULT THAT COMES AND GOES
CALCULATION: a bad version passes k runs with the probability 0.8^k. In the worst case all 7 tested versions are bad, and all 7 must be recognised: (1 - 0.8^k)^7. k = 5: 6.2%. 10: 45.2%. 14: 73.0%. 23: 95.9%.
THIS NEEDS: one change that made it bad and stays bad, independent runs, and a good version that never fails. If versions are skipped (code 125), several changes can be left at the end.
Often fewer than seven of the tested versions are bad, so the real chance is better.
THE COST: up to 7 x 23 = 161 runs. In the simulator this runs over night. Bad versions need fewer runs, because the first bad run ends the test.
THE CODES of git bisect run: 0 good, 1 to 127 bad, except 125: this version cannot be tested, skip it. Other codes stop the search.
"builds" and "trip_is_good" stand for your own functions.
AFTER THE SEARCH check the result: does the change before it pass 23 runs, and does the found one fail?`,
  );
  D.code(
    s,
    '# test_trip.py, called by "git bisect run"\nimport sys\n\nif not builds():\n    sys.exit(125)      # cannot be tested: skip\n\nfor run in range(23):\n    if not trip_is_good():\n        sys.exit(1)    # one bad run is enough\n\nsys.exit(0)            # 23 good runs: call it good',
    5.7,
    1.35,
    7.03,
    3.1,
    14.5,
  );
  D.table(
    s,
    [
      ['Runs for each version', 'The right change is found, worst case'],
      ['5', c('6%')],
      ['10', c('45%')],
      ['14', c('73%')],
      ['23', c('**96%**')],
    ],
    { x: 5.7, y: 4.55, w: 7.03, colW: [2.9, 4.13], fs: 16, rowH: [0.44, 0.38, 0.38, 0.38, 0.38] },
  );
  src(s, D.cite('git_bisect') + '. Own calculation for a fault in 1 of 5 runs and 7 tests.', 5.7, 6.62, 7.03);

  // ───────────────────────────── G5
  s = D.deep(
    'E4.G5',
    'Text left',
    'What a constant failure rate says, and what not',
    [
      '//Here you get the formulas behind MTBF, chains and spare parts.//',
      'If only bad luck counts, an old part is as good as a new one. Then the share of parts that survive falls as an e-function.',
      'After one MTBF, **37%** still work, not half of them.',
      'For ten couriers we expect 0.67 failed scanners per year. In 14 of 100 years there are two or more.',
      'Wear is not in this formula.',
    ],
    `CONSTANT RATE
R(t) = exp(-t / MTBF) is the share that still works after the time t.
SCANNER, MTBF 60,000 h: 4,000 h 94%, 15,000 h 78%, 60,000 h 37%. Half of them have failed after 0.69 x 60,000 = 41,600 h.
HOW MANY FAILURES IN A YEAR? 10 x 4,000 h / 60,000 h = 0.67 expected. The number of failures follows a Poisson distribution if failed scanners are replaced: none exp(-0.67) = 51%, at least one 49%, at least two 14%.
SPARE PARTS: with one scanner on the shelf and no new delivery during the year, we run out of parts in 14 of 100 years. If a new one arrives within weeks, the risk is much smaller.
WHERE THE FORMULA FAILS: young faults (rate falls), wear (rate rises), a common cause (failures come together).
A maker calculates or tests an MTBF for certain conditions. Vibration, heat and plugging in and out make it worse.`,
  );
  D.table(
    s,
    [
      ['One scanner, MTBF 60,000 h', 'Still works'],
      ['After 4,000 h (one year)', c('94%')],
      ['After 15,000 h', c('78%')],
      ['After 60,000 h', c('**37%**')],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [4.6, 2.43], fs: 17.5, rowH: [0.5, 0.48, 0.48, 0.48] },
  );
  D.table(
    s,
    [
      ['Ten couriers, one year', 'Chance'],
      ['No scanner fails', c('51%')],
      ['At least one fails', c('49%')],
      ['At least two fail', c('**14%**')],
    ],
    { x: 5.7, y: 3.55, w: 7.03, colW: [4.6, 2.43], fs: 17.5, rowH: [0.5, 0.48, 0.48, 0.48] },
  );
  D.card(s, 5.7, 5.68, 7.03, 0.84);
  D.eq(s, 'E4_eq_rel', 5.8, 5.68, { fs: 16, w: 6.8, h: 0.84 });
  src(s, 'R: share that still works, t: time in hours. Own calculation, example values.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G5',
    'Text left',
    'In a chain the failure rates add up',
    [
      'The failure rate is 1 divided by the MTBF. In a chain all rates add up.',
      'In our example each part has a good MTBF, 40,000 hours or more. Together the courier reaches only **5,300 hours**. One year of work without a failure succeeds in 47 of 100 cases.',
      'Work on the longest bar first. Motors that are twice as good give 7,200 hours. A scanner that is twice as good gives 5,500.',
    ],
    `SERIES
RATES per million hours (example values): 4 motors with gears at 40,000 h each: 100. 40 plug contacts at 2 million h each: 20. Computer 50,000 h: 20. Battery and charger 50,000 h: 20. Laser 60,000 h: 16.7. Motor board 80,000 h: 12.5.
SUM 189.2, MTBF 1,000,000 / 189.2 = 5,286 h.
ONE YEAR of 4,000 h: exp(-4,000 / 5,286) = 47%.
MOTORS TWICE AS GOOD: 139.2, 7,186 h. LASER TWICE AS GOOD: 5,530 h.
CONDITIONS: constant rates, independent failures, and every part is needed. A robot that can still drive home without its camera has another structure for "comes home" than for "does the job". Draw one chain for each question.
Compare with the field: 6 to 20 hours for the ground robots of Carlson (2004). A calculation like ours counts only broken parts. In the field, software, people, mud and loose cables come on top.`,
  );
  bar(s, ['Four motors with gears', 'Forty plug contacts', 'Computer', 'Battery, charger', 'Laser scanner', 'Motor board'], [100, 20, 20, 20, 16.7, 12.5], 5.7, 1.35, 7.03, 3.75, { title: 'Failures in one million hours', colors: [HX.a, HX.i, HX.t, HX.p, HX.s, HX.k], fmt: '0', max: 115 });
  D.card(s, 5.7, 5.2, 7.03, 1.3);
  D.eq(s, 'E4_eq_series', 5.8, 5.2, { fs: 17, w: 6.8, h: 0.8 });
  D.txt(s, 'M: MTBF of the whole, M₁ … of the parts. All parts are needed.', { x: 5.95, y: 5.98, w: 6.5, h: 0.42, fontSize: 16, align: 'center', valign: 'middle' });
  src(s, 'Example values. Conditions: constant rates, independent failures.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G5',
    'Text left',
    'A second part helps only against separate causes',
    [
      'One laser scanner fails on a trip with probability q = 0.01. With two independent scanners both must fail: 0.01 × 0.01 = 0.0001. A hundred times better.',
      'But some faults hit both: the same cable, the same dirt, the same program. The **beta factor** is the share of such faults.',
      'With only 10% common faults the pair fails with probability 0.00108. That is about **11 times worse** than hoped.',
      'So work on the common causes before you add a third scanner.',
    ],
    `COMMON CAUSE
THE BETA-FACTOR MODEL splits the failures of a part: a share beta hits both parts together, the rest is independent. Q = beta q + ((1 - beta) q)². It is described in NUREG/CR-5485 (Mosleh and others, 1998), together with better models.
OUR NUMBERS: q = 0.01, beta = 0.1 (own example, not a typical value). Common part 0.001, independent part 0.009² = 0.000081. Together 0.00108. Independent parts alone: 0.0001. Ratio 10.8.
THE BETTER THE PART, THE MORE THE COMMON CAUSE COUNTS: q = 0.1: 1.8 times worse. q = 0.001: 101 times worse.
LIMIT: a pair can never be better than about beta q.
PRACTICE: other principle (camera and laser), other cable, other place, other maker. And notice the first failure: a pair in which one part has been dead for weeks is no pair. How such pairs are judged in safety functions: E3.`,
  );
  await H.fig(s, A + 'E4_G5_blocks.png', 'Block diagrams: a chain of five parts, a pair of two lasers side by side, and the same pair with a common cable in series', {});
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.eq(s, 'E4_eq_beta', 5.8, 5.5, { fs: 15, w: 6.8, h: 1.0 });
  src(s, 'Q: both fail, β: share of common faults. Model: ' + D.cite('mosleh1998') + '. Example values.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G5',
    'Text left',
    'An MTBF from your own robots',
    [
      'Your robots worked 1,200 hours together and failed four times. 1,200 ÷ 4 = **300 hours**. How good is this number?',
      'With only four failures it is rough. The 90% interval goes from **131 to 878 hours**. At least 90 of 100 such intervals contain the true value. Whether this one does, nobody knows.',
      'And without any failure? Then you cannot divide. But you may say: with 95% confidence at least **400 hours**.',
      'Write the hours, the number of failures, and what you counted as a failure.',
    ],
    `INTERVAL FOR AN MTBF
FORMULA for a constant rate and a fixed observation time T with r failures. The values of the chi-square distribution come from a table or a program: scipy.stats.chi2.ppf.
T = 1,200 h, r = 4: 2T = 2,400. chi2(0.95; 10) = 18.31, 2,400 / 18.31 = 131 h. chi2(0.05; 8) = 2.73, 2,400 / 2.73 = 878 h. This is a 90% interval: at most 5% on each side. AT LEAST 90 of 100, because failures are counted in whole numbers. In our own check with a true MTBF of 300 h, 96 of 100 such intervals contained it.
r = 0: only the lower limit exists: 2,400 / chi2(0.95; 2) = 2,400 / 5.99 = 401 h. The rule of three gives nearly the same: 1,200 / 3 = 400.
WHAT IS A FAILURE? "A person had to help" gives another number than "a part was broken". Carlson (2004) found 6 to 20 hours for field robots, depending on the definition.
CONDITIONS: the same kind of robot, the same kind of work, no wear, no improvement in between.
Intervals for success rates: B2.G25.`,
  );
  D.table(
    s,
    [
      ['1,200 hours of work', 'Divide', 'What we may say'],
      ['4 failures', '300 h', '**131 to 878 h** (90%)'],
      ['No failure', 'not possible', '**at least 400 h** (95%)'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.6, 1.7, 2.73], fs: 19, rowH: [0.6, 0.85, 0.85] },
  );
  D.card(s, 5.7, 4.0, 7.03, 2.5);
  D.eq(s, 'E4_eq_chi', 5.8, 4.1, { fs: 20, w: 6.8, h: 1.2 });
  D.txt(s, ['T: hours of all robots together, r: number of failures', 'χ²: value of the chi-square distribution'], { x: 5.95, y: 5.4, w: 6.5, h: 0.9, fontSize: 16, align: 'center', paraSpaceAfter: 3 });
  src(s, 'Conditions: constant rate, fixed observation time. See also ' + D.cite('rausand2020') + '.', 5.7, 6.62, 7.03);

  // ───────────────────────────── G6
  s = D.deep(
    'E4.G6',
    'Text left',
    'Replacing by age helps only against wear',
    [
      '//Here you get the formula behind the wheels of E4.4.//',
      'C is the cost for each hour, if we change the part at age T or when it breaks. Above the line: what one part costs on average. Below: how long it is used on average.',
      'For a part that **wears out** there is a best age, here between 550 and 600 hours.',
      'For a part that fails **by chance** the curve only falls. A new part is not better than the old one, so waiting is the cheapest way.',
    ],
    `REPLACEMENT BY AGE (Barlow and Hunter, 1960)
SYMBOLS: cp planned change 60 euros, cf breakdown 300 euros, R(T) share that survives until T. The integral is the average time of use.
WEAR: Weibull distribution, shape 5, scale 1,000 h, average life 918 h. At 300 h: 202 euros per 1,000 h. At 550 h and at 600 h: 132. At 1,000 h: 243. Never: 327. The exact minimum is at 575 h (131 euros). The curve is flat there, so the exact hour does not matter.
CHANCE: constant rate with the same average life of 918 h. At 300 h: 496. At 550 h: 406. At 1,000 h: 360. At 2,000 h: 335. Never: 327.
Both curves end at the same value, 300 euros / 918 h = 327 euros per 1,000 h.
SO THE FIRST QUESTION is: does the failure rate rise with age? Look at your data: divide the failures by age, and count how many parts reached that age.
If a planned change costs nearly as much as a breakdown, changing early does not pay either.`,
  );
  lines(
    s,
    J.age.wear.map((_, i) => 200 + 50 * i),
    [
      ['Wears out', J.age.wear, 'a'],
      ['Fails by chance', J.age.luck, 'g'],
    ],
    5.7,
    1.35,
    7.03,
    4.1,
    { title: 'Cost for 1,000 hours of work (euros)', xt: 'Change after … hours', xu: 200, x0: 200, x1: 2000, xf: '#,##0', lo: 0, hi: 600, unit: 100, alt: 'Line chart: for a part that wears out the cost has a minimum near 575 hours, for a part that fails by chance it falls steadily' },
  );
  D.card(s, 5.7, 5.55, 7.03, 0.98);
  D.eq(s, 'E4_eq_age', 5.8, 5.55, { fs: 16, w: 6.8, h: 0.98 });
  src(s, D.cite('barlow1960') + '. Own calculation with example values: average life 918 h in both cases.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G6',
    'Title only',
    'Which rule for which part?',
    null,
    `CHOOSING A RULE
Go through the four questions from top to bottom and take the first one that fits.
SAFETY PARTS come first and follow their own plan: the maker and the safety design say when they are tested and replaced (E3). Cost does not decide there.
CAN YOU SEE IT COMING? Then watch it. This is usually cheaper than a calendar, because each part is used almost to its end. Needed: the warning comes early enough to order the part.
DOES IT AGE? Then the calendar, or better a counter of working hours or kilometres.
NEITHER: a new part is no better than the old one. Keep a spare part and make the change quick.
The NASA guide to reliability-centred maintenance (2008) reports studies in which 77 to 92 percent of the failure modes were random. So a calendar for everything would waste money, and each change is a chance for a new mistake.
EXERCISE: put ten parts of your own robot into this table.`,
  );
  D.table(
    s,
    [
      ['Ask in this order', 'If yes', 'Courier'],
      ['**1**  Can its failure hurt somebody?', 'Follow the plan of the safety design (E3)', 'Emergency stop, brakes'],
      ['**2**  Can we see it coming?', 'Watch it, and change it when the value moves', 'Motor current, battery under load'],
      ['**3**  Does it age?', 'Change it after a number of hours', 'Rubber, bearings'],
      ['**4**  None of these', 'Wait. Keep a spare part, and make the change quick', 'Computer, camera'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.1, 4.7, 3.33], fs: 18, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  key(s, 'A calendar for everything wastes good parts, and each change is a chance for a **new mistake**.', 5.65, 0.85, 19);
  src(s, 'The idea of the order: ' + D.cite('nasa_rcm2008') + ', in our own words.');

  // ───────────────────────────── G7
  s = D.deep(
    'E4.G7',
    'Title only',
    'Three things that the product hides',
    null,
    `THE RISK PRIORITY NUMBER
Here you get the arguments against S x O x D, and a way to work without it.
1. EQUAL IS NOT EQUAL: 10 x 2 x 4 = 80 and 2 x 8 x 5 = 80. 21 different sets of marks give 80, among them S from 1 to 10.
2. STEPS ARE NOT EQUAL: one mark more in D changes the product by 1 (from 1x1x1) or by 100 (from 10x10x9). So a small disagreement about one mark can move a line far up or down.
3. HOLES: only 120 of the numbers from 1 to 1,000 can appear. Nothing between 900 and 1,000. A limit like "work on everything above 100" looks exact, but it is not.
THE REASON behind all three: the marks are an ordinal scale. Bowles (2003) discusses this in detail.
ALSO: the product treats S, O and D as equally important. And improving detection makes the product small, although the accident still happens as often.
WHAT STAYS GOOD about an FMEA: the five questions, the meeting, the measures. The product was only a way to sort.`,
  );
  gets(s, 'Here you get the arguments against the product S × O × D, and a way to work without it.');
  [
    ['Equal is not equal', '80 = 80', '10 × 2 × 4 hits a person.\n2 × 8 × 5 is a scratch.\n21 different sets of marks give 80.', X.A],
    ['Steps are not equal', '+1 or +100', 'From 1 × 1 × 1 one mark more adds 1. From 10 × 10 × 9 it adds 100.', X.T],
    ['Holes', '120 of 1,000', 'Only 120 different numbers can appear. Between 900 and 1,000 there is nothing.', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 1.85, 3.91, 3.5);
    D.txt(s, r[0], { x: x + 0.25, y: 2.0, w: 3.45, h: 0.42, fontSize: 19, bold: true });
    D.txt(s, r[1], { x: x + 0.25, y: 2.55, w: 3.5, h: 0.65, fontSize: 32, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.25, y: 3.4, w: 3.45, h: 1.85, fontSize: 18, paraSpaceAfter: 4 });
  });
  key(s, 'Marks are an **order**, like first, second, third. You can sort with them, but not multiply.', 5.6, 0.85, 20);
  src(s, D.cite('bowles2003') + '. Own counting.');

  s = D.deep(
    'E4.G7',
    'Title only',
    'Sorting without a product',
    null,
    `A SHORT RULE OF OUR OWN
This is a rule for student projects. It follows the idea of the handbook of 2019 (severity first, then occurrence, then detection), but it is not its table. The handbook is protected and gives an action priority (high, medium, low) for all combinations. If a customer or a contract asks for the method of the handbook, use the original.
STEP 1: can somebody be hurt? Then a measure is needed in every case, also if it is rare. The safety process of E3 decides, not the FMEA alone.
STEP 2: among the rest, take those that stop the job and happen often.
STEP 3: then those that would not be noticed in time.
STEP 4: the rest is accepted, with a name and a reason.
ON OUR TABLE: stop circuit first (step 1). Lid, battery, calibration and plug stop the job or spoil it, and O is at least 4 (step 2). Inside a step, take the highest S first. The rubber (O = 3, D = 5) is watched.
The limits (S from 9, O from 4, D from 6) are our choice.`,
  );
  D.table(
    s,
    [
      ['Step', 'Question', 'Then', 'Courier'],
      ['**1**', 'Can somebody be hurt? (S 9 or 10)', 'A measure in every case, also if it is rare', 'Stop circuit'],
      ['**2**', 'Does it stop the job, and often? (S 4 to 8, O from 4)', 'A measure now', 'Lid, battery, calibration, plug'],
      ['**3**', 'Would we notice it too late? (D from 6)', 'Make it visible: a sensor, a check, a message', 'none left'],
      ['**4**', 'None of these', 'Accept it, with a name and a reason', 'Rubber: watch it'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [0.8, 4.7, 3.9, 2.73], fs: 17.5, rowH: [0.55, 0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'Agree on the limits **before** you give the marks. Otherwise the marks move until the result is comfortable.', 5.45, 0.95, 19);
  src(s, 'Our own short rule for student projects. The order severity, occurrence, detection: ' + D.cite('fmea2019') + '.');

  // ───────────────────────────── G8
  s = D.deep(
    'E4.G8',
    'Text left',
    'Which sets of faults are enough?',
    [
      '//Here you get three tools for larger fault trees.//',
      'A **minimal cut set** is a group of faults that together cause the accident, and no fault can be left out. Our tree has two: {lid} and {stands, warm ice pack}.',
      'A set with only **one** fault deserves attention first: one mistake is enough.',
      'For small probabilities there is a quick estimate. Multiply inside each set, then add the sets: 0.020 + 0.005 = 0.025. The exact value is 0.0249.',
    ],
    `CUT SETS
MINIMAL does not mean "the smallest number". Our two sets have one and two members, and both are minimal: without any of its members the set is not enough.
HOW TO FIND THEM: start at the top. An OR gives several sets, an AND makes one set larger. If one set contains another one, drop the larger one.
THE ESTIMATE is a little too high, because it counts trips twice in which both branches happen. For small numbers this does not matter: 0.020 x 0.005 = 0.0001.
IT NEEDS INDEPENDENT FAULTS. A fault that appears in several places of the tree must be counted once. A common cause goes into the tree as a box of its own (next slides).
LARGE TREES have thousands of boxes, and programs find the sets. The people still have to find the boxes: what was not thought of is not in the tree.
Safety engineers often demand: no set with a single fault may lead to a serious accident (E3).
Standard: IEC 61025.`,
  );
  await D.fit(s, G + 'E4_topic5_tree.gif', 5.7, 1.35, 7.03, 4.3, 'Fault tree with its two minimal cut sets: the lid alone, or standing for more than an hour together with a warm ice pack');
  D.card(s, 5.7, 5.75, 7.03, 0.78);
  D.eq(s, 'E4_eq_cut', 5.8, 5.75, { fs: 16, w: 6.8, h: 0.78 });
  src(s, D.cite('iec61025-2006') + '. Example values.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G8',
    'Title only',
    'Where does one hour of work help most?',
    null,
    `IMPORTANCE
Two different questions.
COLUMN 3: we make one fault half as frequent. What remains? Lid 15 of 1,000, the others 22 of 1,000. This is close to the question of a manager.
COLUMN 4: we suppose that one fault has happened for sure. Lid: 1. Stands: 1 - 0.98 x 0.90 = 0.118. Ice pack: 1 - 0.98 x 0.95 = 0.069.
A RELATED NUMBER in the literature, the Birnbaum importance, is the difference "fault for sure" minus "fault impossible": lid 1 - 0.005 = 0.995, stands 0.118 - 0.020 = 0.098, ice pack 0.069 - 0.020 = 0.049. Here the order is the same as in column 4.
A fault with a high value in column 4 but a tiny probability still matters: if it ever happens, there is no second line of defence.
THE COST IS MISSING: a switch in the lid for one euro is easy. Doors that never block are not.
NUMBERS: 1 - (1 - 0.01)(1 - 0.005) = 0.01495. 1 - 0.98 x (1 - 0.0025) = 0.02245.
Exercise: a thermometer with an alarm that fails once in ten times. The lid branch becomes 0.02 x 0.1 = 0.002. Together 0.0070: 7 of 1,000.`,
  );
  D.table(
    s,
    [
      ['Fault', 'Probability now', 'Half as often: warm trips', 'If it happens for sure'],
      ['**Lid not closed**', c('0.02'), c('25 → **15** of 1,000', '1F7A45', X.W), c('warm in **every** case')],
      ['Stands for more than one hour', c('0.05'), c('25 → 22 of 1,000'), c('warm in 12 of 100 cases')],
      ['Ice pack too warm', c('0.10'), c('25 → 22 of 1,000'), c('warm in 7 of 100 cases')],
    ],
    { x: 0.6, y: 1.5, w: 12.13, colW: [3.7, 2.2, 3.2, 3.03], fs: 18, rowH: [0.6, 0.85, 0.85, 0.85] },
  );
  key(s, 'The ice pack is the most frequent fault, and the lid is the most important one. A **thermometer with an alarm** turns the lid into an AND: about 7 of 1,000 are left if the alarm fails once in ten times.', 5.0, 1.35, 19);
  src(s, 'Own calculation, example values, independent faults.');

  s = D.deep(
    'E4.G8',
    'Text left',
    'The tree as a small program',
    [
      'An OR of independent faults: one minus the chance that none of them happens. An AND: multiply.',
      'The power cut stands **beside** the AND, because it causes both faults at once.',
      'With one power cut in 100 trips the result grows from 25 to 35 of 1,000 trips. The lid stays the first thing to repair.',
    ],
    `THE PROGRAM runs as shown. We checked it with 0 and 1 for each input and with one million simulated trips (0.0249 without power cut).
READ IT: "both" is the branch with the AND, or the power cut. The last line is the OR at the top.
RESULTS: 0.0249; with the power cut 0.0347; with the thermometer (lid 0.002) 0.0070.
UNCERTAIN INPUTS: the probabilities are guesses. Let the program draw them at random from a range (lid between 0.01 and 0.04) 10,000 times, and look at the spread of the result. If the order of the measures stays the same, the decision is safe.
FOR LARGE TREES use a tool, or the simulation: it also works when faults depend on each other.`,
  );
  D.code(
    s,
    'def warm(lid, stands, ice, power_cut=0.0):\n    # AND, or a common cause beside it\n    both = 1 - (1 - power_cut) * (1 - stands * ice)\n    # OR at the top\n    return 1 - (1 - lid) * (1 - both)\n\nprint(warm(0.02, 0.05, 0.10))         # 0.0249\nprint(warm(0.02, 0.05, 0.10, 0.01))   # 0.0347\nprint(warm(0.002, 0.05, 0.10))        # 0.0070',
    5.7,
    1.4,
    7.03,
    3.2,
    14,
  );
  big(s, 5.7, 4.85, 2.25, '25', 'of 1,000: as drawn', X.INK, 1.5);
  big(s, 8.09, 4.85, 2.25, '35', 'of 1,000: with power cuts', X.A, 1.5);
  big(s, 10.48, 4.85, 2.25, '7', 'of 1,000: with a thermometer', X.OK, 1.5);
  src(s, 'Example values. The program was run as shown, the results are rounded.', 5.7, 6.62, 7.03);

  // ───────────────────────────── G9
  s = D.deep(
    'E4.G9',
    'Text left',
    'What stands in a software parts list',
    [
      '//Here you get what a list needs, so that a program can read it.//',
      'Two formats are common: **SPDX** and **CycloneDX**. Tools write them.',
      'Make the list **when the program is built**. Then it fits exactly to this version.',
      'Do not forget what no package manager knows: network weights, data, copied files, the program inside the motor board.',
    ],
    `SBOM
THE FIELDS on the right are common to both formats, in our own words. SPDX is also an international standard (ISO/IEC 5962:2021 for version 2.2.1).
IDENTIFIER: names are not unique. "camera-driver" exists many times. A package URL says where it comes from.
FINGERPRINT: tells whether the file is really this one.
RELATION: direct (we chose it) or indirect (it came along). The law of the EU asks for at least the top-level ones, a useful list has all.
WHAT IT IS GOOD FOR
1. A weakness is published: search the lists of all robots.
2. Licences: search for everything that is not on the allowed list.
3. Repeat an old build.
WHAT IT DOES NOT SAY: whether the weakness can be reached in your robot, or whether the package is good.
How weaknesses are found, judged and repaired, and signed updates: lecture E6.`,
  );
  D.table(
    s,
    [
      ['Field', 'Example (invented)'],
      ['Name and version', 'camera-driver 2.0.7'],
      ['Where it comes from', 'address of the package source'],
      ['Fingerprint', '7ca5bd87 … (64 characters)'],
      ['Licence', 'BSD-3-Clause'],
      ['Needed by', 'our program: chosen by us'],
      ['Belongs to', 'courier software v2.5'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.6, 4.43], fs: 18, rowH: [0.52, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  keyR(s, 'Test it: “Is package X in one of our robots?” The answer should take **a minute**.', 5.65, 0.85, 17.5);
  src(s, D.cite('spdx_overview') + '. Duty to have a list: ' + D.cite('eu2024-2847') + '.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G9',
    'Text left',
    'One fingerprint for a whole folder of data',
    [
      'A network was trained with 40,000 pictures. Which ones? A name like “data_final_2” does not answer this.',
      'Take the fingerprint of each file, write one line for each file, and take the fingerprint of this list.',
      'Keep the list, and write beside each network which list it was trained with. Then you can answer: which networks have seen **this** picture? This matters when a person asks you to delete it.',
    ],
    `A FOLDER WITH A FINGERPRINT
THE PROGRAM runs as shown. We tested it: the same folder gives the same value; one changed letter, a renamed file and a removed file give another one; undoing the change gives the old value back.
SORTED BY THE FULL NAME: the order of files differs between computers. Without sorting the fingerprint would change without a reason. Names with letters like ü can be stored in two ways; plain letters avoid this.
RELATIVE NAMES: so that the folder may lie anywhere.
NOT INCLUDED: empty folders, dates, access rights.
THE FUNCTION GIVES BACK TWO THINGS: the fingerprint of the list, and the list itself. Save the list as a file.
SIX THINGS for each trained network: the list of the data, which part was for training and which for the test, the version of the program that prepares the pictures and trains, the versions of the packages, the settings, the fingerprint of the weights. Write them into one small file beside the weights.
Even with all six, training again may give slightly different weights, because graphics processors add numbers in a changing order. Keep the weights themselves.
TOOLS that do this: DVC, git LFS, dataset stores.
PERSONAL DATA: deleting, consent and storage time: E3.`,
  );
  D.code(
    s,
    'import hashlib, pathlib\n\ndef mark_folder(folder):\n    root = pathlib.Path(folder)\n    names = sorted(\n        f.relative_to(root).as_posix()\n        for f in root.rglob("*") if f.is_file())\n    text = ""\n    for name in names:\n        one = hashlib.sha256((root / name).read_bytes())\n        text += f"{one.hexdigest()}  {name}\\n"\n    top = hashlib.sha256(text.encode()).hexdigest()\n    return top, text      # keep both',
    5.7,
    1.4,
    7.03,
    3.45,
    14,
  );
  H.rows(
    s,
    [
      ['One letter changed', 'another fingerprint', X.A],
      ['One file renamed', 'another fingerprint', X.A],
      ['Same files, other computer', 'the same fingerprint', X.OK],
    ],
    5.7,
    5.0,
    7.03,
    0.45,
    0.07,
    3.4,
    { f1: 16.5, f2: 16.5 },
  );
  src(s, 'Own program, run as shown. SHA-256: ' + D.cite('nist2015sha') + '.', 5.7, 6.62, 7.03);

  s = D.deep(
    'E4.G9',
    'Title only',
    'A and B: what can go wrong, and what saves the robot',
    null,
    `AN UPDATE WITH TWO PLACES, step by step
1. COPY to B while A runs. A power cut in the middle does not matter: A is untouched. Compare the fingerprint of the copy before you go on. Check the signature as well (E6).
2. MARK: "next time try B, at most three times". The mark must be written in one step, so that a power cut leaves either the old or the new mark.
3. START B. A counter goes down with each attempt. The counter lives in the start program (boot loader), not in B.
4. HEALTH CHECK: B says "I am fine" only after its cameras, motor board and disk were tested. A watchdog restarts the robot if B hangs.
5. ACCEPT: B becomes the new A. The old system stays until the next update.
SETTINGS AND CALIBRATION live in a third place. Make a copy before the first start of B. If B changes their form, A must still find the old one.
WHAT AB CANNOT DO: undo a change of the program inside the motor board, or bring back data that B has deleted.
TEST THE WAY BACK in the laboratory: deliver a version that crashes on purpose, and switch the supply of the computer off during each step. The robot stands on a stand, and its motor power is disconnected.
SWUpdate is one free tool for Linux that supports two places.`,
  );
  D.table(
    s,
    [
      ['Step', 'What can go wrong', 'What saves the robot'],
      ['**1  Copy** to B', 'A power cut in the middle', 'A was not touched. Compare the fingerprint'],
      ['**2  Start** B', 'It does not start', 'A counter: after three attempts back to A'],
      ['**3  Check**', 'It starts, but a camera is silent', 'B must report “I am fine”. Otherwise back to A'],
      ['**4  Accept** B', 'The fault shows up a day later', 'A stays until the next update'],
      ['**All steps**', 'B changes the settings file', 'Settings have their own place, with a copy'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 4.3, 5.63], fs: 18, rowH: [0.55, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'Practise it: deliver a version that crashes **on purpose**, and switch the power off in every step.', 5.8, 0.8, 19);
  src(s, 'One free tool for Linux: ' + D.cite('swupdate') + '.');

  // ───────────────────────────── G10
  s = D.deep(
    'E4.G10',
    'Title only',
    'Six fields for every test in this course',
    null,
    `ONE WAY OF TESTING
Here you get one form that fits a wheel, a gripper, a network and a whole robot. The course has built it step by step:
A1: a requirement says what, where, how well and how often.
B2 (B2.G25): a success rate needs an interval, and comparing two robots needs enough trials.
C2 (C2.3, C2.G19): from the simulator to the real robot, and how many trials.
D3 (D3.9, D3.G21): comparing learned policies, also between laboratories.
E4: everything on one sheet, with versions.
FIELD 2 needs the difficult cases too: wet floor, half-empty battery, sunlight.
FIELD 3 is written before the first run. If you decide afterwards what counts as a success, the number is worth little.
FIELD 5: help from a person is counted, not hidden. "9 of 10, with two rescues" is not "9 of 10".
FIELD 6: without versions the result cannot be repeated (E4.6).
Tests that several laboratories can repeat: the test methods of NIST and ASTM for response robots, and for learned policies for example RoboArena (Atreya and others, 2025).`,
  );
  gets(s, 'Here you get one form that fits a wheel, a gripper, a network and a whole robot.');
  [
    ['1', 'Task', 'What shall it do, from which start to which end?', X.T],
    ['2', 'Conditions', 'Place, floor, light, load, battery. Also the difficult ones', X.S],
    ['3', 'Success', 'What counts? Decided **before** the first run', X.OK],
    ['4', 'Number of runs', 'How many, in which order? Also decided before', X.A],
    ['5', 'Result', 'Successes, an interval, and **every help** of a person', X.INK],
    ['6', 'Versions', 'The passport line of the robot (E4.6), date, names', AMB],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 3) * 4.11,
      y = 1.8 + Math.floor(i / 3) * 1.95;
    D.card(s, x, y, 3.91, 1.8);
    D.dot(s, x + 0.2, y + 0.2, 0.6, r[3], r[0], { fs: 20 });
    D.txt(s, r[1], { x: x + 0.95, y: y + 0.2, w: 2.85, h: 0.6, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.25, y: y + 0.92, w: 3.45, h: 0.8, fontSize: 16.5 });
  });
  key(s, 'Another person can repeat the test with this sheet alone. **This is the goal.**', 5.75, 0.8, 19);
  src(s, 'Other groups with common tests: ' + H.cites('nist_responserobots', 'atreya2025') + '.');

  s = D.deep(
    'E4.G10',
    'Title only',
    'The sheet of the courier, filled in',
    null,
    `AN EXAMPLE
The numbers of the result are invented, to show how to write them. In the exercise you have one run for each design. One run shows that something is possible, not how often it works.
REQUIREMENT from E4.1: it stands after at most 1.4 metres.
20 RUNS, 19 successes. 95% from below: with 95% confidence the success rate is at least 78% (exact binomial bound, Clopper and Pearson 1934). So the sentence "it works in 95% of the cases" is NOT shown by this test.
WHAT DO THE 78% DESCRIBE? The mixture of the four conditions, each a quarter of the runs, if the runs are independent. For "half-empty battery, lamp off" alone we have only five runs. Five of five show no more than 55%.
WHAT TO DO WITH THE ONE FAILURE? Do not drop it. Look at it first: it is the most useful run of the day. Here a loose plug on the ramp.
DUMMY: never test the stop with a person in front of the robot.
Report the measured value as well (longest stopping distance 1.31 m): it says more than yes or no.`,
  );
  D.table(
    s,
    [
      ['Field', 'Courier 07, test “person steps out of the door”'],
      ['**Task**', 'Drive 30 m at 1.2 m/s. A dummy moves out of door 2, 1.7 m in front of the robot'],
      ['**Conditions**', 'Corridor B, dry floor, 5 kg, battery above and below 50%, lamp on and off'],
      ['**Success**', 'It stands after at most 1.4 m, touches nothing, and drives on by itself'],
      ['**Runs**', '20: five in each of the four conditions, order drawn by lot, decided on 14 December'],
      ['**Result**', '19 of 20. At least 78% with 95% confidence. Longest stop 1.31 m. One help: loose camera plug'],
      ['**Versions**', 'courier 07 | program v2.5 | calibration 2a078d7e | eyes 7ca5bd87'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.9, 10.23], fs: 17.5, rowH: [0.5, 0.75, 0.62, 0.62, 0.62, 0.75, 0.62] },
  );
  key(s, '19 of 20 sounds like 95%. The test shows **at least 78%**. More runs make the statement stronger.', 5.95, 0.7, 18.5);
  src(s, 'Invented results, to show the form. Bound after ' + D.cite('clopper1934') + ', one-sided.');

  s = D.deep(
    'E4.G10',
    'Text left',
    'What a number of runs can show',
    [
      'All runs were good. What may we say? Look at the table: ten good runs show only “at least 74%”.',
      'One failure costs a lot: 19 of 20 show 78%, less than 20 of 20 with 86%.',
      'The test methods of NIST for rescue robots use **10, 20 or 30** repetitions, depending on the failures. Their usual goal is 80% success with 80% confidence.',
      'For rare dangers tests are not enough. Then E3 asks for a safety design.',
    ],
    `HOW MUCH DO N RUNS SHOW?
One-sided exact bounds (Clopper and Pearson), 95% confidence: 10 of 10: 74.1%. 20 of 20: 86.1%. 59 of 59: 95.0%. 100 of 100: 97.0%. 19 of 20: 78.4%.
The rule of three gives almost the same: 1 - 3/n (10: 70%, 20: 85%, 100: 97%).
B2.G25 uses two-sided Wilson intervals: 10 of 10 gives 72 to 100% there. Different questions, similar numbers. Say which method you used.
NIST: with 80% confidence our calculation gives 9 of 10: at least 73%; 10 of 10: 85%; 19 of 20: 86%; 27 of 30: 82%.
CONDITIONS: independent runs under the conditions of the later work. Ten runs on the same dry floor say nothing about the wet one.
COMPARING TWO ROBOTS needs more runs than most people expect: B2.G25 and D2.G23.
For a rate of one accident in a million hours no test campaign is long enough. Therefore: E3.`,
  );
  D.table(
    s,
    [
      ['Result', 'With 95% confidence the success rate is'],
      ['10 of 10', c('at least 74%')],
      ['20 of 20', c('at least 86%')],
      ['19 of 20', c('at least 78%')],
      ['59 of 59', c('**at least 95%**')],
      ['100 of 100', c('at least 97%')],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.4, 4.63], fs: 19, rowH: [0.6, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  keyR(s, 'Decide the number of runs **before** you start, from what you want to be able to say.', 5.4, 1.0, 19);
  src(s, 'Own calculation, one-sided: ' + D.cite('clopper1934') + '. Test methods: ' + D.cite('nist_responserobots') + '.', 5.7, 6.62, 7.03);
};
