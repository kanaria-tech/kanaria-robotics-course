// D4, part 2: builds decks/D4_2_One_Model_a_Thousand_Robots.pptx
//   node D4/D4_part2_deck.js
// Numbers: D4_part2_numbers.py, D4_part2_pipeline_on_laptop.json, D4_part2_way_to_the_cloud.json, D4_part2_watching.json, D4_part2_sign_network.json,
//   D4_part2_width.json, D4_part2_wifi.json, D4_part2_webots_variants.json (laptop), D4_part2_camera_pipeline.json (server)
// Pictures: D4_part2_new_pictures.py, D4_part2_animations_2d.py, D4_part2_animations_detection_binary_and_spiking.py, D4_part2_title_picture_and_opener_animations.py
const fs = require('fs'),
  path = require('path');
const NAME = 'One model, a thousand robots';
const H = require('../lib/head.js')('D4', NAME, 2, 'D4_part2_title_picture.jpg');
const { D, pres, X, A, G, S, src, opener, big, box, rows, cites, HX } = H;
const read = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f)));
const PL = read('D4_part2_pipeline_on_laptop.json'),
  PS = read('D4_part2_camera_pipeline.json'), // server
  CL = read('D4_part2_way_to_the_cloud.json'),
  WA = read('D4_part2_watching.json'),
  SN = read('D4_part2_sign_network.json'),
  WI = read('D4_part2_width.json'),
  WX = read('D4_part2_webots_variants.json');
const r0 = Math.round,
  r1 = (v) => (Math.round(v * 10) / 10).toFixed(1),
  pc = (v) => r0(100 * v) + '%';
// the sum of the medians of the five stages (it differs by less than 1 ms from the median of the sums)
const V = ['1 start', '2 smaller network', '3 boxes all at once', '4 shrink first'].map((k) => ({ ...PL.versions[k], sum: PL.versions[k].stages.reduce((a, b) => a + b) })),
  SP = PL.spread.wall;
const DAMB = '8A5A00'; // dark amber, for text
// a bar chart that can be edited in PowerPoint
const bars = (s, o) =>
  s.addChart(pres.charts.BAR, o.series, {
    x: o.x, y: o.y, w: o.w, h: o.h,
    barDir: o.dir || 'col',
    barGrouping: o.stack ? 'stacked' : 'clustered',
    chartColors: o.cols,
    barGapWidthPct: o.gap ?? 55,
    ...D.chartFonts,
    catAxisLabelFontSize: o.cf || 14,
    catAxisLabelColor: X.INK,
    valAxisHidden: true,
    valGridLine: { style: 'none' },
    showValue: o.vals ?? true,
    dataLabelPosition: o.stack ? 'ctr' : 'outEnd',
    dataLabelFormatCode: o.fmt || '0',
    dataLabelFontSize: o.lf || 15,
    dataLabelFontBold: true,
    ...(o.lc ? { dataLabelColor: o.lc } : {}),
    valAxisMinVal: o.lo ?? 0,
    valAxisMaxVal: o.hi,
    ...(o.log ? { valAxisLogScaleBase: 10 } : {}),
    ...(o.dir === 'bar' ? { catAxisOrientation: 'maxMin' } : {}),
    showLegend: o.leg ?? o.series.length > 1,
    legendPos: 'b',
    legendFontSize: 14,
    legendColor: X.INK,
    showTitle: !!o.title,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: o.alt,
    objectName: o.title || o.alt,
  });
// H.fig, but the card of the key sentence is not higher than it has to be
const fig = async (s, file, alt, o = {}) => {
  if (!o.key || o.cap) return H.fig(s, file, alt, o);
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    y = 1.42 + (7.03 * (m.pageHeight || m.height)) / m.width;
  await H.fig(s, file, alt, { ...o, key: undefined });
  key(s, o.key, 5.7, y, 7.03, Math.min((o.src ? 6.45 : 6.6) - y, 0.95), o.fs);
};
// one key sentence in a card
const key = (s, t, x, y, w, h, fs_ = 18) => {
  D.card(s, x, y, w, h);
  D.txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: fs_, valign: 'middle' });
};
const JETSON = 'Ultralytics, guide for NVIDIA Jetson, read in December 2026';
const LAP = 'Own measurement: laptop with Apple M5 Pro, one processor core';
(async () => {
  let s;
  // ════════════════════════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture D4, part 2', 'Where to think, what is slow, how to notice faults', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
1,014 small robots stand in the picture, and one of them is orange. In the picture you see at once which one has a fault. In reality no light is orange. The robot itself believes that everything is in order. How would you find it?

Let the class guess for one minute. Answers that usually come: "a guest complains", "somebody drives there and looks", "it sends a message". All three appear today.

HOW D4 IS DIVIDED
Part 1: which computers a robot has (D4.1), how a network fits into a small one (D4.2), what it means to be in time (D4.4).
Part 2, this deck: robot, edge or cloud (D4.3), the slow part of a program (D4.5), a thousand robots (D4.6), chips that calculate in another way (D4.7).

TWO LAYERS
The main slides are for everybody. The dark slide "Go deeper" at the end opens fourteen items for engineers and graduate students. A violet button at the bottom of a main slide leads to them. The main slides do not need them.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 2',
    null,
    `ROADMAP (1 min)
Total: about 145 minutes with everything. Opening 9, D4.3 30, D4.5 37, D4.6 29, D4.7 15, exercise 12, wrap-up 13. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: opening, D4.3 and D4.5 (about 76 minutes), then D4.6, D4.7, exercise and wrap-up (about 69 minutes).

SHORT VERSION, about 115 minutes: in D4.3 leave out "Sending takes time, too", the guest's question and the café with six jobs. In D4.5 leave out the formula of Amdahl, "What we changed" and "How many pixels are enough?". In D4.6 leave out the ring memory and "How many robots must try it first?". In D4.7 show only the comparison and the last slide. One set of "Check yourself" is enough.

THE RED THREAD: the network does not change today. Everything around it does. In part 1 the rule was "measure first, then choose the bits". Today we measure trips, stages, updates and pictures.

WHERE IT CONNECTS: messages and delay from C1, the detector from C3, versions and updates from E4, bits and deadlines from part 1. Learning from the failures of the fleet is lecture D5, protection against strangers is lecture E6.`,
  );
  H.roadmap(s, [
    ['D4.3', 'Where should the robot think?', 'On board, in the building or far away. What if no answer comes?', '30 min', X.S],
    ['D4.5', 'Which part of the program is slow?', 'Take the time of every stage, then improve the largest one', '37 min', X.A],
    ['D4.6', 'What changes with a thousand robots?', 'Updates with a way back, messages home, robots that find less', '29 min', HX.k],
    ['D4.7', 'Can a chip calculate in another way?', 'One bit for each weight, neurons that are silent most of the time', '15 min', X.T],
  ]);
  key(s, '“My model works on my desk. Where should it run when a thousand robots use it, and how do I notice that it has become worse?”', 0.6, 5.72, 12.13, 0.9, 20);

  s = D.slide(
    'Text left',
    'Our waiter robot gets eyes',
    [
      'In part 1 a network with 336 weights kept a waiter robot upright. Now the robot gets a camera and a second network, a **detector**.',
      'The detector draws a box around every thing that it knows. Beside the box it writes a name and a **score**: how strongly it answers, from 0 to 100.',
      'So the robot knows where in its picture tables and chairs stand, also if somebody has moved them.',
      'On the desk of the developer it works well.',
    ],
    `THE EXAMPLE OF TODAY (2 min)
The picture is computer graphics: the room of lecture C3, seen by the camera of the robot. The boxes are real answers of a real network, YOLOX-tiny, which we also used in C3 and in part 1.

SCORE: 92 beside a chair does not mean "92% sure". It is a number that the network gives. C3.5 shows how to test what it is worth.

WHAT IS MISSING? Look for a thing without a box. In the room pictures of this lecture the detector finds about two of three things: chairs behind a table are hard. A waiter robot therefore never drives by the detector alone; a laser scanner or a depth camera looks for chairs and tables, too. Both are ordinary programs and sensors, so they do not protect people. No camera program does. For this the robot needs devices that are made and checked for safety (E3).

Ask: "What does the robot do if a chair has no box?" Nothing. It does not know that it has missed something. This is the most important sentence for D4.6.`,
  );
  await fig(s, A + 'D4_part2_slide03_opening_st4.jpg', 'Room with table and chairs; the detector has drawn boxes with names and scores', {
    key: 'Orange boxes: what the detector reports. Some things get no box, and some boxes are wrong.',
    src: 'Room: own computer graphics. Network: YOLOX-tiny.',
  });

  s = D.slide(
    'Title only',
    'On my desk, and in a thousand cafés',
    null,
    `WHAT CHANGES? (2 min)
A café chain likes the robot and orders a thousand. The network is the same file. Go through the table line by line and let the class say which line worries them most.

COMPUTER: a laptop has more power than the computer that a small battery can feed for a whole evening (part 1, D4.1).
CONNECTION: on the desk there is a cable or a strong Wi-Fi. In a café there are walls, 60 telephones and a microwave oven.
A FAULT: the developer sees every picture. In the cafés people see that the robot is "strange", if they see it at all.
AN UPDATE: on the desk you copy a file and start again. A thousand robots in 200 cities cannot be visited.
THE PICTURES: other chairs, other lamps, fingerprints on the lens.

The numbers of this story (1,000 robots, 10 hours per day) are an example.`,
  );
  D.table(
    s,
    [
      ['', 'On my desk', 'In a thousand cafés'],
      ['**Computer**', 'My laptop, on the mains', 'A small one, on a battery'],
      ['**Connection**', 'Always there', 'Behind a thick wall it is weak'],
      ['**A fault**', 'I see it in the next picture', 'The robot does not know that it has one'],
      ['**A new version**', 'I copy a file', '1,000 robots, and I cannot drive to each'],
      ['**The pictures**', 'From my room', 'New chairs, other lamps, dirty lenses'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 4.4, 5.33], fs: 20, rowH: [0.55, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'The network stays the same. **Everything around it changes.** This is the subject of today.', 0.6, 5.75, 12.13, 0.8, 21);

  s = D.slide(
    'Title only',
    'Five words that we need again',
    null,
    `WORDS FROM EARLIER LECTURES (1 min)
Read them aloud, or cover the right column and let the students explain.

DETECTOR and SCORE come from C3.5, MEDIAN from A3.3 and C1.4, WORST CASE from C1.4 and D4.4, BITS from D4.2.

MEDIAN AND AVERAGE: nine answers after 10 ms and one after 1,000 ms have an average of 109 ms and a median of 10 ms. Both are correct, and neither of them tells you about the slow one. So we also give the value below which 99 of 100 answers lie.

NEW TODAY: edge, round trip, latency, throughput, profile. They are explained where they appear, and all of them are in the list "Words of this lecture" at the end.`,
  );
  rows(
    s,
    [
      ['Detector', 'A network that draws a box around each thing that it knows, with a name and a score (C3.5)', X.S],
      ['Score', 'A number that says how strongly the network answers. It is usually not a probability (C3.5)', X.S],
      ['Median', 'Sort all measurements: the median is the value in the middle (A3.3, C1.4)', X.T],
      ['Worst case', 'The longest delay that can happen. A test shows only the longest one so far (C1.4, D4.4)', X.A],
      ['8 bits', 'Weights as short whole numbers. They need less memory; faster only on some computers (D4.2)', HX.k],
    ],
    0.6, 1.4, 12.13, 0.9, 0.12, 2.5, { f1: 21, f2: 18.5 },
  );

  D.courseMap(
    'D4',
    `WHERE WE ARE (1 min)
Part 1 was about one robot and its computers. Part 2 is about the same network in many robots.

It uses C1 (messages can be late or lost), C3 (the detector), E3 (how many tests are enough) and E4 (versions, two places for an update). It prepares D5 (learning on the job), E1 (fleets that work together) and E6 (robot security).`,
  );

  // ════════════════════════════════════════════════ D4.3
  D.section('D4.3 Robot, edge or cloud', 'D4.3');

  s = opener(
    'D4.3',
    'Robot, edge or cloud?',
    ['Some things you decide alone. For some you ask a neighbour. And for some you call an expert in another country. A robot has the same three choices.'],
    'About 30 minutes',
    `TOPIC D4.3 (1 min)
The animation shows three rhythms. The orange ring on the robot is a reflex: fast, and always there. The amber dot runs between the robot and a computer in the same building. The violet dot goes all the way to a data centre and comes back only once.

The plan: the three places, the time of the way, the time of sending, two jobs with opposite answers, and what the robot does when no answer comes.`,
  );
  await D.fit(s, G + 'D4_part2_slide04_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: messages run between a robot, a computer in the building and a cloud; the robot has a fast rhythm of its own');

  s = D.slide(
    'Title only',
    'Three places to think',
    null,
    `ROBOT, EDGE, CLOUD (3 min)
The three columns are places for a calculation. One robot uses all three, for different jobs.

EDGE: a computer in the same building, for example a PC with a good graphics card under the counter of the café. Careful with the word: some people call the computer inside the robot "edge" too. Ask what is meant.

CLOUD: a data centre of a company that rents out computers. You pay for the time that you use.

TIMES: "some milliseconds" and "tens to hundreds" are ranges. Our own measurement comes in two slides.

COST: a computer on the robot is bought a thousand times, the one in the building once per café, and the cloud sends a bill every month. We give no prices, because they change every few weeks. Do this sum yourself with the prices of the day: 1,000 robots that ask once per second for 10 hours are 36 million questions per day.

Ask: "Which line is the most important one?" The last. What the robot needs in order not to hurt anybody must work without a connection.

"ON THE ROBOT" IS NOT ENOUGH for the protection of people. A camera and a network on board can miss somebody without noticing it. People are protected by devices that are made and checked for safety, for example a safety laser scanner that switches the drive off by itself (E3).`,
  );
  D.table(
    s,
    [
      ['', 'On the robot', 'In the building (edge)', 'Far away (cloud)'],
      ['**Computer**', 'Small, on the battery', 'One with a good graphics card', 'As many as you pay for'],
      ['**Way there and back**', 'None', 'Some milliseconds, by radio', 'Tens to hundreds of milliseconds'],
      ['**Who gets the pictures?**', 'Only the robot', 'The café', 'The café and the company'],
      ['**You pay**', 'For each robot', 'For each café', 'For each use'],
      ['**Without a connection**', '**It goes on working**', 'No answer', 'No answer'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 2.75, 3.3, 3.33], fs: 19, rowH: [0.55, 0.75, 0.75, 0.75, 0.75, 0.75] },
  );
  key(s, 'Safety devices **on the robot** protect people (E3). Everything else can be discussed.', 0.6, 5.85, 12.13, 0.75, 21);

  s = D.slide(
    'Text left',
    'How far away is the cloud?',
    [
      'A question goes to the data centre, and the answer comes back. This is a **round trip**.',
      'Light in a glass fibre travels 200,000 km per second. From Adana to Frankfurt it is about 2,600 km. There and back that takes **26 ms**, even for light.',
      'Cables make detours, and many devices pass the message on. We measured **67 ms**.',
      'A robot at 1 m/s drives **1 mm in every millisecond**.',
    ],
    `DISTANCE COSTS TIME (3 min)
The dots run with the times that we measured, about 40 times slower than in reality. Orange: the question. Amber: the answer.

CALCULATION: 2 x 2,600 km / 200,000 km per second = 0.026 s = 26 ms. Adana and Frankfurt are 2,573 km apart in a straight line; we round. Virginia, where one of the largest groups of data centres of the USA stands, is about 9,100 km away: 91 ms for light, 162 measured.

RULE OF THUMB: 100 km of distance cost 1 ms, there and back, at least.

IS 67 MS MUCH? For planning a way through the café it is nothing. For the balance of part 1, which needs a command every 10 ms, it is far too late.

Ask: "Would a faster computer in Frankfurt help?" Not with this part. The way stays the same.

GEOSTATIONARY SATELLITES are 36,000 km above the ground. A question goes up and down, the answer too: 4 x 36,000 / 300,000 = 0.48 s, in vacuum.`,
  );
  await fig(s, G + 'D4_part2_topic3_trip.gif', 'Animation: questions and answers run to a router, to Frankfurt and to Virginia; below, a robot drives 20 cm in 200 ms', {
    key: '100 km of distance cost 1 ms, there and back. Reality needs more.',
    src: 'Times: own measurement, next slide.',
  });

  const T3 = ['Wi-Fi router', 'Frankfurt', 'Virginia (USA)'];
  s = D.slide(
    'Text left',
    'Measured: 300 round trips to each place',
    [
      'We opened 300 connections to each place from a laptop in Türkiye, one per second, on one night in December 2026.',
      'The **median** to Frankfurt was 67 ms, more than twice the time of light.',
      `One trip in a hundred needed more than ${r0(CL.Frankfurt.p99)} ms.`,
      `The slowest answer of the Wi-Fi router, in the same building, needed ${r0(CL['Wi-Fi router'].slowest)} ms, longer than any answer from Frankfurt.`,
    ],
    `OUR MEASUREMENT (2 min)
METHOD: the time to open a TCP connection, which is one small packet there and one back. The addresses are the public ones of a large provider in Frankfurt and in Virginia. For the router we used ping. That is another kind of message, and some routers answer it late when they are busy, so a part of the slow answers may come from the router and not from the radio. 300 trips to each, one per second, ${CL.date.split(',')[0]}, laptop on Wi-Fi. Our program: D4_part2_way_to_the_cloud.py.

RESULTS in ms (median, 90 of 100 below, 99 of 100 below, slowest)
Router: ${['median', 'p90', 'p99', 'slowest'].map((k) => CL['Wi-Fi router'][k]).join(', ')}
Frankfurt: ${['median', 'p90', 'p99', 'slowest'].map((k) => CL.Frankfurt[k]).join(', ')}
Virginia: ${['median', 'p90', 'p99', 'slowest'].map((k) => CL['Virginia (USA)'][k]).join(', ')}

"99 OF 100 ARE FASTER" is number 297 of the 300 sorted times. Only three values lie above it, so this number is rough: with one rank more the router would have 63 instead of 46 ms.

ONE NIGHT, ONE HOUSE: another evening gives other numbers. In C1 we measured 1,500 trips to a router: median 16 ms, one in a hundred above 207 ms. A café with many guests can be worse.

LET THE CLASS MEASURE: "ping -c 100" and an address. Compare the median and the slowest value.

Ask: "Which of the three bars matters for a robot that waits for the answer?" The third. Then ask what the robot does in the one case out of a hundred.`,
  );
  bars(s, {
    series: [
      { name: 'Light alone', labels: ['Router', 'Frankfurt', 'Virginia, USA'], values: [0, 26, 91] },
      { name: 'Median', labels: ['Router', 'Frankfurt', 'Virginia, USA'], values: T3.map((k) => CL[k].median) },
      { name: '99 of 100 are faster', labels: ['Router', 'Frankfurt', 'Virginia, USA'], values: T3.map((k) => CL[k].p99) },
    ],
    x: 5.7, y: 1.3, w: 7.03, h: 4.25, cols: [HX.p, HX.s, HX.a], hi: 260, gap: 40, cf: 16,
    title: 'Milliseconds for one round trip',
    alt: 'Bar chart: round trips to router, Frankfurt and Virginia; light alone, median and the value below which 99 of 100 trips lie',
  });
  key(s, 'Ask two questions: how long is the way **usually**, and how long **sometimes**?', 5.7, 5.62, 7.03, 0.85);
  src(s, 'Own measurement on one Wi-Fi connection in Türkiye, December 2026. Another place gives other numbers.', 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G12', 'Waiting lines');

  s = D.slide(
    'Title only',
    'Sending takes time, too',
    null,
    `HOW MUCH DATA IS IT? (3 min)
Example: one camera with 1,920 x 1,080 pixels, 30 pictures per second.

RAW: 1,920 x 1,080 pixels x 3 bytes x 30 = 187 million bytes per second. In an evening of 8 hours 5.4 terabytes.
VIDEO: a video coder needs about 5 million bits per second for such a picture (example). That is 625,000 bytes per second, 18 gigabytes in 8 hours.
LIST: ten things x 24 bytes (kind, place, size, score) x 10 per second = 2,400 bytes per second, 69 megabytes in 8 hours.

So the detector is also a filter. It turns 187 million bytes into 2,400.

THE RADIO IS SHARED. A Wi-Fi channel carries some tens to hundreds of megabits per second in practice, for all devices together. Two robots with raw video would need more than most cafés have; as a list, a hundred robots are no problem.

Ask: "What do we lose if only the list is sent?" Everything that the detector did not find. Keep this answer for D4.6.`,
  );
  D.table(
    s,
    [
      ['What the robot sends', 'In one second', 'In an evening of 8 hours'],
      ['Every pixel of one camera', '187,000,000 bytes', '5.4 terabytes'],
      ['The same as video', '625,000 bytes', '18 gigabytes'],
      ['Only the list: what stands where', '2,400 bytes', '69 megabytes'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.0, 3.4, 3.73], fs: 21, rowH: [0.6, 0.8, 0.8, 0.8] },
  );
  key(s, 'A detector on the robot is also a **filter**. From the camera to the list the data become almost 80,000 times smaller.', 0.6, 4.65, 5.95, 1.35, 20);
  key(s, 'A letter with the answer is quickly written. A letter with **all pictures** takes long, and all robots share one letter box: the radio.', 6.78, 4.65, 5.95, 1.35, 20);
  src(s, 'Calculated example: 1,920 × 1,080 pixels, 30 pictures per second; 3 bytes each; video with 5 Mbit/s; ten things with 24 bytes, ten times per second.');

  s = D.slide(
    'Title only',
    'First job: find the chairs in one picture',
    null,
    `ADD UP THE WAY (3 min)
Before you show the sum, ask: "The computer in the cloud is 14 times faster. Who wins?" Most people say the cloud.

FAR AWAY (example values for the radio and the way)
Picture as JPEG: 44,000 bytes = 352,000 bits. Radio 20 Mbit/s: 17.6 ms. Round trip: 40 ms. Calculation on a large graphics card: 1 ms. Together 59 ms.

ON THE ROBOT
YOLOX-tiny needs 14 ms on one core of our laptop (part 1). A robot computer with a graphics chip is in the same range; the Go deeper item shows published times.

The fast computer saves 13 ms of calculation, and the way costs 58.

WITH FEWER BYTES the sum changes. A smaller picture of 10 kB would need 4 ms on the radio. The round trip stays.

LINK TO C1: "sending" depends on the number of bytes, "way" on the distance. People often mix them up. A lorry full of hard disks has an enormous data rate and a terrible round trip.`,
  );
  const sum = (x, head, col, list, total) => {
    D.card(s, x, 1.35, 5.95, 3.95);
    D.txt(s, head, { x: x + 0.3, y: 1.45, w: 5.4, h: 0.55, fontSize: 23, bold: true, color: col, valign: 'middle' });
    list.forEach((r, i) => {
      const y = 2.1 + i * 0.62;
      D.txt(s, r[0], { x: x + 0.3, y, w: 3.9, h: 0.55, fontSize: 19, valign: 'middle' });
      D.txt(s, r[1], { x: x + 4.0, y, w: 1.65, h: 0.55, fontSize: 21, bold: true, align: 'right', valign: 'middle' });
    });
    D.line(s, x + 0.3, 4.12, x + 5.65, 4.12, { w: 1.5, color: X.G });
    D.txt(s, 'Together', { x: x + 0.3, y: 4.25, w: 3, h: 0.8, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, total, { x: x + 2.9, y: 4.25, w: 2.75, h: 0.8, fontSize: 34, bold: true, color: col, align: 'right', valign: 'middle' });
  };
  sum(0.6, 'Ask the cloud', X.T, [['Send the picture: 44,000 bytes', '18 ms'], ['The way there and back', '40 ms'], ['Calculate on a large computer', '1 ms']], '59 ms');
  sum(6.78, 'Do it on board', X.S, [['Send the picture', '0 ms'], ['The way', '0 ms'], ['Calculate on one laptop core', '14 ms']], '14 ms');
  key(s, 'The large computer calculates 14 times faster and still loses. **Large data, little work: stay on board.**', 0.6, 5.5, 12.13, 0.95, 21);
  src(s, 'Example: radio with 20 Mbit/s, round trip 40 ms. On board: YOLOX-tiny, measured on one core of our laptop (part 1).');
  D.deeper(s, 'D4.G13', 'Cut the network in two?');

  s = D.slide(
    'Title only',
    'Second job: answer a question of a guest',
    null,
    `THE OPPOSITE CASE (2 min)
A guest asks: "How did coffee come to Europe, and when?" The robot sends one sentence, about 60 bytes, and wants an answer of 100 tokens. (A token is a piece of a word, part 1.)

EXAMPLE VALUES: a large computer writes 100 tokens per second: 1 s, plus 0.04 s for the way. On board, a small language model writes 20 tokens per second: 5 s. In part 1 we calculated that the memory of a small robot computer allows at most 29 tokens per second for a model with 7 billion weights and 4 bits.

THE RULE has two parts: how much must be sent, and how much must be calculated.
Large data, little work: stay. Small data, much work: ask somebody else. Large data and much work: difficult. Make the data smaller first.

THIRD QUESTION: may the answer be missing? If the connection breaks, the guest hears "I do not know that at the moment". That is allowed. "I do not know whether there is a wall" is not allowed.

CAREFUL WITH OTHER QUESTIONS: "Which cake has no nuts?" is no job for a language model at all, neither far away nor on board. A wrong answer can make a guest very ill. The robot may only read out the list that the kitchen has checked today, or it calls a person.

Ask for a job with large data and much work: building a 3D model of the café from all pictures. It has time until the next morning.`,
  );
  sum(0.6, 'Ask the cloud', X.T, [['Send the question: 60 bytes', '0 s'], ['The way there and back', '0.04 s'], ['Write 100 tokens, 100 per second', '1 s']], '1.04 s');
  sum(6.78, 'Do it on board', X.S, [['Send the question', '0 s'], ['The way', '0 s'], ['Write 100 tokens, 20 per second', '5 s']], '5 s');
  key(s, '**Small data, much work: ask the large computer.** And the robot must also manage without this answer.', 0.6, 5.5, 12.13, 0.95, 21);
  src(s, 'Example values. A token is a piece of a word.');

  s = D.slide(
    'Text left',
    'When the answer does not come',
    [
      'The robot sends its pictures to a large network **in the building**. Its own small network is less good, but it is always there.',
      'If the answer needs more than **150 ms**, the robot takes the one of its small network.',
      'Behind the thick wall the radio is weak. On this drive 74% of the answers came in time. For the rest the robot was not blind.',
    ],
    `A DRIVE THROUGH THE BUILDING (3 min)
SIMULATION with a textbook model of the radio: the signal becomes weaker with the logarithm of the distance, and every wall takes some of it. If a packet is lost it is sent again, and each repetition waits longer. Two radio stations (violet).

THE LIMIT of 150 ms is our choice: at 0.5 m/s the robot drives 7.5 cm in this time.

ONE DRIVE IS LUCK: in 1,000 simulated drives on the same way between 66 and 73% of the answers came in time (95 of 100 drives), 70% on average. The drive in the animation is one of the better ones.

WHAT TO WATCH: at the door there is no clear border. Some answers come, some do not. A robot that switches after each single answer is nervous. In practice it goes back to the large network only when several answers in a row were in time.

Ask: "Why not wait longer?" Because an old picture is dangerous. D4.5 comes back to it.

AND IF THE SMALL NETWORK GIVES NO ANSWER, TOO, or the camera sends no picture? Then the robot must not go on with its last command: it brakes and stands still.

THIS IS NO PROTECTION OF PEOPLE. Both networks can miss a person, with and without a radio. People are protected by devices that are made and checked for safety (E3).`,
  );
  await fig(s, G + 'D4_part2_topic3_wifi.gif', 'Animation: a robot drives through a building with two radio stations; behind a thick wall the answers come late and the small network on board takes over', {
    key: 'Do not ask “Is there a connection?” Ask **“Did the answer come in time?”**',
    src: 'Own simulation with a simple model of the radio.',
  });

  s = D.slide(
    'Title only',
    'Three rules for the plan without a connection',
    null,
    `PLAN B (2 min)
1. ASK FOR THE ANSWER. Telephones show "connected" while nothing arrives. The only useful test is the answer itself, with a clock.

2. LET THE SMALL NETWORK RUN ALL THE TIME. First, it is ready at once. Second, you can compare: if large and small network disagree often, something is wrong. Third, a plan B that is never used is often broken when you need it. Every building has a story about the emergency generator that did not start.

3. THE STOP FOR PEOPLE NEEDS NO NETWORK AT ALL, neither a radio nor a neural one. It needs devices that are made and checked for safety, for example a safety laser scanner that switches the drive off by itself (E3). They must also work when the large computer has crashed. An ordinary bumper or a small program of our own helps against chairs, and it protects nobody.

IF BOTH NETWORKS ARE SILENT, the robot brakes. The last command is not a plan.

ONE MORE for engineers: the robot can draw a map of the radio while it drives. Then it knows before the door that the answers will not come, and does not start a job there that needs them.`,
  );
  rows(
    s,
    [
      ['Look at the clock', 'No answer after 150 ms? Take the small network. If that is silent, too, brake. “Connected” proves nothing.', X.A],
      ['Practise plan B', 'The small network runs **all the time**. So it is ready, and you notice if it is broken.', X.T],
      ['Stop without asking', 'The stop for people needs no radio and no network. It is the job of a safety device on the robot (E3).', X.S],
    ],
    0.6, 1.45, 12.13, 1.45, 0.2, 3.4, { f1: 23, f2: 20 },
  );
  D.txt(s, 'An emergency lamp that is tested only during a power cut is no plan.', { x: 0.6, y: 6.3, w: 12.1, h: 0.45, fontSize: 18, color: X.G });

  s = D.slide(
    'Text top',
    'One byte instead of a picture',
    ['The camera of a waiter robot sees guests, telephones and letters. The café asks one question: **how many chairs stand at this table?** Four ways to answer it:'],
    `WHAT LEAVES THE ROBOT? (3 min)
Real sizes for our picture of 800 x 500 pixels.
1. The whole picture as JPEG: 44 kB. It contains more than anybody asked for.
2. Blurred: 22 kB. Weak blurring can partly be undone, and people can be recognised by their clothes and by the way they walk.
3. Only the boxes: 3 things x 24 bytes = 72 bytes.
4. Only the answer: 2 chairs. One byte.

THE PRINCIPLE is called data minimisation: collect only what the purpose needs. The European data protection regulation has it in Article 5, and the Turkish law no. 6698 asks for data that are "relevant, limited and proportionate" to the purpose. This is a lecture and no legal advice.

THE CONFLICT: engineers would like to have the whole pictures for the next training. Usual ways out: only selected pictures, only with permission, blurred faces, deleted after a fixed time. D5 needs this decision.

DISCUSSION (2 min): the robot sees a guest who has fallen. Which of the four should it send, and to whom? Somebody has to decide this before the first evening.

How the pictures are protected on their way is part of lecture E6.`,
  );
  [
    ['D4_part2_slide10_topic3_st1.jpg', 'The whole picture', '44,000 bytes', 'Faces, screens, letters', X.A],
    ['D4_part2_slide10_topic3_pr2.jpg', 'Blurred', '22,000 bytes', 'Shapes, clothes, movement', DAMB],
    ['D4_part2_slide10_topic3_pr3.jpg', 'Only the boxes', '72 bytes', 'What stands where', X.S],
    ['', 'Only the answer', '1 byte', 'What was asked', HX.k],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 2.3, 2.86, 3.3);
    if (r[0]) D.img(s, A + r[0], x + 0.13, 2.43, 2.6, 1.625, r[1] + ' of the room');
    else {
      s.addShape(S.rect, { x: x + 0.13, y: 2.43, w: 2.6, h: 1.625, fill: { color: 'FFFFFF' }, line: { type: 'none' }, objectName: 'Answer' });
      D.txt(s, '2 chairs', { x: x + 0.13, y: 2.43, w: 2.6, h: 1.625, fontSize: 30, bold: true, align: 'center', valign: 'middle' });
    }
    D.txt(s, r[1], { x: x + 0.18, y: 4.15, w: 2.5, h: 0.38, fontSize: 18, bold: true });
    D.txt(s, r[2], { x: x + 0.18, y: 4.53, w: 2.5, h: 0.5, fontSize: 24, bold: true, color: r[4] });
    D.txt(s, r[3], { x: x + 0.18, y: 5.05, w: 2.55, h: 0.4, fontSize: 15.5, color: X.G });
  });
  key(s, 'Pictures that never left the robot cannot be lost on the way. Send **what was asked**, and no more.', 0.6, 5.75, 12.13, 0.8, 20);
  src(s, `“Data minimisation”: ${cites('eu2016-679')}, Article 5. “Relevant, limited, proportionate”: ${cites('kvkk6698')}, Article 4.`);

  const JOBS = ['Stop when a child steps into the way', 'Find the chairs in the camera picture', 'Decide which robot goes to which table', 'Answer “How did coffee come to Europe?”', 'Keep the map of the café', 'Train a better detector'];
  s = D.slide(
    'Title only',
    'Where would you put it?',
    null,
    `SORT SIX JOBS (3 min)
Two minutes in pairs. For each job ask three questions: How much must be sent? How much must be calculated? May the answer be missing?

Let the pairs vote by hand: one finger robot, two fingers building, three fingers cloud. The answers are on the next slide.

If there is time, change the rules: "No picture may leave the café." Which answers change?`,
  );
  D.table(s, [['', 'Job of the waiter robots', 'Robot, building or cloud?'], ...JOBS.map((t, i) => [`**${i + 1}**`, t, '?'])], { x: 0.6, y: 1.35, w: 12.13, colW: [0.8, 7.6, 3.73], fs: 20, rowH: [0.52, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65] });
  D.txt(s, 'How much must be sent? How much must be calculated? May the answer be missing?', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 20, bold: true });

  s = D.slide(
    'Title only',
    'One sensible answer',
    null,
    `ONE SENSIBLE ANSWER (2 min)
Other answers are possible if the reason is good.

1 Must never wait for a message, and no camera program can do this job: it needs a device on the robot that is made and checked for safety (E3). 2 Large data, little work. 3 All robots of one café report to one place, and a second later is early enough. If the connection fails, each robot finishes its present job. 4 Small data, much work, and the answer may be missing. 5 The map is needed all the time; a copy in the building helps the other robots. 6 Much work, no hurry, and pictures from many cafés are needed.

THE PATTERN: quick reactions on the robot, coordination in the building, learning far away. These are the layers of C6, spread over some thousand kilometres.

"NO PICTURE MAY LEAVE THE CAFÉ": then 6 changes. The training moves to the computer in the building, with the pictures of this café only. Pictures without people would still be pictures; sending them needs another rule, and somebody who may decide it.`,
  );
  D.table(
    s,
    [
      ['', 'Job', 'Place', 'Reason'],
      ...[['Robot', 'A safety device, without radio (E3)'], ['Robot', 'Large data, little work'], ['Building', 'One place knows all robots of the café'], ['Cloud', 'Small data, much work, may be missing'], ['Robot', 'Needed all the time; a copy in the building'], ['Cloud', 'Much work, no hurry, needs many cafés']].map((r, i) => [`**${i + 1}**`, JOBS[i], `**${r[0]}**`, r[1]]),
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.6, 5.0, 1.53, 5.0], fs: 18.5, rowH: [0.52, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  key(s, 'Quick reactions on the robot, coordination in the building, learning far away.', 0.6, 5.95, 12.13, 0.65, 20);

  // ════════════════════════════════════════════════ D4.5
  D.section('D4.5 Finding the slow part', 'D4.5');

  s = opener(
    'D4.5',
    'Find the slow part',
    ['Every developer has an opinion about which part of a program is slow. There is a cheap way to find out who is right: a stop watch.'],
    'About 37 minutes',
    `TOPIC D4.5 (1 min)
Five stages, and pictures wander through them. The magnifying glass is over the widest one. Is this the network? We will see.

The plan: the way of one picture, the time of each stage, what an improvement can bring, and four versions of the same program. Then two different goals: many answers, or fresh answers. At the end: how to report a time so that somebody else can use it.`,
  );
  await D.fit(s, G + 'D4_part2_slide12_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: pictures wander through five stages of different width, a magnifying glass moves over the widest one');

  s = D.slide(
    'Text top',
    'The way of one picture: five stages',
    ['The network is only one part of the program. Before it the picture must be prepared, and after it the answer must be cleaned up.'],
    `THE FIVE STAGES (3 min)
Real pictures from our program, made with the small network (YOLOX-tiny, 416 x 416) and a room picture of 800 x 500 pixels. The measurement on the next slides uses a camera picture of 1,920 x 1,080, and its first version the larger network (YOLOX-s, 640 x 640, 8,400 suggestions).

1 OPEN: the camera delivers a compressed picture (JPEG). It must be unpacked.
2 PREPARE: this network wants exactly 416 x 416 pixels. The picture is made smaller, and the rest is filled with grey.
3 NETWORK: for each of 3,549 places it says "here is a thing of this size and this kind, with this score". The picture shows the 48 boxes with a score above 10. All four pictures come from one run of the network, and picture 2 is exactly what it got.
4 CLEAN UP: several places report the same chair. Keep the box with the highest score, remove the boxes of the same kind that overlap with it, go on with the next one. This is the non-maximum suppression of C3.5.
5 USE: draw, send, steer. In real programs also: write a log, copy pictures, wait for others.

Ask: "Which of the five stages would you write yourself?" Usually 1, 2, 4 and 5. The network comes from the internet, and it was made fast by specialists.`,
  );
  [
    ['1  Open', 'D4_part2_slide10_topic3_st1.jpg', 'Unpack the picture from the camera'],
    ['2  Prepare', 'D4_part2_slide13_topic5_st2.jpg', 'Make it smaller, fill the rest with grey'],
    ['3  Network', 'D4_part2_slide13_topic5_st3.jpg', '3,549 suggestions, here the best 48'],
    ['4  Clean up', 'D4_part2_slide03_opening_st4.jpg', 'Keep one box for each thing'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 2.25, 2.86, 3.3);
    D.txt(s, r[0], { x: x + 0.18, y: 2.32, w: 2.5, h: 0.42, fontSize: 19, bold: true, color: [X.S, X.S, X.A, X.T][i] });
    if (i === 1) D.img(s, A + r[1], x + 0.525, 2.82, 1.8, 1.8, r[2]);
    else D.img(s, A + r[1], x + 0.13, 2.88, 2.6, 1.625, r[2]);
    D.txt(s, r[2], { x: x + 0.18, y: 4.7, w: 2.5, h: 0.75, fontSize: 16 });
  });
  key(s, '**5  Use:** draw the boxes, send them, steer the robot, write a log.', 0.6, 5.75, 12.13, 0.75, 20);
  src(s, 'Pictures: small network (YOLOX-tiny, 416 × 416). The measurement that follows begins with a larger one.');

  s = D.slide(
    'Title only',
    'Guess first: which stage takes longest?',
    null,
    `GUESS (2 min)
Every student divides 100 points among the five stages, on paper. Ask three students for their numbers and write them on the board. The next slide but one shows the measurement.

THE SETTING: our first version, written quickly. Network YOLOX-s with 32 bits and pictures of 640 x 640 pixels, one processor core of a laptop. The code that cleans up looks at one box after the other in Python.

Most people give the network 80 points or more.`,
  );
  ['Open', 'Prepare', 'Network', 'Clean up', 'Use'].forEach((t, i) => {
    const x = 0.6 + i * 2.47;
    D.card(s, x, 1.6, 2.25, 2.6);
    D.dot(s, x + 0.775, 1.85, 0.7, [X.S, X.S, X.A, X.T, X.G][i], String(i + 1), { fs: 22 });
    D.txt(s, t, { x: x + 0.1, y: 2.7, w: 2.05, h: 0.5, fontSize: 21, bold: true, align: 'center' });
    D.txt(s, '?', { x: x + 0.1, y: 3.2, w: 2.05, h: 0.9, fontSize: 44, bold: true, color: X.G, align: 'center' });
  });
  key(s, 'You have **100 points**. Divide them among the five stages: the slower the stage, the more points. Write your numbers down.', 0.6, 4.6, 12.13, 1.1, 22);
  D.txt(s, 'Our first version: YOLOX-s, a network with 9 million weights, on one core of a laptop. The rest was written quickly in Python.', { x: 0.6, y: 5.9, w: 12.1, h: 0.75, fontSize: 18, color: X.G });

  s = D.slide(
    'Text left',
    'Ten lines find the slow part',
    [
      'Note the time after each stage. Add up the differences. Print a table. Such a table is a **profile**.',
      'Leave out the first runs. The program is still loading and reserving memory.',
      '**With a graphics chip** one more line is needed: wait until the chip has finished. The call “run the network” often returns at once, and the time then appears in the wrong stage.',
    ],
    `A STOP WATCH IN PYTHON (3 min)
perf_counter() is a precise clock that never jumps. Call clock("network") directly after the stage "network".

GRAPHICS CHIP: the processor hands over the job and goes on. In PyTorch torch.cuda.synchronize() waits until the chip has finished. Without it, "clean up" looks slow, because it is the first stage that needs the result.

FIRST RUNS: memory is reserved and code is translated. Leave out about 20 runs, and say so.

WALL CLOCK OR PROCESSOR TIME? perf_counter() is the clock on the wall: it also counts the time in which other programs use the processor. process_time() counts only the time in which your program calculates. For finding the slow stage we use the second, for "is the answer in time?" the first.

TOOLS that do more: cProfile and py-spy for Python, the profilers of ONNX Runtime and PyTorch for the inside of the network, tegrastats for load and temperature on a Jetson. Start with the ten lines.`,
  );
  D.code(
    s,
    `import time
spent, t = {}, time.perf_counter()

def clock(stage):       # after each stage
    global t
    now = time.perf_counter()
    spent[stage] = spent.get(stage, 0) + now - t
    t = now

picture = open_jpeg(data)
clock("open")
x = prepare(picture)
clock("prepare")
answer = network(x)
clock("network")        # and so on
print(spent)`,
    5.7, 1.35, 7.03, 4.3, 15,
  );
  key(s, 'Ten lines and one evening save weeks of work at the wrong place.', 5.7, 5.8, 7.03, 0.75);

  const share = V[0].stages[2] / V[0].sum;
  s = D.slide(
    'Text left',
    'The first profile',
    [
      `One picture needs **${r0(V[0].sum)} ms**. That is ${r0(1000 / V[0].sum)} pictures per second.`,
      `The network takes **${pc(share)}** of it.`,
      `The second largest part is our own: the loop in Python that cleans up the boxes needs **${r0(V[0].stages[3])} ms**.`,
      'How near were your 100 points?',
    ],
    `THE MEASUREMENT (2 min)
Laptop with Apple M5 Pro, one core, YOLOX-s with 32 bits, 640 x 640 pixels. 200 runs: the 20 room pictures with the most things, ten times each. The bars are medians of the processor time: ${V[0].stages.join(', ')} ms. They add up to ${r1(V[0].sum)}; the median of the whole runs is ${r1(PL.versions['1 start'].sum)}, because the median of a sum is not exactly the sum of the medians. Eight of ten runs lay between ${r0(V[0].p10)} and ${r0(V[0].p90)} ms.

PROCESSOR TIME counts only the time in which our program calculates. The clock on the wall also counts waiting for other programs. On the same laptop it showed a median of ${r0(PL.wall['1 start'].median)} ms, and one run in a hundred took more than ${r0(PL.wall['1 start'].p99)} ms (load ${r0(PL.wall.load)}). For "how far does the robot drive?" the wall counts: at 1 m/s usually 13 cm, and in one run of a hundred more than 15 cm. These are measurements on a laptop and no limits; a robot computer needs its own.

ANOTHER COMPUTER, ANOTHER PROFILE: on one core of a server (Intel Xeon) the same program needed ${PS['1 start'][0].join(', ')} ms. There the network took ${pc(PS['1 start'][0][2] / PS['1 start'][0].reduce((a, b) => a + b))}. Our laptop is not a robot computer either. So measure on the robot.

WHY IS THE CLEANING SO SLOW? 8,400 suggestions, and for each of them Python looks through 80 kinds of things. That is 672,000 small steps, one after the other, in a slow language.

Ask before you go on: "What would you improve first?" Most say the network. Good. The next slide shows how much that can bring.`,
  );
  bars(s, {
    series: [{ name: 'ms', labels: ['1 Open', '2 Prepare', '3 Network', '4 Clean up', '5 Use'], values: V[0].stages }],
    x: 5.7, y: 1.3, w: 7.03, h: 4.3, cols: [X.A], dir: 'bar', hi: V[0].stages[2] * 1.18, cf: 17, lf: 18, gap: 45,
    title: 'First version: milliseconds for one picture',
    alt: 'Bar chart: time of the five stages of the first version',
  });
  key(s, `On the clock on the wall it is usually ${r0(PL.wall['1 start'].median)} ms. At 1 m/s a robot drives ${r0(PL.wall['1 start'].median / 10)} cm in this time.`, 5.7, 5.7, 7.03, 0.75);
  src(s, LAP + ', 200 runs, medians. Chart: processor time.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The rest does not get faster',
    [
      'You fly to a friend. The flight takes 2 of 6 hours; the rest is bus, waiting and luggage.',
      'With a plane that is twice as fast you save one hour. With a plane that is **infinitely** fast you still need 4 hours.',
      `In our program the rest needs ${r0(V[0].sum - V[0].stages[2])} ms. However fast the network becomes, the whole program becomes at most **${r1(V[0].sum / (V[0].sum - V[0].stages[2]))} times** faster.`,
      'This is **Amdahl’s law**.',
    ],
    `AMDAHL'S LAW, THE IDEA (2 min)
The animation makes the network faster and faster. The orange part disappears, the grey parts stay.

Gene Amdahl wrote this down in 1967, for computers with many processors: the part of a job that cannot be divided limits the whole.

WHAT IT MEANS FOR WORK: start with the largest part, but stop there when it is no longer the largest. After every step measure all stages again.

WHAT IT MEANS FOR ADVERTISING: "Our chip runs networks 20 times faster" can be true, and your program becomes twice as fast.

Ask: "The flight takes 2 of 6 hours. Somebody halves the time for the luggage, from 1 hour to half an hour. How much faster is that?" 6 / 5.5 = 1.09. The network of our cart in the exercise will show the same effect.`,
  );
  await fig(s, G + 'D4_part2_topic5_amdahl.gif', 'Animation: a bar with grey parts and one orange part; the orange part shrinks to nothing and the grey parts stay', {
    key: 'After every improvement look at **all** stages again.',
    src: `${cites('amdahl1967')}. Times: first profile.`,
  });

  s = D.slide(
    'Title only',
    'The same with numbers',
    null,
    `AMDAHL'S LAW, THE FORMULA (3 min)
p is the share of the time that the improved part takes, k says how many times faster it becomes. The speed-up is old time divided by new time.

A WAY WITHOUT THE FORMULA: write down the new times and add them up. For a network that takes 60 of 100 ms and becomes 10 times faster: 40 + 6 = 46 ms, and 100 / 46 = 2.2. This is always allowed and often quicker.

OUR PROGRAM: p = ${V[0].stages[2]} / ${r1(V[0].stages.reduce((a, b) => a + b))} = ${share.toFixed(2)}.

THE TABLE shows how quickly the gain ends: from 10 times to 100 times faster the whole program gains almost nothing.

EXERCISE (1 min): the network takes half of the time and becomes 3 times faster. Answer: 1 / (0.5 + 0.167) = 1.5.`,
  );
  {
    const p = share,
      am = (k) => r1(1 / (1 - p + p / k));
    H.formula(s, 'D4_part2_eq_amd', '**p** is the share of the time that this part takes.\n**k** says how many times faster it becomes.', 0.6, 1.35, 12.13, 1.6, { fs: 30, size: 19 });
    D.table(
      s,
      [
        ['The network becomes …', '2 times faster', '10 times faster', 'infinitely fast'],
        [`Our program, p = ${p.toFixed(2)}`, `${am(2)} times`, `${am(10)} times`, `**${am(1e12)} times**`],
        ['If the network took 90%', '1.8 times', '5.3 times', '**10 times**'],
      ],
      { x: 0.6, y: 3.25, w: 12.13, colW: [4.0, 2.7, 2.7, 2.73], fs: 21, rowH: [0.6, 0.75, 0.75] },
    );
  }
  key(s, 'You can also do it without the formula: write down the new times and add them up. 60 of 100 ms become ten times faster: 40 + 6 = 46 ms.', 0.6, 5.6, 12.13, 1.0, 20);

  s = D.slide(
    'Text left',
    'Four versions of the same program',
    [
      `**1** The first version: ${r0(V[0].sum)} ms.`,
      `**2** A smaller network: ${r0(V[1].sum)} ms. Now our own code needs more time than the network.`,
      `**3** Clean up all boxes in one step: ${r0(V[2].sum)} ms.`,
      `**4** A quicker way to make the picture small: ${r0(V[3].sum)} ms.`,
      `Together ${r1(V[0].sum / V[3].sum)} times faster, on the same computer.`,
    ],
    `FOUR VERSIONS (3 min)
Medians of 200 runs each on one core of our laptop, in mixed order. The sums with the range of eight of ten runs: ${V.map((v) => `${r0(v.sum)} ms (${r0(v.p10)} to ${r0(v.p90)})`).join(', ')}.

STAGES in ms (open, prepare, network, clean up, use)
${V.map((v, i) => `${i + 1}: ${v.stages.join(', ')}`).join('\n')}

THE ORDER WAS NOT PLANNED. After each step we looked at the profile again, and another part had become the interesting one.

WHY DOES PREPARING TAKE LONGER WITH THE SMALL NETWORK? 1,920 pixels become 640: exactly every third one, and the library has a fast way for this. For 416 it needs the slow way: 9.6 instead of 1.5 ms for this step alone. Without a profile one would not expect that.

WHY NOT 8 BITS? Part 1 measured both on two computers. On this laptop the 8-bit version of the small network was slower than the one with 32 bits. Here again: ${r0(PL.versions['x smaller network with 8 bits'].sum)} ms for the whole program instead of ${r0(V[3].sum)}. On the server 8 bits were faster, and the same four steps went from ${r0(PS['1 start'][0].reduce((a, b) => a + b))} to ${r0(PS['4 shrink first'][0].reduce((a, b) => a + b))} ms. Measure first, then choose the bits.

WITH THE LARGE NETWORK and only our own code improved, the program needs ${r0(PL.versions['y only the code, network s'].sum)} ms.`,
  );
  bars(s, {
    series: ['Open', 'Prepare', 'Network', 'Clean up', 'Use'].map((n, j) => ({ name: n, labels: ['Version 1', 'Version 2', 'Version 3', 'Version 4'], values: V.map((v) => v.stages[j]) })),
    x: 5.7, y: 2.05, w: 7.03, h: 3.6, cols: ['9FB1BE', HX.p, HX.a, HX.t, '5F6E7B'], stack: true, vals: false, gap: 45, cf: 16,
    alt: 'Stacked bar chart: time of the stages in four versions of the program',
  });
  D.txt(s, 'Milliseconds for one picture, all stages together', { x: 5.7, y: 1.28, w: 7.03, h: 0.32, fontSize: 14, align: 'center' });
  V.forEach((v, i) => D.txt(s, r0(v.sum) + ' ms', { x: 5.88 + i * 1.69, y: 1.68, w: 1.6, h: 0.35, fontSize: 18, bold: true, align: 'center' }));
  key(s, 'Two of the three improvements were in **our own code**.', 5.7, 5.72, 7.03, 0.75);
  src(s, LAP + ', processor time, 200 runs per version, medians.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'What we changed, and what it cost',
    null,
    `THE THREE CHANGES (2 min)
1 SMALLER NETWORK: YOLOX-tiny instead of YOLOX-s. It finds less. In the 40 test pictures of C3 with 150 things, the large one found 107 and the small one 95. For the waiter robot this may be enough or not; the café has to decide, not the programmer.

2 ALL BOXES AT ONCE: the first version asked for each of thousands of suggestions "is your score high enough?", one after the other, in Python. The new version compares the whole list with the limit in one step (NumPy) and looks only at the few that remain. The answers are the same.

3 SHRINKING: here we changed two things at once, and only a second measurement showed which one counts. The first version converted all pixels to decimal numbers and then took the mean of all pixels that fall on one new pixel. The new version takes the mean of only 4 neighbours, and converts afterwards. The four combinations, in ms (a second measurement, while more programs were running):
decimal first, mean of all: ${PL.shrink['decimal first, mean of all pixels'].ms}; small first, mean of all: ${PL.shrink['small first, mean of all pixels'].ms}; decimal first, 4 neighbours: ${PL.shrink['decimal first, 4 neighbours'].ms}; small first, 4 neighbours: ${PL.shrink['small first, 4 neighbours'].ms}.
So the 4 neighbours bring most of the gain. The order alone brings little, but together with the 4 neighbours it brings another factor of 6.
THE COST: in our 300 random views the network finds ${PL.shrink['small first, 4 neighbours'].found} instead of ${PL.shrink['decimal first, mean of all pixels'].found} of 1,139 things, with ${PL.shrink['small first, 4 neighbours'].wrong} instead of ${PL.shrink['decimal first, mean of all pixels'].wrong} wrong boxes (only chairs, tables and plants are counted).

A RULE FOR CODE: do the work that makes the data small as early as possible. A RULE FOR MEASURING: change one thing at a time. We did not, and needed another measurement.`,
  );
  D.table(
    s,
    [
      ['Change', 'Before', 'After', 'What it cost'],
      ['**A smaller network**', `${r0(V[0].stages[2])} ms`, `${r0(V[1].stages[2])} ms`, 'It finds less: 95 instead of 107 of 150 things'],
      ['**All boxes in one step**', `${r0(V[1].stages[3])} ms`, `${r1(V[2].stages[3])} ms`, 'Nothing. The same boxes come out'],
      ['**A quicker way to shrink**', `${r0(V[2].stages[1])} ms`, `${r1(V[3].stages[1])} ms`, `It finds ${PL.shrink['small first, 4 neighbours'].found} instead of ${PL.shrink['decimal first, mean of all pixels'].found} of 1,139 things`],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.8, 1.5, 1.5, 5.33], fs: 20, rowH: [0.6, 0.95, 0.95, 0.95] },
  );
  key(s, 'In the last line we changed **two things** at once, so we had to measure again.', 0.6, 5.2, 5.95, 1.2, 21);
  key(s, 'Write down what each step costs. “Faster” alone is half a result.', 6.78, 5.2, 5.95, 1.2, 21);
  src(s, LAP + ', stage times from the four versions. Things found: 40 pictures (line 1) and 300 pictures (line 3).');

  s = D.slide(
    'Text left',
    'Many answers, or fresh answers?',
    [
      'Above, one program does everything in turn: 10 + 25 + 10 ms. A new picture starts every 45 ms.',
      'Below, camera, network and steering work **at the same time**, each on another picture. An answer comes every 25 ms.',
      '**Throughput** is the number of answers per second. It grows from 22 to 40.',
      '**Latency** is the age of an answer. It stays 45 ms.',
    ],
    `THROUGHPUT AND LATENCY (3 min)
The numbers on the blocks are the pictures. Follow picture 3 with your finger: it still needs 10 + 25 + 10 ms.

A LAUNDRY: washing machine 60 minutes, dryer 60 minutes. With both you finish one load per hour. But your shirt still needs two hours.

WHICH ONE DO YOU NEED? For counting guests in recorded videos: throughput. For braking: latency.

ADVERTISING: "200 pictures per second" can mean that 16 pictures are collected first and calculated together. At 30 pictures per second the first one waits half a second for the sixteenth. Ask for the latency of a single picture.

IS IT WORTH THE WORK? Only if the stages run on different devices or on different cores. In Go deeper we measured it for our program.

Ask: "Can throughput be high and latency terrible at the same time?" Yes. The next slide shows it.`,
  );
  await fig(s, G + 'D4_part2_slide17_topic5_pipe.gif', 'Animation: above, three stages one after the other give 4 answers in 200 ms; below, at the same time, 7 answers', {
    key: 'A laundry with two machines washes more. Your shirt is not ready earlier.',
    src: 'Calculated example: 10, 25 and 10 ms.',
  });
  D.deeper(s, 'D4.G16', 'Does a pipeline pay?');

  s = D.slide(
    'Text left',
    'A little too slow, every second',
    [
      'The camera makes 30 pictures per second. The network manages **25**. The other 5 wait in a queue.',
      'After one minute 300 pictures are waiting. The robot now sees a picture that is **10 seconds old**.',
      'On the screen everything looks smooth: 25 good pictures per second. In a test of ten seconds the delay is under two seconds and easy to miss.',
      'Below, the robot throws old pictures away.',
    ],
    `THE QUEUE (3 min)
BELOW: the picture is between 0.04 and 0.07 seconds old when its answer is ready: 0.04 for the calculation, and up to 0.03 because the newest picture has already waited a little.

CALCULATION: after 60 s the camera has made 1,800 pictures, and the network has used 1,500. Number 1,500 was taken after 50 s. It is 10 s old. The delay grows by one sixth of a second every second.

ASK before you start the animation: "The network is 17% too slow. How late is the robot after one minute?" Few people say ten seconds.

WHERE SUCH QUEUES HIDE: in the driver of the camera, in the video coder, in ROS 2 (depth of the queue, C1.3), in the network connection. OpenCV keeps some pictures of a camera by itself.

OUR WAITER: the guest who stands in the way now stood somewhere else ten seconds ago.

LINK TO C1: "Old data are more dangerous than missing data."

THE OPPOSITE CASE: a program that counts guests in recorded pictures wants all of them and may be late. There the long queue is right.`,
  );
  await fig(s, G + 'D4_part2_slide18_topic5_queue.gif', 'Animation over one minute: above, the robot reacts to a picture that becomes older and older, up to 10 seconds; below, to a picture 0.04 to 0.07 seconds old', {
    key: 'If the queue may grow, **a little** too slow becomes **very** late.',
    src: 'Calculated: camera 30, network 25 pictures per second.',
  });
  D.deeper(s, 'D4.G12', 'Waiting lines');

  s = D.slide(
    'Title only',
    'Keep only the newest picture, and print its age',
    null,
    `TWO HABITS (2 min)
A QUEUE WITH ONE PLACE: deque(maxlen=1) throws the old picture away when a new one comes. In ROS 2 the same is a queue depth of 1 (C1.3).

WHAT DO WE LOSE? In our example 5 of 30 pictures per second are never looked at. That is no problem, because the next one comes 33 ms later and shows almost the same.

NO PICTURE, NO DRIVING: a program that waits for the next picture and does nothing else lets the robot drive on with its last command when the camera fails. So the loop also looks at the clock. After 0.15 s without a fresh picture it brakes. (0.15 s is the limit of our waiter: 7.5 cm at 0.5 m/s. In this example the age is normally 0.04 to 0.07 s.) Before the first picture the robot brakes, too.

WHAT THIS LOOP CANNOT DO: if network() hangs, the loop hangs, too, and nobody brakes. Therefore the chip at the motors has a time limit of its own, a watchdog: no new command, no driving (C1.6). And all of this is ordinary software. It protects the robot and the chairs. It does not protect people (E3).

PRINT THE AGE: every picture gets a time stamp when it is taken. When its answer is ready, the program subtracts: now minus time stamp. In a real log one line for each second is enough. If the number grows, there is a queue somewhere. The clocks of the two computers must agree if camera and robot are different devices (A3.6).

WHO SHOULD DO THAT? Every program that acts on a picture. In the exercise the age stands on the board of the cart.

STUDENTS OF COMPUTER SCIENCE learn never to lose data. For a robot that moves, yesterday's position is worth nothing.`,
  );
  D.code(
    s,
    `from collections import deque
from time import monotonic as now, sleep
newest = deque(maxlen=1)      # a queue with one place
taken_at = float("-inf")      # no picture yet

def camera_has_a_picture(picture, time_stamp):
    newest.append((picture, time_stamp))

while driving():
    if newest:
        picture, taken_at = newest.pop()
        command = network(picture)
        print("age:", now() - taken_at)
    if now() - taken_at < 0.15:
        steer(command)
    else:
        brake()               # no fresh picture
    sleep(0.005)`,
    0.6, 1.35, 7.7, 4.35, 14,
  );
  key(s, '**maxlen=1**: when a new picture comes, the old one disappears.', 8.5, 1.35, 4.23, 1.2, 19);
  key(s, '**now() − taken_at** is the age of the picture. If it grows, there is a queue somewhere.', 8.5, 2.7, 4.23, 1.45, 19);
  key(s, '**No fresh picture for 0.15 s: brake.** Never drive on with the last command.', 8.5, 4.3, 4.23, 1.4, 19);
  key(s, 'For driving: only the newest picture. For counting guests in a recorded film: all pictures.', 0.6, 5.85, 12.13, 0.75, 20);

  s = D.slide(
    'Text left',
    'One number is not enough',
    [
      '“Our detector needs 14 milliseconds.” Always?',
      `We ran the same network on the same picture **2,000 times** on our laptop, while other programs were running.`,
      `Half of the runs were faster than **${r0(SP.median)} ms**. 99 of 100 stayed below **${r0(SP.p99)} ms**, and the slowest needed **${r0(SP.worst)} ms**.`,
      'So give at least two values: the median, and the value that 99 of 100 runs do not exceed.',
    ],
    `THE SPREAD (3 min)
The clock on the wall, YOLOX-tiny with 32 bits, one thread, Apple M5 Pro. Best ${SP.best} ms, median ${SP.median}, 90 of 100 below ${SP.p90}, 99 of 100 below ${SP.p99}, slowest ${SP.worst}. The average is ${PL.spread.mean} ms. The load of the laptop during the test was ${r1(PL.spread.load)} (that many programs wanted to calculate, for 18 cores).

THE SAME ON A SHARED SERVER (Intel Xeon, 600 runs, YOLOX-tiny with 8 bits): median ${r0(PS.wall[0])} ms, 99 of 100 below ${r0(PS.wall[2])}, slowest ${r0(PS.wall[3])}.

WHY? Other programs use the processor, the memory and the cache. The chip changes its clock. A warm chip becomes slower.

THE NAME for "99 of 100 are below" is the 99th percentile, written p99.

WHICH VALUE IS IMPORTANT? For the electricity bill the average. For a guest who waits the median. For braking the slowest one, and a measurement shows only the slowest so far (D4.4).

DO IT YOURSELF: time 1,000 calls of any function and sort the list. Number 990 is the value that 99 of 100 do not exceed. (Exactly in the middle lie numbers 500 and 501; with so many values it makes no difference.)`,
  );
  await fig(s, A + 'D4_part2_topic5_spread.png', 'Distribution of 2,000 run times: most near the median, a long tail to the right', {
    key: 'Sort 1,000 measured times. Number 500 is the median, number 990 the p99.',
    src: LAP + ', YOLOX-tiny, 2,000 runs, clock on the wall.',
  });
  D.deeper(s, 'D4.G12', 'Rare slow answers');

  s = D.slide(
    'Title only',
    'What belongs to a measured time',
    null,
    `HOW TO REPORT A TIME (2 min)
Let the students find what is missing in the sentence "Our detector needs 14 ms". Everything.

THE GOOD SENTENCE: "YOLOX-tiny, 416 x 416 pixels, 32 bits, ONNX Runtime, only the network, on one core of an Apple M5 Pro: median ${r0(SP.median)} ms, 99 of 100 runs below ${r0(SP.p99)} ms, 2,000 runs, other programs running."

WARM: a robot computer in a closed housing gets hot. Many chips then lower their clock. A Raspberry Pi 5, for example, begins at 80 degrees. Test for 20 minutes with the lid closed, not for 20 seconds on the desk.

POWER MODE: a Jetson has several. The same board can be twice as fast with twice the power.

BUSY OR QUIET: when many other programs were running, the first version of our program needed 146 ms on the same laptop, not 109. The network suffered most (98 instead of 65 ms). So say what else was running.

This is the list that we use for the numbers of this course. If you find a number here without one of the five points, tell us.`,
  );
  rows(
    s,
    [
      ['Which computer?', 'Name of the chip, how many cores, power mode', X.S],
      ['Which part?', 'Only the network, or the whole way from the camera to the wheel', X.A],
      ['How often?', 'The number of runs, without the first ones', X.T],
      ['How even?', 'The median **and** the value that 99 of 100 runs do not exceed', HX.k],
      ['How warm?', '20 minutes in the closed housing. A hot chip slows itself down', DAMB],
    ],
    0.6, 1.4, 12.13, 0.82, 0.1, 3.1, { f1: 21, f2: 19.5 },
  );
  key(s, `“YOLOX-tiny, only the network, one core of an Apple M5 Pro, 2,000 runs: median ${r0(SP.median)} ms, 99 of 100 below ${r0(SP.p99)} ms.”`, 0.6, 6.0, 12.13, 0.65, 18);
  src(s, `Clock of a hot chip: ${cites('rpi_thermal')}.`);
  D.deeper(s, 'D4.G14', 'Times on a robot computer');

  const SZ = WA.size,
    sz = Object.keys(SZ);
  s = D.slide(
    'Text left',
    'How many pixels are enough?',
    [
      'A picture with half the width has a quarter of the pixels. So the network needs about a quarter of the time.',
      'We gave the same network pictures of six sizes and counted what it found in 300 random views of our room.',
      `From 160 to 320 pixels it finds more and more. After that the number hardly grows, and with 640 pixels it is **lower** again, for ${r0(SZ[640].ms / SZ[320].ms)} times the time.`,
    ],
    `PICTURE SIZE (3 min)
${sz.map((k) => `${k} pixels: ${SZ[k].ms} ms, found ${SZ[k].found} of ${SZ[k].things}, wrong boxes ${SZ[k].wrong}`).join('\n')}
YOLOX-tiny, 32 bits, one core of our laptop, median of 300 runs. 300 random places of the camera in one computer-made room, 1,139 things.

WHY FEWER AGAIN WITH 640? We do not know for sure. A guess: a near chair becomes larger than most chairs in the training pictures. The makers trained this network with pictures of 320 to 640 pixels, so 640 is at the edge.

THE RESULT IS FOR THIS NETWORK AND THIS ROOM. In a large hall with small things far away, more pixels help longer. The method is what you take with you: your own pictures, a table with time and quality, and the smallest size that is good enough.

FOR THE WAITER: 224 pixels need about a third of the time of 416 and find ${r0((100 * SZ[224].found) / SZ[416].found)}% as many things. Tables and distant chairs are lost first (Go deeper).`,
  );
  bars(s, {
    series: [{ name: 'ms', labels: sz, values: sz.map((k) => SZ[k].ms) }],
    x: 5.7, y: 1.3, w: 3.45, h: 4.2, cols: [X.A], hi: SZ[640].ms * 1.15, gap: 35, title: 'Milliseconds', alt: 'Bar chart: time of the network for six picture sizes',
  });
  bars(s, {
    series: [{ name: '%', labels: sz, values: sz.map((k) => (100 * SZ[k].found) / SZ[k].things) }],
    x: 9.28, y: 1.3, w: 3.45, h: 4.2, cols: [X.S], hi: 100, gap: 35, title: 'Things found, in %', alt: 'Bar chart: share of things found for six picture sizes',
  });
  D.txt(s, 'Width and height of the picture in pixels', { x: 5.7, y: 5.48, w: 7.03, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
  key(s, 'Take the smallest picture that is good enough. Test it with your own pictures.', 5.7, 5.82, 7.03, 0.68, 17);
  src(s, LAP + ', YOLOX-tiny; 300 views of one room.', 5.7, 6.55, 7.03);
  D.deeper(s, 'D4.G15', 'Who loses with which size?');

  // ════════════════════════════════════════════════ D4.6
  D.section('D4.6 A thousand robots', 'D4.6');

  s = opener(
    'D4.6',
    'A thousand robots',
    ['One robot you can watch. A thousand robots must tell you how they are. What do they say, and what do they not notice themselves?'],
    'About 29 minutes',
    `TOPIC D4.6 (1 min)
Every dot is a robot. The new version reaches one after the other. One of them turns orange.

The plan: why rare faults become daily, how a new version reaches a thousand robots without stopping them all, what a robot reports, and how we notice that it sees less than yesterday.

The first two points continue E4 (versions, two places for an update). What to do with the failures is lecture D5. How to keep strangers out is lecture E6.`,
  );
  await D.fit(s, G + 'D4_part2_slide22_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a new version spreads over a field of robots, one of them turns orange');

  s = D.slide(
    'Title only',
    'What is rare for one robot happens every day in the fleet',
    null,
    `RARE BECOMES DAILY (2 min)
CALCULATION, invented rates: a robot fails once in 1,000 hours of work and works 10 hours per day. One robot: once in 100 days. A thousand robots: 1,000 x 10 / 1,000 = 10 failures per day.

THE SAME FOR PICTURES: 30 pictures per second for 10 hours are 1,080,000 per robot and day. In the fleet it is about one billion. A situation that occurs once in a million pictures occurs a thousand times per day.

WHAT FOLLOWS: with ten robots you repair, with a thousand you need a workshop, spare parts and a plan for Sunday. And nobody can drive to a robot just to look what is wrong.

THIS IS ALSO GOOD NEWS: ten failures per day are ten chances to learn. A developer with one robot waits 100 days for the next one. D5 uses this.

Ask: "How often does the lift in this building fail? How many lifts does the maker have to look after?"`,
  );
  [
    ['One robot', 'fails once in 1,000 hours of work. At 10 hours per day that is', 'once in 100 days', X.S],
    ['A thousand robots', 'work 10,000 hours per day. With the same quality that is', '10 failures per day', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.4, 5.95, 2.9);
    D.txt(s, r[0], { x: x + 0.3, y: 1.55, w: 5.35, h: 0.55, fontSize: 24, bold: true });
    D.txt(s, r[1], { x: x + 0.3, y: 2.15, w: 5.35, h: 0.95, fontSize: 20 });
    D.txt(s, r[2], { x: x + 0.3, y: 3.2, w: 5.35, h: 0.85, fontSize: 36, bold: true, color: r[3], valign: 'middle' });
  });
  key(s, 'The robots together take about **one billion pictures per day**. What happens once in a million pictures happens a thousand times.', 0.6, 4.55, 12.13, 1.0, 21);
  D.txt(s, 'So the robots need three things from us: a safe way to get a new version, a way to report, and somebody who looks at the reports.', { x: 0.6, y: 5.8, w: 12.1, h: 0.75, fontSize: 19 });
  src(s, 'Example rates: one failure in 1,000 hours, 10 hours per day, 30 pictures per second.');

  s = D.slide(
    'Text left',
    'Every update needs a way back',
    [
      'The battery is empty in the middle of the installation. Version 8 does not start. The new network sees nothing. With a thousand robots all of this will happen.',
      'So the robot keeps **two places** for its software. The old version stays in A while the new one goes to B (E4.6).',
      'After the start, version 8 checks itself: does the camera deliver pictures? Does the network find the chair in a **stored test picture**?',
    ],
    `TWO PLACES, A AND B (3 min)
E4.6 explains the two places. New here: the network is part of the version, and the self-test contains a picture with a known answer.

THE IMPORTANT POINT: the way back needs no help from the new version. Version 8 must say "all is well" within two minutes. Silence means: go back. A program that is broken cannot report that it is broken.

ONE VERSION = everything that belongs together: program, settings, network, the scales of the network if it has 8 bits (D4.2). Exchange all of it or nothing.

WHAT THE SELF-TEST FINDS: wrong file, missing driver, a network that is blind after the conversion (part 1). What it does not find: a network that is a little worse. For this we need the waves and the signals on the next slides.

WHEN TO INSTALL: when the robot stands at its charger and the café is closed. During the installation and the self-test it does not drive.

TOOLS: RAUC, SWUpdate and Mender are open programs that work with two places. They can also check who made the update; this is part of lecture E6.

YOUR TELEPHONE: many telephones do the same during the night.`,
  );
  await fig(s, G + 'D4_part2_topic6_ab.gif', 'Animation: a new version is loaded into place B, does not report in time, and the robot returns to place A', {
    key: 'Silence means “go back”. A broken program cannot report that it is broken.',
    src: `Tools with two places: ${cites('rauc', 'swupdate', 'mender')}.`,
  });

  s = D.slide(
    'Text left',
    'In waves, not all at once',
    [
      'A new version has a hidden fault. It hits **3 robots in 100**, for example those with an older camera.',
      'All at once: the next morning about **30** robots stand still.',
      'In waves of 10, 100 and 890: if a robot of one wave stands still, the next wave does not start. On average **3.4** robots are hit.',
      'This is a **staged rollout** (E4.6).',
    ],
    `A STAGED ROLLOUT (3 min)
The animation shows one simulated release. We chose it because it shows the usual case: the second wave finds the fault. By chance the ten robots of the first wave were fine, and three of the next hundred failed.

THE AVERAGE: 1,000 x 0.03 = 30 without waves. With waves: 10 x 0.03 = 0.3 in the first wave; with 74% probability the first wave sees nothing, then 100 x 0.03 = 3 follow; only with 3.5% the third wave starts. Together 3.4. In 20,000 simulated releases it was 3.5.

WHICH ROBOTS COME FIRST? Different ones: old and new cameras, bright and dark cafés. Ten robots of the same type in the same city do not find a fault of another type.

WAVES DO NOT REPLACE TESTS. A version first passes all tests of the maker; the waves find what is left. The fault of our example makes robots stand still. A fault that makes a robot drive wrongly must not be able to hurt anybody in any wave. So the protection of people does not depend on this software (E3), and an update does not touch it.

HOW LONG TO WAIT? As long as it takes to see the fault. If the memory fills slowly, one day is not enough.

THE COST is time: an urgent repair also takes three waves. A team needs a rule for that before it is urgent.

Ask: "Would you like your robot to be in the first wave?" Some companies ask for volunteers.`,
  );
  await fig(s, G + 'D4_part2_topic6_waves.gif', 'Animation: left a new version reaches 1,000 robots at once and 30 stand still; right it stops after 110 robots and 3 stand still', {
    key: '30 robots or 3 robots. The fault is the same.',
    src: 'One typical simulated release. Averages: calculated and checked with 20,000 simulations.',
  });
  D.deeper(s, 'D4.G17', 'Statistics of a release');

  s = D.slide(
    'Title only',
    'How many robots must try it first?',
    null,
    `THE RULE OF THREE (3 min)
If a fault hits a share p of the robots, a group of about 3 / p robots shows it at least once in 95 of 100 releases. Exact values: 29, 99, 299 and 2,995.

You know the rule from E3 in the other direction: after 300 tests without a failure the failure rate is probably below 1 in 100.

IN OUR WAVES: 10 + 100 = 110 robots find a fault of 3 in 100 with 96.5% probability, a fault of 1 in 100 with 67%, and one of 1 in 1,000 with only 10%.

THE LAST LINE IS THE POINT: a fault that hits 1 robot in 1,000 is seldom found early. The first 110 robots show it in only 10 of 100 releases. When all 1,000 have the new version, it has appeared in 63 of 100 releases, and in the other 37 no robot of this fleet has it. So you need the way back, and somebody who reads the reports.

THE RULE ASSUMES that the robots fail independently of each other, each with the same probability.

EXERCISE (1 min): a fault hits 2 robots in 100. How many robots do you need? 3 / 0.02 = 150 (exactly 149).`,
  );
  D.table(
    s,
    [
      ['The fault hits', 'Robots in the first groups', 'With 1,000 robots?'],
      ['1 robot in 10', 'about 30', 'easy'],
      ['3 robots in 100', 'about 100', 'the second wave finds it'],
      ['1 robot in 100', 'about 300', 'a third of the fleet'],
      ['1 robot in 1,000', 'about 3,000', '**more than the whole fleet**'],
    ],
    { x: 0.6, y: 1.35, w: 7.9, colW: [2.5, 2.5, 2.9], fs: 19, rowH: [0.75, 0.75, 0.75, 0.75, 0.75] },
  );
  D.card(s, 8.75, 1.35, 3.98, 3.75);
  D.txt(s, 'Rule', { x: 9.0, y: 1.5, w: 3.5, h: 0.45, fontSize: 19, bold: true, color: X.T });
  D.txt(s, '3 / p', { x: 9.0, y: 1.95, w: 3.5, h: 1.0, fontSize: 48, bold: true, color: X.T, valign: 'middle' });
  D.txt(s, 'robots show a fault that hits the share p, in 95 of 100 releases.', { x: 9.0, y: 3.0, w: 3.5, h: 1.0, fontSize: 17 });
  D.txt(s, '3 / 0.03 = 100', { x: 9.0, y: 4.15, w: 3.5, h: 0.6, fontSize: 24, bold: true });
  key(s, 'The first groups seldom show a very rare fault. That is why every update needs a way back.', 0.6, 5.5, 12.13, 0.95, 21);
  src(s, 'Calculated: 1 − (1 − p)ⁿ ≥ 0.95. The same rule backwards: E3.');
  D.deeper(s, 'D4.G17', 'Statistics of a release');

  s = D.slide(
    'Title only',
    'What does a robot send home?',
    null,
    `TELEMETRY (3 min)
Telemetry means: measuring from far away.

EXAMPLE VALUES for 1,000 robots and a day of 10 hours
Sign of life: once per minute 200 bytes (battery, temperature, version, "age of the picture") = 0.12 GB.
Report: 100 jobs per robot and day, 1,000 bytes each (start, goal, time, how often the stop was used) = 0.1 GB.
Event: 10 per day in the fleet, 75 MB each (next slide) = 0.75 GB.
Permanent video for comparison: 10 Mbit/s for 10 hours and 1,000 robots = 45,000 GB. Nobody can look at 10,000 hours of video per day.

MISSING MESSAGES are messages, too. If the sign of life stops, the robot has no power, no radio or a crashed computer. You know this heartbeat from C1.8.

AVERAGES HIDE FAULTS: send the slowest value of the last minute, not only the mean (D4.4, D4.5).

PEOPLE: places and times of a robot are also places and times of guests and staff. For every value ask: which decision needs it? E6 continues here.`,
  );
  D.table(
    s,
    [
      ['Message', 'When', 'What is in it', 'The whole fleet, per day'],
      ['**Sign of life**', 'Every minute', 'Battery, temperature, version, slowest answer', '0.12 GB'],
      ['**Report**', 'After every job', 'From, to, how long, how often stopped', '0.1 GB'],
      ['**Event**', 'Collision, stop button, call for help', 'The last minute with pictures', '0.75 GB'],
      ['All pictures, for comparison', 'Always', 'Everything', '**45,000 GB**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 2.9, 4.13, 2.4], fs: 18.5, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  key(s, 'Send little, but send it always. **A missing sign of life is also a message**, often the most important one.', 0.6, 5.55, 12.13, 0.95, 21);
  src(s, 'Example for 1,000 robots and 10 hours: 200 bytes per minute; 100 reports of 1,000 bytes; ten events of 75 MB; video with 10 Mbit/s.');

  s = D.slide(
    'Text left',
    'The last minute is always on board',
    [
      'When a robot hits a chair you want to see what happened **before**. But storing every evening would be far too much.',
      'So the robot keeps only the last 60 seconds. New pictures replace the oldest ones, as in a ring.',
      'If something happens, it goes on for 20 seconds and then stops writing. Forty seconds before and twenty after are saved and sent.',
    ],
    `A RING MEMORY (2 min)
The ring has 30 places of two seconds each. The hand shows where the robot writes. The orange piece is the moment of the event.

SIZE: ten pictures per second with 100 kB each are 60 MB per minute; with the other sensors about 75 MB (example).

FLIGHT RECORDERS and cameras in cars work in the same way. E4.4 uses the ring for one robot on the test track; here it saves the radio of a whole fleet.

WHO PRESSES THE BUTTON? A person who takes the robot away by hand, a hard stop, a guest who presses "help". These moments are the most useful pictures for learning (D5).

PEOPLE IN THE PICTURES: decide before the first evening how long the pieces are kept and who may open them.

Ask: "Which events would you choose for the waiter robot?" Good ones: a glass falls (acceleration), the robot waits longer than one minute, the small and the large network disagree.`,
  );
  await fig(s, G + 'D4_part2_topic6_ring.gif', 'Animation: a ring with 30 pieces; new pieces replace old ones; after an event the writing stops and the minute is sent', {
    key: 'The robot stores always and sends seldom.',
    src: 'Example: 60 seconds, 75 MB.',
  });

  s = D.slide(
    'Text left',
    'The network stays the same, its pictures change',
    [
      'Six months later the software is still the same. But the robot can see less than on its first day:',
      '**The camera changes.** It gets out of focus, or somebody touches the lens.',
      '**The world changes.** Other lamps, new chairs, a Christmas tree. Experts say **distribution shift** (C3.5).',
      'And **after an update** there is a third possible reason: the new version is a little worse, and the self-test did not see it.',
    ],
    `TWO REASONS, AND A THIRD AFTER AN UPDATE (2 min)
The four pictures show the same view of our room, with real answers of the network. Count with the class what is missing.

NOTICE that dirt and evening light look bad to us, but the network copes well with them here. And the slightly soft picture on the top right, which many people would accept, costs three of four things. Our eyes are no good judge.

This is computer graphics. A real camera in the dark has more noise and longer exposure; the result can be different.

ASK FIRST: was there an update? If the software is still the same, look at the camera and at the world. Only after an update the version can be the reason, too. The three reasons need three different answers: clean or replace the camera, train with new pictures (D5), or go back to the old version.

Ask: "How does the robot notice that the top right happens to it?" The class should find: it does not see a missing box. The next slides test some ideas.`,
  );
  await fig(s, A + 'D4_part2_topic6_views.jpg', 'The same view four times: clean lens 4 of 4 things found, out of focus 1, dirty lens 4, evening light 3', {
    src: 'YOLOX-tiny in a computer-made room. A vase is not counted: it is part of the plant.',
  });

  const BL = Object.fromEntries(WA.blur),
    WB = WA.which_boxes;
  const kc = (c, n) => r0((100 * WA.changed_by_kind[c][n][0]) / WA.changed_by_kind[c][n][1]),
    kp = (c) => kc(c, 'potted plant');
  s = D.slide(
    'Title only',
    'Guess first: the camera slowly gets out of focus',
    null,
    `GUESS (1 min)
Every student draws three lines on paper: from "sharp" to "very blurred", for each of the three numbers. Which one falls first? Which one falls last?

A robot can calculate the last two itself, without knowing the truth. The first one we can calculate only because we made the room and know where every chair stands.

Most people expect that the mean score falls together with the number of things found: "if it sees badly, it will be less sure".`,
  );
  [
    ['Things really found', 'Of 100 chairs, tables and plants: how many get a correct box?', 'Only we know this', X.A],
    ['Mean score', 'The average of the numbers beside the boxes', 'The robot can calculate it', X.T],
    ['Sharpness', 'How strongly neighbouring pixels differ', 'The robot can calculate it', HX.k],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.45, 3.89, 3.35);
    D.txt(s, r[0], { x: x + 0.25, y: 1.6, w: 3.4, h: 0.55, fontSize: 23, bold: true, color: r[3] });
    D.txt(s, r[1], { x: x + 0.25, y: 2.2, w: 3.4, h: 1.0, fontSize: 18.5 });
    D.txt(s, r[2], { x: x + 0.25, y: 3.2, w: 3.4, h: 0.4, fontSize: 16, color: X.G });
    D.line(s, x + 0.45, 4.5, x + 3.45, 4.5, { w: 1.5, color: X.G });
    D.line(s, x + 0.45, 3.75, x + 0.45, 4.5, { w: 1.5, color: X.G });
    D.txt(s, '?', { x: x + 1.5, y: 3.72, w: 0.9, h: 0.7, fontSize: 34, bold: true, color: X.G, align: 'center', valign: 'middle' });
  });
  key(s, 'Draw three lines: from a sharp picture on the left to a very blurred one on the right. **Which number falls first? Which falls last?**', 0.6, 5.1, 12.13, 1.2, 22);

  s = D.slide(
    'Text left',
    'It finds less, and its score stays high',
    [
      `With a blur of 6 pixels the detector finds **${pc(BL[6].found / BL[6].things)}** of the things instead of ${pc(BL[0].found / BL[0].things)}: ${pc(1 - BL[6].found / BL[0].found)} fewer. Of its boxes for chairs, tables and plants one in ${r0((BL[6].found + BL[6].wrong) / BL[6].wrong)} is wrong, before it was one in ${r0((BL[0].found + BL[0].wrong) / BL[0].wrong)}.`,
      `Its mean score is still **${r0(100 * BL[6].score)}**, against ${r0(100 * BL[0].score)} before.`,
      'The average contains only the boxes that are there. **What is missing does not lower it**, and wrong boxes have a score, too.',
      'The sharpness fell by 95% much earlier, at a blur of one pixel.',
    ],
    `THE RESULT (3 min)
300 random views of the room with 1,139 things, YOLOX-tiny, score above 30.
Blur in pixels: found, wrong boxes (chairs, tables and plants), mean score and boxes per picture (all kinds)
${WA.blur.map(([k, o]) => `${k}: ${pc(o.found / o.things)}, ${o.wrong}, ${r0(100 * o.score)}, ${o.boxes.toFixed(1)}`).join('\n')}

WHICH BOXES? "Right" and "wrong" are counted only for chairs, tables and plants, because only their true places are known: ${WB.clean.three_kinds} boxes in the sharp pictures and ${WB['blur 6'].three_kinds} with a blur of 6. The mean score and the number of boxes use the boxes of all kinds, also cups and televisions (${WB.clean.all_boxes} and ${WB['blur 6'].all_boxes}), because the robot does not know which ones are right. With the three kinds alone the mean score falls from ${r0(WB.clean.mean_score_three_kinds)} to ${r0(WB['blur 6'].mean_score_three_kinds)}: the same result.

HOW SURE IS THIS? If you take only 40 of the views, the share at blur 0 lies between 59 and 70%, and at blur 6 between 39 and 51% (95 of 100 random choices). The difference is much larger than this luck.

A LITTLE BLUR EVEN HELPS here: 1 to 3 pixels give a few more things. Computer graphics is sharper than any camera, and the network has learned from photos.

"BLUR OF 6 PIXELS" is the width of the bell curve with which we mixed neighbouring pixels, in a picture with 800 pixels.

THE LOSS IS UNEVEN: with a blur of 6 pixels chairs fall from ${kc('clean', 'chair')} to ${kc('blur 6', 'chair')}%, tables from ${kc('clean', 'dining table')} to ${kc('blur 6', 'dining table')}%.

A PERSON in fog reports only what he sees: "Two cars, quite sure." The third car is not in the sentence.

Ask: "So is the sharpness the better number?" It fell while everything was still fine. The next slide compares.`,
  );
  await fig(s, G + 'D4_part2_topic6_blur.gif', 'Animation: a room picture becomes blurred; three bars show things found, mean score and sharpness', {
    key: 'A detector does not report what it has missed.',
    src: 'Own test: 300 random views of a computer-made room, YOLOX-tiny.',
  });

  s = D.slide(
    'Text left',
    'Which number notices which change?',
    [
      'We took 50 pictures as one “evening” and gave an alarm if a number was unusual for a healthy robot. The circles show how often the alarm came.',
      '**The score** reliably noticed only the camera that was upside down, and the lost focus in 23 of 100 evenings.',
      '**Sharpness and brightness** see changes of the picture, but not the camera that is upside down.',
      'With dirt and evening light there were alarms, and the robot found **as much as before**.',
    ],
    `FOUR NUMBERS, FIVE CASES (3 min)
METHOD: 5,000 healthy evenings of 50 random pictures give the usual range of each number. An alarm means: outside the range of 99 of 100 healthy evenings. Then 2,000 evenings for each change. For the dirty lens: 40 different lenses with 12 spots at random places.

"FOUND AS MUCH" IS NOT "JUST AS GOOD": in evening light the wrong boxes grew from ${WA.dark[0][1].wrong} to ${WA.dark[4][1].wrong}, so of 100 boxes for chairs, tables and plants 88 instead of 92 were right. Whether that is worse depends on the job. (The two numbers of the robot, mean score and number of boxes, use the boxes of all kinds.)

HOW TO READ THE PICTURE: row "Out of focus": the detector finds 45% instead of 65%. The mean score gives an alarm in 23 of 100 evenings, the number of boxes in 87, the sharpness always, the brightness never (1% is the usual number of false alarms).

WHAT WE LEARN
1. No single number notices everything. Use one about the answers and one about the pictures.
2. An alarm says "something is different". It does not say "worse".
3. With more pictures the weak signals become better: with 200 pictures the score notices the blur in 77 of 100 evenings.

NOT TESTED: a real camera, new kinds of chairs, a crowded café. All pictures come from one computer-made room, so the evenings are more alike than real ones. In reality the range is wider, and small changes are harder to notice.`,
  );
  await fig(s, A + 'D4_part2_topic6_signals.png', 'Table with circles: mean score, number of boxes, sharpness and brightness for five cases; no single number notices everything', {
    key: 'Watch the pictures **and** the answers.',
    src: 'Own test: 2,000 random evenings for each case. False alarms: 1% for each number.',
  });
  D.deeper(s, 'D4.G18', 'Statistics of watching');

  s = D.slide(
    'Title only',
    'An alarm says “look”, not “worse”',
    null,
    `AFTER THE ALARM (3 min)
WHAT THIS ALARM IS FOR: it helps to plan repairs. It is calculated by a program from a camera, so it is no protective device (E3).

FALSE ALARMS: with one false alarm in 100 evenings, one robot is quiet for three months. A thousand robots give 10 false alarms every evening on average, for one number. Who watches four independent numbers gets about 39 on average (Go deeper, D4.G18). After a week nobody reads them any more. Two ways out: ask for two evenings in a row (1,000 x 0.01 x 0.01 = 0.1 per evening, if the evenings are independent), or compare the robot with the other robots in the same café.

THE FLOW
1. A person looks at ten pictures of this robot. That takes two minutes.
2. Is it the camera? Clean it, focus it, replace it. Before anybody touches the robot: it stands still, moving parts are down on a support, its power is disconnected, and this is checked. An emergency stop is not enough. New training would only hide the fault.
3. Is it the world? New chairs, new lamps: collect pictures, let a person mark the things, train again. This is lecture D5.
4. Was there an update? Then it can be the version: back to the old one, all robots with this version.
5. A new network is a new version. First it is tested with pictures that were not used for training. Then it runs beside the old one on some robots: both get the same pictures, only the old one steers, and the differences are sent home. This is called shadow mode. Then self-test, waves, reports. The circle is closed. A self-test with one chair cannot show that the new network is better: both networks may find this chair.

Ask: "The sharpness of all robots in one city falls on the same evening. What happened?" Perhaps a new version of the camera driver, perhaps a cleaning company with a new cloth. One robot alone: probably its lens.`,
  );
  box(s, 'Alarm', 'one number is unusual', 0.6, 2.35, 2.2, 1.2, X.A, { fs: 20, fs2: 14.5 });
  box(s, 'A person looks', 'at ten pictures', 3.35, 2.35, 2.45, 1.2, X.DK, { fs: 20, fs2: 14.5 });
  D.line(s, 2.85, 2.95, 3.3, 2.95, { w: 2.5, arrow: true });
  [
    ['The camera', 'Power off, checked. Then clean, focus or replace it', X.S, 1.45],
    ['The world', 'New training (lecture D5). At first the new network only watches', X.T, 2.6],
    ['The version', 'After an update: go back to the old one', HX.k, 3.75],
  ].forEach((r) => {
    D.line(s, 5.85, 2.95, 6.55, r[3] + 0.45, { w: 2.5, arrow: true });
    box(s, r[0], null, 6.6, r[3], 2.2, 0.9, r[2], { fs: 20 });
    D.txt(s, r[1], { x: 9.0, y: r[3], w: 3.7, h: 0.9, fontSize: 19, valign: 'middle' });
  });
  key(s, 'One false alarm in 100 evenings sounds good. With **1,000 robots** it means about 10 every evening, for each number that we watch.', 0.6, 4.95, 5.95, 1.45, 20);
  key(s, 'A way out: ring the bell only if the number is unusual on **two evenings in a row**, or if this robot differs from the others.', 6.78, 4.95, 5.95, 1.45, 20);

  // ════════════════════════════════════════════════ D4.7
  D.section('D4.7 Another way to calculate', 'D4.7');

  s = opener(
    'D4.7',
    'Single bits and spikes',
    ['Must a weight be a number with 8 bits? Must every neuron calculate all the time? Two ideas that need other chips.'],
    'About 15 minutes',
    `TOPIC D4.7 (1 min)
Above: weights that are only one bit. Below: neurons that send short pulses and are silent in between.

These are two different ideas, and people often mix them up. A network with one bit calculates in every step, but with the shortest numbers that exist. A spiking neuron can have ordinary weights, but it speaks only when something has happened.

This topic is short: one idea, one comparison, the second idea, and the question when it is worth it. Everything else is in Go deeper, D4.G19 to D4.G25.`,
  );
  await D.fit(s, G + 'D4_part2_slide30_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: above, rows of bits move left and right; below, seven neurons send short pulses');
  D.deeper(s, 'D4.G24', 'Patterns made of bits');

  s = D.slide(
    'Text left',
    'A weight with one bit: only plus or minus',
    [
      'In part 1 a weight became a whole number with 8 bits. Now it gets **one** bit: 1 means +1, and 0 means −1. The inputs are plus or minus, too.',
      'Then no multiplication is left. If input and weight are **equal** the product is +1, if they are **different** it is −1.',
      'So the chip only has to count: at how many places are they different?',
    ],
    `ONE BIT PER WEIGHT (3 min)
Do the first example by hand with the class: eight inputs, eight weights.
Inputs +1 -1 -1 +1 +1 -1 +1 +1, weights +1 +1 -1 -1 +1 -1 +1 -1.
Products +1 -1 +1 -1 +1 +1 +1 -1. Sum 5 - 3 = 2.
With bits: 10011011 and 11001010 differ at 3 places. 8 - 2 x 3 = 2.

WHERE THE FORMULA COMES FROM: n places in all, d of them different. Equal places give n - d, different ones give -d. Sum: n - d - d = n - 2d.

SUCH A NETWORK is called a binary network. The idea became known in 2016.

DEMONSTRATION: eight students stand in a row with a card "+" or "-", another eight stand opposite. Count the pairs that differ. This is the whole neuron.

Ask: "What can such a weight not say?" Zero. A connection cannot be switched off.`,
  );
  await fig(s, G + 'D4_part2_slide31_topic7_xnor.gif', 'Animation: eight products are added, then the same sum is found by counting different bits', {
    key: 'n places, d of them different: **the sum is n − 2 · d**.',
    src: `Binary networks: ${cites('courbariaux2016', 'rastegari2016')}.`,
  });
  D.deeper(s, 'D4.G19', 'A neuron with one bit');

  s = D.slide(
    'Text left',
    'Sixty-four connections in two steps',
    [
      'A normal processor takes 64 bits of inputs and 64 bits of weights in one go.',
      'Step one, **XOR**: a bit becomes 1 where the two are different.',
      'Step two, **popcount**: count the ones.',
      'In Python the two steps are one line. This line is the neuron of the exercise.',
      'Such a network is **trained** with one bit. When we rounded the finished sign reader to one bit instead, it read 89% instead of 99.6%.',
    ],
    `XOR AND COUNT (2 min)
XOR ("either, or") is 1 if exactly one of the two bits is 1. The instruction popcount exists in almost every processor and counts the ones of a word.

THE PROGRAM is the function neuron() of the exercise. "agree" is the number of equal places. The neuron answers with one bit again: 1 if enough places agree.

THE CARD: 576 inputs. With 64 bits at once this is nine times XOR and nine times counting, instead of 576 multiplications and additions.

ROUNDING AFTERWARDS (last point; an experiment with this network, no law): we trained the sign reader ten times with decimal numbers (99.6% on average). Then we rounded it to one bit: only the signs of its weights and of the values between the layers stay, and the thresholds are measured again: ${SN.train['1 bit, rounded after training'].worst} to ${SN.train['1 bit, rounded after training'].best}%, ${SN.train['1 bit, rounded after training'].mean}% on average. Trained with one bit from the beginning: ${SN.train['1 bit'].mean}%. With 8 bits rounding afterwards did no harm here. Other binary networks begin their training with decimal weights and go over to one bit in a second step (ReActNet, D4.G22). In both cases the training itself works with single bits.

HOW DO YOU TRAIN A SWITCH? Go deeper, D4.G21.`,
  );
  D.code(
    s,
    `def neuron(inputs, weights, n, threshold):
    different = bin(inputs ^ weights).count("1")
    agree = n - different
    return agree >= threshold`,
    5.7, 1.35, 7.03, 1.75, 15,
  );
  D.table(
    s,
    [
      ['One neuron with 576 inputs', '32 bits', '1 bit'],
      ['Memory for its weights', '2,304 bytes', '**72 bytes**'],
      ['Steps', '576 × multiply and add', '**9 × XOR and count**'],
    ],
    { x: 5.7, y: 3.35, w: 7.03, colW: [2.9, 2.2, 1.93], fs: 17, rowH: [0.55, 0.65, 0.65] },
  );
  key(s, 'Nine words with 64 bits hold all 576 connections.', 5.7, 5.5, 7.03, 0.8);
  D.deeper(s, 'D4.G21', 'Learning with a switch');

  const TM = SN.time;
  s = D.slide(
    'Title only',
    'One network in three versions: what do we gain?',
    null,
    `THE COMPARISON (4 min)
THE JOB is the one of the exercise: a small network looks at a picture with 24 x 24 points and says left, right or no sign. 576 inputs, twice 128 neurons, 3 answers: 90,496 weights.

MEMORY: size of the files of the exercise.
TIME: our own C program on one core of a laptop (Apple M5 Pro), the program ran ten times with 40 measurements each; we took the median of each run and then the median of the ten: ${TM['network 32 bits'].median}, ${TM['network 8 bits'].median} and ${TM['network 1 bit'].median} microseconds. The fastest and the slowest of all 400 measurements were ${TM['network 32 bits'].lowest} and ${TM['network 32 bits'].highest}, ${TM['network 8 bits'].lowest} and ${TM['network 8 bits'].highest}, ${TM['network 1 bit'].lowest} and ${TM['network 1 bit'].highest}. Processor time; other programs were running. We ran the ten runs once more when the laptop had less to do: 3.8, 0.7 and 0.5 microseconds. The factor between 32 and 8 bits was 5 again, the factor between 8 bits and 1 bit was 1.5 instead of 1.6.
ENERGY is an ESTIMATE, not a measurement: all weights are fetched once from the main memory, with the value for chips of 2014 (45 nm) from part 1, 650 pJ for 32 bits. The calculation itself comes on top: 0.4 microjoules with 32 bits, 0.02 with 8. If the weights stay on the chip, all three values are far smaller.
CORRECT ANSWERS: 60,000 pictures, drawn for the test with other random numbers. One third shows an arrow to the left, one third an arrow to the right, and one third neither: arrows up or down (3,261 of them), spots, stripes, circles, empty pictures. The right answer for the last third is "no sign". By chance 111 of the 60,000 are equal to a training picture; none of these shows an arrow to the left or right, and 86 are empty. As mistakes: 0.22% with 32 and 8 bits, 0.47% with one bit, twice as many. In ten trainings with other random numbers: 32 bits 99.6 to 99.8%, 8 bits the same, 1 bit 99.3 to 99.5%.

Ask before you show the last line: "How many percent does the network lose with one bit?" People guess 5 to 20.

THIS IS AN EASY JOB, and all three networks have the same number of neurons. For the same quality the network with one bit needs more neurons, and then the gain in memory shrinks or disappears (D4.G22).`,
  );
  D.table(
    s,
    [
      ['The sign reader of the exercise', '32 bits', '8 bits', '1 bit'],
      ['**Memory**', '363 kB', '92 kB', '**12 kB**'],
      ['**Time** for one picture', `${r1(TM['network 32 bits'].median)} µs`, `${r1(TM['network 8 bits'].median)} µs`, `**${r1(TM['network 1 bit'].median)} µs**`],
      ['**Energy** to fetch the weights (estimate)', '59 µJ', '15 µJ', '**2 µJ**'],
      ['**Correct answers**', `${SN.C['32 bits'].percent.toFixed(1)}%`, `${SN.C['8 bits'].percent.toFixed(1)}%`, `${SN.C['1 bit'].percent.toFixed(1)}%`],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.2, 2.31, 2.31, 2.31], fs: 22, rowH: [0.65, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, `From 32 to 8 bits the network becomes ${r0(TM['network 32 bits'].median / TM['network 8 bits'].median)} times faster and loses nothing.`, 0.6, 5.45, 5.95, 1.05, 20);
  key(s, `From 8 to 1 bit it becomes ${r1(TM['network 8 bits'].median / TM['network 1 bit'].median)} times faster and loses a little. The large gain is **memory**.`, 6.78, 5.45, 5.95, 1.05, 20);
  src(s, `Time: ${LAP.replace('Own measurement: ', '')}, own C program, median of 10 × 40 measurements. Energy: calculated with values for chips of 2014, ${cites('horowitz2014')}. Answers: 60,000 test pictures.`);
  D.deeper(s, 'D4.G20', 'Faster than what?');

  s = D.slide(
    'Text left',
    'A neuron that speaks only when something happens',
    [
      'A nerve cell collects input. When it has enough, it sends a short pulse, a **spike**, and starts again.',
      'Think of a bucket with a small hole. Rain fills it, the hole empties it. When it is full, it tips over: one spike.',
      'Weak input gives **silence**. A silent neuron sends nothing, so the next neurons have nothing to add. Special chips use this.',
      'It pays if there is nothing to say most of the time.',
    ],
    `THE SPIKING NEURON (3 min)
The model in the animation is called leaky integrate-and-fire. Input 1.35: four spikes. Input 0.8: the voltage rises but never reaches the threshold, no spike. Input 2.6: eight spikes. So strong input means many spikes.

THE NATURAL PARTNER is the event camera (A3.7): its pixels, too, speak only when something changes.

SILENCE IS NOT FREE: the neuron still collects input, and its bucket still leaks. Somebody must calculate that, too. What is saved are the additions in all neurons that would receive the spike.

AN EXAMPLE: in 2024 a group in Delft flew a small drone. A spiking network with 28,800 neurons on the chip Loihi of Intel estimated its movement, about 200 times per second in flight. The network itself added about 0.01 watts to the consumption of the board. But the board needed 0.94 watts even when it did nothing.

SO ASK for both numbers when you read "a thousand times less energy": what does the network add, and what does the whole computer need? And the motors of a drone need far more than both.

ONE-BIT NETWORK AND SPIKING NETWORK are different: the first has a clock and short numbers, the second has pulses in time and usually weights with several bits.`,
  );
  await fig(s, G + 'D4_part2_slide39_topic7_lif.gif', 'Animation: input, voltage and spikes of a model neuron; weak input gives no spikes, strong input gives many', {
    key: 'Silence costs almost nothing, but the chip around it still needs power.',
    src: `Drone with a spiking network: ${cites('paredesvalles2024')}.`,
  });
  D.deeper(s, 'D4.G25', 'Spikes and their chips');

  s = D.slide(
    'Title only',
    'Which one do I take?',
    null,
    `A LADDER, NOT A FASHION (2 min)
Go down one step only if the step before is not good enough, and measure on the computer of the robot.

FIRST the unchanged network (baseline, part 1). If it fits and is in time, stop. Every further step costs work and can lose something.

8 BITS: on many network chips it is the only number that they know. On a normal processor it can be faster or slower: on our server it was faster, on our laptop up to 1.8 times slower for the detector (part 1). For the sign reader with our own C program it was faster on the same laptop. So there is no rule that is always true.

4 BITS: usual for language models, because their size decides about the speed (part 1).

1 BIT: an easy job, no good multiplier, and you train the network yourself. Compare it with a smaller network with 8 bits: in our digit test that one needed less memory for the same quality (D4.G22). Examples: a small sensor that waits for one word, or a chip that you design yourself (FPGA).

SPIKES: the sensor sends events, long silence is normal, and you have one of the special chips.

An open question for research: for which jobs of a robot is one bit enough? You can test it with an ordinary laptop.`,
  );
  rows(
    s,
    [
      ['Measure first', 'The unchanged network on the computer of the robot. Good enough? **Then stop here.**', X.INK],
      ['8 bits', 'If the memory or the time is not enough. Measure again: it is not faster on every computer.', X.S],
      ['4 bits', 'For language models that do not fit otherwise', X.S],
      ['1 bit', 'An easy job, no good multiplier, and you train it yourself. Compare with a smaller network with 8 bits', X.T],
      ['Spikes', 'The sensor sends events, silence is normal, and you have a special chip', X.A],
    ],
    0.6, 1.4, 12.13, 0.88, 0.1, 2.6, { f1: 22, f2: 19 },
  );
  D.txt(s, 'Go down one step only if the step before is not good enough.', { x: 0.6, y: 6.25, w: 12.1, h: 0.4, fontSize: 19, bold: true });
  D.deeper(s, 'D4.G23', 'What is a 1-bit model?');

  // ════════════════════════════════════════════════ EXERCISE
  D.section('This week in simulation', '');
  // walls passed with one setting: from the start as delivered and from 8, 16, 24 and 32 cm further back; at 0.5 m/s only from 0 and 16 cm
  const run = (k) => [0, ...(k.includes('speed 0.5') ? [16] : [8, 16, 24, 32])].map((b) => WX[b ? `${k} back ${b}` : k].ok),
    span = (k) => {
      const v = run(k),
        a = Math.min(...v),
        b = Math.max(...v);
      return a === b ? `${a}` : `${a} to ${b}`;
    },
    mean = (k) => Math.round((10 * run(k).reduce((a, b) => a + b)) / run(k).length) / 10;

  s = D.slide(
    'Text left',
    'This week in simulation: read the sign in time',
    [
      'Walls of foam block one half of a road. An arrow above each wall shows the free side. A cart reads it with a camera and a small network.',
      '**1.** The first run starts by itself, so guess first. One picture needs 403 ms, and every 100 ms a new one comes. How old is the last answer after 25 seconds?',
      '**2.** Unzip **D4_2_sign_reader.zip** and open **worlds/sign_reader.wbt** in Webots. The control panel opens in your browser.',
      '**3.** For each other run open an experiment, guess, press **Run**.',
      'Nothing is collected or graded.',
    ],
    `THE EXERCISE (3 min)
The animation is a recording with good settings: newest picture, network with one bit, log as text (C in the table), at 1.0 m/s.

ON THE BOARD: the camera picture, the 24 x 24 black-and-white points that the network sees, its answer, the age of the picture, a bar that shows where the time goes, and ten circles for the ten walls.

THE NETWORK is the sign reader of topic D4.7, three times: 32 bits, 8 bits and one bit. In our test with 60,000 drawn pictures 32 and 8 bits gave 99.8% correct answers and one bit 99.5%. The run in the animation uses one bit. In Webots the pictures come from the camera, so these shares are not measured there. Look at the sizes of the files.

THE COMPUTER OF THE CART IS A MODEL: an imaginary small chip without a unit for decimal numbers. A laptop is much too fast for this experiment. The profile in the console shows two columns: the time of the model, and the time on your own computer. The last column shows only two stages, measured in Python on this computer: there finding the sign takes about as long as the network with 32 bits.

TIME NEEDED: about 45 minutes. One run takes about 27 seconds of simulated time. You need Webots R2027a and Python 3.8 or newer.

WITHOUT TIME show two runs: as delivered, and with QUEUE = "newest".`,
  );
  await fig(s, G + 'D4_part2_exercise_run.gif', 'Recording: a cart drives under signs with arrows and passes walls of foam; above it a board with the time of each stage', {
    cap: 'A run with good settings (C) at 1.0 m/s',
    key: 'The network can read the arrows. Why does the cart hit the walls?',
    src: 'Own simulation in Webots R2027a.',
  });

  // FIGURE D4_part2_exercise_panel_first.png, D4_part2_exercise_panel_run.png | D4/D4_shared_panel_pictures.py D4_2
  s = D.slide(
    'Text left',
    'The control panel: guess first, then press Run',
    [
      '**1.** Open an experiment and choose what you expect.',
      '**2.** Press **Run**. Bars show how long each stage needs for one picture. A curve shows how old the answers are.',
      '**3.** Every run becomes a line of a table. You can lay the curves of old runs behind the new one.',
      'The settings have the same names as in **sign_reader.py**.',
    ],
    `THE CONTROL PANEL (1 min)
Show it once live. The first run (as delivered) starts by itself when the world opens, so let the students write down their guess for it before. Then open experiment 2, choose an answer, press Run.

IF THE PANEL DOES NOT OPEN, copy the address behind "Control panel:" from the Webots console into the browser.

THE LETTERS A to E on the buttons are those of the next slides: experiment 2 has A, 3 has B, 4 has C, 5 has D, 6 has E. Experiment 7 asks for the speed, experiment 8 repeats A from other starting places.

THE ORANGE BAR is the longest stage, the bottleneck.

FAST, at the top of the panel, runs the simulation as quickly as the computer can.

WITHOUT THE PANEL: change the values at the top of sign_reader.py, save the file, reload the world.`,
  );
  await D.fit(s, A + 'D4_part2_exercise_panel_first.png', 5.7, 1.3, 7.03, 5.35, 'Control panel in the browser: experiment 1 asks which stage of the program you would improve first and has a Run button');

  s = D.slide(
    'Title only',
    'The six settings that you may change',
    null,
    `SETTINGS (2 min)
The names are the same in the control panel and at the top of the program sign_reader.py. Each run starts from the beginning.

START lets the cart start some centimetres further back. Then it takes its pictures at other places. Use it to see whether a result repeats.

SPEED belongs to everything: the faster the cart, the earlier the answer must come.
QUEUE: "all" keeps every picture and works on them in order. "newest" keeps one picture only. This is the difference between deque() and deque(maxlen=1).
NETWORK: the three versions of the sign reader. With "binary" the program uses the function neuron() from topic D4.7.
LOG: what is written to the memory card for every picture.
PICTURE: with 80 pixels the camera delivers a quarter of the points. The sign must then be nearer before it can be read.

FIRST RUN: it starts by itself, and nothing is changed. Read the profile in the console: 38.4 ms camera, 67.2 ms searching for the sign, 181.0 ms network, 115.2 ms writing the log, 1.0 ms steering. Together 402.8 ms. The time for the network is a fixed place in the plan: it passes also when no sign was found. The camera delivers a picture every 100 ms.

Ask: "Which stage would you improve first? How much can that bring?" 181 of 403 is 45%. Even a network without any time would make the program only 1.8 times faster.`,
  );
  D.table(
    s,
    [
      ['Name', 'Meaning', 'Choices', 'At the start'],
      ['**SPEED**', 'Speed of the cart in m/s', '0.5 to 2.25', '1.0'],
      ['**QUEUE**', 'Work on every picture, or only on the newest one', '"all", "newest"', '"all"'],
      ['**NETWORK**', '32 bits, 8 bits or one bit for each weight', '"float", "int8", "binary"', '"float"'],
      ['**LOG**', 'What is written to the memory card for every picture', '"picture", "text", "nothing"', '"picture"'],
      ['**PICTURE**', 'Width of the picture in pixels', '160, 80', '160'],
      ['**START**', 'The cart starts further back, in cm', '0 to 40', '0'],
    ],
    { x: 0.6, y: 1.3, w: 12.13, colW: [2.0, 5.2, 3.33, 1.6], fs: 18, rowH: [0.5, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  key(s, 'The first run starts by itself, without a change. Read the profile in the panel: **403 ms** for one picture. The camera delivers one every **100 ms**.', 0.6, 5.6, 12.13, 0.95, 20);

  s = D.slide(
    'Title only',
    'Guess first: how many of the ten walls does it pass?',
    null,
    `PREDICTIONS (2 min)
Every student writes five numbers from 0 to 10 on paper before the world is opened, because the first run (as delivered) starts by itself. Always at a speed of 1.0 m/s.

The changes A to D are made one after the other: each line keeps the changes above it. E goes back to the long queue, with the fast program of line C.

HINT for E: the program needs 109 ms for a picture, and the camera delivers one every 100 ms. Only 9% too slow. How old is a picture after 25 seconds?

HINT for B: 181 ms of 403 become about 1 ms.

FOR FAST STUDENTS: how fast may the cart drive with each of the settings A to D?`,
  );
  D.table(
    s,
    [
      ['', 'Change', 'One picture needs', 'Your guess'],
      ['', 'As delivered', '403 ms', '1 of 10'],
      ['**A**', 'QUEUE = "newest"', '403 ms', '?'],
      ['**B**', 'and NETWORK = "binary"', '223 ms', '?'],
      ['**C**', 'and LOG = "text"', '109 ms', '?'],
      ['**D**', 'and PICTURE = 80', '30 ms', '?'],
      ['**E**', 'like C, but QUEUE = "all"', '109 ms, and a new picture comes every 100 ms', '?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.8, 4.6, 4.73, 2.0], fs: 20, rowH: [0.52, 0.65, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  D.txt(s, 'A saves not one millisecond. Does it help? Write down a number from 0 to 10 for each line.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 19, bold: true });

  s = D.slide(
    'Title only',
    'Our results at 1.0 m/s',
    null,
    `RESULTS (3 min)
Show this slide after the students have made their own runs.

Webots R2027a on a laptop. Each setting was run five times: from the start as delivered, and from starts 8, 16, 24 and 32 cm further back. The same start always gives the same run, so without these shifts one lucky run looks like a law. As delivered A passes ${run('2 newest')[0]} walls; the mean of the five starts is ${mean('2 newest')}.

THE AGE is the time from the picture to its answer: the mean of a run, and in brackets the oldest one. It is a little longer than the calculation, because a picture first waits for the computer, and because the simulation goes in steps of 10 ms.
AS DELIVERED: the program works on all pictures in their order, so it is always late. In 25 seconds the camera took 251 pictures, and the computer answered 61 of them, those of the first 6 seconds. At the end an answer is 19 seconds late. The program compares the time stamps and uses an answer only for the wall that comes next. (Pictures taken less than 0.5 m in front of a sign are ignored, too: there the camera already sees the sign after it.) So for almost every wall the cart has no answer at all, stays in the middle and hits it.
A: the program is as slow as before. Only the old pictures are gone. This is the largest success of the whole exercise.
B: the network becomes 160 times faster and the whole program 1.8 times. Amdahl's law.
C: after B the log was the largest part, 115 of 223 ms. Text instead of pictures. Ask: "Would you have looked there without a profile?"
D: a quarter of the points: 30 ms.
E: 9% too slow and a long queue: at the end of the road, after 26 seconds, the answers are 2.5 seconds late. (The simulation moves in steps of 10 ms, so 109 ms work like 110.) They come after the wall. Walls passed: ${span('6 all')}.

ALSO MEASURED: 8 bits instead of one bit in B: 240 ms and ${span('3 int8')} walls. LOG "nothing" instead of "text": 108 ms, no difference.

Compare with the guesses: which line surprised most people? Usually E.`,
  );
  D.table(
    s,
    [
      ['Change, one after the other', 'One picture', 'Age of the answer (oldest)', 'Walls passed'],
      ['As delivered', '403 ms', '9.7 s (19 s)', `**${span('1 delivered')} of 10**`],
      ['**A** Only the newest picture', '403 ms', '0.45 s (0.50 s)', `**${span('2 newest')}**`],
      ['**B** Network with one bit', '223 ms', '0.27 s (0.32 s)', `**${span('3 binary')}**`],
      ['**C** Log as text', '109 ms', '0.16 s (0.20 s)', `**${span('4 text')}**`],
      ['**D** Small picture', '30 ms', '0.03 s (0.03 s)', `**${span('5 small')}**`],
      ['**E** Like C, with the long queue', '109 ms', '1.3 s (2.5 s)', `**${span('6 all')}**`],
    ],
    { x: 0.6, y: 1.35, w: 7.9, colW: [3.25, 1.2, 2.15, 1.3], fs: 17, rowH: [0.72, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  key(s, '**A** does not change the time for one picture, and it helps most. The answer now mostly comes **before** the wall.', 8.75, 1.35, 3.98, 1.9, 19);
  key(s, '**B**: the network is **160 times** faster, the program **1.8 times**.', 8.75, 3.45, 3.98, 2.1, 19);
  src(s, 'Own runs in Webots R2027a: five starting places for each setting. The computer of the cart is a model.');

  s = D.slide(
    'Text left',
    'Faster programs allow faster driving',
    [
      'We repeated the four settings at 0.5, 1.5 and 2 m/s, with several starting places each.',
      `At 0.5 m/s all four pass every wall. At 1.5 m/s the slowest program passes about **${Math.round(mean('2 newest speed 1.5'))} of 10**, the fastest ${mean('5 small speed 1.5') === 10 ? 'all of them' : `about **${mean('5 small speed 1.5')}**`}.`,
      'Above that even the fastest one misses some. Probably it reads the sign too late: in a small picture the arrow must be nearer.',
      'So the next limit is not the computer any more.',
    ],
    `HOW FAST MAY THE CART DRIVE? (2 min)
Mean number of walls passed: five starts for each point, two at 0.5 m/s.
${[
  ['A newest', '2 newest'],
  ['B one bit', '3 binary'],
  ['C text', '4 text'],
  ['D small picture', '5 small'],
]
  .map(([n, k]) => `${n}: ` + [0.5, 1, 1.5, 2].map((v) => `${v}: ${mean(v === 1 ? k : `${k} speed ${v.toFixed(1)}`)}`).join(', '))
  .join('\n')}

A FEW STARTS ARE A SMALL SAMPLE: with ten walls and five starts, half a wall more or less is luck. Whether a picture is taken just before or just after the best moment depends on the start and on the speed.

WHAT LIMITS D? The sign is readable only from about 20 pixels, and the cart needs some way to change to the other half of the road.

SO WHAT NEXT? A camera with a longer lens, a sign that is larger, or a cart that turns faster. To find out: measure again.

Ask: "Your boss wants 2 m/s. What do you answer?"`,
  );
  s.addChart(
    pres.charts.LINE,
    [
      ['A  Newest picture', '2 newest'],
      ['B  One bit', '3 binary'],
      ['C  Text log', '4 text'],
      ['D  Small picture', '5 small'],
    ].map(([n, k]) => ({ name: n, labels: ['0.5', '1.0', '1.5', '2.0'], values: [0.5, 1, 1.5, 2].map((v) => mean(v === 1 ? k : `${k} speed ${v.toFixed(1)}`)) })),
    {
      x: 5.7, y: 1.3, w: 7.03, h: 4.3, chartColors: [HX.g, HX.t, HX.a, HX.k], lineSize: 4, lineDataSymbolSize: 9, ...D.chartFonts,
      catAxisLabelFontSize: 15, valAxisLabelFontSize: 14, valAxisMinVal: 0, valAxisMaxVal: 10, valAxisMajorUnit: 2, valGridLine: { color: 'DDE3E7', size: 1 },
      showCatAxisTitle: true, catAxisTitle: 'Speed in m/s', catAxisTitleFontSize: 14, catAxisTitleColor: X.G,
      showLegend: true, legendPos: 'b', legendFontSize: 15, legendColor: X.INK, showTitle: true, title: 'Walls passed, mean of several starts', titleFontSize: 15, titleColor: X.INK,
      altText: 'Line chart: walls passed at 0.5, 1, 1.5 and 2 m/s for four settings; the faster the program, the later the line falls', objectName: 'Walls passed by speed',
    },
  );
  key(s, 'Remove one limit, and the next one appears. Measure again.', 5.7, 5.72, 7.03, 0.75);
  src(s, 'Own runs in Webots R2027a: 68 runs.', 5.7, 6.55, 7.03);

  // ════════════════════════════════════════════════ WRAP-UP
  D.section('Wrap-up', '');
  s = D.slide(
    'Title only',
    'Six sentences to take home',
    null,
    `SUMMARY (2 min)
Let the students give an example from this lecture for each sentence.

1. The safety device on the robot, the plan for all robots of a café in the building, the learning far away. The question "what works without a connection?".
2. The loop that cleaned the boxes; the log of the cart; Amdahl.
3. The queue of 300 pictures; the cart whose answers come 19 seconds late.
4. Two places, waves of 10, 100 and 890, the test picture with a known answer.
5. The camera out of focus: ${pc(BL[6].found / BL[6].things)} instead of ${pc(BL[0].found / BL[0].things)} found, almost the same score.
6. The sign reader with one bit: 12 kB instead of 92, twice as many mistakes. The drone: 3,000 times less energy for the network, 46 times for the whole board.

BRIDGE: now we have a fleet that reports its bad moments. What to do with them, which ones to keep, what to train with and how to know that the new version is better: lecture D5. Who may send an update or a command: lecture E6. How a thousand robots share jobs and paths: lecture E1.`,
  );
  H.takeaway(s, [
    ['Where?', 'What must work without a radio connection stays on the robot. Everything else may think where it is cheapest.', X.S],
    ['Profile', 'Take the time of every stage before you improve anything. Then improve the largest one and measure again.', X.A],
    ['Newest', 'A robot that moves needs the newest picture. A queue that may grow makes it slowly blind.', X.T],
    ['Way back', 'Every update needs a way back and starts with a few robots. They seldom show a very rare fault.', HX.k],
    ['Watch', 'What a detector misses leaves no trace in its answers. Watch the pictures as well.', X.INK],
    ['Bits', 'One bit or spikes can save memory or energy. Ask: compared with what, and with the same quality?', X.T],
  ], 0.78, 0.9);

  const quizAnswers = H.quiz(
    [
      {
        name: 'where, and how fast',
        ask: [
          'A data centre is 400 km away. How long does light in a glass fibre need there and back? (200 km per millisecond)',
          'A picture has 100 kB, the radio sends 10 Mbit/s, the round trip takes 40 ms, the large computer needs 2 ms. On board it takes 15 ms. Which one is faster?',
          'The network takes 60 of 100 ms. It becomes ten times faster. How much faster is the whole program?',
          'The camera delivers 20 pictures per second, the network needs 62.5 ms for each. All pictures wait in a queue. How old is the picture after 30 seconds?',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. For question 2 remember that one byte has 8 bits. The answers are two slides later.`,
      },
      {
        name: 'a thousand robots, single bits',
        ask: [
          'A fault hits 2 robots in 100. How many robots must try the update so that it appears in 95 of 100 releases?',
          'The mean score of a detector is as high as yesterday. Why can it still have become half blind?',
          'Inputs 1011 0010, weights 1001 0110. Count the different places. What is the sum of the products?',
          'A colleague says: “A network with one bit needs 32 times less memory for the same job.” What is right, and what is missing?',
        ],
        notes: `CHECK YOURSELF (3 min)
For question 7 write the two rows one below the other. A bit 1 means +1, a bit 0 means -1.`,
      },
    ],
    [
      '800 km / 200 km per ms = 4 ms. The real way takes longer: cables have detours, and devices on the way need time.',
      '80 + 40 + 2 = 122 ms far away. 15 ms on board is faster.',
      '40 + 6 = 46 ms. 100 / 46 = 2.2 times.',
      'Taken: 600. Used: 480, and number 480 was taken after 24 s. It is 6 s old.',
      'About 3 / 0.02 = 150. Exactly 149.',
      'Things without a box do not enter the average, and wrong boxes have a score, too. The average counts neither.',
      '2 places are different: 8 − 2 · 2 = 4.',
      'Right for one weight. For the same quality the network needs more neurons, and the gain can shrink or disappear.',
    ],
    `ANSWERS (2 min)
1 In our measurement Frankfurt was 2,600 km away: light needs 26 ms, the median was ${r0(CL.Frankfurt.median)} ms.
2 100 kB are 800,000 bits; at 10 Mbit/s that takes 80 ms.
3 Even an infinitely fast network gives only 100 / 40 = 2.5 times.
4 The network makes 16 pictures per second. The delay grows by a fifth of a second every second.
6 A second number helps: how sharp and how bright the pictures are, and how many boxes there are.
8 In the digit experiment (Go deeper, D4.G22) the network with one bit needed eight times more neurons for the same quality, and then more memory than the one with 8 bits.`,
  );
  D.deeper(quizAnswers, 'D4.G22', 'Width against bits');

  D.terms(
    [
      ['Edge computer', 'A stronger computer in the same building, reached by radio.', 'D4.3'],
      ['Cloud', 'Computers in a data centre far away that one rents.', 'D4.3'],
      ['Round trip', 'The time of a message there and of the answer back.', 'D4.3'],
      ['Fallback', 'The simpler behaviour that a robot uses when the better one does not answer.', 'D4.3'],
      ['Profile', 'A table that shows how much time each stage of a program takes.', 'D4.5'],
      ['Amdahl’s law', 'The part that you do not improve limits how much faster the whole can become.', 'D4.5'],
      ['Throughput', 'How many answers come per second.', 'D4.5'],
      ['Latency', 'How long one answer takes, from the picture to the result.', 'D4.5'],
      ['p99', 'The value that 99 of 100 runs do not exceed.', 'D4.5'],
      ['Staged rollout', 'A new version reaches a few robots first, then more, then all.', 'D4.6'],
      ['Self-test', 'After an update the new version proves itself with known tasks. Otherwise the old one comes back.', 'D4.6'],
      ['Telemetry', 'Measuring from far away: what robots send home about themselves.', 'D4.6'],
      ['Distribution shift', 'The pictures of today are different from the pictures of the training.', 'D4.6'],
      ['False alarm', 'An alarm although nothing is wrong.', 'D4.6'],
      ['Binary network', 'A network whose weights and values are only +1 or −1.', 'D4.7'],
      ['XOR, popcount', 'XOR marks the places where two rows of bits differ. Popcount counts the ones.', 'D4.7'],
      ['Spike', 'A short pulse of a nerve cell or of a model of it.', 'D4.7'],
      ['Spiking network', 'A network of neurons that send spikes and are silent in between.', 'D4.7'],
    ],
    `Words of the lecture with a short explanation (1 min). The grey number is the topic in which the word appears first.

Words from part 1 that we used again: network, weight, inference, quantisation, baseline, deadline.`,
  );

  D.sources(
    [
      { head: 'Where to think', ids: ['nvidia_orin', 'eu2016-679', 'kvkk6698'] },
      { head: 'The slow part', ids: ['amdahl1967', 'ultralytics_jetson', 'onnxruntime', 'rpi_thermal'] },
      { head: 'A thousand robots', ids: ['rauc', 'swupdate', 'mender', 'guo2017', 'park2025'] },
      { head: 'Another way to calculate', ids: ['courbariaux2016', 'rastegari2016', 'liu2020', 'bengio2013', 'ma2025', 'horowitz2014', 'cook2004', 'paredesvalles2024', 'openneuromorphic', 'singer2024'] },
      { head: 'Data and networks', ids: [['yolox_github', 'Apache 2.0 licence'], 'ge2021', 'sklearn_digits'], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      { head: 'Made for this course', lines: ['All animations, charts and measurements that name no other source. Laptop: Apple M5 Pro, one core. Server: Intel Xeon 2.3 GHz, one core. None of them is a robot computer', 'Pictures of the café and the room: own computer graphics'] },
    ],
    `Full references are in the database of the course (lib/references). The pages of makers were read in December 2026. They change; look them up again before you buy something.

MEASURED FOR THIS LECTURE: the round trips (from Adana, 27 December 2026 at night, 300 for each place); the four versions of the program, the spread, the picture sizes (laptop; the first measurement of the versions was made on a server); the tests with 300 random views of a computer-made room; the sign network with 32, 8 and one bit; the digit experiment; all runs of the exercise.
CALCULATED: speed of light, Amdahl, queue, waves, group sizes, messages per day, waiting times.
EXAMPLES without a source: all rates of the fleet (one failure in 1,000 hours, 3 robots in 100), sizes of messages, radio with 20 Mbit/s, the café.
NOT MEASURED: energy. The values are calculated with the numbers of Horowitz for chips of 2014.`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['D4.G12', 'Waiting lines and rare slow answers'],
      ['D4.G13', 'Cutting a network in two'],
      ['D4.G14', 'Published times on a Jetson'],
      ['D4.G15', 'Picture size, kind and distance'],
      ['D4.G16', 'Does a pipeline pay?'],
      ['D4.G17', 'Statistics of a release'],
      ['D4.G18', 'Statistics of watching'],
      ['D4.G19', 'A neuron with one bit, exactly'],
      ['D4.G20', 'Faster than what?'],
      ['D4.G21', 'Learning with a switch'],
      ['D4.G22', 'Width against bits'],
      ['D4.G23', 'What “1 bit” means in language models'],
      ['D4.G24', 'Cellular automata'],
      ['D4.G25', 'Spikes and their chips'],
    ],
    `GO DEEPER
Fourteen items for readers who want derivations, limits and literature. They need calculus, probability and some programming.

In class, use an item only when somebody asks, or as homework for one group. The violet button leads back to the main slide.

D4.G1 to D4.G11 are in part 1.`,
  );

  const LINE = (s, series, labels, o) =>
    s.addChart(pres.charts.LINE, series.map(([name, values]) => ({ name, labels, values })), {
      x: o.x, y: o.y, w: o.w, h: o.h, chartColors: o.cols, lineSize: 4, lineDataSymbolSize: 9, ...D.chartFonts,
      catAxisLabelFontSize: 15, valAxisLabelFontSize: 14, valAxisMinVal: o.lo ?? 0, valAxisMaxVal: o.hi, valAxisMajorUnit: o.step, valGridLine: { color: 'DDE3E7', size: 1 },
      showCatAxisTitle: true, catAxisTitle: o.xt, catAxisTitleFontSize: 14, catAxisTitleColor: X.G,
      showLegend: true, legendPos: 'b', legendFontSize: 15, legendColor: X.INK, showTitle: true, title: o.title, titleFontSize: 15, titleColor: X.INK, altText: o.alt, objectName: o.title,
    });
  // ──────────────── G12
  s = D.deep(
    'D4.G12',
    'Text left',
    'Load and waiting time',
    [
      'This item shows why a computer that is busy for 95% of the time answers late, and what rare slow answers do in a chain.',
      'Many robots send pictures at random moments, λ per second in all. Each needs the same time S. The **load** ρ is the busy share.',
      'At 50% load a picture waits half a calculation on average, at 95% almost **ten**.',
      'If a camera delivers at a fixed rate and S never varies, there is no waiting below 100%. Variation makes the queue.',
    ],
    `ONE SERVER, RANDOM ARRIVALS, FIXED SERVICE TIME (M/D/1)
Pollaczek-Khinchine formula. For service times that vary with standard deviation sigma: W = rho S (1 + (sigma/S)^2) / (2 (1 - rho)). With exponential service times the wait is twice as long as here.

CHECK by simulation with 400,000 arrivals: mean waits 0.50, 2.05, 4.76 and 10.4 times S for loads of 50, 80, 90 and 95%. The formula gives 0.5, 2, 4.5 and 9.5. At high load even such a long simulation is still noisy.

WHEN DOES THE MODEL FIT? A computer in the building that serves many robots: their pictures arrive almost independently. One camera and one network on board: arrivals are regular, and the waiting comes from the variation of S only.

RULE OF THUMB for planning: load at most 70%, and a queue that throws old pictures away.

WITH A QUEUE OF ONE PLACE (newest only) there is no growing delay. The cost is lost pictures. For steering this is right.

WHAT THE FORMULA ASSUMES: arrivals that know nothing of each other (a Poisson process), one computer, a queue without end, a load below 1. For times that vary, S is the mean.

EXERCISE: 20 robots send 10 pictures per second each, S = 4 ms. Load 80%, mean wait 8 ms. With 24 robots: load 96%, wait 48 ms.
THE SAME LOAD, OTHER MOMENTS: if the 20 cameras are evenly spread in time, nothing waits. If all take their picture at the same moment, the last one waits 76 ms, and the mean is 38 ms. So do not let a fleet start its cameras with the same clock.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.6);
  D.eq(s, 'D4_part2_eq_wait', 5.9, 1.35, { fs: 24, w: 6.63, h: 1.6 });
  D.table(
    s,
    [
      ['Load ρ', 'Mean waiting time', '1 in 100 waits longer than'],
      ['50%', '0.5 S', '3.4 S'],
      ['80%', '2 S', '11 S'],
      ['90%', '4.5 S', '23 S'],
      ['95%', '**9.5 S**', '**53 S**'],
    ],
    { x: 5.7, y: 3.2, w: 7.03, colW: [1.5, 2.5, 3.03], fs: 18, rowH: [0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  D.txt(s, 'S = time of one calculation', { x: 5.7, y: 6.02, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, 'Mean: formula for one server. Last column: own simulation, 400,000 pictures.', 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G12',
    'Title only',
    'Rare slow answers meet in a chain',
    null,
    `TAILS ADD UP
If each of n stages is slow in 1 of 100 calls, independently, then the whole chain meets at least one slow stage with probability 1 - 0.99^n: 3% for three stages, 4.9% for five, 9.6% for ten.

ARE THEY INDEPENDENT? Often not. When another program takes the processor, all stages of this picture become slow together. Then the share is smaller, but the slow pictures are slower.

SAME EFFECT IN THE FLEET: if a robot asks ten services before it moves, almost every tenth decision waits for a slow one.

WHAT HELPS: fewer stages in the chain, a time limit with a fallback for each distant service, asking twice and taking the first answer (only if the network has room), and a reserve in the plan.

BATCHES: 16 pictures together make good use of a graphics chip. At 30 pictures per second the first waits 15/30 s = 500 ms before the calculation begins. In a building with 50 cameras the same 16 pictures come together in about 11 ms, so there a batch costs little. Ask for "batch size" next to every throughput number.`,
  );
  bars(s, {
    series: [{ name: '%', labels: ['1 stage', '3 stages', '5 stages', '10 stages'], values: [1, 3, 4.9, 9.6] }],
    x: 0.6, y: 1.35, w: 6.6, h: 3.6, cols: [X.A], hi: 11.5, fmt: '0.0', lf: 18, cf: 16, title: 'Pictures that meet at least one slow stage, in %', alt: 'Bar chart: 1, 3, 4.9 and 9.6 percent for 1, 3, 5 and 10 stages',
  });
  D.txt(s, 'Each stage is slow in 1 of 100 calls, independently of the others.', { x: 0.6, y: 5.0, w: 6.6, h: 0.4, fontSize: 16, color: X.G });
  D.card(s, 7.45, 1.35, 5.28, 4.05);
  D.txt(s, 'Sixteen pictures together', { x: 7.7, y: 1.5, w: 4.8, h: 0.5, fontSize: 21, bold: true, color: X.T });
  D.txt(s, ['A graphics chip works best on a **batch**. But the first picture must wait for the last one.', 'One camera, 30 per second: **500 ms**.', 'Fifty cameras in the building: about **10 ms**.', 'So a batch belongs into the building, not on one robot.'], { x: 7.7, y: 2.05, w: 4.8, h: 3.2, fontSize: 18, paraSpaceAfter: 8 });
  key(s, 'Give every distant answer a time limit and a fallback. Otherwise the slowest stage decides when the robot moves.', 0.6, 5.6, 12.13, 0.95, 20);
  src(s, 'Calculated: 1 − 0.99ⁿ; 15 pictures / 30 per second; 15 / 1,500.');

  // ──────────────── G13
  {
    const Tr = V[0].stages[2],
      D0 = 44e3 * 8,
      bmin = (R) => D0 / ((Tr - 2 - R) / 1e3) / 1e6;
    s = D.deep(
      'D4.G13',
      'Text left',
      'When is it faster to send the picture?',
      [
        'This item calculates when sending pays, and whether a network can be cut into a part on the robot and a part far away.',
        '**D** data, **B** radio speed, **R** round trip, **W** work, **F** speed of a computer.',
        `YOLOX-s needs ${r0(Tr)} ms on one core of our laptop. Suppose a large computer needs 2 ms. The picture has 44 kB.`,
        `Then a computer in the building is faster above **${r0(bmin(CL['Wi-Fi router'].median))} Mbit/s**.`,
      ],
      `BREAK-EVEN
First calculate what is left for sending: T = W/F_robot - W/F_far - R. If T is zero or negative, sending can never win, whatever the radio. Only if T is positive: B > D / T. (Who divides without looking at the sign gets for Frankfurt "B > -95 Mbit/s", and that would be true for every radio.)

WITH OUR NUMBERS: D = 44 kB = 352,000 bits. Local time ${r1(Tr)} ms (YOLOX-s, 32 bits, one core, laptop). Far away 2 ms is an assumption.
Building: R = ${CL['Wi-Fi router'].median} ms: B > ${r1(bmin(CL['Wi-Fi router'].median))} Mbit/s.
Frankfurt: R = ${CL.Frankfurt.median} ms: ${Tr - 2 - CL.Frankfurt.median > 0 ? `B > ${r0(bmin(CL.Frankfurt.median))} Mbit/s` : 'the round trip alone is longer than the calculation on board, so no radio is fast enough'}.
Small network (YOLOX-tiny, ${r1(V[1].stages[2])} ms): ${V[1].stages[2] - 2 - CL['Wi-Fi router'].median > 0 ? `building B > ${r0(D0 / ((V[1].stages[2] - 2 - CL['Wi-Fi router'].median) / 1e3) / 1e6)} Mbit/s` : 'not even the building pays'}.

THE FORMULA USES MEDIANS. For a control loop take the value that 99 of 100 answers do not exceed: for the router it was ${r0(CL['Wi-Fi router'].p99)} ms instead of ${r0(CL['Wi-Fi router'].median)}. Then the building needs ${r0(bmin(CL['Wi-Fi router'].p99))} Mbit/s for this network, and for the small one it does not pay at all.

ENERGY has the same form: energy for sending D against energy for the work W. Radio often costs more than a small network.

NOT IN THE FORMULA: privacy, price, and the question what happens without a connection.`,
    );
    H.formula(s, 'D4_part2_eq_trip', '**left:** send, wait, calculate far away. **Right:** calculate on board', 5.7, 1.35, 7.03, 1.9, { fs: 24, size: 17 });
    D.table(
      s,
      [
        ['Where to', 'Round trip R', 'Sending pays'],
        ['Computer in the building', `${r0(CL['Wi-Fi router'].median)} ms`, `above ${r0(bmin(CL['Wi-Fi router'].median))} Mbit/s`],
        ['Frankfurt', `${r0(CL.Frankfurt.median)} ms`, Tr - 2 - CL.Frankfurt.median > 0 ? `above ${r0(bmin(CL.Frankfurt.median))} Mbit/s` : 'never: R is too long'],
        ['Virginia, USA', `${r0(CL['Virginia (USA)'].median)} ms`, 'never: R is too long'],
      ],
      { x: 5.7, y: 3.5, w: 7.03, colW: [2.7, 1.5, 2.83], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6] },
    );
    src(s, 'Round trips: own measurement, medians, 27 December 2026. Time far away (2 ms): assumed.', 5.7, 6.55, 7.03);
  }

  s = D.deep(
    'D4.G13',
    'Text left',
    'Is there a narrow place in the network?',
    [
      'One could calculate the first layers on the robot, send the values in between and finish far away.',
      'If a cut must send more than the picture has, it is better to send the picture. In YOLOX-tiny the **narrowest cut** comes after 14% of the multiplications, and there 260 kB must be sent.',
      'The camera picture as JPEG has 44 kB. So this network has no good place for a cut.',
      'Best of all is the end: the list of things found has about 72 bytes.',
    ],
    `HOW WE LOOKED
For every step of the network we added the sizes of all intermediate results that later steps still need. This sum is what a cut at this step has to send. One byte per value (8 bits).
Input: 3 x 416 x 416 = 519,168 values. Minimum: 259,584 values, first reached after 14% of the multiplications. Result before cleaning: 3,549 x 85 = 301,665 values. After cleaning: about three things with 24 bytes each.

WHY NO NARROW PLACE? Detectors keep several resolutions until the end, because small things need fine maps.

NETWORKS THAT ONLY CLASSIFY get narrow: after the last pooling a few hundred to two thousand values remain. There a cut can pay. Research also trains an extra narrow layer into the network on purpose (split computing). Then the values between the parts are compressed further, as JPEG does with pictures.

THREE CHOICES, not two: everything on board, everything far away, or a cut. A cut with more data than the picture always loses against "send the picture" if the far computer is the faster one, because the robot works longer AND sends longer. It can still be better than "everything on board". 14% of the multiplications is also not 14% of the time. Packing the values (as JPEG does with pictures) costs time and is not counted here.

PRIVACY: intermediate values are not anonymous. From early layers a picture can often be reconstructed quite well. A cut is no protection of privacy.

LINK: the same question for a large model in the building and a small one on the robot ("fast and slow part") comes back in D3.`,
  );
  bars(s, {
    series: [{ name: 'kB', labels: ['Input, 8 bits', 'Narrowest cut', 'Result before cleaning', 'Camera picture, JPEG', 'List of things found'], values: [519, 260, 302, 44, 0.07] }],
    x: 5.7, y: 1.3, w: 7.03, h: 4.3, dir: 'bar', cols: [X.S], hi: 610, fmt: '[<1]0.00;0', cf: 16, lf: 17, gap: 45, title: 'What would have to be sent for one picture, in kB', alt: 'Bar chart: input 519, narrowest cut 260, result before cleaning 302, JPEG 44, list 0.07 kilobytes',
  });
  key(s, 'Send the picture as JPEG or send the answer. The middle is larger than both.', 5.7, 5.72, 7.03, 0.75);
  src(s, `Own count for YOLOX-tiny, 416 × 416, one byte for each value; ${cites('yolox_github')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G14
  s = D.deep(
    'D4.G14',
    'Text left',
    'Published times on a robot computer',
    [
      'This item reads one published table with the five questions of the main slide.',
      'All rows: the same network, the same board, the same day. The number format and the engine give a factor of **7**.',
      'Half precision (16 bits) loses nothing. Whole numbers with 8 bits lose about 2 points of accuracy here.',
      '**Not included:** preparing the picture and cleaning up. On our laptop these were a large part.',
    ],
    `WHAT THE TABLE SAYS (read in December 2026)
Ultralytics, guide for NVIDIA Jetson: Jetson Orin Nano Super, JetPack 7.2, network YOLO26n, 640 x 640 pixels, one picture at a time, power mode MAXN_SUPER, full COCO val2017 for the accuracy. "Inference only": without preparing and cleaning. The page gives no spread and no temperature.

THE FIVE QUESTIONS
Which computer? Yes, with power mode. Which part? Yes: only the network. How often? Not given. How even? Not given. How warm? Not given.

8 BITS were calibrated with 128 pictures (COCO128). With more or better chosen pictures the loss may be smaller (D4.2).

TWO TABLES OF THE SAME PAGE CANNOT BE MIXED: an older version of it measured the accuracy on 128 pictures, which gives other values.

LICENCE (December 2026): YOLO26 and the program of Ultralytics have the licence AGPL-3.0; the company also sells another licence. The AGPL has conditions for the source code when a program that contains the work is passed on, or when users work with a changed version over a network. What this means for a product depends on how the parts are put together, so ask somebody who knows, before the first line of code and not before the sale. The course measures with YOLOX, licence Apache 2.0. It allows closed products, but it has conditions, too: pass on the licence text and the notices, and mark changed files. The pictures of a training set have licences as well. This is a lecture and no legal advice.

HEAT: a Raspberry Pi 5 begins to lower its clock at 80 degrees and does so strongly at 85. Published times come from open boards on a desk.`,
  );
  D.table(
    s,
    [
      ['Engine and format', 'Time', 'Accuracy (mAP)'],
      ['PyTorch, 32 bits', '23.1 ms', '0.403'],
      ['ONNX Runtime, 32 bits', '12.6 ms', '0.404'],
      ['TensorRT, 32 bits', '6.8 ms', '0.404'],
      ['TensorRT, 16 bits', '3.8 ms', '0.404'],
      ['TensorRT, 8 bits', '**3.2 ms**', '**0.385**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.2, 1.7, 2.13], fs: 19, rowH: [0.55, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Jetson Orin Nano Super, network YOLO26n, 640 × 640 pixels, only the network. No spread and no temperature are given.', 5.7, 5.2, 7.03, 1.05, 17);
  src(s, `${JETSON}. Heat: ${cites('rpi_thermal')}.`, 5.7, 6.45, 7.03);

  // ──────────────── G15
  {
    // share found of one kind, in one distance or in all of them
    const kind = (n, d) =>
        sz.map((k) => {
          const c = Object.entries(SZ[k].by_kind).filter(([m]) => m.startsWith(n) && (!d || m.endsWith(d)));
          return r0((100 * c.reduce((a, [, v]) => a + v[0], 0)) / c.reduce((a, [, v]) => a + v[1], 0));
        }),
      kindN = (n) => Object.entries(SZ[320].by_kind).filter(([m]) => m.startsWith(n)).reduce((a, [, v]) => a + v[1], 0),
      far = SZ[320].by_distance.far[1],
      farPlants = SZ[320].by_kind['potted plant far'][1];
    s = D.deep(
      'D4.G15',
      'Text left',
      'Picture size, kind and distance',
      [
        'This item splits the result “320 pixels are enough” by kind and by distance.',
        `**Chairs** need 224 to 320 pixels. Near ones are then found in ${kind('chair', 'near')[2]}% of the cases, those farther than 3 m in ${kind('chair', 'far')[2]}%, and with 640 pixels still in ${kind('chair', 'far')[5]}%.`,
        `**Tables** need 320 to 416 pixels.`,
        `**The plant** is found best with ${sz[1]} pixels and almost never with 640. We do not know why.`,
      ],
      `BY KIND AND DISTANCE (found, in %; near: below 2 m, far: above 3 m)
${Object.keys(SZ[320].by_kind).sort().map((n) => `${n} (${SZ[320].by_kind[n][1]} things): ${sz.map((k) => `${k}: ${r0((100 * SZ[k].by_kind[n][0]) / SZ[k].by_kind[n][1])}`).join(', ')}`).join('\n')}
300 random views, room of 6 x 5 m, score above 30, a box counts if it covers the thing well enough (as in C3.5).

A TRAP: our first split went only by distance and said "of the things farther than 3 m only about 40% are found". But ${farPlants} of these ${far} things are the plant, which this network rarely knows. Compare the same kind at different distances, otherwise you blame the distance for the kind.

PARTLY HIDDEN things are found less often, too: with 320 pixels ${r0((100 * SZ[320].by_hidden['partly hidden'][0]) / SZ[320].by_hidden['partly hidden'][1])}% of them, and ${r0((100 * SZ[320].by_hidden.free[0]) / SZ[320].by_hidden.free[1])}% of the free ones. More pixels do not help against a chair in front.

NEAR THINGS IN LARGE PICTURES: the makers trained this network with pictures of 320 to 640 pixels (their published settings). Perhaps a near chair in a picture of 640 pixels is larger than most chairs of the training. We have not tested this.

TIME grows with the area: from 320 to 640 pixels by a factor of ${r1(SZ[640].ms / SZ[320].ms)} (theory 4).

OFTEN BETTER THAN ONE LARGE PICTURE: a small picture for the whole view, and a second small one cut out of the full camera picture where something is expected. We did not measure this here.`,
    );
    LINE(s, [[`chairs (${kindN('chair')})`, kind('chair')], [`tables (${kindN('dining table')})`, kind('dining table')], [`plant (${kindN('potted plant')})`, kind('potted plant')]], sz, {
      x: 5.7, y: 1.3, w: 7.03, h: 4.3, cols: [HX.a, HX.t, HX.k], hi: 100, step: 20, xt: 'Width and height of the picture in pixels', title: 'Things found, in %', alt: 'Line chart: share of chairs, tables and plants found for six picture sizes',
    });
    key(s, 'An average hides who loses. Split it by kind **and** by distance.', 5.7, 5.72, 7.03, 0.75);
    src(s, 'Own test: 300 random views of a computer-made room, 1,139 things, YOLOX-tiny.', 5.7, 6.55, 7.03);
  }

  // ──────────────── G16
  {
    const P1 = PL.pipe['one after the other'],
      P3 = PL.pipe['three stages at the same time'],
      gain = P3.per_second[1] / P1.per_second[1];
    s = D.deep(
      'D4.G16',
      'Text left',
      'Does a pipeline pay?',
      [
        'This item tests “at the same time” with our program: version 4, with the stages in three threads.',
        `The throughput grew from ${r0(P1.per_second[1])} to **${r0(P3.per_second[1])}** pictures per second.`,
        `The latency grew, too: from ${r0(P1.ms)} to **${r0(P3.ms)} ms**. A finished picture waits until the next stage is free.`,
        'The limit is the slowest stage: throughput = 1 / (time of the network).',
      ],
      `MEASUREMENT
Laptop, version 4 with YOLOX-tiny (32 bits, one thread for the network), 300 pictures as fast as possible, five repetitions. Queues with one place between the threads.
One after the other: ${P1.per_second.join(' / ')} per second (lowest / median / highest), ${P1.ms} ms from the start of a picture to the end.
Three threads: ${P3.per_second.join(' / ')} per second, ${P3.ms} ms.

THEORY: stages of a, b, c. One after the other: 1 / (a + b + c). At the same time: 1 / max(a, b, c). The gain is (a + b + c) / max. Here the network takes most of the time, so the gain is small. It would be 3 only with three equal stages.

WHY DOES THE LATENCY GROW? Each queue with one place adds up to one period of the slowest stage. A robot that steers wants the newest picture: take a picture from the camera only when the network is free.

PYTHON: only one thread at a time runs Python code. It works here because OpenCV and ONNX Runtime release this lock while they calculate.

THE OTHER WAY: give the network more cores. For the latency this is better than a pipeline.`,
    );
    D.table(
      s,
      [
        ['Version 4 on the laptop', 'Per second', 'One picture takes'],
        ['One stage after the other', r0(P1.per_second[1]), `**${r0(P1.ms)} ms**`],
        ['Three stages at the same time', `**${r0(P3.per_second[1])}**`, `${r0(P3.ms)} ms`],
      ],
      { x: 5.7, y: 1.4, w: 7.03, colW: [3.5, 1.5, 2.03], fs: 19, rowH: [0.6, 0.8, 0.8] },
    );
    big(s, 5.7, 3.85, 3.4, `${gain.toFixed(1)} ×`, 'more pictures per second', X.S, 1.55);
    big(s, 9.33, 3.85, 3.4, `${(P3.ms / P1.ms).toFixed(1)} ×`, 'as old when they are ready', X.A, 1.55);
    key(s, 'For steering it does not pay here. For counting in recorded pictures it does.', 5.7, 5.6, 7.03, 0.85);
    src(s, LAP.replace('one processor core', 'one core for each stage') + ', 5 × 300 pictures.', 5.7, 6.55, 7.03);
  }

  // ──────────────── G17
  s = D.deep(
    'D4.G17',
    'Text left',
    'How large must the first group be?',
    [
      'This item gives the probabilities behind the waves.',
      'If a fault hits a share p of the robots, n robots all stay healthy with probability (1 − p)ⁿ.',
      'Asking for at most 5% gives the rule n ≈ 3 / p, because ln 0.05 ≈ −3.',
      'Our first wave of 10 robots finds a fault of 3 in 100 only in **26%** of the releases. The second wave makes the difference.',
    ],
    `DERIVATION
P(no failure among n) = (1 - p)^n, if the failures are independent. (1 - p)^n <= alpha gives n >= ln(alpha) / ln(1 - p). For small p, ln(1 - p) is about -p, so n is about -ln(alpha) / p. For alpha = 0.05: 3.0 / p. For alpha = 0.01: 4.6 / p.

THE SAME BACKWARDS: no failure in n tests means, with 95% confidence, p < 3 / n ("rule of three").

INDEPENDENT? Not if all robots of the first wave are of one kind. A fault that hits only robots with the old camera is invisible if the first wave has none. Choose the first wave in layers: every type of hardware, every version of the operating system, busy and quiet cafés.

DETECTION IS NOT CERTAIN: if a robot with the fault shows it only with probability d during the waiting time, replace p by p d.

SLOW FAULTS: a program that loses memory stops after days. The waiting time must be longer than the time in which the fault shows itself.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'D4_part2_eq_n', 5.85, 1.35, { fs: 19, w: 6.73, h: 1.35 });
  D.table(
    s,
    [
      ['The fault hits', 'Seen in the first 10', 'Seen in the first 110', 'Robots for 95%'],
      ['3 in 100', '26%', '96.5%', '99'],
      ['1 in 100', '10%', '67%', '299'],
      ['1 in 1,000', '1%', '10%', '2,995'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.7, 1.85, 1.85, 1.63], fs: 17, rowH: [0.8, 0.6, 0.6, 0.6] },
  );
  key(s, 'Choose the first robots so that every kind of hardware is among them. Ten equal robots count almost like one.', 5.7, 5.75, 7.03, 0.8, 17);

  s = D.deep(
    'D4.G17',
    'Title only',
    'How many robots are hit on average?',
    null,
    `EXPECTED DAMAGE
The first wave always runs: 10 p failures. The second runs only if the first shows nothing, with probability (1 - p)^10. The third only if 110 robots show nothing. So the whole wave gets the version, and then one looks. This assumes that a failure is seen before the next wave starts.

SIMULATION with 20,000 releases: 3.53, 3.94 and 0.92 robots for the three rows. The formula gives 3.45, 3.95 and 0.91.

THE MIDDLE ROW IS THE WORST ONE for the waves: a fault of 1 in 100 often slips through the first two waves (33%) and then still hits many of the last 890.

IMPROVE THE PLAN: with four waves of 10, 50, 250 and 690 the expected number for p = 0.01 falls from 4.0 to 2.2. More waves cost more time. Let students write the ten lines of code and find a good plan for a mix of p values.

RARE FAULTS: for 1 in 1,000 the waves bring little, 0.91 robots instead of 1 on average, 9% fewer. Here the way back helps, and a report from every robot.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.15);
  D.eq(s, 'D4_part2_eq_waves', 0.8, 1.35, { fs: 24, w: 11.73, h: 1.15 });
  D.table(
    s,
    [
      ['The fault hits', 'All 1,000 at once', 'Waves of 10, 100, 890', 'The third wave starts in'],
      ['3 in 100', '30 robots', '**3.4 robots**', '3.5% of the releases'],
      ['1 in 100', '10 robots', '**4.0 robots**', '33%'],
      ['1 in 1,000', '1 robot', '**0.9 robots**', '90%'],
    ],
    { x: 0.6, y: 2.8, w: 12.13, colW: [2.6, 3.0, 3.33, 3.2], fs: 20, rowH: [0.6, 0.68, 0.68, 0.68] },
  );
  key(s, 'Waves help most against **frequent** faults. Against rare ones they help little: there you need a way back and good reports.', 0.6, 5.65, 12.13, 0.9, 20);
  src(s, 'Calculated; checked with 20,000 simulated releases for each row.');

  // ──────────────── G18
  const NI = WA.nights,
    N3 = ['10', '50', '200'];
  s = D.deep(
    'D4.G18',
    'Text left',
    'How many pictures does an alarm need?',
    [
      'This item shows how the limits were found and how the number of pictures decides what can be noticed.',
      'The mean of n pictures varies with about 1 / √n. More pictures give a narrower healthy range.',
      `With 10 pictures the mean score notices the blur of 6 pixels in ${pc(NI['out of focus (6 pixels)']['10'].score)} of the evenings, with 200 in **${pc(NI['out of focus (6 pixels)']['200'].score)}**.`,
      'The sharpness needs only ten pictures.',
    ],
    `METHOD
For each number the healthy range comes from 5,000 evenings: n pictures drawn at random from the 300 healthy views; limits at 0.5 and 99.5%. For each fault 2,000 evenings with n changed pictures; the table gives the share of evenings outside the limits.

HEALTHY RANGE OF THE MEAN SCORE
10 pictures: ${r1(100 * NI.range['10'][0][0])} to ${r1(100 * NI.range['10'][1][0])}; 50: ${r1(100 * NI.range['50'][0][0])} to ${r1(100 * NI.range['50'][1][0])}; 200: ${r1(100 * NI.range['200'][0][0])} to ${r1(100 * NI.range['200'][1][0])}.
Blur of 6 pixels has a mean score of ${r1(100 * WA.night_means['out of focus (6 pixels)'].score)}.

LIMITS OF THE TEST: the evenings are drawn from the same 300 views of one room, so they are independent and alike. Real pictures of one evening are strongly related: 200 pictures from ten minutes in front of one table are worth much less than 200 from the whole evening. Use the variation between real evenings to set limits.

BETTER THAN A FIXED LIMIT: add up small deviations over several evenings (CUSUM). Slow changes are noticed earlier with the same number of false alarms.

DISTRIBUTIONS INSTEAD OF MEANS: compare histograms of scores or of features inside the network (Kolmogorov-Smirnov test, maximum mean discrepancy).`,
  );
  LINE(
    s,
    [
      ['sharpness', N3.map((n) => r0(100 * NI['out of focus (6 pixels)'][n].sharp))],
      ['number of boxes', N3.map((n) => r0(100 * NI['out of focus (6 pixels)'][n].boxes))],
      ['mean score', N3.map((n) => r0(100 * NI['out of focus (6 pixels)'][n].score))],
    ],
    N3,
    { x: 5.7, y: 1.3, w: 7.03, h: 4.3, cols: [HX.k, HX.a, HX.t], hi: 100, step: 20, xt: 'Pictures in one evening', title: 'Evenings with an alarm, blur of 6 pixels, in %', alt: 'Line chart: with 10, 50 and 200 pictures the sharpness always gives an alarm, the number of boxes in 26, 87 and 100 percent, the score in 10, 23 and 77 percent' },
  );
  key(s, 'A weak signal becomes useful with more pictures. A good signal needs few.', 5.7, 5.72, 7.03, 0.75);
  src(s, 'Own test: 2,000 random evenings for each point, false alarms 1%. Lower axis not to scale.', 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G18',
    'Title only',
    'More signals notice more, and give more false alarms',
    null,
    `SEVERAL TESTS AT ONCE
With k independent signals and a false-alarm rate q for each, a healthy evening gives an alarm with probability 1 - (1 - q)^k. For q = 0.01: 1, 2 and 3.9% for one, two and four signals. Times 1,000 robots: on average 10, 20 and 39 per evening. This is a mean and no upper limit: with a mean of 39 most evenings lie between 28 and 51.

MEASURED with our four numbers and 20,000 healthy evenings: ${(100 * WA.pairs['any of four signals, limit 1 in 100 each']).toFixed(1)}% instead of 3.9%, because the numbers are not independent of each other.

TO KEEP the total at 1% use q = 0.01 / k for each signal (Bonferroni). For four signals: 0.25%. The limits become wider and weak faults are noticed later.

TWO EVENINGS IN A ROW, again with q = 0.01: q^2 = 0.0001 if evenings are independent, on average 0.1 alarms per evening in the fleet. The delay is one evening. They are independent only if the reason is chance; a new lamp stays.

COMPARE WITH THE FLEET: if the sharpness of one robot falls, look at its lens. If it falls for all robots with version 8, look at version 8. If it falls for all robots in one city on the same evening, look for something that they share. Group the alarms by version, type of hardware and place before a person looks.

COUNT THE COST: ten pictures and two minutes per alarm. 39 alarms are 78 minutes every evening.`,
  );
  D.table(
    s,
    [
      ['1,000 healthy robots, one evening', 'False alarms, on average'],
      ['One signal, limit 1 in 100', '10'],
      ['Four signals, limit 1 in 100 each', '**39**'],
      ['Four signals, limit 1 in 400 each', '10'],
      ['One signal, limit 1 in 100, on two evenings in a row', '**0.1**'],
    ],
    { x: 0.6, y: 1.35, w: 6.6, colW: [4.7, 1.9], fs: 19, rowH: [0.6, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 7.45, 1.35, 5.28, 3.48);
  D.txt(s, 'Group before you look', { x: 7.7, y: 1.5, w: 4.8, h: 0.45, fontSize: 21, bold: true, color: X.T });
  D.txt(s, ['**One robot:** its lens or its camera', '**All robots with version 8:** the version', '**All robots in one building:** new lamps, new furniture', '**All robots at once:** your own limits or your own program'], { x: 7.7, y: 2.0, w: 4.8, h: 2.7, fontSize: 18, paraSpaceAfter: 8 });
  key(s, 'An alarm costs a person two minutes. 39 alarms are more than an hour every evening. Plan this time.', 0.6, 5.2, 12.13, 1.1, 20);
  src(s, 'Calculated for independent signals and evenings: 1,000 · (1 − 0.99⁴) = 39.4; 1,000 · 0.01².');

  s = D.deep(
    'D4.G18',
    'Text left',
    'A changed picture is not always a worse one',
    [
      'We changed the pictures in two ways that look bad to people and tested the detector again.',
      `**Dirty lens:** 40 lenses with 12 spots, all with the same 300 views. On average the detector found ${pc(WA.pairs['12'].mean)}, with a clean lens ${pc(WA.pairs.clean.found)}; single lenses gave ${pc(WA.pairs['12'].worst)} to ${pc(WA.pairs['12'].best)}.`,
      `**Less light:** chairs and tables were found at least as often as before, and the plant more often: ${kp('light 0.25')}% instead of ${kp('clean')}%.`,
      'Both changes move sharpness and brightness far outside the healthy range.',
    ],
    `RESULTS
Dirt, the same 300 views for every lens: clean ${pc(WA.pairs.clean.found)}; 12 spots ${pc(WA.pairs['12'].mean)} (${pc(WA.pairs['12'].worst)} to ${pc(WA.pairs['12'].best)}), ${WA.pairs['12'].worse_than_clean} of 40 lenses worse than the clean one; 24 spots ${pc(WA.pairs['24'].mean)} (${pc(WA.pairs['24'].worst)} to ${pc(WA.pairs['24'].best)}), ${WA.pairs['24'].worse_than_clean} of 40 worse. Wrong boxes: ${WA.pairs.clean.wrong} with the clean lens, ${r0(WA.pairs['12'].wrong_mean)} and ${r0(WA.pairs['24'].wrong_mean)} on average.
Light (factor: found): ${WA.dark.map((r) => `${r[0]}: ${pc(r[1].found / r[1].things)}`).join('; ')}. The number of wrong boxes grew, too: from ${WA.dark[0][1].wrong} to ${WA.dark[4][1].wrong} at a factor of 0.25.

ONE LENS IS NO RESULT: some lenses were better than the clean one and some worse. Whoever tests one dirty lens finds what chance gives him. Therefore 40 lenses. THE SAME VIEWS matter, too: in our first test every lens saw other views, and with 24 spots the results lay between 59 and 75%. With the same views for all lenses it was 62 to 71%. So a good part of the spread came from the views and not from the dirt. The chart shows this first test, with more numbers of spots.

WHO WINS WITH LESS LIGHT? With a quarter of the light chairs went from ${kc('clean', 'chair')} to ${kc('light 0.25', 'chair')}%, tables from ${kc('clean', 'dining table')} to ${kc('light 0.25', 'dining table')}%, and the plant from ${kp('clean')} to ${kp('light 0.25')}%. So most of the gain comes from one kind of thing that the network hardly knows in the bright pictures. We do not know why. In a real dark room a camera has much more noise than our small amount, and motion blur. So do not conclude that darkness is harmless.

WHAT FOLLOWS: signals about the picture say "different". To know "worse" one needs pictures with known answers: a few chairs with known places at the charger, tested every night, or a second sensor that disagrees (C2).`,
  );
  LINE(s, [['dirty lens, mean of 40 lenses', WA.dirt.map((r) => r0(100 * r[1].share))]], WA.dirt.map((r) => String(r[0])), {
    x: 5.7, y: 1.3, w: 3.45, h: 4.2, cols: [HX.a], hi: 100, step: 20, xt: 'Spots on the lens', title: 'Found, in %', alt: 'Line chart: share of things found stays near 65 percent from 0 to 24 spots',
  });
  LINE(s, [['less light', WA.dark.map((r) => r0((100 * r[1].found) / r[1].things))]], WA.dark.map((r) => String(r[0])), {
    x: 9.28, y: 1.3, w: 3.45, h: 4.2, cols: [HX.t], hi: 100, step: 20, xt: 'Brightness factor', title: 'Found, in % ', alt: 'Line chart: share of things found rises from 65 to 75 percent when the light falls to a quarter',
  });
  key(s, 'To know “worse” the robot needs a test with a known answer, for example a chair at the charger, every night.', 5.7, 5.62, 7.03, 0.85, 17);
  src(s, 'Own test: 300 views of a computer-made room, YOLOX-tiny.', 5.7, 6.55, 7.03);

  // ──────────────── G19
  s = D.deep(
    'D4.G19',
    'Text top',
    'A neuron without a single decimal number',
    ['This item derives the neuron of the exercise. After the sum of the products a threshold decides: +1 or −1. If only bits are counted, the threshold becomes a whole number.'],
    `FROM BATCH NORMALISATION TO A WHOLE NUMBER
Almost every binary network is trained with batch normalisation: subtract a mean mu, divide by a number s, multiply by gamma, add beta. Then the sign. Here s = square root of (variance + epsilon). Epsilon is a very small number, in our program 0.00001, so that nobody divides by zero. It is added to the variance, before the root, and not to the standard deviation: with a standard deviation of 0.01 the root gives 0.0105, the sum would give 0.01001.

For gamma > 0: sign(gamma (z - mu) / s + beta) = +1 exactly if z >= mu - beta s / gamma = theta. We count sign(0) as +1, in training and in the finished network. Use the same s as in the training. (Our program adds epsilon already when it collects the variances, so its stored variance contains it.) If gamma = 0 the neuron always gives the same answer. For gamma < 0 the comparison turns around; flip all weights of this neuron and the sign of theta to get back to the first case.

With z = 2 agree - n: agree >= (n + theta) / 2. "agree" is a whole number, so the right side can be rounded up.

CHECK: the version with whole numbers and the one with decimals gave the same answer for all 6,000 test pictures.

THE LAST LAYER is different: we need the largest answer, not only the sign. So it keeps the counts, and each of the three answers has its own factor and offset: a x count + b. These six decimal numbers stay. Who compares the bare counts instead gets other answers in some cases.

FIRST LAYER: our input is black and white. For photos the first layer usually keeps 8 bits.`,
  );
  D.card(s, 0.6, 2.35, 12.13, 1.3);
  D.eq(s, 'D4_part2_eq_th', 0.8, 2.35, { fs: 23, w: 11.73, h: 1.3 });
  [
    ['What training gives', 'mean, standard deviation, factor and offset of the batch normalisation: four decimal numbers for each neuron', X.G],
    ['What the robot needs', 'one whole number: the smallest count of equal places for which the neuron says +1. Only the last layer keeps decimal numbers', X.T],
    ['How large it is', '576 weights: 72 bytes. One threshold: 2 bytes. With 32 bits the weights alone need 2,304 bytes', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 3.9, 3.89, 2.45);
    D.txt(s, r[0], { x: x + 0.25, y: 4.02, w: 3.4, h: 0.5, fontSize: 20, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.25, y: 4.55, w: 3.4, h: 1.7, fontSize: 18 });
  });
  src(s, `${cites('rastegari2016', 'courbariaux2016')}. Bytes: network of the exercise.`);

  s = D.deep(
    'D4.G19',
    'Title only',
    'The same neuron in C, 64 connections at once',
    null,
    `THE INNER LOOP
576 connections are nine words of 64 bits. For 65 connections it needs two words: n / 64 would give one, and the last connection would be forgotten. Tested with all n from 1 to 700.
 For each word: load two values, XOR, count, add. Compilers translate __builtin_popcountll into one instruction (x86) or a short vector sequence (ARM).

WITH VECTOR INSTRUCTIONS our laptop handles 128 bits per step (NEON: veor, vcnt), a server with AVX-512 handles 512 bits.

LAYOUT: all weights of one neuron stand side by side in memory. For a layer with 128 neurons the program reads 128 x 72 bytes = 9.2 kB in order. The whole network has 12 kB and stays in the fastest memory of the processor (often 32 to 128 kB). The version with 32 bits has 363 kB and does not fit there. On our laptop this costs little: for a long sum that stays in the fastest memory 8 bits are 4 times faster than 32 bits, for the whole network 5 times. On a microcontroller with 100 kB of memory it decides whether the network runs at all.

CONVOLUTIONS: store the channels of one pixel in one word, then slide the window as usual.

ON AN FPGA the XOR gates are placed beside each other and all counts are added in a tree. All neurons of a layer can work in the same clock step.

EXERCISE: measure this loop on your computer for n = 576 and n = 65,536. Why does the number of connections per second change?`,
  );
  D.code(
    s,
    `// unused bits of the last word are 0 in x and in w
int neuron(const uint64_t *x, const uint64_t *w,
           int n, int threshold)
{
    int different = 0;
    for (int i = 0; i < (n + 63) / 64; i++)
        different += __builtin_popcountll(x[i] ^ w[i]);
    return n - different >= threshold;
}`,
    0.6, 1.35, 8.1, 3.2, 16,
  );
  big(s, 8.95, 1.35, 3.78, '9 rounds', 'of the loop for n = 576, instead of 576 multiplications and additions', X.T, 1.5);
  big(s, 8.95, 3.05, 3.78, '12 kB', 'the whole network fits into the fastest memory of the processor', X.S, 1.5);
  key(s, '(n + 63) / 64 rounds up, so the last word is read also if it is not full. Its unused places are 0 in both rows and never count as different.', 0.6, 4.85, 12.13, 0.95, 20);
  D.txt(s, 'The complete program with all three number formats: D4_part2_one_bit_laptop.c in the material of the course.', { x: 0.6, y: 6.0, w: 12.1, h: 0.4, fontSize: 16, color: X.G });

  // ──────────────── G20
  s = D.deep(
    'D4.G20',
    'Text left',
    'Faster than what?',
    [
      'This item measures one long sum with 4,096 connections in four ways, on one core of our laptop.',
      `One bit is **${r0(TM['1 bit, XOR and count'].median / TM['32 bits one by one'].median)} times** faster than a simple loop, **${r0(TM['1 bit, XOR and count'].median / TM['32 bits vector'].median)} times** faster than good 32-bit code and **${r0(TM['1 bit, XOR and count'].median / TM['8 bits vector'].median)} times** faster than 8 bits.`,
      'All three are true. Ask “faster than what?”.',
      'For the whole sign reader only a factor of 1.6 over 8 bits is left: unpacking, thresholds and the last layer take time, too. Amdahl again.',
    ],
    `MEASUREMENT
C program, Apple M5 Pro, one core, everything in the cache, median of ten runs with 40 measurements each. Billion connections per second:
one by one, 32 bits: ${TM['32 bits one by one'].median}; vector code, 32 bits: ${TM['32 bits vector'].median}; vector code, 8 bits: ${TM['8 bits vector'].median}; XOR and count: ${TM['1 bit, XOR and count'].median}. The slowest and the fastest of all 400 measurements were ${TM['32 bits one by one'].lowest} and ${TM['32 bits one by one'].highest}, ${TM['32 bits vector'].lowest} and ${TM['32 bits vector'].highest}, ${TM['8 bits vector'].lowest} and ${TM['8 bits vector'].highest}, ${TM['1 bit, XOR and count'].lowest} and ${TM['1 bit, XOR and count'].highest}, because other programs were running.

"ONE BY ONE" means: a loop in which every addition waits for the last one. Many simple programs are like this.

ANOTHER COMPUTER: one core of a server (Intel Xeon, AVX-512): 1.0, 47, 172 and 815. Ratios 840, 17 and 5. ONE BIT CAN ALSO LOSE: with a simple loop over words of 64 bits, without vector instructions, the same server managed only 128 billion, less than good code with 8 bits (172). So the instructions decide, not only the bits.

THE FAMOUS 58: the XNOR-Net paper (2016) reports 58 times faster convolutions on a processor. It is a calculation for one kind of layer (a convolution), and memory is hardly counted. It is no measurement of a whole network.

ON A GRAPHICS CHIP OR AN NPU thousands of ready-made calculators for 8 bits stand still while bits are counted. There one bit often brings nothing. On an FPGA or in a chip of one's own a counting unit is much smaller than a multiplier, so more of them fit. There one bit can win, if the job allows it.

IN THE EXERCISE the factor between 32 bits and one bit is 160, because the imaginary chip has no unit for decimal numbers.`,
  );
  bars(s, {
    series: [{ name: 'billion', labels: ['32 bits, one by one', '32 bits, vector code', '8 bits, vector code', '1 bit, XOR and count'], values: [TM['32 bits one by one'].median, TM['32 bits vector'].median, TM['8 bits vector'].median, TM['1 bit, XOR and count'].median] }],
    x: 5.7, y: 1.3, w: 7.03, h: 4.3, dir: 'bar', cols: [X.T], hi: 590, fmt: '[<10]0.0;0', cf: 16, lf: 18, gap: 45, title: 'Billion connections per second on one core', alt: 'Bar chart: 1.2, 18, 73 and 493 billion connections per second',
  });
  key(s, 'A very large factor often means that the opponent was slow. Ask who it was.', 5.7, 5.72, 7.03, 0.75);
  src(s, `${LAP}, own C program. ${cites('rastegari2016')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G21
  s = D.deep(
    'D4.G21',
    'Text left',
    'How do you train a switch?',
    [
      'This item continues D4.G4 for the extreme case of one bit. Learning changes each weight **a little**, but the slope of the sign function is zero almost everywhere.',
      'So each weight keeps a **hidden decimal number**. The calculation uses its sign, the corrections go to the hidden number.',
      'Backwards one pretends that the sign was a straight line: the **straight-through estimator**.',
      'Now and then a hidden number crosses zero, and the weight flips.',
    ],
    `THE ANIMATION is a real training: 8,832 weights learn the digits of scikit-learn. 26 hidden numbers are shown, each black point is a flip. At the beginning about 200 weights flip per step (2%), at the end about 30.

THE FORMULA: the derivative of b with respect to w is taken as 1 for |w| <= 1 and 0 outside. The same is done for the values between the layers. The hidden numbers are cut off at -1 and +1, otherwise they grow without end and never flip again.

IT IS NO GRADIENT of the real function, but an estimate that usually points in a useful direction (Hinton's lectures; Bengio and others 2013). Another view: the hidden number is a memory for how strongly the network wants the flip.

CONSEQUENCES
- Training needs the full memory with 32 bits. Only the finished network is small. In this way a robot cannot train cheaply on board.
- After training the hidden numbers are thrown away.
- Near the end many weights stand close to zero and flip to and fro. A falling learning rate calms them.`,
  );
  await D.fit(s, G + 'D4_part2_slide34_topic7_ste.gif', 5.7, 1.35, 7.03, 3.97, 'Animation: hidden numbers of 26 weights during training; when a line crosses zero, the weight changes its sign');
  D.card(s, 5.7, 5.42, 7.03, 1.05);
  D.eq(s, 'D4_part2_eq_ste', 5.85, 5.42, { fs: 15, w: 6.73, h: 1.05 });
  src(s, `${cites('bengio2013', 'courbariaux2016')}. Digits: ${cites('sklearn_digits')}.`, 5.7, 6.55, 7.03);

  const TN = SN.train;
  s = D.deep(
    'D4.G21',
    'Title only',
    'Rounding afterwards or training with one bit?',
    null,
    `THE TEST
The sign reader, ten trainings for each kind with other random starting numbers. All of them were tested with the same 6,000 pictures, drawn for the test with other random numbers (left, right, neither of them), so the table shows the luck of the training, not the luck of the test pictures. The training calculates with 64-bit numbers, as Python does. We then stored the ten finished networks with 32 bits and calculated with 32 bits: not one of the 60,000 answers changed. So the first line is right for 32 bits. Rounded to 8 bits means: the weights are rounded, the values between the layers stay decimal numbers. Rounded to one bit means: the weights and the values between the layers become +1 or −1.

32 bits: ${TN['32 bits'].worst} to ${TN['32 bits'].best}%. 8 bits, rounded after training: ${TN['8 bits'].worst} to ${TN['8 bits'].best}%. One bit, trained with the straight-through estimator: ${TN['1 bit'].worst} to ${TN['1 bit'].best}%. One bit, rounded after training: ${TN['1 bit, rounded after training'].worst} to ${TN['1 bit, rounded after training'].best}%.

FOR THE LAST LINE we took the signs of the weights of the finished 32-bit network, let the hidden neurons send only +1 or −1, and measured the thresholds of all neurons again with training pictures. Without new thresholds it would be worse still.

HOW TO READ THE DIFFERENCE: 99.6% and 99.4% sound equal. As errors they are 0.36% and 0.62%: 1.7 times as many wrong signs. For a robot count the errors, not the correct answers.

DOES A WRONG SIGN MATTER? The cart sees each sign many times while it drives towards it. A later right answer for the same wall replaces a wrong one, if there is still enough way to change the side. But this is not always the next picture: the slow programs throw most pictures away, and pictures from the last half metre in front of a sign do not count. A wrong answer close to the wall can decide on which side the cart arrives, and the same mistake in every picture of one sign does.`,
  );
  D.table(
    s,
    [
      ['Sign reader, ten trainings each', 'Mean', 'Worst', 'Best', ],
      ['32 bits', `${TN['32 bits'].mean.toFixed(2)}%`, `${TN['32 bits'].worst.toFixed(2)}%`, `${TN['32 bits'].best.toFixed(2)}%`],
      ['8 bits, rounded after training', `${TN['8 bits'].mean.toFixed(2)}%`, `${TN['8 bits'].worst.toFixed(2)}%`, `${TN['8 bits'].best.toFixed(2)}%`],
      ['1 bit, **trained with one bit**', `**${TN['1 bit'].mean.toFixed(2)}%**`, `${TN['1 bit'].worst.toFixed(2)}%`, `${TN['1 bit'].best.toFixed(2)}%`],
      ['1 bit, rounded after training', `**${TN['1 bit, rounded after training'].mean.toFixed(2)}%**`, `${TN['1 bit, rounded after training'].worst.toFixed(2)}%`, `${TN['1 bit, rounded after training'].best.toFixed(2)}%`],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.8, 2.11, 2.11, 2.11], fs: 21, rowH: [0.6, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, '8 bits could be made afterwards. One bit had to be part of the training.', 0.6, 5.2, 5.95, 1.15, 20);
  key(s, 'Count the errors: 0.62% wrong is **1.7 times** as many as 0.36%.', 6.78, 5.2, 5.95, 1.15, 20);
  src(s, 'Own experiment. Every training was tested with the same 6,000 pictures.');

  // ──────────────── G22
  {
    const w = Object.keys(WI),
      m = (k) => w.map((q) => WI[q][k].mean);
    s = D.deep(
      'D4.G22',
      'Text left',
      'Width against bits',
      [
        'This item asks what single bits cost in quality, first in a small test, then for photos.',
        'Digits with 8 × 8 points, two hidden layers of equal width, 20 repetitions.',
        `With 16 neurons the network with one bit reads ${r1(WI[16]['1 bit'].mean)}% of the digits, the one with 32 bits ${r1(WI[16]['32 bits'].mean)}%. With 512 neurons the difference is ${r1(WI[512]['32 bits'].mean - WI[512]['1 bit'].mean)} points.`,
        `At least 96.9%: with 8 bits 16 neurons are enough (${r1(WI[16].kB['8 bits'])} kB), with one bit it takes **128** (${r1(WI[128].kB['1 bit'])} kB).`,
      ],
      `MEAN OF 20 REPETITIONS, 600 test digits each (32 bits / 8 bits / 1 bit)
${w.map((q) => `${q} neurons: ${WI[q]['32 bits'].mean} / ${WI[q]['8 bits'].mean} / ${WI[q]['1 bit'].mean}% (standard deviation ${WI[q]['32 bits'].sd} / ${WI[q]['8 bits'].sd} / ${WI[q]['1 bit'].sd}); memory ${WI[q].kB['32 bits']} / ${WI[q].kB['8 bits']} / ${WI[q].kB['1 bit']} kB`).join('\n')}

THE SAME QUALITY: first choose a goal, then look for the smallest network that reaches it.
Goal 96.9%: 32 bits 16 neurons, ${WI[16].kB['32 bits']} kB; 8 bits 16 neurons, ${WI[16].kB['8 bits']} kB; one bit 128 neurons, ${WI[128].kB['1 bit']} kB.
Goal 98.3%: 32 bits 64 neurons, ${WI[64].kB['32 bits']} kB; 8 bits 64 neurons, ${WI[64].kB['8 bits']} kB; one bit 512 neurons, ${WI[512].kB['1 bit']} kB.
So one bit needed 8 times more neurons here. That is less memory than with 32 bits for the first goal, a little more for the second, and 2 to 4 times MORE than with 8 bits for both. Only the weights are counted; thresholds come on top. We tested only widths that double, so the numbers are rough. "32 times smaller" is true for a weight, not for a job.

DETAILS: the training calculates with 64-bit numbers. We stored all 120 finished networks with 32 bits and calculated again: not one of the 72,000 answers changed. The kB are calculated from the number of weights. Inputs have 17 brightness levels; all weights and all hidden values of the binary network are +1 or -1; batch normalisation in both kinds; 8 bits: the finished network was rounded. Each repetition divides the pictures anew into 1,197 for training and 600 for the test.

FOR A PROJECT: the same test with 4 bits, and with the arrow pictures of the exercise.`,
    );
    LINE(s, [['32 bits (behind 8 bits)', m('32 bits')], ['8 bits', m('8 bits')], ['1 bit', m('1 bit')]], w, {
      x: 5.7, y: 1.3, w: 7.03, h: 4.3, cols: [HX.g, HX.a, HX.t], lo: 80, hi: 100, step: 5, xt: 'Neurons in each hidden layer', title: 'Correct digits, in % (the axis begins at 80)', alt: 'Line chart: networks with 32, 8 and 1 bit; the one with one bit catches up with more neurons',
    });
    key(s, 'For the same quality one bit needed **more** memory than 8 bits here.', 5.7, 5.72, 7.03, 0.75);
    src(s, `Own experiment, 20 repetitions. Digits: ${cites('sklearn_digits')}.`, 5.7, 6.55, 7.03);
  }

  s = D.deep(
    'D4.G22',
    'Text left',
    'Photos of a thousand kinds: four years of progress',
    [
      'In the test ImageNet a network must name one of 1,000 kinds of things. Early binary networks were far behind.',
      '**First and last layer** keep more bits.',
      '**Shortcuts** carry exact values past each binary layer.',
      '**Thresholds** are learned.',
      '**A teacher** network shows the answers (distillation).',
      'With these ideas the distance to the twin with 32 bits fell to 3 points.',
    ],
    `THE CHART is drawn by us with values of the ReActNet paper (Liu and others, 2020): first answer correct on ImageNet. The binary networks stand in its table 1, the network with ordinary numbers (72.4) in table 2.
XNOR-Net (2016) 51.2; Bi-Real Net (2018) 56.4; Real-to-Binary (2020) 65.4; ReActNet-A (2020) 69.4; ReActNet-C (2020) 71.4. The first three are made from ResNet-18, which reaches 69.3 with 32 bits. ReActNet-A is built like MobileNet; the paper gives 72.4 for "the corresponding real-valued network".

COMPARE WITH THE TWIN: ReActNet-C beats ResNet-18, but it is another and larger network. The fair difference for ReActNet-A is 72.4 - 69.4 = 3 points.

HOW IT WAS TRAINED: in two steps (section 5.1). First only the values between the layers have one bit and the weights are decimal numbers. Then the training goes on with one bit for both.

WHERE IS INFORMATION LOST? A sum of 256 products of +1 and -1 can have 257 values; the sign makes two out of them. The shortcut of Bi-Real Net carries the sum itself past the sign.

COUNTING THE COST: the papers count "OPs" = bit operations / 64 + ordinary operations. The first and last layer and the shortcuts still need ordinary ones, so the binary part is only a part of the cost.

WHY IS NOT EVERYTHING BINARY? Most chips for networks are built for 8 bits. There an 8-bit network is about as fast, easier to train and better.`,
  );
  bars(s, {
    series: [{ name: '%', labels: ['XNOR-Net 2016', 'Bi-Real Net 2018', 'Real-to-Binary 2020', 'ReActNet-A 2020', 'its twin, 32 bits'], values: [51.2, 56.4, 65.4, 69.4, 72.4] }],
    x: 5.7, y: 1.3, w: 7.03, h: 4.3, dir: 'bar', cols: [X.T], hi: 85, fmt: '0.0', cf: 16, lf: 18, gap: 45, title: 'First answer correct on ImageNet, in %', alt: 'Bar chart: 51.2, 56.4, 65.4, 69.4 and 72.4 percent',
  });
  key(s, 'The harder the job, the more one bit costs: 0.3 points for our arrows, 3 points for photos.', 5.7, 5.72, 7.03, 0.75);
  src(s, `Values: ${cites('liu2020')}, tables 1 and 2. Chart: drawn for this course.`, 5.7, 6.55, 7.03);

  // ──────────────── G23
  s = D.deep(
    'D4.G23',
    'Text left',
    'What “1 bit” means in language models',
    [
      'This item sorts the words. A well-known “1-bit” language model, BitNet b1.58, has weights with **three** values: −1, 0 and +1.',
      'The values between the layers keep 8 bits. So XOR and counting are not enough.',
            '2 billion such weights need **0.4 GB** if packed tightly. The table of words, the scales and the working memory come on top.',
    ],
    `WHY 1.58? log2(3) = 1.585: a weight with three possible values carries at most so many bits of information. In practice 2 bits, or five weights in 8 bits (3^5 = 243 fits into 256): 1.6 bits each. 2 billion x 1.6 / 8 = 0.4 GB.

NOTHING TO MULTIPLY holds for the long sum only. The scales around it are still multiplied.

THE ZERO matters: a binary network cannot switch off a connection, a ternary one can.

VALUES OF THE AUTHORS (technical report 2025, arXiv 2504.12285): 2 billion weights, trained from the beginning with ternary weights on 4 trillion tokens. 0.4 GB without the word table, against 2.6 GB for Qwen2.5 with 1.5 billion weights at 16 bits. Mean score in their tests 54.2 against 55.2. 29 ms per token on a laptop processor (Intel i7-13800H, 8 threads), with their own program. Independent measurements would be better.

THE RULE FROM PART 1: tokens per second at most = memory speed / size. 102 / 0.4 = 255 per second at most on an Orin Nano. The same reason again: less to fetch.

CLASSIFY: "weights +1/-1, values with 8 bits": binary weights, third row.`,
  );
  D.table(
    s,
    [
      ['Name', 'Weights', 'Values', 'Inside the sum'],
      ['**Ordinary**', '32 or 16 bits', '32 or 16 bits', 'multiply, add'],
      ['**8 bits**', '8 bits', '8 bits', 'multiply small numbers, add'],
      ['**Binary weights**', '−1, +1', '8 bits or more', 'add or subtract'],
      ['**Ternary** (BitNet b1.58)', '−1, 0, +1', '8 bits', 'add, subtract or skip'],
      ['**Binary** (XNOR-Net)', '−1, +1', '−1, +1', 'XOR and count'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.15, 1.4, 1.45, 2.03], fs: 16, rowH: [0.45, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'When you read “1 bit”, ask: the weights, or also the values? Two levels or three?', 5.7, 5.45, 7.03, 0.95);
  src(s, `${cites('ma2025', 'rastegari2016')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G24
  s = D.deep(
    'D4.G24',
    'Text left',
    'Another machine made of bits',
    [
      'This item is for the curious. A **cellular automaton**, here the simplest kind, is a row of cells, each 0 or 1. In every step a cell looks at itself and its two neighbours, and one rule gives its new value.',
      'Three cells have 8 patterns. The rule gives a bit for each: 8 bits, a number from 0 to 255.',
      '**Rule 110** can in principle calculate everything that a computer can.',
      'One word holds 64 cells, and all of them change at the same time.',
    ],
    `NUMBER OF A RULE: the new value for 111, 110, 101, 100, 011, 010, 001, 000, read as a binary number. Rule 110 is 01101110.

FORMULAS, checked for all 8 patterns. Rule 30: new = left XOR (middle OR right). Rule 110: new = (middle OR right) AND NOT (left AND middle AND right).

64 CELLS AT ONCE: l and r are the word shifted by one place, with the bit from the neighbouring word. Rule 30 is then two operations: l ^ (c | r).

RULE 110 is computationally universal (Cook 2004). "In principle" is important: a useful calculation needs an enormous row of cells.

IN ROBOTICS: models of traffic, crowds and fire, where a cell is a piece of road, a person or a tree. Making the walls in a map thicker by one square per step (C4) is also such a rule, in two dimensions.

IN CLASS: 15 students stand in a row. Rule 90: stand up if exactly one of your two neighbours is standing. Start with one standing student in the middle and clap for each step.`,
  );
  await D.fit(s, G + 'D4_part2_slide38_topic7_ca.gif', 5.7, 1.35, 7.03, 4.08, 'Animation: the patterns of rule 30 and rule 110 grow line by line from a single cell');
  D.code(s, `// rule 30 for 64 cells (l, r: shifted by one place)
new = l ^ (c | r);`, 5.7, 5.52, 7.03, 0.95, 15);
  src(s, `Rule 110: ${cites('cook2004')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G24',
    'Title only',
    'Can one neuron do a rule?',
    null,
    `CELLULAR AUTOMATON AND NEURON
One step of the automaton is a convolution of width 3 followed by a table with 8 entries. A neuron with a threshold calculates w1 l + w2 c + w3 r >= t. Can it give the same table?

COUNT: we tried all whole-number weights from -3 to 3 and all thresholds. 104 of the 256 rules are possible. This is the known number of Boolean functions of three variables that one threshold can separate.
WITH WEIGHTS +1 AND -1 ONLY, as in our binary network, 26 rules are left.

NOT POSSIBLE: rule 90 (left XOR right), rule 30, rule 110. Rule 90 is the XOR problem of the perceptron. In rule 110 the pattern 111 is an exception that no single threshold gives.

POSSIBLE: rule 232, the majority of the three cells: weights 1, 1, 1, threshold 2.

WITH TWO LAYERS every rule is possible: one neuron for each pattern that gives 1, and an OR.

WHAT IT TEACHES: one layer of a binary network is poor. Its power comes from depth, not from the single neuron. The same is true for ordinary networks.

EXERCISE: find weights and a threshold for rule 128 (all three are 1) and rule 254 (at least one is 1).`,
  );
  // above: the 8 patterns as three small squares; below: the new value of the middle cell for three rules
  const cell = (x, y, a, on, col) => s.addShape(S.rect, { x, y, w: a, h: a, fill: { color: on ? col : 'FFFFFF' }, line: { color: '9FB1BE', width: 1 }, objectName: on ? 'cell 1' : 'cell 0' });
  D.card(s, 0.6, 1.35, 12.13, 2.75);
  D.txt(s, 'Left, middle, right', { x: 0.85, y: 1.45, w: 3.4, h: 0.45, fontSize: 18, valign: 'middle' });
  [7, 6, 5, 4, 3, 2, 1, 0].forEach((p, i) => [4, 2, 1].forEach((b, k) => cell(4.4 + i * 1.03 + k * 0.26, 1.54, 0.26, p & b, '17212B')));
  [
    ['**Rule 232**, the majority', 232, HX.k],
    ['**Rule 90**, left XOR right', 90, HX.a],
    ['**Rule 110**', 110, HX.a],
  ].forEach(([n, rule, col], q) => {
    const y = 2.05 + q * 0.66;
    D.txt(s, n, { x: 0.85, y, w: 3.5, h: 0.55, fontSize: 18, valign: 'middle' });
    [7, 6, 5, 4, 3, 2, 1, 0].forEach((p, i) => cell(4.4 + i * 1.03 + 0.19, y + 0.07, 0.4, (rule >> p) & 1, col));
  });
  big(s, 0.6, 4.3, 3.7, '104 of 256', 'rules need only one neuron. With weights +1 and −1 only: 26', X.T, 1.6);
  key(s, '**Rule 232:** yes. Weights 1, 1, 1 and the threshold 2.', 4.53, 4.3, 3.98, 1.6, 19);
  key(s, '**Rules 90 and 110:** no. They need two layers.', 8.75, 4.3, 3.98, 1.6, 19);
  D.txt(s, 'One binary neuron is poor. The power comes from many of them in several layers.', { x: 0.6, y: 6.1, w: 12.1, h: 0.4, fontSize: 19, bold: true });
  src(s, 'Filled: 1. Empty: 0. Own count: all whole-number weights from −3 to 3 and all thresholds.');

  // ──────────────── G25
  s = D.deep(
    'D4.G25',
    'Text left',
    'The spiking neuron as an equation',
    [
      'This item gives the model behind the animation, one flight with it, and the chips.',
      'The voltage v follows the input I with the time constant τ. At the threshold 1 the neuron sends a spike and v goes back to 0.',
      'Input below 1: the voltage never reaches the threshold. **No spike, ever.**',
      'Above 1 the time between two spikes follows from the solution of the equation.',
    ],
    `LEAKY INTEGRATE-AND-FIRE
Between spikes with constant input: v(t) = I (1 - exp(-t / tau)). Setting v = 1 gives T = tau ln(I / (I - 1)).
With tau = 20 ms: I = 1.35 gives 27.0 ms (37 spikes per second), I = 2.6 gives 9.7 ms (103 per second). The animation shows 4 spikes in 110 ms and 8 in 80 ms.

ON A CHIP the equation runs in steps: v = a v + sum of the weights of the inputs that have just sent a spike. A spike is always 1, so its weight is added as it is. The leak (a v) still costs a small multiplication or a shift, also for a silent neuron. Some chips do it in every step, others only when the next spike arrives.

ENERGY ARGUMENT: an ordinary layer needs n x m multiply-and-add in every step. A spiking layer needs s x m additions, s = number of spikes. It pays if s is much smaller than n. If every neuron fires in every step, spikes are the worse choice.

TRAINING: the spike is a step, its slope is zero. As with binary networks one uses a smooth function backwards; here it is called a surrogate gradient.

REAL NERVE CELLS are far more complicated. "Neuromorphic" means "shaped like nerves". It is a source of ideas, not a copy.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'D4_part2_eq_lif', 5.9, 1.35, { fs: 21, w: 6.63, h: 1.25 });
  D.card(s, 5.7, 2.8, 7.03, 1.35);
  D.eq(s, 'D4_part2_eq_rate', 5.9, 2.8, { fs: 24, w: 6.63, h: 1.35 });
  D.table(
    s,
    [
      ['Input I (τ = 20 ms)', 'Time between two spikes', 'Spikes per second'],
      ['0.8', 'no spike', '0'],
      ['1.35', '27 ms', '37'],
      ['2.6', '9.7 ms', '103'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [2.4, 2.6, 2.03], fs: 18, rowH: [0.52, 0.5, 0.5, 0.5] },
  );

  s = D.deep(
    'D4.G25',
    'Text left',
    'A drone that flies with spikes',
    [
      'Delft, 2024: an event camera looks at the ground. A spiking network on the chip Loihi estimates the movement, about 200 times per second.',
      'On the test bench one answer of the network needed about **3,000 times** less energy than on a small graphics chip.',
      'But the board needs 0.94 W even when idle. With the **whole board** the factor is about **46**.',
    ],
    `VALUES FROM THE PAPER (Paredes-Valles and others 2024, bench test, network only, without the input and output and without preparing the events)
Loihi: idle 0.935 to 0.938 W, running 0.945 to 0.947 W; 1,637, 411 and 274 answers per second for three data sets with more and more movement; 7.2, 20.6 and 27.2 microjoules per answer above idle.
Jetson Nano, 5 W mode, the data set with the most movement: idle 1.030 W, running 2.238 W, 14 answers per second, 86,188 microjoules per answer above idle. 10 W mode: 2.99 W, 25 per second, 76,522.

OUR CALCULATION
Above idle: 86,188 / 27.2 = 3,170.
Whole board: Loihi 0.946 W / 274 per s = 3.5 mJ; Jetson Nano 2.238 W / 14 per s = 160 mJ. Ratio 46.

THE NETWORK for the movement has 28,800 neurons.

THE TEST BENCH IS NOT THE DRONE: the test used a board with 32 Loihi chips and data that already lay in memory. The drone carries a small board with two chips and gives about 200 answers per second.

ALSO REMEMBER: the Jetson Nano is a small graphics chip from 2019, and the network was made for spikes. An ordinary network for the same job on a newer chip was not measured.

DOES THE DRONE FLY LONGER? Hardly. Its motors need far more than one watt.

THE GAIN BECOMES REAL when the chip also sleeps cheaply, or when a sensor must be awake for months.`,
  );
  D.table(
    s,
    [
      ['The same network on', 'Spiking chip (Loihi)', 'Small graphics chip'],
      ['Doing nothing', '0.94 W', '1.03 W'],
      ['Working', '0.95 W', '2.24 W'],
      ['Answers per second', '274', '14'],
      ['Energy of one answer, above idle', '27 µJ', '86,000 µJ'],
      ['Energy of one answer, whole board', '**3.5 mJ**', '**160 mJ**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.03, 2.0, 2.0], fs: 17.5, rowH: [0.8, 0.6, 0.6, 0.6, 0.78, 0.78] },
  );
  key(s, 'Read both numbers: what the network adds, and what the whole board needs.', 5.7, 5.65, 7.03, 0.8);
  src(s, `${cites('paredesvalles2024')}, table 2, fast movement, Jetson Nano in its 5 W mode. Last row: calculated by us.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D4.G25',
    'Title only',
    'Who builds such chips?',
    null,
    `CHIPS FOR SPIKES (sources read in December 2026)
LOIHI 2, Intel: a digital research chip. Hala Point is a system with 1,152 of them and 1.15 billion neurons, in a case as large as a microwave oven, at Sandia National Laboratories (2024). Intel gives it to research groups.
SPINNAKER 2, Dresden: 153 small Arm processors on a chip, freely programmable, made for simulating large networks of nerve cells.
SPECK, SynSense: an event camera and a spiking network with up to 328,000 neurons on one chip. The maker speaks of milliwatts.
AKIDA, BrainChip: digital, works with events, can learn on the chip, meant for products.

WE LEFT OUT numbers for connections and watts of Hala Point: we could not check them in a public source that programs may read.

FOR ORDINARY PICTURES, 30 per second, an ordinary NPU is simpler and usually the better choice today. Spiking chips are interesting when little happens for a long time and the answer must then come at once: a sensor that waits for one noise, a fast drone with an event camera.

NEUROMORPHIC IS NOT the same as binary, not the same as analogue, and not the same as an NPU.

FOR A PROJECT no chip is needed: simulators such as Norse, snnTorch or Lava run on a laptop.`,
  );
  D.table(
    s,
    [
      ['Chip', 'What it is', 'For whom'],
      ['**Loihi 2** (Intel)', 'Digital chip for research. The system Hala Point has 1,152 of them and 1.15 billion neurons', 'research groups'],
      ['**SpiNNaker 2** (Dresden)', '153 small Arm processors on one chip, freely programmable', 'research, simulation of brains'],
      ['**Speck** (SynSense)', 'Event camera and up to 328,000 neurons on one chip', 'products that watch something'],
      ['**Akida** (BrainChip)', 'Digital chip that works with events and can learn', 'products'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 6.1, 3.03], fs: 19, rowH: [0.55, 0.85, 0.75, 0.75, 0.75] },
  );
  key(s, 'Good for: long silence, then a fast answer. For 30 ordinary pictures per second take an ordinary network chip.', 0.6, 5.45, 12.13, 1.0, 20);
  src(s, `As of December 2026. ${cites('openneuromorphic', 'singer2024')}.`);

  await D.save(path.join(__dirname, '../decks/D4_2_One_Model_a_Thousand_Robots.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
