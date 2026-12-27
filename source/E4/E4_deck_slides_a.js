// Deck E4, part a: opening and topic E4.1 "Requirements and budgets"
module.exports = async (H, J, L) => {
  const { D, X, A, G, S, md, src, opener, lines, big, HX } = H;
  const { bar, key, keyR, four, AMB } = L;
  let s;

  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    L.NAME,
    ['Introduction to Robotics, lecture E4'],
    `WELCOME (1 min)
The picture shows a small hospital robot in pieces: wheels, motors, battery, motor board, computer, laser, camera, frame, and a cooling box. The glowing lines are the cables: amber for power, orange for the motors, teal for the sensors, violet for commands.
Every piece in this picture works. This lecture asks what happens when they have to live together in one robot. The subject is called systems engineering. It needs a list, a pencil and simple arithmetic.

ALL MAIN SLIDES need 225 minutes (the minutes stand in the notes of each slide), in two meetings:
First meeting, 126 min: slides 1 to 45 (opening 12, E4.1 50, E4.2 43, E4.3 21).
Second meeting, 99 min: slides 46 to 81 and 84 (E4.4 32, E4.5 35, E4.6 23, exercise and end 9).
The exercise itself is not in this time. Give it as homework or plan a laboratory lesson. Slides 82 and 83 with the results open the next lesson.

150 MINUTES (three hours of 50 min)
Hour 1, 48 min: slides 1, 2, 4 to 11, 14, 15, 18 to 20.
Hour 2, 51 min: slides 21, 22, 24 to 26, 28, 29, 33 to 35 (E4.2), 38, 39, 41, 43 (E4.3), 46 to 48, 50, 51 (E4.4).
Hour 3, 51 min: slides 55, 56 (E4.4), 57 to 59, 61, 63 to 66 (E4.5), 70 to 72, 76, 77 (E4.6), 79, 81, 84.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, E4.G1 to E4.G10) are for readers who want formulas and special cases. The main slides never need them.

90 MINUTES
Opening 8: slides 1, 2, 4, 6. E4.1 21: slides 7, 8, 10, 11, 14, 15. E4.2 19: slides 21, 22, 25, 28, 29, 33, 34. E4.3 5: slides 38, 43. E4.4 12: slides 46, 51, 55, 56. E4.5 10: slides 57, 61, 63, 64. E4.6 11: slides 70, 71, 72, 76. Exercise and end 4: slides 79, 84. The rest is for reading at home.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for a whole robot',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud. The small grey lines are for people who read the slides at home.
The first three questions are about building the robot, the last three about keeping it alive.
THE RUNNING EXAMPLE is one small robot, the courier. All its numbers come from one little program, budget.py, which is also part of the exercise. So the numbers on the slides fit together, and the students can change them at home.
Prices, masses and powers of the courier are example values of December 2026, not offers of a company.`,
  );
  H.roadmap(
    s,
    [
      ['E4.1', 'Does it fit on paper?', 'Wishes become numbers, and all parts share mass, energy, time and money', '48 min', X.T],
      ['E4.2', 'Why do the parts not work together?', 'Where parts meet, cables, noise, and how to find a fault', '43 min', X.A],
      ['E4.3', 'Buy it or build it?', 'Parts list, real cost, delivery time, licences', '21 min', X.S],
      ['E4.4', 'What breaks first?', 'Failure rates, repair time, and what ten robots tell you', '32 min', X.INK],
      ['E4.5', 'What could go wrong?', 'A test for every promise, failure tables, fault trees', '35 min', X.T],
      ['E4.6', 'It worked last Friday', 'Versions of programs, settings, calibrations, networks and robots', '23 min', X.OK],
    ],
    12.13,
    0.78,
    0.88,
    1.35,
  );

  D.courseMap(
    'E4',
    `COURSE MAP (1 min)
E4 is about the product: a robot that works on the day of the delivery and also a year later.
It uses words from A4 (motors), A5 (battery, fuse, cables), A3 (noise and delay) and C1 (messages and recordings). Each word is explained again here in one sentence.
Safety for people and the law are in E3. Security of the software is in E6. In E8 you build a robot of your own with the lists of today.`,
  );

  s = D.slide(
    'Text left',
    'Every part works. The robot does not',
    [
      'A student team builds a robot: six people, six parts, one semester. In the last week each of them says: **my part works**.',
      'On Saturday they put everything together. The robot drives 40 centimetres. Then its screen goes black.',
      'All six were right. But when the motors start, they take so much current that the computer loses its voltage.',
      'The fault sits **between** two parts. The team had tested only the parts.',
    ],
    `THE STORY (3 min)
The story is invented. Ask: "Who has seen something like this in a project?" Let one or two students tell their story. Collect the causes on the board and come back to them in E4.2. Typical answers: wrong plug, two programs with different units, the version of a colleague, a cable that was too short, no time left for testing.

POINT TO THE WORD "BETWEEN". It leads through the lecture:
E4.1: parts share mass, energy, time and money.
E4.2: parts touch each other.
E4.3: parts must arrive, and somebody must pay.
E4.4: parts get old together.
E4.5: we think about the fault before it happens.
E4.6: parts change, and we lose track.

The second half of the question is as important: HOW DO I FIND OUT? The method is in E4.2.
The voltage story comes back with numbers in E4.2.`,
  );
  {
    const q = [
      ['Battery', '24 V, full', md.MdBatteryFull, HX.p],
      ['Motors', 'turn both ways', md.MdSettings, HX.a],
      ['Computer', 'starts in 40 s', md.MdMemory, HX.t],
      ['Laser', '10 scans per second', md.MdRadar, HX.s],
      ['Network', '97% in the test', md.MdPsychology, HX.t],
      ['Frame', 'carries 40 kg', md.MdViewInAr, HX.g],
    ];
    for (let i = 0; i < 6; i++) {
      const x = 5.7 + (i % 2) * 3.58,
        y = 1.35 + Math.floor(i / 2) * 1.2;
      D.card(s, x, y, 3.45, 1.08);
      await D.icon(s, q[i][2], x + 0.18, y + 0.24, 0.6, q[i][3], q[i][0]);
      D.txt(s, q[i][0], { x: x + 0.95, y: y + 0.16, w: 1.9, h: 0.36, fontSize: 18, bold: true });
      D.txt(s, q[i][1], { x: x + 0.95, y: y + 0.56, w: 1.95, h: 0.34, fontSize: 14, color: X.G });
      await D.icon(s, md.MdCheckCircle, x + 2.88, y + 0.33, 0.42, HX.k, 'works');
    }
    D.card(s, 5.7, 5.05, 7.03, 1.5, { fill: X.DK });
    await D.icon(s, md.MdCancel, 5.95, 5.42, 0.75, HX.a, 'does not work');
    D.txt(s, 'All together', { x: 6.95, y: 5.22, w: 5.5, h: 0.45, fontSize: 21, bold: true, color: X.W });
    D.txt(s, 'Why does it stop, and how do we find out?', { x: 6.95, y: 5.72, w: 5.6, h: 0.6, fontSize: 18, color: X.W });
  }

  s = D.slide(
    'Title only',
    'Our robot for today: the courier',
    null,
    `THE RUNNING EXAMPLE (3 min)
A nurse takes blood samples on the ward. They must reach the laboratory quickly and stay cold. Today a person walks there many times a day. The courier shall take over this way: 30 metres, one ramp, a door at each end.

Go through the parts from top to bottom. Each of them has its own lecture: camera and laser C3 and C4, computer C1, battery and board A5, motors and gears A4, wheels B1.

LET THE CLASS GUESS and write the guesses on the board: mass of the robot, average power in watts, cost of the parts. We compare in E4.1 (18.6 kg, 26 watts, 1,920 euros).

The robot is our own model and the hospital is invented. Real robots for this job exist. They are larger and carry certified safety scanners.`,
  );
  await D.fit(s, A + 'E4_opening_exploded.png', 0.6, 1.35, 5.3, 5.2, 'The courier in pieces: cooling box, shelf, camera, computer, battery, laser scanner, motor board, four motors, four wheels');
  H.rows(
    s,
    [
      ['Cooling box', 'The load: blood samples, 5 kg', X.G],
      ['Camera, laser scanner', 'See people, walls and doors', X.S],
      ['Computer', 'Finds the way, recognises people', X.T],
      ['Battery', '24 volts, 480 watt-hours', AMB],
      ['Motor board', 'Turns commands into current', X.OK],
      ['Four motors with gears', 'Push the robot, also up a ramp', X.A],
    ],
    6.2,
    1.35,
    6.53,
    0.74,
    0.1,
    2.95,
    { f1: 18, f2: 16.5 },
  );

  s = D.slide(
    'Title only',
    'What the hospital wants',
    null,
    `SIX WISHES (3 min)
Read the six wishes aloud, as a customer would say them. Ask: "Can we build this now?" Many will say yes. Then ask: "How fast is fast? How long is all day?" After a minute it is clear that we cannot even begin.
Do not answer yet. On the next slides each wish becomes a number and a test.`,
  );
  await D.fit(s, A + 'E4_opening_courier.png', 0.5, 1.4, 4.9, 5.1, 'The courier: a small delivery robot with four wheels, battery, computer, laser, camera and a cooling box');
  [
    ['“It must be fast.”', X.T],
    ['“It must be safe.”', X.A],
    ['“It works all day.”', X.P],
    ['“It must be light. Sometimes we have to lift it.”', X.S],
    ['“It must climb our ramp.”', X.OK],
    ['“And please, not expensive.”', X.INK],
  ].forEach((r, i) => {
    const x = 5.7 + (i % 2) * 3.58,
      y = 1.4 + Math.floor(i / 2) * 1.35;
    D.card(s, x, y, 3.45, 1.22);
    s.addShape(S.rect, { x, y: y + 0.12, w: 0.08, h: 0.98, fill: { color: r[1] }, line: { type: 'none' }, objectName: 'Marker' });
    D.txt(s, r[0], { x: x + 0.28, y, w: 3.05, h: 1.22, fontSize: 19, valign: 'middle' });
  });
  keyR(s, 'Six wishes, and not a single number. **Where do we start?**', 5.55, 0.95, 19);

  // ═════════════════════════════ E4.1
  D.section('E4.1 Requirements and budgets', 'E4.1');

  s = opener(
    'E4.1',
    'Does it fit on paper?',
    ['Before we buy a single screw, a list and a little arithmetic can tell us whether the robot is possible.'],
    'About 48 minutes',
    `TRANSITION (1 min)
Each bar is one shared resource: mass, power, time, money. The dashed line is what we are allowed to use. When one bar goes down, another one often goes up. We have to keep all of them below the line at the same time.
Ask: "Who plans the money for a month?" Rent, food, telephone: if one part grows, another one must become smaller.`,
  );
  await D.fit(s, G + 'E4_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: five glowing bars go up and down, some of them cross a dashed limit');

  s = D.slide(
    'Title only',
    'From a wish to a number that you can test',
    null,
    `REQUIREMENTS (4 min)
Cover the second and third column. Let groups of two write a number and a test for each wish. Then uncover.
A sentence with a number and a test is a REQUIREMENT. Lecture A1.1 used the form "what, where, how well, how often".

WHERE DO THE NUMBERS COME FROM?
35 seconds: a person needs 25 to 30 seconds for 30 metres (1.0 to 1.2 m/s). The robot may be a little slower.
1.4 metres: a nurse may step out of a door 1.7 m in front of the robot. 30 cm shall be left.
30 kg: two people lift it, 15 kg each.
8 hours: one working shift. At night it charges.
3,000 euros: what the hospital is willing to pay for the parts of the first robot.
Every number has a reason, and the reason is written down. Later somebody will ask.
These are the numbers of the exercise. For a real product the safe distance comes from a risk assessment (E3), not from a wish.

TYPICAL MISTAKES
"As light as possible": when are you finished?
"It uses lithium batteries": this is a solution, not a requirement.
"100% safe": cannot be tested.

WHAT EACH TEST STILL NEEDS: the load (5 kg), the route, a battery that is not new, and how many runs must be good. "One working day" means here: half of the time driving, half of the time waiting, as in the power budget. A form for this: E4.G10.
ASK: "Which wish is missing in the table?" The samples must stay cold. The hospital forgot to say it, and we meet it again in E4.5.`,
  );
  D.table(
    s,
    [
      ['The wish', 'The number', 'The test'],
      ['It must be **fast**', '30 metres in at most **35 seconds**', 'Stopwatch: ten trips, all in time'],
      ['It must be **safe**', 'It stands after at most **1.4 metres**', 'A dummy steps out of a door'],
      ['It works **all day**', '**8 hours** with one charge', 'One working day, 20% must be left'],
      ['It must be **light**', 'At most **30 kilograms**, without box', 'A scale'],
      ['It climbs **our ramp**', '5°, with 5 kg, **from a standstill**', 'The ramp itself'],
      ['**Not expensive**', 'Parts for at most **3,000 euros**', 'The invoices'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 4.9, 4.03], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'With a number and a test, a wish becomes a **requirement**.', 5.85, 0.75);
  D.deeper(s, 'E4.G10', 'How to test and report');

  s = D.slide(
    'Text left',
    'The mass budget: everything has a weight',
    [
      'A **budget** is a limit that all parts share. Write down every part, add up, and compare with the limit.',
      'Our courier comes to **18.6 kilograms**. Allowed are 30.',
      'Look at the small bars. The computer weighs almost nothing. But cables, plugs and screws weigh **1.2 kilograms**, and beginners forget them.',
      'At first the numbers are guesses. When a part arrives, put it on the scale and **replace the guess**.',
    ],
    `THE MASS LIST (3 min)
Go through the chart from top to bottom. The sum: 6.0 + 3.8 + 2.4 + 2.2 + 2.0 + 1.2 + 0.7 + 0.3 = 18.6 kg. 18.6 / 30 = 62%.

DEMONSTRATION without equipment: let the class estimate the mass of a school bag, then weigh it, or compare with 1-litre bottles of water.

EACH PART GETS ITS OWN LIMIT, and one person is responsible for it. If only the sum has a limit, everybody takes a little more and the last one has to save everything.

ASK: "Which part would you make lighter first?" The frame. 10% less frame saves 600 grams. Half of the computer saves 150 grams.

LINK TO PROGRAMMING: memory in an embedded program works in the same way. Each module has its share, and the linker shows the sum.

The masses are the example values of the exercise. They are plausible for a robot of this size, but not measured.`,
  );
  bar(
    s,
    ['Frame', 'Battery', 'Wheels, bumpers', 'Cover', 'Motors, gears', 'Cables, plugs, screws', 'Laser, camera, router', 'Computer'],
    [6.0, 3.8, 2.4, 2.2, 2.0, 1.2, 0.7, 0.3],
    5.7,
    1.35,
    7.03,
    3.95,
    { title: 'Mass of the courier (kg)', colors: [HX.g, HX.p, HX.g, HX.g, HX.a, HX.i, HX.s, HX.t], fmt: '0.0', max: 7 },
  );
  big(s, 5.7, 5.4, 3.42, '18.6 kg', 'the sum of all parts', X.INK, 1.15);
  big(s, 9.31, 5.4, 3.42, '62%', 'of the allowed 30 kg', X.OK, 1.15);

  s = D.slide(
    'Text left',
    'The power budget: what empties the battery?',
    [
      '**Power**, in watts, says how quickly a part uses energy. Some parts work all the time, others only sometimes.',
      'The motors need 11.1 watts while driving. The courier drives half of the day, so the average is **5.55 watts**.',
      'The electronics need **20 watts** all day long. Here, seeing and thinking cost more than driving.',
      'Average power times hours is **energy**: 25.55 W × 8 h = 204 watt-hours (Wh).',
    ],
    `THE POWER LIST (4 min)
MOTORS, calculated on the board: rolling resistance 2% of the weight: 0.02 x 23.6 kg x 9.81 = 4.6 newtons. Times 1.2 m/s = 5.6 watts at the wheel. Half of the energy is lost in motor and gear: 11.1 watts from the battery. Half of the day: 5.55 watts.
SUM: 3 + 2 + 3 + 4 + 8 + 5.55 = 25.55 watts. Times 8 hours = 204 Wh.
WHERE IS IT MEASURED? All values in the table are measured at the battery. So the losses of the voltage converters are already inside.
BATTERY: 480 Wh are printed on it. We plan with 80%, because a battery gets old and should not be emptied completely (A5): 384 Wh. That is enough for 15 hours.

WHAT IS MISSING? The ramp and the starts. In the simulation of the exercise we got 219 Wh, 7% more than the 204 of the list. It is good enough for a decision.

ASK: "How would you save energy?" Many say: drive slower. Then show the table: driving is about a fifth of the energy. Switching off the router and the camera while waiting saves more. Then the robot must know that this silence is planned, and before it drives again it checks that new pictures arrive (watchdog on slide 23).

A robot arm or a humanoid has a different list. Make the list before you optimise. Programmers know this rule from the profiler: first measure, then optimise.`,
  );
  D.table(
    s,
    [
      ['Part', 'Works', 'Average'],
      ['Laser scanner', 'always', '3 W'],
      ['Camera', 'always', '2 W'],
      ['Router (radio)', 'always', '3 W'],
      ['Motor board, small things', 'always', '4 W'],
      ['Computer', 'always', '8 W'],
      ['Motors: 11.1 W while driving', 'half of the day', '5.55 W'],
      ['**Sum**', '', '**25.55 W**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.7, 1.93, 1.4], fs: 16.5, rowH: [0.44, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46, 0.5], align: ['left', 'left', 'right'] },
  );
  big(s, 5.7, 5.35, 3.42, '204 Wh', 'needed for 8 hours', X.INK, 1.2);
  big(s, 9.31, 5.35, 3.42, '384 Wh', 'usable (80% of the battery)', X.OK, 1.2);

  s = D.slide(
    'Text left',
    'The time budget: from the picture to the brake',
    [
      'A person steps out of a door. The courier drives 1.2 metres per second. When does it stand?',
      '[[t|Reaction:]] the camera takes a new picture, the neural network finishes the old one, then it looks at the **newest** one, then the brakes answer. Together **263 milliseconds**. In this time the robot rolls on: 0.32 metres.',
      '[[a|Braking]] needs another 0.72 metres.',
      'Together **1.04 metres**. This is the **stopping distance**. Allowed are 1.40.',
    ],
    `REACTION AND BRAKING (4 min)
The animation runs slower than reality in the first part, so that the four pieces can be seen.
THE CHAIN, worst case: the person steps out right after a picture was taken. Then 33 ms until the next picture is there, 80 ms because the network is still busy with the old picture, 80 ms for the new picture, 70 ms for messages and brakes. Sum 263 ms.
THE NEWEST PICTURE: the camera sends 30 pictures per second, the network can look at 12. So the program must throw pictures away and always take the newest one. If all pictures wait in a queue, the queue grows, and the robot looks farther and farther into the past.
The sum holds for this arrangement and these values. On a real robot, measure from the lamp to the brake.
REACTION WAY: 1.2 m/s x 0.263 s = 0.32 m.
BRAKING WAY: v²/(2a) = 1.44 / 2 = 0.72 m, with a brake of 1 m/s².
Sum 1.04 m, 74% of the limit. STOPPING DISTANCE is the word of E3.1. The exercise calls this budget "way until it stands".
A SLOWER NETWORK COSTS TWICE: if it needs 0.1 s longer for each picture, the worst case grows by 0.2 s and 24 cm, because the robot waits for two pictures.
TWO DIFFERENT GROWTHS: twice as fast means twice the reaction way, but four times the braking way.
In the exercise we measured 1.00 m in the simulator.
How old a decision may be: lecture C6.3.
ASK: "Which of the four pieces can a programmer make shorter?" The two pieces of the network. This becomes important soon.`,
  );
  await H.fig(s, G + 'E4_topic1_stop.gif', 'Animation: the courier rolls 0.32 m while it reacts and 0.72 m while it brakes, together 1.04 m of the allowed 1.40 m', {
    key: 'Time is a budget too: at 1.2 m/s, **0.1 seconds more reaction cost 12 centimetres.**',
  });

  s = D.slide(
    'Text left',
    'Never plan a full computer',
    [
      'The computer has a time budget as well. In our example it must finish six tasks **every 50 milliseconds**. This is one round.',
      'But a task does not always take the same time. **Load** means: how much of the round do the tasks need on average?',
      'We simulated 200,000 rounds. At a load of 60%, 1 round in 100 comes too late. At 80% it is already **13 in 100**.',
      'So plan with a computer that is about half full.',
    ],
    `LOAD (4 min)
THE CHART: six tasks share a round of 50 ms. Each task has a random duration, on average the planned one, sometimes twice as long. The bars show how often the sum is larger than 50 ms.
50% load: 0.1% late. 60%: 1.0%. 70%: 4.6%. 80%: 13.1%. 90%: 27.5%.
This is a simulation with our own assumption about the spread. Other tasks give other numbers. The rise towards a full computer stays.

A PUBLISHED RULE: NASA Goddard asks for 50% free computing time early in a project and 30% free at launch (NASA Software Engineering Handbook).

EVERYDAY PICTURE: a doctor has a patient every 10 minutes and needs 9 minutes on average. After two hours the waiting room is full.

ASK: "Why is it worse to be late sometimes than to be slow always?" A constant delay can be planned. A rare one appears on the day of the demonstration.

FOR MACHINE LEARNING: report the time that 99% of the pictures need, not only the average. More in E4.G1.`,
  );
  bar(
    s,
    J.load.x.map((v) => v + '%'),
    J.load.y.map((v) => +v.toFixed(1)),
    5.7,
    1.35,
    7.03,
    4.35,
    { col: true, title: 'Rounds that come too late (of 100)', xt: 'Load of the computer', colors: J.load.x.map((v) => (+v <= 60 ? HX.k : +v <= 70 ? HX.p : HX.a)), fmt: '0.0', gap: 35 },
  );
  keyR(s, 'NASA Goddard asks for **50% free** computing time early in a project, and 30% at launch.', 5.8, 0.75, 17);
  src(s, 'Own simulation. The rule: ' + D.cite('nasa_margins') + ', Software Engineering Handbook.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Title only',
    'Six budgets on one page',
    null,
    `THE WHOLE LIST (2 min)
Four lines are known from the slides before. Two are new. Calculate them on the board.
TRIP: 30 m at 1.2 m/s are 25 s. Braking and starting again costs 2.4 s: the robot does it for the nurse and at the end, and each time it loses v / a = 1.2 s. We plan 5 s of waiting for a person who crosses. Sum 32.4 s. 32.4 / 35 = 93%.
PUSH: the force that the wheels must bring on the ramp. The full robot has 18.6 + 5 = 23.6 kg. 23.6 x 9.81 x (sin 5° + 0.02) = 24.8 N. The first part lifts the robot, the 0.02 is the rolling resistance. The small motors give 28 N. 24.8 / 28 = 89%. This is the force for driving up with a steady speed. The 3.2 N that are left speed the robot up, with 3.2 / 23.6 = 0.13 m/s².
PRICE: the parts list comes in E4.3.
USED: what the robot needs, divided by what is allowed. 100% is the limit.
ASK: "Which budget is the most dangerous one?" Trip and push: there is little left. If the full robot is heavier than 26.6 kg, it cannot drive up the ramp any more. This is a reserve of 3 kg.`,
  );
  D.table(
    s,
    [
      ['Budget', 'The robot needs', 'Allowed', 'Used'],
      ['**Time** for one trip', '25 s driving + 2.4 s starts and stops + 5 s waiting = **32.4 s**', '35 s', '93%'],
      ['**Way** until it stands', '0.32 m reaction + 0.72 m braking = **1.04 m**', '1.40 m', '74%'],
      ['**Energy** for 8 hours', '25.55 W × 8 h = **204 Wh**', '384 Wh', '53%'],
      ['**Mass** without the box', '**18.6 kg**', '30 kg', '62%'],
      ['**Push** on the ramp', 'To drive up, with the box: **25 newtons**', '28 N', '89%'],
      ['**Price** of the parts', '**1,920 euros**', '3,000 euros', '64%'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 6.13, 1.7, 1.4], fs: 17.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62], align: ['left', 'left', 'right', 'right'] },
  );
  key(s, 'Used = what the robot needs ÷ what is allowed. All six stay below 100%: **the courier fits.**', 5.85, 0.75);
  src(s, 'Calculated with budget.py of the exercise. Example values.', 0.6, 6.66, 9);

  s = D.slide(
    'Text left',
    'One small wish. What would you do?',
    [
      'The courier fits. Then the hospital has **one small wish**: it shall see people from 4 metres, not from 2.',
      'A larger neural network can do this. But on the small board it needs almost two seconds for each picture. The robot rolls **5.5 metres** before it stands. Allowed are 1.4.',
      'Look at the six bars: one budget is broken.',
      '**What would you change?** Decide with your neighbour before you turn the page.',
    ],
    `THE QUESTION (3 min)
Give the class two minutes. Collect the ideas on the board and do not judge them yet.
Typical answers: a faster computer; drive slower; a second sensor for large distances; a smaller network; talk to the hospital about the 4 metres.
The numbers: 1.92 s per picture on the small board. Reaction 0.033 + 2 x 1.92 + 0.070 = 3.94 s. Way 1.2 x 3.94 + 0.72 = 5.45 m, 389% of 1.4 m.
The white line in the long bar means that the bar is cut: 389% does not fit into the picture.
"Drive slower" is a good idea, but then the trip takes longer than 35 seconds: the trip is already at 93%.`,
  );
  await H.fig(s, A + 'E4_topic1_wish_question.png', 'Six budget bars. The way until it stands is at 389 percent, the other five are below 100 percent', { src: 'Calculated with budget.py of the exercise. Example values.' });

  s = D.slide(
    'Text left',
    'Each repair breaks another budget',
    [
      '**A fast desktop PC?** The network is quick again. But energy, push and price break.',
      '**An extra battery and strong motors?** Now the robot is too heavy, far too expensive, and the energy is still not enough.',
      '**Start again:** make the network smaller. This is called **compression**: a third of the work, and it still sees 4.2 metres. A robot computer with 25 watts is enough for it.',
      'All six budgets hold. The key was the **software**.',
    ],
    `THE CENTRE OF THE LECTURE (5 min)
Let the animation run once without words. Then go through the five states slowly. All values come from budget.py.
TODAY: all budgets below 100%.
WISH: way 389%.
REPAIR 1: desktop PC, 180 W, 6 kg, 1,500 euros. Energy for 8 hours 1,591 Wh, usable are 384: 414%. Push on the ramp 110%, price 111%.
REPAIR 2: extra battery (14.5 kg) and strong motors. Energy still 105%, mass 121%, price 150%.
START AGAIN: the compressed network needs a third of the work and runs on the robot computer in 0.107 s. It sees 4.2 instead of 4.5 metres. How compression works: lecture D4.

HOW MANY SOLUTIONS ARE THERE? The exercise knows 96 combinations of parts. We tried all of them with speeds from 0.8 to 1.6 m/s in steps of 0.1: 9 fulfil today's wishes. After the small wish 2 are left, and they differ only in the motor.
WITH ANY SPEED it is 11 and 4. The two extra designs keep the excellent network, on the robot computer, at 1.08 m/s. They fit with almost no reserve: trip 99.8%, way 99.0%. If the network becomes 3% slower, no speed keeps both limits any more. So we do not count them as a solution. A quick student may find them: well done.

FOR AI STUDENTS: the largest network is not automatically the best one for a robot. The choice of the network decides about battery, motors, mass and cost.`,
  );
  await H.fig(s, G + 'E4_topic1_wish.gif', 'Animation: six budget bars, a larger network and a desktop PC push them over the limit, a compressed network brings them back', {
    src: 'Calculated with budget.py of the exercise. Example values.',
  });

  s = D.slide(
    'Text left',
    'Why it spirals: every part must be carried',
    [
      'A robot that **walks** starts with 10 kilograms of load and electronics. How heavy will it be?',
      'It needs legs, motors and a battery. They have a mass too, so the motors must be stronger and the battery bigger. Then everything is heavier again.',
      'We calculate round after round. For 4 hours of walking the mass settles at **20 kilograms**.',
      'For 18 hours it grows in every round and **does not settle**: each larger battery has to be carried too.',
    ],
    `THE DESIGN SPIRAL (4 min)
Run the animation twice. Left and right start with the same 10 kg.
ASSUMPTIONS (example values): frame and motors are 35% of the total mass. Walking needs 4 watts per kilogram. A battery gives 104 usable watt-hours per kilogram.
ONE ROUND ON THE BOARD for 4 hours: start 10. Motors 0.35 x 10 = 3.5, battery 4 x 4 / 104 x 10 = 1.5. New total 15.0. Next round: 10 + 0.35 x 15 + 0.154 x 15 = 17.6. Then 18.9, 19.5, 19.8, 20.0, in the end 20.2.
The picture stops after ten rounds. For 18 hours it shows 136 kg there, and the next round is larger.
FOR COMPUTER SCIENTISTS: this is a fixed-point iteration. It converges if the factor is smaller than 1. The formula is in E4.G1.
A rolling robot has the same spiral, but a weak one. See the next slide.`,
  );
  await H.fig(s, G + 'E4_topic1_spiral.gif', 'Animation: the mass of a walking robot settles at 20 kg for 4 hours and grows without end for 18 hours', {
    key: 'One more kilogram makes other parts heavier too.',
    src: 'Own calculation with example values, see the notes.',
  });
  D.deeper(s, 'E4.G1', 'Budgets in detail');

  s = D.slide(
    'Text left',
    'Some wishes have no solution',
    [
      'The curve of the walking robot rises towards a **wall**. Two hours are easy. Eight hours need a robot of 29 kilograms. At 17 hours our calculation has no answer any more.',
      'More money does not help. With these legs and these batteries it is impossible.',
      'On wheels the curve stays almost flat, because rolling needs little energy.',
      'So ask first: how far are we from the wall? Close to it, change the **idea**: wheels, a charger on the way, a second robot.',
    ],
    `THE WALL (3 min)
Both curves use the same formula with different numbers (E4.G1).
Walking: 10 kg / (0.65 - 0.0385 T). The wall is at 16.9 h in this model.
Rolling: 17 kg / (0.92 - 0.00226 T).
NEAR THE WALL everything is sensitive. At 16 hours: 289 kg. With legs that need 5% less power: 153 kg. A small improvement moves the result a lot, and a small mistake does too. Both robots are useless in a corridor.
READ VALUES together: walking 2 h: 17.4 kg, 4 h: 20.2, 8 h: 29.2, 12 h: 53, 16 h: 289. Rolling: 18.6 kg at 2 h and 19.2 kg at 16 h. The chart ends at 100 kg.

ASK: "A company promises a walking robot with 24 hours of battery life. What do you ask?" Does it walk all the time? Does it change its battery? How much does it carry?

THREE WAYS OUT
1. Less power per kilogram (better gait, wheels, standing without power).
2. More energy per kilogram (better batteries).
3. Another concept: swap the battery, charge on the way, two robots that take turns.

The numbers are examples. Lecture B1 has measured values for cars, people, dogs and drones.`,
  );
  lines(
    s,
    J.sp.t,
    [
      ['Walks', J.sp.walk.filter((v) => v <= 100), 'a'],
      ['Rolls', J.sp.roll, 's'],
    ],
    5.7,
    1.35,
    7.03,
    4.0,
    {
      title: 'Total mass of the robot (kg)',
      xt: 'Hours of work with one charge',
      xu: 2,
      x1: 16,
      xf: '0',
      lo: 0,
      hi: 100,
      unit: 20,
      alt: 'Line chart: the mass of the walking robot rises steeply towards 17 hours, the rolling robot stays at 19 kg',
    },
  );
  big(s, 5.7, 5.4, 2.25, '29 kg', 'walks for 8 hours', X.A, 1.1);
  big(s, 8.09, 5.4, 2.25, '19 kg', 'rolls for 8 hours', X.S, 1.1);
  big(s, 10.48, 5.4, 2.25, '17 h', 'the wall for walking', X.INK, 1.1);
  src(s, 'Own calculation with example values.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Why first estimates are too low',
    [
      'Our list says 18.6 kilograms. Will the finished robot weigh that?',
      'We let the computer build 40,000 couriers with **small surprises**: a part is a little heavier than in the catalogue, a bracket is added, something was forgotten.',
      'The typical one weighs **21 kilograms**. Only 4 of 100 stay below the estimate.',
      'So add a **margin** on purpose, as a separate line in the list. With 30% on top, only 4 of 100 couriers are heavier.',
    ],
    `MARGIN (4 min)
THE SIMULATION: every part becomes typically 8% heavier, with a random spread of 16%, and on average 0.9 kg of forgotten things are added. These are our assumptions, not measurements. Other assumptions give other numbers. Errors that all point in the same direction do not cancel.

THE CHART: each bar covers 0.4 kg. The green bars end at 18.6 kg, the orange ones begin at 24.2 kg. The highest bar holds 10 of 100 couriers.
RESULTS: typical result (median) 21.2 kg. How many are above the estimate plus margin: without margin 96%, with 10% margin 68%, with 20% margin 24%, with 30% margin 4%.

HOW MUCH MARGIN? A habit of ours for student projects: 30% while everything is an idea, 15% when the parts are chosen, 5% when they are weighed.

THREE RULES
1. The margin is written in the list as its own line, and it has an owner.
2. Do not hide private margins. If everybody adds 20% secretly, the robot becomes too heavy.
3. Using the margin is no failure. That is what it is for.

ASK: "Where does the same thing happen with time?" In project plans.
There are two ways to count a margin (percent of the estimate, or percent of the limit): E4.G1.`,
  );
  bar(
    s,
    J.mc.mid.map((v) => (v % 2 ? ' ' : String(v))),
    J.mc.y,
    5.7,
    1.35,
    7.03,
    3.85,
    { col: true, title: '40,000 simulated couriers with small surprises', xt: 'Mass of the finished robot (kg)', colors: J.mc.e.map((v) => (v < 18.6 ? HX.k : v < 24.2 ? HX.p : HX.a)), values: false, gap: 12, alt: 'Most robots weigh between 19 and 24 kg, the estimate was 18.6 kg' },
  );
  big(s, 5.7, 5.3, 2.25, '18.6 kg', 'the estimate', X.OK, 1.2);
  big(s, 8.09, 5.3, 2.25, '21.2 kg', 'the typical result', AMB, 1.2);
  big(s, 10.48, 5.3, 2.25, '24.2 kg', 'estimate + 30%', X.A, 1.2);
  src(s, 'Own simulation with our own assumptions, see the notes.', 5.7, 6.62, 7.03);
  D.deeper(s, 'E4.G1', 'Budgets in detail');

  s = D.slide(
    'Text top',
    'Your turn: change one thing',
    ['The hospital calls again with four small ideas. **Which budgets change? Does one of them break?** Work in pairs, five minutes, rough numbers are enough.'],
    `CLASS EXERCISE (6 min)
Let the pairs decide for each idea: which bars move, and up or down? Exact numbers are not needed. The next slide has the answers.
HINTS, only if asked
Push on the ramp: total mass x 9.81 x (sin 5° + 0.02). Today 23.6 kg need 25 N, the motors give 28 N.
Everything that is not named stays as it is, for example the price in D.
Braking way: v²/2 with a brake of 1 m/s².
Two pictures for one network: it looks at them one after the other.`,
  );
  four(
    s,
    [
      ['A', 'A box with 10 kg', 'Two departments send samples together. The box weighs 10 kg, not 5.', X.P],
      ['B', 'A camera at the back', '0.2 kg, 160 euros, 2 watts. The network must look at a second picture.', X.S],
      ['C', 'Twice as fast', '“The motors can turn faster, so why not?” 2.4 m/s, not 1.2.', X.A],
      ['D', 'A cover of steel', 'It lasts longer. The robot becomes 6 kg heavier.', X.T],
    ],
    2.35,
    1.58,
    1.72,
  );
  key(s, '**Today:**  trip 93%   ·   way 74%   ·   energy 53%   ·   mass 62%   ·   push 89%   ·   price 64%', 5.9, 0.7, 18);

  s = D.slide(
    'Title only',
    'Three of the four ideas break a budget',
    null,
    `ANSWERS (3 min), calculated with the formulas of budget.py
A. BOX WITH 10 KG: total 28.6 kg. Push on the ramp 30 N, allowed 28 N: 107%. Energy 214 Wh, 56%. The mass "without the box" stays 62%. A student may ask: "Will the frame carry it?" That is not in our budgets. Write it down as a new requirement.
B. SECOND CAMERA: the network looks at two pictures, one after the other: reaction 0.42 s, way 1.23 m, 88%. Energy 221 Wh, 58%. Mass 18.8 kg, 63%. Price 2,080 euros, 69%. The push stays at 89%. Everything holds.
C. TWICE AS FAST: trip 22 s, 64%. But the way is 0.63 + 2.88 = 3.51 m, 251%. Energy 249 Wh, 65%.
D. STEEL COVER: mass 24.6 kg, 82%. Push 31 N, 111%. Rolling needs more energy too: 216 Wh, 56%. The cover does not touch the motors, and still the motors are too weak.
Ask at the end: "Who must be in the room when somebody changes the cover?" The person who is responsible for the motors.`,
  );
  D.table(
    s,
    [
      ['Idea', 'What moves', 'Result'],
      ['**A**  Box with 10 kg', 'Push 89 → **107%**, energy 53 → 56%', { t: 'It cannot drive up the ramp', color: X.W, fill: X.A }],
      ['**B**  Camera at the back', 'Way 74 → 88%, energy 53 → 58%, mass 62 → 63%, price 64 → 69%', { t: 'All six budgets hold', color: X.W, fill: X.OK }],
      ['**C**  Twice as fast', 'Trip 93 → 64%, way 74 → **251%**, energy 53 → 65%', { t: 'It stops after 3.5 metres', color: X.W, fill: X.A }],
      ['**D**  Cover of steel', 'Mass 62 → 82%, push 89 → **111%**, energy 53 → 56%', { t: 'It cannot drive up the ramp', color: X.W, fill: X.A }],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.1, 5.6, 3.43], fs: 18, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  key(s, 'Two ideas break the **ramp**, and the hospital never mentioned the ramp. A budget list shows such connections in a minute.', 5.65, 0.9);
};
