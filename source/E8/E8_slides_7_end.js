// E8: exercise, sentences to take home, check yourself, words, sources
module.exports = async (H, L) => {
  const { D, X, A, G, md, W } = H;
  let s;
  // ═════════════════════════════ EXERCISE
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Exercise: build before you buy',
    [
      '**Guess first,** because the first run starts by itself. The cheapest list (90 euros, four small cells with 6 V) drives 2 m on the flat floor. After how many **seconds** does it arrive? How low does its **voltage** fall? Below 4.5 V the computer starts again.',
      'Then open //library.wbt// in Webots.',
      'Now you have **150 euros** and a shop with motors, wheels, batteries and computers. The panel shows six budgets, and the robot drives with exactly your parts. You need **no hardware**.',
    ],
    `EXERCISE (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1, the cheapest list on the flat floor. So collect the guesses first, and do not tell the result. Facts for the guess: the target is 0.35 m/s, and the program takes one second to reach it. At most 12 s are allowed.
The shop has 4 motors, 3 kinds of wheels, 4 batteries and 2 computers. The six budgets are money, torque, time, current, voltage dip and space.
Folder: source/webots_exercises/E8_build_before_you_buy, world worlds/library.wbt. The README has the start and all experiments.
The control panel opens by itself in the browser. All values can also be changed at the top of the program bookworm.py.
The robot in the picture has the list for 147 euros.
Groups that build a real robot put their own parts into the file parts.py. Then the shop is their shop.
Also in the folder: seven sheets to fill in, and three first programs for a real board.`,
  );
  await H.fig(s, G + 'E8_exercise.gif', 'Bookworm drives through the simulated library, up the ramp and to the table', {
    cap: 'The world of the exercise: 6 m, one ramp, one table',
    key: 'The race: which is the **cheapest** list that brings the first ten robots with unequal parts to the table?',
    src: H.cites('webots_github'),
  });

  s = D.slide('Title only', 'Nine experiments', null, `THE EXPERIMENTS (2 min)
For each experiment the panel first asks what you expect. Choose an answer before you press Run.
Experiments 1 to 5 belong to E8.2. In class: 1, 2 and 4, about 15 minutes.
Experiments 6 to 8 belong to E8.4. Experiment 7 is the longest: six robots of another group, each one with another fault. Each test costs minutes, and the winner needs the fewest.
Experiment 9 is for people who like to program: four numbers go in, the answer is yes or no. Let them guess first. (The rule as delivered is right for 19 of 48 lists.) It judges only torque and turns, not whether the list can be built.
Do not read the last lines of the README before experiments 7 and 9. The answers are there.`);
  L.four(
    s,
    [
      ['1–3', 'Small first', 'The cheapest list on the flat floor, then with the ramp, then with a better battery.', X.S],
      ['4–5', 'Three better motors', 'Which one does the job? What does a soft start change, and what if a wheel is stuck?', X.A],
      ['6', 'Unequal parts', 'Three robots from the same list. How many of them arrive?', X.T],
      ['7', 'Six robots, six faults', 'Find each fault with few measurements. The minutes are counted.', X.A],
      ['8', 'Repair with a number', 'One wheel is too small. The program is told so.', X.S],
      ['9', 'Your own rule', 'Is this motor strong enough? Your function judges 48 lists.', X.T],
    ],
    1.35,
    1.5,
    1.65,
    17,
  );

  s = D.slide('Title only', 'Seven sheets for your own robot', null, `THE SHEETS (2 min)
Folder sheets in the exercise. Each sheet is a file that opens in every browser, also without a network. Click into a field, write, save it or print it.
Grey text in a field is an example of Bookworm. Your own value goes over it.
Sheets 1 and 2 in the first two weeks, 3 and 4 while building, 5 from the first start to the end, 6 when the version is frozen, 7 for the day.
Sheet 4 has a line for the name of the qualified person who has checked the electric part.
A teacher can use sheets 1, 4 and 6 as three meetings with each group.`);
  L.table(
    s,
    [
      ['Sheet', 'When', 'It holds'],
      ['1  Wish and test', 'week 1', 'the sentence, three versions, what counts as a run'],
      ['2  Parts list', 'week 1', 'parts, numbers, weight and price; adds them up'],
      ['3  Order of building', 'week 5', 'eight steps with their tests'],
      ['4  First start', 'week 6', 'checks, name of the qualified person, values of the healthy robot'],
      ['5  Fault diary', 'weeks 6 to 14', 'what we saw, measured, changed'],
      ['6  Test runs', 'week 12', '20 runs, and what they prove'],
      ['7  Day of the demonstration', 'week 14', 'place, box, times, plan B'],
    ],
    [3.9, 2.0, 6.23],
    { fs: 18, rowH: 0.62 },
  );

  // ═════════════════════════════ WRAP-UP
  D.section('To take home', '');
  s = D.slide('Title only', 'Sentences to take home', null, `SENTENCES (2 min)
Let six students read one sentence each. After each one ask: "What did we see today that shows this?"
E8.1: 34 and 56 days, 14 weeks. E8.2: the cheapest list at the ramp, 60 robots. E8.3: eight steps. E8.4: one push. E8.5: 9 of 10, 41%. E8.6: the folder.`);
  H.takeaway(
    s,
    [
      ['E8.1', 'Write one sentence that can be tested. Then make the first version small enough to be ready in half of the time.', X.INK],
      ['E8.2', 'Begin with the load. Add the shares of torque and turns: at most 85%. And look at the battery while it works.', X.A],
      ['E8.3', 'One new part at a time, and after each step a test. The first start is with the wheels in the air.', L.AMB],
      ['E8.4', 'Look, measure, then repair one thing. A good test uses only a few parts.', X.S],
      ['E8.5', 'Freeze the version early. Say how many runs worked. Have a plan B.', X.T],
      ['E8.6', 'What somebody else can build again lives longer than the course.', X.OK],
    ],
    0.78,
    0.88,
  );

  H.quiz(
    [
      {
        name: 'wish, parts, plan',
        ask: [
          'Is this a sentence that can be tested? “The robot waters the plants reliably.” Make a better one.',
          'A wheel has a radius of 5 cm and must push with 2 N. How much torque is this? Is a motor with 0.4 N m (held) good, if you need half of its turns?',
          'Four small cells: 6 V at rest, internal resistance 1.1 Ω. How much voltage is left at 2 A? The computer needs 4.5 V.',
          'You can order only from week 5 on. Which version do you plan for the demonstration, and why?',
        ],
      },
      {
        name: 'building and faults',
        ask: [
          'Why is the converter tested before the computer is connected to it?',
          'You push the robot 1 m. The left counter says 100 cm, the right one says 100 cm. The robot still turns left when it drives. Which fault is still possible?',
          'After 3 m the middle mark is 20 mm beside the string. The wheels are 18 cm apart. How much do the wheels differ?',
          'A robot had 10 good runs of 10. Somebody changes one line of the program. What do you know now?',
        ],
      },
    ],
    [
      'No number in it. Better: “It gives three plants 100 ml of water each, every morning, on 9 of 10 days.”',
      '2 N × 0.05 m = 0.1 N m. Shares: 25% + 50% = 75%. Yes, it is below 85%.',
      '6 − 1.1 × 2 = 3.8 V. The computer starts again.',
      'Version 1. In our calculation: ready in 58% of the cases, version 2 in 8%.',
      'A wrong voltage can destroy the computer.',
      'A weak motor, a wheel that slips under load, or noise. Next: wheels in the air.',
      '8 × 0.18 × 0.020 / 3² = 0.0032, so 0.3%.',
      'Almost nothing: the ten runs belong to the old version.',
    ],
    `ANSWERS (4 min)
1: many answers are right, if somebody else could test them.
2: E8.2, force times radius. 0.1 N m is 100 mNm.
3: E8.2, voltage under load.
4: E8.1, order the slowest part first.
5: E8.3, eight steps.
6: E8.4. The motors have no power in the push test. So a fault that shows up only with power is still possible: a weak motor or driver, a wheel that slips under load, noise of the running motor in the counter wire, or a mistake in the program.
7: E8.4 and E8.G3. The robot turns to the side of the smaller wheel.
8: E8.5, freeze the version.`,
  );

  D.terms(
    [
      ['Requirement', 'A sentence about the robot that somebody can test and answer with yes or no. It has a number or a place in it.', 'E8.1'],
      ['Torque', 'The turning effect of a force: the force at the wheel times its radius, in newton metres (N m).', 'E8.2'],
      ['Stall', 'The shaft of the motor is held and cannot turn. The motor has its largest torque, takes a large current, and only makes heat.', 'E8.2'],
      ['Internal resistance', 'How much voltage the battery, its plugs and its switch lose for each ampere. In ohm (Ω).', 'E8.2'],
      ['Reserve', 'What is left of a part when it has done its job. Our rule for a motor: at least 15%.', 'E8.2'],
      ['Converter', 'A small board that makes a fixed lower voltage out of the battery voltage, for example 5 V for the computer.', 'E8.3'],
      ['Fuse', 'A part near the battery that opens the circuit when too much current flows. It protects the wire behind it.', 'E8.3'],
      ['Common minus (GND)', 'The minus side of all parts, connected at one point. Without it the signals have no meaning.', 'E8.3'],
      ['Soft start', 'The program raises the speed slowly, for example within one second. The current stays small.', 'E8.3'],
      ['To calibrate', 'To measure the error of your own robot, and to put a number against it into the program.', 'E8.4'],
      ['To freeze', 'From this day on nobody changes the robot, except to repair a fault. Then all tests start again.', 'E8.5'],
      ['Licence', 'A text that says what other people may do with your work, and under which conditions.', 'E8.6'],
    ],
    `WORDS (1 min)
For reading. Each word has the number of the topic where it is explained.
The Turkish words are in the glossary of the course.`,
  );

  D.sources(
    [
      { head: 'Good places to continue', ids: [['webots_tutorials', 'Build a robot in the simulator, step by step'], ['openbot_site', 'A small open robot with parts list and programs'], ['paull2017', 'Small robots and a small town for teaching']] },
      { head: 'Planning', ids: ['buehler1994', 'kelley1959'] },
      { head: 'Data sheets and product pages, opened on 27 December 2026', ids: ['openimpulse_jga25', 'pololu_25d', 'pololu_4885', 'seeed_jga25', 'adafruit_3777', 'pololu_3691', 'pololu_4036', 'ti_drv8876', 'pico2_page', 'pico2w_datasheet', 'rpi_zero2w', 'rpi_power', 'notebookcheck_pi2026', 'sparkfun_hcsr04', 'micropython_machine', 'pololu_3415', 'energizer_e91'] },
      { head: 'Safety', ids: ['hse_indg249', 'ul_3dprint2020', 'govuk_ebike'] },
      { head: 'Measuring and testing', ids: ['borenstein1996', 'clopper1934', 'hanley1983', 'ott2009', 'protolabs_tolerances'] },
      { head: 'Sharing', ids: ['oshwa_definition', 'cern_ohl', 'choosealicense_cernohl', 'choosealicense_none', 'osi_mit', 'osi_bsd3', 'apache2', 'ccby4'] },
      { head: 'Competitions', ids: ['robocup_site', 'robocupjunior', 'dha2026'] },
      {
        head: 'Pictures and tools',
        ids: ['webots_github', 'material_icons'],
        lines: ['Bookworm, all pictures, animations and calculations: made for this course, programs in the folder source/E8. Product names are examples and no advice to buy.'],
      },
    ],
    `SOURCES
Product pages were opened on 27 December 2026. Prices and data change.
Details to every number: source/E8/E8_facts_and_sources.md.`,
  );
};
