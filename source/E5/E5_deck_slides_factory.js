// E5.2 in the factory: cells, money, humanoids, when a robot is the wrong answer, the whole life
module.exports = async (H, U) => {
  const { D, X, A, G, md, W, src, opener } = H;
  const { AMB, key, cards, steps } = U;
  let s;
  D.section('E5.2 In the factory', 'E5.2');

  s = opener(
    'E5.2',
    'In the factory',
    ['Robots have worked here for more than sixty years. They do the same movement well, thousands of times. The hard part is the next product.'],
    'About 40 minutes',
    `TRANSITION (1 min)
An arm takes parts from one belt and puts them on another. This task is as old as the industrial robot. The first one started in 1961 in a plant of General Motors in Trenton, New Jersey. It took hot metal parts out of a casting machine (IEEE Spectrum).
Ask: "What must change here if a different part arrives tomorrow?" The gripper, the positions, perhaps the camera, the program, the safety check. This change is the subject of the topic.`,
  );
  await D.fit(s, G + 'E5_slide14_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot arm moves boxes from one conveyor belt to another');

  s = D.slide(
    'Text left',
    'An arm alone is not yet a robot cell',
    [
      'A company does not buy an arm. It buys a **robot cell**: a workplace that does one complete job.',
      '**1** the arm, **2** a gripper that fits the part, **3** a belt that brings the parts, **4** a camera that finds them, **5** the control cabinet, **6** a sensor that stops the arm when somebody comes too close, **7** people who plan, program and repair it.',
      'So the price of the arm is only one part of the bill. Much of the work is to fit everything together. A person or company that does this is called an **integrator**.',
    ],
    `THE CELL (3 min)
Show the picture first and cover the text. Ask: "What do you need besides the arm?" Let the class name the parts, then show the numbers.
The slide does not give a share for each part, because it differs from cell to cell and we have no source for a general number.
6 is a laser scanner that watches the floor (E3.1: keep a distance, stop in time).
For computer engineers: 4, 5 and 7 are your part. A new product often means a new gripper, new positions and new tests, and the arm stays the same.
The complete design of a cell is in B2.4 and B2.6.`,
  );
  await H.fig(s, A + 'E5_topic2_cell.png', 'Drawing of a robot cell with seven numbered parts: arm, gripper, belt, camera, control cabinet, floor scanner and a person', {
    key: 'You pay for a **finished job**. The arm is one part of it.',
  });

  s = D.slide(
    'Text left',
    'When does a robot pay?',
    [
      'Compare three ways to make the same product. All prices are an example.',
      '**By hand** every piece costs the same: 2.00 euros.',
      'A **special machine** costs 300,000 euros first, and then almost nothing for each piece.',
      'The **robot** lies between them: 20,000 euros for the gripper and the program of this product, then 0.40 euros for each piece.',
      'So the robot is the cheapest way for a **middle number** of equal pieces: the teal area.',
    ],
    `COST OF ONE PIECE (3 min)
Watch the teal area. It shows where the robot is the cheapest way. When the cost for a new product falls from 20,000 to 5,000 euros, the area grows to the left: small series become possible.
EXAMPLE PRICES, no real company. Special machine: 300,000 euros once, 0.05 euros per piece.
Both axes are logarithmic: each step is ten times more. On normal axes the crossings would not be visible.
Ask: "Which number can a computer engineer change?" The 20,000. Faster programming, demonstrations (D2), language (D3), simulation (C2) and ready-made building blocks (C1) all work on this number.
Tests cost money too. If a learned program needs tests for 15,000 euros, the advantage is gone.`,
  );
  await H.fig(s, G + 'E5_topic2_pay.gif', 'Animation: cost of one piece by hand, with a robot and with a special machine; when the robot is cheaper to set up, the crossing moves to fewer pieces', {
    key: 'Cheaper to set up means: the robot pays **for fewer pieces**.',
  });

  s = D.slide(
    'Title only',
    'From how many pieces on is the robot cheaper?',
    null,
    `CALCULATE TOGETHER (3 min)
Write it on the board: 20,000 / N + 0.40 = 2.00. The first part is the share of the 20,000 euros that every piece carries. Solve for N: 20,000 / 1.60 = 12,500.
With 5,000 euros instead of 20,000: 5,000 / 1.60 = 3,125 pieces.
Robot against the special machine: 280,000 / 0.35 = 800,000 pieces.
CHECK ONE CELL of the table with the class: robot, 1,000 pieces: 20,000 / 1,000 = 20.00, plus 0.40 = 20.40 euros.
A usual mistake: people compare only 0.40 with 2.00 and forget the 20,000.`,
  );
  H.formula(s, 'E5_eq_pay', '**N**: number of pieces from which on the robot is cheaper\n[[s|20,000 €]]: gripper and program for this product\n**2.00 €** by hand, [[a|0.40 €]] with the robot, for each piece', 0.6, 1.35, 12.13, 1.6, { split: 6.2, fs: 26, size: 17 });
  D.table(
    s,
    [
      ['Cost of one piece', '1,000 pieces', '50,000 pieces', '1,000,000 pieces'],
      ['**By hand**', { t: '**2.00 €**', fill: 'D3EDE0' }, '2.00 €', '2.00 €'],
      ['**With the robot**', '20.40 €', { t: '**0.80 €**', fill: 'D3EDE0' }, '0.42 €'],
      ['**With a special machine**', '300.05 €', '6.05 €', { t: '**0.35 €**', fill: 'D3EDE0' }],
    ],
    { x: 0.6, y: 3.2, w: 12.13, colW: [3.73, 2.8, 2.8, 2.8], fs: 19, rowH: [0.5, 0.6, 0.6, 0.6], align: ['left', 'center', 'center', 'center'] },
  );
  key(s, 'Few pieces: a person. Many: a robot. A million: a special machine. **The green cells show the cheapest way.**', 5.8, 0.8);

  s = D.slide(
    'Title only',
    'And if the numbers in the plan are wrong?',
    null,
    `PAY-BACK (3 min)
Pay-back time: the time until the savings are as large as the price (A1.4). The first case is the cell of A1.4: price 100,000 euros, saving 50,000 per year, service 8,000 per year.
CALCULATE: 100 / (50 - 8) = 2.4 years. 130 / (42 - 10) = 4.1. 130 / (25 - 10) = 8.7.
In the third case the product changes before the robot has earned its price. This happens: a cell is planned for five years, and after three years nobody buys the product any more.
A HABIT for every plan: calculate a good, a middle and a bad case. If only the good case pays, wait.
All numbers are examples. E5.G4 calculates with 200,000 possible futures.`,
  );
  D.txt(s, '**Pay-back time** = price ÷ (saving per year − service per year). The same robot cell, three stories, in thousand euros:', { x: 0.6, y: 1.3, w: 12.1, h: 0.4, fontSize: 18 });
  {
    const L = [
      ['As planned', 'Price 100, saving 50, service 8', '100 ÷ 42', '2.4 years', X.OK, 2.4],
      ['Late and more expensive', 'Price 130, saving 42, service 10', '130 ÷ 32', '4.1 years', AMB, 4.1],
      ['And only half of the parts', 'Price 130, saving 25, service 10', '130 ÷ 15', '8.7 years', X.A, 8.7],
    ];
    L.forEach((r, i) => {
      const y = 1.95 + i * 1.25;
      D.card(s, 0.6, y, 12.13, 1.1);
      D.txt(s, r[0], { x: 0.85, y: y + 0.14, w: 4.3, h: 0.42, fontSize: 20, bold: true, color: r[4] });
      D.txt(s, r[1], { x: 0.85, y: y + 0.6, w: 4.3, h: 0.36, fontSize: 16, color: X.G });
      D.txt(s, r[2], { x: 5.2, y, w: 1.5, h: 1.1, fontSize: 19, valign: 'middle' });
      s.addShape(H.S.rect, { x: 6.8, y: y + 0.35, w: r[5] * 0.45, h: 0.4, fill: { color: r[4] }, line: { type: 'none' }, objectName: 'Bar ' + r[3], altText: r[3] });
      D.txt(s, r[3], { x: 6.95 + r[5] * 0.45, y, w: 1.7, h: 1.1, fontSize: 20, bold: true, valign: 'middle' });
    });
  }
  key(s, 'If the product is sold for only five years, the third robot never earns its price. **Calculate a bad case too.**', 5.8, 0.8);
  src(s, 'All prices are examples.', 0.6, 6.68, 5);
  D.deeper(s, 'E5.G4', 'uncertain numbers');

  s = D.slide(
    'Title only',
    'Four ways to tell a robot its new job',
    null,
    `PROGRAMMING (3 min)
TEACH IT: push the arm to a point, press "save", push it to the next point. Still very common in small companies.
SIMULATE IT: write and test the program on a computer while the real robot still works (C2.6). On the first real run the table may stand 4 millimetres to the left.
SHOW IT: a person controls the robot many times, and a network learns from it (D2.3).
SAY IT: a language model or a vision-language-action model turns words into movements (C6.6, D3). It works for some jobs in a known place. It is hard to say in advance when it will fail.
Real projects mix them: saved points for the long way, a camera for the last centimetres, a network only for the grasp.
Ask: "Which one for the same screw, 5,000 times a day?" The first.
The table gives no times, because they depend too much on the job.`,
  );
  D.table(
    s,
    [
      ['', 'How does it work?', 'Good for', 'Be careful'],
      ['**1  Teach it**', 'Move the arm by hand and save the points', 'the same part at the same place', 'nothing may move'],
      ['**2  Simulate it**', 'Write and test the program on a computer', 'large cells, no standing time', 'the real table stands a little differently'],
      ['**3  Show it**', 'Do the job many times, a network learns', 'cables, cloth, bags', 'works only near the examples'],
      ['**4  Say it**', 'Describe the job in words', 'simple jobs that change often', 'hard to predict when it fails'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 4.0, 3.0, 3.03], fs: 17.5, rowH: [0.5, 0.84, 0.84, 0.84, 0.84] },
  );
  key(s, 'If three saved points are enough, do not use a network.', 5.6, 0.85, 20);

  s = D.slide(
    'Title only',
    'Humanoids: what was counted, and what companies say',
    null,
    `HUMANOIDS (3 min)
A humanoid is a robot with the shape of a person. The idea behind it: stairs, doors and tools are made for human bodies.
COUNTED: the International Federation of Robotics counts almost 6,900 humanoids of at least 140 centimetres sold in 2025, and 603,307 industrial robots. 603,307 / 6,900 = 87.
SAID: these are statements of companies, not checked by us. Figure wrote on 15 March 2025 that its first line is capable of making up to 12,000 humanoids per year. This is a capacity: the number they could make. How many are made and sold is another question.
Siemens and Humanoid reported on 16 April 2026 a test in the electronics factory in Erlangen: 60 containers per hour, more than 8 hours, more than 90% of the attempts successful. The robot of this test drives on wheels.
Teach the difference between four words: announced, able to make, sold, at work every day.
There is no forecast on this slide, because forecasts of makers are part of their advertising.`,
  );
  {
    D.card(s, 0.6, 1.35, 5.95, 4.25);
    D.txt(s, 'Counted: sold in 2025', { x: 0.85, y: 1.5, w: 5.4, h: 0.4, fontSize: 20, bold: true, color: X.S });
    for (let i = 0; i < 88; i++) {
      const c = i % 15,
        r = Math.floor(i / 15);
      D.dot(s, 0.9 + c * 0.362, 2.12 + r * 0.362, 0.26, i ? X.G : X.A, '', { name: i ? 'Factory robot' : 'Humanoid' });
    }
    D.txt(s, ['[[a|1 humanoid]] (almost 6,900 in the world)', '**87 factory robots** (603,307 in the world)'], { x: 0.85, y: 4.45, w: 5.5, h: 1.05, fontSize: 18, paraSpaceAfter: 6 });
    D.card(s, 6.78, 1.35, 5.95, 4.25);
    D.txt(s, 'Said: statements of companies', { x: 7.03, y: 1.5, w: 5.4, h: 0.4, fontSize: 20, bold: true, color: X.T });
    D.txt(
      s,
      [
        '**Figure, March 2025:** our first line is capable of making up to 12,000 humanoids per year.',
        '**Siemens and Humanoid, April 2026:** in a factory test a robot moved 60 containers per hour for more than 8 hours. More than 90% of the attempts worked.',
      ],
      { x: 7.03, y: 2.1, w: 5.45, h: 3.4, fontSize: 18, paraSpaceAfter: 14 },
    );
  }
  key(s, '“Can make” is not “has sold”, and a test is not daily work. **Ask which of them a number describes.**', 5.78, 0.75);
  src(s, `Counted: ${D.cite('ifr2026press')}, ${D.cite('ifr2026industrial')}; own division. Said: ${D.cite('figure2025')}, ${D.cite('siemens2026humanoid')}.`, 0.6, 6.62);

  s = D.slide(
    'Title only',
    'Four questions for every robot video',
    null,
    `READ A VIDEO (2 min)
1. Teleoperation means that a person controls the robot from outside. It is a useful way to work, and a fair video says it.
2. One good run says little. Out of how many? D2.9 shows how to count.
3. Look for "4x" in a corner of the picture.
4. The comparison is often missing: the same job, done by a belt or a small arm.
HOMEWORK: choose one video and answer the four questions in writing. "The video does not say it" is a good answer too.
The questions work for every robot, not only for humanoids.`,
  );
  steps(
    s,
    [
      ['1', 'Who controls it?', 'Its own program, or a person with a headset in the next room?', X.T],
      ['2', 'How often did it work?', 'One good run, out of how many attempts?', X.S],
      ['3', 'Is this the real speed?', 'Many videos run four or ten times faster than the robot.', AMB],
      ['4', 'Compared with what?', 'Would a belt or a simple arm do the same job?', X.A],
    ],
    0.6,
    1.35,
    12.13,
    1.0,
    0.14,
    4.6,
    { f1: 21, f2: 18.5 },
  );
  key(s, 'If the video does not answer a question, write down: **unknown**. That is a result too.', 5.95, 0.65);

  s = D.slide(
    'Title only',
    '400 boxes a day: which way would you choose?',
    null,
    `PREDICT FIRST (3 min)
A small company brings 400 small boxes per day from a shelf to a packing table, 30 metres away. Work on 250 days per year, plan for five years, one hour of work costs 25 euros.
Four ways: a mobile robot arm for 120,000 euros and 12,000 euros of service per year; a conveyor belt for 25,000 euros and 1,500 per year; a new shelf on wheels beside the table for 4,000 euros; a trolley for ten boxes, 400 euros.
Groups of three, two minutes: "Order them from cheap to expensive over five years. And what else matters besides money?"
Everything is invented for this slide, but the calculation is complete. It comes on the next slide.`,
  );
  await D.fit(s, A + 'E5_topic2_ways.png', 0.6, 1.35, 8.75, 4.43, 'Four drawings: a mobile arm, a conveyor belt, a shelf that was moved beside the table, a person with a trolley');
  D.card(s, 9.6, 1.35, 3.13, 4.43);
  D.txt(
    s,
    ['**The job**', '400 small boxes a day, from a shelf to a table, 30 metres away.', '250 days a year, for five years.', 'One hour of work costs 25 euros.', '[[g|Example, all numbers are invented.]]'],
    { x: 9.82, y: 1.5, w: 2.75, h: 4.15, fontSize: 17, paraSpaceAfter: 9 },
  );
  key(s, '**Your guess:** which way is the cheapest over five years, and which is the most expensive?', 5.95, 0.75);

  s = D.slide(
    'Title only',
    'Here the robot is the wrong answer',
    null,
    `RESULT (3 min)
Go through one line: trolley, 40 rounds of 1 minute walking plus 400 x 6 seconds to pick up and put down = 80 minutes per day. 80 min x 250 days x 5 years x 25 euros per hour = 41,667 euros, plus 400 for the trolley = 42,067.
Compared with carrying the boxes one by one (229,000 euros, and 24 kilometres of walking per day) the robot is cheaper. Salespeople like this comparison. Compared with a trolley it is not.
WHAT WOULD CHANGE THE RESULT: heavy boxes, work at night, a dangerous place, a different way every day. Then a person pays with health, and a belt does not fit.
The person at the trolley still walks and lifts. Ask the person before you decide.
E5.G9 shows the assumptions and what happens with 1,600 boxes.`,
  );
  D.table(
    s,
    [
      ['Way', 'Work per day', 'Price', 'Five years, all costs'],
      ['**Shelf beside the table**', '30 minutes', '4,000 €', { t: '**20,000 €**', fill: 'D3EDE0' }],
      ['**Person with a trolley**', '80 minutes', '400 €', '42,000 €'],
      ['**Conveyor belt**', '40 minutes', '25,000 €', '53,000 €'],
      ['**Mobile arm**', '15 minutes', '120,000 €', '188,000 €'],
      ['For comparison: carry every box by hand', '440 minutes', '0 €', '229,000 €'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.9, 2.3, 2.1, 2.83], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6], align: ['left', 'center', 'center', 'center'] },
  );
  D.card(s, 0.6, 5.1, 5.95, 1.45);
  D.txt(s, ['**The cheapest way needs no robot.**', 'It takes away the 30 metres.'], { x: 0.85, y: 5.1, w: 5.5, h: 1.45, fontSize: 19, valign: 'middle', paraSpaceAfter: 4 });
  D.card(s, 6.78, 5.1, 5.95, 1.45);
  D.txt(s, 'Compared with carrying by hand the robot looks good. **Always compare with the best simple way.**', { x: 7.03, y: 5.1, w: 5.5, h: 1.45, fontSize: 18, valign: 'middle' });
  src(s, 'Invented example, own calculation, rounded.', 0.6, 6.6);
  D.deeper(s, 'E5.G9', 'how it was calculated');

  s = D.slide(
    'Title only',
    'Five signs that a robot is the wrong answer',
    null,
    `A CHECKLIST (2 min)
Use it before you plan a robot, also for your own project.
1. The product or the task is new every week, and the robot has to be set up each time.
2. Move the shelf, tilt the table, buy the parts in a box where they lie in order. Often the job disappears.
3. A belt, a slide, a timer, a spring.
4. If a mistake can hurt somebody and the robot cannot be tested well enough, it must wait.
5. A robot without an owner stands still after the first fault.
For each sign ask for an example from the world of the students.
The opposite list is in A1.4: dull, heavy, dangerous, far away, always the same.`,
  );
  steps(
    s,
    [
      ['1', 'The job changes all the time', 'Setting it up takes longer than the work itself.', X.S],
      ['2', 'The job could disappear', 'Move the shelf, change the package, turn the part before it arrives.', X.OK],
      ['3', 'A simple machine can do it', 'A belt, a slide or a timer has fewer parts that can break.', AMB],
      ['4', 'A mistake is too expensive', 'It could hurt somebody, and you cannot test it well enough.', X.A],
      ['5', 'It has no owner', 'If a fault comes in the third week, who repairs it?', X.T],
    ],
    0.6,
    1.35,
    12.13,
    0.85,
    0.13,
    5.0,
    { f1: 20, f2: 18 },
  );

  s = D.slide(
    'Title only',
    'The whole life of a robot',
    null,
    `FROM ORE TO SCRAP (2 min)
A robot costs the environment something before it moves for the first time, and after its last day. Engineers call the complete account a life cycle assessment.
CO2 is the usual measure: a gas that warms the climate. Other gases are converted into the same effect. Water, metals and poison are separate accounts and not on these slides.
MAKE: metal, motors with magnets, electronics, battery.
WORK: electricity, day by day. How dirty it is depends on the country.
REPAIR: a new gear costs much less than a new robot.
SECOND JOB: used arms are sold and work for years in easier jobs.
TAKE APART: aluminium, copper and steel can be melted again. For batteries the law in the EU asks for collection (A5.3).
Ask: "Where can a programmer do something?" At WORK: fewer movements, switch off while waiting. And a robot with good software and spare parts lives longer.`,
  );
  {
    const L = [
      ['Raw material', 'Metals, magnets, plastic', md.MdTerrain, X.G],
      ['Make it', 'Cast, mill, wire, assemble', md.MdPrecisionManufacturing, X.S],
      ['Work', 'Electricity, every day for years', md.MdBolt, X.A],
      ['Repair', 'A new gear, a new cable', md.MdBuild, AMB],
      ['Second job', 'Sold, and easier work', md.MdAutorenew, X.OK],
      ['Take apart', 'Melt the metal, collect the battery', md.MdRecycling, X.T],
    ];
    for (let i = 0; i < 6; i++) {
      const x = 0.6 + i * 2.045;
      D.card(s, x, 1.55, 1.9, 3.1);
      D.dot(s, x + 0.5, 1.75, 0.9, L[i][3], '');
      await D.icon(s, L[i][2], x + 0.7, 1.95, 0.5, W, L[i][0]);
      D.txt(s, L[i][0], { x: x + 0.05, y: 2.82, w: 1.8, h: 0.42, fontSize: 18, bold: true, align: 'center' });
      D.txt(s, L[i][1], { x: x + 0.12, y: 3.28, w: 1.66, h: 1.2, fontSize: 16, align: 'center' });
      if (i < 5) D.line(s, x + 1.72, 2.2, x + 2.22, 2.2, { arrow: true, w: 2.5, color: X.INK });
    }
    // back from the second job to work
    D.line(s, 9.75, 4.65, 9.75, 4.95, { w: 2.5, color: X.OK });
    D.line(s, 9.75, 4.95, 5.65, 4.95, { w: 2.5, color: X.OK });
    D.line(s, 5.65, 4.95, 5.65, 4.68, { arrow: true, w: 2.5, color: X.OK });
    D.txt(s, 'every extra year spreads the cost of making it', { x: 5.6, y: 5.0, w: 4.6, h: 0.35, fontSize: 15.5, color: X.OK, align: 'center' });
  }
  key(s, 'Each step uses material or energy. To compare two robots, add up **all steps** and divide by the **work that was done**.', 5.6, 0.95, 19);

  s = D.slide(
    'Title only',
    'One arm in numbers: making it and running it',
    null,
    `ONE MEASURED EXAMPLE (3 min)
The study: Stuhlenmiller and others, 2021, a UR5 arm. Making it: 462 kg CO2. The arm works 36,000 hours, day and night for a bit more than four years. It uses 6,913 kWh, on average 192 watts, about as much as three old light bulbs of 60 watts.
The study calculates with electricity of 0.546 kg CO2 per kWh. 6,913 x 0.546 = 3,774 kg.
Together 4,236 kg. Making it is 462 / 4,236 = 11%.
WITH OTHER ELECTRICITY (own calculation with the averages of 2025 from Ember): world 458 g per kWh, making is 13%. European Union 210 g: 24%. India 670 g: 9%.
So the cleaner the electricity, the more important it is how the robot was made and how long it lives.
A battery robot adds the battery: about 62 to 74 kg CO2 for each kWh of battery (Peiseler and others, 2024).
This is one arm in one study. The gripper, the cell and repairs are not in the 462 kg of the arm.`,
  );
  {
    const x0 = 0.85,
      wT = 11.6,
      a = (462 / 4236) * wT;
    D.card(s, 0.6, 1.35, 12.13, 2.75);
    D.txt(s, 'A small arm that works 36,000 hours, a bit more than four years without a break', { x: x0, y: 1.5, w: wT, h: 0.4, fontSize: 18, bold: true });
    s.addShape(H.S.rect, { x: x0, y: 2.1, w: a, h: 0.85, fill: { color: X.S }, line: { type: 'none' }, objectName: 'Making: 11%', altText: 'Making it: 11 percent' });
    s.addShape(H.S.rect, { x: x0 + a, y: 2.1, w: wT - a, h: 0.85, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Electricity: 89%', altText: 'Electricity: 89 percent' });
    D.txt(s, '11%', { x: x0, y: 2.1, w: a, h: 0.85, fontSize: 19, bold: true, color: X.W, align: 'center', valign: 'middle' });
    D.txt(s, '89%', { x: x0 + a, y: 2.1, w: wT - a, h: 0.85, fontSize: 24, bold: true, color: X.W, align: 'center', valign: 'middle' });
    D.txt(s, '[[s|making it: 462 kg CO₂]]', { x: x0, y: 3.1, w: 4, h: 0.4, fontSize: 18 });
    D.txt(s, '[[a|electricity: 6,913 kWh, 3,774 kg CO₂]]', { x: 5.2, y: 3.1, w: 7.25, h: 0.4, fontSize: 18, align: 'right' });
    D.txt(s, 'CO₂ here means: all gases that warm the climate, converted into carbon dioxide.', { x: x0, y: 3.6, w: wT, h: 0.35, fontSize: 14.5, color: X.G });
  }
  H.big(s, 0.6, 4.35, 3.9, '24% for making it', 'if the electricity is as clean as the average of the EU in 2025', X.S, 1.35);
  H.big(s, 4.72, 4.35, 3.9, '9% for making it', 'with the average electricity of India in 2025', X.A, 1.35);
  H.big(s, 8.84, 4.35, 3.89, '62 to 74 kg CO₂', 'for each kilowatt-hour of a new battery, if the robot has one', AMB, 1.35);
  key(s, '**Clean electricity** makes the use cheaper for the climate. Then a **long life** of the robot counts more and more.', 5.85, 0.72);
  src(s, `Arm: ${D.cite('stuhlenmiller2021')}, 0.546 kg CO₂ per kWh. Other countries: own calculation with ${D.cite('ember2026')}. Battery: ${D.cite('peiseler2024')}.`, 0.6, 6.66);

  s = D.slide(
    'Title only',
    'What does one finished task cost the climate?',
    null,
    `PER FINISHED TASK (3 min)
WHY PER TASK? A robot that stands still causes little and helps with nothing. Only the cost for each finished job can be compared.
The task of the study: move a part of 2 kilograms, 6 seconds. In 36,000 hours these are 21.6 million tasks. 4,236 kg / 21.6 million = 0.20 g for each.
OUR EXTENSION, own calculation: the same arm in a small company, 2 hours per day on 250 days, for 10 years. That is 5,000 hours and 3.0 million tasks. If it stays switched on all the time, it waits with 100 watts for 82,600 hours and uses 8,260 kWh only for waiting. 1.83 g per task. Switched off after work: 0.33 g.
1.83 / 0.33 = 5.6.
Ask: "What is the programmer's part?" A sleep mode, and a start that is quick enough so that people dare to switch it off.
Compare with other things from your own life, but look up the numbers. A gram is little; millions of tasks are not.`,
  );
  {
    const L = [
      ['Works day and night, 4 years', '21.6 million tasks', 0.2, '0.20 g', X.OK],
      ['Works 2 hours a day, 10 years, then switched off', '3.0 million tasks', 0.33, '0.33 g', X.S],
      ['The same, but always switched on', '3.0 million tasks', 1.83, '1.83 g', X.A],
    ];
    D.txt(s, 'CO₂ for one task of the arm: move a part of 2 kilograms, 6 seconds', { x: 0.6, y: 1.3, w: 12.1, h: 0.4, fontSize: 18 });
    L.forEach((r, i) => {
      const y = 1.9 + i * 1.22;
      D.card(s, 0.6, y, 12.13, 1.07);
      D.txt(s, r[0], { x: 0.85, y: y + 0.1, w: 4.6, h: 0.56, fontSize: 17, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: 0.85, y: y + 0.68, w: 4.6, h: 0.32, fontSize: 14.5, color: X.G });
      s.addShape(H.S.rect, { x: 5.7, y: y + 0.3, w: r[2] * 2.9, h: 0.46, fill: { color: r[4] }, line: { type: 'none' }, objectName: 'Bar ' + r[3], altText: r[3] + ' per task' });
      D.txt(s, r[3], { x: 5.85 + r[2] * 2.9, y, w: 1.4, h: 1.07, fontSize: 21, bold: true, color: r[4], valign: 'middle' });
    });
  }
  key(s, 'Waiting costs more than working here. **Use a robot well, or switch it off.**', 5.65, 0.85, 20);
  src(s, `First line: ${D.cite('stuhlenmiller2021')}. The other two: own calculation with the numbers of this study.`, 0.6, 6.62);
  D.deeper(s, 'E5.G5', 'the calculation');

  s = D.slide(
    'Title only',
    'Who works around a robot?',
    null,
    `PEOPLE (2 min)
Go through the cards in the order of the life of a cell.
THE OPERATOR is the most important user of your software. The operator wears gloves, it is loud, and there is little time. A bad message is "Exception in thread 4". A good one is "The gripper is empty. Is there a part in the box?" (C6.7: a good call for help.)
WHAT ABOUT THE JOBS THAT DISAPPEAR? This is a serious question. E3.3 shows four studies from different countries with different answers.
VISIT: if a factory near you shows its robots, take these questions along: What did people do here before? How long did the last change to a new product take? What is the most frequent stop? Who repairs it at three in the morning? What would you never give to a robot?`,
  );
  await cards(
    s,
    [
      ['Planner', 'Draws and simulates the cell. Does the arm reach everything?', md.MdDesignServices, X.S],
      ['Integrator', 'Brings arm, gripper, camera and control together.', md.MdHub, X.S],
      ['Programmer', 'Writes motions and vision, and teaches new jobs.', md.MdCode, X.T],
      ['Safety expert', 'Looks for dangers, measures, and may say no.', md.MdHealthAndSafety, X.A],
      ['Operator', 'Runs the cell every day and knows its habits best.', md.MdEngineering, X.OK],
      ['Repair technician', 'Finds the fault, also at night. Needs good records.', md.MdBuild, X.OK],
    ],
    0.6,
    1.35,
    3.9,
    2.0,
    0.215,
    0.2,
    3,
    { f1: 19, f2: 17 },
  );
  key(s, 'The operator wears gloves, it is loud, and there is little time. **Write your error messages for this moment.**', 5.8, 0.8);
};
