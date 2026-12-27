// E8: opening, and E8.1 "What do I want, exactly?"
module.exports = async (H, L) => {
  const { D, X, A, G, md, W, opener } = H;
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');
  D.slide(
    'Opening',
    L.NAME,
    ['Introduction to Robotics, lecture E8', 'From the idea to the demonstration'],
    `WELCOME (1 min)
This lecture is read last, but its project starts in the first week of the course. So show E8.1 in week 1 or 2, and the other topics when the groups need them.
The picture: Bookworm, the example robot of this lecture. The left half is a drawing and the right half is a computer picture. Nobody has built it. That is the job of the reader.

FIVE LESSONS OF 50 MINUTES (the minutes stand in the notes of each slide; together about 230, without the questions of "Check yourself")
Lesson 1, in week 1 or 2: opening (9) and E8.1 (36).
Lesson 2: E8.2 (55). The last three slides (shopping list, prices, six checks) go to lesson 3.
Lesson 3: E8.3 (42).
Lesson 4: E8.4 (41), and the exercise (6).
Lesson 5: E8.5 (24), E8.6 (17) and the sentences to take home (2).
"Check yourself" is homework, or 12 minutes at the beginning of a later lesson.

90 MINUTES
Opening 5: title, two groups, Bookworm, questions. E8.1 20: the sentence, three versions, a guess, order first. E8.2 25: load, wheel, four motors, the cheapest list at the ramp, 60 robots. E8.3 15: alone or with an adult, wiring, eight steps, first start. E8.4 15: three robots turn left, one push, the string. E8.5 7: nine of ten, freeze. End 3. The rest is for reading.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (E8.G1 to E8.G10) hold the calculations.`,
  );

  s = D.slide(
    'Title only',
    'Two groups with the same parts',
    null,
    `A SHORT STORY (3 min)
Both groups are invented. Read the two columns aloud, one line from each side in turn.
QUESTION: "Both groups worked about the same number of hours. What is different?"
Answers you may hear: the second group was better organised, it had luck, it was more careful. Then ask: "What did the second group already know in week 9 that the first group learned only on the day?" The answer is: whether their robot works.
At the end both robots get the same fault. For one group it is the end, for the other it is a matter of two minutes.`,
  );
  [
    ['Group 1', X.A, ['Week 1 to 4: discusses the perfect robot', 'Week 5: orders all parts', 'Week 13: builds everything in two evenings', 'The evening before: it drives for the first time', 'On the day: a wheel comes loose, and nobody knows why it turns left']],
    ['Group 2', X.S, ['Week 1: one sentence, one test, one order', 'Week 3: the robot drives in a simulator', 'Week 9: a small version works on the real floor', 'Week 12: only tests, no changes', 'On the day: a wheel comes loose. They know this fault, and the right tool is in the box']],
  ].forEach(([h, col, list], i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.35, 5.95, 4.3);
    D.txt(s, h, { x: x + 0.3, y: 1.45, w: 5.3, h: 0.5, fontSize: 24, bold: true, color: col });
    D.txt(s, list.map((q) => '- ' + q), { x: x + 0.3, y: 2.05, w: 5.4, h: 3.5, fontSize: 18, paraSpaceAfter: 8 });
  });
  L.key(s, 'The parts are the same. The **order of the work** is different, and this order is our topic today.');

  s = D.slide(
    'Text left',
    'Bookworm, the robot of today',
    [
      'A small robot carries **two books** through a library. It has two driven wheels, a ball at the back, and it weighs 2.1 kg with the books.',
      'Its parts cost about 150 euros. A cheaper one costs about 120.',
      '**Nobody has built it.** All numbers about it are calculated or come from a simulation.',
      'You can build it, change it, or build a robot of your own with the same steps.',
    ],
    `THE EXAMPLE (2 min)
Say clearly: nobody has built this robot. Its numbers come from calculations (source/E8/E8_numbers.py) and from the simulator of the exercise. The parts are examples that lie close to real data sheets.
Why such a small robot? Because one group can build it in a semester, at home or at school, and because all steps are the same for a large one.
147 euros is the list that we choose in E8.2. 118 euros is the cheapest list in our simulation that brought all 60 random robots to the table. A list for 110 euros does the job on paper, but only some of its random robots arrive.`,
  );
  await H.fig(s, A + 'E8_opening_bookworm.png', 'Bookworm with names: two books of 1 kg on the upper plate, battery, computer, distance sensor, a sensor that sees the tape on the floor, two wheels with two motors', {
    key: 'The sheets to fill in, the simulator and the first programs are in the exercise folder.',
    fs: 17,
  });

  s = D.slide('Title only', 'Six questions for today', null, `ROADMAP (1 min)
Read the six questions aloud. They are the order of a project, from the first evening to the day after the demonstration.
E8.3 is about electricity, tools and batteries. Groups with learners under 18 read it together with an adult.`);
  H.roadmap(
    s,
    [
      ['E8.1', 'What do I want, exactly?', 'One sentence that can be tested, a small first version, a plan', '36 min', X.INK],
      ['E8.2', 'Which parts do I need?', 'From the load to the motor, the battery and the computer', '55 min', X.A],
      ['E8.3', 'How do I put it together safely?', 'Who does what, eight steps, the first start', '42 min', L.AMB],
      ['E8.4', 'Why does it not do what I programmed?', 'Measure first, then repair', '41 min', X.S],
      ['E8.5', 'How does it work on the day?', 'Test runs, freezing, and a plan B', '24 min', X.T],
      ['E8.6', 'Can somebody else build it again?', 'Parts list, pictures, licences, and what comes next', '17 min', X.OK],
    ],
    12.13,
    0.8,
    0.88,
    1.3,
  );

  s = D.slide('Title only', 'Which lecture helps with which step', null, `THE WHOLE COURSE IN ONE TABLE (2 min)
This lecture is about choosing, doing and the right order. How a motor or a sensor works is explained in the other lectures, and each slide says where.
Groups that start in week 1 have not heard most of these lectures yet. That is fine: they read the topic when they reach the step.
EXERCISE for the class: "At which step is your group today? Which topic do you need this week?"`);
  L.table(
    s,
    [
      ['Step', 'What you do', 'Where it is explained'],
      ['1  Wish', 'One sentence, one test, a small version', 'A1.1, E4.1'],
      ['2  Parts', 'Load, motor, battery, computer, frame', 'A4.4, A5.2, A5.3, D4.1'],
      ['3  Simulator', 'The program drives before the parts arrive', 'C2.1, C2.4, C1.1'],
      ['4  Build', 'Wiring, order of building, first start', 'A5.3, E3.1, E4.2'],
      ['5  Drive', 'First programs, counting wheels, sensors', 'A1.2, A3.2, B1.2'],
      ['6  Faults', 'Measure, repair, calibrate', 'A3.5, B1.2, E4.2'],
      ['7  Show', 'Test runs, freezing, writing it down', 'E3.2, E4.6'],
    ],
    [2.3, 6.23, 3.6],
    { fs: 18, rowH: 0.62 },
  );

  D.courseMap(
    'E8',
    `COURSE MAP (skip, or 1 min)
E8 ties the course together. Its neighbour is E4, which looks at the same questions for a robot that is sold and used every day.`,
  );

  // ═════════════════════════════ E8.1
  D.section('What do I want, exactly?', 'E8.1');
  s = opener('E8.1', 'What do I want, exactly?', ['A wish becomes a sentence that can be tested. The sentence becomes a small first version. The version becomes a plan with weeks.'], 'About 36 minutes', `E8.1 (36 min)
The animation shows the building of the robot from its parts.
This topic belongs to the first or second week of the course. At its end each group has filled in sheet 1, "wish and test".`);
  await D.fit(s, G + 'E8_topic1_opener.gif', 7.3, 1.2, 5.4, 5.0, 'The parts of Bookworm come together one after the other');

  s = D.slide('Text top', 'A wish is not yet a task', ['The wish: “I want a robot that **helps in the library**.” Nobody can build this yet, because nobody can say when it is finished. Four questions help:'], `FOUR QUESTIONS (3 min)
Do it with a wish from the class. Somebody says a wish, the others ask the four questions.
The most useful question is the third one. "Fast" becomes "in 30 seconds". "Exact" becomes "within 10 cm".
A1.1 calls such a sentence a promise with a number: a requirement.`);
  L.four(s, [
    ['1', 'What does it do?', 'It carries two books, together 1 kg.', X.S],
    ['2', 'Where, and for whom?', 'From the lending desk to the reading table. 6 m, with one ramp.', X.T],
    ['3', 'How well?', 'In at most 30 s. It stops within 10 cm of a line.', X.A],
    ['4', 'How often must it work?', 'In 9 of 10 runs.', X.OK],
  ]);
  L.key(s, 'Each answer has a **number** or a **place**. If it has none, ask again.', 6.0, 0.66);

  s = D.slide('Title only', 'One sentence that can be tested', null, `THE SENTENCE (3 min)
Read the sentence slowly. Then cover one part and ask: "What could go wrong if this part is missing?" Without the ramp somebody buys a motor that is too weak. Without "9 of 10" the group calls it finished after one good run.
EXERCISE (2 minutes in pairs): write the sentence for your own robot on sheet 1. Read it to another group. They must be able to say how they would test it.
The word requirement is from A1.1.`);
  D.card(s, 0.6, 1.4, 12.13, 2.15);
  D.txt(s, '“Bookworm carries [[s|two books (1 kg)]] from the lending desk to the reading table, [[t|6 m with one ramp]], in [[a|at most 30 s]], and stops [[a|within 10 cm]] of the line, in [[k|9 of 10 runs]].”', { x: 1.0, y: 1.45, w: 11.3, h: 2.05, fontSize: 26, valign: 'middle' });
  [
    ['Load', 'decides the motor and the frame', X.S],
    ['Way', 'decides the motor, the battery and how it finds its way', X.T],
    ['Time and place', 'decide the speed and the sensors', X.A],
    ['How often', 'decides how much you test', X.OK],
  ].forEach(([h, t, col], i) => {
    const x = 0.6 + i * 3.08;
    D.card(s, x, 3.75, 2.89, 1.85);
    D.txt(s, h, { x: x + 0.2, y: 3.85, w: 2.5, h: 0.45, fontSize: 19, bold: true, color: col });
    D.txt(s, t, { x: x + 0.2, y: 4.32, w: 2.5, h: 1.2, fontSize: 17 });
  });
  L.key(s, 'A **requirement** is a sentence that somebody can test and answer with yes or no.', 5.8, 0.75);

  s = D.slide('Title only', 'Write down what it does not do', null, `NO IS PART OF THE PLAN (3 min)
Every group has a person who says "and it could also ...". These ideas are good, and they are dangerous for the plan.
Do not throw them away. Write them on a list with the title "version 3". The person feels heard, and the robot stays small.
The last line is about safety. Bookworm is slow and light, and still nobody lets it drive alone among people.`);
  L.table(
    s,
    [
      ['Somebody says', 'What it really costs', 'Our answer'],
      ['“It could also take the lift.”', 'It must find the button and press it: an arm', 'No'],
      ['“It could talk.”', 'A loudspeaker, a microphone, a quiet room', 'Version 3'],
      ['“It could carry ten books.”', '4 kg more: other motors, wheels, battery, frame', 'No'],
      ['“It could find every table.”', 'A map of the room, a laser, a larger computer', 'Version 3'],
      ['“It could drive during opening hours.”', 'People in its way: safety comes first', 'Only with somebody beside it'],
    ],
    [4.0, 5.33, 2.8],
    { fs: 17, rowH: 0.66 },
  );
  L.key(s, 'Keep a list with the title **version 3**. Good ideas are safe there, and the plan stays small.', 5.75, 0.8);

  s = D.slide('Title only', 'Make it small: three versions', null, `THREE VERSIONS (3 min)
Version 1 is the smallest robot that already does something useful. Here: it brings two books across one room. It is finished when 9 of 10 runs over 2 m with both books are good.
Version 2 does the whole sentence. Version 3 holds all ideas for later.
RULE: every version can be shown. If a motor breaks in week 11, version 1 is still there.
QUESTION: "What is version 1 of your robot? Can it be ready in half of the time?"
A usual mistake: version 1 is "half of everything". Half of a robot cannot be shown.`);
  await L.wide(s, A + 'E8_topic1_versions.png', 'Three steps with a robot on each. Version 1: 2 m on the flat floor, stops at the table. Version 2: 6 m with a ramp, follows a tape. Version 3, pale: waits for people, finds the next table', 1.2, 10.6);
  L.key(s, 'Each version **works and can be shown**. Version 1 is a **whole robot** with a small task.', 5.98, 0.72, 17);

  s = D.slide('Title only', 'Five ideas of different size', null, `FIVE IDEAS (3 min)
The money is our own rough estimate of December 2026, without tools and without postage. The plant helper needs a pump, a sensor for wet earth and a microcontroller. The arm that draws has three small servo motors. The guide needs a laser scanner and a computer with Linux.
All five do something friendly, and none of them needs more than 24 V.
QUESTION: "Which one is the best first robot?" There is no single answer. The best one is the one that the group can test every day.
The first idea costs nothing. It is a full project, see the next slide.`);
  L.table(
    s,
    [
      ['Idea', 'Money', 'What often goes wrong', 'You need'],
      ['**Parcel robot in the simulator**', '0 euros', 'works in only one world', 'A1, B1, C1, C2, C5'],
      ['**Plant helper**: measures the earth, gives water', '30 to 60', 'water near electronics', 'A1, A3, D4'],
      ['**Drawing arm** with three small motors', '60 to 120', 'play in the joints, shaking lines', 'A2, A4, A5'],
      ['**Bookworm**: carries two books', '120 to 150', 'drives to the side, weak battery', 'A4, A5, B1, E4'],
      ['**Guide**: finds rooms with a map', 'above 300', 'much software, people in its way', 'B1, C4, C5, E2, E3'],
    ],
    [4.75, 1.6, 3.48, 2.3],
    { fs: 17, rowH: 0.72 },
  );
  L.key(s, 'Choose the idea that you can **test every day**, in a place that you may use.', 5.85, 0.75);

  s = D.slide(
    'Text left',
    'No money? A full project in the simulator',
    [
      '**The task:** a simulated robot brings an object to a place in a building.',
      '**Make it hard enough:** an obstacle that moves between two runs, a sensor with errors, a battery that is not full.',
      '**Hand in:** 20 runs with their results, and the explanation of one failure with measured values.',
      'All programs are free. A computer that runs Webots is enough.',
    ],
    `THE PROJECT WITHOUT HARDWARE (2 min)
This project is not the small brother of the others. The group writes the same sentence, makes the same versions, tests in the same way and freezes in the same week.
What it cannot teach: loose plugs, warm motors and a floor that is not flat. The exercise of today shows some of these faults inside the simulator.
Say it in front of the class before the groups are formed, so that nobody has to explain why they choose it.
Webots is free, see its user guide.`,
  );
  await H.fig(s, A + 'E8_topic3_simulator.jpg', 'Bookworm in the simulator, on the ramp between bookshelves', {
    cap: 'Picture: our simulated library, the world of the exercise',
    key: 'The steps are the same: sentence, versions, tests, frozen version, demonstration.',
    src: H.cites('webots_github', 'webots_tutorials'),
    fs: 17,
  });

  s = D.slide('Title only', 'Four questions before you choose', null, `BEFORE YOU SAY YES (2 min)
Let each group answer the four questions aloud. A "no" is no reason to give up. It shows what has to change.
Money: a broken motor driver in week 10 is normal. So plan about one fifth more than the list says. This share is our own advice. For Bookworm: 147 euros for the parts, and 29 more in reserve, together 176. So ask for 180. The 150 euros of the exercise are for the parts alone.
Test place: a robot that needs a hall which is free once a week gets 14 tests. A robot for the corridor at home gets a hundred.`);
  L.four(
    s,
    [
      ['1', 'Is there money for a second one?', 'Of the small parts that break: motor driver, sensor, plug. We plan one fifth more than the list.', X.A],
      ['2', 'Can we test it every day?', 'A corridor at home is better than a hall that is free once a week.', X.S],
      ['3', 'Is version 1 easy enough?', 'It works without the hardest part. If not, make version 1 smaller.', X.T],
      ['4', 'Who checks the electric part?', 'Find this person before you order: a teacher, a technician, an experienced adult.', X.P],
    ],
    1.45,
    1.95,
    2.1,
    17,
  );
  L.key(s, 'A “no” does not end the idea. It shows what has to change **before** you spend money.', 5.8, 0.75);

  s = D.slide(
    'Text top',
    'Make a guess: how long did they need?',
    ['A study asked 37 students when they would hand in their long final paper. The 33 who finished during the study had expected **34 more days**, on average. If everything went **as badly as it can**, they said, it would be 49 days.'],
    `PREDICT FIRST (2 min)
Let the class raise hands for each answer. Write the numbers on the board before you go on.
The study: Buehler, Griffin and Ross 1994, study 1. Students of psychology in their last year. 37 took part, and 33 of them finished in the time of the study. The average days are from these 33.
34 is 33.9 and 49 is 48.6 in the paper.`,
  );
  [['about 25 days', X.S], ['about 34 days', X.T], ['about 45 days', X.P], ['more than 49 days', X.A]].forEach(([t, col], i) => {
    H.box(s, t, '', 0.6 + i * 3.08, 3.2, 2.89, 1.3, col, { fs: 22 });
  });
  L.key(s, 'How long did they really need, on average? Decide before you turn the page.', 5.0, 0.85, 20);
  H.src(s, H.cites('buehler1994'));

  s = D.slide(
    'Text left',
    'People underestimate their own work',
    [
      'They needed **56 days**, 1.6 times as long as they expected.',
      'Only 3 of 10 were ready in the time that they had said.',
      'So do not believe your first guess. Our rules for this course:',
      '**1.** Compare with a job that you have already done.\n**2.** No such job? Multiply your guess by 1.6.\n**3.** Keep two weeks free at the end.',
    ],
    `THE RESULT (3 min)
55.5 days needed, 33.9 expected: 55.5 / 33.9 = 1.64. Finished within their own guess: 11 of 37 students (29.7%).
The worst case was 48.6 days. The difference to 55.5 is small, and the paper says that it can be chance.
Careful with the number: these were 33 students with a final paper, not groups with robots. The study does not say "multiply by 1.6". This is our own rule for the course, for people who have nothing to compare with.
QUESTION: "Think of your last large task for school. How long did you expect, how long did it take?" Most people laugh here.
The first rule is the best one: a similar job that is finished tells you more than any factor.`,
  );
  await H.fig(s, A + 'E8_topic1_guess.png', 'Three bars: expected 34 days, worst case 49 days, really needed 56 days', {
    cap: '33 students, average values',
    key: 'On average they needed even more time than in their worst case.',
    src: H.cites('buehler1994'),
  });

  s = D.slide('Title only', 'A plan of 14 weeks', null, `THE PLAN (3 min)
Go through the bars from top to bottom. Three things are important.
1. The order goes out in the first week, although the group does not know everything yet. The next slide shows why.
2. The program begins before the parts arrive.
3. Two weeks at the end are not for building. One is for tests with a frozen version, one is a reserve.
The lengths are our own proposal. A group that writes its own plan compares with an old job, or multiplies its guesses by 1.6 (our rule).
A5 and E4 come in the middle of the course. The project group reads E8.2 and E8.3 earlier.`);
  await L.wide(s, A + 'E8_topic1_plan.png', 'Plan with 14 weeks. Sentence and test in week 1; order the parts in week 1, they travel until week 3; program in the simulator weeks 2 to 5; build and first start weeks 5 and 6; version 1 on the real floor weeks 7 and 8; version 2 weeks 9 to 11; frozen in week 12; reserve in week 13; demonstration in week 14', 1.25, 11.5);
  D.txt(s, 'A proposal of our own for a group of three or four with about five hours a week for each person.', { x: 0.92, y: 6.22, w: 11.5, h: 0.4, fontSize: 15, color: X.G });

  s = D.slide(
    'Text left',
    'Order the slowest part first',
    [
      'You can program while the parts travel. You cannot drive without them. So the **order** decides when you are ready.',
      'We let a computer play the plan 40,000 times. Each job takes longer or shorter by chance.',
      'If orders may go out **from week 1 on**, version 1 is ready after 14 weeks in 89% of the cases. **From week 5 on**: in 58%.',
      'The whole wish, version 2: 45% and 8%.',
    ],
    `WHAT IF WE ORDER LATER? (3 min)
This is a calculation with assumptions, not a measurement. Each job takes its planned time multiplied by a random factor. In half of the cases the factor is above 1.3, in one of ten above 2.3. E8.G10 shows the model, and E8_numbers.py the program.
"From week 1 on" means: not earlier. First the sentence must be ready. In our model this happens within the first week in only 58% of the cases, and otherwise the order goes out later.
Four weeks later in the order make the robot about 2.7 weeks later, because other work can go on in the meantime.
We want to freeze in week 12. Ready by then: version 1 in 70% of the cases (orders from week 1 on) or 22% (from week 5 on), version 2 in 16% or less than 1%.
QUESTION: "Can we order in week 1, when we do not know everything?" Yes, the slowest and most certain parts: motors, wheels, battery, computer. Small parts can follow.
The idea of the longest chain of jobs is from planning theory (critical path).`,
  );
  await H.fig(s, A + 'E8_topic1_order.png', 'Chart: share of simulated semesters in which the robot is ready, over the weeks. Orders from week 1 on are about three weeks ahead of orders from week 5 on', {
    key: 'Even with an early order, the whole wish succeeds in less than half of the cases. So plan **version 1** first.',
    src: 'Own calculation with assumptions, E8.G10. The idea: ' + H.cites('kelley1959'),
    fs: 16,
  });
  D.deeper(s, 'E8.G10', 'Planning with chance');

  s = D.slide('Title only', 'The short plan: alone, eight weeks', null, `THE SHORT PLAN (2 min)
For people who learn alone, or for a holiday course: about four hours a week, only version 1.
The plan leaves out the ramp and the tape. Version 1 with the cheap motors and the pack of 7.4 V costs about 110 euros in our shop.
The first programs of E8.3 are written for the robot of 147 euros. For the cheap one change three numbers in program 3: CELLS = 2, TURNS and WHEEL. The README of the exercise has the lines.
Who works alone needs one other person twice: for the check before the first start, and for the test runs. Somebody else sees faults that the builder does not see any more.`);
  L.table(
    s,
    [
      ['Week', 'What you do', 'Finished when'],
      ['1', 'Sentence, test, order the parts', 'somebody else can explain your test'],
      ['2 and 3', 'Version 1 in the simulator', 'it stops in front of the table ten times'],
      ['4', 'Frame, wheels, motors', 'the wheels turn freely by hand'],
      ['5', 'Wiring and first start, with a check', 'both wheels turn in the air'],
      ['6', 'It drives 2 m and stops, then with books', 'three good runs'],
      ['7', 'Frozen: ten test runs with the books', 'nine are good: this is **version 1**'],
      ['8', 'Show it, write it down', 'another person can start it'],
    ],
    [1.7, 5.43, 5.0],
    { fs: 17.5, rowH: 0.62 },
  );

  s = D.slide('Title only', 'Four people, four jobs, one robot', null, `WORKING AS A GROUP (3 min)
The four jobs are a proposal. With three people one person takes tests and mechanics.
Change the jobs after version 1. Otherwise only one person in the group understands the program, and this person has a cold on the day of the demonstration.
The short meeting: what worked since last week, what stops us, who does what until next week. Fifteen minutes, standing.
The most usual fault of a group is a hole between two jobs: both sides believe that the other side checks the plug. So write down for each plug who is responsible. E4.2 calls this an interface sheet.`);
  L.four(
    s,
    [
      ['M', 'Mechanics', 'Frame, wheels, holders. Knows the weight.', X.A],
      ['E', 'Electric part', 'Wiring page, plugs, fuse, battery. Charges it.', X.P],
      ['P', 'Program', 'Simulator and robot, the same program. Stores each version.', X.T],
      ['T', 'Tests', 'Writes the tests first. Keeps the diary. Says when we freeze.', X.S],
    ],
    1.4,
    1.4,
    1.55,
    17,
  );
  D.card(s, 0.6, 4.6, 12.13, 2.0);
  D.txt(s, ['- Everybody can start the robot, and everybody can stop it.', '- Change the jobs after version 1. Then two people know each part.', '- Meet for 15 minutes every week: what works, what stops us, who does what?'], { x: 0.9, y: 4.65, w: 11.5, h: 1.9, fontSize: 18, paraSpaceAfter: 5, valign: 'middle' });
};
