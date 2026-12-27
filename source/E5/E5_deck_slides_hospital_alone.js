// E5.3 in the hospital, E5.4 where nobody can help
module.exports = async (H, U, J) => {
  const { D, X, A, G, md, W, src, opener, HX } = H;
  const { AMB, key, cards, steps, bar } = U;
  let s;
  // ═════════════════════════════ E5.3
  D.section('E5.3 In the hospital', 'E5.3');

  s = opener(
    'E5.3',
    'In the hospital',
    ['Here a mistake can hurt a person who came for help. So a person keeps the last word, and every claim needs a study.'],
    'About 15 minutes',
    `TRANSITION (1 min)
A long thin instrument goes through a small hole and sews inside. The green ring is the point that must not move: the skin of the patient.
Ask: "Who controls this movement?" In almost all systems of today it is a surgeon who sits some metres away.
If somebody in the class has a relative in hospital, this topic can be personal. Keep the tone calm.
Lecture E7 goes on from here: surgery robots, exoskeletons, prostheses, care. Here we take only what every engineer should know: who decides, and how do we know that a robot helps?
Nothing in this topic is medical advice.`,
  );
  await D.fit(s, G + 'E5_slide20_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a surgical instrument moves around a fixed point and makes stitches');

  s = D.slide(
    'Text left',
    'The surgery robot follows a hand',
    [
      'The surgeon sits at a desk with two handles. A computer passes each movement on to thin instruments inside the patient.',
      '**Smaller:** in our example the hand moves 20 millimetres, and the instrument moves 4.',
      '**Calmer:** every hand trembles a little. A **filter** (a calculation that takes out the fast part) keeps the slow movement that was meant.',
      'The surgeon decides all the time. In almost all systems of today the robot does not choose what to cut.',
    ],
    `WHO DECIDES? (3 min)
The animation is our own simulation, no product. The meant path takes 6 seconds. The trembling has 8 to 11 vibrations per second.
Mean distance from the meant path: hand 0.51 millimetres, instrument 0.02 millimetres after scaling and filtering. The filter makes the movement 0.14 seconds late. Real systems are much faster than our simple filter.
The filter is the low-pass filter of A3.3: smooth means late.
A small experiment: draw an eight of 5 millimetres, then one of 25 millimetres with the whole arm. Which one is better compared with its size? This is why making the movement smaller helps.
E7 has the details: the hole in the skin, feeling the force, and the levels from "follows the hand" to "does one step alone".`,
  );
  await H.fig(s, G + 'E5_slide21_topic3_tremor.gif', 'Animation: the trembling path of a hand on the left, the smooth and smaller path of the instrument on the right', {
    key: 'It is a very exact **tool**. The surgeon operates.',
    src: 'Own simulation. Not a real product.',
  });

  s = D.slide(
    'Title only',
    'Many hospital robots never touch a patient',
    null,
    `OTHER HELPERS (3 min)
PHARMACY: stores thousands of boxes and takes out the right one.
TRANSPORT: laundry, meals, blood samples. You know this robot: it is the courier of C6 and E4.
WALKING AGAIN: after a stroke a patient repeats the same step very often. A machine moves the legs, a physiotherapist decides how. One example is the RoboGait system from Ankara. Its maker says that only trained physiotherapy staff may use it.
RADIATION: an arm moves the source of the beam around the patient.
PROSTHESIS: an artificial hand that measures the muscles of the arm.
AT HOME: help with standing up, reminders, video calls. Much of it is still research.
Ask: "Which one would help the most people in our town?" There is no single right answer.
This slide describes technology. It is not medical advice.`,
  );
  await cards(
    s,
    [
      ['Pharmacy robot', 'Takes the right box from thousands of boxes.', md.MdLocalPharmacy, X.S],
      ['Transport robot', 'Brings laundry, meals and blood samples. Nurses walk less.', md.MdLocalShipping, X.S],
      ['Walking trainer', 'Moves the legs of a patient again and again, as the therapist sets it.', md.MdDirectionsWalk, X.T],
      ['Radiation robot', 'Moves the source of the beam around the patient.', md.MdFlare, X.A],
      ['Artificial hand', 'Measures the muscles of the arm, and opens or closes.', md.MdPanTool, X.T],
      ['Helper at home', 'Helps with standing up, reminds, calls. Often still research.', md.MdHome, X.G],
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
  key(s, 'Heavy, dull, the same way every day: **good first jobs for a robot**, in a hospital too.', 5.8, 0.8);

  s = D.slide(
    'Text left',
    'Why chance must divide the patients',
    [
      'Does a robot help? Compare patients **with** robot and **without**. But who decides which patient gets the robot?',
      '**A person chooses:** perhaps the robot gets the easy cases. In the picture 5 hard cases are on one side and 15 on the other. The robot side looks better, even if the robot does nothing.',
      '**Chance decides:** hard and easy cases spread over both groups. Not perfectly (12 and 8), but no person has pushed them.',
      'Such a study is called a **randomised trial**.',
    ],
    `RANDOMISED TRIAL (3 min)
Let the animation run, then ask: "On which side would you like to be compared?"
40 invented patients, 20 of them hard cases. Left: a person prefers the robot for easy cases, 5 of 20 against 15 of 20 hard cases. Right: chance, 12 against 8. With more patients the two groups become more and more alike.
In a real trial the patients are informed and agree, an ethics committee checks the plan, and the plan is written down before the first patient.
YOU KNOW THE SAME PROBLEM from robot tests (D2.9): if you test your own program on the easy cups and the old program on the difficult ones, the result says nothing about the program.
Another useful habit: say how many runs you left out, and why.`,
  );
  await H.fig(s, G + 'E5_topic3_chance.gif', 'Animation: forty patients are divided into two groups, once by a person and once by chance; dark dots are hard cases', {
    cap: 'Dark: a hard case. Light: an easy case. All patients are invented.',
  });

  s = D.slide(
    'Text left',
    '13 studies together: what changed, and what did not?',
    [
      'A review from January 2026 puts 13 randomised trials together: **2,965 patients** with bowel cancer. Eight of the trials come from China and Korea. The review compares keyhole surgery with a robot and without.',
      '**Change to open surgery:** about half as often with the robot (0.52).',
      '**Problems afterwards:** 0.95. The line crosses 1, so there is **no clear difference**.',
      '**Time:** 39 minutes longer with the robot, on average.',
    ],
    `READ THE PICTURE (3 min)
Each point is a risk with the robot divided by the risk without it: the risk ratio. 1 means equal. The line shows the 95% interval: values that fit the data.
"Change to open surgery" means: the surgeon starts through small holes and then has to make a large cut.
NUMBERS from the paper (Mohammed and others, 2026): change to open surgery 0.52 (0.35 to 0.78), 12 trials, 2,828 patients. Complications after the operation 0.95 (0.76 to 1.19). Time 39.3 minutes longer (17.5 to 61.0), 13 trials, 2,965 patients: 1,487 with robot, 1,478 without. Trials from China (4), Korea (4), Denmark (2), Egypt, Spain and one from several countries.
LIMITS: mostly cancer of the last part of the bowel; the times differ very much between the trials; surgeons were at different points of their learning.
"No clear difference" does not mean "proved equal".
This is one kind of operation. Do not carry the result over to others. Not medical advice.`,
  );
  await H.fig(s, A + 'E5_topic3_forest.png', 'Two results as points with intervals: change to open surgery 0.52 from 0.35 to 0.78, problems afterwards 0.95 from 0.76 to 1.19, the line at 1 means no difference', {
    cap: 'Point: best estimate. Line: values that also fit the data (95% interval).',
    key: 'Better in **one** point, equal in another, slower in a third.',
    src: `${D.cite('mohammed2026')}: colorectal cancer, 13 randomised trials. Own drawing. Not medical advice.`,
  });
  D.deeper(s, 'E5.G6', 'read a medical study');

  s = D.slide(
    'Title only',
    'One careful study, and a careful answer',
    null,
    `ONE STUDY (2 min)
Catto and others, 2022, United Kingdom, nine hospitals, March 2017 to March 2020. 338 patients with bladder cancer were divided by chance: operation with robot or open operation. 305 of them are in the main result.
Main question, written down before: how many of the first 90 days is a patient alive and out of hospital? Middle value 82 days with robot, 80 without. Adjusted difference 2.2 days, 95% interval 0.50 to 3.85.
Wound problems: 5.6% against 16.0%. The cancer came back: 18% against 16%, no clear difference.
The authors write that the importance of the difference for patients remains uncertain.
Ask: "Would you buy the robot for these two days?" Then: "Whom would you ask before you decide?" Patients, nurses, surgeons, and the person who pays.
The way from an idea to a product with a CE mark is in E3.4, the hospital part in E7. Not medical advice.`,
  );
  H.big(s, 0.6, 1.35, 3.9, '82 and 80 days', 'alive and out of hospital, of the first 90. With robot and without', X.S, 1.5);
  H.big(s, 4.72, 1.35, 3.9, '5.6% and 16.0%', 'had problems with the wound', X.OK, 1.5);
  H.big(s, 8.84, 1.35, 3.89, '18% and 16%', 'the cancer came back: no clear difference', X.G, 1.5);
  D.txt(
    s,
    [
      '**The study:** 338 patients with bladder cancer in nine hospitals in the United Kingdom, 2017 to 2020. Chance decided between a robot and an open operation.',
      '**The main result:** about two days more at home with the robot. The authors write that it is uncertain how much this means for patients.',
      '**What a good study does:** it says before the first patient what will be counted.',
    ],
    { x: 0.6, y: 3.15, w: 12.13, h: 2.5, fontSize: 19, paraSpaceAfter: 10 },
  );
  key(s, 'Do not ask “Is the robot better?” Ask: **better in what, for whom, and at what cost?**', 5.75, 0.8, 19);
  src(s, `${D.cite('catto2022')}. Not medical advice.`, 0.6, 6.66);

  // ═════════════════════════════ E5.4
  D.section('E5.4 Where nobody can help', 'E5.4');

  s = opener(
    'E5.4',
    'Where nobody can help',
    ['On Mars, in the deep sea or in a damaged building nobody comes with a screwdriver. Often no radio signal arrives either.'],
    'About 30 minutes',
    `TRANSITION (1 min)
A question travels from the Earth to Mars, and the answer travels back. The counter shows 20 minutes for each direction, a typical value.
Ask: "The camera shows a cliff in front of the rover. You press the red button. When does the rover stop?" The picture is 20 minutes old, and the button needs 20 more minutes. The rover has stopped by itself long before, or it has fallen.`,
  );
  await D.fit(s, G + 'E5_slide27_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a signal travels from the Earth to Mars and back, a counter shows up to 40 minutes');

  s = D.slide(
    'Title only',
    'How long does a question and its answer travel?',
    null,
    `DELAY (3 min)
LIGHT and radio: 300,000 km per second. Moon: 384,000 km, 1.3 s one way. Mars: between 55 and 401 million km, 3 to 22 minutes one way. The formula uses the average distance, 225 million km.
SOUND IN WATER: about 1,500 metres per second, 200,000 times slower than light. Radio waves do not get far in sea water (B1.5), so robots talk with sound: slowly, and with little data. A picture of 200 kilobytes at 5,000 bits per second takes more than 5 minutes.
DEMONSTRATION (2 min): one student is the rover and closes the eyes. Another one gives commands. Rule: the class counts to ten before each command is carried out. After one minute everybody understands the next slide.`,
  );
  D.table(
    s,
    [
      ['Where is your robot?', 'What carries the signal?', 'Question and answer take'],
      ['In the same room', 'radio', 'much less than a blink'],
      ['On the Moon', 'radio', '2.6 seconds'],
      ['3 kilometres below a ship', 'sound', '4 seconds, and only little data'],
      ['On Mars', 'radio', { t: '**6 to 45 minutes**', color: X.A } ],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 3.6, 4.13], fs: 19, rowH: [0.5, 0.62, 0.62, 0.62, 0.62] },
  );
  H.formula(s, 'E5_eq_light', '**t**: time for one way\n**d**: average distance of Mars\n**c**: speed of light and radio', 0.6, 4.6, 12.13, 1.1, { split: 8.3, fs: 21, size: 16 });
  key(s, 'The distance to Mars changes all the time, because both planets move around the Sun.', 5.9, 0.7);

  s = D.slide(
    'Text left',
    'Drive one metre, then wait for the answer',
    [
      'A careful driver on Earth sends the rover one metre forward, waits for the new picture, and sends the next metre.',
      'The rover drives 4 centimetres per second, so one metre takes 25 seconds.',
      'With the delay of the Moon it still covers 130 metres per hour.',
      'With 40 minutes of waiting after each metre it covers **1.5 metres per hour**. The wheels stand still almost all the time.',
    ],
    `WAITING (3 min)
CALCULATE ONE COLUMN: 25 seconds of driving + 2,400 seconds of waiting = 2,425 seconds for one metre. 3,600 / 2,425 = 1.5 metres per hour.
0.04 metres per second is about the speed of the Mars rovers of today.
Ask: "What would you change?" Longer steps: but the picture shows only some metres clearly. Or the rover decides by itself. That is the next slide.
The same thing happens in every remote control over a bad connection: a long delay forces small, slow steps (B2.5).`,
  );
  bar(s, ['0', 'Moon: 2.6 s', '1 min', '6 min', '20 min', '40 min'], J.perhour, 5.7, 1.35, 7.03, 4.2, 'Metres per hour', [HX.k, HX.k, HX.p, HX.a, HX.a, HX.a], {
    dir: 'col',
    fmt: '0.0',
    hi: 165,
    cf: 14,
    df: 16,
    xt: 'Waiting time after each metre',
    alt: 'Column chart: 144 metres per hour without waiting, 130.4 with 2.6 seconds, 42.4 with one minute, 9.4 with six minutes, 2.9 with 20 minutes, 1.5 with 40 minutes',
  });
  key(s, 'More delay means smaller steps, or **more decisions on board**.', 5.75, 0.8, 18, 5.7, 7.03);

  s = D.slide(
    'Text left',
    'Wait, or decide on board?',
    [
      'Two equal rovers. The upper one asks the Earth before every step of 5 metres. The lower one looks at the stones and finds its own way around them.',
      'After six hours the first one has covered 45 metres, the second one **648 metres**.',
      'The lower rover has the complete loop of A1.2 on board: sense, think, act.',
      'The Earth still says **where to go**. The rover decides **how to get there**.',
    ],
    `ON BOARD (3 min)
OUR SIMULATION, no real rover. Upper lane: 5 m at 0.04 m/s is 125 seconds, then 40 minutes for the picture to the Earth and the command back. In six hours 8 complete rounds and a ninth step: 45 metres.
Lower lane: 0.03 m/s on average, because it stops to think; a map with cells of 5 metres and a search (C5.1). 6 x 3,600 x 0.03 = 648 metres.
REAL TEAMS do not ask for every 5 metres. They get pictures about once a day, plan a day, and the rover drives. But behind the next hill they have not seen the ground either.
Ask: "What should the rover do when it is not sure?" Stop and ask. This costs a day, not the mission. It is the threshold of E5.1 again, with other prices.
"Where to" and "how" is the layered architecture of C6.1.`,
  );
  await H.fig(s, G + 'E5_topic4_mars.gif', 'Animation: a rover that waits for commands covers 45 metres in six hours, a rover that plans itself covers 648 metres', {
    key: 'Deciding on board: **14 times farther** in this simulation.',
  });
  D.deeper(s, 'E5.G7', 'how long may a step be?');

  s = D.slide(
    'Title only',
    'Three Mars rovers in almost 30 years',
    null,
    `REAL ROVERS (3 min)
SOJOURNER, 1997: about 100 metres in 83 days. It was planned for one week, and it stayed within 12 metres of the lander. One look of its sensors gave 20 points.
OPPORTUNITY, 2004 to 2018: 45.16 km. About 5% of the way with automatic navigation.
PERSEVERANCE, since 2021: 45.22 km on 11 October 2026, the longest way of a rover on another world. More than 90% with automatic navigation. Up to 412 metres on one Martian day. One look gives 600,000 points.
A paper of the team (Verma and others, 2023) describes how it works: in the first Martian year 88% of 17.7 km were driven with automatic checking, once almost 700 metres without a person looking at the pictures in between.
AVERAGE: 45,220 m in 2,006 Martian days = 22.5 metres per day. Why so little? Most days it drills, measures and takes pictures. Driving is not the aim of the mission.`,
  );
  D.table(
    s,
    [
      ['', 'Sojourner, 1997', 'Opportunity, 2004 to 2018', 'Perseverance, since 2021'],
      ['**Whole way**', 'about 100 m', '45.16 km', '45.22 km (October 2026)'],
      ['**Driven with automatic navigation**', 'no number found', 'about 5%', 'more than 90%'],
      ['**Points measured in one look**', '20', 'no number found', '600,000'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 2.3, 3.0, 2.93], fs: 18, rowH: [0.5, 0.68, 0.68, 0.68] },
  );
  H.big(s, 0.6, 4.15, 5.95, 'up to 412 metres', 'the longest way of Perseverance on one Martian day', X.S, 1.35);
  H.big(s, 6.78, 4.15, 5.95, '22.5 metres', 'its average per Martian day. Most days it studies stones', X.INK, 1.35);
  key(s, 'Better eyes and a faster computer moved decisions **from the Earth to the rover**.', 5.7, 0.8);
  src(s, `${D.cite('nasa2026')} (12 October); Sojourner: ${D.cite('nasa_sojourner')}. Average: own calculation.`, 0.6, 6.62);

  s = D.slide(
    'Title only',
    'A route proposed by a model, checked by a twin',
    null,
    `PROPOSE AND CHECK (2 min)
On 8 and 10 December 2025 Perseverance drove two routes that a generative AI model had planned: 210 and 246 metres. Before the commands were sent, a digital twin of the rover (a copy in the computer, C2.6) checked more than 500,000 values. Source: JPL, 30 January 2026.
For transparency: the model was Claude, made by the company Anthropic. These slides were also prepared with the help of Claude.
THE PATTERN is one of the ideas of the whole course: a clever part proposes, a tested and simpler part checks, then the robot moves (C6.6, E3.6).
Ask: "Which part would you never give to the model?" The check, and the stop.`,
  );
  {
    const L = [
      ['Look', 'Pictures from a spacecraft above Mars', md.MdSatelliteAlt, X.S],
      ['Propose', 'An AI model draws a route: 210 and 246 metres', md.MdRoute, X.T],
      ['Check', 'A copy of the rover in the computer tests more than 500,000 values', md.MdFactCheck, X.OK],
      ['Drive', 'The rover still looks for stones by itself', md.MdSmartToy, X.A],
    ];
    for (let i = 0; i < 4; i++) {
      const x = 0.6 + i * 3.09;
      D.card(s, x, 1.6, 2.86, 3.3);
      D.dot(s, x + 0.93, 1.85, 1.0, L[i][3], '');
      await D.icon(s, L[i][2], x + 1.16, 2.08, 0.54, W, L[i][0]);
      D.txt(s, L[i][0], { x: x + 0.1, y: 3.0, w: 2.66, h: 0.42, fontSize: 21, bold: true, align: 'center' });
      D.txt(s, L[i][1], { x: x + 0.2, y: 3.48, w: 2.46, h: 1.3, fontSize: 17, align: 'center' });
      if (i < 3) D.line(s, x + 2.2, 2.35, x + 3.7, 2.35, { arrow: true, w: 3, color: X.INK });
    }
  }
  key(s, 'The clever part **proposes**. A tested part **checks**. Then the robot moves.', 5.25, 0.95, 21);
  src(s, `Two drives in December 2025: ${D.cite('jpl2026')}.`, 0.6, 6.4);

  s = D.slide(
    'Text left',
    'Under water a robot has no satellites',
    [
      'A few metres below the surface there is no satellite position. The robot adds up its own steps: speed, direction, time. This is **dead reckoning**, like walking with closed eyes.',
      'Two small errors: the compass is wrong by 1.5 degrees, and a slow **current** (moving water) pushes the robot 4.5 centimetres per second.',
      'After 53 minutes it is **145 metres** away from the place in its computer.',
      'If it comes up four times and asks the satellites, the error stays below 31 metres.',
    ],
    `DEAD RECKONING (3 min)
OUR SIMULATION: a search of 500 x 320 metres in nine lanes at 1.5 m/s, 4.8 km in 53 minutes. Dashed: the place in its computer. Solid: the real way. Left: 145 metres wrong at the end. Right: every second lane it comes up; the largest error is 30.5 metres.
The dashed line on the left looks perfect. The robot has no way to notice the error, because it only checks its own numbers.
Ask: "Why not come up every minute?" It costs time and energy, and from 3,000 metres depth the way up takes long. Under ice it is impossible.
OTHER WAYS: a sonar that measures the speed over the ground, sound beacons with known places, or recognising the sea floor again (C4.2). E5.G8 compares them.
The same happens on land in a tunnel or an underground car park.
1.5 degrees after one kilometre are 26 metres.`,
  );
  await H.fig(s, G + 'E5_topic4_auv.gif', 'Animation: an underwater robot without corrections is 145 metres wrong at the end, with four satellite fixes the error stays below 31 metres', {
    key: 'Without a look from outside, **the error only grows**.',
  });
  D.deeper(s, 'E5.G8', 'the way under water');

  s = D.slide(
    'Text left',
    'After a disaster the radio is often the first problem',
    [
      'In a damaged building people must wait until it is safe. A small robot can go in, look, listen and draw a map.',
      'Thick walls weaken the radio signal. In our model the connection breaks behind the third wall.',
      'Two ways that help: a second robot stops on the way and **passes the signal on** (a relay), or the robot pulls a **cable** behind it.',
      'And one rule for every such robot: if the connection is lost, **drive back** to the last good place.',
    ],
    `SEARCH ROBOTS (3 min)
A SENSITIVE SUBJECT. The earthquakes of February 2023 hit the south of Türkiye and Syria. There may be students in the room who lost somebody. Say at the beginning that this slide is about tools for rescue teams. Show no pictures of ruins and ask for no personal stories.
THE ANIMATION is a simple model: each wall takes 26% of the signal, distance takes very little. First run: one robot, the connection breaks. Second run: a second robot stops in the second room as a relay.
WHAT ROBOTS DO there: look into gaps with a camera, measure gas, make a map for the engineers. Trained dogs and experienced people do a large part of the search.
WHY SUCH ROBOTS ARE RARE: every place is different, they must arrive within hours, and people must have practised with them.
Ask: "What should the robot do when the connection is lost?" Stop, go on, or drive back? This is a safe state (E3.1).
For student teams: RoboCup has a rescue league.`,
  );
  await H.fig(s, G + 'E5_topic4_relay.gif', 'Animation: a robot alone loses the radio connection behind three walls, with a second robot as a relay it reaches the goal', {
    key: 'Plan the **loss of the connection** before the first mission.',
  });

  s = D.slide(
    'Text left',
    'Fukushima, 2011: a robot stayed inside',
    [
      'After the accident in the nuclear power station of Fukushima the robot **Quince** went into the reactor buildings, because the radiation was dangerous for people.',
      'Radio does not pass the thick walls, so the team used a cable.',
      'In October 2011 the cable got caught in unit 2. The robot stayed on the third floor.',
      'The next robots could **wind up their cable by themselves**. The team also changed the robot before its first mission: electronics tested under radiation, and a cable instead of radio.',
    ],
    `A REAL MISSION (3 min)
Sources: a report in Nuclear Engineering International (August 2012) and the paper of the team (Nagatani and others, 2013).
The robot was made for rescue work after earthquakes. For the reactor it was changed: the parts were tested under radiation, and a cable replaced the radio.
Before the robot was lost it had completed several missions: measured radiation, taken pictures.
Ask: "Who made a mistake here?" Nobody can plan everything. The useful question is: what did they change for the next robot?
Write a sentence like this for your own project: "If the robot stays there, then ..."
The picture is a sketch. The real stairs and rooms look different.`,
  );
  await H.fig(s, A + 'E5_topic4_cable.png', 'Sketch of a building with three floors: the cable of the robot runs over two stairs and is caught on the second floor, the robot stands on the third floor', {
    key: '**Write down** what the first mission showed.',
    src: `${H.cites('nei_quince', 'nagatani2013')}. Own sketch.`,
  });

  s = D.slide(
    'Title only',
    'Which robot would you send?',
    null,
    `TASK FOR FOUR GROUPS (4 min)
One mission for each group, three minutes. Then each group says in 30 seconds: which body, which sensor, how does it talk to us, what does it decide alone, and what happens if the connection is lost?
The most important question is the last one.
At home: take one mission and answer the five questions on paper before you turn the page.
Possible answers are on the next slide. There are others.`,
  );
  await cards(
    s,
    [
      ['1  The ice moon', 'Water under kilometres of ice. Question and answer take more than an hour.', md.MdAcUnit, X.S],
      ['2  The long pipe', '60 centimetres wide, 40 kilometres long, steel all around.', md.MdPlumbing, X.INK],
      ['3  The reactor hall', 'Strong radiation. People must not go in.', md.MdWarning, AMB],
      ['4  The forest fire', 'Night, wind, smoke, and fire planes in the same air.', md.MdLocalFireDepartment, X.A],
    ],
    0.6,
    1.3,
    5.95,
    1.75,
    0.23,
    0.14,
    2,
    { f1: 20, f2: 17.5 },
  );
  ['Which body?', 'Which sensor?', 'How does it talk to you?', 'What does it decide alone?', 'And if the connection is lost?'].forEach((t, i) => {
    const x = 0.6 + i * 2.456;
    D.card(s, x, 5.1, 2.3, 1.5, { fill: i === 4 ? X.DK : undefined });
    D.txt(s, String(i + 1), { x: x + 0.2, y: 5.17, w: 1, h: 0.5, fontSize: 24, bold: true, color: i === 4 ? X.P : X.T });
    D.txt(s, t, { x: x + 0.2, y: 5.67, w: 1.95, h: 0.85, fontSize: 18, bold: true, color: i === 4 ? X.W : X.INK });
  });

  s = D.slide(
    'Title only',
    'Possible answers: each robot must be able to be alone',
    null,
    `COMPARE (2 min)
1. ICE MOON: at Jupiter question and answer take 65 to 108 minutes, at Saturn more than two hours. No sunlight below the ice, so no solar cells.
2. PIPE: the liquid pushes the robot. It cannot turn around, and radio does not pass the steel. It must never get stuck, so it is smooth and has no arms.
3. REACTOR HALL: radiation destroys electronics. Simple parts, some extra protection, or cheap robots that may be lost.
4. FOREST FIRE: several drones, because one battery lasts only about half an hour (B1.4). Permission and radio with the fire planes come first.
The last column is different for each robot, but none of them is empty.
All answers are ideas for a discussion, no plans of real missions.`,
  );
  D.table(
    s,
    [
      ['Mission', 'Body and sensor', 'How does it talk?', 'If the connection is lost'],
      ['**The ice moon**', 'a probe that melts its way down, then a small swimmer', 'cable in the ice, then radio', 'goes on alone, stores its data'],
      ['**The long pipe**', 'a smooth cylinder with wheels, pushed by the liquid', 'not at all: it records', 'normal: we read the data at the end'],
      ['**The reactor hall**', 'tracks, simple cameras, a meter for radiation', 'cable', 'drives back along its own way'],
      ['**The forest fire**', 'several drones with heat cameras', 'radio', 'climbs to its own height and flies home'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.35, 4.1, 2.6, 3.08], fs: 17.5, rowH: [0.5, 0.85, 0.85, 0.85, 0.85] },
  );
  key(s, 'The farther away the robot is, the more it must **decide by itself**.', 5.65, 0.85, 19);
};
