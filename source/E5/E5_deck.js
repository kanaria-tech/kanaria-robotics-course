// Lecture E5 "Where do robots work?", one deck.   node E5/E5_deck.js   ->  decks/E5_Where_Do_Robots_Work.pptx
// Order: opening, E5.1 to E5.6 (one file for each topic), exercise and wrap-up, Go deeper (E5.G1 to E5.G9).
// Numbers: E5/E5_numbers.py. Pictures: see README.md in this folder.
const fs = require('fs'),
  path = require('path');
const H = require('../lib/head.js')('E5', 'Where do robots work?', 0, 'E5_title_picture.jpg');
const { D, X, A, G, W, src } = H;
const U = require('./E5_deck_helpers.js')(H);
const { AMB, key } = U;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'E5_chart_data.json'), 'utf8'));

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    'Where do robots work?',
    ['Introduction to Robotics, lecture E5'],
    `WELCOME (2 min)
The picture: a weeding robot drives over beds of lettuce. The teal square is what its camera sees. The orange plants are weeds. At the back there is a bar with twelve nozzles. This robot is our example in the first topic and in the exercise. It exists only in the simulator.
Until now we asked how a robot works. Today: where does it work, what does it earn or save, and what could you do in this field?

225 MINUTES (five lessons of 45 minutes; the minutes stand in the notes of each slide)
Lesson 1: opening, and E5.1 up to "Four ways to remove a weed".
Lesson 2: the rest of E5.1, and E5.2.
Lesson 3: E5.3 and E5.4.
Lesson 4: E5.5, and E5.6 up to "Where can you join in this year?".
Lesson 5: the rest of E5.6, the exercise and the end.
Each topic also works alone, for example as preparation for a visit to a factory.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, E5.G1 to E5.G9) hold formulas and special cases. The main slides never need them.

90 MINUTES
Opening 6: this slide, the six questions, "What does a mistake cost?". E5.1 25: the four steps, what the robot sees, the threshold (three slides), the young bed (three slides). E5.2 20: when does a robot pay, the calculation, the four ways (two slides), per finished task. E5.3 6: chance, 13 studies. E5.4 8: one metre and wait, wait or decide. E5.5 5: the precise question. E5.6 15: five employers, find companies, four weeks, four projects. End 5: take home.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (2 min)
Read only the questions aloud. The small lines are for people who read the slides at home.
One question comes back in every place: "What does a mistake cost here?" In the field it is a lettuce, in the factory some minutes, in the hospital the health of a person, on Mars the whole mission. The same parts become different robots because of the answer.`,
  );
  H.roadmap(
    s,
    [
      ['E5.1', 'In the field: which plant is a weed?', 'How sure must a robot be before it acts?', '40 min', X.OK],
      ['E5.2', 'In the factory: when does a robot pay?', 'Money, humanoids, the climate, and when a robot is the wrong answer', '40 min', X.A],
      ['E5.3', 'In the hospital: does the robot help the patient?', 'Who decides, and what a study can show', '15 min', X.T],
      ['E5.4', 'What does a robot do where nobody can help?', 'Mars, under water, after a disaster', '30 min', X.S],
      ['E5.5', 'One part, many uses: where is your limit?', 'Rules, two positions, your own decision', '20 min', X.G],
      ['E5.6', 'And you?', 'Employers, jobs, first steps, and a look back at the course', '40 min', X.INK],
    ],
    12.13,
    0.8,
    0.9,
    1.35,
  );

  D.courseMap(
    'E5',
    `COURSE MAP (1 min)
Part E is about people and complete systems. E3 has safety, law and ethics, E4 the way to a robot that works as a whole. E5 shows where robots work, and what you can do with everything that you have learned. After it comes E8, where you build your own robot.`,
  );

  s = D.slide(
    'Title only',
    'What does a mistake cost here?',
    null,
    `THE QUESTION OF THE LECTURE (3 min)
Cover the last two columns. Ask for each place: "What is a typical mistake here? What does it cost? So where does the engineer spend the money?"
FIELD: one lettuce is cheap, but there are very many of them. The robot may make mistakes; it must be cheap and fast.
FACTORY: a cell that stands still often stops the whole line.
HOSPITAL: the mistake hits a person who trusted us. So a person decides, and studies come first.
MARS: nobody drives there with a screwdriver. Important parts are there twice, and the rover moves carefully.
HOME: small mistakes are allowed, but the price must be low.
Every row has exceptions. Let the students find them.`,
  );
  D.table(
    s,
    [
      ['Place', 'A typical mistake', 'What it costs', 'So the engineer pays for ...'],
      ['**Field**', 'takes a lettuce for a weed', 'less than a euro, but thousands of times', 'speed and a low price'],
      ['**Factory**', 'the gripper drops a part', 'minutes in which the line stands still', 'reliable parts, quick repair'],
      ['**Hospital**', 'the instrument slips', 'the health of a person', 'studies, and a person who decides'],
      ['**Mars**', 'a wheel gets stuck', 'perhaps the whole mission', 'two of everything, careful driving'],
      ['**Living room**', 'it eats a sock', 'a little patience', 'a low price, easy use'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.75, 3.4, 3.68, 3.3], fs: 18, rowH: [0.48, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'The same parts, another price for a mistake: **another robot**.', 5.75, 0.85, 20);

  s = D.slide(
    'Title only',
    'Which robots do people buy?',
    null,
    `THREE NUMBERS (2 min)
Source: International Federation of Robotics, World Robotics 2026. Sold in 2025: almost 34.2 million robots for the home, 603,307 industrial robots, almost 6,900 humanoids of at least 140 centimetres.
Ask before you show the numbers: "Of which kind were the most sold? And how many humanoids?"
34.2 million / 6,900 = about 5,000: for one humanoid about 5,000 robots for the home. 603,307 / 6,900 = 87.
Is a robot vacuum cleaner a robot? Use the test of A1.1: it senses, decides and acts.
The news show the smallest of the three groups most often. If you take your picture of robotics from the news, it is out of balance.
A1.4 has more numbers about factories and countries.`,
  );
  H.big(s, 0.6, 1.4, 12.13, '34.2 million robots for the home', 'most of them clean floors', AMB, 1.35);
  H.big(s, 0.6, 2.95, 8.6, '603,307 robots for factories', 'arms that weld, carry, screw and paint', X.A, 1.35);
  H.big(s, 0.6, 4.5, 5.2, 'almost 6,900 humanoids', 'robots with the shape of a person', X.T, 1.35);
  D.txt(s, 'All sold in **2025**. For one humanoid people bought about **5,000** robots for the home.', { x: 6.2, y: 4.5, w: 6.5, h: 1.35, fontSize: 20, valign: 'middle' });
  key(s, 'The robots in the news are not the robots that most people meet.', 6.02, 0.6, 18);
  src(s, `IFR (2026), three documents, see Sources. Rounded. Widths of the boxes are not to scale.`, 0.6, 6.7);

  // ═════════════════════════════ TOPICS
  await require('./E5_deck_slides_field.js')(H, U, J);
  await require('./E5_deck_slides_factory.js')(H, U, J);
  await require('./E5_deck_slides_hospital_alone.js')(H, U, J);
  await require('./E5_deck_slides_dual_use.js')(H, U, J);
  await require('./E5_deck_slides_you.js')(H, U, J);

  // ═════════════════════════════ EXERCISE AND WRAP-UP
  D.section('Exercise and wrap-up', '');

  s = D.slide(
    'Text left',
    'Your turn: the robot is worse than doing nothing',
    [
      'The weeding robot drives over 10 metres of lettuce with 60 weeds. The program runs without an error, and still the farmer loses money.',
      'If the robot stays in the garage, the weeds cost **600 cents**. If it works as delivered, the damage is **1,359 cents**.',
      '**Can you get below 200?** You change five numbers. You do not need to write a program.',
      'Nothing is collected and nothing is graded.',
    ],
    `THE EXERCISE (2 min)
The recording shows a run with two repairs already made: the valve opens earlier, and the threshold is 0.87. Upper left: what the camera sees and what the network says. Blue: liquid. Red: a lettuce that was hit.
FILES: the folder E5_which_weed. Open worlds/bed.wbt in Webots, press play, and read the report at the end. One run takes 24 simulated seconds.
THE HIDDEN PROBLEM in the delivered program: the valve needs 0.15 seconds, and the robot does not know it. Let the students find it by looking at the blue spots. If they are stuck, ask: "Where does the blue lie, compared with the weeds?"
The bed is the same for everybody, so results can be compared. The second world, young_bed.wbt, is the field of the other farmer.`,
  );
  await H.fig(s, G + 'E5_slide50_simulation_rec.gif', 'Recording of the exercise: the weeding robot drives over the bed, the display shows the camera picture with boxes and scores', {
    cap: 'Recorded in the simulator Webots.',
    key: 'The robot sees well. **So why does it lose money?**',
  });

  s = D.slide(
    'Title only',
    'Five numbers, and one bill at the end',
    null,
    `THE FIVE NUMBERS (2 min)
SPEED: metres per second. CUT: the threshold. LEAD: how many seconds earlier the valve gets its order. NOZZLE: width of one nozzle in centimetres (30, 10 or 5). ROWS: may the robot use the planting plan?
Two more numbers are the prices: MISS = 10 cents for a weed that stays, KILL = 60 cents for a dead lettuce.
THE BILL counts both mistakes and also the work: one second costs 1 cent, 10 millilitres of liquid cost 1 cent. As delivered: 49 x 10 + 14 x 60 + 24 + 5 = 1,359 cents.
The numbers stand at the top of the file controllers/weeder/weeder.py. After each change load the world again (Ctrl+Shift+T).
Change ONE number at a time. Otherwise you do not know which one helped.`,
  );
  D.table(
    s,
    [
      ['Number', 'What it means', 'As delivered', 'Topic'],
      ['**LEAD**', 'How many seconds earlier does the valve get its order?', '0.0', 'The weed arrives later'],
      ['**CUT**', 'From which score on does the robot spray?', '0.5', 'The threshold'],
      ['**SPEED**', 'How fast does it drive, in metres per second?', '0.5', 'Everything comes late'],
      ['**NOZZLE**', 'How wide is one nozzle, in centimetres: 30, 10 or 5?', '10', 'Neighbours'],
      ['**ROWS**', 'May the robot use the planting plan?', 'no', 'Two clues'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.7, 5.6, 1.9, 2.93], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, '**The bill:** 10 cents for every weed that stays, 60 cents for every dead lettuce, and a little for time and liquid.', 5.1, 0.75, 18.5);
  key(s, 'Change **one** number at a time. Otherwise you do not know which one helped.', 5.98, 0.65, 18);

  s = D.slide(
    'Title only',
    'Predict first: what will each change do?',
    null,
    `PREDICT (4 min)
Each student writes down a guess for each line: better or worse than the line before, and why. Two minutes alone, then compare in pairs.
Then run it, at home or in the laboratory. After each run write the result beside the guess.
The results are on the next slide. If you read this at home: do not turn the page before you have made your guesses.
Keep each good change and go on from there.`,
  );
  U.steps(
    s,
    [
      ['1', 'LEAD = 0.15', 'How far does the robot drive in 0.15 seconds? What changes when the order comes earlier?', X.S],
      ['2', 'CUT = 0.87', 'More weeds will stay. Can the bill still fall?', X.T],
      ['3', 'SPEED = 1.0', 'Twice as fast, half the time. Is it cheaper?', X.A],
      ['4', 'NOZZLE = 5', 'Back to 0.5 metres per second, with thin nozzles. Who stands beside the weed?', AMB],
      ['5', 'ROWS = True', 'Nozzle 10 again. What does the farmer know that the camera does not see?', X.OK],
      ['6', 'The young bed', 'All good changes, but lettuces two weeks younger. With ROWS and without.', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    0.74,
    0.11,
    3.6,
    { f1: 19, f2: 17.5, fd: 18 },
  );

  s = D.slide(
    'Title only',
    'Measured: what each change did',
    null,
    `RESULTS (4 min)
All values measured in Webots R2027a with the worlds of the exercise: 99 lettuces, 60 weeds. The program always gives the same result for the same numbers.
0. AS DELIVERED: 49 weeds missed. 35 of them because the shot landed beside them.
1. LEAD = 0.15: 14 missed, 10 killed. Now it hits what it wants to hit, and it is still worse than doing nothing (600).
2. CUT: 0.3 gives 970, 0.7 gives 479, 0.87 gives 398, 0.95 gives 387 cents. The formula says 0.86. 11 cents of difference are chance (E5.G1).
3. SPEED 1.0: 678, because shots get longer and hit neighbours. 0.25 gives 421: slower brings nothing. 2.0 gives 1,156.
4. NOZZLE 5: 336. NOZZLE 30: 1,486.
5. ROWS: 159. With 5 cm nozzles as well: 106, and no lettuce is lost.
6. YOUNG BED: 3,572 without the plan, 309 with it.
CHEAP CROP (KILL = 2): 224 with CUT 0.87, 152 with CUT 0.17. The best threshold has moved, as the formula says.
Ask: "Which change was the best for the least work?" and "Which one would you never find by training a better network?"`,
  );
  D.table(
    s,
    [
      ['What was changed', 'Weeds missed (of 60)', 'Lettuces killed (of 99)', 'Bill in cents'],
      ['**0** as delivered', '49', '14', '1,359'],
      ['**1** LEAD = 0.15', '14', '10', '769'],
      ['**2** and CUT = 0.87', '19', '3', '398'],
      ['**3** and SPEED = 1.0', '18', '8', { t: '678', color: X.A }],
      ['**4** or NOZZLE = 5', '19', '2', '336'],
      ['**5** or ROWS = True', '7', '1', { t: '**159**', fill: 'D3EDE0' }],
      ['**6** young bed, without and with ROWS', '24 and 4', '55 and 4', '3,572 and 309'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.6, 2.5, 2.7, 2.33], fs: 18, rowH: [0.48, 0.54, 0.54, 0.54, 0.54, 0.54, 0.54, 0.54], align: ['left', 'center', 'center', 'center'] },
  );
  D.txt(s, 'Lines 3, 4 and 5 each start from line 2. Line 6 starts from line 2 too. Doing nothing costs 600 cents.', { x: 0.6, y: 5.75, w: 12.13, h: 0.35, fontSize: 16, color: X.G });
  key(s, 'The two best changes need no better network: **a delay that is known, and a plan that is known.**', 6.15, 0.6, 17.5);

  s = D.slide(
    'Text left',
    'The whole exercise in one picture',
    [
      'Four times the same bed, the same camera, the same network.',
      '**1,359:** the liquid lands too late.',
      '**769:** it lands in the right place, but the robot sprays too easily.',
      '**398:** the robot takes into account what a mistake costs.',
      '**159:** it also uses the planting plan.',
      'A threshold exchanges one mistake for the other. **New information makes both smaller.**',
    ],
    `THE PICTURE TO REMEMBER (3 min)
Each strip is the bed seen from above. Red: lettuces that were hit. Blue: liquid. Brown: weeds that were hit. Green plants between the rows: weeds that stay. The bill on the right grows while the robot drives. All positions were measured in Webots.
STRIP 1: the blue spots lie to the right of the weeds, always by the same distance. A constant error is good news: one number repairs it.
STRIPS 3 AND 4: fewer missed weeds AND fewer dead lettuces.
LAST QUESTION: "What would you do next?" Good answers: a second look from another side, the alarm that counts the shots, asking the farmer about plants in doubt.`,
  );
  await H.fig(s, G + 'E5_simulation_strips.gif', 'Animation: four runs over the same bed from above, with 1,359, 769, 398 and 159 cents', {
    cap: 'Red: a dead lettuce. Blue: liquid. Brown: a dead weed.',
  });

  s = D.slide(
    'Title only',
    'Six sentences to take home',
    null,
    `SUMMARY (4 min)
Show only the first words and let the students complete the sentences.
THE END OF THE COURSE as it exists so far: thank the students. A good last minute: every student says one word, the thing that he or she will remember. No comments, only listening.
A question that helps next year: which topic should be longer, which one shorter? Every topic is its own section, so this can be changed.
What comes next: E8, your own robot, from the idea to a demonstration.`,
  );
  H.takeaway(
    s,
    [
      ['E5.1', 'Ask how sure the robot is, and **what each mistake costs**. Then choose the threshold.', X.OK],
      ['E5.2', 'A robot pays for many equal pieces, or if it learns new ones cheaply. **Compare it with the best simple way.**', X.A],
      ['E5.3', 'Better **in what, for whom, at what cost?** Chance must divide the patients.', X.T],
      ['E5.4', 'The farther away a robot is, the more it must **decide by itself**.', X.S],
      ['E5.5', 'Many parts have civil and military uses. Know the rules, and **know your own limit**.', X.G],
      ['E5.6', 'Build something small that runs, and **show what does not work yet**.', X.INK],
    ],
    0.8,
    0.9,
  );

  const quizNotes = 'CHECK YOURSELF (3 min, or as homework)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on a slide after the questions.';
  H.quiz(
    [
      {
        name: 'field and factory',
        ask: [
          'A missed weed costs 20 cents, a dead plant 30. From which score on should the robot spray?',
          'A robot drives 0.8 metres per second, and its valve needs 0.2 seconds. How far past the weed does the liquid land?',
          'By hand 2.50 € for each piece. With a robot 0.50 €, and 8,000 € once. From how many pieces on is the robot cheaper?',
          'The network was sure, and the robot killed 55 young lettuces. How can it be sure and wrong?',
        ],
        notes: quizNotes,
      },
      {
        name: 'hospital, Mars, and you',
        ask: [
          'A study says: risk ratio 0.95, interval 0.70 to 1.30. What do you know now?',
          'Mars is 300 million kilometres away. How long do you wait for the answer to a question?',
          'A friend sends the drawing of a motor to a company abroad. Which question should come first?',
          'Which exercise of this course could become your first project? What would you change in it?',
        ],
        notes: quizNotes,
      },
    ],
    [
      '30 ÷ (30 + 20) = **0.6**. The dead plant stands on top.',
      '0.8 × 0.2 = **0.16 metres**. The order must come 0.2 seconds earlier.',
      '8,000 ÷ (2.50 − 0.50) = **4,000 pieces**.',
      'A high score means “it looks like the weeds in my examples”. Small lettuces were not among the examples.',
      'The interval contains 1: **no clear difference**. It does not prove that both are equal.',
      '300,000,000 ÷ 300,000 = 1,000 seconds one way, so 2,000 seconds: about **33 minutes**.',
      'Is this item, or this kind of knowledge, on an export list of my country? **Ask before sending.**',
      'Your own answer. Good: small, with one number that you measured, and with a list of what does not work.',
    ],
    `ANSWERS (3 min)
1. K / (K + M) with K = 30 for the dead plant and M = 20 for the missed weed.
2. Speed times time. The error grows with the speed, the 0.2 seconds stay.
3. The 8,000 euros are divided by the saving for each piece.
4. This is distribution shift: the field is different from the training examples. The score cannot tell you this.
5. Both a small help and a small damage fit the data. Perhaps there were too few patients.
6. The distance changes between 55 and 401 million kilometres.
7. Dual use: drawings and software can count as well as parts. Most motors are on no list, but asking is the duty of the sender.
8. There is no single right answer. Show it to one person this week.
The longer answers are at the end of the book.`,
  );

  D.terms(
    [
      ['Network', 'Here: a rule that a program has learned from examples. Ours has only three numbers.', 'E5.1'],
      ['Score', 'A number from 0 to 1. It says how much something looks like the examples of a class.', 'E5.1'],
      ['Threshold', 'The score from which on the robot acts. A person has to choose it.', 'E5.1'],
      ['Valve', 'A tap that a computer can open. It needs a short time until the first drop comes.', 'E5.1'],
      ['Distribution shift', 'The robot meets something that was not in its training examples.', 'E5.1'],
      ['Planting plan', 'The known places where a machine has put the plants.', 'E5.1'],
      ['Hectare', 'An area of 10,000 square metres, a square of 100 by 100 metres.', 'E5.1'],
      ['Robot cell', 'A workplace that does one complete job: arm, gripper, sensors, control and protection.', 'E5.2'],
      ['Integrator', 'A person or company that puts complete robot cells together for others.', 'E5.2'],
      ['Special machine', 'A machine that is built for one product. Expensive to make, cheap for each piece.', 'E5.2'],
      ['Pay-back time', 'The time until the savings are as large as the price.', 'E5.2'],
      ['Humanoid', 'A robot with the shape of a person.', 'E5.2'],
      ['Life cycle assessment', 'An account of everything that a product costs the environment, from the raw material to the scrap.', 'E5.2'],
      ['CO₂ equivalent', 'All gases that warm the climate, converted into the amount of carbon dioxide with the same effect.', 'E5.2'],
      ['Filter', 'A calculation that keeps one part of a signal, for example the slow part, and takes out the rest.', 'E5.3'],
      ['Randomised trial', 'A study in which chance decides which patient gets which treatment.', 'E5.3'],
      ['Risk ratio', 'The risk in one group divided by the risk in the other. 1 means: no difference.', 'E5.3'],
      ['95% interval', 'A range of values that fit the data. If it is wide, the study does not know much.', 'E5.3'],
      ['Delay', 'The time that a signal needs, or the time between an order and its effect.', 'E5.4'],
      ['Digital twin', 'A copy of a robot in the computer that is kept equal to the real one.', 'E5.4'],
      ['Dead reckoning', 'Finding the own position by adding up speed, direction and time, without a look from outside.', 'E5.4'],
      ['Current', 'Water that moves, like a wind in the sea.', 'E5.4'],
      ['Relay', 'A device that receives a signal and sends it on.', 'E5.4'],
      ['Dual use', 'Goods, software and knowledge that can serve both civil and military purposes.', 'E5.5'],
      ['Export control', 'Rules that say which goods, programs and drawings need a permission before they leave a country.', 'E5.5'],
      ['Humanitarian law', 'The part of international law that protects people in a war.', 'E5.5'],
      ['Open source', 'Software whose text everybody may read, use and change.', 'E5.6'],
      ['Portfolio', 'A small collection of your own projects that you can show.', 'E5.6'],
    ],
    `WORDS (for reading)
The words in bold from the main part. The number after the word is the topic where it is explained. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Robots in numbers', ids: ['ifr2026press', 'ifr2026industrial', 'ifr2026service', 'spectrum_unimate'] },
      { head: 'Field', ids: ['cogato2021', ['hpj2025', 'Statement of John Deere']] },
      { head: 'Factory and climate', ids: [['figure2025', 'Statement of the company'], ['siemens2026humanoid', 'Statement of the companies'], 'stuhlenmiller2021', 'ember2026', 'peiseler2024'] },
      { head: 'Hospital', ids: ['mohammed2026', 'catto2022', ['ostim_bama', 'Statement of the company']] },
      { head: 'Mars, water, disasters', ids: ['nasa2026', 'nasa_sojourner', 'verma2023', 'jpl2026', 'paull2014', 'nei_quince', 'nagatani2013'] },
      { head: 'Dual use', ids: ['eu2021-821', 'eucom2025', 'eu2024-1689', 'icrc_art36', 'icrc2026laws', 'usa2024laws', 'un2026laws', 'aa2026laws', 'aljazeera2026'] },
      { head: 'Jobs and first steps', ids: ['onet_engineer', 'onet_technician', 'ros_adopters', 'robocup_leagues', 'wro_association', 'gsoc2027', 'osrf_gsoc2026', 'trthaber2026', 'donanimhaber2026', 'dha2026', 'tubitak2209a'] },
      {
        head: 'Pictures and tools',
        ids: ['menagerie', 'webots_github'],
        lines: [
          'Robot arm in the opening picture of E5.2: Panda (Franka Robotics), model from the MuJoCo Menagerie, Apache 2.0.',
          'The weeding robot, the plants and all other drawings and animations: made for this course, programs in the folder source/E5.',
          'Icons, recoloured: Material Design icons (Google, Apache 2.0).',
        ],
      },
    ],
    `SOURCES
Every number on the slides has its source here, or is our own calculation or simulation. The programs are in the folder source/E5; the numbers are printed by E5_numbers.py. Prices in E5.1 and E5.2 are examples.
Statements of companies are marked as such and were not checked by us. Web pages were read in December 2026.`,
  );

  // ═════════════════════════════ GO DEEPER
  await require('./E5_deck_slides_deeper.js')(H, U, J);

  await D.save(path.join(__dirname, '../decks/E5_Where_Do_Robots_Work.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
