// E8.6 "Can somebody else build it again?"
module.exports = async (H, L) => {
  const { D, X, A, G, md, W, opener } = H;
  let s;
  D.section('Can somebody else build it again?', 'E8.6');
  s = opener('E8.6', 'Can somebody else build it again?', ['A robot that nobody can build again ends with the course. We look at what another person needs, which licence says yes, and what you can do next.'], 'About 17 minutes', `E8.6 (17 min)
The picture: one robot is built, the other one is a drawing. The drawing is what we give to the next group.
The next group can be your own, in one year.`);
  await D.fit(s, A + 'E8_topic6_opener.png', 7.3, 1.2, 5.4, 5.0, 'Two robots beside each other: one is built, the other one is only a drawing with blue lines');

  s = D.slide(
    'Text left',
    'What another person needs',
    [
      '**The sentence**, and the result: “9 of 10 runs, on this floor”.',
      '**The parts list** with the numbers that count.',
      '**Drawings that can be changed**, not only pictures of them. The wiring page, and photographs from above with a ruler.',
      '**The program** with its version, and how you calibrated.',
      '**The order of building**, and **what did not work**.',
    ],
    `ONE FOLDER (3 min)
The picture is an invented folder for Bookworm. Go through it from top to bottom and ask for each line: "Do we already have this?"
Test it in the same way as the robot: give the folder to a person who was not there. Can this person say after ten minutes what the robot does, what it costs, and what to buy first?
Pictures: photograph the wiring from above before the upper plate closes it. Put a ruler into the picture.
The calibration numbers belong to one robot. The next robot needs its own. So write how you measured them.
The folder is part of the project, not work after the project. In the plan each week ends with ten minutes for it.`,
  );
  await H.fig(s, A + 'E8_topic6_folder.png', 'A folder with the name bookworm: sentence and test, parts list, drawings, wiring, program with version and calibration, order of building, what did not work, licence', {
    cap: 'An example. The sheets of the exercise can be part of it.',
    key: 'Test the folder like the robot: give it to somebody who was **not there**.',
  });

  s = D.slide('Title only', 'A parts list that works', null, `TWO LISTS (2 min)
Read the left column and ask: "What do I buy?" Nobody can answer.
Then the right column. Now another shop is possible, also in another country, also in two years.
The second line is the most important one. The shop of the first group may close, the number stays.
Write the date next to the price, and write which part you would not buy again.`);
  L.table(
    s,
    [
      ['A line that does not help', 'A line that helps'],
      ['Motor, from the shop near the station', '2 gear motors, 12 V, 126 rpm, 0.41 N m at stall, 1.0 A at stall, shaft 4 mm with a flat side, counter'],
      ['Battery', 'Pack 11.1 V, 2.6 Ah, 3 A for a long time, protection board (off at 5 A), with its own charger'],
      ['Some screws', '12 screws M3 × 10 mm, 12 nuts M3'],
      ['Cable', 'Red and black, 0.75 mm², together 1 m; chosen with our technician'],
    ],
    [4.2, 7.93],
    { fs: 18, rowH: 0.82 },
  );
  L.key(s, 'Add the date, the price, and one more column: “**would we buy it again?**”', 5.75, 0.8);
  H.src(s, 'Example lines for Bookworm. The cable is an example, no advice for your robot.');

  s = D.slide('Title only', 'Write down what did not work', null, `THE MOST USEFUL PAGE (2 min)
People write about what worked. The next group then makes the same mistakes again, because nobody warned them.
The four lines come from our own calculations and simulator runs for this lecture. Your page will have other ones.
QUESTION: "Is it embarrassing to publish mistakes?" Ask who has already saved an evening because somebody on the internet described a mistake.
A report with only successes is also less believable. Tests of E3.2 and E4.6 say the same.`);
  L.table(
    s,
    [
      ['We tried', 'What happened', 'What we do now'],
      ['Four small cells as battery', 'The computer started again at the ramp', 'A pack with a small internal resistance'],
      ['Finding the table only by counting', '25 of 60 robots arrived', 'A tape on the floor, 60 of 60'],
      ['Larger wheels, 80 in place of 65 mm, with plastic motors', '54 of 60 arrived, before it was 60', 'Back to 65 mm'],
      ['Full power at the start with the fast motor', 'The battery switched off', 'One second of soft start'],
    ],
    [4.4, 4.2, 3.53],
    { fs: 18, rowH: 0.78 },
  );
  L.key(s, 'This page saves the next group more time than all the others.', 5.6, 0.8);
  H.src(s, 'Results of our simulator, see the exercise');

  s = D.slide('Title only', 'Without a licence, what may others do?', null, `THREE LICENCES (4 min)
Ask the question of the title first. Many people think: it is on the internet, so I may use it.
Without a licence the author keeps the rights. The laws of most countries know exceptions, for example for teaching or for private use, and a platform can have its own rules. They differ from country to country. So the safe answer is: ask the owner.
A licence is a text that says yes, and under which conditions. You do not write it yourself, you choose one and put its text into the folder.
Programs: with MIT, BSD or Apache 2.0 everybody may use, change and sell, and must keep your name and the licence text. Apache 2.0 also wants a note in each changed file. BSD-3 also says: do not use our names to advertise your product.
Drawings and boards: CERN-OHL exists in three kinds. P: do what you like, keep the notices, and when you pass on a changed design, add the date and what you changed. W and S: who passes on a changed design must share it, too. S asks for more than W. Nobody has to send the changes back to you: they must give them to the people who get the design or the robot.
Texts and pictures: CC BY 4.0 means everybody may use them and must give your name, a link to the licence, and a note about changes. Example: "Wiring page of Bookworm, group 2, CC BY 4.0 (link), colours changed".
Before you publish: were you alone? Ask the group, the school, and the owner of each file that you took over.
This is a short overview and no legal advice. E8.G9 has more. E4.3 has a table of licences of programs.`);
  L.table(
    s,
    [
      ['What it is', 'A usual licence', 'It says'],
      ['The program', 'MIT or BSD-3', 'Use, change, sell. Keep name and licence text'],
      ['The program', 'Apache 2.0', 'The same, and mark changed files'],
      ['Drawings, circuit boards', 'CERN-OHL version 2: P, W or S', 'Keep the notices, say what you changed. W and S: share the changed design, too'],
      ['Texts and pictures', 'CC BY 4.0', 'Give the name, a link to the licence, and the changes'],
      ['Work of other people', 'Their own licence, or none', 'Read it. None: ask the owner first'],
    ],
    [3.0, 4.0, 5.13],
    { fs: 17, rowH: 0.7 },
  );
  L.key(s, 'No licence means: **ask first**. The law knows exceptions, but do not count on them. (An overview, no legal advice.)', 5.7, 0.8, 17.5);
  H.src(s, H.cites('choosealicense_none', 'osi_mit', 'apache2', 'cern_ohl', 'ccby4'));
  D.deeper(s, 'E8.G9', 'Open hardware and licences');

  s = D.slide('Title only', 'The same robot, one step further', null, `VERSION 3, 4, 5 (2 min)
Now you can open the list "version 3".
Each step changes one thing and needs other lectures. The base stays the same: this is the reward for clean interfaces.
A laser scanner and a Linux computer need more current and more money. So the budgets of E8.2 start again at the first line.
The third step brings people into the game: E2 and E3 come before the motor is switched on.
QUESTION: "Which step would you take, and which budget breaks first?"`);
  H.rows(
    s,
    [
      ['It comes back', 'Bring the empty tray to the desk. Only the program changes', X.S],
      ['It waits', 'Somebody stands in the way: stop, wait, go on. C6.1', X.S],
      ['It has a map', 'Laser scanner and Linux computer. C4.2, C5.1, D4.1', X.T],
      ['It finds the book', 'A camera reads the number on the back. C3.5, C3.6', X.T],
      ['It meets people', 'Distance, speed, a light that shows what it wants. E2.1, E3.1', X.A],
      ['Two of them', 'Who goes first at the ramp? E1.4', L.AMB],
    ],
    0.6,
    1.35,
    12.13,
    0.72,
    0.11,
    3.0,
    { f1: 19, f2: 19 },
  );

  s = D.slide('Title only', 'After the course', null, `WHAT COMES NEXT (3 min)
Competitions give a task, a date and other people. RoboCupJunior is for school students up to 19 years, and it also has a rescue league in the simulator. RoboCup has leagues for universities. In Türkiye TEKNOFEST has many competitions with robots. Look at the dates on their own pages.
Open robots: OpenBot uses an old telephone as its computer. Duckietown is a small town with small robots for teaching. Both show their parts lists and programs.
The third way costs nothing and is the best one for learning: explain your robot to somebody. Give the folder to the next group and help them for one hour.
End with a question: "Which sentence will you write tonight?"`);
  await L.three(
    s,
    [
      ['Take part', ['A competition gives you a task, a date and other teams.', 'RoboCupJunior (up to 19 years, also in a simulator), RoboCup, TEKNOFEST.'], md.MdEmojiEvents, X.P],
      ['Build another one', ['Learn from open robots with parts lists and programs.', 'OpenBot: a telephone is the computer. Duckietown: small robots in a small town.'], md.MdPrecisionManufacturing, X.A],
      ['Help the next group', ['Give them your folder, and one hour of your time.', 'You find out what you have really understood.'], md.MdDiversity3, X.S],
    ],
    1.45,
    3.8,
    18.5,
  );
  L.key(s, 'The next robot begins like this one: with **one sentence that can be tested**.', 5.5, 0.85, 20);
  H.src(s, H.cites('robocupjunior', 'robocup_site', 'dha2026', 'openbot_site', 'paull2017'));
};
