// E5.6 you: employers, jobs, first steps, projects, and the look back at the course
module.exports = async (H, U) => {
  const { D, X, A, G, md, W, src, opener, S } = H;
  const { AMB, key, cards, steps } = U;
  let s;
  D.section('E5.6 You', 'E5.6');

  s = opener(
    'E5.6',
    'And you?',
    ['There is no single way into robotics. Many ways begin with a small project that runs.'],
    'About 40 minutes',
    `TRANSITION (1 min)
The white circle on the left is you, today. There are many ways to the right, and they cross each other.
Ask: "Who can imagine working with robots?" Then: "Who thinks that he or she does not know enough mechanics for it?" This topic is for the second group too.
STATE: everything about companies, jobs, dates and competitions on the next slides was read in December 2026. Look it up again before you teach it.
A GUEST HOUR is a good addition: an engineer who finished university some years ago tells about yesterday, hour by hour, about the most expensive mistake, and answers questions that the class prepared one week before. The complete plan is in the material for E8.`,
  );
  await D.fit(s, G + 'E5_slide38_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: different coloured paths grow through the same network of points');

  s = D.slide(
    'Title only',
    'Who needs people for robots? Five kinds of employers',
    null,
    `EMPLOYERS (3 min)
Most people think only of the first card. The second and the third are easy to forget: a factory for food, clothes or furniture that uses robots, and the company that sets them up.
Ask: "Which of the five can you find within one hour from here?" In most regions it is the second one: factories, warehouses, hospitals, farms.
RESEARCH: universities and institutes. Long questions, short contracts in many countries.
PUBLIC WORK: safety inspection, standards, patents, schools. They need people who understand robots too.
The list is general knowledge, without numbers. Pay differs so much between countries and years that the slide gives none. Look for the official statistics of your country.`,
  );
  await cards(
    s,
    [
      ['Makers', 'Build robots or parts: arms, motors, sensors, software.', md.MdPrecisionManufacturing, X.S],
      ['Users', 'Run robots every day: factories, warehouses, hospitals, farms.', md.MdFactory, X.A],
      ['Integrators', 'Set up complete robot cells for other companies.', md.MdHub, X.T],
      ['Research', 'Universities and institutes: new methods, open questions.', md.MdScience, X.OK],
      ['Public work', 'Inspection, standards, patents, schools and training.', md.MdAccountBalance, AMB],
    ],
    0.6,
    1.35,
    3.9,
    2.05,
    0.215,
    0.2,
    3,
    { f1: 20, f2: 17.5 },
  );
  D.card(s, 8.83, 3.6, 3.9, 2.05, { fill: X.DK });
  D.txt(s, 'Think of **users** and **integrators** too. They are near you, in almost every country.', { x: 9.05, y: 3.6, w: 3.5, h: 2.05, fontSize: 19, color: X.W, valign: 'middle' });
  key(s, 'Look around your town: where do things move in the same way, all day? A robot is there already, or somebody has thought about it.', 5.9, 0.8);

  s = D.slide(
    'Title only',
    'Six jobs, and what they do all day',
    null,
    `JOBS (3 min)
The names differ from company to company. In a small company one person does three of these jobs.
Two of the cards were compared with public job descriptions from the United States (O*NET). Robotics engineer: build, configure and test robots, process sensor data, search faults in programs, make back-ups, support users. Robotics technician: find faults, repair, install, keep records of service. For the technician O*NET names vocational training or an associate's degree (two years) as usual, for the engineer a university degree. Other countries have other ways.
The other four cards are general experience, no statistics.
LEARNING: much more time with data than most students expect.
TESTING: a person who is allowed to say "not yet".
Ask: "Which card surprises you?"`,
  );
  await cards(
    s,
    [
      ['Vision and maps', 'Lets robots see and find their place. Looks at pictures where it fails.', md.MdVisibility, X.S],
      ['Robot software', 'Makes all parts work together. Writes, connects, updates.', md.MdHub, X.T],
      ['Learning', 'Collects examples first, then trains, then tests.', md.MdModelTraining, X.T],
      ['Control and mechanics', 'Motors, forces, bodies. Mathematics meets metal.', md.MdTune, X.A],
      ['Testing and safety', 'Asks what can go wrong, and may say “not yet”.', md.MdFactCheck, AMB],
      ['Technician', 'Installs, repairs, finds faults at the customer. Often no university degree.', md.MdHandyman, X.OK],
    ],
    0.6,
    1.35,
    3.9,
    2.05,
    0.215,
    0.2,
    3,
    { f1: 19, f2: 17 },
  );
  key(s, 'In a small company one person does three of these jobs. **A good place to learn.**', 5.9, 0.7);
  src(s, `Technician and engineer compared with ${D.cite('onet_technician')} (United States). The rest: general experience.`, 0.6, 6.68);

  s = D.slide(
    'Title only',
    'Which lectures help for which job?',
    null,
    `A MAP (3 min)
Choose ONE row. Read the lectures of the first column again and do their exercises. Then look into the second column.
This is a judgement for this course, not a statistic. Another teacher would move some lectures.
C1 (robot software) and C2 (simulation) are useful for every row, and E3 (safety and testing) too.
The exercises were not collected. Now they become useful: they are the beginning of your own projects.
What is missing in the table? Writing, talking, listening. A robot is the work of a team with different professions. Somebody who can explain a camera problem to a mechanic is useful everywhere.
If you like learning methods, do not leave out part A: the person who knows why a motor becomes hot finds faults that no network explains.`,
  );
  D.table(
    s,
    [
      ['Job', 'Start with', 'Then'],
      ['**Vision and maps**', 'A3 sensors, C3 vision, C4 maps', 'D1 grasping with 3D pictures, C9 self-driving cars'],
      ['**Robot software**', 'C1 ROS 2, C2 simulation', 'C6 the whole loop, D4 small computers, E6 security'],
      ['**Learning**', 'D0 how machines learn, D2 trying and copying', 'D3 language and action, D5 learning on the job'],
      ['**Control and mechanics**', 'A2 motion, A4 motors, A6 feedback', 'B2 arms, B3 contact, B4 balance, C7 best motion'],
      ['**Testing and safety**', 'E3 safety, E4 the whole system', 'C2 simulation, D2.9 fair tests, E6 security'],
      ['**Technician**', 'A3 sensors, A4 motors, A5 power', 'E4.2 finding a fault, B2.6 industrial practice'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.3, 4.83], fs: 17.5, rowH: [0.48, 0.64, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  key(s, 'For every job: **C1, C2 and E3**. And one finished project of your own.', 5.95, 0.7, 19);
  src(s, 'This table is a judgement for this course.', 0.6, 6.7);

  s = D.slide(
    'Title only',
    'How to find robot companies in your country',
    null,
    `A WAY THAT WORKS EVERYWHERE (3 min)
1. THE LIST OF ROS USERS: ROS is the open robot software of lecture C1. Since April 2026 its community keeps a public list of companies and projects, and you can filter it by country. It is not complete.
2. FAIRS: every industrial region has trade fairs for automation. The list of exhibitors is usually free on the web.
3. ASSOCIATIONS: many countries have one for robotics or automation, with a list of members.
4. USERS: ask in a factory, a hospital, a warehouse: "Who set this up for you?" So you find integrators that no list shows.
5. PEOPLE: former students of your school. Read what they write about their work.
CHECK every name: does the company still exist? What does it sell today? Who says so, the company or somebody else?
TASK (20 minutes at home): find three companies, one maker, one integrator, one user. Write down where you read it, and the date.`,
  );
  steps(
    s,
    [
      ['1', 'The public list of ROS users', 'Companies and projects that use the robot software of lecture C1. Choose your country.', X.S],
      ['2', 'Trade fairs', 'Every fair for automation has a list of exhibitors on the web.', X.A],
      ['3', 'Associations', 'Look for “robotics association” or “automation association” and your country.', X.T],
      ['4', 'Ask the users', 'In a factory or a hospital: “Who set up this robot for you?”', X.OK],
      ['5', 'Ask people', 'Former students of your school: read what they write about their work.', AMB],
    ],
    0.6,
    1.35,
    12.13,
    0.8,
    0.12,
    4.6,
    { f1: 19, f2: 17.5 },
  );
  key(s, '**Try it (20 minutes):** find one maker, one integrator and one user. Write down the source and the date.', 6.0, 0.62, 17.5);
  src(s, `1: ${D.cite('ros_adopters')}, announced 13 April 2026.`, 0.6, 6.7);

  s = D.slide(
    'Title only',
    'One country as an example: Türkiye',
    null,
    `AN EXAMPLE (3 min)
Why Türkiye? This course was written there. Take your own country and look for the same four things. The three entries are examples of different kinds of robots, in alphabetical order. No ranking, no recommendation, and many companies are missing. The statements come from the companies or from the press.
NUMBERS: TRT Haber, 6 May 2026, reports the minister of industry: about 30,000 industrial robots in the country, goal more than 200,000 by 2030. Calculate: (200,000 - 30,000) / 4 = 42,500 new robots per year. For comparison: 603,307 were installed in the whole world in 2025. A goal is not a forecast.
ALTINAY: robot arms for loads of 40 and 80 kilograms, shown on 6 May 2026.
BAMA TEKNOLOJI: RoboGait, for walking therapy in clinics, used by trained staff.
KARSAN with ADASTEC: a bus that drives by itself. According to the report more than 160,000 km and 60,000 passengers, and in May 2026 a test on the apron of Istanbul airport.`,
  );
  D.table(
    s,
    [
      ['Who', 'What', 'What is known (source: company or press)'],
      ['**Altınay**', 'robot arms for factories', 'two new arms for 40 and 80 kilograms, shown in May 2026'],
      ['**BAMA Teknoloji**', 'a machine for walking therapy', 'for clinics, used by trained staff'],
      ['**Karsan** with **ADASTEC**', 'a bus that drives by itself', 'more than 60,000 passengers so far, says the report'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 3.8, 5.13], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66] },
  );
  H.big(s, 0.6, 4.05, 3.9, 'about 30,000', 'industrial robots in the country, says the minister (May 2026)', X.S, 1.35);
  H.big(s, 4.72, 4.05, 3.9, 'over 200,000', 'is the goal for 2030', X.T, 1.35);
  H.big(s, 8.84, 4.05, 3.89, '42,500 per year', 'would be needed for it: (200,000 − 30,000) ÷ 4', X.INK, 1.35);
  key(s, 'A goal is not a forecast. **Now do the same for your country:** three examples, two numbers, and a source for each.', 5.6, 0.85, 18.5);
  src(s, `State December 2026, examples, no ranking: ${H.cites('trthaber2026', 'ostim_bama', 'donanimhaber2026')}.`, 0.6, 6.62);

  s = D.slide(
    'Title only',
    'Your first four weeks',
    null,
    `START TOMORROW (3 min)
This plan needs a computer and about four hours per week. No money, no robot.
WEEK 1: Webots is free. Lecture C2.1 explains the installation. The exercise A1_first_loop is made for people who have not written a program before.
WEEK 2: look in the course map for the lecture that made you curious. Predict first, run, compare.
WEEK 3: one change of your own. Small enough for an evening: another floor, another load, a second obstacle.
WEEK 4: record the screen for one minute and speak over it. Then write the page: what it does, how to start it, what does not work yet.
AFTER THAT: repeat the four weeks with a harder exercise, or begin the project of E8 with a small real robot.
What people need most is a fixed evening in the week and one other person who does it too.`,
  );
  steps(
    s,
    [
      ['1', 'Install and run', 'Get the free simulator Webots and do the first exercise, **A1_first_loop**.', X.S],
      ['2', 'Choose one thing', 'Which lecture made you curious? Do its exercise. Predict first.', X.T],
      ['3', 'Change something', 'One idea of your own: another floor, another load, a second obstacle.', X.A],
      ['4', 'Show it', 'One minute of video and one page of text. Send it to one person.', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    1.0,
    0.14,
    4.2,
    { f1: 21, f2: 19 },
  );
  key(s, 'About four hours a week. No money, no robot. **What helps most is a second person who does it too.**', 5.95, 0.75, 18.5);

  s = D.slide(
    'Title only',
    'Four small projects that say more than a grade',
    null,
    `PROJECTS (4 min)
Each one starts from an exercise of this course, so the files are there already. One weekend is enough for a first version.
1. FAILURES: take the guardian of E3 or the weeding robot of today, change the world by chance 200 times, and draw where it fails.
2. TWO METHODS: for example a rule and a trained network for the same task. Same tests for both, results with intervals (D2.9).
3. OPEN SOURCE: a better error message or one repaired page of a manual. Look for the label "good first issue".
4. VIDEO: real speed, one task, your voice, and the failures too.
THE PAGE for each project has five parts: one sentence what it does, a picture, three lines how to start it, one number with the way it was measured, and what does not work yet. The last part is rare, and people remember it.
LANGUAGE MODELS may help you. But somebody will ask: "Why did you choose this number?" You should have an answer.
E8 takes the four projects further, up to a robot on your table.`,
  );
  H.rows(
    s,
    [
      ['1  A map of failures', 'Run an exercise 200 times with random changes. Draw where it fails, and explain why.', X.A],
      ['2  One task, two methods', 'A rule and a trained network. The same tests for both.', X.T],
      ['3  A small repair for others', 'Improve one thing in an open-source project. A clearer error message counts.', X.OK],
      ['4  Two minutes of video', 'One robot, one task, your voice. Real speed, with the failures.', X.S],
    ],
    0.6,
    1.35,
    12.13,
    0.92,
    0.13,
    4.1,
    { f1: 20, f2: 18 },
  );
  key(s, 'On the page of your project write one part that is rare: **“This does not work yet: ...”**', 5.7, 0.9, 20);

  s = D.slide(
    'Title only',
    'Where can you join in this year?',
    null,
    `JOIN IN, STATE DECEMBER 2026 (2 min)
ROBOCUP: leagues for soccer, rescue, home and industry; some run only in simulation, and there is a junior part for schools.
WORLD ROBOT OLYMPIAD: tournaments in more than 95 countries, age 8 to 19.
GOOGLE SUMMER OF CODE 2027: paid work on open-source projects for beginners in open source; applications from 15 to 30 March 2027. In 2026 Open Robotics had 13 projects there, for example around ROS and Gazebo. Look at the rules for your country.
COMPETITIONS IN YOUR COUNTRY. Example Türkiye: TEKNOFEST Mavi Vatan 2027, robots on and under water, teams of 3 to 15, applications until 10 January 2027. TÜBİTAK 2209-A pays for projects of students; the call of 2026 closed on 11 November.
YOUR SCHOOL: a bachelor project with your own question, an exchange semester in a robotics laboratory, an open workshop in your town.
Ask: "Who would like to found a team? Stand up for ten seconds and look around."`,
  );
  D.table(
    s,
    [
      ['What', 'For whom', 'What you do', 'Next date'],
      ['**RoboCup**', 'school and university teams', 'soccer, rescue, home; some leagues only in simulation', 'see robocup.org'],
      ['**World Robot Olympiad**', 'age 8 to 19', 'build and program a small robot', 'your national organiser'],
      ['**Google Summer of Code**', 'beginners in open source', 'work on a real project, with a mentor', 'apply 15 to 30 March 2027'],
      ['**In your country**', 'example Türkiye: TEKNOFEST, TÜBİTAK 2209-A', 'team competitions, money for student projects', 'example: 10 January 2027'],
      ['**Your school**', 'everybody', 'a project with your own question', 'ask this week'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 3.2, 3.6, 2.43], fs: 17, rowH: [0.48, 0.78, 0.66, 0.78, 0.86, 0.6] },
  );
  key(s, 'Dates change every year. **Read the official page before you plan.**', 5.85, 0.7);
  src(s, `State December 2026: ${H.cites('robocup_leagues', 'wro_association', 'gsoc2027', 'dha2026', 'tubitak2209a')}.`, 0.6, 6.62);

  s = D.slide(
    'Title only',
    'An interview question: “Our robot stops sometimes”',
    null,
    `PRACTICE (2 min)
Say: "You are in an interview. I am the head of the team. I tell you: our delivery robot stops sometimes, for no reason. What do you do?"
One minute of silence. Then two students answer. Most of them begin to guess: "the battery", "the network".
Do not comment on the answers yet. The next slide shows a good order.
At home: write down your first three questions before you turn the page.`,
  );
  D.card(s, 0.6, 1.5, 12.13, 2.2, { fill: X.DK });
  D.txt(s, '“Our delivery robot stops sometimes, for no reason. What do you do?”', { x: 1.1, y: 1.5, w: 11.1, h: 2.2, fontSize: 30, bold: true, color: X.W, valign: 'middle', align: 'center' });
  D.txt(s, ['You sit in an interview. You have one minute.', '**Do not look for the cause yet.** Write down the first three questions that you would ask.'], { x: 0.9, y: 4.1, w: 11.5, h: 1.3, fontSize: 22, paraSpaceAfter: 8, align: 'center' });
  key(s, 'A hint: the interviewer does not know the cause either.', 5.75, 0.7, 19);

  s = D.slide(
    'Title only',
    'A good answer shows an order in your thinking',
    null,
    `THE ORDER (4 min)
1. ASK the person who works with the robot every day. When did it begin? What was changed at that time?
2. LOOK at the records of the last minute before the stop. If there are none, this is your first task.
3. REPEAT: as long as you cannot make it happen, you cannot say that it is repaired. Recorded data help (C1.3).
4. HALVE: replace one half of the system by recorded data. Is the fault still there? Then it is in the other half. Ten such steps are enough for about 1,000 parts (E4.2).
5. PROVE: change ONE thing, repeat the situation, add a test.
THE EXAMPLE is invented, but of a common kind. The robot was right to stop: a missing message is a reason to stop.
WHY "SOMETIMES" is the hardest word: the fault depends on something that is not written down. Temperature, sunlight, Wi-Fi, a loose plug.`,
  );
  {
    const q = [
      ['1', 'Ask', 'Since when? What was changed? Always the same place?', X.S],
      ['2', 'Look', 'Read the records of the last minute before the stop.', X.S],
      ['3', 'Repeat', 'Make it happen again, with recorded data if possible.', X.T],
      ['4', 'Halve', 'Replace one half. Is the fault still there?', X.T],
      ['5', 'Prove', 'Change one thing, repeat, and add a test.', X.A],
    ];
    q.forEach((r, i) => {
      const x = 0.6 + i * 2.456;
      D.card(s, x, 1.4, 2.3, 2.95);
      D.dot(s, x + 0.2, 1.6, 0.66, r[3], r[0], { fs: 21 });
      D.txt(s, r[1], { x: x + 0.2, y: 2.38, w: 1.95, h: 0.45, fontSize: 21, bold: true });
      D.txt(s, r[2], { x: x + 0.2, y: 2.87, w: 1.95, h: 1.4, fontSize: 17 });
      if (i < 4) D.line(s, x + 2.0, 1.93, x + 2.7, 1.93, { arrow: true, w: 2.5, color: X.INK });
    });
  }
  D.card(s, 0.6, 4.55, 12.13, 1.95);
  D.txt(
    s,
    [
      '**What it could be (an invented case)**',
      'The robot stops only between twelve and one. At lunch time 60 phones use the same Wi-Fi, and one message comes too late. **The robot was right to stop.** The repair: a second radio channel, and a test with a busy network.',
    ],
    { x: 0.85, y: 4.6, w: 11.65, h: 1.85, fontSize: 19, valign: 'middle', paraSpaceAfter: 6 },
  );

  // ───────────────────────────── look back at the course
  s = D.slide(
    'Title only',
    'One robot, the whole course',
    null,
    `LOOK BACK 1 (4 min)
Show the robot first and cover the cards. Ask in pairs: "Which of our lectures is hidden in this machine?" Two minutes. Then compare.
CAMERA: a pixel is a direction, not a place. Height and focal length make centimetres out of it (C3.1).
RECEIVER: a position from satellites, fused with wheels and gyroscope (A3.8, C3.3).
ROOF: how much energy, and does it last until the way home? (A5.3)
NOZZLES: every action comes late (A3, C6.3).
SMALL NETWORK: trained on other beds (D0, D2.9).
60 KILOGRAMS beside people: stop fields, tests, law (E3).
NOT IN THE PICTURE: the second robot (E1), messages (C1), the simulator (C2), the list of parts (E4), who may send a command (E6).
Ask: "Which lecture do you miss?" The arm (B2) is a frequent answer. This robot has none, because it does not need one. That is engineering too.`,
  );
  await D.fit(s, A + 'E5_slide47_simulation_robot.png', 3.9, 1.5, 5.55, 4.6, 'Drawn weeding robot with solar roof, camera, nozzle bar and four wheels');
  {
    const L = [
        ['Solar roof', 'Does the energy last?', 'A5', AMB],
        ['Satellite receiver', 'Where am I, and how sure?', 'A3, C3', X.S],
        ['Computer inside', 'What must be fast?', 'D4', X.T],
        ['Wheels, motors', 'Force, gears, rolling', 'A4, B1', X.A],
      ],
      R = [
        ['Camera', 'From pixels to centimetres', 'C3', X.S],
        ['Small network', 'What has it seen before?', 'D0, D2', X.T],
        ['Nozzle bar', 'Every action comes late', 'C6', X.A],
        ['People beside it', 'Can it still stop?', 'E2, E3', X.INK],
      ];
    const col = (Q, x) =>
      Q.forEach((r, i) => {
        const y = 1.35 + i * 1.2;
        D.card(s, x, y, 3.2, 1.06);
        D.txt(s, r[0], { x: x + 0.2, y: y + 0.1, w: 1.95, h: 0.34, fontSize: 17, bold: true });
        D.txt(s, r[2], { x: x + 1.95, y: y + 0.1, w: 1.08, h: 0.34, fontSize: 16.5, bold: true, color: r[3], align: 'right' });
        D.txt(s, r[1], { x: x + 0.2, y: y + 0.5, w: 2.85, h: 0.48, fontSize: 16 });
      });
    col(L, 0.6);
    col(R, 9.53);
  }
  key(s, '**Not in the picture:** messages (C1), a simulator (C2), other robots (E1), a list of parts (E4), security (E6).', 6.12, 0.62, 16.5);

  s = D.slide(
    'Title only',
    'Seven ideas that came back again and again',
    null,
    `LOOK BACK 2 (4 min)
Read the left column aloud and let the class remember an example before you name one.
1. The filter of A3, the arm on steel in B2, the valve of today.
2. A position without its uncertainty (C3.2), a success rate from ten attempts (D2.9), the threshold of today.
3. The braking distance grows with the square of the speed (A5, E3).
4. Planner and collision check, language model and plan checker (C6.6), network and guardian (E3.6), the route on Mars and its twin.
5. The path beside the examples (D2.3), the young lettuce of today.
6. Printed markers (C3.6), marks on the floor of a warehouse, the planting plan of today.
7. The question of today. It decides about the sensor, the threshold, and who has the last word.
A QUIZ: show only the names of the lectures and let the class find the idea.`,
  );
  {
    const q = [
      ['1', 'Everything comes late', 'Measure the delay, then include it.', 'A3, B2, E5.1', X.S],
      ['2', 'How sure are you?', 'A number needs its uncertainty.', 'C3, D2, E5.1', X.S],
      ['3', 'Twice as fast, four times as far', 'The braking distance grows with the square of the speed.', 'A5, E3', X.A],
      ['4', 'The clever part proposes', 'A simple, tested part has the last word.', 'C6, E3, E5.4', X.T],
      ['5', 'A network knows its examples', 'Outside of them it can be wrong, with a high score.', 'D2, E3, E5.1', X.T],
      ['6', 'Use what is already known', 'Make the world simpler before you make the robot cleverer.', 'C3, E5.1', X.OK],
      ['7', 'What does a mistake cost?', 'Ask this first. It shapes the whole robot.', 'E3, E5', X.INK],
    ];
    q.forEach((r, i) => {
      const y = 1.35 + i * 0.755;
      D.card(s, 0.6, y, 12.13, 0.67);
      D.dot(s, 0.78, y + 0.1, 0.47, r[4], r[0], { fs: 17 });
      D.txt(s, r[1], { x: 1.5, y, w: 4.0, h: 0.67, fontSize: 18.5, bold: true, valign: 'middle' });
      D.txt(s, r[2], { x: 5.55, y, w: 5.2, h: 0.67, fontSize: 17, valign: 'middle' });
      D.txt(s, r[3], { x: 10.8, y, w: 1.75, h: 0.67, fontSize: 15, bold: true, color: X.G, align: 'right', valign: 'middle' });
    });
  }

  s = D.slide(
    'Title only',
    'What will be old in five years, and what will not?',
    null,
    `LOOK BACK 3 (2 min)
LEFT: names of models, versions, prices, sales numbers, laws. All of them were checked in December 2026. The sources of each lecture say where to look again.
MIDDLE: serious researchers disagree. In this course you have seen both ways, the classical one and the learned one, so you can work in both.
RIGHT: geometry, friction, energy, noise, delay. Newton's laws are more than 300 years old, and every simulator uses them.
AN EXERCISE THAT STUDENTS LIKE: everybody writes one prediction with name and date on a piece of paper. Collect them in an envelope and open it in five years.
LAST SENTENCE: "Look up the left side. Learn the right side."`,
  );
  {
    const q = [
      ['Probably old', 'Look it up again', ['Names of AI models', 'Versions of ROS 2 and Webots', 'Prices and sales numbers', 'Laws and dates'], X.A],
      ['Open today', 'Stay curious', ['One large network for everything?', 'Humanoids in homes?', 'Who is responsible for a robot that learns?'], X.P],
      ['Probably still true', 'Learn it well', ['Geometry and frames', 'Friction, energy, braking', 'Noise, uncertainty, delay', 'Test before you trust'], X.OK],
    ];
    q.forEach((r, i) => {
      const x = 0.6 + i * 4.11;
      D.card(s, x, 1.35, 3.91, 4.1);
      s.addShape(S.roundRect, { x: x + 0.25, y: 1.6, w: 0.55, h: 0.13, rectRadius: 0.05, fill: { color: r[3] }, line: { type: 'none' }, objectName: 'Marker' });
      D.txt(s, r[0], { x: x + 0.25, y: 1.85, w: 3.4, h: 0.45, fontSize: 23, bold: true });
      D.txt(s, r[1], { x: x + 0.25, y: 2.32, w: 3.4, h: 0.35, fontSize: 17, color: X.G });
      D.txt(s, r[2].map((t) => '- ' + t), { x: x + 0.25, y: 2.9, w: 3.45, h: 2.45, fontSize: 19, paraSpaceAfter: 9 });
    });
  }
  key(s, 'Write down one prediction with your name and the date. **Open it in five years.**', 5.7, 0.85, 19);
};
