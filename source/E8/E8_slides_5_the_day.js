// E8.5 "How does it work on the day?"
module.exports = async (H, L) => {
  const { D, X, A, G, md, W, opener } = H;
  let s;
  D.section('How does it work on the day?', 'E8.5');
  s = opener('E8.5', 'How does it work on the day?', ['One good run is luck. We test the sentence of the first week with numbers, freeze the version, plan the day, and have a plan B.'], 'About 24 minutes', `E8.5 (24 min)
The animation: Bookworm in the simulator arrives at the table and stops on the line.
E3.2 explains tests for safety, E4.6 versions. Here we prepare one day.`);
  await D.fit(s, G + 'E8_topic5_opener.gif', 7.3, 1.2, 5.4, 5.0, 'Bookworm drives to the reading table and stops on the green line');

  s = D.slide('Title only', 'Test the sentence, not the robot', null, `FROM THE SENTENCE TO THE TEST (3 min)
Take the sentence of the first week and go through it word by word. Each word gets a line.
The most useful line is the fifth one: the group decides in advance what counts as a run. Without it there is a discussion after each bad run: "this one does not count, the floor was dirty".
A run counts from the moment when somebody says "start". A robot that needs a push has failed.
The clock runs from the word "start" until the robot has stood still for about half a second. So a robot that only waits for a moment has not finished. The ruler goes from the line to the middle between the wheels. The goal line on the floor is 60 cm wide, so the robot may be 30 cm to each side.
The exercise uses the same rules: its clock runs until the robot has stood still for 0.6 s.
Version 1 has the same table with 2 m and at most 12 s.
Sheet 6 has room for 20 runs.
The person for tests writes this table BEFORE the robot is ready. Then nobody bends the test to fit the robot.`);
  L.table(
    s,
    [
      ['In the sentence', 'How we test it', 'Good when'],
      ['two books (1 kg)', 'The same two books in each run, weighed', '1.0 kg'],
      ['6 m with one ramp', 'Start line and goal line are marked with tape', 'always the same place'],
      ['in at most 30 s', 'A clock, from “start” until it has stood still for half a second', '30 s or less'],
      ['within 10 cm of the line', 'A ruler, to the middle between the wheels. The goal line is 60 cm wide', '10 cm or less, to the side 30 cm or less'],
      ['in 9 of 10 runs', '**Every** run counts after the word “start”', '9 or 10 good runs'],
    ],
    [3.4, 5.6, 3.13],
    { fs: 18, rowH: 0.68 },
  );
  L.key(s, 'Decide **before** the first run what counts. Afterwards every bad run has an excuse.', 5.7, 0.8);

  s = D.slide(
    'Text left',
    'What do 9 good runs of 10 prove?',
    [
      'Less than we wish. A robot that works in only **80%** of all runs also passes this test in 38% of the cases.',
      'A robot of 95% fails the test sometimes: it passes in 91%.',
      'Ten good runs of ten show with 95% confidence: at least **74%**. For 90% you need **29 good runs** and no bad one.',
      'All this holds only if **nothing changes** between the runs.',
    ],
    `WHAT TEN RUNS PROVE (4 min)
The violet curve: how often does a robot pass the test "at least 9 of 10"? The grey curve is the test "at least 27 of 30". It is steeper, so it separates good and bad robots better.
70% robot: 15%. 80%: 38%. 90%: 74%. 95%: 91%.
E4.G10 has the calculation for 10 of 10 (74%) and 59 of 59 (95%).
The calculation asks for runs that do not influence each other and for a robot that stays the same. A battery that gets empty, a warm motor or a person who corrects something between two runs breaks this rule. So measure the battery before each run and write it down.
For a school project ten runs are a fair test. But say "9 of 10 runs worked", and not "it works in 90%".
E8.G7 plans tests: how many runs, and when may we stop.
QUESTION: "Your robot had 9 of 10. Then you change the program a little. What do you know now?" Nothing any more. See the next slide.`,
  );
  await H.fig(s, A + 'E8_topic5_curve.png', 'Chart: how often a robot passes the test over its real share of good runs. For 9 of 10: 15% at 70, 38% at 80 and 91% at 95. The curve for 27 of 30 is steeper', {
    key: 'Say “9 of 10 runs worked”. This is true, and everybody can judge it.',
    src: 'Own calculation. Method: ' + H.cites('clopper1934'),
  });
  D.deeper(s, 'E8.G7', 'How many runs prove what');

  s = D.slide('Title only', 'Freeze the version', null, `STOP CHANGING (4 min)
To freeze means: from this day on nobody changes the robot or the program, except to repair a fault that a test has shown. After each repair all tests start again.
The numbers: we assume that one small late change breaks something in one of ten cases. Then five changes break something with 1 − 0.9^5 = 41%, eight with 57%. The 10% is our own example, and we assume that the changes do not influence each other. You can put your own number.
The hardest moment is the evening before, when somebody has "a small improvement". The answer is: version 3.
E4.6 shows how to freeze: the number of the version, the calibration values, the list of parts, and a photo of the wiring.
A second memory card or a second board with the frozen program lies in the box.`);
  [['1 change', '10%', X.OK], ['3 changes', '27%', X.P], ['5 changes', '41%', X.A], ['8 changes', '57%', X.A]].forEach(([t, n, col], i) => {
    const x = 0.6 + i * 3.08;
    D.card(s, x, 1.95, 2.89, 1.75);
    D.txt(s, n, { x, y: 2.05, w: 2.89, h: 0.9, fontSize: 40, bold: true, color: col === X.P ? L.AMB : col, align: 'center', valign: 'middle' });
    D.txt(s, t, { x, y: 2.98, w: 2.89, h: 0.5, fontSize: 19, align: 'center' });
  });
  D.txt(s, 'If one small late change breaks something in 1 of 10 cases, then at least one thing is broken after:', { x: 0.6, y: 1.35, w: 12.1, h: 0.45, fontSize: 18.5 });
  D.txt(s, ['- **Frozen** means: only repairs, and after each repair all test runs again.', '- Write down the version of the program, the calibration numbers and the list of parts.', '- New ideas go to the list “version 3”.'], { x: 0.6, y: 3.95, w: 12.1, h: 1.6, fontSize: 19, paraSpaceAfter: 7 });
  L.key(s, 'In our plan the robot is frozen in **week 12**, two weeks before the day.', 5.75, 0.8);
  H.src(s, 'Own example: 10% for each change, and the changes do not influence each other');

  s = D.slide('Title only', 'The day before', null, `THE DAY BEFORE (3 min)
A5.4 has a checklist for the evening before an important drive. This one is for a demonstration.
The place: go there with the robot one day before. The floor is different, the light is different, the ramp has a small step. Our robot needs a tape on the floor: who puts it there, and is it allowed?
Wireless: in a room with 200 telephones the network can be full. A robot that needs a network gets its own, or a cable, or it works without one.
The box: think of the fault diary. For each fault that you had, the tool and the part are in the box.
Sheet 7 has this list with empty lines for your own points.`);
  [
    ['At the place', X.S, ['Three runs on **this** floor, in **this** light', 'Tape, start line and goal line are ready', 'Where do the people stand? A line on the floor', 'Does it work without the network?', 'A table, a socket, a quiet corner']],
    ['In the box', X.A, ['Second battery, charger', 'Screwdriver, spare wheel, plugs, fuse, tape', 'Spare motor driver and sensor', 'Second board with the frozen program', 'The fault diary and the wiring page']],
  ].forEach(([h, col, list], i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.4, 5.95, 4.1);
    D.txt(s, h, { x: x + 0.3, y: 1.5, w: 5.3, h: 0.5, fontSize: 23, bold: true, color: col });
    D.txt(s, list.map((q) => '- ' + q), { x: x + 0.3, y: 2.1, w: 5.4, h: 3.3, fontSize: 19, paraSpaceAfter: 8 });
  });
  L.key(s, 'Charge the battery **today**, while somebody is in the room. Then sleep. Nobody finds a fault at 3 in the morning.', 5.75, 0.8);

  s = D.slide('Title only', 'The day', null, `THE DAY (3 min)
A plan with times before the start. They are our own proposal.
The person who speaks does not start the robot. Two jobs in one head lead to mistakes.
Thirty minutes before: the last run. After it, nobody touches the robot. The last half hour invites everybody to one more small change.
The sentence at the beginning is important. If the audience knows that 9 of 10 is the goal, a bad run is a part of the test and not a surprise.
The start check is read aloud from paper, also when everybody knows it. E3.1 has the safety distance: people stand behind a line. One person walks beside the robot the whole way and can switch it off. Nobody can do this from the finish line.
Sheet 7 has the same times.`);
  H.rows(
    s,
    [
      ['90 min before', 'Unpack, look, pull at each plug, measure the battery', X.G],
      ['60 min before', 'Three runs. Write them down', X.S],
      ['30 min before', 'The last run. After this **nobody touches the robot**', X.A],
      ['The first words', 'Say the sentence, and say that 9 of 10 is the goal', X.T],
      ['The run', 'One speaks, one starts, one walks beside it and can switch it off', X.T],
      ['Afterwards', 'Battery out. Write down what you saw. Thank the people who helped', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    0.72,
    0.11,
    3.0,
    { f1: 19, f2: 19 },
  );

  s = D.slide('Title only', 'Plan B, plan C, plan D', null, `THREE PLANS (3 min)
Each plan is smaller, and each one still shows the work of the group.
Plan B needs version 1. This is why version 1 stays in the box and is not thrown away when version 2 works.
Plan C: record the film in week 13, with the frozen version, from start to end without a cut. Say openly when it was recorded.
Plan D: the simulator on a computer and the robot on the table. Show one part, for example the wheels in the air, and explain one fault from the diary.
Decide before the day who says "now plan B", and after how many minutes. We propose five.`);
  await L.three(
    s,
    [
      ['B: the small version', ['2 m on the flat floor, without ramp and tape.', 'You need: version 1 on the second board.'], md.MdStraighten, X.S],
      ['C: the film', ['A whole run of the frozen version, without a cut, with the date.', 'You need: a film from week 13, stored on two devices.'], md.MdMovie, X.T],
      ['D: the simulator', ['The run in the simulator. The real robot stands on the table, and you explain one fault.', 'You need: a computer that works without a network.'], md.MdComputer, X.P],
    ],
    1.45,
    3.7,
    18.5,
  );
  L.key(s, 'Decide before the day **who** says “now plan B”, and after how many minutes. We propose five.', 5.45, 0.85, 19);

  s = D.slide('Text top', 'And if it fails in front of everybody?', ['It happens to experienced teams, too. What you do in the next two minutes shows how well you know your robot.'], `WHEN IT FAILS (3 min)
Play it: one student is the speaker, the robot (another student) stops in the middle of the room. The speaker has 30 seconds.
Good: "The robot has stopped 80 cm too early. This was run 11, ten were good. We saw this twice before, it was the plug of the sensor. My colleague looks at it now, and I show you how it finds its way."
Not good: "It always worked at home." Everybody says this, and it helps nobody.
Then write the run down. It counts.`);
  L.four(
    s,
    [
      ['1', 'Stop it', 'Switch off. Nobody pushes a robot that is switched on.', X.A],
      ['2', 'Say what you see', '“It stopped 80 cm too early.” No excuse, no guess.', X.S],
      ['3', 'One look, five minutes', 'The most likely fault from the diary. Then plan B.', X.T],
      ['4', 'Go on speaking', 'Explain the fault. A group that understands its fault has learned much.', X.OK],
    ],
    2.35,
    1.55,
    1.7,
    17,
  );
  L.key(s, 'And the run **counts**. Now it is 10 of 11.', 5.9, 0.72, 19);
};
