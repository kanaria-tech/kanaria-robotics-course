// Lecture C9 "Can a car drive itself?", one deck.   node C9/C9_deck.js   ->  decks/C9_Can_a_Car_Drive_Itself.pptx
// Order: opening, C9.1 to C9.6, exercise, wrap-up, Go deeper (C9.G1 to C9.G14).
// Numbers: C9_numbers.py, C9_rides.py (exercise), C9_learner.py, C9_rare.py. Pictures: README.md in this folder. Facts: C9_facts_and_sources.md.
const fs = require('fs'),
  path = require('path');
const NAME = 'Can a car drive itself?';
const H = require('../lib/head.js')('C9', NAME, 0, 'C9_title_picture.jpg');
const { D, pres, X, A, G, S, W, src, cap, lines, cites } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const N = rd('C9_numbers.json'),
  R = rd('C9_rides.json');
const AMBER = 'B9770E',
  GRN = '1E7A44',
  RED = 'B5301A'; // text colours that are dark enough on white
const E = 'C9_eq_';
const key = (s, t, y, h, o = {}) => {
  D.card(s, o.x ?? 5.7, y, o.w || 7.03, h);
  D.txt(s, t, { x: (o.x ?? 5.7) + 0.25, y, w: (o.w || 7.03) - 0.5, h, fontSize: o.fs || 18, valign: 'middle' });
};
const wide = (s, t, y = 5.85, h = 0.8, fs_ = 18) => key(s, t, y, h, { x: 0.6, w: 12.13, fs: fs_ });
const more = (s, t) => src(s, 'More in ' + t + '.', 0.6, 6.75, 7); // link to another lecture: a grey line, because buttons only work inside one file
const chart = (s, x, series, o) => lines(s, x, series, o.x ?? 5.7, o.y ?? 1.3, o.w || 7.03, o.h || 4.2, o);
const three = (s, list, y = 1.45, h = 3.0) =>
  list.forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, y, 3.91, h);
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.18, w: 3.45, h: 0.75, fontSize: r[3] || 24, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: y + 1.0, w: 3.45, h: h - 1.15, fontSize: 18 });
  });

const gain = (s, t, o = {}) => D.txt(s, `//${t}//`, { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G, ...o }); // first line of a Go deeper item
const bars = (s, labels, values, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, [{ name: o.name || 'value', labels, values }], {
    x, y, w, h, barDir: o.dir || 'col', chartColors: o.colors || ['0B8A8F'], barGapWidthPct: o.gap ?? 55, ...D.chartFonts,
    showValue: true, dataLabelFontSize: 15, dataLabelColor: X.INK, dataLabelFormatCode: o.fmt || 'General', dataLabelPosition: 'outEnd',
    catAxisLabelFontSize: 14, valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: o.hi, showLegend: false,
    showTitle: true, title: o.title, titleFontSize: 15, titleColor: X.INK, altText: o.alt || o.title, objectName: o.title,
    ...(o.xt ? { showCatAxisTitle: true, catAxisTitle: o.xt, catAxisTitleFontSize: 13, catAxisTitleColor: X.G } : {}),
  });

// Every curve of a chart gets its own line style, so that the charts can also be read without colours (pptxgenjs has one style for all).
const dashes = async (file) => {
  const Z = require('module').createRequire(require.resolve('pptxgenjs'))('jszip'),
    z = await Z.loadAsync(fs.readFileSync(file)),
    style = ['solid', 'dash', 'sysDot', 'lgDashDot'];
  for (const k of Object.keys(z.files).filter((k) => /^ppt\/charts\/chart\d+\.xml$/.test(k))) {
    let x = await z.file(k).async('string'),
      i = 0;
    if (!x.includes('<c:scatterChart>')) continue;
    x = x.replace(/<a:rPr lang="en-US" dirty="0"\/>/g, '<a:rPr lang="en-US" sz="1500" b="1" dirty="0"/>'); // the names of the points, large enough to read
    x = x.replace(/<c:dLbl>(?:(?!<\/c:dLbl>)[\s\S])*?<a:t>[68] s<\/a:t>[\s\S]*?<\/c:dLbl>/g, (q) => q.replace('<c:dLblPos val="r"/>', '<c:dLblPos val="t"/>')); // these two points lie on the axis
    x = x.replace(/<c:ser>[\s\S]*?<\/c:ser>/g, (q) => q.replace(/<a:prstDash val="solid"\/>/, `<a:prstDash val="${style[i++ % 4]}"/>`));
    z.file(k, x);
  }
  fs.writeFileSync(file, await z.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
};

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture C9', 'Self-driving cars', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
Six lectures of part C gave a robot eyes, a map, paths and decisions. Today we put all of it on a public road, and ask two questions: what is so hard about it, and when is it good enough?

HOW C9 IS DIVIDED
Six topics, C9.1 to C9.6. Each starts with a question. Then the exercise, and the pages for reading.

TWO LAYERS
The slides up to "Sources" are for everybody. The violet slides after "Go deeper" (C9.G1 to C9.G14) are for readers who want equations, statistics and law. A violet button at the bottom of a slide jumps there, another one brings you back.

STATE OF THE FACTS: December 2026. Companies, laws and numbers change quickly. Every such number has a source and a date in the notes or on the slide.
We name no private persons, show no pictures of accidents, and say who paid for a study where we know it.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  // FIGURE C9_opening_one_ride.gif | C9/C9_animations_1.py ride
  s = D.slide(
    'Text left',
    'One ride, six moments',
    [
      'A taxi brings Elif from the station to the university. It is a ride of 5 km. **No person sits at the wheel.**',
      'Most of the ride is easy. Six moments are not.',
      'It must join a busy road, follow a bus that brakes, and guess what another car will do. It must look for children between parked cars, pass a van, and meet cones that are not on its map.',
      'We come back to all six.',
    ],
    `ONE RIDE, SIX MOMENTS (3 min)
The town and the ride are invented. They stay the same in the whole lecture.
Go through the six numbers with the animation. Ask for each one: "What would you do here? What do you look at?" Do not solve anything yet.
1 Join: C9.4 and the exercise. 2 Follow: C9.1. 3 Guess: C9.3. 4 Look: C9.4. 5 Pass: C9.4. 6 Cones: C9.2 and C9.3.
A person learns this in some weeks or months. Cars needed decades. Why? Ask who has a driving licence, and how many hours of practice they had before. In many countries it is some 20 to 40 hours on the road. A person brings along 18 years of knowing what children, balls and buses do.`,
  );
  await H.fig(s, G + 'C9_opening_one_ride.gif', 'Animation: a white taxi drives through a small town from the station to the university and passes six numbered places: join, follow, guess, look, pass, cones');

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (2 min)
Read the six questions aloud.
MINUTES: opening 12, then 28 + 29 + 34 + 36 + 23 + 36 for the topics, exercise and end 24, together 222 minutes. The minutes in the notes are for speaking. Plan about 240 with questions.
Suggested split: two sessions of two hours, the first up to the end of C9.3.
THE EXERCISE: if you can, let the students do experiments 1 and 2 before C9.4.
SHORT VERSION (2 hours): slides 2 and 3; from C9.1 the stopping distance and the bus; from C9.2 the six levels and the take-over; from C9.3 the lamp and the widening future; C9.4 without lane change and plans; from C9.5 the experiment with its result; C9.6 without "in 2016" and "better on average".`,
  );
  H.roadmap(
    s,
    [
      ['C9.1', 'Why is a road harder than a hall?', 'Speed, other people, rules, and rare days', '28 min', X.INK],
      ['C9.2', 'Who is driving?', 'Help or driver, six levels, and who takes over', '29 min', X.T],
      ['C9.3', 'What does the car know about the road?', 'Sensors, place, map, and what the others will do', '34 min', X.S],
      ['C9.4', 'Go now, or wait?', 'Gaps, distance, lanes, and speed when you cannot see', '36 min', X.A],
      ['C9.5', 'Can a car learn to drive by watching?', 'From the camera to the wheel, and why this needs a test', '23 min', X.T],
      ['C9.6', 'When is it good enough?', 'Miles, chance, comparison with people, and evidence', '36 min', AMBER],
    ],
    12.13,
    0.8,
    0.89,
    1.35,
  );

  D.courseMap(
    'C9',
    `COURSE MAP (1 min)
C9 closes part C. It uses sensing (A3), driving (B1), seeing and maps (C1 to C4), paths (C5) and decisions (C6 to C8).
Learning by watching is explained fully in part D (D2), working together and safety in part E (E1 to E3). Where C9 needs a word from there, it is explained in one line.`,
  );

  s = D.slide(
    'Title only',
    'What you bring along',
    null,
    `WHAT WE BRING ALONG (5 min)
One sentence for each row. Nothing here is new. If a row is unknown, say where to read it and go on.
A1: the levels are in A1.G2; today we look at who has which job.
A3.2 has the table of sensors in general; here only what matters on a road.
B1.7 explains how a car follows a path and slows down before a bend. We do not repeat steering here.
C5 and C6: a planner finds a way, a price list chooses. On the road the others move while we plan.
C7 and C8 go deeper into the best motion and into deciding when we do not know enough.`,
  );
  D.table(
    s,
    [
      ['From', 'You know', 'Today'],
      ['A1.1', 'autonomy grows in steps; a task, an area, a plan for emergencies', 'who has which job in the car'],
      ['A3.2', 'every sensor misses something', 'what this means on a road'],
      ['B1.7', 'a car follows a line and brakes before a bend', 'the line changes all the time'],
      ['C3, C4', 'finding and following objects, maps, “where am I?”', 'objects with a will of their own'],
      ['C5, C6', 'paths, prices, rules', 'choosing among people who react'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.5, 6.1, 4.53], fs: 18, rowH: 0.66 },
  );
  wide(s, 'New today: **the others decide for themselves**, and we can hardly ever just stand still.', 5.75, 0.8);
  D.deeper(s, 'C9.G2', 'Keeping the lane');

  // ═════════════════════════════ C9.1
  D.section('C9.1 Road and hall', 'C9.1 Road');
  // FIGURE C9_topic1_opener.gif | C9/C9_animations_1.py opener1
  s = H.opener(
    'C9.1',
    'Why is a road harder than a hall?',
    ['A transport robot and a car do the same: see, think, act.', 'Why did one of them come to work many years earlier?'],
    'About 28 minutes',
    `C9.1 OPENER (1 min)
Both vehicles see something and stop. The scale of the two drawings is the same: the robot needs 1 m, the car 21 m.
Robot: 1.5 m/s, reacts after 0.3 s, brakes with 2 m/s², together 1.0 m. Car: 50 km/h, reacts after 0.5 s, brakes with 7 m/s² on a dry road, together 20.7 m. Own calculation.
Plan: C9.1 opener 1, the same loop 3, predict 3, result 4, wet and ice 3, the bus 4, standing still 3, the others 3, rules 2, rare days 2, together 28 minutes.`,
  );
  await D.fit(s, G + 'C9_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a small robot in a hall stops within 1 metre, a car on a road stops after 20.7 metres, both drawn to the same scale');

  s = D.slide(
    'Title only',
    'The same loop, other numbers',
    null,
    `THE SAME LOOP, OTHER NUMBERS (3 min)
Energy of the motion: half of the mass times the speed squared. Robot 60 kg at 1.5 m/s: 68 J. Car 1,600 kg at 13.9 m/s: 154,000 J, about 2,300 times as much. These masses are examples.
68 J is a box of 7 kg that falls 1 m. 154 kJ is the car falling from almost 10 m (154,300 / 1,600 / 9.81 = 9.8 m).
Way in one second: 1.5 m and 13.9 m.
Last row: in a hall the company can train its people, paint lines and close a door. A road is open to everybody, also to a child, a dog and a visitor from another country.
Question for the class: which row is the hardest for a program? Most say the speed. Come back to this question at the end of C9.1.`,
  );
  D.table(
    s,
    [
      ['', 'Transport robot in a hall', 'Car in a town'],
      ['Speed', '1.5 m/s', '13.9 m/s (50 km/h)'],
      ['Stopping distance', '1.0 m', '20.7 m'],
      ['Energy of the motion (kinetic energy)', '68 J: a box of 7 kg falls 1 m', '154,000 J: the car falls 10 m'],
      ['Who else is there?', 'trained people', 'everybody'],
      ['If unsure', 'stand still', 'standing still can be dangerous, too'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.1, 4.2, 4.83], fs: 19, rowH: 0.68 },
  );
  wide(s, 'Nine times the speed, twenty times the way, **two thousand times** the energy.', 5.8, 0.8, 20);
  src(s, 'Own calculation: 60 kg and 1,600 kg. Reaction 0.3 and 0.5 s, braking with 2 and 7 m/s².');

  s = D.slide(
    'Text top',
    'Predict: twice the speed, how many times the way?',
    ['The way until a car stands, its **stopping distance**, has two parts. During the **reaction** it goes on with full speed. Then it **brakes**.'],
    `PREDICT: STOPPING (3 min)
Let everybody write three numbers: how many metres from 30, 60 and 120 km/h on a dry road? Each speed is twice the one before.
v is the speed in m/s, T the reaction time, a the deceleration while braking (a positive number).
Example that is not on the slide: 50 km/h = 50 / 3.6 = 13.89 m/s. 13.89 × 0.5 = 6.9 m, and 13.89² / 14 = 13.8 m. Together 20.7 m.
C5.3 has the same rule for a small robot.
Where do 7 m/s² come from? A dry road gives a tyre grip of about 0.8 to 0.9 of the weight (Wong 2008), so at most about 8 to 9 m/s². We use 7 and keep something in reserve.
Do not show the next slide before the guesses are on paper.`,
  );
  H.formula(s, E + 'stop', '**v** speed in m/s: km/h divided by 3.6\n**T** = 0.5 s until the wheels obey\n**a** = 7 m/s² while braking, dry road\nThe second part grows with the **square** of the speed.', 0.6, 2.35, 12.13, 1.9, { fs: 30, size: 18, split: 5.6 });
  three(
    s,
    [
      ['30 km/h', 'A street at a school. The car stands after … m?', GRN],
      ['60 km/h', 'A fast road through a town. The car stands after … m?', AMBER],
      ['120 km/h', 'A motorway. The car stands after … m?', RED],
    ],
    4.5,
    1.95,
  );

  s = D.slide(
    'Text left',
    'From 30 to 120 km/h: four times the speed, ten times the way',
    [
      '30 km/h: **10 m**. About two cars long.',
      '60 km/h: **29 m**. Twice the speed, three times the way.',
      '120 km/h: **97 m**. Nearly a football field.',
      'The reaction costs less than a quarter of the way at high speed. A faster computer helps, but it does not change the square.',
      'So a fast car must see **far**, and decide **early**.',
    ],
    `STOPPING: THE RESULT (4 min)
Own calculation, dry road, reaction 0.5 s, braking 7 m/s². On the slides a way that a car needs is always rounded up:
30 km/h: 4.2 + 5.0 = 9.1 m (rounded parts). 50: 6.9 + 13.8 = 20.7 m. 60: 8.3 + 19.8 = 28.2 m (rounded parts). 90: 12.5 + 44.6 = 57.1 m. 120: 16.7 + 79.4 = 96.0 m (rounded parts).
Each time the speed doubles, the reaction part doubles and the braking part grows four times. Together: 9.1 to 28.2 is 3.1 times, 28.2 to 96.0 is 3.4 times.
The 21 m from 50 km/h come back in many slides.
120 to 30 is a factor 4 in speed and 96.0 / 9.1 = 10.5 in the way.
A car is 4.5 m long, a football field 100 to 110 m.
Share of the reaction at 120 km/h: 16.7 / 96 = 17%. At 30 km/h it is 46%. So at low speed the reaction time matters most, at high speed the brakes.
A person who is surprised needs longer. The European regulation for automated cars assumes 1.5 s for a driver who has priority. With 1.5 s: 17.5, 34.6 and 129.4 m at 30, 50 and 120 km/h.`,
  );
  s.addChart(
    pres.charts.BAR,
    [
      { name: 'reaction 0.5 s', labels: ['30 km/h', '50 km/h', '60 km/h', '120 km/h'], values: [4.2, 6.9, 8.3, 16.7] },
      { name: 'braking 7 m/s²', labels: ['30 km/h', '50 km/h', '60 km/h', '120 km/h'], values: [5.0, 13.8, 19.8, 79.4] },
    ],
    {
      x: 5.7, y: 1.3, w: 7.03, h: 4.5, barDir: 'bar', barGrouping: 'stacked', chartColors: [X.T, X.A], barGapWidthPct: 45, ...D.chartFonts, showLegend: true, legendPos: 'b', legendFontSize: 15,
      showValue: true, dataLabelFontSize: 14, dataLabelColor: 'FFFFFF', catAxisLabelFontSize: 16, catAxisOrientation: 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, showTitle: true, title: 'Metres until the car stands (dry road)', titleFontSize: 16, titleColor: X.INK,
      altText: 'Stacked bars: 30 km/h 4.2 plus 5.0 metres, 50 km/h 6.9 plus 13.8, 60 km/h 8.3 plus 19.8, 120 km/h 16.7 plus 79.4', objectName: 'Metres until the car stands',
    },
  );
  key(s, 'The speed decides **how far ahead** a car has to think.', 5.9, 0.75);
  src(s, 'Own calculation. In the text the whole way is rounded up.', 5.7, 6.72, 7.03);

  s = D.slide(
    'Title only',
    'The same car on a wet and on an icy road',
    null,
    `WET AND ICE (3 min)
All rows: 50 km/h. Own calculation, rounded up, with simple values for the grip: dry 7, wet 5, ice 1 m/s². Wong (2008) gives for tyres about 0.8 to 0.9 of the weight on dry asphalt, 0.5 to 0.7 on wet asphalt, and about 0.1 on ice. Real values depend on tyre, water and temperature.
On ice the reaction hardly matters any more. The only help is to drive slowly before.
The Highway Code of the United Kingdom says: keep two seconds, at least twice as much on wet roads, up to ten times as much on icy roads.
A car does not see the grip. It must guess it: temperature, rain sensor, wheels that slip a little, a message from another car. Grip and slip: B1.G6 and C9.G1.`,
  );
  D.table(
    s,
    [
      ['50 km/h', 'Car, reaction 0.5 s', 'Surprised person, 1.5 s'],
      ['Dry road', '21 m', '35 m'],
      ['Wet road', '27 m', '41 m'],
      ['Ice', '104 m', '118 m'],
    ],
    { x: 0.6, y: 1.5, w: 12.13, colW: [3.4, 4.3, 4.43], fs: 22, rowH: 0.82 },
  );
  wide(s, 'On ice a car needs **five times** the way. No computer can change this. It can only drive slower, **before** it is too late.', 5.15, 1.0, 20);
  src(s, cites('wong2008', 'highwaycode2026') + '. Ways: own calculation with 7, 5 and 1 m/s², rounded up.');
  D.deeper(s, 'C9.G1', 'When tyres slip');

  // FIGURE C9_topic1_bus.gif | C9/C9_animations_1.py bus
  s = D.slide(
    'Text left',
    'How far behind the bus?',
    [
      'The bus in front of us brakes as hard as it can. Everybody brakes equally hard. The driver behind reacts after **1.5 seconds**.',
      'With a gap of 1 second there is a contact. The car is still 35 km/h faster than the bus.',
      'With 2 seconds it stops almost 7 m behind it.',
      'Equal brakes cancel out. What remains is time: **the gap must be longer than the reaction.**',
    ],
    `BEHIND THE BUS (4 min)
Predict first: "Both brake equally hard. Why is there a contact at all?" The bus has a head start of one reaction time.
Own calculation: 50 km/h, both 7 m/s², reaction 1.5 s. Gap 13.9 m: contact with a difference of 35 km/h. Gap 27.8 m: rest 6.9 m, which is half a second at 50 km/h.
Why measure in seconds? Because the way during the reaction is speed times time. The same rule then works at every speed.
RULES: Türkiye, traffic regulation article 107: at least half of the speed number in metres (50 km/h: 25 m), or the way of 2 seconds (28 m). United Kingdom: two seconds.
A car that keeps its lane by itself after UN Regulation No 157 needs at least 1.5 s at 50 km/h (first version of the rule).
How people really react depends on how urgent it looks: Markkula and others (2016) studied real near-accidents and found no fixed reaction time.`,
  );
  await H.fig(s, G + 'C9_topic1_bus.gif', 'Animation: a bus brakes hard. The car 14 metres behind touches it, the car 28 metres behind stops 7 metres before it', {
    key: 'Distance is **time for thinking**.',
    src: cites('ktyonetmelik', 'markkula2016') + '. Own calculation.',
  });
  D.deeper(s, 'C9.G7', 'A rule for the distance');

  // FIGURE C9_topic1_standing_still.png | C9/C9_animations_1.py still
  s = D.slide(
    'Text left',
    'Standing still is not always safe',
    [
      'Our transport robot on a flat floor has a simple answer to most problems: stop.',
      'A car that stops in the lane becomes a problem itself. Others must brake or go around it. On a motorway they arrive at **33 m/s**.',
      'So a car needs a plan for stopping: **where**, how, and what it does until then.',
      'We come back to this in C9.2.',
    ],
    `STANDING STILL (3 min)
120 km/h = 33 m/s. A driver who sees a standing car needs 130 m with a reaction of 1.5 s (129.4 m, dry road).
Even in a hall it is not always right: a robot can stand in front of an emergency exit, and an arm without power can drop its load. E3.6 has a robot at a stair: a stop is an action, too, and it can be the wrong one.
Fire engines and ambulances need the crossing free. Rules in California since 2026 ask companies to answer first responders within 30 seconds and to move a car out of a closed area.
Neutral example with a report: C9.G14 (a recall of 2023, where standing still would have been right and pulling over was wrong). So neither "always stop" nor "always clear the road" is a rule.`,
  );
  await H.fig(s, A + 'C9_topic1_standing_still.png', 'Three drawings: a taxi stands in the lane and cars behind brake; it stands on a crossing and blocks an ambulance; it stands on a motorway and a fast car comes from behind', {
    key: '“When in doubt, stop” is **not enough** for a road.',
    src: cites('cadmv2026'),
  });

  s = D.slide(
    'Title only',
    'The others have plans of their own',
    null,
    `THE OTHERS (3 min)
Take each row as a question: "How do you, as a person, find out what the other one wants?"
Glances, a hand, the speed, the lamp, the way a car stands in its lane. A bicycle that looks over the shoulder will soon turn left.
E2 explains how a robot and a person in a corridor understand each other. On a road it is the same with more speed and less time.
The last row is the most difficult one: what the other does depends on what we do. If we slow down, the pedestrian goes. If we do not, the pedestrian waits. C9.3 comes back to it.
Politeness needs both sides. A car that always gives way is stopped by everybody who has learned it.`,
  );
  H.rows(
    s,
    [
      ['A person at the kerb', 'waits for a friend, or wants to cross. Both look the same.', X.T],
      ['A cyclist', 'looks over the shoulder. In two seconds the bicycle will be in our lane.', X.T],
      ['A bus at its stop', 'signals to the left. Do we stop for it, or does it wait for us?', X.T],
      ['A car from the side', 'creeps forward a little. A mistake, or a question?', X.T],
      ['All of them', 'watch **us**, and change their plan when we move.', X.A],
    ],
    0.6, 1.4, 12.13, 0.82, 0.13, 3.4, { f1: 20, f2: 19 },
  );
  wide(s, 'A shelf is an obstacle. A person is an obstacle **with a plan**.', 6.15, 0.55, 19);

  s = D.slide(
    'Title only',
    'Rules are written for people',
    null,
    `RULES (2 min)
Left: what a rule says. Right: what a program needs to know.
"Appropriate speed": the law leaves the number to the driver. The court decides later.
The continuous line and the van: strictly the car would wait behind the van for hours. People cross the line when it is safe. May a machine do this? Somebody has to decide it before, and write it down.
A police officer is more important than the traffic light. The arm of the officer has no lamp and no fixed place. In November 2026 a company recalled its cars in the USA for such a case (C6.4 has the two recalls).
A rule can also be different one kilometre further, in another town or country.`,
  );
  D.table(
    s,
    [
      ['The rule says', 'The program asks'],
      ['Drive with an appropriate speed.', 'How many km/h is this, in this fog?'],
      ['Do not cross the continuous line.', 'Not even when a van blocks my lane for hours?'],
      ['Follow the signs of the police.', 'Who is police? Which arm means “go”?'],
      ['Do not hinder others without need.', 'How long may I hesitate?'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.2, 6.93], fs: 21, rowH: 0.8 },
  );
  wide(s, 'Somebody must turn every sentence into **numbers and priorities**, and answer for them.', 5.7, 0.8, 20);
  more(s, 'C6.4 (Where may it drive?)');

  s = D.slide(
    'Title only',
    'Each strange thing is rare. All of them together are not',
    null,
    `RARE THINGS (2 min)
Invented numbers, for the idea: a thousand different strange things, each of them once in a million kilometres. Together there is one of them every 1,000 km.
A taxi that drives 200 km on a day meets one every five days. A fleet of 3,000 such taxis meets 600 on each day.
Let the students collect strange things from their own road: a sofa, a horse, a wedding with 40 cars, a traffic light on a lorry, a person in a chicken costume.
This is called the long tail: the common cases are few and easy, the rare ones never end. You cannot write a rule for each of them.
A program must notice that something is strange, although it does not know what it is, and then drive more carefully.`,
  );
  three(
    s,
    [
      ['1,000 kinds', 'of strange things: a sofa on the road, a horse, a traffic light that lies on a lorry …', X.T],
      ['1 in 1,000,000 km', 'Each kind is so rare that most drivers never meet it.', X.S],
      ['every 1,000 km', 'one of them happens. A fleet of 3,000 taxis meets hundreds on one day.', X.A],
    ],
    1.45,
    3.1,
  );
  wide(s, 'This is the **long tail**. There is no rule for each case. The car must notice: “This is strange. I drive carefully.”', 4.85, 1.05, 20);
  src(s, 'Invented numbers to show the idea.');

  // ═════════════════════════════ C9.2
  D.section('C9.2 Who is driving?', 'C9.2 Driver');
  // FIGURE C9_topic2_opener.gif | C9/C9_animations_1.py opener2
  s = H.opener(
    'C9.2',
    'Who is driving?',
    ['The same car, the same day.', 'Sometimes a person drives, sometimes a program.', 'When something happens: who had to look?'],
    'About 29 minutes',
    `C9.2 OPENER (1 min)
The animation shows one car on one ride: road works, motorway, heavy snow. The driver changes twice.
The question sounds like a question of law. First it is a question of engineering: a job that belongs to two is done by none of them.
Plan: opener 1, help or driver 3, six levels 5, a level needs a place 3, watching is hard 3, taking over 2 and 4, cannot go on 3, far away helpers 2, who answers 3, together 29 minutes.`,
  );
  await D.fit(s, G + 'C9_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a car on a road. In road works a person drives, on a dry motorway the car drives, in heavy snow the person drives again');

  s = D.slide(
    'Title only',
    'Does it help, or does it drive?',
    null,
    `HELP OR DRIVER (3 min)
This is the most important line of the whole topic, and it does not depend on how much the car can do.
LEFT: the car can steer, brake and keep its distance for hours. As long as the person must watch and be ready at each moment, it HELPS.
RIGHT: the car watches the road itself. There are two kinds. The person may look away, but has to stay awake and take over when the car asks (level 3). Or no person is needed at all, and the passenger may sleep (level 4). The next slide has the levels.
Test question for each product: "May I look away?" If the answer is no, you are the driver, whatever the name of the function promises.
Names like pilot or full self-driving say nothing about the level. The manual does.
Trust that is larger than the ability is dangerous: E2.1.`,
  );
  [
    ['It helps', 'The car steers, brakes and keeps its distance. **You watch the road all the time.** You are the driver, also with your feet on the floor.', 'May I look away? **No.**', X.T, 0.6],
    ['It drives', 'The car watches the road itself, in the area for which it was made. You are a passenger, or you get enough time when it needs you.', 'May I look away? **Yes, there.**', X.S, 6.765],
  ].forEach(([t, a, b, col, x]) => {
    D.card(s, x, 1.4, 5.965, 3.9);
    D.txt(s, t, { x: x + 0.3, y: 1.6, w: 5.3, h: 0.65, fontSize: 30, bold: true, color: col });
    D.txt(s, a, { x: x + 0.3, y: 2.4, w: 5.35, h: 1.8, fontSize: 20 });
    D.txt(s, b, { x: x + 0.3, y: 4.35, w: 5.35, h: 0.7, fontSize: 22, valign: 'middle' });
  });
  wide(s, 'The name of a product does not answer this question. **The manual does.**', 5.6, 0.8, 20);
  more(s, 'E2.1 (How much trust is right?)');

  // FIGURE C9_topic2_roles.png | C9/C9_animations_1.py roles
  s = D.slide(
    'Text left',
    'Six levels, three jobs',
    [
      'A standard of the car engineers, SAE J3016, sorts the functions into **six levels**.',
      'Do not learn the numbers first. Ask for the three jobs: who steers and brakes, who watches, who takes over when it cannot go on?',
      'Between 2 and 3 the job of **watching** moves to the car. This is the big step.',
      'Between 3 and 4 the car also gets **the last job**.',
    ],
    `SIX LEVELS (5 min)
Our own drawing and our own words. We do not copy the table of the standard.
WHICH EDITION: SAE J3016 has a new edition of September 2026. The levels 0 to 5 stay. We could not read the full text of this edition. Our summary follows reports about it and the edition of 2021. The same note is in A1.G2.
0: the person does all, the car warns or brakes in an emergency. 1: the car steers OR handles gas and brake. 2: both, the person watches.
Emergency braking for a moment does not make level 1: the levels count what the car does all the time.
3: the car drives and watches in its area; when it asks, the person has to take over after a while. So this person may read, but not sleep or sit in the back. 4: the car drives in its area and finds a safe stop without help. 5: like 4, but everywhere where a person could drive.
Level 5 does not exist as a product (December 2026).
A higher number is not a better car. A good level 2 can help a tired person more than a level 4 that only drives in one town.
Ask: where is Elif's taxi? Level 4: no person takes over, and it drives only in its town.`,
  );
  await H.fig(s, A + 'C9_topic2_roles.png', 'Table of pictures: level 0 to 2, a person watches and takes over; level 3, the car drives and watches, a person takes over; levels 4 and 5, the car has all three jobs', {
    src: cites('saej3016-2026', 'saej3016-2021') + '. Own words.',
  });

  s = D.slide(
    'Title only',
    'A level belongs to a function and a place, not to a car',
    null,
    `FUNCTION AND PLACE (3 min)
One car, one morning. The level changes four times.
The conditions in the first column (kind of road, speed, weather, place) are the domain of a function. The standard calls it operational design domain (ODD). A1.1 and C6.4 use the word, too. The last column says who has the job of watching.
"A level 4 car" is short for: a car with a function that is level 4 in its domain.
Why it matters: a number without its place is empty. "We have level 4" can mean a whole town, or one road of 800 m at 15 km/h.
The rows are examples of types of functions, not of products.
The hardest part of a domain is to notice that one is leaving it. The map knows the place. But how much rain is heavy rain, and which sensor says so?`,
  );
  D.table(
    s,
    [
      ['Elif’s neighbour on one morning', 'Level', 'Watches'],
      ['Narrow street, drives herself, the car warns', '0', 'she'],
      ['Main road, the car keeps lane and distance', '2', 'she'],
      ['Traffic jam on the motorway, below 60 km/h', '3', 'the car; she takes over when asked'],
      ['Car park of the company: she gets out, it parks', '4', 'the car'],
      ['Same car park, half a metre of snow', 'none', 'function is switched off'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [6.6, 1.3, 4.23], fs: 19, rowH: 0.66 },
  );
  wide(s, 'Ask: which **function**, **where**, under which **conditions**? This is the domain. The car must notice by itself that it is leaving it.', 5.55, 0.95, 19);
  more(s, 'A1.1 and C6.4 (domain)');

  s = D.slide(
    'Text top',
    'Watching is harder than driving',
    ['The car drives well. Hour after hour nothing happens. And now the person has the job to notice the one second in which something is wrong.'],
    `WATCHING (3 min)
Bainbridge described this in 1983 for factories and aircraft, under the title "Ironies of automation": the better the machine, the less practice the person has, and the harder the moments that are left for the person.
Parasuraman and Manzey (2010) collected studies: people who watch a reliable machine look less often, experts, too, and training alone does not remove it.
An official report of 2019 about a test car in Tempe (Arizona) shows the same problem. E3.2 goes through it. We do not repeat it here.
What helps: a camera that checks whether the driver looks at the road, short stages, a car that really does the whole job, or one that only helps a little.
Do not turn this into "people are lazy". It is how attention works.`,
  );
  three(
    s,
    [
      ['Less to do', 'A person who only watches gets tired and looks away. Experts, too.', X.T],
      ['Less practice', 'Who hardly drives any more is out of practice in the difficult moment.', X.S],
      ['Only the worst is left', 'The machine takes the easy part. The person gets the rest, without a warning.', X.A],
    ],
    2.3,
    2.85,
  );
  wide(s, 'The better the help, **the harder the watching**. An old result from factories and aircraft.', 5.45, 0.85, 20);
  src(s, cites('bainbridge1983', 'parasuraman2010') + '. More in E2.1 and E3.2.');

  s = D.slide(
    'Text top',
    'Predict: “Please take over.” How long do you need?',
    ['The car drives, and you look at the road or read. Now it asks: “Please take over.” You look up, understand what is going on, and take the wheel.'],
    `PREDICT: TAKING OVER (2 min)
Let everybody write two numbers in seconds: the fastest and the slowest of 26 drivers.
Then show it: one student reads a page, you say "Please take over", and the student has to describe the traffic on a photo of a road. Count the seconds aloud.
Most people guess 2 to 5 seconds for both.
It was a simulator, on a motorway, and the car was in no hurry. Every driver did it several times, with and without something to read.`,
  );
  H.rows(
    s,
    [
      ['26 drivers', 'did this in a simulator, on a motorway, without hurry.', X.INK],
      ['The fastest one', 'needed … seconds until he or she was in control.', X.S],
      ['The slowest one', 'needed … seconds.', X.A],
    ],
    0.6, 2.4, 12.13, 0.85, 0.15, 3.6, { f1: 23, f2: 21 },
  );
  D.card(s, 0.6, 5.5, 12.13, 0.95, { fill: X.DK });
  D.txt(s, 'Write down both numbers before you turn the page.', { x: 1.0, y: 5.5, w: 11.3, h: 0.95, fontSize: 25, bold: true, color: 'FFFFFF', valign: 'middle', align: 'center' });

  // FIGURE C9_topic2_takeover.gif | C9/C9_animations_1.py takeover
  s = D.slide(
    'Text left',
    'Between 2 and 26 seconds',
    [
      'Fastest: **1.97 s**. Slowest: **25.75 s**.',
      'At 60 km/h the car drives 33 m or 429 m in this time.',
      'A UN rule for a lane keeping function: if the driver does not answer, the car begins to stop by itself, **at the earliest after 10 s**.',
      'An average does not help here. The function must also work for the slowest person, and for one who does not answer at all.',
    ],
    `TAKING OVER: THE RESULT (4 min)
Eriksson and Stanton (2017): 26 drivers in a simulator at 70 miles per hour, not urgent. From the request until they had control. People who watched the road: 1.97 to 25.75 s. People who read something: 3.17 to 20.99 s. The slide shows the two ends of both together. On average people were slower with reading.
The summary of the paper prints 1.9 and 25.7. The numbers with two decimals come from the full text. A second reader of this course took them from there; the pages with the full text did not open for our own program.
This is the range of 26 people. A slower person can exist.
Ways at 60 km/h: 33, 167 and 429 m. The UN rule of 2021 (Regulation No 157) allowed the function up to 60 km/h at first.
The rule: when the driver does not answer the request, the stop (called minimum risk manoeuvre) begins at the earliest after 10 s. After a severe failure of the car or the function it may begin at once. So the 10 s are a rule for the car. They do not say how long people need.
Hands on the wheel do not mean that the head has arrived. Understanding the situation takes longer than touching.
The car must also ask early enough. So it has to notice early that it will leave its domain: rain begins, a sensor becomes dirty, road works come nearer (domain: C6.4).`,
  );
  await H.fig(s, G + 'C9_topic2_takeover.gif', 'Animation: at 60 km/h the car drives 33 metres until the fastest driver has taken over, 167 metres in 10 seconds, 429 metres until the slowest driver has taken over', {
    key: 'So the car must drive on safely, **until the person is really there**.',
    src: cites('eriksson2017', 'unr157') + '. Ways: own calculation.',
  });

  // FIGURE C9_topic2_where_to_stop.png | C9/C9_animations_1.py stop_where
  s = D.slide(
    'Text left',
    'It cannot go on. Where does it stop?',
    [
      'A sensor fails, or the road is blocked. A car of level 4 has no person to ask. It must end the ride by itself.',
      'It chooses the **best stop that it can still reach**: in the lane, at the edge, or in a bay some hundred metres further.',
      'The better the place, the longer the car has to work with a fault.',
      'For this it needs **two of the important things**: two brakes, two power supplies, two computers.',
    ],
    `A SAFE STOP (3 min)
The regulation of the European Union (2022/1426) calls the action a minimal risk manoeuvre and the result a minimal risk condition: the car stands in a stable state that lowers the risk of a crash.
"Minimal risk" is not "no risk".
Ask: a tyre bursts, a camera is dirty, the computer stops. Which of the three stops for which fault?
Tyre: edge. Dirty camera: slowly to the bay. Computer: stop at once with the second one, which can do only this.
A1.1 calls it the fallback. Two of the important things and a choice of stops: C9.G14.`,
  );
  await H.fig(s, A + 'C9_topic2_where_to_stop.png', 'Three drawings: stop at once in the lane with a car behind; stop at the edge; drive slowly to a bay beside the road', {
    key: '“Safe stop” is a **plan with several answers**.',
    src: cites('eu2022-1426'),
  });
  D.deeper(s, 'C9.G14', 'When it cannot go on');

  s = D.slide(
    'Text top',
    'A person far away can advise, but not steer',
    ['Elif’s taxi stands behind a lorry that is being unloaded. It asks a person in an office: “May I pass on the left?”'],
    `FAR AWAY HELPERS (2 min)
The numbers are from a statement of one company, Waymo, of 17 February 2026: about 70 agents on duty worldwide at any time for about 3,000 cars; median delay in one direction about 150 ms to centres in the USA and 250 ms to those abroad. The company says that the agents give information that the car can accept or refuse, and that they do not drive.
Other companies work differently. How often the cars ask is not published by the companies (a US senator asked them in 2026; we saw only press reports about it).
OWN CALCULATION: there and back 2 × 0.25 s = 0.5 s, at 50 km/h 7 m. The time in which the person thinks is not in it yet. This is why a person far away gives advice for a standing or slow car, and does not steer in traffic.
A1.3 explains what a delay does to a loop.`,
  );
  H.big(s, 0.6, 2.35, 3.91, 'about 70', 'helpers on duty for about 3,000 cars (one company, February 2026)', X.T, 1.75);
  H.big(s, 4.71, 2.35, 3.91, '0.25 s', 'typical delay in one direction to a centre abroad (same source)', X.S, 1.75);
  H.big(s, 8.82, 2.35, 3.91, '7 m', 'way at 50 km/h while picture and answer travel. The person has not thought yet.', X.A, 1.75);
  key(s, 'The helper answers a question. **The car keeps the job**: it checks the advice and drives by itself.\n“No driver” does not mean “no people”: helpers, cleaners, mechanics and mapping teams stand behind every ride.', 4.4, 1.75, { x: 0.6, w: 12.13, fs: 19 });
  src(s, cites('waymoremote2026') + ' (statement of the company). Way: own calculation.');

  s = D.slide(
    'Title only',
    'When something happens: who answers for it?',
    null,
    `WHO ANSWERS (3 min)
This is a first orientation, not legal advice. State: December 2026. Laws differ from country to country and change.
ROW 1: in all countries that we looked at, the person who drives with help remains the driver.
ROW 2: Automated Vehicles Act 2024 of the United Kingdom, section 47: while an approved function drives, the person in the driver seat ("user-in-charge") does not commit an offence by the way the car drives. Section 48 has exceptions, for example when the time after a request to take over is over. This part of the act is not in force yet (December 2026).
ROW 3: the same act, section 12, plans licensed operators for journeys without a person in charge. California (rules of April 2026): the police send a notice about a violation to the manufacturer. This is about traffic rules. Who pays for a damage is another question, with other laws.
Three things that people mix up: who does the job, who gets the fine, who pays the damage.
Türkiye: a regulation for the type approval of fully automated vehicles since 1 December 2024. It follows the one of the European Union.
Responsibility in general and "moral crumple zone": E3.3. The overview by country: C9.G13.`,
  );
  D.table(
    s,
    [
      ['Who drives', 'Who watches the road', 'Example of a rule'],
      ['A person with help (0 to 2)', 'the person, always', 'same as in every car'],
      ['The car, a person can take over (3)', 'the car, until the person has taken over', 'UK act of 2024, not yet in force: the person is in general not punished for the way the car drives'],
      ['The car, no person (4)', 'the car; a company runs it', 'California 2026: the police send the notice of a violation to the manufacturer'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.5, 3.6, 5.03], fs: 18, rowH: 0.98 },
  );
  wide(s, 'A good rule says exactly **when** the job changes hands, and who answers from this moment on.', 5.65, 0.8, 20);
  src(s, cites('ukavact2024', 'cadmv2026') + '. Seen on 27 December 2026. Not legal advice.');
  D.deeper(s, 'C9.G13', 'The law in short');

  // ═════════════════════════════ C9.3
  D.section('C9.3 Seeing and guessing', 'C9.3 Seeing');
  // FIGURE C9_topic3_opener.gif | C9/C9_animations_1.py opener3
  s = H.opener(
    'C9.3',
    'What does the car know about the road?',
    ['Four kinds of eyes, a place, a map.', 'And the hardest part: what will the others do next?'],
    'About 34 minutes',
    `C9.3 OPENER (2 min)
The animation shows four kinds of sensors around the same car, one after the other. The ranges are drawn as an idea, not as data of a product.
A3.2 explains how each of them works. C3 finds and follows objects in the picture. Here we ask what is different on a road.
Plan: opener 2, eyes 4, how far 4, pixels 3, place 4, map 3, old map 3, lamp 6, wider 3, my move 2, together 34 minutes.`,
  );
  await D.fit(s, G + 'C9_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a car from above; cameras, laser, radar and ultrasound light up one after the other with their areas');

  s = D.slide(
    'Title only',
    'Four kinds of eyes, and what each one misses on a road',
    null,
    `FOUR KINDS OF EYES (4 min)
A3.2 has the full table. Here only the road.
Camera: the only one that reads colours, lamps and signs. A low sun or a dirty lens makes it blind.
Laser (lidar): distance for each point to some centimetres, day and night. Drops and dust send echoes, black cars send few.
Radar: measures directly how fast a thing comes nearer or moves away, and works in rain and fog. It does not measure the speed across. It is coarse, and it likes metal. A person is a weak echo. Some newer lasers measure this speed, too.
Ultrasound: a few metres, for parking.
Ask: "A pedestrian in dark clothes on a rainy night. Who sees the person?" Camera with light: perhaps. Laser: yes, with some noise. Radar: weak. This is why several kinds work together.
They can also fail together: behind a lorry all four see nothing.
Some companies drive with cameras only, others use all kinds. The physics above does not decide who is right. Tests do (C9.6).
Heat cameras (A3.2) would help at night with people and animals.`,
  );
  D.table(
    s,
    [
      ['', 'Good at', 'Misses', 'Bad day'],
      ['Camera', 'lamps, signs, colours, who is it?', 'exact distance', 'low sun, dirt, night'],
      ['Laser', 'distance to centimetres, shape', 'colour, text on signs', 'heavy rain, spray, fog'],
      ['Radar', 'how fast others come nearer', 'shape; weak echo of people', 'many metal things'],
      ['Ultrasound', 'the last metres', 'everything further away', 'soft clothes, wind'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.0, 4.2, 3.2, 2.73], fs: 19, rowH: 0.74 },
  );
  wide(s, 'They often fail on **different days**. This is why most cars without a driver use several kinds. Behind a lorry all are blind.', 5.5, 0.85, 20);
  src(s, cites('patole2017') + ' for radar. More in A3.2.');

  s = D.slide(
    'Title only',
    'How far must it see?',
    null,
    `HOW FAR (4 min)
Predict first: for which of the four jobs must the car see furthest?
All views are needed at least, so they are rounded up. A real car needs a reserve on top.
Row 1: way until it stands at 50 km/h (dry): 20.7 m.
Row 2: the same at 120 km/h: 96.03 m, on a wet road 127.8 m.
Row 3: to join a road with traffic at 50 km/h it wants a gap of 6 s: 6 × 13.89 = 83.3 m. The program of the exercise counts with 13.9 m/s and needs 83.4 m. In the panel this means 85 m. For a car that drives 60 km/h it is 100 m. In the exercise a taxi that sees only 50 m drives into danger although its rule is careful.
Row 4: a car that overtakes on a country road meets others that come towards it: both speeds add up. 90 and 90 km/h: 50 m each second. If passing takes 8 s, the car needs 400 m of free view. Example values.
So "sees 200 m" is much in a town and too little for overtaking on a country road. A car without a driver therefore does not overtake there.`,
  );
  D.table(
    s,
    [
      ['Job', 'What decides', 'View needed'],
      ['Stop at 50 km/h', 'own stopping way', '21 m'],
      ['Join a main road', '6 seconds of the others at 50 km/h', '84 m'],
      ['Stop at 120 km/h', 'own stopping way', '97 m, wet 128 m'],
      ['Overtake on a country road', '8 seconds, two cars with 90 km/h', '400 m'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.2, 5.0, 2.93], fs: 20, rowH: 0.76 },
  );
  wide(s, 'The range that a car needs depends on **the job**, not on the sensor.', 5.6, 0.8, 20);
  src(s, 'Own calculation, rounded up: reaction 0.5 s, braking 7 m/s², wet 5 m/s².');

  // FIGURE C9_topic3_pixels.png | C9/C9_animations_1.py pixels
  s = D.slide(
    'Text left',
    'A person at 100 metres is 28 pixels tall',
    [
      'A camera sees 60° and has a picture of 1,920 × 1,080 pixels.',
      'Ten metres away, a person fills 283 pixels. At 100 m only **28** are left.',
      'Is this a person, a sign, or a bin? Will this person walk?',
      'More pixels cost more computing time. So many cars have one camera with a wide view and one that looks far, like binoculars.',
    ],
    `PIXELS (3 min)
The drawing is averaged down to exactly the pixels that such a camera would have. Real cameras add noise and blur.
Own calculation: focal length in pixels = 960 / tan(30°) = 1,663. Height 1.7 m / 100 m × 1,663 = 28 pixels. Width of the shoulders 0.5 m: 8 pixels.
At 120 km/h the car needs 96 m to stand. So it has to understand these 28 pixels at once.
A lens with a view of 20° instead of 60° gives 3.3 times as many pixels: 93.
How a network finds a person in a picture: C3.5. Camera and focal length: C3.1.`,
  );
  await H.fig(s, A + 'C9_topic3_pixels.png', 'The same person drawn with the pixels of a camera at 10, 25, 50 and 100 metres: 283, 113, 57 and 28 pixels tall', {
    key: 'Far away means **few pixels**, and at high speed the car has to decide there.',
    src: 'Own drawing and calculation.',
  });

  // FIGURE C9_topic3_position.gif | C9/C9_animations_1.py position
  s = D.slide(
    'Text left',
    'In which lane am I?',
    [
      'A satellite receiver as in a phone is wrong by some metres, more between high houses. This is a whole lane.',
      'The car compares what it sees with its map: poles, kerbs, walls, lines. The goal: to know its place to about **10 cm**.',
      'Why so exact? In a lane of 3.5 m, a car with mirrors has 70 cm on each side. The error of the place, the steering and the map must share them.',
    ],
    `IN WHICH LANE (4 min)
The error of the satellites in the animation is an example: a slow drift of up to almost 4 m. The 10 cm below are an example, too.
Finding the place by comparing with a map: C3.4 (particle filter) and C4. Satellites with correction data reach centimetres under open sky, but not in every street (A3).
How exact is needed? Reid and others (2019, authors from a car maker) calculated for local roads: the error should stay below 0.29 m always, which means 0.10 m most of the time (95%). This is what a car needs, not what every car reaches. C9.G8 shows the budget.
2.1 m is our example for a car with mirrors: (3.5 − 2.1) / 2 = 0.70 m.
Ask: what if the snow covers the lines and kerbs? Poles and walls still stand there.`,
  );
  await H.fig(s, G + 'C9_topic3_position.gif', 'Animation: with satellites alone the calculated place of a car drifts into the next lane; compared with the map it stays within about 10 centimetres', {
    key: '“About here” is not enough **for a wheel**.',
    src: cites('reid2019') + '. Drawing: example values.',
  });
  D.deeper(s, 'C9.G8', 'Why 10 centimetres?');

  // FIGURE C9_topic3_layers.png | C9/C9_animations_1.py layers
  s = D.slide(
    'Text left',
    'A map that also knows the rules',
    [
      'The map of a car without a driver has several layers. The lowest one is for “where am I?”.',
      'Then come lanes and how they connect, and rules: speed, priority, where to stop.',
      'On top lies what the car sees **now**: people, cars, cones.',
      'The map says what **should** be there, also behind the next corner. The sensors say what **is** there.',
    ],
    `THE MAP (3 min)
C4 explains how such maps are made. Here it is about what stands in them.
The map is a kind of memory: the car expects a traffic light at this place, so it searches there and notices when it is dark.
Not all companies use exact maps. Some build a small map from the cameras while they drive. The price of exact maps: somebody has to drive every road and keep the map fresh.
Question: which layer changes how often? Ground: years. Lanes: months. Rules: months. Top layer: tenths of a second.`,
  );
  await H.fig(s, A + 'C9_topic3_layers.png', 'Four layers above each other: exact shape of the ground, lanes and where they lead, rules such as speed limits, and on top what the car sees now');

  s = D.slide(
    'Text top',
    'The map says road. The cones say no road',
    ['Moment 6 of the ride. Yesterday this lane was open. Today workers have closed it. Whom does the car believe?'],
    `THE OLD MAP (3 min)
C6.4 has two official letters of 23 November 2026 about 4,488 driving systems of one company: cars could drive into closed lanes of motorways, and could start again although a person regulated the traffic by hand. Both were reported by the company itself. So this moment is a real one, also for experienced companies.
THE RULE OF THUMB on the slide: news that makes the road smaller counts at once. News that makes it larger needs a good proof.
Why not always believe the sensors? A plastic bag is not a wall, and a missing line is not a missing lane.
The fleet helps: the first car meets the cones, all the others know it a moment later.
Cones have a meaning only together. One cone on the pavement means nothing. Five in a slanting row mean: leave this lane.`,
  );
  three(
    s,
    [
      ['Map', '“Two lanes, 50 km/h.” Made three weeks ago.', X.T],
      ['Eyes', '“Seven orange things in a slanting row.” One second ago.', X.S],
      ['Decision', 'Slower. Leave the lane. If this is not possible: stop and ask for help.', X.A],
    ],
    2.3,
    2.55,
  );
  wide(s, 'Bad news counts **at once**. Good news needs a **proof**. And the first car tells all the others.', 5.15, 0.9, 20);
  src(s, 'Two recalls of November 2026 are about such cases: ' + cites('nhtsa26e086', 'nhtsa26e087') + '. More in C6.4.');

  s = D.slide(
    'Title only',
    'Predict: the lamp blinks. Will it turn?',
    null,
    `PREDICT: THE LAMP (3 min)
Moment 3 of the ride. A car comes towards us. If it turns, it crosses our way.
Invented but reasonable numbers. Let the class guess the percentage first. Then count with 100 cars, not with a formula:
of 100 cars 20 turn, 18 of them with the lamp on. 80 go straight on, 4 of them with a forgotten lamp.
So 22 cars blink, and 18 of these turn: 18 / 22 = 82%.
Do not show the result yet. The next slide has the animation.
This is Bayes' rule from C3.2, counted by hand.`,
  );
  H.rows(
    s,
    [
      ['100 cars come here', '20 of them turn. 80 go straight on.', X.INK],
      ['Those who turn', '9 of 10 use the lamp. One forgets it.', X.S],
      ['Those who go straight on', '1 of 20 has forgotten to switch it off.', X.A],
    ],
    0.6, 1.45, 12.13, 1.0, 0.17, 4.3, { f1: 23, f2: 21 },
  );
  D.card(s, 0.6, 5.1, 12.13, 1.45, { fill: X.DK });
  D.txt(s, 'This car blinks. How likely is it that it turns in front of us?\n90%, 82%, 50%?', { x: 1.0, y: 5.1, w: 11.3, h: 1.45, fontSize: 26, bold: true, color: 'FFFFFF', valign: 'middle', align: 'center' });

  // FIGURE C9_topic3_indicator.gif | C9/C9_animations_1.py indicator
  s = D.slide(
    'Text left',
    'A forecast is a list with chances',
    [
      '22 of the 100 cars blink. 18 of these turn: **82%**.',
      'Almost one in five drives straight on. So the taxi keeps **both** futures, each with a number, and rolls a little slower.',
      'Now the car also slows down. At this place 70% of the blinking cars that turn do this, and 5% of the blinking cars that go straight on.',
      '18 × 0.70 = 12.6 cars against 4 × 0.05 = 0.2 cars: **98%**. A second good sign makes the forecast much surer.',
    ],
    `THE LAMP: RESULT (3 min)
18 / 22 = 0.818.
Second sign, invented: among the cars that BLINK, 70% of those who turn are already slowing down here, and 5% of those who go straight on. 18 × 0.7 = 12.6 and 4 × 0.05 = 0.2, so 12.6 / 12.8 = 98%. One needs the numbers for blinking cars, not for all cars.
If it turns, it crosses our way. It has to give way to us, and we are ready for the case that it does not. Hard braking for each blinking car would be for nothing in almost one of five cases.
And without a lamp? 2 of the 78 cars that do not blink turn: 2.6%. For us this is the more dangerous mistake. A lamp is a sign, not a promise.
A bad sign, or one that says the same as the first, helps little.
C6.4 has the same idea with one person and three futures, and shows why the average of futures is wrong.
How good are such forecasts? Public test data have hundreds of hours of real traffic; the task is to say where everybody will be in the next 8 s (Ettinger and others 2021, data of a company). C9.G6 shows how forecasts are scored.`,
  );
  await H.fig(s, G + 'C9_topic3_indicator.gif', 'Animation: a car comes towards us. Before it signals the chance that it turns is 20 percent, with the lamp 82 percent, and when it also slows down 98 percent', {
    src: 'Invented numbers, own calculation. ' + cites('ettinger2021'),
  });
  D.deeper(s, 'C9.G6', 'Several futures');

  // FIGURE C9_topic3_wider.gif | C9/C9_animations_1.py wider
  s = D.slide(
    'Text left',
    'The farther ahead, the wider',
    [
      'Now we know exactly where the car is. In two seconds? In four?',
      'It may brake, speed up or change the lane. After one second 9 of 10 possible places lie in a piece of about 1.4 m. After four seconds the piece is about **22 m** long.',
      'This is why a plan is made for some seconds only, and made again **ten times per second**.',
      'A car that wants to be sure for 10 seconds would never leave.',
    ],
    `WIDER AND WIDER (3 min)
Own simulation with invented drivers: 400 futures of one car at 50 km/h. The acceleration is spread around −0.2 m/s² with 0.9 m/s², between −3 and 1.5; one in five changes the lane. The width of the middle 90% of the places along the road is 1.38 m after 1 s, 5.52 m after 2 s and 22.08 m after 4 s. The picture rounds it up to one decimal.
Half of a × t²: twice the time, four times the width.
"Ten times per second" is a usual order of size, not a rule. C7 explains planning again and again with a moving horizon.
C6.4 shows the same with a box around a robot that grows with time.`,
  );
  await H.fig(s, G + 'C9_topic3_wider.gif', 'Animation: 400 possible places of a car spread out along the road; 9 of 10 lie in a piece of about 1.4 metres after one second and of about 22 metres after four seconds', {
    key: 'Think some seconds ahead, act a little, **look again**.',
    src: 'Own simulation with invented drivers.',
  });

  s = D.slide(
    'Title only',
    'My move changes theirs',
    null,
    `MY MOVE CHANGES THEIRS (2 min)
A weather forecast does not change the weather. A forecast of traffic does: the others see what we do.
In the exercise the driver behind us brakes because we join. A program that treats this car like a stone that rolls on sees a contact and never leaves. A program that counts on it too much forces others to brake hard.
C8 and E2.G4 have the mathematics: planning with the answer of the other person (Sadigh and others 2016).
The right use: count on small, everyday reactions. Do not count on an emergency stop of somebody else.
The European regulation says it with numbers: when a car without a driver joins a road, a driver with priority should not have to brake. And the time to collision must stay above a line. The line is calculated with a braking of 3 m/s² after a reaction of 1.5 s. C9.G5.`,
  );
  three(
    s,
    [
      ['The others are stones', 'They roll on whatever we do. Our car finds no gap and **waits for ever**.', X.S],
      ['The others will brake', 'Our car goes, always. One day somebody **does not look**.', X.A],
      ['They help a little', 'We count on a small, normal reaction, and check that it really comes.', GRN],
    ],
    1.45,
    3.2,
  );
  wide(s, 'Driving is a **conversation**: a small move, a look at the answer, the next move.', 4.95, 0.85, 20);
  src(s, cites('sadigh2016', 'eu2022-1426') + '. More in E2.');

  // ═════════════════════════════ C9.4
  D.section('C9.4 Go or wait?', 'C9.4 Gaps');
  // FIGURE C9_topic4_opener.gif | C9/C9_webots_gif.py join
  s = H.opener(
    'C9.4',
    'Go now, or wait?',
    ['The taxi stands at the end of the station road.', 'Cars come from the left. They have priority.', 'Which gap is large enough?'],
    'About 36 minutes',
    `C9.4 OPENER (1 min)
The animation is a recording of the exercise in Webots. The taxi waits, then it joins the main road.
If the students did experiments 1 and 2 at home, collect their numbers now: which gap did they choose, and why?
Plan: opener 1, seconds not metres 3, our own time 3, predict and three gaps 5, the cost of care 5, clever rule 2, no car seen 4, following 3, parked cars 5, lane change 3, many plans 2, together 36 minutes.`,
  );
  await D.fit(s, G + 'C9_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Recording from the simulation: a white taxi waits at a side road, cars pass from the left, then it turns right and joins them');

  s = D.slide(
    'Title only',
    'Measure the gap in seconds, not in metres',
    null,
    `SECONDS, NOT METRES (3 min)
56 m is 4.0 s at 50 km/h (13.9 m/s) and 2.2 s at 90 km/h (25 m/s).
Children learn this wrongly, too: they look at the distance of a car, not at its speed.
A gap in seconds asks the right question: how much time do I have until this car is here?
A radar measures the speed directly. A camera must compare several pictures.
In the exercise the choice "Rule" changes between the two rules. With drivers that all go about 50 km/h both rules look equal. One fast driver shows the difference (C9.6).`,
  );
  [
    ['50 km/h', '4.0 s', 'We can join the road, but often the other one has to brake for us.', X.S, 0.6],
    ['90 km/h', '2.2 s', 'Too short. The other one must brake very hard, or there is a contact.', X.A, 6.765],
  ].forEach(([v, t, w, col, x]) => {
    D.card(s, x, 2.15, 5.965, 3.0);
    D.txt(s, `A car is 56 m away and drives ${v}.`, { x: x + 0.3, y: 2.3, w: 5.4, h: 0.6, fontSize: 20 });
    D.txt(s, t, { x: x + 0.3, y: 2.95, w: 5.4, h: 0.95, fontSize: 48, bold: true, color: col });
    D.txt(s, w, { x: x + 0.3, y: 3.95, w: 5.4, h: 1.05, fontSize: 19 });
  });
  D.txt(s, 'The same distance, two different answers to the question “How long until it is here?”', { x: 0.6, y: 1.3, w: 12.1, h: 0.6, fontSize: 21 });
  wide(s, 'Time to arrival = distance / speed. This one division makes the rule fit **every speed**.', 5.4, 0.85, 20);
  src(s, 'Own calculation: 50 km/h = 13.9 m/s, 90 km/h = 25 m/s.');

  s = D.slide(
    'Title only',
    'How much time do we need ourselves?',
    null,
    `OUR OWN TIME (3 min)
Times of the taxi in the exercise, own simulation without other cars. It speeds up with 2 m/s², a quiet value for passengers, and drives the bend with about 3 m/s² to the side.
0.5 s: the wheels obey. 1.2 s: the first corner is in the lane, from now on the others must react. 3.6 s: the car is straight in the lane, with 18 km/h. 9 s: 46 km/h, after 58 m. 10 s: 48 km/h, after 71 m.
So after 3.6 s we are in the lane, but slow. A car behind that drives 50 km/h still comes closer with 9 m/s.
This is the reason why 4 s are not enough, although we "need" only 3.6 s.
A stronger motor helps (4 m/s²), but Elif spills her tea, and wet tyres slip.`,
  );
  H.rows(
    s,
    [
      ['0.5 s', 'The decision has reached the wheels.', X.T],
      ['1.2 s', 'The first corner is in the lane. **From now on others must react.**', X.A],
      ['3.6 s', 'We are straight in the lane, but only with 18 km/h.', X.A],
      ['about 10 s', 'We are nearly as fast as the others (48 km/h).', GRN],
    ],
    0.6, 1.45, 12.13, 0.92, 0.14, 2.6, { f1: 25, f2: 21 },
  );
  wide(s, 'To be in the lane is not enough. We must also become **fast enough**. Which gap would you take: 3, 4 or 6 seconds?', 5.8, 0.85, 20);
  src(s, 'Own simulation: the taxi of the exercise, 2 m/s².');
  D.deeper(s, 'C9.G5', 'How large must it be?');

  // FIGURE C9_topic4_three_gaps.gif | C9/C9_animations_2.py three_gaps
  s = D.slide(
    'Text left',
    'The same traffic, three rules',
    [
      '**3 seconds:** the taxi leaves after 1.5 s. The driver behind cannot brake in time.',
      '**4 seconds:** no contact. But the driver behind has to brake with 6 m/s². Loose things in that car may slide forward.',
      '**6 seconds:** the taxi waits 10.6 s. The others hardly notice it.',
      'One ride shows the idea. For a rule we need **thousands of rides**.',
    ],
    `THREE GAPS (5 min)
First collect votes for 3, 4 or 6 seconds. Then start the animation: ride number 90 of the exercise, three times with the same cars.
The other drivers need 1.5 s until they react, and then follow the car ahead.
The strongest braking behind us in this ride: 7, 6 and 0.4 m/s².
Everyday braking is 1 to 3 m/s². We call more than 4 "hard".
Ask: who made the ride with 4 s safe? The other driver. Our rule used up his or her reserve.
A ride without contact is not yet a good ride. This is why the exercise also counts the hard braking of others.`,
  );
  await H.fig(s, G + 'C9_topic4_three_gaps.gif', 'Animation: the same traffic three times. With a gap of 3 seconds there is a contact, with 4 seconds the driver behind brakes hard, with 6 seconds the taxi waits longer and all goes smoothly', {
    src: 'Own simulation: ride 90 of the exercise.',
  });

  const g = ['gap3.0', 'gap3.5', 'gap4.0', 'gap4.5', 'gap5.0', 'gap5.5', 'gap6.0', 'gap7.0', 'gap8.0'];
  s = D.slide(
    'Text left',
    'What does a careful car cost?',
    [
      'Each point is a rule, tested with **10,000 rides**.',
      'From 4 seconds on we counted no contact. But at 4 seconds somebody still brakes hard for us in 40% of the rides.',
      'At 6 seconds this happens in 0.2%. The average waiting time is now 11 s.',
      'From 7 to 8 seconds our counts did not change: zero. But the waiting grows from 16 to **23 s**, and a queue would grow behind a real taxi.',
    ],
    `THE COST OF CARE (5 min)
Own simulation, the program of the exercise, 700 cars per hour, each driver reacts after 1.5 s. 10,000 rides for each gap.
Gap, average waiting time, share of rides with braking of more than 4 m/s² behind us, contacts:
3 s: 2.2 s, 51%, 17% of the rides. 3.5 s: 3.0 s, 49%, 2.7%. 4 s: 4.0 s, 40%, none. 5 s: 6.7 s, 19%, none. 5.5 s: 8.4 s, 7.2%, none. 6 s: 10.7 s, 0.19% (19 rides), none. 7 s: 16.0 s, 0 rides, none. 8 s: 23.4 s, 0 rides, none.
"None in 10,000 rides" is a count and no proof. By the rule of three (E3.2) the true share is probably below 3 in 10,000, and only in this model.
With 8 s, 4 of the 10,000 taxis found no gap in 180 s and gave up; they are in the average with 180 s.
The spread between blocks of 1,000 rides: at 4 s between 38.5% and 41.4%, at 6 s between 0.0% and 0.3%.
Two other ways lead to a similar size: a European rule and a formula for the waiting time (C9.G5).
Is too careful also dangerous? People who wait long take smaller gaps, and drivers behind a car that hesitates overtake it. So waiting has a price. Our model has no queue behind the taxi, so it does not show this.
All of this is a simple model. The shape of the curve is the message, not the last digit.`,
  );
  s.addChart(
    pres.charts.SCATTER,
    [
      { name: 'waiting', values: g.map((k) => R[k].wait) },
      { name: 'rides with hard braking behind us (%)', values: g.map((k) => R[k].hard), labels: g.map((k) => (/^gap[34568]\.0/.test(k) ? k.slice(3, 4) + ' s' : ' ')) },
    ],
    {
      x: 5.7, y: 1.3, w: 7.03, h: 4.3, chartColors: [X.A], lineSize: 2.5, lineDataSymbol: 'circle', lineDataSymbolSize: 9, ...D.chartFonts, catAxisLabelFontSize: 14, valAxisLabelFontSize: 14, catAxisMinVal: 0, catAxisMaxVal: 25, catAxisMajorUnit: 5,
      valAxisMinVal: 0, valAxisMaxVal: 60, valAxisMajorUnit: 20, showCatAxisTitle: true, catAxisTitle: 'average waiting time (s)', catAxisTitleFontSize: 14, catAxisTitleColor: X.G, showLabel: true, dataLabelFormatScatter: 'custom', dataLabelPosition: 'r', dataLabelFontSize: 15, dataLabelFontBold: true, dataLabelColor: X.INK, showTitle: true, title: 'Rides in which the driver behind brakes hard (%)', titleFontSize: 16, titleColor: X.INK, showLegend: false,
      altText: 'Curve: from a gap of 3 seconds with 2.2 seconds of waiting and 51 percent hard braking down to a gap of 6 seconds with 10.7 seconds and 0.2 percent, then at zero to 8 seconds with 23.4 seconds', objectName: 'Waiting and hard braking',
    },
  );
  key(s, 'Safety and progress pull in different directions. **People must choose the point.**', 5.7, 0.8);
  src(s, 'Own simulation: 10,000 rides for each point.', 5.7, 6.6, 7.03);

  s = D.slide(
    'Title only',
    'A clever rule against one good number',
    null,
    `CLEVER OR SIMPLE (2 min)
Own simulation. All drivers wish to go about 50 km/h (40 to 60).
10,000 rides for each rule, always the same 10,000. No contact in any of them.
Rule 1: the gap in metres, 6 s × 13.9 m/s = 83.4 m. Rule 2: 5.9 s. Rule 3: the gap that we ask for grows with the speed of the other car: 1.5 s plus speed divided by 3 m/s². It is similar to the idea in the European regulation: time to react plus time to brake.
Exact numbers for hard braking: 1.70%, 0.57% and 1.11%. The clever rule saves 0.2 s and causes a little more hard braking. This is no real progress.
With one far too fast driver in 100: 5.9 s has 0.98% hard braking and the clever rule 1.50%. No contact in 10,000 rides for both. So the clever rule does not pass the test of experiment 7 (below 1% in both kinds of traffic).
A good habit in engineering: always compare a clever method with the best simple one, not with a bad one. We say so also when our own idea loses.
One would expect that the clever rule wins when the speeds differ much. Our test with fast drivers says no. We looked at 2,000 of these rides: 27 have hard braking. In 19 of them the taxi left before a slow car (39 to 46 km/h, only 5.3 to 5.9 s away), because the rule asks slow cars for less time. In the other 8 it saw no car: the fast one was still more than 120 m away, beyond our view. In these 8 rides the rule with 5.9 s has the same problem. No rule for the gap can repair a view that is too short: 100 km/h and 6 s need 167 m.`,
  );
  D.table(
    s,
    [
      ['Rule: go if the next car is …', 'Average waiting', 'Hard braking behind us'],
      ['83.4 m away', '12.5 s', '1.7%'],
      ['5.9 s away', '10.2 s', '0.6%'],
      ['1.5 s + speed / (3 m/s²) away', '10.0 s', '1.1%'],
    ],
    { x: 0.6, y: 1.5, w: 12.13, colW: [6.2, 2.8, 3.13], fs: 21, rowH: 0.85 },
  );
  wide(s, 'Metres lose against seconds. The clever rule wins **almost nothing** against one well chosen number. Always compare with the best simple rule.', 5.2, 1.05, 20);
  src(s, 'Own simulation: 10,000 rides of the exercise for each rule.');

  // FIGURE C9_topic4_unseen.gif | C9/C9_animations_2.py unseen
  s = D.slide(
    'Text left',
    '“I see no car” is not “there is no car”',
    [
      'A hedge hides the road. The taxi sees only 50 m. Its rule is careful: 6 seconds.',
      'It sees no car, so it goes. A car behind the hedge arrives in 5.5 s.',
      'In 10,000 rides: 103 contacts, and hard braking in 44% of the rides. The careful rule is **useless** without a far view.',
      'Better: act as if a car comes **exactly where the view ends**. With 50 m the taxi then stays. It needs a view of 84 m.',
    ],
    `WHAT WE DO NOT SEE (4 min)
50 m are 3.6 s at 50 km/h. For a gap of 6 s the car must see 6 × 13.89 = 83.3 m; the program counts with 13.9 m/s and needs 83.4 m, so 85 m on the slider.
Results of the exercise, 10,000 rides each, gap 6 s: view 120 m: no contact, 0.2% hard braking. View 50 m: 103 contacts, 44%. View 50 m and "a car comes where the view ends": it never leaves. View 85 m: 0 contacts, 1.2%, waiting time 10.5 s, with and without the imagined car.
Why is there no difference at 85 m? The imagined car always stands at the end of the view. There it is 85 / 13.9 = 6.1 s away, and this never forbids a rule of 6 s. At 50 m it is 3.6 s away and always forbids it. So the switch is a fixed test: "Is my view long enough for my rule?" It does not show the hidden car. What makes the ride better is the longer view.
The test contains an assumption: the hidden car drives 50 km/h, the usual speed. A car with 60 km/h needs only 5.1 s for 85 m. The higher the speed that one assumes, the farther one must see: 100 m for 60 km/h and 6 s. C9.G7 comes back to this: every safe distance needs an assumption.
"It never leaves" is the right answer of the rule: from here one cannot join safely. What would a person do? Creep forward until the view is better. Moving a little to see more is an action for getting information (C8 has more on this).
C8.G items and C5 have the same idea for robots at corners. A program must store "free", "occupied" and "not seen" as three different things (C4.1).`.replace("C8.G items and C5 have the same idea for robots at corners. ", ''),
  );
  await H.fig(s, G + 'C9_topic4_unseen.gif', 'Animation: the taxi sees 50 metres of the road and finds it free, while a car just outside of its view arrives in 5.5 seconds', {
    key: 'Three answers, not two: **free, occupied, not seen**.',
    src: 'Own simulation: the exercise with a view of 50 m.',
  });

  s = D.slide(
    'Title only',
    'Following: three wishes in one rule',
    null,
    `FOLLOWING (3 min)
Now the taxi drives in the lane. From here on one rule does the work, all the time.
The three wishes are added up as three terms of one equation (intelligent driver model, Treiber and others 2000). In the exercise all cars use it. C9.G3 has the equation.
RESULTS of experiment 5, 10,000 rides each: the car ahead looks for a parking place and drives 30 km/h, then an animal runs into the road and it brakes as hard as it can.
"We wish" is the setting T of the rule. In brackets is the measured time to the car ahead when it begins to brake (median). It is longer, because the rule also keeps 2 m and wants to brake gently.
The percentages count only the rides in which the car ahead really braked like this. In 5 to 7 of 100 rides it was too far away. The panel shows counts for 500 rides: for 1.0 s and a reaction of 1.5 s 444 contacts in 474 rides with hard braking of the car ahead, that is 94%. In 10,000 rides: 8,722 of 9,298, also 94%.
Our reaction 0.5 s: with a wish of 1.5 s, 1.0 s and 0.5 s no contact. With 0.3 s contact in 66%.
Our reaction 1.5 s: with 1.0 s contact in 94%, with 1.5 s in 11%, with 2.0 s none.
WHY IS 1.7 s NOT ENOUGH with a reaction of 1.5 s? The rule of the bus needs equal speeds and full braking at once. Here (medians of 300 rides) we drive 39 km/h and the car ahead 30 km/h, and our taxi reaches full braking only after 2.3 s. So "longer than our reaction" is the least that we need, not enough in itself.
All cars here can brake equally hard (7 m/s²). If the car ahead has better brakes, we need more: C9.G7.
A car that reacts faster could follow more closely. But who is behind it? And can the brakes of a lorry do the same?
Many cars in a row, and why jams appear from nothing: E1 and C9.G3.`,
  );
  three(
    s,
    [
      ['1 Get there', 'I want to drive 50 km/h.', X.S],
      ['2 Keep the time', 'I want 1.5 s to the car ahead, and 2 m when we stand.', X.T],
      ['3 Brake gently', 'If I come closer quickly, I start to brake early.', X.A],
    ],
    1.4,
    1.95,
  );
  D.table(
    s,
    [
      ['The car ahead brakes as hard as it can', 'We react after 0.5 s', 'We react after 1.5 s'],
      ['We wish 1.0 s to it', 'no contact (1.5 s)', '**contact in 94%** (1.7 s)'],
      ['We wish 2.0 s to it', 'no contact (2.5 s)', 'no contact (2.7 s)'],
    ],
    { x: 0.6, y: 3.6, w: 12.13, colW: [4.6, 3.6, 3.93], fs: 19, rowH: 0.6 },
  );
  wide(s, 'Longer than our reaction is only **the least**: we also come closer, and we do not brake fully at once.', 5.6, 0.85, 19);
  src(s, cites('treiber2000') + '. Own simulation, 10,000 rides for each field. In brackets: the real time when the car ahead begins to brake (median).');
  D.deeper(s, 'C9.G3', 'The equation');

  s = D.slide(
    'Text top',
    'Predict: how fast may it pass a row of parked cars?',
    ['Moment 4 of the ride. There is a school on the right. A child could run out between two parked cars. The car sees it only when it is **10 m** ahead.'],
    `PREDICT: PARKED CARS (2 min)
Ask for a number in km/h before you go on. There is no sign, the limit is 50.
Hint: at which speed does the car stand after 10 m? Way = speed × 0.5 s + speed² / (2 × 7 m/s²).
Some will say: "then it can never drive". Take this seriously. It is the question of C9.6: how much risk is acceptable? A person who drives past a school with 50 km/h has also answered it, without saying so.
Rule 126 of the British Highway Code: drive at a speed that will allow you to stop well within the distance you can see to be clear.`,
  );
  H.big(s, 0.6, 2.5, 3.91, '50 km/h', 'the limit on the sign', X.A, 1.5);
  H.big(s, 4.71, 2.5, 3.91, '30 km/h', 'usual near schools', X.T, 1.5);
  H.big(s, 8.82, 2.5, 3.91, '10 km/h', 'like a runner', X.S, 1.5);
  D.card(s, 0.6, 4.4, 12.13, 1.6, { fill: X.DK });
  D.txt(s, 'The car reacts after 0.5 s and brakes with 7 m/s².\nWrite down your speed before you turn the page.', { x: 1.0, y: 4.4, w: 11.3, h: 1.6, fontSize: 25, bold: true, color: 'FFFFFF', valign: 'middle', align: 'center' });

  // FIGURE C9_topic4_parked_cars.gif | C9/C9_animations_2.py parked
  s = D.slide(
    'Text left',
    'Not faster than you can stop within your view',
    [
      'From 30 km/h the car needs 9.2 m. It stands just before the child.',
      'From 50 km/h it needs 20.8 m. After 10 m it still drives **44 km/h**.',
      'The rule: the way until it stands must be shorter than the free view. 5 m of view: 20 km/h. 10 m: 31. 20 m: 48.',
      'A surprised person needs 1.5 s and may only drive 19 km/h here.',
    ],
    `PARKED CARS: RESULT (3 min)
Own calculation. Solve v × T + v² / (2a) = d for v. With T = 0.5 s and a = 7 m/s²: d = 5 m gives 20.0 km/h, 10 m 31.8, 15 m 41.1, 20 m 48.9, 30 m 62.2. On the slide these limits are rounded DOWN, because a limit must not be rounded up.
The limit has no reserve: the car stops exactly at the child. A real rule needs some metres more. The Highway Code says "well within".
With T = 1.5 s: 10 m gives 19.1 km/h, 20 m 33.3.
50 km/h after 10 m: 6.9 m reaction, 3.1 m braking, speed left √(13.9² − 2 × 7 × 3.1) = 12.2 m/s = 44 km/h.
Again "not seen" is not "free": the car plans for the child that it does not see.
Other ways to win: drive more to the left, away from the parked cars, and the view becomes longer. Look under the cars for feet: the laser sees them.
Does a real taxi drive like this everywhere? Then it would be the slowest car in the town. The company chooses, and has to give reasons.`,
  );
  await H.fig(s, G + 'C9_topic4_parked_cars.gif', 'Animation: a child runs out between parked cars 10 metres ahead. From 50 km/h the car cannot stop in time, from 30 km/h it stands before the child', {
    key: 'Speed is a promise about **what you cannot see**.',
    src: cites('highwaycode2026') + '. Own calculation.',
  });

  // FIGURE C9_topic4_lane_change.png | C9/C9_animations_2.py lane_change
  s = D.slide(
    'Text left',
    'Changing the lane: three questions',
    [
      'Moment 5: a van stands in our lane. The taxi wants to go to the left lane.',
      'It asks three questions. All three answers must be yes, **at the same time**, for some seconds.',
      'The third one is about somebody else: the driver behind must not have to brake hard for us.',
      'If an answer changes on the way, it asks again: go back, or finish? **What is free now?**',
    ],
    `CHANGING THE LANE (3 min)
Both lanes go in the same direction in this drawing.
1: still room until the van? 2: free room ahead in the new lane? 3: the car behind in the new lane: does it keep enough room, without hard braking?
To go back is not always right: the old place may be taken. So the car compares both ways at every moment.
The third question can be turned into a number: my gain in acceleration against the loss of the others, with a factor for politeness (Kesting and others 2007). C9.G5.
A politeness of 0 is a selfish driver, 1 counts others as much as oneself.
Then the lamp goes on. The lamp is not a right. It is a question to the others: C9.3.
With opposite traffic in the left lane there is a fourth question: how long until somebody comes towards us?`,
  );
  await H.fig(s, A + 'C9_topic4_lane_change.png', 'A road with two lanes from above. The taxi is behind a van and wants to change to the left. Numbered gaps: room in front of it, room ahead in the new lane, room behind in the new lane', {
    src: cites('kesting2007') + ' for question 3.',
  });
  D.deeper(s, 'C9.G5', 'A price for politeness');

  // FIGURE C9_topic4_many_plans.gif | C9/C9_animations_2.py bundle
  s = D.slide(
    'Text left',
    'Many small plans along the lane',
    [
      'How does the taxi find its way around the van? It writes down many short plans: how far to the side, and how quickly.',
      'It crosses out plans that touch something or are too sharp for the passengers.',
      'From the rest it takes the one with the best price: gentle, quick, not far from our own lane.',
      'A moment later it starts **again**.',
    ],
    `MANY PLANS (2 min)
C6.4 has the same idea with thirty ideas and a price list. New here: the plans are written along the lane (how many metres forward, how many to the side), not in x and y. So one formula fits every bend. C9.G4.
Own calculation for the picture: 24 plans at 8 m/s, a van 29 m ahead; 20 are crossed out (contact, wrong side, or more than 3 m/s² to the side), 4 remain.
Two other ways: a planner that calculates the best motion under limits (C7), and networks that propose plans (C5.8).
E3.6: above all plans stands a simple rule with the last word.`,
  );
  await H.fig(s, G + 'C9_topic4_many_plans.gif', 'Animation: 24 short plans fan out in front of the taxi, those that touch the van or are too sharp turn red, 4 remain, the best one is driven', {
    key: 'Write down many, cross out, choose, **do it again**.',
    src: cites('werling2010') + '. More in C6.4 and C7.',
  });
  D.deeper(s, 'C9.G4', 'Along and across');

  // ═════════════════════════════ C9.5
  D.section('C9.5 Learning to drive', 'C9.5 Learn');
  // FIGURE C9_topic5_opener.gif | C9/C9_animations_2.py opener5
  s = H.opener(
    'C9.5',
    'Can a car learn to drive by watching?',
    ['A camera picture goes in, a steering angle comes out.', 'Between them: a network that has watched people.'],
    'About 23 minutes',
    `C9.5 OPENER (3 min)
The idea is old. In 1988 a small network steered a van with a picture of 30 × 32 points (Pomerleau). In 2016 a larger one drove on real roads for a while with a camera and 72 hours of examples (Bojarski and others). D2.3 tells this history and shows why a copy leaves the road after a push.
Here we ask only what is special about cars, and why a good result on a recording says little.
Plan: opener 3, three ways 4, predict 3, result 5, big tests 4, checked outside 4, together 23 minutes.`,
  );
  await D.fit(s, G + 'C9_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a camera picture of a bending road and below it a steering wheel that turns with the bend');

  // FIGURE C9_topic5_three_ways.png | C9/C9_animations_2.py three_ways
  s = D.slide(
    'Text left',
    'Three ways to build a driver',
    [
      '**Boxes:** people program each part and the words between the parts: “car, 30 m, 12 m/s”.',
      '**One network:** it learns everything at once, from the picture to the wheel. It can use hints that no person has thought of. But who finds the mistake?',
      '**The mix:** learned parts that are trained together, still with words between them. A programmed rule checks the plan at the end.',
    ],
    `THREE WAYS (4 min)
In practice, the first box (seeing) has been learned almost everywhere for years. The dispute is about predicting and planning.
One network that is trained from end to end: survey by Chen and others 2024. A network with parts for seeing, predicting and planning that is trained for the plan: Hu and others 2023.
Advantage of words between the parts: after a mistake one can look which part was wrong. A test can also check one part alone.
Disadvantage: what does not fit into the words is lost. "The ball probably belongs to a child" is no box with a speed.
Networks that explain a scene in sentences: D3 and C2. They are slow and can be wrong with great confidence.
Companies say little about what exactly they use, so we name none here.`,
  );
  await H.fig(s, A + 'C9_topic5_three_ways.png', 'Three rows: programmed boxes see, predict, plan, steer; one learned network from the camera to the steering; learned parts see, predict, plan with a programmed check at the end', {
    src: cites('chen2024e2e', 'hu2023uniad'),
  });

  s = D.slide(
    'Title only',
    'Predict: which student drives better?',
    null,
    `PREDICT: TWO STUDENTS (3 min)
An own experiment, small enough for a laptop (C9/C9_learner.py). A calculated driver follows a car through town traffic with stops, 60 rides of 2 minutes. Two small networks learn from the recording.
Student A gets what the sensors say: distance, own speed, speed difference, with some noise (8% of the distance, 0.7 m/s on the speed difference; the own speed is exact).
Student B gets the same and one more number: its own acceleration a tenth of a second ago.
The answer of a network is an acceleration, ten times per second. ERROR: the difference between this answer and what the driver did. Example: the driver brakes with 1.0 m/s², the network says 0.8. The error is 0.2 m/s².
Test on a new recording: the average of all these differences. B is nine times better.
Learning from examples in general: D0.
Let the class vote: whom would you let drive? Ask for a reason.`,
  );
  [
    ['Student A', 'sees the road: distance, speed, how fast the gap closes', '0.18 m/s²', X.S, 0.6],
    ['Student B', 'sees the same, **and its own acceleration** a tenth of a second ago', '0.02 m/s²', X.A, 6.765],
  ].forEach(([t, a, b, col, x]) => {
    D.card(s, x, 2.2, 5.965, 2.95);
    D.txt(s, t, { x: x + 0.3, y: 2.35, w: 5.3, h: 0.55, fontSize: 26, bold: true, color: col });
    D.txt(s, a, { x: x + 0.3, y: 2.95, w: 5.4, h: 0.85, fontSize: 19 });
    D.txt(s, b, { x: x + 0.3, y: 3.8, w: 5.4, h: 0.7, fontSize: 36, bold: true });
    D.txt(s, 'average error on a new recording', { x: x + 0.3, y: 4.5, w: 5.4, h: 0.45, fontSize: 17, color: X.G });
  });
  D.txt(s, 'Two small networks watch a driver who follows another car. Ten times per second they answer: how hard to brake or speed up? The driver says −1.0 m/s², a network −0.8: an error of 0.2.', { x: 0.6, y: 1.25, w: 12.1, h: 0.85, fontSize: 20 });
  D.card(s, 0.6, 5.4, 12.13, 1.05, { fill: X.DK });
  D.txt(s, 'B is nine times more exact. Whom do you let drive?', { x: 1.0, y: 5.4, w: 11.3, h: 1.05, fontSize: 26, bold: true, color: 'FFFFFF', valign: 'middle', align: 'center' });
  src(s, 'Own experiment. The driver is calculated, too.');

  // FIGURE C9_topic5_recording_and_road.gif | C9/C9_animations_2.py learner
  s = D.slide(
    'Text left',
    'Good on the recording, bad on the road',
    [
      'In 800 rides each, A touches the car ahead in **9%**, B in **62%**.',
      'B has found a short way: “Do what you did a moment ago.” On the recording this is nearly always right, because the driver did the right thing before.',
      'On the road B repeats **its own** mistakes. It brakes late, because it was not braking.',
      'In 8% of its rides B also stands for a long time although the car ahead has left.',
    ],
    `TWO STUDENTS: RESULT (5 min)
Own experiment: 8 trainings with different random starts, 100 rides of 60 s each, the same rides for all.
A: 73 of 800 rides with contact, between 4 and 18 of 100. B: 499 of 800, between 36 and 84 of 100.
B stood for more than 5 s in one piece while the car ahead drove away in 64 of 800 rides, A never.
HOW DO WE KNOW THAT B COPIES ITSELF? We changed one input at a time. When its last acceleration changes by 1, the answer of B changes by 0.99; in the rule of the driver this weight is 0.6. When the distance is 20% shorter, the driver brakes 0.38 m/s² harder on average, B only 0.01.
The driver who was the model: no contact in 100 rides. The same driver with the noisy eyes of the students: no contact, and hard braking in 1 of 100 rides.
So the weak eyes are not the reason. Codevilla and others (2019) found the same with a camera network in a simulator: it stops and does not start any more, and trainings with other random starts drive very differently.
D2.3 calls it causal confusion, D2.G19 has the copycats. A longer memory is not wrong in itself; it needs training on the own mistakes (D2.3) or a test with feedback.`,
  );
  await H.fig(s, G + 'C9_topic5_recording_and_road.gif', 'Animation: two cars follow the same car. The one that sees only the road keeps its distance, the one that also gets its own last acceleration touches the car ahead', {
    src: 'Own experiment. Compare ' + cites('codevilla2019') + '.',
  });
  D.deeper(s, 'C9.G9', 'Two kinds of tests');

  s = D.slide(
    'Title only',
    'The same surprise in the large public tests',
    null,
    `LARGE TESTS (4 min)
FIRST ROW: Li and others (CVPR 2024) used a well known collection of recorded rides. A tiny network that gets only the own speed, the own acceleration and "left, straight, right", but NO camera picture, is about as good as large camera networks when it is compared with the recording. One reason: about 74% of the scenes are straight driving.
SECOND ROW: Dauner and others (2023), simulator with recorded cities. Their learned planner gets 86 of 100 points when it is compared with the recording, but only 50 when it drives in the simulator. A simple rule for following (the one from C9.4) gets 38 and 76.
So the order of the two turns around. C9.G9 has the table.
The word for the first test is open loop, for the second one closed loop. In German and Turkish classes the picture helps: reading a driving book, and driving.
The simulator is not the road either. But the mistakes come back to the driver there.`.replace("In German and Turkish classes the picture helps: reading a driving book, and driving.\n", ''),
  );
  D.table(
    s,
    [
      ['Who', 'Compared with a recording', 'Drives in a simulator'],
      ['A network **without a camera** (2024)', 'as good as large camera networks', 'not tested there'],
      ['A learned planner (2023)', '86 of 100 points', '**50** of 100 points'],
      ['A simple rule for following (2023)', '38 of 100 points', '**76** of 100 points'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [5.0, 3.9, 3.23], fs: 20, rowH: 0.85 },
  );
  wide(s, 'To say the same as a driver is not to drive like a driver. **A test needs feedback**: the car must live with its own mistakes.', 5.15, 1.05, 20);
  src(s, cites('li2024ego', 'dauner2023') + '. Two kinds of test: open loop, closed loop.');
  D.deeper(s, 'C9.G9', 'Two kinds of tests');

  s = D.slide(
    'Title only',
    'Learned inside, checked outside',
    null,
    `CHECKED OUTSIDE (4 min)
Same experiment, now with a checker of one line: if the car moves (faster than 0.1 m/s) and the measured distance is shorter than 1 m + 0.4 s × speed + (closing speed)² / (8 m/s²), brake with 6 m/s². The closing speed counts only if we come nearer, else it is 0. All else is up to the network.
Contacts: from 73 and 499 of 800 to 0 and 0. This is not a proof for all roads: the eight networks of each kind drove the same 100 rides.
Two different counts. Rides in which the car really brakes with more than 4 m/s² at least once: A 353 of 800 (44%), B 726 (91%). Rides in which the checker steps in: A 354, B 715. The two are close, but not the same: in 13 rides of B the network braked hard and the checker never stepped in. Without checker 0 rides of A and 41 of B (5%) had hard braking. So most of the hard braking comes with the checker. It acts in less than half a percent of the time (A 0.2%, B 0.4%), but in nearly every ride of B.
B stands for more than 5 s while the car ahead drives away in 23% of the rides (8% without checker): the checker can stop, but it cannot start.
So a checker removes the worst, and it does not make a good driver. It also shows how good the driver is: count how often the checker has to step in.
E3.6 has the general idea (guardian, safety filter), C5.8 a planner with rules and networks. C9.G7 has a rule for the distance that is meant for this job.`,
  );
  D.table(
    s,
    [
      ['800 rides each', 'Contact', 'Contact with checker', 'Hard braking with checker'],
      ['Student A: sees the road', '9%', '**0**', '44% of the rides'],
      ['Student B: also its own last move', '62%', '**0**', '91% of the rides'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.6, 1.8, 2.8, 2.93], fs: 20, rowH: 0.85 },
  );
  H.rows(
    s,
    [
      ['The checker', 'is one line: “Too close for the speed? Brake.” It is simple enough to test completely.', X.S],
      ['It cannot', 'make a bad driver good. B brakes hard in 9 of 10 rides, or stands and does not start.', X.A],
    ],
    0.6, 4.25, 12.13, 0.72, 0.12, 2.5, { f1: 20, f2: 18 },
  );
  wide(s, 'Networks **propose**, a simple rule has the **last word**. How often it speaks shows how good the network is.', 5.98, 0.62, 18);
  src(s, 'Own experiment. More in E3.6 and C5.8.');

  // ═════════════════════════════ C9.6
  D.section('C9.6 Good enough?', 'C9.6 Enough');
  // FIGURE C9_topic6_opener.gif | C9/C9_animations_2.py opener6
  s = H.opener(
    'C9.6',
    'When is it good enough?',
    ['339 million miles without a person at the wheel.', 'That sounds like proof. Of what?'],
    'About 36 minutes',
    `C9.6 OPENER (2 min)
Each square is one million miles, about 40 times around the earth. One company (Waymo) reports 339.1 million miles without a person at the wheel until September 2026, on its safety page, seen on 27 December 2026.
Ask before you go on: "What would you need to know in order to call this safe?" Write the answers on the board and come back at the end: compared with whom, which roads, what counts as an accident, who counts.
Plan: opener 2, compared with whom 3, how rare 4, in 2016 3, what the data say 5, a number has a width 4, four questions 4, who counted 3, twenty good rides 3, after the start 2, better on average 1, evidence 2, together 36 minutes.`,
  );
  await D.fit(s, G + 'C9_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: 339 squares fill up one after the other, each one stands for one million miles driven without a person at the wheel');

  s = D.slide(
    'Text top',
    'Better than whom?',
    ['“Safer than a person” sounds clear. But which person?'],
    `BETTER THAN WHOM (3 min)
The average of all accidents includes drunk, tired and very young drivers, old cars and bad weather. A careful person in a new car is much better than the average.
So "better than the average" can still be worse than you.
The government of the United Kingdom proposes a level in its draft of June 2026: at least as safe as careful and competent human drivers. This standard is in the Automated Vehicles Act of 2024. The consultation is over, the final text is expected in 2027.
The global rules of the UN vehicle forum of 24 June 2026 also ask for at least the level of a competent human driver (UN News).
The fourth row is a fair wish, but no machine and no person fulfils it.
Let the class vote for one row for Elif's taxi, and for a lorry with fuel.`,
  );
  H.rows(
    s,
    [
      ['The average', 'of everybody on the road, with the drunk and the tired', X.G],
      ['A careful person', 'awake, sober, with experience, in a good car', X.S],
      ['The best we can do', 'as few accidents as technology allows today', X.T],
      ['No accident at all', 'then a car may never leave the garage', X.A],
    ],
    0.6, 2.15, 12.13, 0.82, 0.13, 4.0, { f1: 22, f2: 20 },
  );
  wide(s, 'UK law and the global rules of June 2026 choose the second row: **a competent driver**.', 6.05, 0.6, 19);
  src(s, cites('ukavact2024', 'uksafety2026', 'unnews2026') + '. Seen on 27 December 2026.');

  s = D.slide(
    'Title only',
    'How rare is a bad accident?',
    null,
    `HOW RARE (4 min)
Predict: "How many kilometres do people drive for one death on the road?" Most guesses are far too low.
USA 2025, first estimate of the road safety office: 36,640 deaths, 1.10 for each 100 million miles. This is one death in 91 million miles or 146 million km. Own calculation for the last box: 146 million km / 15,000 km in a year = about 9,800 years.
Türkiye 2025, statistical office TÜİK (6 May 2026, read in the report of the Anadolu Agency): 6,035 deaths and 403,937 injured. We do not give a number per kilometre, because we could not open the table with the kilometres.
So driving is dangerous for a country and safe for one ride. Both are true.
For a car without a driver it means: a single car never shows whether it is safe. It would have to drive for thousands of years.`,
  );
  H.big(s, 0.6, 1.45, 5.965, '36,640', 'people died on the roads of the USA in 2025 (first estimate)', X.A, 1.45);
  H.big(s, 6.765, 1.45, 5.965, '6,035', 'people died on the roads of Türkiye in 2025', X.A, 1.45);
  D.card(s, 0.6, 3.1, 12.13, 2.2);
  D.txt(s, 'In the USA people drive **146 million km** for one death. One person with 15,000 km in a year needs **9,800 years** for this.', { x: 0.9, y: 3.15, w: 11.6, h: 0.6, fontSize: 18, valign: 'middle' });
  const yx = (y) => 12.2 - (y / 9800) * 11.2;
  D.line(s, yx(9800), 4.3, yx(0), 4.3, { w: 5, color: X.S });
  [[9800, 'start: 9,800 years ago', 'left', 1.0], [4500, 'pyramids of Giza', 'center', 0], [140, 'first cars', 'right', 0]].forEach(([y, t, al]) => {
    D.dot(s, yx(y) - 0.11, 4.19, 0.22, y === 9800 ? X.S : X.T);
    const w = 3.2, x = al === 'left' ? yx(y) - 0.1 : al === 'right' ? yx(y) - w + 0.35 : yx(y) - w / 2;
    D.txt(s, t, { x, y: 4.5, w, h: 0.4, fontSize: 17, align: al, valign: 'middle' });
  });
  wide(s, 'Too many people die on roads, **and** one ride is very safe. So a test drive without an accident says **almost nothing**.', 5.5, 0.95, 20);
  src(s, cites('kilcarr2026', 'aa2026traffic') + '. Years: own calculation.');

  s = D.slide(
    'Title only',
    'In 2016 the proof looked impossible',
    null,
    `IN 2016 (3 min)
Kalra and Paddock (RAND, 2016): to show with 95% confidence that a car causes fewer deaths than people, it must drive 275 million miles without a death. With 100 cars, day and night at 25 miles per hour, this is 12.5 years.
Ten years later one company reports more miles than this in ordinary service. This does NOT prove the point of 2016: the calculation asked for zero deaths and for the same software all the time.
RAND published an update in December 2026 with newer data and says that fewer miles are enough. It also counts something else: cars that are in a deadly crash, not dead people. With this rate (1.58 per 100 million miles) one needs 190 million miles without a deadly crash. The first figure of the update shows this number, and our own calculation gives the same. The two numbers, 275 and 190, do not count the same thing (E3.2 and E3.G7 have this and what it assumes).
Software changes every few weeks. Strictly every change starts the count again. In practice one argues that small changes, tested in simulation, do not make it worse. This is an argument, not a measurement.
More on the numbers: C9.G10.`,
  );
  three(
    s,
    [
      ['2016', 'RAND calculates: 275 million miles without **a death** would show it. With 100 test cars this takes **12.5 years**.', X.T],
      ['2026', 'One company reports **339 million miles** without a person at the wheel. No test cars, a service for passengers.', X.S],
      ['But', 'The software changed many times on the way. Which car do the miles belong to?', X.A],
    ],
    1.45,
    3.4,
  );
  wide(s, 'Miles alone do not answer the question. But now there are enough of them to **count accidents** and compare.', 5.15, 0.95, 20);
  src(s, cites('kalra2016', 'waymosafety2026') + ' (statement of the company). More in E3.2.');
  D.deeper(s, 'C9.G10', 'How many miles?');

  s = D.slide(
    'Title only',
    'What the public data say',
    null,
    `WHAT THE DATA SAY (5 min)
Source: safety page of Waymo, data through September 2026, seen on 27 December 2026. It is a statement of the company about itself. It publishes its method and the raw list of its accidents, and earlier versions of the comparison are in scientific journals (Kusano and others 2025, all authors work for the company).
339.1 million miles, only ordinary streets, no motorways, in several cities of the USA. Rates per million miles, car and people:
any reported injury 0.63 and 4.00 (84% fewer). Airbag opens 0.29 and 1.77 (83%, from exact numbers of the company; the rounded rates give 84%). Serious injury or worse 0.01 and 0.23 (95%).
The number for people contains an estimate: 32% of the accidents with injuries are never reported to the police.
DEATHS are not listed as a separate comparison. There are too few miles for that. Say this clearly.
Other companies do not publish enough for such a table (December 2026). So the numbers are about ONE system, not about "self-driving cars".`,
  );
  D.table(
    s,
    [
      ['Accidents in one million miles', 'Cars of Waymo', 'People, same cities', 'Difference'],
      ['with any reported injury', '0.63', '4.00', '84% fewer'],
      ['with an open airbag', '0.29', '1.77', '83% fewer'],
      ['with a serious injury or worse', '0.01', '0.23', '95% fewer'],
      ['deaths alone', 'too few miles', '', 'open question'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.9, 2.4, 2.7, 2.13], fs: 20, rowH: 0.74 },
  );
  wide(s, 'Clearly fewer accidents, for **this** system, in **these** cities, on ordinary streets. Not for all cars that call themselves “self-driving”.', 5.4, 1.0, 20);
  src(s, cites('waymosafety2026') + ': statement of the company, data through September 2026, seen on 27 December 2026. Motorways are not included.');

  // FIGURE C9_topic6_width.png | C9/C9_animations_2.py width
  s = D.slide(
    'Text left',
    'A number has a width',
    [
      'An older count of the same company, published in a journal: 56.7 million miles.',
      'Serious injuries: 85% fewer. But there were only **2** such accidents. People would have had about 13.',
      'Two could have been one or five by chance. So the full answer is a range: **39% to 99%** fewer.',
      'Many small events give a narrow range, few big ones a wide one.',
    ],
    `A NUMBER HAS A WIDTH (4 min)
Kusano and others 2025, Table 4, all places together, 95% ranges: any injury 79% fewer (71 to 85), airbag 81% (69 to 90), serious injury 85% (39 to 99). 2 events were seen, about 13.3 expected.
Own check with the simplest formula (exact Poisson, C9.G10): 2 events are compatible with a true mean between 0.24 and 7.22. Divided by 13.3: 46% to 98% fewer. The published range is a little wider, because the number for people is uncertain, too.
How likely are 2 or fewer by luck? If the car were as risky as people (13.3 expected): 0.02%. If it were half as risky: 4%. If a quarter: 35%.
So "much better than people" is well supported, "how much better" is not.
Always ask for the range. A percentage without its range is only half of the information.`,
  );
  await H.fig(s, A + 'C9_topic6_width.png', 'Three ranges: any injury 79 percent fewer, 71 to 85; airbag 81 percent, 69 to 90; serious injury 85 percent, 39 to 99', {
    key: 'The worse the accident, the rarer, and **the wider the range**.',
    src: cites('kusano2025') + '. All authors work for the company.',
  });
  D.deeper(s, 'C9.G10', 'How many miles?');

  s = D.slide(
    'Title only',
    'Four questions for every comparison',
    null,
    `FOUR QUESTIONS (4 min)
Take the table two slides ago and go through the four questions.
1 Same roads? The company compares with people in the same cities and on ordinary streets, no motorways. Good. Weather and time of the day are only partly equal.
2 Same accidents? The companies have to report also many small contacts, people report far from everything. So one compares only accidents that are counted alike, for example with an open airbag, and corrects for the missing ones.
3 Same cars? A new taxi with good brakes against all cars, also 20 years old ones. A part of the difference is the car, not the driver. The insurer Swiss Re therefore also compared with new cars only.
4 How wide? See the last slide.
Who counted and who paid comes on the next slide.
These questions are good for every statistic, also for "our robot vacuum cleaner removes 99%".`,
  );
  H.rows(
    s,
    [
      ['1 The same roads?', 'Motorway or town, sun or snow, day or night: people have more accidents in towns.', X.S],
      ['2 The same accidents?', 'Companies must report also many small contacts. People report few of them.', X.T],
      ['3 The same cars?', 'A new taxi against all cars, also the old ones with weak brakes?', X.A],
      ['4 How wide is the range?', 'Two events or two thousand?', AMBER],
    ],
    0.6, 1.4, 12.13, 0.95, 0.15, 4.2, { f1: 21, f2: 19 },
  );
  wide(s, 'A fair comparison changes **one thing only**: who drives.', 5.85, 0.75, 21);
  D.deeper(s, 'C9.G11', 'Four studies compared');

  s = D.slide(
    'Title only',
    'Who counted, and who paid?',
    null,
    `WHO COUNTED (3 min)
All read by us on 27 December 2026.
Company: see before. IIHS (July 2026): an institute that is paid by car insurers. It read the reports of 2021 to 2024 of all companies one by one, 736 of them. About 160 were bad enough for the police, 89 of these with cars of Waymo, 64 of them without a driver. Accidents that people would tell the police are 68% lower for the driverless cars of Waymo than for people in the same areas; injury accidents 81% lower. In one city (Austin) the number was slightly higher, with very few cases.
Swiss Re (December 2026): counts claims for damages, not accidents. 45 claims for things and 12 for injuries in 220.7 million miles; 94 and 95% fewer than insured people in the same areas. The authors work for the insurer. It has a research cooperation with the company, and it sells insurance. It is a report, not a paper with reviewers.
RAND (December 2026) has no accident data of its own; it calculates how many miles are needed. Paid by its own funds.
Three groups with different interests see the same direction. This is worth more than one large number. All three look at one company, because only this one publishes its miles.`,
  );
  D.table(
    s,
    [
      ['Who', 'Interest', 'What they counted', 'Result'],
      ['Waymo, 2026', 'sells the rides', 'own accidents, 339 million miles', '84% fewer with injury'],
      ['IIHS, 2026', 'paid by insurers', 'accidents bad enough for the police, 2021 to 2024', '68% fewer; with injury 81%'],
      ['Swiss Re, 2026', 'insurer; works with Waymo on research', 'claims for damages, 221 million miles', '94% fewer claims for things, 95% for injuries'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 3.0, 3.8, 3.13], fs: 18, rowH: 0.95 },
  );
  wide(s, 'Different people, different ways to count, **the same direction**. All three look at the same company: it publishes its miles.', 5.45, 0.95, 19);
  src(s, cites('waymosafety2026', 'teoh2026', 'swissre2026') + '. Seen on 27 December 2026.');

  // FIGURE C9_topic6_rides.gif | C9/C9_animations_2.py rides_grid
  s = D.slide(
    'Text left',
    'Twenty good rides prove little',
    [
      'Back to our crossing. A rule asks for 62.55 m to the next car: 4.5 s at 50 km/h. One driver in 100 is much too fast (85 to 100 km/h).',
      'In 20 test rides: no contact. In 4,000 rides: **15**.',
      'If you stop after 20 rides, you call this rule safe.',
      'A simulator can also play the rare moment on purpose, again and again. But it only knows what people have put into it.',
    ],
    `TWENTY GOOD RIDES (3 min)
This slide shows the result of experiment 6 of the exercise. If the students have not done it yet, ask before you turn to this page: "One driver in 100 is much too fast. How many test rides do we need to see the problem?"
Own simulation. The rule is exactly 4.5 s × 13.9 m/s = 62.55 m. With 63 m the counts are a little different, because single rides change. First contact at ride 26. In rides 1 to 20 one fast driver is on the road (ride 16), but only after our taxi has left. In 10,000 rides 38 contacts, between 1 and 9 in each block of 1,000. The same rule in seconds (4.5 s): 0 in 10,000.
A fast driver wishes to drive 85 to 100 km/h, and is slower behind another car. The road in front of this driver is free for 8 seconds more than usual. So the setting changes the speed and also the spaces between the cars.
"1 driver in 100" is not "1 contact in 100 rides". A ride meets many drivers, and most fast ones do no harm: in 2% of the 10,000 rides at least one fast car came into view while the taxi waited, and only 38 rides ended in a contact.
If something happens in 15 of 4,000 rides, 20 rides miss it with a probability of 93%.
With fast drivers made more frequent (1 in 20) and a weight for each ride, the same answer comes with a quarter of the rides: C9.G12.
E3.2 has tests with scenarios and the search for the worst case.
The simulator is the weak point: our drivers never look at a phone for ten seconds, never drive on the wrong side. What is not in the model is not in the result.
So three things belong together: simulation for rare cases, a closed test track for the car itself, and the road for what was not expected.`,
  );
  await H.fig(s, G + 'C9_topic6_rides.gif', 'Animation: 20 green squares without a contact grow to 4,000 squares with 15 red ones', {
    key: 'Rare dangers need **many tests, or clever ones**.',
    src: 'Own simulation: the exercise, experiment 6.',
  });
  D.deeper(s, 'C9.G12', 'Rare cases with weights');

  s = D.slide(
    'Title only',
    'The test does not end with the start',
    null,
    `AFTER THE START (2 min)
C6.4 has two recalls of November 2026 as examples. A recall for software often needs no garage: the new version comes by radio.
A recall is not a proof that something is bad. It shows that somebody looks, finds, reports and repairs. No recalls and no reports would be more worrying.
Rules since 2026: the global rules of the UN forum ask for a safety management in the company, reports and monitoring after the start (June 2026). California asks for reports about hard braking and standing cars.
Danger of the loop: a new version can bring a new mistake. So all old tests run again before each new version.
One strong point of machines: a person learns from the own accident. A fleet learns from the accident of one car, over night.`,
  );
  three(
    s,
    [
      ['Look', 'Every hard braking, every strange stop, every complaint is stored and read.', X.S],
      ['Repair', 'A new version. All old tests run again, and the new case becomes a test.', X.T],
      ['Tell', 'Report to the authority, call back the cars, publish the numbers.', X.A],
    ],
    1.45,
    2.9,
  );
  wide(s, 'One car makes the mistake, **the whole fleet learns**. This is the strongest point of machines, if somebody looks.', 4.65, 0.95, 20);
  src(s, cites('unnews2026', 'cadmv2026') + '. Two recalls as examples: C6.4.');

  s = D.slide(
    'Title only',
    'Better on average. Is this enough?',
    null,
    `ON AVERAGE (1 min, or a discussion of 10 minutes)
No answer from the lecture here. Collect arguments.
1: fewer accidents in total, but for whom? If car passengers win and cyclists lose, the average hides it. The published tables therefore also list pedestrians and cyclists separately.
2: a machine makes other mistakes than people: mistakes that a person would never make. People forgive a tired driver more easily than a program that does not see a clear thing.
3: waiting also costs lives. If the car is already better, each year of delay has victims, too.
E3.3 (Is it right to do it?) goes on from here: who answers, and what happens to the worst group.`,
  );
  H.rows(
    s,
    [
      ['Who wins?', 'Fewer accidents in total. Also fewer for people on foot and on bicycles?', X.S],
      ['Which mistakes?', 'Old mistakes go away, new ones come: some that no person would make.', X.A],
      ['What does waiting cost?', 'If the car is better already, each year without it has victims, too.', X.T],
    ],
    0.6, 1.5, 12.13, 1.05, 0.18, 4.1, { f1: 23, f2: 20 },
  );
  D.card(s, 0.6, 5.3, 12.13, 1.05, { fill: X.DK });
  D.txt(s, 'Would you let a child ride alone in such a taxi? What would you want to know before?', { x: 1.0, y: 5.3, w: 11.3, h: 1.05, fontSize: 23, bold: true, color: 'FFFFFF', valign: 'middle', align: 'center' });

  s = D.slide(
    'Text top',
    '“Good enough” is an argument with evidence',
    ['There is no single number that says yes. Companies and authorities put several kinds of evidence together. The result is called a **safety case**.'],
    `AN ARGUMENT (2 min)
E3.G6 shows how such an argument is written down as a tree. Here: four kinds of evidence.
Each kind has a weak point, and another one covers it.
The world forum for vehicle rules of the United Nations adopted rules for automated driving on 24 June 2026: the company has to show a safety management, tests in simulation, on a track and on the road, and reports after the start (UN News). The page of the UN body itself could not be opened by our program.
The European Union has had a regulation for small series since 2022, up to 1,500 cars of one type in a year. In March 2026 it was changed: for cars that only park by themselves this limit fell away.
Now go back to the board: which of the answers from the start of C9.6 are covered?`,
  );
  D.table(
    s,
    [
      ['Evidence', 'Shows', 'Does not show'],
      ['Design: rules, two of the important things', 'that known faults are covered', 'what was not thought of'],
      ['Simulation and test track', 'rare cases, on purpose', 'what is not in the model'],
      ['Miles on the road', 'real life', 'very rare accidents'],
      ['Reports after the start', 'surprises, changes', 'anything before it happens'],
    ],
    { x: 0.6, y: 2.3, w: 12.13, colW: [5.0, 3.7, 3.43], fs: 19, rowH: 0.62 },
  );
  wide(s, 'Each kind is weak alone. **Together they can support a decision**, and people make this decision.', 5.6, 0.85, 20);
  src(s, cites('unnews2026', 'eu2026-481') + '. How to write such an argument: E3.G6.');
  D.deeper(s, 'C9.G12', 'Standards and risk');

  // ═════════════════════════════ EXERCISE AND WRAP-UP
  D.section('Exercise and wrap-up', 'Exercise');
  // FIGURE C9_exercise_webots.gif | C9/C9_webots_gif.py show
  s = D.slide(
    'Text left',
    'This week in simulation: take the gap',
    [
      'The taxi waits at the main road. **Your rule** decides when it goes. You see three rides, then the program calculates 500 with the same rule.',
      '**Guess first,** because the first run starts by itself. The taxi goes when the next car is at least 4 seconds away. In how many of the 500 rides is there a contact? In how many must the driver behind brake hard?',
      'Then open **take_the_gap.wbt**. The control panel opens in your browser.',
    ],
    `THE EXERCISE (3 min)
Folder webots_exercises/C9_take_the_gap. Not collected, not graded. About one hour.
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1. So collect the two guesses first, and do not tell the result. Hard braking means more than 4 m/s². The program also counts how long the taxi waits.
All cars are moved by formulas. The braking is limited to 7 m/s². 50 km/h and 3 m/s² to the side are wishes of the taxi and no limits: with a late reaction it goes a little over them, and the console prints how much. Tyres are not calculated. No people, no bicycles. Say this: the numbers are not numbers of a real road.
The three rides that you see are the first three of the 500.
Ride number 7 always has the same traffic. So two rules can be compared ride by ride.
Predict first: the panel asks for a guess before each run.`,
  );
  await H.fig(s, G + 'C9_exercise_webots.gif', 'Recording: the taxi in the simulated town waits at the main road and joins the traffic', {
    key: 'Rule number one of the exercise: **write down your guess first**.',
  });

  s = D.slide(
    'Text left',
    'The smallest gap decides',
    [
      '**cars** is the list of the cars from the left that the taxi sees: distance in metres, speed in m/s.',
      '**smallest_gap** says in how many seconds the first of them is here.',
      '**UNSEEN** adds a car that nobody sees, exactly where the view ends.',
      '**go** says yes or no, twenty times per second. After the first yes the taxi goes.',
    ],
    `THE CODE (2 min)
These are the two functions of controllers/taxi/taxi.py, shortened: the lines for your own rule (experiment 7) are missing.
Go through them with one example: cars = [(60, 14), (110, 14)], GAP = 4.0. 60 / 14 = 4.3 s, 110 / 14 = 7.9 s. The smallest gap is 4.3 s: yes. With GAP = 6.0: no.
99 stands for "no car in sight". max(speed, 0.1) avoids a division by zero when a car stands.
What happens if the list is empty? It depends on the switch. UNSEEN = False: the answer is 99 s, so the taxi goes. This is the trap of experiment 3: an empty list means "I see no car". UNSEEN = True: the imagined car counts. With a view of 50 m it is here in 50 / 13.9 = 3.6 s, so a rule of 6 s says no.
RULE = "distance" divides by 13.9 m/s instead of the real speed. 4 s are then 55.6 m, also for a fast car.
Everything else can be moved in the panel: gap, view, reaction, the other drivers, surprises, and the number of the first ride.`,
  );
  D.code(
    s,
    `def smallest_gap(cars):
    if UNSEEN:
        cars = cars + [(VIEW, LIMIT)]
    gaps = [99]
    for distance, speed in cars:
        if RULE == "distance":
            gaps.append(distance / LIMIT)
        else:
            gaps.append(distance / max(speed, 0.1))
    return min(gaps)

def go(cars, waited):
    return smallest_gap(cars) >= GAP`,
    5.7, 1.35, 7.03, 4.25, 15,
  );
  key(s, 'What does **go** answer if the list is **empty**?', 5.75, 0.8);

  // FIGURE C9_exercise_panel_predict.png | C9/C9_panel_pictures.py
  s = D.slide(
    'Text left',
    'Seven experiments, and a guess before each one',
    [
      '**1 and 2:** gaps of 3 to 8 seconds. What changes for the driver behind, and for our waiting time?',
      '**3:** the car sees only 50 m. Does the careful rule still protect us?',
      '**4:** the others are alert, or distracted.',
      '**5:** the car ahead brakes hard. How close may we follow?',
      '**6:** one driver in 100 is much too fast.',
      '**7:** your own rule. No contact, hard braking in fewer than 1% of the rides, and less waiting than with 6 seconds.',
    ],
    `THE EXPERIMENTS (2 min)
The picture shows experiment 2 in the control panel. All experiments are buttons. In experiment 7 the students first write their rule in taxi.py.
The panel keeps guess and result side by side in a table, and saves both as a file.
Experiments 6 and 7 show no rides in Webots, they only count.
Experiment 7: a rule passes if it has no contact, no taxi that gave up, hard braking below 1% and less waiting than the 6-second rule in the same rides, with normal and with fast drivers. Then once more with new rides (number of the first ride: 5001). A rule that fits only the rides with which it was made is not a good rule.
Do 1, 2, 3 and 6 if there is little time.
Typical mistakes: to judge a rule by the three visible rides, and to run the same rides again and to call this a second test. The same ride number always gives the same traffic.`,
  );
  await D.fit(s, A + 'C9_exercise_panel_predict.png', 5.7, 1.3, 7.03, 5.35, 'The control panel of the exercise: experiment 2, Bold or careful, with a question, three possible answers and four buttons for gaps of 3, 5, 6 and 8 seconds');

  s = D.slide(
    'Title only',
    'After the exercise: what we measured',
    null,
    `RESULTS (3 min)
Show this only after the exercise. 10,000 rides for each line, the same program.
Row 1 and 2: C9.4. Row 3: the view must be as long as the rule: 6 s × 13.9 m/s = 83.4 m. Row 4: the same rule, other people. With 4 s the result depends on how quickly the other driver reacts: 519 contacts in 10,000 rides if they need 2.5 s. With 6 s we counted none, but hard braking in 4.7% of the rides instead of 0.2%. So a large gap makes us depend less on the others. It does not make us independent of them.
Row 5: C9.6. The rule is 4.5 s × 13.9 m/s = 62.55 m.
Your numbers with 500 rides differ a little: for example 42% instead of 40%. This is chance, not a mistake.`,
  );
  D.table(
    s,
    [
      ['10,000 rides', 'Contacts', 'Hard braking behind us', 'Waiting'],
      ['gap 4 s', '0', '40%', '4.0 s'],
      ['gap 6 s', '0', '0.2%', '10.7 s'],
      ['gap 6 s, sees only 50 m', '103', '44%', '3.7 s'],
      ['gap 4 s, the others are distracted', '519', '47%', '4.0 s'],
      ['gap 6 s, the others are distracted', '0', '4.7%', '10.7 s'],
      ['62.55 m, one fast driver in 100', '38', '26%', '6.0 s'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.4, 1.9, 2.9, 1.93], fs: 19, rowH: 0.58 },
  );
  wide(s, 'With a small gap our safety depends on **the attention of others**. A large gap makes us depend on it less, not never.', 5.65, 0.85, 20);

  s = D.slide(
    'Title only',
    'Take home: six sentences',
    null,
    `TAKE HOME (2 min)
Read them aloud, or let six students read one each.
Then go back to the two questions of the start: why is a road so much harder than a hall, and when is a car good enough?`,
  );
  H.takeaway(
    s,
    [
      ['C9.1', 'Twice the speed, four times the braking way. And the others have plans of their own.', X.INK],
      ['C9.2', 'Do not ask how clever a car is. Ask who has to watch, where, and who takes over.', X.T],
      ['C9.3', 'The map says what should be there, the sensors what is there, and the forecast is a list with chances.', X.S],
      ['C9.4', 'Measure in seconds. “I see no car” is not “there is no car”. Too careful has a price, too.', X.A],
      ['C9.5', 'Good on a recording is not good on the road. Networks propose, a simple rule has the last word.', X.T],
      ['C9.6', 'Good enough is an argument: compared with whom, on which roads, how wide is the range, who counted?', AMBER],
    ],
    0.82,
    0.93,
  );

  H.quiz(
    [
      {
        name: 'braking, gaps, sight',
        ask: [
          'A car drives 60 km/h (16.67 m/s), reacts after 0.5 s and brakes with 7 m/s². After how many metres does it stand?',
          'A car is 70 m away and drives 90 km/h (25 m/s). Your rule asks for 4 seconds. Do you go?',
          'Your rule asks for 5 seconds, the others drive 50 km/h (13.9 m/s). How far must your car see?',
          'Your car reacts after 1 s. The car ahead brakes as hard as you can. Is 0.8 s of distance enough?',
          'Of 100 cars 30 turn. 9 of 10 of those who turn use the lamp, 1 of 10 of the others have it on. A car blinks. How likely does it turn?',
        ],
      },
      {
        name: 'who drives, and is it good enough?',
        ask: [
          'A car keeps its lane and distance for an hour. You must watch all the time. Who is driving?',
          'A network copies a driver nearly perfectly on a recording. Why can it still be a bad driver?',
          'A checker brakes when the car is too close. Why does it not make a bad driver good?',
          'A test car drives 1,000,000 km without a death. People: one death in 146 million km. What does it show?',
          'A company says: 80% fewer accidents than people. Name three things that you ask.',
        ],
      },
    ],
    [
      '16.67 × 0.5 + 16.67² / 14 = 8.33 + 19.84 = 28.2 m',
      '70 / 25 = 2.8 s. This is less than 4 s: wait.',
      '5 × 13.9 = 69.5 m, so at least 70 m',
      'No. Equal brakes cancel out, but it starts 1 s later and has only 0.8 s.',
      '27 of those who turn blink, and 7 of the others: 27 / 34 = 79%',
      'You. The car helps (level 2).',
      'It may copy only its last move. On the road its own mistakes come back to it.',
      'It only stops. It cannot plan, start again or drive smoothly.',
      'Almost nothing: 99% of such tests with people would also end without a death.',
      'Same roads and same kinds of accidents? How wide is the range? Who counted, who paid? (Also: same kind of cars?)',
    ],
    `ANSWERS (4 min)
1: 8.33 + 19.84 = 28.2 m.
2: in metres 70 m sounds like a lot. The speed decides.
3: 69.5 m, and a view that is needed is rounded up. If it sees less, it must not say "free".
4: see "How far behind the bus?".
5: 30 × 0.9 = 27, 70 × 0.1 = 7, 27 / 34 = 0.794.
9: at the rate of people (one death in 146 million km) the chance of no death in 1 million km is e^(−1/146) = 99.3%.
10: C9.6, four questions, and the slide after it.`,
  );

  D.terms(
    [
      ['levels of automation', 'Six levels (0 to 5) that say who drives, who watches and who takes over. After the standard SAE J3016.', 'C9.2'],
      ['domain', 'Places and conditions for which a function was made: roads, speed, weather, time. In full: operational design domain, ODD.', 'C9.2'],
      ['take-over', 'The car asks, and a person begins to drive. In a study with 26 people it took between 2 and 26 seconds.', 'C9.2'],
      ['safe stop', 'The car ends the ride by itself at the best place that it can still reach. In laws: minimal risk condition.', 'C9.2'],
      ['long tail', 'Very many kinds of strange events. Each one is rare, together they are frequent.', 'C9.1'],
      ['prediction', 'A list of possible futures of another road user, each with a chance.', 'C9.3'],
      ['gap', 'Time until the next car arrives, in seconds. Distance divided by speed.', 'C9.4'],
      ['following time', 'Time between the car ahead and us at the same place. With equal speeds and equal brakes it must be longer than our reaction.', 'C9.4'],
      ['hard braking', 'More than about 4 m/s². Everyday braking is 1 to 3 m/s².', 'C9.4'],
      ['open and closed loop test', 'Open: compare with a recording. Closed: the car drives, and its own mistakes come back to it.', 'C9.5'],
      ['benchmark', 'The number of accidents of people with which a car is compared, for the same roads and the same kind of accident.', 'C9.6'],
      ['safety case', 'A written argument with evidence that a machine is safe enough for its job and its domain.', 'C9.6'],
    ],
    `WORDS (for reading)
The full glossary of the course is in the appendix of the book.
"Closed loop" also means the control loop with feedback in A2 and A6. It is the same idea: the result comes back.`,
  );

  D.sources(
    [
      { head: 'Road, people, levels (C9.1, C9.2)', ids: ['wong2008', 'markkula2016', 'eriksson2017', 'bainbridge1983', 'parasuraman2010', 'saej3016-2026', 'saej3016-2021', 'waymoremote2026'] },
      { head: 'Rules and laws (seen on 27 December 2026)', ids: ['ktyonetmelik', 'highwaycode2026', 'unr157', 'eu2022-1426', 'eu2026-481', 'ukavact2024', 'uksafety2026', 'cadmv2026', 'unnews2026', 'tamotonom2024'] },
      { head: 'Seeing, guessing, driving (C9.3, C9.4)', ids: ['patole2017', 'reid2019', 'ettinger2021', 'sadigh2016', 'treiber2000', 'kesting2007', 'werling2010'] },
      { head: 'Learning to drive (C9.5)', ids: ['pomerleau1988', 'bojarski2016', 'codevilla2019', 'dauner2023', 'li2024ego', 'chen2024e2e', 'hu2023uniad'] },
      { head: 'How often people have accidents', ids: ['kilcarr2026', 'aa2026traffic', 'scanlon2024'] },
      { head: 'Accidents of cars without a driver, and how to count them (C9.6)', ids: ['waymosafety2026', 'kusano2025', 'teoh2026', 'swissre2026', 'kalra2016', 'morgan2026', 'nhtsa26e086', 'nhtsa26e087', 'nhtsa23e086'] },
      { head: 'Go deeper', ids: ['rajamani2012', 'seiler2004', 'ploeg2014', 'shalev2017', 'ieee2846', 'feng2023', 'corso2021', 'iso26262', 'iso21448'] },
      { head: 'To read next', ids: [['paden2016', 'Survey: planning and control of cars in towns']] },
      { head: 'Pictures and tools', lines: ['All pictures, animations and charts were made for this course. The programs are in the folder source/C9. Exercise world: Webots R2027a'] },
    ],
    `SOURCES
Laws, reports and web pages were opened by us on 27 December 2026, except the full text of SAE J3016-2026 (see C9.2), the pages of ISO, and the full text of Eriksson and Stanton (2017, see C9.2).
Papers from which we take numbers were opened, some only as an abstract or a free copy. The other papers and books were checked as entries of Crossref, arXiv or a library.
Interests: Waymo sells the rides, and all authors of Kusano 2025 and Scanlon 2024 work there. IIHS is paid by insurers. Swiss Re is an insurer with a research cooperation with Waymo. RAND paid for its study of 2026 itself.
Own results: exercise C9_take_the_gap, C9_rides.py, C9_learner.py, C9_rare.py, C9_numbers.py.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.section('Go deeper', 'Go deeper');
  D.deepOpener(
    [
      ['C9.G1', 'A car with tyres that slip', 'Bicycle model with slip, why a fast car needs more steering'],
      ['C9.G2', 'Keeping the lane', 'Two errors, the bend known in advance, and what a delay does'],
      ['C9.G3', 'Following as an equation', 'Intelligent driver model, and waves in a column of cars'],
      ['C9.G4', 'Along and across the road', 'Road coordinates, smooth lane changes, choosing one of many'],
      ['C9.G5', 'How large must the gap be?', 'The rule of the EU, waiting in random traffic, a price for politeness'],
      ['C9.G6', 'Several futures with numbers', 'How forecasts are scored, and when a percentage is right'],
      ['C9.G7', 'A distance for the worst case', 'The responsibility rule, compared with traffic rules'],
      ['C9.G8', 'Why 10 centimetres?', 'How the room in the lane is shared'],
      ['C9.G9', 'Two kinds of tests', 'Open loop and closed loop, scores of four planners'],
      ['C9.G10', 'How many miles prove what?', 'Poisson, two events, a table for planning'],
      ['C9.G11', 'Four studies side by side', 'What each one counted, and typical traps'],
      ['C9.G12', 'From rare cases to a risk', 'Tests with weights, and which standard asks for what'],
      ['C9.G13', 'The law in short', 'UN, EU, United Kingdom, USA, Türkiye, December 2026'],
      ['C9.G14', 'When it cannot go on', 'Choosing a stop, two of the important things, after a contact'],
    ],
    `GO DEEPER
Fourteen items for readers who want equations, statistics and law. They need derivatives and a little probability (A0). G8, G11, G13 and G14 need no mathematics.
All numbers come from C9/C9_numbers.py, C9/C9_rides.py, C9/C9_rare.py and C9/C9_learner.py, or from the sources named on the slide.
In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.`,
  );

  // ──────────────── G1
  // FIGURE C9_G1_slip.png | C9/C9_animations_3.py
  s = D.deep(
    'C9.G1',
    'Text left',
    'A tyre needs a small slip to push',
    [
      'Here you get the car model for speeds above about 30 km/h.',
      'B1.1 lets each wheel roll exactly where it points. A real tyre pushes to the side only if it moves **a little beside** its own direction. This angle is the slip α.',
      'For small angles the side force grows in proportion: F = C α.',
      'v is the speed, ω the turning rate. v with a small y is the speed to the side.',
    ],
    `SLIP
One wheel for each axle (bicycle model). a = 1.2 m and b = 1.5 m are the distances of the axles from the centre of mass, L = 2.7 m.
Our example car: m = 1,600 kg, yaw inertia 2,600 kg m², cornering stiffness per axle C_f = 90,000 and C_r = 100,000 N/rad (own example values).
The two lines below the picture are the slip of the front and the rear axle; then the law of the tyre.
F = C α holds up to about 3 to 5 degrees. Then the force reaches a maximum (grip times weight) and falls again. That is the area of the emergency systems.
Text books: Rajamani (2012), chapter 2; Pacejka (2012) for the tyre. B1.G6 introduces the slip angle.`,
  );
  await H.fig(s, A + 'C9_G1_slip.png', 'Bicycle model from above: the front wheel is steered; both wheels move a little beside their own direction, and side forces act at both wheels', { keyH: 0, capH: 0 });
  H.formula(s, E + 'slip', '', 5.7, 5.6, 7.03, 0.95, { fs: 18 });

  s = D.deep(
    'C9.G1',
    'Text left',
    'Faster means: steer more for the same bend',
    [
      'Forces and turning moments of both axles give two equations of motion.',
      'In a steady bend with radius R they give one short rule. The first part is geometry, as in B1.1. The second one grows with v².',
      'Our car needs 1.6° for a bend of 100 m at 20 km/h, and **2.5°** at 90 km/h.',
      'K > 0: the car **understeers**. Most cars are built like this, because the opposite can become unstable.',
    ],
    `UNDERSTEER
K = (m / L) (b / C_f − a / C_r) = 0.0028 rad per m/s², or 1.55 degrees per g.
Steering for R = 100 m: 1.60 degrees at 20 km/h, 1.85 at 50, 2.54 at 90 km/h. (At 90 km/h the side acceleration is 6.3 m/s². This is near the limit on a dry road and above it on a wet one. The straight law of the tyre is already too optimistic there.)
Characteristic speed: sqrt(L / K) = 112 km/h. There the car turns half as much as the geometry says.
K < 0 (oversteer): above a critical speed the straight ride is unstable without steering all the time.
K changes with load, tyres and rain. So a controller must not depend on an exact K.`,
  );
  H.formula(s, E + 'slipdyn', '', 5.7, 1.35, 7.03, 0.95, { fs: 19 });
  H.formula(s, E + 'under', '', 5.7, 2.45, 7.03, 1.1, { fs: 21 });
  D.table(
    s,
    [
      ['Bend with R = 100 m', 'Steering angle', 'To the side'],
      ['20 km/h', '1.60°', '0.3 m/s²'],
      ['50 km/h', '1.85°', '1.9 m/s²'],
      ['90 km/h', '2.54°', '6.3 m/s²'],
    ],
    { x: 5.7, y: 3.8, w: 7.03, colW: [3.1, 2.1, 1.83], fs: 18, rowH: 0.52 },
  );
  src(s, cites('rajamani2012') + '. Numbers: own calculation for an example car.', 5.7, 6.2, 7.03);

  s = D.deep(
    'C9.G1',
    'Text left',
    'Where the simple model ends',
    [
      'The steering jumps to 1°. How fast does the car turn?',
      'The simple model says: at once, and proportional to the speed. At 120 km/h this would be 12.3° per second.',
      'With slip it takes some tenths of a second, and the car turns **much less**.',
      'So the simple model is good for parking and for slow robots. Above about 50 km/h a planner should know the slip.',
    ],
    `STEP OF THE STEERING
Turning rate after a step of 1 degree at the wheels, from the two equations of motion.
Final value with slip compared with the geometric value: 97% at 20 km/h, 84% at 50, 61% at 90 and 47% at 120 km/h. Own calculation: 1 / (1 + K v² / L).
Geometric values: 3.1 degrees per second at 30 km/h, 9.3 at 90, 12.3 at 120.
At 90 and 120 km/h the final values are nearly equal (5.6 and 5.8): with understeer the turning rate has a maximum at the characteristic speed.
At 90 and 120 km/h the car first turns a little too much (6.1 and 6.9) and then settles. Electronic stability control brakes single wheels when the turning rate does not fit the steering angle.`,
  );
  chart(s, N.yaw['30'].map((_, i) => i * 0.05), [['30 km/h', N.yaw['30'], 't'], ['90 km/h', N.yaw['90'], 's'], ['120 km/h', N.yaw['120'], 'a']], {
    h: 4.3, title: 'Turning rate after 1° of steering (degrees per second)', lo: 0, hi: 8, unit: 2, x0: 0, x1: 3, xu: 1, xf: '0', fmt: '0', xt: 'Time (s)', alt: 'With slip the turning rate settles at 2.9 degrees per second at 30 km/h and at about 5.7 at 90 and 120 km/h, after a small overshoot',
  });
  key(s, 'Without slip: 3.1, 9.3 and 12.3 degrees per second.', 5.75, 0.75);
  src(s, 'Own calculation.', 5.7, 6.6, 7.03);

  // ──────────────── G2
  // FIGURE C9_G2_errors.png | C9/C9_animations_3.py
  s = D.deep(
    'C9.G2',
    'Text left',
    'Two errors describe the car in its lane',
    [
      'Here you get the equations behind a lane keeping function.',
      'The lane has a middle line with curvature κ = 1 / R. The car stands **e** beside it and points **θ** away from its direction.',
      'e grows when the car moves to the side or points outwards. θ grows when it turns faster than the lane.',
      'Goal: both errors small, without jerks.',
    ],
    `ERRORS OF THE LANE
e to the left of the middle line, θ the angle of the car against the lane, κ curvature of the lane (left bend positive).
Together with v_y and ω from C9.G1 this is a linear model with four numbers in the state. κ enters as a known disturbance.
A camera measures e and θ directly from the lines, and κ some metres ahead.
Pure pursuit and Stanley (B1.7) work with the same two errors, without the slip. For lane keeping at 100 km/h one uses this model, or a planner with a moving horizon (C7).
Text book: Rajamani (2012), chapter 2 and 3.`,
  );
  await H.fig(s, A + 'C9_G2_errors.png', 'A car in a bend: its distance e from the middle of the lane, the direction of the lane, and the direction of the car with the angle theta between them', { keyH: 0, capH: 0 });
  H.formula(s, E + 'lane', '', 5.7, 5.55, 7.03, 1.0, { fs: 22 });

  s = D.deep(
    'C9.G2',
    'Text left',
    'Know the bend in advance, and do not react late',
    [
      'The first two parts of the rule correct errors. The last one steers for the bend that camera or map show **before** there is an error.',
      'Bend of 400 m, 90 km/h: with correction alone the car drives **0.7 m** beside the middle. With the bend known: 0.15 m.',
      'With a delay of 0.3 s the largest error grows from 0.18 to 0.44 m.',
      'Stronger correction **and** delay: the car leaves the road (A6 explains why).',
    ],
    `LANE CONTROL
Bend with R = 400 m begins after 1 s, v = 90 km/h, side acceleration 1.6 m/s². Weights in C9/C9_numbers.py.
Largest / final error: correction only 0.79 / 0.70 m; with the bend known in advance 0.18 / 0.15 m; the same with 0.3 s of delay 0.44 / 0.15 m.
Correction of e four times and of θ one and a half times stronger, with 0.3 s of delay: the swings grow and the car leaves the lane (not in the picture).
The rest of 0.15 m comes from θ: in a steady bend the car does not point exactly along the lane, so a controller that wants θ = 0 stays a little beside the middle. A planner that asks for the right θ removes it.
0.7 m is all the room that there is in a lane (C9.G8).`,
  );
  H.formula(s, E + 'lanectl', '', 5.7, 1.35, 7.03, 0.9, { fs: 22 });
  chart(s, N.lane_curves.feedback.map((_, i) => i * 0.1), [['correction only', N.lane_curves.feedback, 'a'], ['bend known', N.lane_curves['with feedforward'], 's'], ['known, 0.3 s late', N.lane_curves['feedforward, 0.3 s late'], 't']], {
    y: 2.4, h: 4.0, title: 'Distance from the middle of the lane (m)', lo: -1, hi: 0.5, unit: 0.5, x0: 0, x1: 8, xu: 2, xf: '0', fmt: '0.0', xt: 'Time (s)', alt: 'Error in a bend: 0.7 metres with correction alone, 0.15 metres when the bend is known in advance, up to 0.44 metres with a delay of 0.3 seconds',
  });
  src(s, 'Own simulation.', 5.7, 6.5, 7.03);

  // ──────────────── G3
  s = D.deep(
    'C9.G3',
    'Text left',
    'The intelligent driver model',
    [
      'You get the rule of all cars in the exercise.',
      'On a free road it speeds up, less and less near the wished speed v₀. A car ahead pulls it back, more so if the gap s is small against s*.',
      's* has three parts: 2 m when standing, v T for the wished time, and one for the closing speed Δv.',
      'With T = 1.5 s and v₀ = 50 km/h it follows a car of 40 km/h at 24 m.',
    ],
    `INTELLIGENT DRIVER MODEL
Treiber, Hennecke and Helbing (2000). a₀ strongest wish to speed up, b₀ comfortable braking, s₀ gap when standing, T wished time to the car ahead, v₀ wished speed, Δv own speed minus speed of the car ahead.
Steady driving: set the acceleration to zero: s = (s₀ + v T) / sqrt(1 − (v/v₀)⁴). For 40 km/h: (2 + 16.7) / sqrt(1 − 0.41) = 24.3 m. s* itself is only 18.7 m here. The balance needs more, because at 40 km/h the car still wants to speed up. So in steady driving the real time to the car ahead is longer than T.
The max(0, …) in s* is needed when the car ahead is much faster: then Δv is negative. The program of the exercise also takes at least 0.1 m for s and at most 7 m/s² of braking.
"Intelligent" is the name that the authors gave. It has no learning in it.
It never crashes in its pure form with no delay, but it brakes as hard as needed, also harder than a real car can. The exercise limits the braking to 7 m/s² and adds reaction times. Then contacts are possible.
The same rule is the simple planner with which networks are compared in C9.G9.`,
  );
  H.formula(s, E + 'idm', '', 5.7, 1.35, 7.03, 1.15, { fs: 19 });
  H.rows(
    s,
    [
      ['v₀, T, s₀', 'the wishes: speed, time, gap when standing', X.T],
      ['s, v, Δv', 'what the sensors measure: gap, own speed, closing speed', X.S],
      ['a₀, b₀', 'usual strength of speeding up and braking', X.A],
    ],
    5.7, 2.75, 7.03, 0.86, 0.12, 1.7, { f1: 19, f2: 17 },
  );
  key(s, 'Three parts, no learning, five numbers that one can **read**.', 5.75, 0.75);
  src(s, cites('treiber2000'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C9.G3',
    'Text left',
    'Ten cars in a row: does a small disturbance grow?',
    [
      'The first car slows down for a moment by 14 km/h. How much do the others slow down?',
      'With a long wished time and cars that speed up quickly the wave **fades** soon.',
      'With 0.8 s and lazy cars the tenth car still loses 4 km/h.',
      'With cars that speed up even more lazily, the wave grows again after a dozen cars: a jam without a reason. Cars that talk to each other can follow more closely (E1).',
    ],
    `WAVES IN A COLUMN
Own simulation: ten cars with the model of the last slide at 90 km/h, wished speed 120 km/h. The first one slows down by 14.4 km/h and speeds up again.
Largest loss of speed, car 1, 2, 3 ... 10. T = 2.0 s, a₀ = 1.5: 14.4, 6.6, 4.2, 2.9 ... 1.2 km/h. T = 0.8 s, a₀ = 0.7: 14.4, 9.5, 7.6, 6.6 ... 4.3 km/h.
In both cases the wave gets smaller here. With a₀ = 0.3 m/s² and T = 0.8 s, in a row of 40 cars: 5.4 km/h at car 10, 5.3 at car 12, then it grows again: 5.6 at car 20, 7.3 at car 40. "String stable" means: it never grows, for any slow disturbance and any number of cars.
Seiler and others (2004): with only the distance to the car ahead and a constant distance in metres, this is impossible. A constant time, or messages from the first car, help. Ploeg and others (2014) tested it with real cars.
E1 treats columns and messages.`,
  );
  chart(s, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [['wished time 0.8 s, lazy', N.column_short.dip, 'a'], ['wished time 2.0 s, quick', N.column_long.dip, 's']], {
    h: 4.3, title: 'Largest loss of speed (km/h)', lo: 0, hi: 15, unit: 5, x0: 1, x1: 10, xu: 1, xf: '0', fmt: '0', xt: 'Car number in the row', alt: 'The loss of speed falls from 14.4 km/h at the first car to 4.3 at the tenth with 0.8 seconds, and to 1.2 with 2.0 seconds',
  });
  key(s, 'A good follower **swallows** a disturbance. A bad one hands it on.', 5.75, 0.75);
  src(s, 'Own simulation. ' + cites('seiler2004', 'ploeg2014'), 5.7, 6.6, 7.03);

  // ──────────────── G4
  // FIGURE C9_G4_road_coordinates.png | C9/C9_animations_3.py
  s = D.deep(
    'C9.G4',
    'Text left',
    'Lay the coordinates along the road',
    [
      'Here you get the way in which many planners write down a motion on a road.',
      'Two numbers: **s**, metres along the lane, and **d**, metres to the left of its middle.',
      'In a bend x and y both change. In s and d “keep the lane” is just d = 0, and a lane change is one smooth step of 3.5 m.',
      'One needs a smooth middle line, and must turn the result back into x and y.',
    ],
    `ROAD COORDINATES
Also called Frenet coordinates. Werling and others (2010) made this way of planning popular.
Speed and curvature change when we turn back to x and y: on the inner side of a bend (d > 0 in a left bend) the way is shorter by the factor 1 − κ d. With R = 20 m and d = 2 m this is 10%. During a lane change the speed is √((1 − κ d)² ṡ² + ḋ²). In a bend the push to the side also contains the part of the bend itself, about κ v², not only the second derivative of d.
Trouble: at 1 − κ d = 0, the centre of the bend, the coordinates break down. A point far from the road can have several pairs (s, d). Edges in the middle line give jumps in the acceleration. At crossings there are several middle lines, one for each way.
So planners use a smoothed middle line for each possible way.`,
  );
  await H.fig(s, A + 'C9_G4_road_coordinates.png', 'Left: a lane change in a bend in x and y, a complicated curve. Right: the same motion in metres along the lane and metres to the left, a simple step', {
    key: 'The road does the hard part of the geometry.',
    src: cites('werling2010'),
  });

  s = D.deep(
    'C9.G4',
    'Text left',
    'A smooth step, and a price for each one',
    [
      'A curve of degree 5 starts and ends without speed and acceleration to the side. D is the width, T the time.',
      'The largest side acceleration falls with **T²**. 3.5 m in 2 s: 5 m/s², unpleasant. In 4 s: 1.3.',
      'The planner writes down many pairs of d and T, and does the same along the road.',
      'It crosses out what touches or is too sharp. The cost adds jerk, time and distance from the wished line.',
    ],
    `POLYNOMIALS AND PRICE
Degree 5 because there are six conditions: place, speed and acceleration at start and end. For exactly these six conditions and a fixed time it has the smallest integral of jerk squared. B2 uses the same curves for arms.
Largest side acceleration = 10/√3 × D/T² = 5.77 × |D| / T². For 3.5 m: 5.05, 2.25, 1.26, 0.81, 0.56 m/s² for 2, 3, 4, 5, 6 s, on a straight road.
Animation in C9.4: ends at −0.8, 0, 0.8, 1.7, 2.6 and 3.5 m, times 1.5, 2.2, 3 and 4 s, 24 plans, constant 8 m/s, van 29 m ahead. 4 plans remain. Price with k₁ = 0.1, k₂ = 0.5, k₃ = 0.1 and d* = 0 (our own lane): the best one goes 2.6 m to the side in 4 s. Other weights give another winner.
If no plan remains: brake, and have a safe stop ready before (C9.G14).
Weak point: all plans have the same simple form. A swerve to the left and back to the right needs two steps, or a planner like in C7.`,
  );
  H.formula(s, E + 'quintic', '', 5.7, 1.35, 7.03, 0.95, { fs: 18 });
  bars(s, ['2 s', '3 s', '4 s', '5 s', '6 s'], [2, 3, 4, 5, 6].map((k) => N.quintic[k].a_side), 5.7, 2.45, 7.03, 2.85, { title: 'Largest side acceleration for 3.5 m (m/s²)', fmt: '0.0', colors: [X.A], hi: 6.5, xt: 'Time for the lane change', alt: 'Bars: 5.1, 2.3, 1.3, 0.8 and 0.6 metres per second squared for lane changes in 2 to 6 seconds' });
  H.formula(s, E + 'price', '', 5.7, 5.45, 7.03, 0.95, { fs: 20 });
  src(s, 'Own calculation. Method: ' + cites('werling2010'), 5.7, 6.5, 7.03);

  // ──────────────── G5
  s = D.deep(
    'C9.G5',
    'Text left',
    'What a European rule says about the gap',
    [
      'Here you get the reasons behind the 6 seconds of C9.4.',
      'When a car without a driver joins a road in the EU, the others **should not have to brake**. The **time to collision** must never fall below the line on the right.',
      'For our taxi this needs a gap of **7.2 s** at 50 km/h.',
      'In the exercise the others react. With 7 s no ride fell below the line.',
    ],
    `THE RULE OF THE EU
Regulation (EU) 2022/1426, Annex III, Part 1, point 1.3.2 (joining a road with priority). v_we speed of the car without a driver, v_other speed of the car with priority, β = 3 m/s² the strongest braking that it may be asked for, ϱ = 1.5 s its reaction time. In the document the names are v_e and v_a.
Time to collision (Article 2, point 32): how long until the two cars touch, if both keep their speeds and stay on their paths? When one drives straight behind the other, it is free distance / closing speed. While our taxi is still in the bend, both paths count, so we calculate it with the outlines of both cars.
Own calculation, from the moment when a part of our taxi is in the lane, the other car keeps its 50 km/h: the gap at "go" must be 98.7 m = 7.2 s (rounded up).
MEASURED: 10,000 rides each, in how many does the time to collision of the car behind us fall below the line at least once? 4 s: 49%. 5 s: 30%. 6 s: 7.1%. 7 s: none. 8 s: none. "None" is a count in our model and no proof. The drivers of the exercise begin to brake gently after 1.5 s, so there a little less is enough than in the calculation without any reaction.
Hard braking (more than 4 m/s²) is another measure. It has nearly ended at 6 s. Two measures, two limits: say which one you use.
Crossing without joining: at least v / 6 + 1.5 s = 3.8 s at 50 km/h, measured to the point where the ways meet.
These numbers are for the example of our exercise. For a real vehicle the text of the regulation counts.`,
  );
  H.formula(s, E + 'ttc', '', 5.7, 1.35, 7.03, 1.5, { fs: 18 });
  D.table(
    s,
    [
      ['Gap at 50 km/h', 'Where it comes from'],
      ['6 s', 'exercise: hard braking in 0.2%, below the line in 7% of the rides'],
      ['7 s', 'exercise: neither of the two in 10,000 rides'],
      ['7.2 s', 'line of the EU, if the other car does not react'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [1.9, 5.13], fs: 18, rowH: 0.62 },
  );
  src(s, cites('eu2022-1426') + '. Numbers: own calculation and simulation.', 5.7, 6.3, 7.03);

  s = D.deep(
    'C9.G5',
    'Text left',
    'How long do we wait for a gap?',
    [
      'If cars arrive at random, the average waiting time has a short formula. q is the number of cars per second, g the gap that we ask for.',
      'With 700 cars per hour and 6 s: 5.4 s.',
      'With 1,400 cars per hour: **18 s**. Twice the traffic, more than three times the waiting.',
      'In the exercise it is 10.7 s. Its cars enter the road at least 1.5 s apart. This alone makes **8.2 s** out of the 5.4.',
    ],
    `WAITING IN RANDOM TRAFFIC
W = (e^(q g) − 1) / q − g. It holds when the times between cars are exponential (Poisson traffic). Check with our own random numbers: 5.4 s for q = 700/3600 and g = 6 s.
200, 400, 700, 1,000, 1,400 cars per hour: 1.1, 2.5, 5.4, 9.5, 17.9 s.
Why is the exercise longer? One change after the other, own calculation: at least 1.5 s between two cars when they enter the road: 8.2 s (fewer very short gaps, but also fewer very long ones). The length of the cars: about 0.6 s more. The half second until our wheels turn. The rest comes from the driving itself: people have different speeds and close up behind each other.
The exponential function is the reason why careful rules fail at rush hour: the wait explodes, and people behind lose patience. Then a car needs another way: a traffic light, another route, or a polite driver who opens a gap (C9.3: my move changes theirs).`,
  );
  H.formula(s, E + 'wait', '', 5.7, 1.35, 7.03, 1.0, { fs: 24 });
  bars(s, ['200', '400', '700', '1,000', '1,400'], [200, 400, 700, 1000, 1400].map((k) => N.wait_random_flow[k]), 5.7, 2.55, 7.03, 3.4, { title: 'Average waiting time for a gap of 6 s (s)', fmt: '0.0', colors: [X.T], hi: 21, xt: 'Cars per hour', alt: 'Bars: 1.1, 2.5, 5.4, 9.5 and 17.9 seconds for 200 to 1,400 cars per hour' });
  src(s, 'Own calculation, cars arrive at random.', 5.7, 6.1, 7.03);

  s = D.deep(
    'C9.G5',
    'Text left',
    'A price for politeness',
    [
      'When is a lane change worth it? Compare accelerations: what do **we** win, what do the **others** lose?',
      'p says how much the others count. 0: selfish. 1: as much as we do.',
      'Example: we win 1.5 m/s², the new driver behind loses 0.8, the old one wins 0.3. With p = 0.5 the sum is 1.25. Our threshold is 0.2 m/s²: 1.25 > 0.2, **worth it**.',
      'The second test is a limit, here 3 m/s². The new driver behind has −1.0 afterwards: −1.0 > −3, **safe enough**. Both tests say yes: go.',
    ],
    `POLITENESS
Kesting, Treiber and Helbing (2007): MOBIL, minimizing overall braking induced by lane changes. Usual values: p well below 1, a threshold Δa_min of 0.1 to 0.2 m/s², and b_safe of a few m/s².
Example (invented), Δa_min = 0.2 m/s² and b_safe = 3 m/s²: 1.5 + 0.5 × (−0.8 + 0.3) = 1.25 m/s² > 0.2. With a threshold of 1.3 the answer would be no. The new driver behind had −0.2 before and has −1.0 after the change: a loss of 0.8, and −1.0 > −3 (our b_safe).
SECOND CASE: the same loss of 0.8, but from −2.7 to −3.5. The first test still says 1.25, worth it. The second one says no. We stay. The loss alone does not tell whether it is safe.
With p = 3 the same change would not be made: 1.5 − 1.5 = 0.
All accelerations come from a following model, for example C9.G3, calculated before and after the change.
A price for comfort and a limit for safety are two different things. Never let a large profit buy a dangerous step. C6.4 has the same principle for the price list.`,
  );
  H.formula(s, E + 'mobil', '', 5.7, 1.35, 7.03, 1.3, { fs: 18 });
  H.rows(
    s,
    [
      ['p = 0', 'win 1.5: worth it', X.A],
      ['p = 0.5', 'win 1.25: worth it', X.T],
      ['p = 3', 'win 0: stay', X.S],
    ],
    5.7, 2.95, 7.03, 0.75, 0.12, 2.0, { f1: 21, f2: 19 },
  );
  key(s, 'Prices for comfort, **limits for safety**. Do not mix them.', 5.7, 0.8);
  src(s, cites('kesting2007') + '. Example: invented numbers.', 5.7, 6.6, 7.03);

  // ──────────────── G6
  // FIGURE C9_G6_two_futures.png | C9/C9_animations_3.py
  s = D.deep(
    'C9.G6',
    'Text left',
    'Scoring a forecast that has several answers',
    [
      'Here you get the numbers with which forecasts are compared.',
      'A program that may give only one answer often gives the average. Here it lies on the grass between the two roads.',
      'So it may give K answers, usually 6. The score counts the distance of the **best one** from the true way.',
      'This is kind: five wrong answers cost nothing. So one must also check the **percentages**.',
    ],
    `SEVERAL ANSWERS
The average is the best single answer if the training counts the square of the distance: 0.6 × 0 m + 0.4 × 9 m = 3.6 m to the side at the end. With another way of counting, one answer can also be the more likely road.
The formula below the picture: the average distance between forecast k and the true way, for the best k (often called minADE; with the last point only: minFDE).
Public collection of Ettinger and others (2021, data of Waymo): more than 100,000 scenes of 20 s, forecast 8 s, up to 6 answers for each road user, also for pairs that influence each other.
Why pairs? "A turns" and "B goes straight on" can be likely one by one, but not together.
The best of six says nothing about which of the six the planner should believe. So benchmarks also have scores with the percentages.
A single wrong forecast that is very sure is worse for a planner than six careful ones.`,
  );
  await H.fig(s, A + 'C9_G6_two_futures.png', 'A car before a fork: 60 percent straight on, 40 percent to the left; the weighted average of the two futures ends 3.6 metres to the side, on the grass, where no car drives', { keyH: 0, capH: 0 });
  H.formula(s, E + 'minade', '', 5.7, 5.45, 7.03, 1.0, { fs: 18 });
  src(s, cites('ettinger2021'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C9.G6',
    'Title only',
    'When is “82%” right?',
    null,
    `CALIBRATION
A single forecast of 82% can never be wrong or right. Many of them can: of all cars that got about 80%, about 80% must turn. This is called calibration. The same word is used for sensors in A3, with another meaning.
The numbers in the table are invented for the explanation.
Row 3 is the dangerous one: the program says 95%, and it happens in 80%. A planner that takes 5% as the risk is wrong by a factor of four.
Networks are often too sure of themselves. Remedy: compare on new data and correct the percentages. D1 and D2 have more on networks that are too sure.
The formula is Bayes' rule with the numbers of the lamp in C9.3. The 5% and 90% must come from observation at THIS kind of crossing.`,
  );
  H.formula(s, E + 'bayes', 'The lamp of C9.3 as an equation', 0.6, 1.35, 12.13, 1.05, { fs: 22, split: 8.2, size: 18 });
  D.table(
    s,
    [
      ['The program said', 'So many cars', 'It really happened', 'The percentage is'],
      ['about 20%', '500', '102 times: 20%', 'right'],
      ['about 80%', '300', '237 times: 79%', 'right'],
      ['about 95%', '200', '160 times: 80%', '**too sure**: the rest is 20%, not 5%'],
    ],
    { x: 0.6, y: 2.65, w: 12.13, colW: [2.8, 2.3, 3.2, 3.83], fs: 19, rowH: 0.66 },
  );
  wide(s, 'A percentage is right if it is right **on average over many cars**. For safety look at the last row first.', 5.65, 0.8, 20);
  src(s, 'Invented numbers for the explanation.');

  // ──────────────── G7
  // FIGURE C9_G7_worst_case.png | C9/C9_animations_3.py
  s = D.deep(
    'C9.G7',
    'Text left',
    'The smallest distance for a stated worst case',
    [
      'Here you get a rule that a checker can use at every moment.',
      'Assume the worst: the car ahead brakes as hard as cars can. We still speed up during our reaction, and then brake only gently.',
      'The formula gives the **limit**: at 50 km/h 17.31 m, or 1.25 s. A car that is closer can touch the other one. So keep **more** than this.',
      'It protects only a car that starts with enough distance and answers **at once** when it gets too short. And only if the assumptions hold.',
    ],
    `RESPONSIBILITY-SENSITIVE SAFETY (RSS)
Shalev-Shwartz and others (2017). The authors work for Mobileye, a maker of such systems.
ϱ reaction time, a₊ strongest speeding up during the reaction, b_min the braking that we promise, b_max the strongest braking of the car ahead, v_f its speed.
Example: ϱ = 0.5 s, a₊ = 2, b_min = 5, b_max = 8 m/s², both 50 km/h: 6.94 + 0.25 + 22.17 − 12.06 = 17.306 m, rounded up 17.31 m. At exactly 17.306 m the bodies meet just when both speeds are zero. At 17.30 m there is a contact with 0.9 km/h of difference.
CONDITIONS: the distance is large enough at the start; the answer begins as soon as it becomes dangerous; ϱ contains everything: measuring, computing, brakes; the real braking is not weaker than b_min, and that of the car ahead not stronger than b_max. A real checker adds a reserve to the number of the formula.
If the bracket is negative (the car ahead is much faster), the distance is 0.
There are similar rules for the side, for crossings and for hidden areas; good behaviour is defined by five rules in words.
E3.G1 has the similar formula for a robot arm and a hand.
The authors use the rule to say who is responsible in their model. It does not decide about law or guilt, and a contact by the car behind US is not covered.`,
  );
  await H.fig(s, A + 'C9_G7_worst_case.png', 'Two cars with 50 km/h, 17.31 metres apart, the limit of the formula. The car ahead needs 12.1 metres to stop, our car 7.2 metres for the reaction and 22.2 metres for braking. No reserve is left between them', { keyH: 0, capH: 0 });
  H.formula(s, E + 'rss', '', 5.7, 5.5, 7.03, 0.95, { fs: 18 });
  src(s, cites('shalev2017') + '. Numbers: own calculation.', 5.7, 6.55, 7.03);

  s = D.deep(
    'C9.G7',
    'Title only',
    'Compared with the rules for people',
    null,
    `COMPARED WITH TRAFFIC RULES
All values: own calculation, both cars with the same speed. Rounded up, because these distances are needed at least.
Worst case with a quick computer: 0.5 s, +2, brake 5 against 8 m/s². Careful assumptions: 1 s, +2, brake 4 against 9 m/s².
Half the speed number in metres, or 2 seconds: article 107 of the Turkish traffic regulation. 2 s is also the rule of the British Highway Code.
UN Regulation No 157 (first version of 2021, up to 60 km/h): 1.0 s at low speed to 1.6 s at 60 km/h; 1.5 s at 50 km/h = 20.9 m.
See how much the result depends on the assumptions: 18 or 36 m at 50 km/h. The standard IEEE 2846 of 2022 asks that such assumptions are written down. It does not give the values.
What the rule leaves out: ice, a tyre that bursts, a lorry behind us, a car that comes on our side. For each of them other rules are needed.`,
  );
  D.table(
    s,
    [
      ['Distance to the car ahead', '50 km/h', '90 km/h', '120 km/h'],
      ['Worst case, quick computer', '18 m', '42 m', '66 m'],
      ['Worst case, careful assumptions', '36 m', '83 m', '129 m'],
      ['2 seconds', '28 m', '50 m', '67 m'],
      ['Half the speed number in metres', '25 m', '45 m', '60 m'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.53, 2.2, 2.2, 2.2], fs: 20, rowH: 0.7 },
  );
  wide(s, 'The formula is not the difficult part. **Which braking do we assume?** Between two reasonable answers lies a factor of two.', 5.2, 1.0, 20);
  src(s, cites('shalev2017', 'ieee2846', 'ktyonetmelik') + '. Own calculation.');

  // ──────────────── G8
  // FIGURE C9_G8_room_in_the_lane.png | C9/C9_animations_3.py
  s = D.deep(
    'C9.G8',
    'Text left',
    'How the room in the lane is shared',
    [
      'Here you get the reason for “10 centimetres” in C9.3.',
      '3.5 m of lane and 2.1 m of car leave 0.70 m on each side. In a narrow lane of 3 m: 0.45 m.',
      'Three errors share it: place, steering, and map.',
      'A study allows 0.29 m for the place in local streets, **always**. To keep this limit in rare cases, too, the usual error must be about 0.10 m.',
      'Half a degree of wrong direction costs 2 cm at once, but 12 cm after one second.',
    ],
    `ROOM IN THE LANE
Reid and others (2019, the authors worked at Ford): limit 0.29 m to the side on local streets of the USA, 0.10 m for 95% of the time, direction 0.50 degrees (0.17 for 95%).
Why is the usual error three times smaller than the limit? If the errors were normally distributed, 0.10 m for 95% is a standard deviation of 5.1 cm, and 0.29 m are 5.7 of them. This limit would be passed about 13 times in 1,000,000,000 checks. Real errors have more large outliers than that. So one also needs a second, independent check of the place.
Own calculation: half a degree over 2.25 m (half a car) = 2 cm; one second at 50 km/h: 13.9 m × 0.0087 = 12 cm.
On motorways the lanes are wider, the cars faster, and the limits in the study are a little larger (0.57 m to the side).`,
  );
  await H.fig(s, A + 'C9_G8_room_in_the_lane.png', 'A car with mirrors, 2.1 metres wide, in a lane of 3.5 metres: 0.70 metres on each side, shared between the error of the place, 0.29 metres, and everything else', {
    key: 'The **usual** error must be much smaller than the **largest** allowed one.',
    src: cites('reid2019') + '. Own calculation.',
  });

  // ──────────────── G9
  s = D.deep(
    'C9.G9',
    'Title only',
    'Four planners, two exams, two winners',
    null,
    `FOUR PLANNERS
Here you get the numbers behind the table of C9.5.
Dauner and others (2023), Table 2: 1,118 scenes of the collection nuPlan. All values out of 100. Seeing is perfect in this simulator: no missed objects.
Left column: the plan is compared with the recording of a person: the distances and the direction over the next 3, 5 and 8 s, and how often it is far off. Middle: the car drives, the others move as in the recording. Right: the car drives, and the others react with the rule of C9.G3.
Rule: intelligent driver model on the middle line. Learned: a small network (PDM-Open). Fifteen simple plans that are simulated and scored: PDM-Closed. With a learned correction only for the time after two seconds: PDM-Hybrid.
The person of the recording gets 94 and 80 in the exam with driving. So even the person is not perfect there: the score is a definition, too.
This is the state of 2023. Newer learned planners drive much better in the same simulator, for example the diffusion planner of Zheng and others (2025): C5.8.`,
  );
  D.table(
    s,
    [
      ['Planner', 'Compared with a recording', 'Drives, others as recorded', 'Drives, others react'],
      ['Rule for following', '38', '76', '77'],
      ['Small network', '**86**', '50', '54'],
      ['15 plans, simulate, choose', '42', '**93**', '**92**'],
      ['The same, and a network for later', '84', '**93**', '**92**'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [4.2, 2.8, 2.7, 2.43], fs: 19, rowH: 0.7 },
  );
  gain(s, 'Here you get the numbers behind the table of C9.5. All scores are out of 100.');
  wide(s, 'A few simple plans, tested in the head before driving, beat this network of 2023. The network is better at **saying what the person in the recording did**.', 5.6, 1.0, 19);
  src(s, cites('dauner2023') + ', Table 2. The learned planner of 2025: C5.8.');

  s = D.deep(
    'C9.G9',
    'Title only',
    'Four exams, from cheap to true',
    null,
    `FOUR EXAMS
Each step costs more and shows more. None replaces the next one.
1: only for finding big mistakes, and for training. A wrong move has no consequence. So small errors do not add up (D2.3).
2: feedback, millions of kilometres in one night, rare cases on purpose. But the pictures and the behaviour of the others come from a model.
3: shadow mode: the program thinks along, a person drives. One counts how often it would have done something else. Again without feedback.
4: the only exam with real feedback. A person at the wheel is a help only if the person can watch (C9.2).
In our own experiment (C9.5) exam 1 said "B is nine times better", and in exam 2 B touched the car ahead nearly seven times as often.`,
  );
  D.table(
    s,
    [
      ['Exam', 'Its own mistakes come back?', 'Weak point'],
      ['1 Compare with a recording', 'no', 'says little about driving'],
      ['2 Drive in a simulator', '**yes**', 'the others and the pictures are a model'],
      ['3 Think along while a person drives', 'no', 'one sees only what the person did'],
      ['4 Drive on the road with a person', '**yes**', 'expensive, rare cases are rare'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.9, 3.2, 4.03], fs: 20, rowH: 0.76 },
  );
  wide(s, 'In our small experiment exam 1 and exam 2 gave **opposite** answers about the same two networks.', 5.6, 0.85, 20);
  src(s, 'Own experiment: C9.5.');

  // ──────────────── G10
  s = D.deep(
    'C9.G10',
    'Text left',
    'Counting rare events',
    [
      'Here you get the calculation behind “a number has a width”.',
      'Accidents that do not influence each other follow the **Poisson** rule. μ is the number that one expects.',
      'Seen: 2 serious accidents. A true mean from 0.24 to 7.2 fits to this (95%).',
      'People would have had 13.3. So the difference is between **46% and 98%** fewer.',
      'The published range is 39% to 99%, because the 13.3 are uncertain, too.',
    ],
    `POISSON
Exact range for x = 2: lower limit = chi-square(0.025, 4) / 2 = 0.24, upper limit = chi-square(0.975, 6) / 2 = 7.22. Divided by 13.3: 0.02 and 0.54.
Kusano and others (2025): 56.7 million miles, serious injury and worse, 85% fewer, 95% range 39 to 99%.
Bars: probability of 2 or fewer accidents by luck, if the car were as risky as people (0.02%), half as risky (3.9%), a quarter as risky (35%).
Rule of three: with zero events the upper limit is about 3 events (95%, one side). E3.2 uses it.
Not in this calculation: accidents that depend on each other (rain, one mistake in the whole fleet), a program that changes, and a comparison with other roads.`,
  );
  H.formula(s, E + 'poisson', '', 5.7, 1.35, 7.03, 1.0, { fs: 20 });
  bars(s, ['as risky as people', 'half as risky', 'a quarter'], [0.02, 3.9, 35.4], 5.7, 2.6, 7.03, 3.3, { title: 'Chance of only 0, 1 or 2 accidents by luck (%)', fmt: '0.0#', colors: [X.T], hi: 42, alt: 'Bars: 0.02 percent if the car were as risky as people, 3.9 percent if half as risky, 35.4 percent if a quarter as risky' });
  src(s, cites('kusano2025') + '. Own calculation.', 5.7, 6.1, 7.03);

  s = D.deep(
    'C9.G10',
    'Title only',
    'A table for planning: how many miles show how much?',
    null,
    `MILES FOR A PROOF
Own calculation: exact Poisson test, one-sided, 95% confidence, 80% chance to show the difference. Rate of people: 1.58 passenger vehicles in deadly crashes for each 100 million miles (Morgan 2026: 45,527 vehicles and 2.88 trillion miles, USA 2023).
Events are counted in whole numbers, so the chance goes up and down like a saw when the miles grow. The table gives round numbers from which on the chance stays above 80%. In them, the car counts as better with at most 129, 14 or 3 vehicles (left column), where 150, 22 or 8 are expected for people; airbags: 130, 14 or 3.
The chance of 80% is reached for the first time earlier: with 8,907, 1,231 and 399 million miles, and with 79.51, 11 and 3.6 million for airbags. RAND (Morgan 2026) has 8.9 billion for 20% and 1.2 billion for 50%, the same size. With only 50% chance RAND has 4.4 billion for 20%.
No event at all: 190 million miles, also in the first figure of RAND.
What is counted: vehicles in deadly crashes, not dead people. So do not compare it with the 275 million of 2016.
Right column: the same with accidents in which an airbag opens (1.77 per million miles for people, Waymo safety page). They are about 110 times as frequent, so about 110 times fewer miles are enough.
So one shows frequent, small accidents first, and argues that fewer of them also mean fewer deadly ones. This is plausible and not proven: deadly accidents have partly other causes (speed, motorways, alcohol).`,
  );
  D.table(
    s,
    [
      ['The car is better by', 'Miles until cars in deadly crashes show it', 'Miles until open airbags show it'],
      ['20%', '9,500 million', '85 million'],
      ['50%', '1,400 million', '12.5 million'],
      ['80%', '500 million', '4.5 million'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.3, 4.6, 4.23], fs: 21, rowH: 0.78 },
  );
  H.rows(
    s,
    [
      ['Good', 'Small accidents show a difference about a hundred times earlier.', X.S],
      ['Careful', 'Fewer small ones do not prove fewer deadly ones: these have other causes, too.', X.A],
    ],
    0.6, 4.75, 12.13, 0.7, 0.12, 1.9, { f1: 20, f2: 19 },
  );
  src(s, 'Own calculation. Rates of people: ' + cites('morgan2026', 'waymosafety2026') + '. More in E3.G7.');

  // ──────────────── G11
  s = D.deep(
    'C9.G11',
    'Title only',
    'Four studies about the same cars',
    null,
    `FOUR STUDIES
Here you get what one has to know before comparing the percentages. All read on 27 December 2026.
Kusano and others (2025), Traffic Injury Prevention, all authors work for Waymo: 56.7 million miles until January 2025; accidents that the company must report, compared with police data, corrected for accidents that are never reported.
Safety page of the company: 339.1 million miles until September 2026, the same method.
IIHS (July 2026): reports from 2021 to 2024, about 50 million miles without a driver; the institute read 736 reports and judged that 22% of them were bad enough for a police report. Phoenix 76% fewer, Los Angeles 71%, San Francisco 35%; Austin 4% more, with very few cases. Paid by insurers.
The 736 reports are those of several companies. About 160 were bad enough for the police, 89 of them with cars of Waymo; 64 of these without a driver.
Swiss Re (December 2026): 220.7 million miles, 45 claims for things and 12 for injuries. Also against new cars only. Research cooperation with the company; not reviewed.
"81% fewer with injury" and "84% fewer with injury" are not a contradiction: other years, other cities, other rules for counting.`,
  );
  gain(s, 'Here you get what one has to know before comparing percentages.');
  D.table(
    s,
    [
      ['Study, million miles', 'What it counts', 'With injury', 'Checked by others?'],
      ['Kusano 2025 (company), 57', 'reported accidents', '79% fewer', 'journal'],
      ['Company page 2026, 339', 'the same', '84% fewer', 'the method, in journals'],
      ['IIHS 2026 (insurers), about 50', 'accidents bad enough for the police', '81% fewer', 'own report'],
      ['Swiss Re 2026 (insurer), 221', 'claims for damages', '95% fewer claims', 'own report'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [4.3, 3.0, 2.3, 2.53], fs: 18, rowH: 0.68 },
  );
  wide(s, 'The numbers differ because they **count different things**. The direction is the same in all four.', 5.5, 0.8, 20);
  src(s, cites('kusano2025', 'waymosafety2026', 'teoh2026', 'swissre2026') + '. All about one company.');

  s = D.deep(
    'C9.G11',
    'Title only',
    'Five traps in a comparison',
    null,
    `TRAPS
1 Other kinds of accidents: the test cars of the companies in California had to report every contact from the start. In 2015 this made them look worse than people, today the correction for missing reports makes the result depend on an estimate (32% of accidents with injury missing, in the method of Waymo).
2 Other places: Scanlon and others (2024) calculated numbers for people for different cities and kinds of roads. They differ by a large factor. A number for the whole USA contains motorways and country roads and does not fit a taxi in a town.
3 Accidents or guilt? The insurer counts liability: who has to pay. A car that stops too suddenly may be hit from behind often and never pay.
4 One percentage for all: ask for people on foot and on bicycles, for night, for each city.
5 Many looks: who publishes every month can choose the best month. A good sign: the way of counting was written down before.`,
  );
  H.rows(
    s,
    [
      ['Other accidents', 'Small contacts of the robot against the police reports of people.', X.T],
      ['Other places', 'A taxi in a warm town against a whole country with motorways and snow.', X.S],
      ['Accident or guilt?', 'Who is hit from behind often may never have to pay.', X.A],
      ['One number for all', 'Good for passengers. And for people on foot, at night?', X.S],
      ['The best month', 'Was the way of counting written down before the count?', X.T],
    ],
    0.6, 1.4, 12.13, 0.82, 0.13, 3.7, { f1: 21, f2: 19 },
  );
  src(s, 'On numbers for people by place: ' + cites('scanlon2024') + ' (authors of Waymo).', 0.6, 6.35);

  // ──────────────── G12
  // FIGURE C9_G12_weights.png | C9/C9_animations_3.py
  s = D.deep(
    'C9.G12',
    'Text left',
    'Play the rare case more often, and correct with a weight',
    [
      'Here you get a way to save test rides without cheating.',
      'In reality 1 driver in 100 is too fast. In the test it is 1 in 20. Each ride gets a weight: how likely it is on the road, divided by how likely in the test.',
      '10,000 rides as on the road: 38 ± 12 contacts per 10,000. The test with weights: 37 ± 6.',
      'Half the uncertainty with the same number of rides. Without weights this needs **four times** as many rides.',
    ],
    `IMPORTANCE SAMPLING
p: chance of this ride in reality, q: chance in the test. For every new driver the ride is multiplied by 0.01/0.05 = 0.2 for a fast one, or 0.99/0.95 = 1.042 for a normal one.
Own simulation, 10,000 rides, rule 62.55 m. Natural: 38 contacts, 38 ± 12 per 10,000 (± is two standard errors, about 95%). Share 1 in 20: 173 contacts, 37.0 ± 6.1. Share 1 in 10: 279 contacts, 31.5 ± 5.0.
If one exaggerates (nearly all drivers fast), a few rides get extreme weights, and the result jumps. With ONLY fast drivers it is wrong: a ride with a normal driver then never comes, and no weight can bring it back. Everything that can happen on the road must have a chance in the test.
The picture shows 200 drivers, not contacts: 2 fast ones on the left, 10 on the right.
Feng and others (2023) learned with this idea which moments to make harder. They report that tests become thousands of times shorter. Corso and others (2021) compare methods that search for failures.
The weights need the true share of 1 in 100. If this number is wrong, the result is wrong in the same way.`,
  );
  await H.fig(s, A + 'C9_G12_weights.png', 'Left: 200 drivers as on the road, 2 of them much too fast. Right: 200 drivers of a test, 10 of them much too fast. Each ride of the test counts with a weight', { keyH: 0, capH: 0 });
  H.formula(s, E + 'weight', '', 5.7, 5.35, 7.03, 1.15, { fs: 18 });
  src(s, cites('feng2023', 'corso2021') + '. Numbers: own simulation.', 5.7, 6.6, 7.03);

  s = D.deep(
    'C9.G12',
    'Title only',
    'Which document asks for what?',
    null,
    `STANDARDS AND RULES
Only names, and one line in own words. We could not open the pages of ISO with a program today; the standards must be bought. Look for the newest edition before you use one.
ISO 26262: danger from defects of electronics and software in cars. The levels there are called ASIL A to D. A relative of ISO 13849 in E3.
ISO 21448 (SOTIF): nothing is broken, and still there is danger, because the function was not good enough for a case: for example a low moon looks like a yellow light.
IEEE 2846: which assumptions about others a safety model has to state (C9.G7).
Safety case: E3.G6 explains how an argument is written.
RISK = sum over all kinds of situations: how often it comes × how often the car fails in it × how bad it is. The first factor needs data from the road, the second tests, the third accident research. E3.G7 has this sum for a robot in a hall.`,
  );
  D.table(
    s,
    [
      ['Document', 'Its question', 'Example'],
      ['ISO 26262', 'What if something **breaks**?', 'a cable of the brake'],
      ['ISO 21448', 'What if nothing breaks, but it is **not good enough**?', 'a low moon looks like a yellow light'],
      ['IEEE 2846', 'What do we **assume** about others?', 'strongest braking of the car ahead'],
      ['Regulation (EU) 2022/1426', 'What must a car without a driver **show**?', 'tests, safety management, reports'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.4, 4.9, 3.83], fs: 19, rowH: 0.8 },
  );
  wide(s, 'Risk = how often a situation comes × how often the car fails in it × how bad it is. **Three factors, three kinds of data.**', 5.6, 0.95, 20);
  src(s, cites('iso26262', 'iso21448', 'ieee2846', 'eu2022-1426') + '. In our own words.');

  // ──────────────── G13
  s = D.deep(
    'C9.G13',
    'Title only',
    'The law in short: who allows what?',
    null,
    `THE LAW (state 27 December 2026)
Here you get a first overview with dates. No legal advice. Everything read on official pages except UNECE, whose page could not be opened by our program; there we use UN News.
UN: the world forum for vehicle rules adopted the first global rules for automated driving on 24 June 2026. Older: Regulation No 157 for keeping the lane on motorways (2021, first up to 60 km/h).
EU: Regulation 2022/1426 since 2022: fully automated vehicles in small series, for three uses: people or goods in a defined area, from one centre to another, and parking without a driver. Small series means at most 1,500 new vehicles of a type in a year. Regulation 2026/481 of March 2026 took this limit away for cars that only park by themselves; for the other two uses it stays. Road traffic law stays with each country.
United Kingdom: Automated Vehicles Act 2024, rules in detail in preparation.
USA: no federal type approval; the makers declare that they follow the standards. The states decide about the operation. California has new rules since April 2026.
Türkiye: next slide.`,
  );
  gain(s, 'Here you get a first overview, state of 27 December 2026. This is not legal advice.');
  D.table(
    s,
    [
      ['Where', 'What there is', 'Since'],
      ['United Nations', 'first global rules for cars without a driver adopted; earlier No 157 for keeping the lane', 'June 2026; 2021'],
      ['European Union', 'type approval for three uses: a defined area and centre to centre (at most 1,500 cars per type and year), parking (since 2026 without this limit)', '2022; March 2026'],
      ['United Kingdom', 'act on automated vehicles; the detailed rules are being written', 'May 2024'],
      ['USA', 'the states decide about operation; California: permits, reports, notices of violations to the maker', 'new rules April 2026'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [2.3, 7.2, 2.63], fs: 18, rowH: 0.85 },
  );
  src(s, cites('unnews2026', 'unr157', 'eu2022-1426', 'eu2026-481', 'ukavact2024', 'cadmv2026') + '.', 0.6, 6.3);

  s = D.deep(
    'C9.G13',
    'Title only',
    'Türkiye, and three questions for every law',
    null,
    `TÜRKİYE AND THREE QUESTIONS
Regulation of the Ministry of Industry and Technology on the type approval of motor vehicles with regard to the automated driving system of fully automated vehicles, Official Gazette of 1 December 2024, no. 32739, in force on the day of publication. We read it on a law portal, because the page of the Official Gazette could not be opened by our program. It names the same three uses as the regulation of the EU.
Type approval says that a vehicle may be sold and registered. It does not say who may operate it where, and who pays after an accident. We did not find a Turkish act for these two questions, but we have not searched everything: ask a lawyer.
United Kingdom, sections 1, 12 and 47 of the act: the test is "safely and legally"; an operator needs a licence for journeys without a person in charge; the person in the seat is in general not responsible for the way the car drives while the function is on. Section 48 has exceptions, and this part is not in force yet.
Everything here can be old when you read it. Check the date.`,
  );
  D.card(s, 0.6, 1.4, 12.13, 1.55);
  D.txt(s, '**Türkiye:** a regulation for the type approval of fully automated vehicles is in force since 1 December 2024. It names the same three uses as the one of the EU. Type approval answers only the first question below.', { x: 0.9, y: 1.4, w: 11.5, h: 1.55, fontSize: 20, valign: 'middle' });
  H.rows(
    s,
    [
      ['1 The vehicle', 'May this type of car be sold and registered?', X.T],
      ['2 The operation', 'Who may run it, on which roads, with which reports?', X.S],
      ['3 The accident', 'Who answers to the police, and who pays the damage?', X.A],
    ],
    0.6, 3.2, 12.13, 0.85, 0.14, 3.3, { f1: 22, f2: 20 },
  );
  wide(s, 'A yes to the first question is **not** a yes to the other two.', 6.1, 0.55, 19);
  src(s, cites('tamotonom2024', 'ukavact2024') + '. Seen on 27 December 2026.');

  // ──────────────── G14
  s = D.deep(
    'C9.G14',
    'Title only',
    'Which stop for which fault?',
    null,
    `CHOOSING A STOP
Here you get the logic behind "a plan with several answers" (C9.2).
Example values, own thinking, not the rule of a company. Speed in town.
The idea: the car always knows which of its abilities are still good. For each combination a stop is prepared BEFORE it is needed. C8 and C6.G18 have plans for several futures.
Two of the important things: two circuits for the brake (every modern car has them), two motors at the steering, two computers from different makers or with different programs, two power supplies.
Two equal computers with the same program make the same mistake at the same moment. So the second one should be different, and simpler.
"Fail safe": off is safe (a robot arm whose brakes hold it and its load). "Fail operational": it must go on for a while (a car at 120 km/h, an aircraft). E3.6 has the same question for a robot on stairs.`,
  );
  gain(s, 'Here you get the logic behind “a plan with several answers” (C9.2).');
  D.table(
    s,
    [
      ['What happened?', 'What still works', 'Best stop'],
      ['A camera is dirty', 'nearly everything', 'slowly to the next bay, clean it, go on'],
      ['Laser and radar in front do not answer', 'cameras, map, brakes', 'edge of the road, soon'],
      ['Main computer stops', 'second, simple computer', 'in the lane, smoothly, with warning lights'],
      ['A brake circuit is broken', 'second circuit, motor brake', 'edge of the road, long way to stop'],
      ['There was a contact', 'unknown', '**stand still**, do not move, call for help'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [4.3, 3.4, 4.43], fs: 18, rowH: 0.64 },
  );
  wide(s, 'The plan for the stop must exist **before** the fault. Afterwards there is no time.', 5.85, 0.7, 20);
  src(s, 'Example values.');

  s = D.deep(
    'C9.G14',
    'Text left',
    'After a contact: clear the road, or stand still?',
    [
      'On 7 November 2023 a company wrote to the road safety office of the USA about **950 driving systems**.',
      'After some kinds of contact its cars tried to leave the lane and pull over, although standing still would have been right.',
      'No part was broken. The report names the software that detects a contact and chooses the reaction.',
      'A new version of this software was the repair.',
    ],
    `AFTER A CONTACT
Source: safety recall report 23E-086 of 7 November 2023, Cruise LLC, on the page of the authority NHTSA. 950 systems. The report describes the behaviour after a contact: in some circumstances the software started a manoeuvre to pull over, where a standing vehicle would have been the desired answer.
We tell only what the report says about the software. A person was badly hurt in the event that led to it; we do not describe the event and name nobody.
What we learn as engineers: "clear the road" and "do not move" are both good rules, and they contradict each other. The decision needs the information what was touched and where it is now. If this is unknown, do not move.
In the same way E3.6 discusses that a stop is an action.`,
  );
  H.rows(
    s,
    [
      ['Clear the road?', 'Good after a scratch: others can pass, the fire engine, too.', X.T],
      ['Stand still?', 'Right if somebody could be under or beside the car.', X.A],
      ['Not known?', 'Then **do not move**, and call for help.', X.S],
    ],
    5.7, 1.4, 7.03, 1.25, 0.18, 2.4, { f1: 20, f2: 18 },
  );
  key(s, 'Two good rules can contradict each other. Somebody must decide the order **before**.', 5.7, 0.85);
  src(s, cites('nhtsa23e086'), 5.7, 6.6, 7.03);

  const out = path.join(__dirname, '../decks/C9_Can_a_Car_Drive_Itself.pptx');
  await D.save(out);
  await dashes(out);
})();
