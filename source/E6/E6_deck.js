// Lecture E6 "Who may move my robot?", one deck.   node E6/E6_deck.js   ->  decks/E6_Who_May_Move_My_Robot.pptx
// Order: opening, E6.1 to E6.6, exercise, wrap-up, Go deeper (E6.G1 to E6.G12).
// Scope: protection only. How a team keeps its robot safe from unwanted access. Dangers are named in one general sentence.
// Numbers: E6/E6_numbers.py; exercise: E6_webots_experiments.py (30 days) and E6_webots_traces.py. Pictures: README.md in this folder.
const fs = require('fs'),
  path = require('path');
const NAME = 'Who may move my robot?';
const H = require('../lib/head.js')('E6', NAME, 0, 'E6_title_picture.jpg');
const { D, pres, X, A, G, md, W, src, cap, cites } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const J = rd('E6_numbers.json'),
  RUN = rd('E6_webots_runs.json'),
  TR = rd('E6_webots_traces.json');
const AMBER = 'B9770E',
  GRN = '1E7A44',
  RED = 'B5301A'; // text colours that are dark enough on white
const E = 'E6_eq_';
// one setting of the exercise, all days in Webots
const Q = (name) => {
  const r = Object.values(RUN[name]),
    s = (k) => r.map((q) => q[k]).sort((a, b) => a - b),
    mid = (v) => Math.round((v[Math.floor((v.length - 1) / 2)] + v[Math.ceil((v.length - 1) / 2)]) / 2);
  return { n: r.length, wrong: mid(s('wrong')), good: mid(s('good')), clean: r.filter((q) => q.touches === 0).length, tea: r.filter((q) => q.end === 'arrived').length, bad: r.filter((q) => q.touches > 0).length };
};
const N0 = Q('1 as delivered'),
  N1 = Q('2 names'),
  N2 = Q('3 checksum'),
  N3 = Q('3 key'),
  N4 = Q('4 numbers alone'),
  N5 = Q('5 only the checks'),
  N6 = Q('5 checks and lowest layer'),
  N7 = Q('6 lowest layer'),
  N8 = Q('7 battery, from one'),
  N9 = Q('7 battery, clock'),
  N10 = Q('8 one key');
const DAYS = N0.n;
// experiment 9: key, numbers and one rule of the lowest layer
const NINE = (rule) => {
  const q = Object.entries(RUN['9 key, numbers, ' + rule]),
    bad = q.filter((d) => d[1].touches > 0).map((d) => +d[0]).sort((u, v) => u - v);
  return { n: bad.length, list: bad.length ? 'days ' + bad.join(', ') : 'none', fast: Math.max(...q.map((d) => d[1].fastest)).toFixed(1) };
};
// day 1: how long after the last accepted command before the silence of the radio does the cart stand (slower than 0.02 m/s and 0.05 rad/s)?
// track: time, x, y, heading, speed (smoothed), speed of turning, speed in this step
const T1 = TR['5 checks and lowest layer | day 1'],
  ours = T1.lines.filter((q) => !q[2]).map((q) => q[0]),
  gapAt = ours.find((q, i) => ours[i + 1] - q > 1.5),
  STAND = (Math.round((T1.track.find((p) => p[0] > gapAt && p[6] < 0.02 && p[5] < 0.05)[0] - gapAt) * 100) / 100 + 0.001).toFixed(1);
const DAY200 = rd('E6_days.json'),
  D200 = DAY200.days,
  C200 = DAY200.runs['6 lowest layer'].filter((q) => q.touches === 0).length;
const top = (name) => Math.max(...Object.values(RUN[name]).map((q) => q.fastest)).toFixed(2),
  VMAX = top('5 checks and lowest layer'),
  VLOW = top('6 lowest layer');
// day 1 with all six protections: what was refused, counted from the record of the run
const DAY1 = (() => {
  const L = TR['5 checks and lowest layer | day 1'].lines,
    n = (who) => L.filter((l) => l[1] === who && l[2]).length;
  return { all: L.length, refused: L.filter((l) => l[2]).length, copy: n('copy'), ward: n('next ward'), old: n('old'), damaged: n('damaged'), sleeve: L.filter((l) => l[1] === 'too fast' && !l[2]).length, end: Math.round(L[L.length - 1][0]) };
})();
// days on which the cart touches something before the sleeve pushes the speed
const FIRST = rd('E6_webots_first_touch.json'); // day: [first touch or null, start of the sleeve]
const SIL = Object.values(FIRST).filter(([f, sl]) => f && f < sl).length;
if (process.argv.includes('--numbers')) {
  console.log({ N0, N1, N2, N3, N4, N5, N6, N7, N8, N9, N10 });
  process.exit();
}
const T_ = J.times_us || {};
const us = (k) => { const v = Array.isArray(T_[k]) ? T_[k][0] : T_[k]; return v === undefined ? '?' : v < 10 ? v.toFixed(1) : String(Math.round(v)); };
// one key sentence in a card
const key = (s, t, y, h, o = {}) => {
  D.card(s, o.x ?? 5.7, y, o.w || 7.03, h);
  D.txt(s, t, { x: (o.x ?? 5.7) + 0.25, y, w: (o.w || 7.03) - 0.5, h, fontSize: o.fs || 18, valign: 'middle' });
};
const wide = (s, t, y = 5.85, h = 0.8, fs_ = 18) => key(s, t, y, h, { x: 0.6, w: 12.13, fs: fs_ });
const gain = (s, t, o = {}) => D.txt(s, `//${t}//`, { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G, ...o }); // first line of a Go deeper item
const more = (s, t) => src(s, 'More in ' + t + '.', 0.6, 6.75, 7); // link to another lecture: a grey line, because buttons only work inside one file
const table = (s, rows, o = {}) => D.table(s, rows, { x: 0.6, y: 1.35, w: 12.13, rowH: 0.62, fs: 16, ...o });
const bars = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, series.map((q) => ({ name: q[0], labels, values: q[1] })), {
    x, y, w, h, barDir: o.dir || 'bar', barGrouping: 'clustered', chartColors: o.colors || series.map((q) => H.HX[q[2]] || q[2]), barGapWidthPct: o.gap ?? 45, ...D.chartFonts,
    showValue: true, dataLabelFontSize: 15, dataLabelColor: X.INK, dataLabelFormatCode: o.fmt || 'General', dataLabelPosition: 'outEnd',
    catAxisLabelFontSize: 15, catAxisOrientation: o.dir === 'col' ? 'minMax' : 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: o.hi,
    showLegend: series.length > 1, legendPos: 'b', legendFontSize: 15, legendColor: X.INK,
    showTitle: true, title: o.title, titleFontSize: 15, titleColor: X.INK, altText: o.alt || o.title, objectName: o.title,
  });
// three or four cards in a row: [head, text, colour, icon]
const cards = async (s, list, y, h, o = {}) => {
  const gap = 0.2,
    w = (12.13 - gap * (list.length - 1)) / list.length;
  for (const [i, r] of list.entries()) {
    const x = 0.6 + i * (w + gap);
    D.card(s, x, y, w, h);
    if (r[3]) await D.icon(s, r[3], x + 0.25, y + 0.25, 0.65, r[4] || '5F6E7B', r[0]);
    D.txt(s, r[0], { x: x + (r[3] ? 1.1 : 0.25), y: y + 0.25, w: w - (r[3] ? 1.3 : 0.5), h: 0.65, fontSize: o.f1 || 20, bold: true, color: r[2] || X.INK, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: y + 1.05, w: w - 0.5, h: h - 1.2, fontSize: o.f2 || 17, paraSpaceAfter: 6 });
  }
};

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture E6', 'Robot security', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
E3 asked: what if the robot makes a mistake? Today we ask: what if a command, a file or a visitor is not what it seems to be?

HOW E6 IS DIVIDED
Six topics, E6.1 to E6.6. They follow a command on its way: what is there to protect, who sends it, is it real, which program receives it, what if all of this was wrong, and who looks after it for ten years. Then the exercise, and the pages for reading.

TWO LAYERS
The slides up to “Sources” are for everybody. The violet slides after “Go deeper” (E6.G1 to E6.G12) are for readers who want keys with numbers, certificates, protected ROS 2, standards and laws. A violet button at the bottom of a slide jumps there, another one brings you back.

WHAT THIS LECTURE IS: a course on protection, as a course on fire safety teaches exits and alarms. It is written for the team that builds or runs a robot. We do not discuss how somebody could break into a system. If students ask, bring the question back to the owner: “How would we notice it, and what would still hold?”

WHAT THEY NEED: messages between programs (C1), the watchdog (C1.4), hazard and risk (E3.1), fail-safe and the guardian (E3.5, E3.6).`,
  );

  // FIGURE E6_opening_who_sent_it.gif | E6/E6_animations.py opening
  s = D.slide(
    'Text left',
    'The robot drives away with our tea',
    [
      'A helper robot waits on our ward with a cup of tea. It is **robot 12**.',
      'On the next ward a nurse takes her new tablet and sends her robot to the kitchen. The tablet was set up yesterday, with a wrong number.',
      'Robot 12 hears a command for robot 12, and it obeys.',
      'Nobody wanted to do harm. But our robot could not ask: **who are you, and may you send me?**',
    ],
    `THE ROBOT DRIVES AWAY WITH OUR TEA (3 min)
Play the animation twice. First without words. Ask: “Who has made a mistake?”
Collect answers: the nurse of the next ward, the person who set up the tablet, the maker of the robot. All of them are a little right.
Then the point: the robot did what it was told. A program that obeys every command that fits its number has no way to notice the mistake.
This story comes back in every topic of today, and it is the first accident in the exercise.
The robot is the helper of E3, with its tray and its camera.
The scene is invented. We use an accident on purpose: most of the protections of today help against accidents and against bad intentions in the same way.`,
  );
  await H.fig(s, G + 'E6_opening_who_sent_it.gif', 'Animation: a robot with the number 12 waits beside a nurse. A tablet on the next ward, also set to number 12, sends a command, and the robot drives away with the tea', {
    key: 'The tea is gone, and a heavy robot drives through **the wrong corridor**.',
  });

  s = D.slide(
    'Text top',
    'Your phone already does most of this',
    ['A phone is protected in many small ways, and you use them every day. A robot needs the same ones.'],
    `YOUR PHONE (3 min)
Ask before you show the table: “How does your phone know that it is you? What happens if you lose it?”
Then go through the rows. Each row is one topic of today.
The last line is the difference. If a phone is misused, somebody loses money or pictures. That is bad enough. If a robot is misused, something heavy can move beside a person.
This is why E6.5 exists. A phone does not need a speed limit.`,
  );
  table(
    s,
    [
      ['What your phone does', 'The question for a robot', 'Topic'],
      ['It asks for a code or a finger', 'Who are you, and what may you do?', 'E6.2'],
      ['It marks a call from an unknown number', 'Is this message real, and is it new?', 'E6.3'],
      ['It installs only checked updates', 'Is this update ours?', 'E6.4'],
      ['You can lock it when it is lost', 'What if I was wrong?', 'E6.5'],
      ['One day it gets no more updates', 'Who looks after it for ten years?', 'E6.6'],
    ],
    { y: 2.0, colW: [5.3, 5.53, 1.3], rowH: 0.58, fs: 18 },
  );
  wide(s, 'There is one difference. A phone shows things. **A robot moves.**', 5.75, 0.85, 20);

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (2 min)
Read the six questions aloud.
MINUTES: opening 10, then 37 + 33 + 45 + 24 + 36 + 28 for the topics, exercise and end 38, together 251 minutes with the questions to the class. If you have 240, give “Check yourself” and its answers as homework (13 minutes).
Suggested split: two sessions of about two hours, the first one up to the end of E6.3 (125 minutes).
THE EXERCISE: the guesses are collected at the end of E6.1, before the first result is shown. If you can, let the students do experiments 1 to 4 before E6.3.
SHORT VERSION (2 hours): slides 2 to 4; from E6.1 four things, safety and security, all doors, layers; from E6.2 a name is no proof, one key for each device, who may do what; from E6.3 four worries, the seal, old commands, seal first; from E6.4 the way of an update; all of E6.5 except the record; from E6.6 the long life and the law; the results of the exercise.
WHERE IT GOES ON: E4 explains parts lists, fingerprints and the staged release of updates. E6 uses these words with one line of explanation.`,
  );
  H.roadmap(
    s,
    [
      ['E6.1', 'What is there to protect?', 'People, movement, pictures, the program, and all the doors to them', '37 min', X.INK],
      ['E6.2', 'Who are you, and what may you do?', 'Names, keys, rights, and the least that is enough', '33 min', X.T],
      ['E6.3', 'Is this message real, and is it new?', 'Checksum, seal, number and encryption', '45 min', X.S],
      ['E6.4', 'Is this update ours?', 'Signed updates, a way back, and a checked start', '24 min', AMBER],
      ['E6.5', 'What if I was wrong?', 'Limits in the lowest layer, records, a plan for the bad day', '36 min', X.A],
      ['E6.6', 'Who looks after it for ten years?', 'People, service visits, the last day, and the law', '28 min', X.INK],
    ],
    12.13,
    0.8,
    0.89,
    1.35,
  );

  D.courseMap(
    'E6',
    `COURSE MAP (1 min)
E6 follows E3 (safety) and stands before E7, E4 and E5 in the reading order.
It uses the messages of C1, the fault handling of C6, the fleet of E1 and the safety ideas of E3.
E4 comes later. It explains how a team keeps a list of all parts and how it brings updates to many robots.`,
  );

  // ═════════════════════════════ E6.1
  D.section('E6.1  What is there to protect?', 'E6.1');
  s = H.opener('E6.1', 'What is there to protect?', ['Four things are worth a lock.', 'Every way in is a door.', 'A door without a use stays closed.'], 'About 37 minutes', `E6.1 WHAT IS THERE TO PROTECT? (37 min with this slide)
Goal: they can name the four things, draw all doors of a robot, and explain how safety and security belong together.`);
  await D.fit(s, A + 'E6_topic1_opener.png', 7.15, 0.9, 5.5, 5.7, 'A house with four doors in four colours and a robot inside');

  // FIGURE E6_topic1_four_things.png | E6/E6_pictures.py four
  s = D.slide(
    'Text left',
    'Four things are worth protecting',
    [
      'Before you buy a lock, ask what is behind the door. On our robot there are four things.',
      '**The people.** A heavy robot that moves at the wrong moment can hurt somebody.',
      '**The movement.** If the robot stands still or drives away, the work stops.',
      '**The pictures.** The camera sees bedrooms and faces.',
      '**The program.** With its maps and settings it decides about the other three.',
    ],
    `FOUR THINGS (3 min)
Ask first: “What would you miss most if somebody else had this robot for one hour?” Usually somebody says “the robot itself”. Then ask for the rest.
People come first. This is the order in which we decide when two protections disagree.
Movement: a robot that does nothing is also a loss. Security people call this availability. In a hospital it can matter that the medicine arrives.
Pictures: also maps, times and habits. A map with the word “bedroom” says something about a person (D2.5, D4.6).
Program: settings count as program. A speed limit in a file is a part of it.
Other lists exist, for example “confidentiality, integrity, availability”. Our four things say the same for a machine that moves, and they are easier to remember.`,
  );
  await H.fig(s, A + 'E6_topic1_four_things.png', 'The helper robot with a tray in the middle; around it a person, a camera picture of a bedroom, an arrow for the movement, and lines for the program', {
    key: 'Through **the program** you often reach the other three.',
  });

  // FIGURE E6_topic1_safety_and_security.png | E6/E6_pictures.py safety
  s = D.slide(
    'Text left',
    'Safety and security look in two directions',
    [
      '**Safety:** the robot must not harm people, even if a part breaks or a program has a fault. This was lecture E3.',
      '**Security:** only the right people and programs may command the robot and read its data.',
      'In everyday Turkish, //güvenlik// is used for both. English has two words, and engineers keep them apart.',
      'But they meet at the wheels. A command from the wrong person can make a safe robot dangerous.',
    ],
    `SAFETY AND SECURITY (4 min)
Let the students find the word in their own languages. Turkish: güvenlik is used for both; in machine law safety is often emniyet. German has one word, Sicherheit.
Draw the two arrows on the board and leave them there.
A question for the class: “A child presses all buttons of the tablet. Is this safety or security?” Both answers have good reasons. The protection is the same: rights and limits.
Important for later: E3 built a claim tree, “the robot is safe because ...”. Each branch assumes that the program is the one that was tested. Security keeps this assumption true.
The new European standard EN 50742:2026 is about this meeting point: protection of machines against corruption (E6.G12).`,
  );
  await H.fig(s, A + 'E6_topic1_safety_and_security.png', 'Two rows. Safety: an arrow from the robot to a person, with the word faults. Security: an arrow from an unknown person to the robot, with the words wrong commands', {
    key: 'A robot is safe only if **others cannot change its safety**.',
  });

  s = D.slide(
    'Text top',
    'Sometimes the two pull in different directions',
    ['Security wants fewer people at the door. Safety wants help to arrive quickly. We decide this on a calm day, before anything happens.'],
    `TWO DIRECTIONS (3 min)
Cover the last column. Let the students decide for each row, then show it.
Row 1: we talk about the button on the robot, with its own wire. If it asked for a password, it would be secure and dangerous. So anybody may press it. The price is small: somebody may press it without need, and this person stands beside the robot and sees the place. A wish to stop that comes by radio is another thing. It is a message like the others, and it needs a sender with this right (E6.2, E6.5).
Row 2: as with fire doors. They are locked from outside and open from inside.
Row 3: an update is a security measure. An update at the wrong moment is a safety problem.
Row 4: more about this in E6.5.
The rule at the bottom is used in the whole lecture. The start after a stop needs a person with the right to do it, who has looked at the place. E3 has the same rule for emergency stops: releasing the button does not start the machine.`,
  );
  table(
    s,
    [
      ['Situation', 'Security says', 'Safety says', 'What we do'],
      ['The stop button on the robot', 'only known people', 'everybody, at once', '**Everybody may press it**'],
      ['The robot room at night', 'lock the door', 'let a person out', 'It opens from inside, always'],
      ['An update is ready', 'install it now', 'not with hot soup on the tray', 'When it is parked, within days'],
      ['A strange command', 'refuse it', 'do not stand in the way', 'Refuse it, end in a safe place'],
    ],
    { y: 2.1, colW: [2.9, 2.7, 3.2, 3.33], rowH: 0.62, fs: 17 },
  );
  wide(s, 'The **stop button** needs no password. **Starting again** needs a person with this right.', 5.65, 0.9, 20);

  // FIGURE E6_topic1_all_doors.png | E6/E6_pictures.py doors
  s = D.slide(
    'Text top',
    'All the doors of our robot',
    ['A **door** is every place where something from outside comes in: a command, a file, a picture, a hand on the tray.'],
    `ALL DOORS (5 min)
Draw the robot on the board first and let the class find the doors. Most groups find four. The camera is nearly always missing.
NETWORK: the tablet, the fleet manager (E1.6), other robots.
RADIO: remote control, Bluetooth for the set-up.
SOCKETS: USB, network cable, the charging plug if it carries data.
CLOUD: updates, orders, remote support.
SERVICE LAPTOP: settings, repairs. It has the widest rights and comes from outside.
CAMERA AND MICROPHONE: a robot that reads signs or listens to words takes something in, too. Text that a camera reads is data and not an order: C6.6 has the rules for language models.
And people: a person at the robot can press, pull and carry it away. A robot that stands alone at night in a corridor needs a place behind a door.
Homework idea: the same drawing for a vacuum cleaner at home.`,
  );
  await D.fit(s, A + 'E6_topic1_all_doors.png', 0.6, 1.8, 12.13, 5.05, 'The robot in a room with six doors: network, radio, sockets, cloud, service laptop, camera and microphone');

  s = D.slide(
    'Text top',
    'A door that is not there needs no lock',
    ['Go through the list of doors. Ask for each one: does the robot need it for its work, today?'],
    `CLOSE DOORS (4 min)
This is the cheapest protection of the whole lecture, and it is often forgotten because the robot works well without it.
Ask: “Which row surprises you?” Often it is the test programs. While a robot is developed, helpful tools are installed: remote screens, test servers, open folders. In the finished product they are doors.
The cloud: “the robot calls out” means that the robot opens the connection, at a time that it chooses. No computer outside can open one.
A closed door is closed in the settings of the robot, and somebody tests it. A sticker over a USB socket is a reminder, and no lock.
In the Cyber Resilience Act this idea is a duty: products are delivered with a secure standard setting and with as few open ways in as possible (Annex I, Part I).`,
  );
  table(
    s,
    [
      ['Door', 'Does the tea need it?', 'What we do'],
      ['Robot network', 'yes, for orders', 'keep it, with all checks of today'],
      ['Bluetooth', 'only on the first day', 'switch it off after the set-up'],
      ['USB sockets', 'no', 'switch them off, close the cover'],
      ['Cloud', 'yes, for updates', 'the robot calls out, no computer can call in'],
      ['Service laptop', 'twice a year', 'open for one visit, then close'],
      ['Old test programs', 'no', 'remove them'],
    ],
    { y: 1.85, colW: [3.0, 3.6, 5.53], rowH: 0.52, fs: 17 },
  );
  wide(s, 'What you remove cannot be forgotten, and it needs **no update**.', 5.8, 0.8, 20);

  s = D.slide(
    'Text top',
    'Three questions for every door that stays open',
    ['You do not need a special method to begin. Take one door and answer three questions, in full sentences.'],
    `THREE QUESTIONS (5 min)
Do the tablet together, then let groups of three do the cloud (2 minutes). A possible answer:
WHO USES IT: the maker, for updates and for help. WHAT MAY COME IN: signed updates, nothing else. No speeds, no goals. WHAT IF IT IS WRONG: a wrong program would control everything, so the signature is checked before anything is installed, there is a way back, and the lowest layer stays as it is.
The third question is the important one, and it is the one that is skipped most often. It does not ask whether the door can fail. It asks what happens then.
This is a small threat model. E6.G1 shows the longer version with four questions and six properties, filled in for this tablet.`,
  );
  await cards(
    s,
    [
      ['1  Who uses it?', ['Which people and which programs? Where are they?', '**The tablet:** the nurses of our ward, inside the building.'], X.T, md.MdPersonSearch, '5B51B8'],
      ['2  What may come in?', ['Write down everything that is allowed. The rest is not.', '**The tablet:** go to a room, stop, drive slowly by hand.'], X.S, md.MdMoveToInbox, '0B8A8F'],
      ['3  What if it is wrong?', ['Suppose that somebody else is at this door. What happens to people?', '**The tablet:** the robot drives among people. So limits must hold without the tablet.'], X.A, md.MdHelpOutline, 'E4572E'],
    ],
    1.95,
    3.55,
  );
  wide(s, 'The third question decides **how much protection** a door needs.', 5.75, 0.85, 20);
  D.deeper(s, 'E6.G1', 'Four questions');

  // FIGURE E6_topic1_zones.png | E6/E6_pictures.py zones
  s = D.slide(
    'Text left',
    'Not everything in the house has to reach the robot',
    [
      'The phone of a visitor, the printer and the robot do not have to be in one network.',
      'So we divide the house into **zones**. Things that work together share a zone.',
      'Between two zones nothing passes, unless a short list of rules allows it.',
      'The robot calls the maker and asks for updates. No computer outside can call the robot.',
      'Being in the right zone is still no proof of who you are.',
    ],
    `ZONES (4 min)
Like a hospital: visitors, staff, operating theatre. Each area has a door with a rule.
What does it bring? If a computer in the office has a problem, the problem stays in the office. And the list of possible senders for a wrong command becomes short.
What does it not bring? The tablet of the next ward is in the robot zone, too. Our accident of today would still happen. So zones come first, and the checks of E6.2 and E6.3 come on top.
ROS 2: programs with the same domain number hear each other. This number only sorts messages. C1.5 has the slide “The number of a group is not a lock”.
The industrial standard IEC 62443-3-2 calls the ways between zones conduits. E6.G2 has the drawing with the rules.`,
  );
  await H.fig(s, A + 'E6_topic1_zones.png', 'Three zones of a house: guests, office, robots. Crosses between them. An arrow from the robot zone to a cloud: the robot calls out', {
    key: 'The group number of ROS 2 (C1.5) is **no zone**.',
  });
  D.deeper(s, 'E6.G2', 'A network in zones');

  // FIGURE E6_topic1_layers.gif | E6/E6_animations.py layers
  s = D.slide(
    'Text left',
    'Several layers, because each one can fail',
    [
      'Commands arrive on the left. The green ones are from our nurse and are meant for us.',
      'Three checks: is the **name** on the list? Was the **seal** made with our secret key? Is the **number** higher than the last one?',
      'The amber command is real, but much too fast. It passes all checks.',
      '**Limits** are the last layer. They do not ask who has sent a command. They make it slow.',
      'What was refused goes into the **record**.',
    ],
    `SEVERAL LAYERS (5 min)
This picture is the plan of the lecture. Name: E6.2. Seal and number: E6.3. Limits and record: E6.5.
Let the students follow one colour at a time. Red without a dot: another tablet, wrong name. Red without a seal: right name, wrong key. Grey: an old command. Amber: a mistake of our own nurse.
Ask: “Why not one very good check?” Because each layer has its own way to fail: a list with an old entry, a key that was copied, a clock that is wrong. This argument holds only if the layers do not fail for the same reason. E3.5 has this warning. If name, seal and number all stand in one settings file, this file is one layer.
In E6.5 we switch layers off and look at what still holds.`,
  );
  await H.fig(s, G + 'E6_topic1_layers.gif', 'Animation: envelopes in several colours fly to the robot through four gates: name, seal, number, limits. Wrong ones fall into the record; a command that is too fast is made slow at the last gate', {
    key: 'Ask of every layer: **what still holds if this one fails?**',
  });

  s = D.slide(
    'Text top',
    'Eight guesses before we look at any result',
    ['A nurse steers a small tea cart by radio. By accident others send commands, too. **Checksum:** everybody can calculate it. **Seal:** needs a secret key. **Number:** goes up with every message.'],
    `EIGHT GUESSES (4 min)
Each student writes down eight short answers, on paper. The panel of the exercise asks for them as well.
Read the three words at the top aloud first. A checksum is a short number calculated from the message, and everybody can calculate it. A seal is a short text that needs a secret key, too. The number goes up with every message, and the cart accepts only a number that is higher than the last accepted one. E6.3 explains all three.
“All six” means three checks (name, seal, number) and three rules of the lowest layer (speed limit, a stop without commands, the cart's own sensors). In 7 and 8 all six are on. In 6 “limits” means the three rules of the lowest layer.
Do not discuss the answers now.
The results come one by one: 2 in E6.2, 1, 3, 4 and 7 in E6.3, 5 and 6 in E6.5. All together they stand on two slides in the exercise. Let the students mark their guesses there.
Experiment 9 is a task: how many of the six protections do you need for no wrong command, no touch and tea in time on days 1 to 5? Then say what you would keep anyway.`,
  );
  [
    ['1', 'No protection. Will the tea arrive?'],
    ['2', 'A list of names. Which senders still get through?'],
    ['3', 'Checksum or seal: which one finds a copy of our tablet?'],
    ['4', 'Numbers, no seal. The next ward sends 50,001. Is our 10,036 accepted?'],
    ['5', 'Three checks, no limits. Can the cart still touch something?'],
    ['6', 'Only limits. Is there a touch? Is the tea in time?'],
    ['7', 'New battery: our tablet counts from one, the cart remembers. What happens?'],
    ['8', 'One key for all tablets. Which wrong commands get through?'],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 2.1 + Math.floor(i / 2) * 1.16;
    D.card(s, x, y, 5.95, 1.04);
    D.dot(s, x + 0.2, y + 0.22, 0.6, X.DK, r[0], { fs: 19 });
    D.txt(s, r[1], { x: x + 1.0, y, w: 4.75, h: 1.04, fontSize: 17, valign: 'middle' });
  });

  // ═════════════════════════════ E6.2
  D.section('E6.2  Who are you, and what may you do?', 'E6.2');
  s = H.opener('E6.2', 'Who are you, and what may you do?', ['A name is easy to write.', 'A key shows who you are.', 'A right says what you may do, and until when.'], 'About 33 minutes', `E6.2 WHO ARE YOU, AND WHAT MAY YOU DO? (33 min with this slide)
Goal: they keep the two questions apart, they know why each device gets its own key, and they can write a small table of rights.`);
  await D.fit(s, A + 'E6_topic2_opener.png', 7.15, 0.9, 5.5, 5.7, 'An identity card with a green tick and a key');

  // FIGURE E6_topic2_name_is_no_proof.png | E6/E6_pictures.py name
  s = D.slide(
    'Text left',
    'A name in a message is no proof',
    [
      'Our tablet writes its name into every message. The robot has a list of the names that it may obey.',
      'This helps. The tablet of the next ward has another name, and the robot refuses it.',
      'But last week a new tablet was set up from a **backup** of ours. It has the same name.',
      'Look at the two messages. The robot sees only what is written on them.',
    ],
    `A NAME IS NO PROOF (4 min)
Compare it with a letter. Everybody can write any sender on an envelope.
The second tablet is again an accident: somebody restored a backup, as people do with a new phone. Now two devices have one name, and somebody tries the new one.
From the exercise (30 days in Webots): without any check, the cart accepts about ${N0.wrong} wrong commands on a day. With the list of names it is still about ${N1.wrong}. The next ward is gone; the copy, the old commands and the noise remain.
A list of names is still useful. It is cheap, it stops the most common mix-up, and it makes the record readable.
The number in the second message is higher. We come back to this in E6.3.`,
  );
  await H.fig(s, A + 'E6_topic2_name_is_no_proof.png', 'Two rows. Our tablet and another tablet that was set up from a copy of ours send messages. Both messages say: from tablet-1', {
    key: 'A name is a **claim**. The robot needs a **proof**.',
  });

  s = D.slide(
    'Text top',
    'Two questions that sound alike',
    ['At the door of the medicine room, two different questions are asked. The robot needs the answers to both.'],
    `TWO QUESTIONS (3 min)
The long English words look alike, and even professionals mix them up. We say the questions and use the words only when we read documents.
Authentication: is this person the one that he or she claims to be? Authorisation: is this person allowed to do this?
Ask: “A technician logs in correctly and wants to see pictures of the bedrooms. Which question says no?” The second one.
And: “The nurse has forgotten her card.” The first one. Her rights have not changed.
For the exercise: the seal answers the first question, the list ALLOWED answers the second one.`,
  );
  for (const [i, r] of [
    ['Who are you?', '**Authentication**', 'An identity card at the hospital entrance.', 'Robot: this tablet has the key that belongs to its name.', X.T, md.MdBadge, '5B51B8'],
    ['What may you do?', '**Authorisation**', 'The card is real, but it does not open the medicine room.', 'Robot: this tablet may send it to a room. It may not change the speed limit.', X.S, md.MdRule, '0B8A8F'],
  ].entries()) {
    const x = 0.6 + i * 6.165;
    D.card(s, x, 2.0, 5.965, 3.55);
    await D.icon(s, r[5], x + 0.3, 2.25, 0.9, r[6], r[0]);
    D.txt(s, r[0], { x: x + 1.4, y: 2.22, w: 4.3, h: 0.55, fontSize: 26, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, r[1], { x: x + 1.4, y: 2.75, w: 4.3, h: 0.4, fontSize: 16, color: X.G, valign: 'middle' });
    D.txt(s, [r[2], r[3]], { x: x + 0.3, y: 3.45, w: 5.35, h: 2.0, fontSize: 18, paraSpaceAfter: 10 });
  }
  wide(s, 'First **who**, then **what**. A person who is known does not have all rights.', 5.75, 0.85, 20);

  s = D.slide(
    'Text top',
    'Three ways to show who you are',
    ['Each way has a weak side. This is no reason to give up: two different ways together are much stronger than one.'],
    `THREE WAYS (3 min)
Ask: “Which ones have you used today?” Phone: finger or face. Bank: card and PIN. Door: key.
Together: a bank card needs the card AND the number. If one of them is lost, the other one still holds. This is called two-factor authentication.
For people who may change the robot (settings, updates, rights) we ask for two different ways. For the nurse who sends a tea, one card is enough. Otherwise the tea is cold before she has logged in.
A program has no finger and cannot remember a word. It uses the second way: it HAS a key. The rest of the lecture is about such keys.
A finger that was copied cannot be replaced. So finger data stay inside the device and are never sent to the robot.`,
  );
  await cards(
    s,
    [
      ['You know it', ['A password, a PIN.', 'Weak side: it can be told, seen, or guessed.'], X.T, md.MdPassword, '5B51B8'],
      ['You have it', ['A card, a phone, a key inside a tablet.', 'Weak side: it can be lost.'], X.S, md.MdVpnKey, '0B8A8F'],
      ['You are it', ['A finger, a face.', 'Weak side: if it was copied, you cannot get a new one.'], X.A, md.MdFingerprint, 'E4572E'],
    ],
    2.0,
    2.7,
  );
  wide(s, 'Whoever may **change** the robot shows two different ones: for example a card and a password. To send a cup of tea, the card is enough.', 5.0, 1.1, 20);

  s = D.slide(
    'Text top',
    'Passwords that people can live with',
    ['Many old rules made passwords harder for people and no better. The present guide of the American institute NIST says it differently.'],
    `PASSWORDS (3 min)
Ask: “Who has to change a password every few months? What do you do then?” Most people add a number at the end. This is why the rule was dropped.
From NIST SP 800-63B-4 (July 2025): at least 15 characters if the password is the only proof, at least 8 if it is one of two; no rule about special signs; no change without a reason; a comparison with a list of common and known passwords. Password managers and automatic filling must be allowed; pasting should be allowed (the guide uses a stronger and a weaker word).
Length helps more than strange signs. Four random words are long and can be remembered.
The robot: ETSI EN 303 645, a European standard for connected products at home, asks that no password is the same for all devices of a type. Each device has its own, or the user sets one at the first start.
A paper on the back of the robot with the password: E6.6 has a better answer than “forbidden”.`,
  );
  table(
    s,
    [
      ['Old habit', 'Better'],
      ['8 signs with %, & and a number', 'long: 15 characters or more, for example four random words'],
      ['a new password every three months', 'a new one when there is a reason: it was seen or told'],
      ['remember all of them', 'a password manager'],
      ['the same factory password in every robot', 'each robot has its own, or asks for a new one on the first day'],
      ['one password for the whole team', 'one account for each person'],
    ],
    { y: 2.15, colW: [4.8, 7.33], rowH: 0.56, fs: 17 },
  );
  wide(s, 'A good password is long, **used in one place**, and known to one person.', 5.75, 0.75, 19);
  src(s, `Sources: ${cites('nist_sp800_63b', 'etsi303645')}`);

  // FIGURE E6_topic2_one_key_or_own_keys.png | E6/E6_pictures.py keys
  s = D.slide(
    'Text left',
    'Every device gets its own key',
    [
      'A **key** is a long random number. A device can prove that it has the key without showing it. E6.3 shows how.',
      'One key for the whole house is easy on the first day. Then a tablet is lost, and every device needs a new key.',
      'With a key for each device you cross out **one line** in a list.',
      `In our exercise with one shared key, a copy of our tablet gets through every check. The tea was cold on ${N10.n - N10.tea} of ${N10.n} days.`,
    ],
    `OWN KEYS (4 min)
“Random” is important. A person cannot think of a random number. In Python: secrets.token_bytes(32), that is 32 random bytes.
Ask: “Your flat has one key for five friends. One loses it. What do you do?” New lock, five new keys. The same with a robot, only with 200 devices.
THE EXERCISE, experiment 8: name, seal and number are switched on, but all tablets share one key. The copy has our name and now also our key. Its commands are accepted. It also counts higher, so from then on our own nurse is refused. About ${N10.good} good commands are refused on a day.
The lowest layer was on, so nothing was touched on ${N10.clean} of ${N10.n} days. Only the work failed.
For a fleet the same holds: one key for each robot. D4 has the fleet of a thousand robots.
Where does the key live? In a part of the chip that uses the key but does not give it out. Backups must not contain it. This is the correction for the accident with the copied tablet.`,
  );
  await H.fig(s, A + 'E6_topic2_one_key_or_own_keys.png', 'Above: three tablets and a laptop share one key; one tablet is lost and all keys are crossed out. Below: each has its own key; only the key of the lost tablet is crossed out', {
    key: 'Ask on the first day: **what do we do when one is lost?**',
  });

  s = D.slide(
    'Text top',
    'Who may do what?',
    ['One table on one page. The team writes it together with the people who work beside the robot.'],
    `TABLE OF RIGHTS (4 min)
Read the first row aloud: the button on the robot is for everybody, also for people who are not in the table. The second row is a message by radio. It needs a known sender. Otherwise one faulty tablet could stop every robot in the house (E6.5). If the radio is silent, the robot stops by itself: the watchdog.
Then ask the class to find a mistake or a gap. Good questions that come: What about the night? (the same nurse, another ward) What about the cook? (not in the table, so nothing but stop)
WORKING SPEED is the speed for daily work, for example 0.4 m/s. The limit in the motor board (E6.5) is not in this table: it is changed only at the robot, with a cable, during maintenance, and tested afterwards.
“Two people”: two technicians say yes to the same act, on the same robot. It is not enough that both are logged in. It protects against a mistake, against pressure, and against one stolen card.
“See live pictures”: nobody in this table. If remote help needs the camera, the ward switches it on for one call.
The last sentence is the most important rule of the whole topic. In a program: the answer is no, and a line in the table can make it yes. E6.G3 shows a part of it as ten lines of Python, with tests.
Robots in a fleet: the same table exists for messages. Which device may write to which topic? VDA 5050 leaves this to the owner of the message broker.`,
  );
  table(
    s,
    [
      ['Act', 'Nurse', 'Technician', 'Program'],
      ['Press the stop button', '**yes**', '**yes**', 'no hands, no button'],
      ['Ask for a stop by radio', 'yes', 'yes', 'only the fleet manager'],
      ['Send it to a room', 'yes', 'no', 'only the fleet manager'],
      ['Set the speed of the wheels', 'no', 'no', 'only the path planner'],
      ['Change the working speed', 'no', 'two people together', 'no'],
      ['Install an update', 'no', 'two people together', 'only the updater, only if signed'],
      ['See live pictures', 'no', 'no', 'only the finder of cups and doors'],
    ],
    { y: 1.8, colW: [3.7, 1.7, 2.9, 3.83], rowH: 0.48, fs: 17 },
  );
  wide(s, 'What is not in the table is **not allowed**.', 5.85, 0.75, 21);
  D.deeper(s, 'E6.G3', 'Rights as a program');

  // FIGURE E6_topic2_least_rights.png | E6/E6_pictures.py least
  s = D.slide(
    'Text left',
    'Give the least that is enough',
    [
      'Programs need rights, too. The camera program reads pictures and writes a list of what it has seen. It needs nothing else.',
      'If it has a fault one day, the motor board does not listen to it.',
      'Engineers call this **least privilege**: every person and every program gets the smallest set of rights that is enough for the work.',
      'Saltzer and Schroeder described this rule in 1975.',
    ],
    `LEAST PRIVILEGE (3 min)
Why is this rule often broken? Because it is easier to give all rights to everything, and then the robot works at once. The bill comes later.
WHAT THIS DOES NOT CHANGE: a fault in the camera program can still mislead the planner, because the planner uses its list. So the robot also has sensors that brake without any program above them (E6.5).\nExample from C6: a robot with a language model. The model proposes, and a list of allowed actions decides. The rights stand outside the model.
Example from C1.7: a container that runs with all rights of the computer is no box any more. Give it the one device and the one network that it needs.
In ROS 2 without protection, every program in the network may publish on every topic, also on the speed of the wheels. E6.G7 shows how a list of allowed topics is switched on.
Saltzer and Schroeder wrote a list of design rules for protection. Least privilege is one. Another one is our rule “no is the standard answer” (they say fail-safe defaults).
Ask: “Which right of an app on your phone surprised you?”`,
  );
  await H.fig(s, A + 'E6_topic2_least_rights.png', 'Three programs and three goals. Camera program to list of things seen, path planner to speed of the wheels, cloud service to place for updates. The ways from camera and cloud to the wheels are crossed out', {
    key: 'Fewer rights make the consequences of a fault **smaller**.',
    src: `Source: ${cites('saltzer1975')}`,
  });

  // FIGURE E6_topic2_a_right_ends.png | E6/E6_pictures.py ends
  s = D.slide(
    'Text left',
    'A right has an end, too',
    [
      'Giving a right is easy to remember, because somebody is waiting for it. Taking it back is easy to forget.',
      'So every right gets an end on the day when it is given. The visit of the technician ends by itself in the afternoon.',
      'Some rights must end **now**: a lost tablet, a person who leaves the house.',
      'Practise it: how many minutes pass from the phone call until the tablet is blocked?',
    ],
    `A RIGHT ENDS (3 min)
Ask: “Who still has a key of a flat in which you no longer live?” There is usually somebody.
Blocking needs three things: a list of all devices with their keys, a person who may change it at any hour, and robots that ask for the list often enough. A robot that was offline for a week still knows the old list. So certificates (E6.G5) have an end date as well.
The student in the picture is not a joke: project accounts live long.
Once a month: ten minutes, two people, one list. Does everybody on it still need it?`,
  );
  await H.fig(s, A + 'E6_topic2_a_right_ends.png', 'A week with four rights as bars: the nurse without an end, the technician for a few hours on Tuesday, the lost tablet until Wednesday, a student until Thursday', {
    key: 'Read the list once a month: **who still needs it?**',
  });

  s = D.slide(
    'Text top',
    'Your turn: rights for a robot in our lab',
    ['A small robot with an arm stands in the teaching lab. Forty students use it. In pairs, write a table of rights with at most six rows.'],
    `YOUR TURN (6 min: 4 in pairs, 2 together)
Walk around. Typical first drafts have too many roles. Three are enough: student, assistant, technician.
A possible answer: STOP: everybody. MOVE THE ARM SLOWLY: students who have done the introduction, until the end of the term. MOVE IT FAST: with an assistant in the room. CHANGE LIMITS: assistant and technician together. INSTALL PROGRAMS: students in their own box, without access to the limits. SEE THE RECORD: assistant.
Then ask: “And in the summer break?” All student rights end with the term. If somebody has forgotten this, use the slide before.
“And who may write this table?” It needs one name, and a second person who reads every change.`,
  );
  await cards(
    s,
    [
      ['The rows', ['Acts with consequences: move slowly, move fast, change limits, install programs, read the record.'], X.S, md.MdPrecisionManufacturing, '0B8A8F'],
      ['The columns', ['Roles, not names: student, assistant, technician. A person gets a role, and the role has an end.'], X.T, md.MdGroups, '5B51B8'],
      ['The test', ['Tell your table to another pair as a story: “It is July, it is evening, and ...” Does it still hold?'], X.A, md.MdFactCheck, 'E4572E'],
    ],
    2.15,
    2.9,
  );
  wide(s, 'Which act needs **two people**? Which one is allowed to **everybody**?', 5.35, 0.95, 21);

  // ═════════════════════════════ E6.3
  D.section('E6.3  Is this message real, and is it new?', 'E6.3');
  s = H.opener('E6.3', 'Is this message real, and is it new?', ['A message can change on its way.', 'It can come from somebody else.', 'It can be five seconds old.'], 'About 45 minutes', `E6.3 IS THIS MESSAGE REAL, AND IS IT NEW? (45 min with this slide)
Goal: they can say which tool answers which worry, and why the order of the checks matters. No mathematics on the main slides. The calculation with small numbers is in E6.G4.`);
  await D.fit(s, A + 'E6_topic3_opener.png', 7.15, 0.9, 5.5, 5.7, 'A letter that is closed with a violet seal');

  s = D.slide(
    'Text top',
    'Four worries, four tools',
    ['A radio message is like a postcard. On its way it can be changed, read, or delivered late. And everybody can write one.'],
    `FOUR WORRIES (4 min)
Let the class find the four worries with a real postcard in your hand. Then show the table.
This is the map of the topic: checksum, seal, number, encryption, one after the other.
THE THIRD ROW: a number shows the order of the messages. It does not show how old a message is. If a command is five seconds late and no newer one has arrived, its number is still the highest. For the age a message needs a time (E6.G6).
A seal finds noise as well, so the four tools are not strictly apart. A checksum misses some changes, but few (C1.G16).
The most common misunderstanding is that one tool answers everything. “The connection is encrypted” does not say who is at the other end. “It has a checksum” says nothing about the sender.
Good ready-made methods combine several tools, for example the protected connection in a browser (TLS). But whoever sets it up should know which tool answers which worry, because each one can be switched off or set up in a wrong way.`,
  );
  table(
    s,
    [
      ['The worry', 'Example', 'The tool'],
      ['Has noise changed it?', '0.45 m/s has become 0.75 m/s', '**Checksum**'],
      ['Is it from the right sender?', 'a second tablet with our name', '**Seal** with a secret key'],
      ['Did a newer one come already?', '“turn left”, after 50 newer commands', '**Number** that only goes up'],
      ['Can others read it?', 'a picture of a bedroom', '**Encryption**'],
    ],
    { y: 2.1, colW: [3.9, 4.7, 3.53], rowH: 0.64, fs: 19 },
  );
  wide(s, 'Each worry is a question of its own. **Some tools answer more than one.**', 5.65, 0.9, 21);

  // FIGURE E6_topic3_checksum.png | E6/E6_pictures.py checksum
  s = D.slide(
    'Text left',
    'A checksum finds noise',
    [
      'The sender adds up the digits and sends the sum with the message. The robot adds them up again.',
      'If noise has changed a digit, the two sums differ, and the robot throws the message away. Real checksums are cleverer than this one (C1.G16). The idea is the same.',
      'Against another sender it does not help. **Everybody can add.**',
      `In our exercise, about ${N2.wrong} of ${N0.wrong} wrong commands a day are still accepted.`,
    ],
    `CHECKSUM (3 min)
Do one more on the board: 0.540. The sum is 9 again. So this checksum does not find two digits that have changed places. Real ones do.
Checksums are everywhere: in the two check digits after the country code of an IBAN, in the last digit of a credit card number, and in many communication protocols.
The third row is the point. The other tablet calculates a correct sum for its own command. There is no secret in it.
THE EXERCISE, experiment 3: the program uses CRC-32 from the Python library. Exactly the damaged commands are gone.
Do not laugh at it. For noise it is the right tool, and it costs nearly nothing.`,
  );
  await H.fig(s, A + 'E6_topic3_checksum.png', 'Three rows with four digits and their sum. 0450 gives 9. After noise 0750 gives 12, refused. Another tablet sends 0400 with the sum 4: the sum is correct, the sender is not', {
    key: 'A checksum finds accidents. It does not say **who wrote it**.',
  });

  // FIGURE E6_topic3_seal.gif | E6/E6_animations.py seal
  s = D.slide(
    'Text left',
    'A seal that needs a secret key',
    [
      'Our tablet and the robot share a **secret key**. Nobody else has it.',
      'The tablet mixes the message with the key. A short text comes out: the **seal**. It travels with the message.',
      'The robot mixes in the same way and compares.',
      'One changed digit, or another key, gives a completely different seal. The key itself is never sent.',
    ],
    `THE SEAL (5 min)
The two seals in the animation are real. They come from Python's own module hmac, with the text “tablet-1;418;0.450;0.120” and then with 0.650. Of 256 bits, ${J.seal['different bits of 256']} are different, about half, as if thrown with a coin.
WHAT A CORRECT SEAL SHOWS: somebody with this key wrote the message. It does not show which device, because the seal is the same for everybody who has the key. Only if one tablet alone has this key, and the key is well protected, can we conclude “it was this tablet”.
Say it slowly: the key never travels. Only the message and the seal travel. The robot can check because it has the same key.
Ask: “The copy of our tablet has our name. Can it make our seal?” No, because the key was not in the backup. If it had been, yes. This was experiment 8.
The name of the method is HMAC, with the hash function SHA-256. E4.6 uses the same function without a key, as a fingerprint of a file.
WHAT WE TRUST: a public method that specialists have examined for decades, a long random key from a library, and our own care for this key.
SPECIALISTS: this is a message authentication code, MAC. It is no signature, because both sides can make it. Next but one slide.`,
  );
  await H.fig(s, G + 'E6_topic3_seal.gif', 'Animation: the message tablet-1, 418, speed 0.450 is mixed with a secret key and gives the seal 90a0 7c01 e3e9 036a. With 0.650 the seal is 1944 e98e bf91 6794, completely different', {
    key: 'A correct seal says: **somebody with this key wrote it, and it was not changed.** It does not say which device.',
  });

  s = D.slide(
    'Text left',
    'What the seal changes in our exercise',
    [
      'Our cart hears commands from its own nurse and, by accident, from others. We count how many wrong ones it accepts on one day.',
      'With the seal, the next ward, the copy and the noise are gone.',
      `About ${N3.wrong} wrong commands are left. Their name is right, and their seal is right.`,
      '**What kind of command can this be?** Think for a moment before you go on.',
    ],
    `RESULT (3 min)
The bars show the median of ${DAYS} days in Webots (the value in the middle), rounded to whole commands. “Accepted” means: it has passed all checks. Sometimes several commands arrive in the same moment. Then all of them are counted, and the last accepted one goes to the motion rules. The lowest layer can still change it.\nA run that fails lasts 75 seconds, and a run that arrives about 48. So a failed run hears more noise. In the first 40 seconds about 158 wrong commands are sent on every day. Accepted are: without a check all 158, with the list of names 108, with the checksum 148, with the seal 49 (medians, calculated from the messages). Every day has other times and other noise. The spread is small: on every day the accidents last equally long.
The nurse sends about 430 to 750 commands on a day, depending on how long the cart needs.
Let the class guess what is left. Somebody usually finds it: our own messages, but old ones. The seal was made by our tablet, so it is correct.
If nobody finds it, ask: “What if I send you a birthday card today that I wrote last year?”`,
  );
  bars(s, ['No check', 'List of names', 'Checksum', 'Seal with a key'], [['wrong commands', [N0.wrong, N1.wrong, N2.wrong, N3.wrong], 'a']], 5.7, 1.35, 7.03, 4.0, { title: `Wrong commands accepted in one run (median of ${DAYS} days)`, hi: 200, gap: 50 });
  key(s, 'Three of four groups are stopped. **One group carries our own seal.**', 5.55, 1.0);

  // FIGURE E6_topic3_old_command.png | E6/E6_pictures.py old
  s = D.slide(
    'Text left',
    'An old command has a correct seal',
    [
      'A radio station in the corridor is silent for two seconds. Later it sends commands that are five seconds old: some of the missing ones, and some that have already arrived.',
      '“Turn left” was right in the curve. Now the cart is beside a table.',
      'Name and seal are correct, because our tablet has made them.',
      'So every message gets a **number** that only goes up. The robot accepts a number only if it is higher than the last one.',
    ],
    `OLD COMMANDS (4 min)
Networks repeat and delay messages all the time, without bad intentions. C1 has shown how a radio link stores and resends.
Follow the red envelopes: written at second 22, delivered at second 27.
The number is part of the sealed text. Otherwise somebody, or a fault, could change it.
Compare with the order numbers in E1: a fleet manager numbers its orders so that a repeated order is not done twice. There the numbers help against a bad line. Together with the seal they also help against somebody who repeats a message on purpose.
In the literature this is called replay protection.\nWHAT THE NUMBER DOES NOT SHOW: how old a message is. If a command is delayed and no newer one has arrived, its number is still the highest. So the watchdog and the lowest layer stay, and a time in the message helps (E6.G6).
Ask: “Why not write the time into the message?” That works, too, if both clocks are right. E6.G6 compares three ways.`,
  );
  await H.fig(s, A + 'E6_topic3_old_command.png', 'Two rows of envelopes over time. The tablet sends one every second. At 22 and 23 s the robot hears nothing; these two arrive at 27 and 28 s. Below: name correct, seal correct, number 10,220 refused because the last one was 10,269', {
    key: 'Seal: **whose key** it was. Number: only **the order**.',
  });

  // FIGURE E6_topic3_seal_first.png | E6/E6_pictures.py order
  s = D.slide(
    'Text left',
    'The seal first, then the number',
    [
      'A number is only worth something if no other device can write it.',
      'Without a seal, the next ward sends the number 50,012. The robot accepts it and remembers it. From now on our nurse is too low.',
      `In the exercise about ${N4.good} **good** commands were refused on a day. The tea was cold on ${N4.n - N4.tea} of ${N4.n} days.`,
      'With seal and number together, no wrong command got through, and no good one was refused.',
    ],
    `THE ORDER (4 min)
This is experiment 4. A protection that is a good idea makes things worse when it stands alone.
Before you show the lower half of the picture: “The robot has just accepted number 50,012 from the next ward. What happens to number 10,032 of our nurse?”\nWITH NUMBERS AND SEAL, but without the list of names: 0 wrong commands accepted, 0 good ones refused. The list of names finds nothing more here, because every tablet has its own key. It makes the record easier to read.
The program of the exercise does it in the right order: name, seal, number. And it remembers a new number only after the command was accepted.
The same rule stands in the guide for signed messages of MAVLink, the language of many drones: the stored time stamp must not be changed by a packet with a wrong signature.
General lesson for the class to take home: whatever is written into the memory of the robot must be checked before.
We say “refused” for good commands as well. A refused nurse is a failure of security, too.`,
  );
  await H.fig(s, A + 'E6_topic3_seal_first.png', 'Above: seal correct, then number new, then drive and remember the number. Below, without a seal: the number 50,012 of the next ward is accepted, and the numbers 10,032 and 10,033 of our tablet are refused as too low', {
    key: 'Protections in the wrong order can lock out **the right person**.',
  });

  // FIGURE E6_topic3_new_battery.png | E6/E6_pictures.py battery
  s = D.slide(
    'Text left',
    'After a new battery, the nurse is locked out',
    [
      'Our tablet gets a new battery and starts again. It counts from one.',
      `The robot waits for a number above 10,200. With ten commands per second we calculate **${J.battery.minutes_until_accepted} minutes**.`,
      'Name, key and robot are all right, and nothing works.',
      'Better: the tablet takes its first number from the **clock**, if this clock is right. Or it stores the number in a memory that needs no battery.',
    ],
    `NEW BATTERY (4 min)
Experiment 7 of the exercise. All six protections are on. With “counts from one” about ${N8.good} good commands are refused on a day and the tea is cold on ${N8.n - N8.tea} of ${N8.n} days. With the clock, none is refused, and the tea arrives on ${N9.tea} of ${N9.n} days.
Ask: “What would the ward do, late in the evening?” They would call somebody who switches the check off. Staff may then leave the check disabled.
So test with normal events: a new battery, a new tablet, a new nurse, the change to summer time, a day without a network.
The numbers in the picture are as in the exercise: the tablet is off from second 20 to second 22. Before that it counts 10,199, 10,200. Then it starts with 1 or with the clock, once, and counts on from there. The clock counts milliseconds since 1970; the exercise uses the round number 1,800,000,000,000 for its beginning (this is in January 2027). The first undamaged command after the restart is accepted. The 17 minutes are calculated (10,200 commands, ten per second); a run of the exercise ends after 75 seconds.\nTHE CLOCK HELPS ONLY IF it is right and never goes back behind the last number.
A clock can be wrong after a restart, too. E6.G6 says what to do then.`,
  );
  await H.fig(s, A + 'E6_topic3_new_battery.png', 'Two cards. The tablet counts from one after the new battery: refused for 17 minutes. The tablet starts with the clock: the first undamaged command is accepted', {
    key: 'Test a protection with **an ordinary day**, too.',
  });
  D.deeper(s, 'E6.G6', 'Number, clock, question');

  // FIGURE E6_topic3_two_keys.png | E6/E6_pictures.py twokeys
  s = D.slide(
    'Text left',
    'Two keys: one seals, the other one checks',
    [
      'With a shared key, both sides can make the seal. For one tablet and one robot this is fine.',
      'An update goes to a thousand robots. If all of them had the secret key, one lost robot would be enough to seal a wrong update.',
      'So there are **pairs of keys**. The private key makes the seal. The public key can only check it.',
      'A seal of this kind is called a **signature**.',
    ],
    `TWO KEYS (4 min)
Compare with a stamp: the office has the stamp, everybody has a picture of the imprint and can compare. The comparison is not perfect: a stamp can be cut from the picture, a private key cannot be calculated from the public one, as far as anybody knows.
It sounds like magic. E6.G4 does it with numbers below 33, so that everybody can calculate one signature by hand.
“Private” means: one place, few people, best on a computer without a network. For the maker of the robot this is the most valuable number in the house.
Where do signatures appear today? Updates (E6.4), certificates that connect a name with a key (E6.G5), and the start of the robot.
Why not use them for every command? They cost more time. See the slide after the next one.`,
  );
  await H.fig(s, A + 'E6_topic3_two_keys.png', 'Above: a person with the private key seals a parcel, update 7. Below: three robots with the public key check it', {
    key: '**Sign in one place, check everywhere.**',
  });
  D.deeper(s, 'E6.G4', 'A signature by hand');

  s = D.slide(
    'Text top',
    'Which tool for which work?',
    ['Three tools look alike: a short text that belongs to a longer one. (A **fingerprint** is a long checksum of a whole file.) Who can make it?'],
    `WHICH TOOL (3 min)
Read the second row first: who can make it? Everything else follows.
“Whose key” is all that a seal can show: somebody with this key made it. It is a certain device only if nobody else has the key, and it is never the person in front of it. The person is known only if he or she has logged in on the tablet. For the shared key: if only the tablet and the robot have it, the robot knows that the message is from the tablet, because it did not write it itself. But it could not prove this to a third person. For a record that should convince others, a signature is better.
FINGERPRINT: SHA-256 of a file. E4.6 uses it to check that a file has arrived completely. It says “the same file”. It does not say “our file”.
How does the robot get the public key of a new tablet, and how does it know that it is the right one? Somebody has to vouch for it: a certificate, E6.G5.`,
  );
  table(
    s,
    [
      ['', 'Checksum, fingerprint', 'Seal with a shared key', 'Signature'],
      ['Who can make it?', 'everybody', 'both sides', 'only the owner of the private key'],
      ['Finds changes?', 'yes, by accident', 'yes', 'yes'],
      ['Shows whose key it was?', 'no', 'yes, to the other side', 'yes, to everybody'],
      ['Good for', 'files that arrive complete', 'many commands per second', 'updates, certificates, records'],
    ],
    { y: 1.95, colW: [2.4, 3.1, 3.1, 3.53], rowH: 0.68, fs: 17 },
  );
  wide(s, 'Ask for every key: **who has it, and what could this person seal with it?**', 5.7, 0.85, 20);
  D.deeper(s, 'E6.G5', 'Who vouches for a key?');

  s = D.slide(
    'Text top',
    'Who may read it?',
    ['A sealed message can still be read by everybody. **Encryption** makes it unreadable for all who do not have the key.'],
    `ENCRYPTION (3 min)
A seal on a postcard, or a closed envelope with a seal.
Go through the rows. For a speed command, reading does little harm, but the seal is a must. For a picture of a bedroom both are a must.
Better than encryption is not to send. D4.3 counts the chairs at a table: the answer “2” needs one byte, the picture 44,000 bytes. What never left the robot cannot be read on the way.
The key sentence: encryption alone does not show who has written something. Modern methods do both at once (authenticated encryption, for example AES-GCM). Nobody should combine the parts by hand.
The robot also stores data. A robot that is stolen or sent to repair carries its pictures with it. So the storage is encrypted, too.`,
  );
  table(
    s,
    [
      ['Data', 'Seal?', 'Encryption?', 'Because'],
      ['Speed command', '**yes**', 'good, but second', 'it moves something heavy'],
      ['Picture of a room', '**yes**', '**yes**', 'it shows people'],
      ['Map of the house', '**yes**', '**yes**', 'it shows who lives where'],
      ['“Battery at 40%”', '**yes**', 'good, but second', 'a false value can stop the work'],
    ],
    { y: 2.05, colW: [3.2, 1.6, 2.9, 4.43], rowH: 0.62, fs: 18 },
  );
  wide(s, 'Encryption hides. It does not by itself say who has written. **Take a method that does both.**', 5.6, 0.95, 19);

  s = D.slide(
    'Text top',
    'What does it cost in time?',
    ['Measured on one laptop. The cart gets a new command about every 100 milliseconds, that is **100,000** microseconds.'],
    `COST (4 min)
Own measurement on one computer (${J.times_on ? J.times_on.processor + ', Python ' + J.times_on.python + ', ' + J.times_on.openssl : 'see E6_numbers.py'}). A microsecond is a millionth of a second. Your computer gives other numbers; run E6/E6_numbers.py times.
The seal of a command, in Python: ${us('python hmac, 24 bytes')} µs. Making a signature (Ed25519): ${us('openssl ed25519 sign')} µs, checking one: ${us('openssl ed25519 check')} µs. Encrypting and sealing 44,000 bytes, the small picture of D4.3 (AES-256-GCM): ${us('openssl aes-256-gcm, 44,000 bytes')} µs.
In the exercise the whole check of a message takes a few millionths of a second.
A small microcontroller is perhaps a hundred or a thousand times slower. Then a signature for each command can be too much, and the shared key is still fine. Measure it on your board.
What costs more is the work around the keys: making them, bringing them into the devices, changing them, blocking them. Plan this work, and give it a name in the team.
E6.G8 has all measurements, the bytes on the radio, and measurements with ROS 2.`,
  );
  [
    [us('python hmac, 24 bytes') + ' µs', 'make the seal of one command (HMAC, in Python)', X.T],
    [us('openssl ed25519 check') + ' µs', 'check one signature (Ed25519)', X.S],
    [us('openssl aes-256-gcm, 44,000 bytes') + ' µs', 'encrypt and seal a small picture, 44,000 bytes (AES-GCM)', X.A],
  ].forEach((r, i) => H.big(s, 0.6 + i * 4.11, 2.15, 3.91, r[0], r[1], r[2], 1.75));
  D.txt(s, ['- All three together take less than a thousandth of the time between two commands.', '- A small motor board is much slower than a laptop. Measure there, not here.'], { x: 0.6, y: 4.2, w: 12.1, h: 1.1, fontSize: 18, paraSpaceAfter: 8 });
  wide(s, 'Time is no reason to leave the seal out. **The real cost is the care for the keys.**', 5.55, 0.95, 20);
  D.deeper(s, 'E6.G8', 'All measurements');

  s = D.slide(
    'Text top',
    'Is it switched on?',
    ['You do not have to invent a method. The tools exist in the software that robots use, but often they are switched off.'],
    `SWITCHED ON? (4 min)
Neutral facts from the documents of the projects, seen on 27 December 2026.
ROS 2: security is off by default. It has to be enabled with settings and with a folder of keys (keystore). Then DDS checks who joins, seals, encrypts, and applies a list of allowed topics. Without the setting “Enforce”, a program whose keys are missing still starts, without protection. E6.G7.
MAVLink 2: 13 more bytes with a time stamp and a short seal. Optional. The documents call it “signing”. Both sides share the key, so in our words it is a seal.
VDA 5050, the language between fleet managers and vehicles: the document says that it does not specify security measures. They belong into the set-up of the message broker (E1.6).
There are good reasons for such defaults: beginners should be able to start. The consequence is a task for your team. Put a test into your list: “A program without a key is refused.” If this test fails, the protection is off.
“Do not invent your own”: the exercise writes a protocol by hand, so that you can see the parts. In a product use a tested one.`,
  );
  table(
    s,
    [
      ['System', 'What it offers', 'How it is delivered'],
      ['ROS 2, with its tools SROS 2', 'proof of the sender, seal, encryption, list of rights', 'switched off'],
      ['MAVLink 2 (many drones)', 'a seal with a shared key, and a time stamp', 'optional'],
      ['VDA 5050 (fleets, E1.6)', 'nothing of its own', 'left to the computer that passes the messages on (broker)'],
    ],
    { y: 2.1, colW: [3.9, 4.4, 3.83], rowH: 0.7, fs: 18 },
  );
  wide(s, 'Write one test for your robot: **a program without a key must be refused.** Run it after every change.', 5.2, 1.05, 20);
  src(s, `Sources, seen on 27 December 2026: ${cites('ros2_docs_security', 'mavlink_signing', 'vda5050')}`);
  D.deeper(s, 'E6.G7', 'Protected ROS 2');

  // ═════════════════════════════ E6.4
  D.section('E6.4  Is this update ours?', 'E6.4');
  s = H.opener('E6.4', 'Is this update ours?', ['An update may change everything.', 'So it gets the best lock,', 'and a way back.'], 'About 24 minutes', `E6.4 IS THIS UPDATE OURS? (24 min with this slide)
Goal: they can tell the way of a signed update as a story of five steps, and they know why the way back has a limit.
E4.6 comes later in the reading order. It treats updates as a question of faults and of many robots. Here we ask who has made them.`);
  await D.fit(s, A + 'E6_topic4_opener.png', 7.15, 0.9, 5.5, 5.7, 'The robot takes a parcel that is closed with a violet seal');

  s = D.slide(
    'Text left',
    'The widest door of all',
    [
      'A wrong **command** moves the robot until the next one comes, mostly for a tenth of a second.',
      'A wrong **setting** changes every movement, until somebody notices it.',
      'A wrong **program** can change all that this computer does, also the checks that we have built today.',
      'We cannot close this door. A robot without updates keeps every weak point that is found later.',
    ],
    `THE WIDEST DOOR (3 min)
The bars show how far a mistake reaches. They are a drawing, and no measurement.\nIf the radio falls silent after a wrong command, this command stays active for longer. So there is a watchdog (E6.5).\nThe lowest layer has its own small board and is not part of this program. This is why it can still hold.
Ask: “Who should be allowed to bring a new program to 200 robots?” In a small company it is often one person with one laptop. If this laptop is lost, all robots are concerned.
Two sentences that belong together: updates are dangerous, and no updates are dangerous. The answer is a good way for updates.
The same holds for things that do not look like programs: maps, settings, network weights. The slide after the next one but one comes back to this.`,
  );
  [
    ['Command', 'one movement', 1.6, X.S],
    ['Setting', 'all movements', 3.6, X.T],
    ['Program', 'all movements, all pictures, all checks', 6.55, X.A],
  ].forEach((r, i) => {
    const y = 1.45 + i * 1.28;
    D.txt(s, `**${r[0]}**   ${r[1]}`, { x: 5.7, y, w: 7.0, h: 0.42, fontSize: 18, valign: 'middle' });
    s.addShape(pres.ShapeType.roundRect, { x: 5.7, y: y + 0.45, w: r[2], h: 0.5, rectRadius: 0.06, fill: { color: r[3] }, line: { type: 'none' }, objectName: 'How far it reaches: ' + r[0] });
  });
  key(s, 'The door for programs needs **the best lock**, and it must stay usable for ten years.', 5.45, 1.1);

  // FIGURE E6_topic4_update.gif | E6/E6_animations.py update
  s = D.slide(
    'Text left',
    'The way of a signed update',
    [
      'The maker signs the update. The robot knows the public key since the day it was built.',
      '**Check first, then install.** Without the right signature, nothing is installed.',
      'The robot has two places for programs. The update goes into the free one. The old version stays as it is.',
      'After the restart the robot tests itself. Here a test fails, and it returns to the old version by itself.',
    ],
    `A SIGNED UPDATE (5 min)
Let a student tell the animation as a story, with the five words: arrives, check, install, test, way back.
Why check before installing, and not after? Because the installed version is the one that will start. A large file may already lie in the free place while it is checked. What counts: it is not started, not marked as valid, and thrown away if the check fails.
Two places, also called A and B: D4.6 and E4.6 have the details, also the release in waves: first 10 robots, then 100, then all.
Who makes the signature? Not every programmer. One or two people, with a key that does not lie on a normal laptop. The server that hands out the updates does not need the private key. So a fault of the server cannot make a wrong update valid.
RFC 9019 describes this for small devices: a signed list says what is in the update, for which device it is, and which version it is.`,
  );
  await H.fig(s, G + 'E6_topic4_update.gif', 'Animation: a parcel with version 7 and a seal arrives, the seal is checked, the parcel goes into place B, the robot restarts from B, a test fails, and it goes back to version 6 in place A', {
    key: 'Seal, second place, test, way back. **Leave none of the four out.**',
    src: `Source: ${cites('rfc9019')}`,
  });

  // FIGURE E6_topic4_versions.png | E6/E6_pictures.py versions
  s = D.slide(
    'Text left',
    'Back to yesterday, but not to last year',
    [
      'Version 6 has a fault, and the robot goes back to version 5. This is what the way back is for.',
      'Version 2 was signed by the maker, too. But its weak point is known to everybody by now.',
      'So the robot stores the **lowest allowed version**. This number only goes up.',
      'The maker raises it later, when nearly all robots run well with the new version.',
    ],
    `TWO WISHES (4 min)
A signature does not become wrong with time. An old update stays correctly signed for ever. It is the same thought as with the old command in E6.3: a correct seal does not mean “new”.
The two wishes disagree: the way back wants old versions, the lock wants none. The number “lowest allowed version” is the agreement.
Ask: “When may the maker raise the number from 4 to 5?” After it is clear that nobody has to return to 4. If it is raised too early, a robot with a fault in 6 has no place to go.
Where is the number stored? In a place that an update cannot lower, for example in the chip.
Uptane, a standard for updates of vehicles, uses such a counter in the signed list of each release. E6.G9.`,
  );
  await H.fig(s, A + 'E6_topic4_versions.png', 'A line with the versions 1 to 6. The lowest allowed version is 4. From 6 back to 5 is allowed after a fault; from 6 back to 2 is refused, even with a correct seal', {
    key: 'A way back for faults, **no way back to known weak points**.',
    src: `Source: ${cites('uptane_std')}`,
  });

  // FIGURE E6_topic4_chain.png | E6/E6_pictures.py chain
  s = D.slide(
    'Text left',
    'Each program checks the next one',
    [
      'When the robot is switched on, a very small program starts first. It is fixed in the chip and cannot be changed.',
      'It checks the signature of the second program and starts it. The second one checks the third one, and so on. This is called **secure boot**.',
      'Maps, settings and network weights change the behaviour as much as a program does. They are checked, too.',
    ],
    `A CHAIN (4 min)
Compare it with a relay race, in which each runner looks at the next one before giving the baton.
Why does it begin in the chip? Somebody has to be the first, and nobody can check the first one. So it is small, it was tested well, and it cannot be changed. Specialists say root of trust.
What the chain shows: this is our program. What it does not show: that our program is good. A signed program can have faults, and usually has some.
The last box is often forgotten. A map with a moved wall, or a speed limit of 5 instead of 0.5 m/s, is as effective as a changed program.
The price: a developer cannot try something quickly on such a robot. So there are development robots with other keys. They never leave the lab.`,
  );
  await H.fig(s, A + 'E6_topic4_chain.png', 'Five steps: first program fixed in the chip, boot loader, operating system, robot programs, map and settings and network weights. Each step checks the seal of the next one', {
    key: 'The chain shows that a program is **ours**, not that it is good.',
  });
  D.deeper(s, 'E6.G9', 'Keys for starts and updates');

  s = D.slide(
    'Text top',
    'And if a check fails at the start?',
    ['One morning the signature of the robot program is not correct. Perhaps the storage has a fault, perhaps somebody has changed it. The robot cannot know which.'],
    `IF A CHECK FAILS (4 min)
Ask first: “Should it start anyway? The breakfast is waiting.” Let both sides argue for a minute.
Our answer follows E3.5, fail-safe: if something is not sure, go to the state in which nobody can be hurt. For a robot with wheels this is: stand, with brakes on.
But it should not be silent. A robot that stands in the corridor and says nothing costs much time. A sentence on its screen saves most of it.
The trap: many systems start without the protection if something is missing, and write one line into a file. This looks friendly. ROS 2 does it like this as long as the setting “Enforce” is missing (E6.G7).
The ward continues without the robot. This must be possible on every day. See the plan for the bad day.`,
  );
  H.rows(
    s,
    [
      ['1  Stand', 'The brakes stay on. The motors get no power.', X.A],
      ['2  Try the other place', 'The second place holds an older version that is still allowed. Its signature is checked, too.', X.T],
      ['3  Say it', 'A sentence on the screen and a message to the service: which check has failed, and when.', X.S],
      ['4  Wait for a person', 'Somebody with the right to do it looks at the robot and starts it again.', X.INK],
    ],
    0.6, 2.2, 12.13, 0.72, 0.12, 3.6, { f1: 19, f2: 17 },
  );
  wide(s, 'The worst answer: start **without** the check, and only write one line into a file.', 5.7, 0.9, 19);

  s = D.slide(
    'Text top',
    'Most of our software was made by others',
    ['A robot uses hundreds of packages from other people. We are thankful for them, and we want to know what we install.'],
    `THINGS FROM OTHERS (4 min)
PACKAGES: “the newest one” is a different thing every day. A fixed version is the same for all robots, and it was tested. A new version comes by decision. E4.3 has the software parts list (SBOM): a list of all packages with their versions. With this list the question “is this package in one of our robots?” takes one minute.
CONTAINER IMAGES (C1.7): the same, and use images with a known maker.
NETWORK WEIGHTS: this surprises many people. Some file formats for weights can contain program code that runs while the file is loaded. The Python documentation says about its module pickle: “Only unpickle data you trust.” Formats such as safetensors store numbers and a short description, and no program.
MAPS AND SETTINGS: they come from us, and still: who has changed them, and when?
Fewer packages are a protection, too. It is the slide about doors again.`,
  );
  table(
    s,
    [
      ['What we take', 'The question', 'A good habit'],
      ['Packages', 'Which version is this?', 'fixed versions, a list of all parts (E4.3)'],
      ['Container images', 'Who has made it?', 'known makers, a fixed fingerprint'],
      ['Network weights', 'Can the file contain a program?', 'a format that stores only data'],
      ['Maps and settings', 'Who changed it, and when?', 'the same care as for programs'],
    ],
    { y: 2.05, colW: [2.9, 4.2, 5.03], rowH: 0.64, fs: 18 },
  );
  wide(s, 'You are responsible for the parts that you choose, **also for those that were free**.', 5.6, 0.9, 20);
  src(s, `Sources: ${cites('python_pickle', 'safetensors_docs')}`);

  // ═════════════════════════════ E6.5
  D.section('E6.5  What if I was wrong?', 'E6.5');
  s = H.opener('E6.5', 'What if I was wrong?', ['Every check can fail.', 'The lowest layer must hold anyway.', 'And people know what to do.'], 'About 36 minutes', `E6.5 WHAT IF I WAS WRONG? (36 min with this slide)
Goal: this is the centre of the lecture. They can explain why limits, watchdog and stop button must not depend on names and keys, and they can write a plan for the bad day on one page.`);
  await D.fit(s, A + 'E6_topic5_opener.png', 7.15, 0.9, 5.5, 5.7, 'Three open locks above a large red stop button');

  // chart: speed on day 1, from E6_webots_traces.json
  const sp = (name) => TR[name + ' | day 1'].track.filter((p) => p[0] >= 30 && p[0] <= 42.02);
  const a1 = sp('5 only the checks'),
    a2 = sp('5 checks and lowest layer'),
    len = Math.min(a1.length, a2.length);
  s = D.slide(
    'Text left',
    'Every command is genuine, and still it goes wrong',
    [
      'All checks are on. No wrong command is accepted.',
      'At second 35 the sleeve of our nurse pushes the speed on the tablet to the top. The cart gets a real command with a correct seal: 1.4 m/s, three times too fast.',
      `Without a lowest layer the cart touches something on ${N5.bad} of ${N5.n} days. The first touch comes on ${N5.bad - SIL} days after the sleeve, and on ${SIL} days before it, after the radio was silent.`,
      'With the lowest layer the same command is cut down to 0.5 m/s, and nothing is touched.',
    ],
    `A GENUINE MISTAKE (4 min)
The curves are from Webots, day 1, second 30 to 42 (experiment 5). Orange: only the three checks. Teal: all six protections. The limit cuts the COMMAND at 0.5 m/s. The measured speed is a little higher for moments. We measured at most ${VMAX} m/s with all six protections and ${VLOW} m/s with only the lowest layer, on ${DAYS} days (speed smoothed over about 0.05 s). A machine that must guarantee a speed also measures it (E3.6).
The nurse did nothing wrong. A sleeve on a touch screen is as normal as a wet floor.
Ask: “Which check could have found this?” None. The name is right, the key is right, the number is new.
A wish of the class is often: “Then check whether the speed makes sense.” Exactly. But not at the door with the names. It belongs to the lowest layer, where every command has to pass, whoever has sent it.
On the other days the picture is the same with another place. The numbers in the third paragraph count the days with at least one touch, experiment 5, only the checks. On ${SIL} days the first touch came before the sleeve, shortly after the two silent seconds. In the silence the cart drives on with the last command. We have measured the order of the events; that the silence was the cause is our explanation. For this case there is the watchdog, on the next slide.`,
  );
  H.lines(
    s,
    a1.slice(0, len).map((p) => Math.round((p[0] - 0) * 100) / 100),
    [['only the checks', a1.slice(0, len).map((p) => p[4]), 'a'], ['checks and lowest layer', a2.slice(0, len).map((p) => p[4]), 's']],
    5.7, 1.35, 7.03, 4.1, { title: 'Speed of the cart in m/s, day 1', lo: 0, hi: 1.6, unit: 0.4, fmt: '0.0', x0: 30, x1: 42, xu: 2, xf: '0', alt: 'Speed of the cart from second 30 to 42. With only the checks it jumps to 1.4 m/s at second 35; with the lowest layer it stays at about 0.5 m/s' },
  );
  key(s, 'A check says who has sent a command. It does not say that the command is **a good idea**.', 5.6, 1.0);

  // FIGURE E6_topic5_lowest_layer.png | E6/E6_pictures.py layers
  s = D.slide(
    'Text left',
    'The lowest layer holds for every command',
    [
      'Below all checks there is a small layer that every command has to pass. It has three rules.',
      '**Limit:** a faster command is cut down to 0.5 m/s.',
      '**Watchdog:** no accepted command for more than 0.3\u00a0s: order speed zero (C1.4).',
      '**Sensors:** something is in the way: drive slower (the guardian of E3.6).',
      'The stop button does not need this layer. In our example its wire cuts the power of the motors.',
    ],
    `THE LOWEST LAYER (5 min)
WHAT THE WATCHDOG DOES NOT KNOW: who has sent a command. Every accepted command starts its time again. If all checks are off, the commands of a wrong sender keep it quiet, too. And after the order the cart still rolls for a moment: on day 1 it stood ${STAND} s after the last accepted command.\nWHAT THE SENSORS DO: they lower the speed FORWARD, down to zero. The cart can still turn, because it has to turn away from the obstacle. So they make a touch rare, and they do not rule it out.\nGo through the picture from top to bottom. The violet boxes are large programs, change often, and are connected to the network. The orange box is small, changes nearly never, and has no connection to the network.
Why is this important? If the limit stands in a settings file that the network can write, it is in the violet part. Then somebody who has the password can also change the limit, and it is no second layer.
In E1.6 we had the test question “Switch off the radio. Is every person still protected?” On the next slides we ask a second one.
In real robots this layer has a safety level and its own tested hardware (E3.2). Our exercise shows the idea with a few lines of Python. A simulation is no proof for a real machine.\nTHE THIRD RULE IS SIMPLIFIED: the exercise calculates only the braking distance, v = √(2·a·d), and keeps some centimetres free for the time to react. At 0.5 m/s and 1 m/s² braking takes 12.5 cm, and each tenth of a second of reaction adds 5 cm. E3.G1 has the full formula. Cutting the power is also not the best stop for every robot (E3.5).
NIST gives the same advice for factories: safety systems stay separate from the control network, and work must be possible by hand.`,
  );
  await H.fig(s, A + 'E6_topic5_lowest_layer.png', 'Commands by radio pass three boxes: the checks, the plan, and the lowest layer with speed limit, watchdog and own sensors. Then come the wheels. A stop button is connected to the wheels with its own wire', {
    key: 'Few rules, easy to test, and **out of reach of the radio**.',
    src: `Source: ${cites('nist_sp800_82')}`,
  });

  s = D.slide(
    'Text left',
    'What the two protect: the result of 30 days',
    [
      'We count the days without any touch, and the days on which the tea arrives in time.',
      `**Only the checks:** no wrong command gets through. But the cart touches something on ${N5.bad} of ${N5.n} days.`,
      `**Only the lowest layer:** about ${N7.wrong} wrong commands are accepted in a run. ${N7.clean === N7.n ? 'Still nothing is touched.' : `Nothing is touched on ${N7.clean} of ${N7.n} days.`}`,
      `**Both:** no touch, and the tea is in time on all ${N6.n} days.`,
    ],
    `THE RESULT OF 30 DAYS (5 min)
Own simulation in Webots, ${DAYS} days for each setting. A day is another set of small accidents. “In time” means within 75 seconds.
Take time for this slide. It is the main result of the lecture. It is a result for a simulated cart between round test figures. Whether people are safe beside a real robot is shown only by the tests of E3.
Without any protection the tea arrives on ${N0.tea} of ${N0.n} days. When the cart has touched a table, it usually gets stuck there.
Only the lowest layer: the cart is led away from its line again and again, brakes in front of the tables, and returns to the route when the wrong sender stops. No test figure is touched. The tea arrives on ${N7.tea} of ${N7.n} days: delivery is not guaranteed.\nWithout any protection and with only the lowest layer nearly the same number of wrong commands is accepted (${N0.wrong} and ${N7.wrong}), because neither checks anything. The small difference comes from the length of the runs.
A second look, with another and simpler model: 200 days of a cart without Webots (E6_exercise_without_webots.py). Its days end differently, because it does not get stuck; so do not mix the two sets of numbers. Only the lowest layer: ${D200 - C200} day of ${D200} with a touch. So “nothing is touched” is a result for these days, and no guarantee. On this day (number 120) the sensors saw the test figure and ordered zero speed forward. But the cart still rolled, went on turning, and touched the figure. If the rule stops both wheels, there is no touch on ${D200} days, but the cart often cannot leave the place any more, and the tea is in time on only 39 days.
Ask: “Which of the two would you build first?” The lowest layer.`,
  );
  bars(
    s,
    ['No protection', 'Only the checks', 'Only the lowest layer', 'Both'],
    [['days without a touch', [N0.clean, N5.clean, N7.clean, N6.clean], 's'], ['days with tea in time', [N0.tea, N5.tea, N7.tea, N6.tea], 'p']],
    5.7, 1.35, 7.03, 4.15, { title: `Days out of ${DAYS} (simulation in Webots)`, hi: DAYS * 1.12, gap: 40, dir: 'col' },
  );
  key(s, 'The checks protect **the work**, the lowest layer **limits the harm**. For people it must be a tested safety function (E3).', 5.6, 1.0, { fs: 20 });

  s = D.slide(
    'Text top',
    'Somebody else has the password. Is every person still protected?',
    ['This is the test question for your robot. Go through all protections that you have for people, one by one.'],
    `THE TEST QUESTION (4 min)
E1.6 asked: “Switch off the radio. Is every person still protected?” This is the second question: “Somebody else has the radio, and the password. Is every person still protected?”
Cover the right column. Let the class vote for each row.
Row 3: the limit in a settings file. Whoever may change the file changes the limit. As a protection against a mistake it is useful. As the last layer it is not.
Row 5: a watchdog waits for a sign of life. If this message has no seal, any program can send it.
Row 6: a map with forbidden areas is a wish for the planner. The stairs need a sensor, too.
A “yes” is only the beginning. E3 asks more of such a protection: does it cover this danger, is it fast enough, does it work without the parts that have failed, and who has tested it (E3.1, E3.5)?\nIf a row says no, there are two ways: move the protection into the lowest layer, or add a second one there.
This is the moment at which security becomes part of the risk assessment of E3.1: for each hazard ask what happens if the control system is not ours any more.`,
  );
  table(
    s,
    [
      ['Protection', 'Does it still hold?', 'Why'],
      ['Stop button with its own wire', '[[k|yes]]', 'no program is in between'],
      ['Speed limit in the motor board', '[[k|yes]]', 'it is changed only by cable, then tested'],
      ['Speed limit in a settings file', '[[a|no]]', 'the password opens the file'],
      ['Sensors that brake without the planner', '[[k|yes]]', 'no message is needed'],
      ['Watchdog that accepts any message', '[[a|no]]', 'every sender can keep it quiet'],
      ['Forbidden areas in the map', '[[a|no]]', 'a map is a file, too'],
    ],
    { y: 1.85, colW: [4.5, 2.4, 5.23], rowH: 0.53, fs: 17 },
  );
  wide(s, 'For every danger to people there must be at least one “yes”, **tested as in E3**.', 5.85, 0.75, 20);

  s = D.slide(
    'Text top',
    'What does the robot do when it is in doubt?',
    ['As in C6.7, the answer grows with the problem. The first step is small, and people come in early.'],
    `IN DOUBT (4 min)
Read the ladder from top to bottom. The colours are only for reading; the numbers count.
Step 1: a refused message costs nothing. The robot still has its good commands.
Step 2: ten refused messages in two seconds are no noise any more. Somebody should look, but the robot can go on. In the exercise the cart does this.
Step 3: the watchdog. The robot does not stop because messages were refused. It stops because no command was accepted. If the checks let a wrong command through, this step does not help.
Step 4: a check of its own program or sensors fails. Then the robot does not know itself any more.
WHY NOT STOP AT THE FIRST WRONG MESSAGE? Then one faulty tablet somewhere in the house could stop all robots. A protection should not hand out new stop buttons by radio. The real stop button is free for everybody because a person stands beside the robot and sees the place.
A stop is not always the safe state: not on a crossing, not in a lift door, not with a person in the arms (C6.7, E3.5).`,
  );
  H.rows(
    s,
    [
      ['1  One strange message', 'Refuse it, write it down, go on.', X.S],
      ['2  Many in a short time', 'Refuse them, go on, and call a person.', X.T],
      ['3  No accepted command for 0.3 s', 'Order speed zero and hold the tea.', AMBER],
      ['4  A check of its own program or sensors fails', 'Stop, brakes on, and wait for a person.', X.A],
    ],
    0.6, 1.95, 12.13, 0.76, 0.12, 5.4, { f1: 19, f2: 18 },
  );
  wide(s, 'Do not stop for every refused message. Otherwise **one faulty tablet** can stop every robot in the house.', 5.65, 0.9, 19);

  // refused messages in the last two seconds, day 1
  const L = TR['5 checks and lowest layer | day 1'].lines,
    ts = [],
    cnt = [];
  for (let t = 0; t <= 47.01; t += 0.25) {
    ts.push(Math.round(t * 100) / 100);
    cnt.push(L.filter((q) => q[2] && q[0] >= t - 2.001 && q[0] <= t + 0.001).length); // the same window as in tools.py
  }
  s = D.slide(
    'Text left',
    'Would you notice it?',
    [
      'Some refused messages are normal. The radio has noise.',
      'So we decide before the first day what is **not** normal: here ten in two seconds. On day 1 the cart calls a person 0.9 seconds after the next ward has begun.',
      'Other signs: a login at night, a new device in the robot network, a drive without an order, a program version that is not on your list.',
    ],
    `NOTICE (3 min)
The curve is from the exercise, day 1, all six protections on. It counts as the cart does: all refused messages of the last two seconds. Three hills: the next ward, the copy of our tablet, the old commands. Between them the single messages that noise has damaged.
0.9 seconds: the first message of the next ward was refused at 3.4 s, the call came at 4.3 s.
Without checks nothing would be refused, and the curve would stay at zero. This is worth a thought: a robot that never refuses anything is perhaps a robot that does not look.
The limit is a choice. Low: the cart calls for every bit of noise, and after a week nobody comes. High: it calls late. D4.6 has the same problem with alarms from a fleet. E6.G11 calculates it.
The good signs are those of your own robot. Write five of them down with the people who work beside it: they know what is strange.`,
  );
  H.lines(s, ts, [['refused messages in the last 2 s', cnt, 'a'], ['limit: call a person', ts.map(() => 10), 'g']], 5.7, 1.35, 7.03, 4.1, { title: 'Refused messages in the last two seconds, day 1', lo: 0, hi: 25, unit: 5, x1: 47, xu: 10, xf: '0', alt: 'Number of refused messages in the last two seconds on day 1: three hills up to about 20 at 3 to 10 s, 15 to 21 s and 27 to 34 s; the limit is 10' });
  key(s, 'You find only what you **look for**. And somebody has to be at the other end of the call.', 5.6, 1.0);

  s = D.slide(
    'Text left',
    'The record tells you later what has happened',
    [
      'After a bad day everybody asks the same: what has happened, since when, and is it over?',
      'A useful line says **when, who, what**, and whether it was accepted. If not, why not.',
      'A copy goes to another computer at once. A record that lies only on the robot can be lost together with it.',
      'It also contains traces of people. So decide who may read it, and when it is erased.',
    ],
    `THE RECORD (3 min)
The text is the output of the exercise, day 1, with all six protections on. Let the class read it as detectives: which three things have happened?
Line 1: messages with our name and a wrong seal, over nearly the whole day. That is the copy of our tablet, and noise. Line 2: tablet-7, five seconds. Line 3: old numbers.
Who does the ward have to call? The next ward (wrong setting), and the person who has set up the new tablet.
The record also needs a clock that is right. If the clocks of robot and server differ by a minute, the story cannot be put together.
People: the lines show who worked when and where. The rules on personal data hold here, too (E3.3, E3.4). E4.4 has the ring memory: keep everything for a short time, and only the important minutes for longer.
E6.G11 shows how a record can be written so that a later change is noticed.`,
  );
  const rec = TR['5 checks and lowest layer | day 1'].text.split('\n');
  const recLines = rec.filter((l) => /^ {2}tablet/.test(l)).map((l) => l.trim().match(/^(\S+)\s+(.+?)\s+(\d+) times, from +([\d.]+) s to +([\d.]+)/))
      .map((q) => q[1].padEnd(11) + q[2].padEnd(15) + (q[3] + ' x').padEnd(7) + q[4].padStart(4) + ' to ' + q[5]);
  D.code(s, '# refused messages, day 1\n# name     reason         how often, when (s)\n' + recLines.join('\n') + '\n\n# 4.3 s: the cart calls a person', 5.7, 1.4, 7.03, 2.9, 17);
  key(s, 'Which three things have happened on this day? **Whom would you call?**', 4.5, 1.0, { fs: 20 });
  key(s, 'The last line of the record is the most important one: **the cart has told somebody.**', 5.65, 0.95);
  D.deeper(s, 'E6.G11', 'A record you can trust');

  s = D.slide(
    'Title only',
    'A plan for the bad day, on one page',
    null,
    `THE PLAN (5 min)
Do it as a game. “It is Sunday evening. Robot 12 drives without an order. Who does what?” Two students play nurse and technician on duty, the class reads the plan.
STEP 1: the stop button. Then help. Everything else can wait.
STEP 2: take the robot out of the network. Do not erase it and, if it is safe, do not switch it off: a part of the traces is only in the memory. With a mobile robot: radio off, brakes on, a sign on it.
STEP 3: copy the record, take photos, write down the time.
STEP 4: a list with names and telephone numbers, on paper. The network may not work. The law has short times for some reports, see E6.6.
STEP 5: find the cause, close it, change the keys that somebody else may have seen, install a signed program again.
STEP 6: the next slide.
NIST SP 800-61r3 has the same idea in a longer form: prepare, notice, answer, recover, learn.
Practise once a year. The first practice always finds an old telephone number.`,
  );
  [
    ['1', 'People first', 'Press stop. Look after everybody near the robot.', X.A],
    ['2', 'Cut the connection', 'Take the robot out of the network. Leave it on if this is safe.', X.A],
    ['3', 'Keep the traces', 'Copy the record, take photos, write down the time.', X.T],
    ['4', 'Tell somebody', 'The person on duty, the maker, and the office that the law names.', X.T],
    ['5', 'Repair', 'Find the cause, close it, make new keys, install a signed program.', X.S],
    ['6', 'Go back to work', 'Only after a test, and after a responsible person has said yes.', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 3) * 4.11,
      y = 1.4 + Math.floor(i / 3) * 2.15;
    D.card(s, x, y, 3.91, 1.97);
    D.dot(s, x + 0.2, y + 0.22, 0.62, r[3], r[0], { fs: 22 });
    D.txt(s, r[1], { x: x + 1.0, y: y + 0.22, w: 2.8, h: 0.62, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.2, y: y + 1.0, w: 3.5, h: 0.9, fontSize: 16.5 });
  });
  wide(s, 'Print it, write names and telephone numbers on it, and **practise it once a year**.', 5.8, 0.85, 20);
  src(s, `See also ${cites('nist_sp800_61')}`);

  s = D.slide(
    'Title only',
    'When may the robot go back to work?',
    null,
    `BACK TO WORK (3 min)
The pressure is high at this moment: the work is waiting, and the robot looks normal. So the list is written on a calm day.
Question 1 is the difficult one. If the cause is unknown, the answer is not “probably nothing”. Then the robot stays out of work. Driving slowly is no way around this question: without the cause we do not know if the limit still holds.
Question 3: every key that was in the robot or in the tablet counts as seen.
Question 5: the tests of E3, in particular stop button, speed limit, sensors. A changed program could have changed them.
AND THE WARD: how does the tea arrive on such a day? By hand. If a house cannot work for a day without its robots, this is a weak point of its own. Practise a day without robots.`,
  );
  H.check(s, [
    'Do we know the **cause**?',
    'Is the way in **closed**, on all robots?',
    'Are all keys that somebody may have seen **new**?',
    'Was the program installed again from a **signed** copy?',
    'Have the stop button, the limits and the sensors passed their **tests**?',
    'Has a person with the right to do it written a **name** under it?',
  ]);
  wide(s, 'One “no” is enough to wait. Until then the ward works **without the robot**, and it has practised this.', 5.65, 0.95, 20);

  // ═════════════════════════════ E6.6
  D.section('E6.6  Who looks after it for ten years?', 'E6.6');
  s = H.opener('E6.6', 'Who looks after it for ten years?', ['People, visits, updates, the last day.', 'A protection that is too difficult is not used.', 'And the law asks for it, too.'], 'About 28 minutes', `E6.6 WHO LOOKS AFTER IT FOR TEN YEARS? (28 min with this slide)
Goal: they see security as work with a name and a calendar. They know the main dates of the laws and where to read them. This lecture gives no legal advice.`);
  await D.fit(s, A + 'E6_topic6_opener.png', 7.15, 0.9, 5.5, 5.7, 'The robot above a line from 0 to 10 years');

  // FIGURE E6_topic6_long_life.png | E6/E6_pictures.py life
  s = D.slide(
    'Text top',
    'A robot lives longer than a phone',
    ['A lock that is good today can be weak in five years. So protection needs a person and a calendar, for all these years.'],
    `A LONG LIFE (4 min)
The example is invented: seven years of updates, ten years of use. Three years without updates are a risk that the buyer has to ask about. In the EU the maker must choose a support period that fits the time for which the product is expected to be used (Cyber Resilience Act, Article 13(8)); five years are a lower limit and not the normal answer.
Ask: “What happens in year 8?” The robot still works. But a weak point that is found now stays open. Three answers are possible: replace it, take it out of the network and let it do simple work, or pay somebody who continues the support.
So the first question before you buy: until which month and year do we get updates? The Cyber Resilience Act makes it a duty to tell this at the time of purchase (Article 13(19)).
Each event on the line needs a person. Write names next to them. In a small team one person can have several of these jobs, but no job may be without a name.`,
  );
  await D.fit(s, A + 'E6_topic6_long_life.png', 0.6, 2.2, 12.13, 4.4, 'Ten years of a robot on a line: new robot with own keys, a nurse leaves, a tablet is lost, a weak point is found, support ends after seven years, the robot is sold');

  s = D.slide(
    'Text top',
    'The safe way must be the easy way',
    ['People do not go around a protection because they are careless. They do it because they have work to do.'],
    `THE EASY WAY (3 min)
Start with the first row. A password on a paper on the robot: nobody wanted this. But at six in the morning, with a tray in the hand, a password of 20 signs is no solution.
Ask the class for examples from their own life: a door that is held open with a chair, a shared account.
Saltzer and Schroeder wrote in 1975 that a protection must be so easy to use that people apply it in the right way as a matter of routine. They call it psychological acceptability.
What helps: watch the work for an hour before you design the login. And ask one question after a month: “What do you do to save time?” Nobody is punished for the answer. E3.3 has the same idea for reports of near accidents.
A person who reports “I think I have pressed the wrong thing” is worth more than any alarm.`,
  );
  table(
    s,
    [
      ['What we see', 'What it tells us', 'What we change'],
      ['The password hangs on the robot', 'it is too long for this moment', 'a card that you hold to the tablet'],
      ['One account for all nurses', 'a change of user takes too long', 'change of user in two seconds'],
      ['A USB stick for new maps', 'the official way does not work', 'the robot fetches the map itself'],
      ['The alarm is switched off', 'it calls too often', 'fewer and better alarms (D4.6)'],
    ],
    { y: 2.0, colW: [4.0, 4.0, 4.13], rowH: 0.64, fs: 17 },
  );
  wide(s, 'If people go around a protection, **repair the protection**.', 5.55, 0.95, 21);
  src(s, `Described already in ${cites('saltzer1975')}`);

  s = D.slide(
    'Text top',
    'A visit of the technician',
    ['Service needs wide rights, from a device that comes from outside. So the visit has a beginning, an end, and a line in the record.'],
    `THE SERVICE VISIT (3 min)
The same rules hold for remote help. “The maker can always connect” is comfortable, and it is an open door for ten years. Better: the ward opens the connection for one call, and it closes by itself.
BEFORE: an appointment. Somebody who appears without one is friendly, and waits until the call to the maker is done.
DURING: the technician uses an account with his or her own name. Technical data yes, pictures of rooms no. If a picture is needed, both look at it together.
AFTER: the right ends by itself. The ward sees a list: what was changed? A short drive with the stop test, together.
Ask: “And the old service laptop?” It is a door, too: keys inside, a lock, updates, and a list of who has it.`,
  );
  await cards(
    s,
    [
      ['Before', ['- the ward asks for the visit', '- it knows the name and the time', '- the right begins on this day'], X.T, md.MdEventAvailable, '5B51B8'],
      ['During', ['- a personal account', '- technical data, no pictures of rooms', '- the robot stands beside the ward, not in it'], X.S, md.MdBuild, '0B8A8F'],
      ['After', ['- the right ends by itself', '- the ward gets a list of all changes', '- stop button and limits are tested together'], X.A, md.MdFactCheck, 'E4572E'],
    ],
    2.15,
    2.95,
    { f2: 18 },
  );
  wide(s, 'For help from afar it is the same: **the house opens the door, for one call.**', 5.4, 0.95, 20);

  s = D.slide(
    'Text top',
    'Somebody writes: “I have found a weak point in your robot”',
    ['This is a good day. Somebody has found it, and has told you first. What you do in the next hour decides whether others will tell you, too.'],
    `A REPORT (4 min)
Read the title aloud and ask: “What is your first feeling? And what do you answer?”
Many companies are afraid at this moment and call a lawyer first. Then the next person tells the newspaper instead.
A good answer in the first days is short: thank you, we have received it, this person takes care of it, you hear from us on this date.
Where do people write to? An address that can be found: on the website, in the manual. RFC 9116 describes a small text file, security.txt, for this.
THREE DIFFERENT THINGS: the report to the authorities (next slides), the message to customers who have to do something now, and the publication of the details. The first two do not wait for the update.\nThe agreement of finder and maker about the time of publication is called coordinated disclosure. E6.G10 shows the way of a report, and how to decide which weak point is repaired first.
If YOU find something in a product of others: write to the maker, do not try it out on other people's robots, and do not publish it before the maker could answer.`,
  );
  H.rows(
    s,
    [
      ['On the same day', 'Thank the person. Say who takes care of it.', X.S],
      ['In the first week', 'Check it, and give a first date. Must customers act now? Tell them now.', X.T],
      ['Then', 'Repair, test, sign, and offer the update to all robots.', X.A],
      ['With the update', 'Say what it was, and what to do. Name the finder, if he or she agrees.', X.OK],
    ],
    0.6, 2.2, 12.13, 0.7, 0.12, 3.3, { f1: 19, f2: 18 },
  );
  wide(s, 'Have an address for reports on your website **before** the first one arrives.', 5.65, 0.9, 20);
  D.deeper(s, 'E6.G10', 'Reports and priorities');

  s = D.slide(
    'Text left',
    'The last day of the robot',
    [
      'One day the robot is sold or recycled. It has seen the house for ten years.',
      '“Delete” often removes only the entry in a list. Erase all data, and check it.',
      'Was the storage encrypted **from the first day**, and is there no copy of the key? Then erasing the key is enough.',
      'And the house forgets the robot, too: remove it from every list.',
    ],
    `THE LAST DAY (3 min)
Ask: “What did you do with your last phone?”
The same steps are needed when the robot goes to a repair shop, or when a rented robot goes back.
NIST SP 800-88 Rev. 2 (September 2025) describes ways to erase storage. Erasing the key of an encrypted storage is one of them. It only works if the storage was encrypted from the first day and every copy of the key is erased, also the one in a backup. Check the result afterwards. The data at the maker need their own request.
In the Cyber Resilience Act: users must be able to remove all their data and settings permanently, in a simple and secure way (Annex I, Part I).
The other direction: the robot is still in the lists of the house. Its key, its account in the cloud, its place in the network. A new owner should not be able to order tea on our ward.`,
  );
  H.rows(
    s,
    [
      ['In the robot', 'pictures, maps, record, voices', X.S],
      ['In the robot', 'keys, passwords, the name of the network', X.T],
      ['In the house', 'its key and its rights in all lists', X.A],
      ['At the maker', 'its account and its data in the cloud', AMBER],
    ],
    5.7, 1.4, 7.03, 0.85, 0.13, 2.1, { f1: 18, f2: 17 },
  );
  key(s, 'Buy a robot with a button **“erase everything”**, and try this button on the first day.', 5.45, 1.05, { fs: 19 });
  src(s, `Source: ${cites('nist_sp800_88')}`);

  s = D.slide(
    'Text top',
    'What the law asks for, in one table',
    ['Four rules meet at our robot. Others can apply as well, for example for medical devices.'],
    `THE LAW (5 min)
STATE OF 27 DECEMBER 2026. This lecture is no legal advice.
CYBER RESILIENCE ACT, Regulation (EU) 2024/2847: for products with a data connection that are made available on the EU market in the course of business, sold or free of charge, also if they are made in Türkiye. Main points: secure standard settings, protection against access without a right, updates against weak points in the support period, a parts list of the software, an address for reports. Support period: it must fit the expected time of use, and it is at least five years; if the product is expected to be used for less time, this shorter time (Article 13(8)). Three dates (Article 71(2)): 11 June 2026 for the rules about the bodies that check products (Chapter IV), 11 September 2026 for the reports (Article 14), 11 December 2027 for the rest.\nREPORTS: a weak point that attackers already use, 14(1), and a severe incident that affects the security of the product, 14(3). The duty to report holds also for products that were placed on the market before 11 December 2027, 69(3).\nEXCEPTIONS: some products have rules of their own (Article 2), for example medical devices and cars. Security updates are free; for a product that is made to order for a business, the two can agree on something else (Annex I, Part II (8)).
MACHINERY REGULATION (EU) 2023/1230, from 20 January 2027. Annex III, 1.1.9 “Protection against corruption”: connecting a device must not lead to a dangerous situation, and the machine keeps evidence of interventions in its safety software. Türkiye has its own regulation with the same date (E3.4).
PERSONAL DATA: GDPR in the EU, KVKK in Türkiye. Pictures of people are personal data (E3.3).
LAW NO. 7545, Türkiye, March 2025: take measures, and report weak points and incidents to the Cyber Security Presidency without delay (Article 7).`,
  );
  table(
    s,
    [
      ['Rule', 'What it asks for, in one line', 'Since or from'],
      ['Cyber Resilience Act (EU) 2024/2847', 'secure products, updates for years, reports of weak points that attackers use and of severe incidents, with exceptions', '11 June 2026: bodies that check\n11 September 2026: reports\n11 December 2027: the rest'],
      ['Machinery Regulation (EU) 2023/1230', 'protect the safety of a machine against changes', '20 January 2027'],
      ['Personal data: GDPR, KVKK', 'protect pictures and traces of people', 'in force'],
      ['Türkiye, law no. 7545', 'take measures, report incidents without delay', '19 March 2025'],
    ],
    { y: 1.75, colW: [3.9, 4.5, 3.73], rowH: [0.45, 1.1, 0.7, 0.7, 0.7], fs: 16 },
  );
  wide(s, 'State of 27 December 2026, **no legal advice**. Read the text, or ask somebody who works with it every day.', 5.75, 0.85, 18);
  src(s, `Sources: ${cites('eu2024-2847', 'eu2023-1230', 'eu2016-679', 'kvkk6698', 'tr7545')}`);
  D.deeper(s, 'E6.G12', 'Standards and laws');

  // FIGURE E6_topic6_report_clock.png | E6/E6_pictures.py clock
  s = D.slide(
    'Text top',
    'A clock starts when a weak point is used against you',
    ['Makers of connected products in the EU have had this duty since 11 September 2026 (Cyber Resilience Act, Article 14). It also holds for severe incidents. The reports go to one platform of the EU agency ENISA.'],
    `THE CLOCK (3 min)
Article 14 of Regulation (EU) 2024/2847. The duty begins when the MAKER learns that a weak point in its product is actively used.
All reports: without undue delay, and AT THE LATEST after the times on the line. Within 24 hours: early warning. Within 72 hours: what is known, what the maker has done, what users can do. Final report: at the latest 14 days after a corrective or mitigating measure is available. (A mitigating measure makes the danger smaller, before the repair is ready.)
For a severe incident that affects the security of the product, 14(3), the first two times are the same, and the final report comes within one month after the 72-hour report.\nOLD PRODUCTS, TOO: the duty to report also holds for products that were placed on the market before 11 December 2027 (Article 69(3)).
The users must be informed as well (Article 14(8)).
Ask: “Could we do this on a Sunday?” 24 hours are only possible if the plan for the bad day exists: who may write this report, where is the login for the platform, who translates?
A hospital or a care home that only uses robots has other duties. Ask the person who is responsible there. In Türkiye law no. 7545 asks for reports without delay, without a number of hours in the law itself.`,
  );
  await D.fit(s, A + 'E6_topic6_report_clock.png', 0.6, 2.25, 12.13, 3.3, 'A line with four points: 0 hours, you learn of it; within 24 hours, early warning; within 72 hours, report; at the latest 14 days after a corrective or mitigating measure is available, final report; for a severe incident one month after the report');
  wide(s, '24 hours are short. **Your plan for the bad day has to contain this clock.**', 5.75, 0.8, 19);
  src(s, `Sources: ${cites('eu2024-2847', 'enisa_srp')}`);

  s = D.slide(
    'Title only',
    'Six questions before you buy or build a robot',
    null,
    `SIX QUESTIONS (3 min)
This is a slide to photograph. It works in a shop, in a meeting with a maker, and for your own project.
Let the students answer the questions for a robot that they know: the vacuum cleaner at home, the robot in the lab.
Good answers are concrete: a date, a name, a list. “Our product is very secure” is no answer to any of them.
1: E6.2. 2: E6.1. 3: E6.4 and E6.6. 4 and 5: E6.5. 6: E6.6.`,
  );
  H.check(s, [
    'Does every device have **its own key**, and how do we block one?',
    'Which **doors** are open on the day of delivery?',
    'Who signs the **updates**, and until which month and year do they come?',
    'What does the robot do **without a network**?',
    'Which **limits** cannot be changed by radio?',
    'Where do I report a **weak point**, and who answers?',
  ]);
  wide(s, 'A good answer is a date, a name or a list. **“It is very secure” is no answer.**', 5.65, 0.95, 20);

  // ═════════════════════════════ EXERCISE
  D.section('Exercise', 'Exercise');
  // FIGURE E6_exercise_world.jpg | E6/E6_webots_pictures.py
  s = D.slide(
    'Text left',
    'Exercise: who said “drive”?',
    [
      '**Guess first,** because the first run starts by itself, **without any protection**. A nurse steers a small cart with tea along a green line. Other commands arrive by accident, and the cart obeys all of them. Is the tea in time? Does the cart touch something?',
      'Then open //who_said_drive.wbt// in Webots. The control panel opens in your browser.',
      'After this run you decide which protections are on, and you look at what the cart accepts.',
    ],
    `THE EXERCISE (2 min to introduce, 30 to 45 min at the computer)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1, and the first of the eight guesses from E6.1: no protection at all. So collect the guesses first, and do not tell the result. About ten commands per second come from our nurse. After 3 seconds the tablet of the next ward begins to steer the cart, too, for 5 seconds.
Folder: webots_exercises/E6_who_said_drive, world worlds/who_said_drive.wbt. It needs Webots R2027a and Python 3, nothing else.
The radio is only a part of the program: all its messages are made inside the program itself. Only the control panel in the browser talks to Webots, on the same computer (localhost). No other computer and no service is needed. Say this at the beginning.
The panel: open an experiment, choose what you expect, press Run. “Fast” does not wait for real time; a run then takes a few seconds.
THE TABLET STEERS HERE: in the exercise the tablet sends a speed and a turn, so that the effect of a wrong command can be seen. In a real house the tablet sends a goal, and the path planner in the robot makes the speeds (table of rights in E6.2, zones in E6.G2).\nThe program is controllers/tea_cart/tea_cart.py. The function refuse(...) decides about every message and has only a few lines. The next slides explain the accidents and this function.
The board in the Webots window shows every message: a dot was accepted, a thin line was refused.
Nothing is collected and nothing is graded.`,
  );
  await D.fit(s, A + 'E6_exercise_world.jpg', 5.7, 1.35, 7.03, 3.3, 'The simulated care home from above: a green line in four rows between round tables and orange test figures, and a small cart with three cups at the start');
  D.txt(s, 'Orange: test figures. Brown: tables. Green: the way to the room.', { x: 5.7, y: 4.7, w: 7.03, h: 0.3, fontSize: 14, color: X.G });
  key(s, 'The cart must not touch anything, and the tea must arrive **within 75 seconds**.', 5.2, 1.0);

  // FIGURE E6_exercise_day.png | E6/E6_pictures.py day
  s = D.slide(
    'Text left',
    'Five small things go wrong on a normal day',
    [
      '**The next ward:** its tablet was set to our cart by mistake.',
      '**A copy of our tablet:** it was set up from a backup. It has our name and its own key.',
      '**Old commands:** a radio station is silent for two seconds. Later it sends commands that are five seconds old.',
      '**Noise** changes a digit. For each message the chance is 2%.',
      '**The sleeve** of our nurse pushes the speed to the top. This is a real command.',
    ],
    `FIVE ACCIDENTS (3 min)
The picture shows day 1. Each line is one message. The slider “Day” gives another day with other times and other noise. Day 7 is always the same day 7, so two protections can be compared fairly.
In the row of our tablet you see two gaps: the silence of the radio (about 24 to 26 s) and the sleeve, which has its own row.
Ask: “Which of these five would you find with a list of names?” Only the first one.
All times are in the program radio.py, with comments. The cart does not see where a message really comes from. Only the report knows it.`,
  );
  await H.fig(s, A + 'E6_exercise_day.png', 'Six rows over 48 seconds: our tablet nearly always; the next ward from 3 to 8 s; the copy of our tablet from 15 to 20 s; old commands from 27 to 32 s; single messages damaged by noise; the sleeve at 35 s', {
    key: 'Four send wrong commands. The fifth is **a genuine mistake**.',
  });

  s = D.slide(
    'Text top',
    'One function decides about every message',
    ['It returns an empty text for “yes”, or the reason for “no”. The reason goes into the record. The order of the three checks is important.'],
    `THE FUNCTION (3 min)
Read it aloud, line by line. NAMES, SEAL and COUNTER are switches from the panel.
seal(...) makes the seal again, with the key of our tablet, or the checksum, or nothing. It depends on the switch SEAL.
compare_digest compares two texts. The Python documentation recommends it for seals instead of the normal ==.
last is the number of the last message that was ACCEPTED, and 0 before the first one. The main program changes it only after refuse(...) has returned "".
FOR STUDENTS WHO LIKE TO PROGRAM (README, “Going further”; this is not experiment 9): add a rule of your own. Example: refuse a command that is more than 0.2 m/s faster than the last accepted one. The function may read speed, turn and cart.time. Do not forget the first command: the cart starts with speed 0, and a rule without an exception for the first command refuses all of them. A test on paper: 0.45 yes, 0.45 yes, 1.4 no, 0.45 yes. Which rules belong here, and which into the lowest layer?`,
  );
  D.code(
    s,
    `def refuse(message, last):
    if NAMES and message.name not in ALLOWED:
        return "unknown name"            # who are you?
    if not hmac.compare_digest(message.seal, seal(message.text(), KEY)):
        return "wrong seal"              # is it real?
    if COUNTER and message.number <= last:
        return "old number"              # did a newer one come?
    return ""`,
    0.6, 1.95, 12.13, 2.85, 18,
  );
  D.txt(s, 'KEY: the key of our tablet. ALLOWED: the list of names. last: the last accepted number. **Example:** last is 418. Number 419 arrives: the answer is "", and last becomes 419. Then 417 arrives: “old number”, and last stays 419.', { x: 0.6, y: 4.88, w: 12.1, h: 0.75, fontSize: 16 });
  wide(s, 'Then comes the lowest layer: watchdog, limit, sensors. **It holds for every command.**', 5.75, 0.85, 18);

  // FIGURE E6_exercise_panel_predict.png, E6_exercise_panel_map.png | E6/E6_panel_pictures.py
  s = D.slide(
    'Text top',
    'The control panel asks first',
    ['Open an experiment, choose what you expect, and only then press **Run**. Every run becomes a line in a table.'],
    `THE PANEL (2 min)
Left: experiment 4 with a prediction. Right: the way of the cart in the middle of a run with other values (day 12, highest speed 0.4 m/s, all protections on). These values are in none of the experiments, so the picture gives no answer away.
The panel opens in the browser when the world is started. If it does not, the address stands in the Webots console.
Below the experiments there are switches and sliders for own values: which checks are on, the limits of the lowest layer, one key for all, a new battery, and the day.
The table can be downloaded, so students can bring their results to the next lesson.`,
  );
  await D.fit(s, A + 'E6_exercise_panel_predict.png', 0.6, 2.0, 6.3, 4.3, 'The panel with experiment 4, Numbers: a question about the next command of the nurse, two answers to choose from, and two buttons, numbers alone and numbers with a secret key');
  await D.fit(s, A + 'E6_exercise_panel_map.png', 7.1, 1.95, 5.63, 4.4, 'The map of the panel in the middle of a run: the green line of the way in four rows, and the way of the cart so far');

  // FIGURE E6_exercise_two_runs.gif | E6/E6_animations.py runs
  s = D.slide(
    'Text left',
    'The same day, twice',
    [
      'Day 1, seen from above. Left without any protection, right with all six.',
      'Red: the last accepted command was a wrong one. It came from another sender, or it was old or damaged.',
      'On the left, the next ward begins to steer after 3 seconds, and the copy of our tablet after 15. The cart gets stuck at a table, and its nurse cannot free it any more.',
      `On the right, ${DAY1.refused} messages were refused, and the tea arrives after ${DAY1.end} seconds.`,
    ],
    `TWO RUNS (3 min)
Recorded in Webots with E6/E6_webots_traces.py. The animation is about seven times faster than the real run.
Ask: “What did the left cart do wrong?” Nothing. It obeyed.
${DAY1.refused} of ${DAY1.all} messages: ${DAY1.copy} from the copy, ${DAY1.ward} from the next ward, ${DAY1.old} old ones, ${DAY1.damaged} damaged. The ${DAY1.sleeve} commands of the sleeve were accepted, and the limit made them slow.
Orange dots are test figures, grey dots are tables.`,
  );
  await H.fig(s, G + 'E6_exercise_two_runs.gif', 'Animation: two maps side by side. Without protection the cart leaves the green line two times and gets stuck at a table. With all six protections it follows the line and arrives after ' + DAY1.end + ' seconds', {
  });
  key(s, 'Same day, same cart, same accidents. **Only the protections differ.**', 4.95, 1.0, { fs: 19 });
  D.txt(s, 'Orange: test figures. Grey: tables. Green line: the way to the room.', { x: 5.7, y: 6.05, w: 7.03, h: 0.35, fontSize: 15, color: X.G });

  s = D.slide(
    'Text top',
    `What we measured on ${DAYS} days`,
    ['Simulation in Webots. The commands are medians for one run. “Good” are the undamaged commands of our nurse, without those of the sleeve.'],
    `RESULTS (4 min)
Compare with the guesses. Each row is a sentence:
NAMES: helps against the next ward only. NUMBERS WITHOUT A SEAL: the nurse is locked out, worse than nothing. NAME, SEAL AND NUMBER: no wrong command, but the genuine mistake goes through. LOWEST LAYER: wrong commands, but no touch on these days. ALL SIX: what we want.\nThe second run of experiment 4, numbers and seal, gives the same row as “name, seal and number”: 0, 0, 9 / 9.
HOW WE COUNT: “accepted” means that a message has passed all checks. If several arrive in one moment, all are counted, and the last accepted one goes to the lowest layer. The undamaged commands of the sleeve are genuine and unwanted: they are in neither column. If noise changes one of them, it counts as a damaged command. The median is the value in the middle; values that end in .5 are rounded up. “In time”: the cart stands in the green circle within 75 seconds.
EXPERIMENT 9: how many of the six protections do you need on days 1 to 5 for no wrong command, no touch and tea in time? Three. Key and numbers are the only pair that lets no wrong command through, and with this pair alone there are touches on days 1, 3 and 5. With ONE rule of the lowest layer, either the sensors, the watchdog or the limit, days 1 to 5 are fine. A good plan for the class: first single protections, then pairs, then sets of three; one failed day is enough to drop a set. “Refuse everything” is no solution, because the tea does not arrive. On all ${DAYS} days there was a touch with the sensors on ${NINE('guard').n}, with the watchdog on ${NINE('watchdog').n}, and with the limit on ${NINE('limit').n} days (${NINE('limit').list}). With the watchdog as the only rule of the lowest layer the cart still drove ${NINE('watchdog').fast} m/s, so the missing touch was partly luck with the place. Five days are a short test, and “no touch” is not the only thing to look at. Ask what they would keep anyway: names (a readable record), the limit (speed beside people), all three rules together (each one helps in another case).
All rows with their spread are in the README of the exercise (webots_exercises/E6_who_said_drive).`,
  );
  table(
    s,
    [
      ['Protection', 'Wrong commands accepted', 'Good commands refused', `No touch / tea in time (of ${DAYS} days)`],
      ...[['None', N0], ['List of names', N1], ['Numbers without a seal', N4], ['Name, seal and number', N5], ['Only the lowest layer', N7], ['All six protections', N6]].map(([t, q]) => [t, String(q.wrong), String(q.good), `${q.clean} / ${q.tea}`]),
    ],
    { y: 2.05, colW: [3.7, 2.9, 2.6, 2.93], rowH: 0.5, fs: 17, align: ['left', 'center', 'center', 'center'] },
  );
  wide(s, 'Checks without limits, and limits without checks: **each one alone leaves a gap.**', 5.85, 0.8, 20);

  s = D.slide(
    'Text top',
    'And the answers to 3, 7 and 8',
    [`The same ${DAYS} days. Compare with the guesses that you have written down.`],
    `THE OTHER ANSWERS (3 min)
3: the checksum finds the damaged messages only. The copy of our tablet calculates a correct sum. With the secret key only the old commands are left.
7: all six protections were on in both rows. The only difference is the first number of our tablet after the new battery.
8: our key was given to the other tablets as well. So their commands have a correct seal, and their higher numbers lock out our nurse. The lowest layer was on, so nothing was touched.
All settings with their spread stand in the README of the exercise (webots_exercises/E6_who_said_drive).`,
  );
  table(
    s,
    [
      ['Protection', 'Wrong commands accepted', 'Good commands refused', `No touch / tea in time (of ${DAYS} days)`],
      ...[['3  Checksum', N2], ['3  Seal with a secret key', N3], ['7  All six, the tablet counts from one', N8], ['7  All six, the tablet uses the clock', N9], ['8  All six, but one key for all tablets', N10]].map(([t, q]) => [t, String(q.wrong), String(q.good), `${q.clean} / ${q.tea}`]),
    ],
    { y: 1.85, colW: [4.9, 2.4, 2.3, 2.53], rowH: 0.58, fs: 17, align: ['left', 'center', 'center', 'center'] },
  );
  wide(s, 'A protection can fail in two ways: it lets the wrong one in, or **it keeps the right one out**.', 5.6, 0.9, 20);

  s = D.slide(
    'Text top',
    'What the simulation leaves out',
    ['A small model shows one idea clearly. These four things are different in a real care home.'],
    `WHAT IS LEFT OUT (2 min)
Say what the numbers are good for: they compare protections under equal conditions. They do not say how safe a real cart is.
THE KEYS: in the exercise the key is calculated from the day, so that a run can be repeated. These keys are only for the simulation. A real key is random and lies in a protected part of the device.
THE SENSORS: seven thin beams against round tables. A real guard needs a sensor with a safety level, and it must see feet (E3.6).
ONLY ACCIDENTS: we use unintentional errors and noise. A person with bad intentions would look for the weakest door, perhaps not the radio at all. This is why the list of doors comes first.
ONE CART: in a fleet of a hundred there are a hundred keys, and a list of them that somebody has to look after.
OWN PROTOCOL: written by hand so that you can read it. In a product, use a tested one.`,
  );
  await cards(
    s,
    [
      ['The keys', ['Here they come from the day. Real keys are random and stay in a protected place.'], X.T, md.MdVpnKey, '5B51B8'],
      ['The sensors', ['Seven thin beams and round tables. Real feet and stairs are harder to see.'], X.S, md.MdSensors, '0B8A8F'],
      ['The people', ['Here all accidents are unintentional errors. A real plan also asks about bad intentions.'], X.A, md.MdGroups, 'E4572E'],
      ['The tablet', ['Here the tablet steers the wheels, by hand-made messages. A real tablet sends a goal, by a tested protocol.'], X.INK, md.MdCode, '5F6E7B'],
    ],
    2.0,
    3.3,
    { f1: 19, f2: 17 },
  );
  wide(s, '“No touch in 30 days” is a result of these 30 days. **It is no promise for day 31.**', 5.55, 0.95, 20);

  // ═════════════════════════════ WRAP-UP
  D.section('Wrap-up', 'Wrap-up');
  s = D.slide(
    'Title only',
    'Six sentences to take home',
    null,
    `TAKE HOME (3 min)
Let six students read one sentence each, and add one example from the lecture.
If only one sentence stays, take the fifth one.`,
  );
  H.takeaway(
    s,
    [
      ['E6.1', 'Every way in is a **door**. Close the doors that the work does not need.', X.INK],
      ['E6.2', 'A name is a claim, a **key** is a proof. Every device has its own, and every right has an end.', X.T],
      ['E6.3', 'First the **seal**, then the **number**. Encryption hides, and does not say who has written.', X.S],
      ['E6.4', 'Updates are **signed**, checked before they are installed, and have a way back.', AMBER],
      ['E6.5', 'The checks protect the work, the **lowest layer** limits the harm: it holds for every command. For people it must be a tested safety function.', X.A],
      ['E6.6', 'Security is work with a **name and a calendar**, until the last day of the robot.', X.INK],
    ],
    0.82,
    0.92,
  );

  H.quiz(
    [
      {
        name: 'who, what, and is it new?',
        ask: [
          'A message says “from tablet-1”. What does the robot know now?',
          'A technician logs in with a correct card. The robot refuses to show the bedrooms. Which of the two questions has said no?',
          'The checksum of a command is correct. Name two kinds of wrong commands that it does not find.',
          'A tablet gets a new battery and counts from one again. All six protections are on. What happens, and what helps?',
        ],
      },
      {
        name: 'when something goes wrong',
        ask: [
          'The lowest allowed version is 4. Version 2 arrives with a correct signature. What does the robot do, and why?',
          'All checks are on, and no wrong command gets through. Why does the cart still need a speed limit?',
          'Somebody has the password for the settings of the robot. Name two protections that still hold.',
          'The robot refuses twelve messages within two seconds. Its own nurse still sends good commands. Should it stop?',
        ],
      },
    ],
    [
      'Only what is written there. A correct seal helps, if only tablet-1 has this key.',
      '“What may you do?” (authorisation). Who the person is was clear.',
      'One of another sender with its own correct sum, and an old one.',
      'Its good commands are refused. Start with the clock, or store the last number.',
      'It refuses: the weak point of version 2 is known. The way back ends at version 4.',
      'Because a genuine command can be a mistake, as the sleeve on the tablet has shown.',
      'The stop button with its own wire, limits in the motor board, sensors with their own brake.',
      'No. It follows the good commands, records the others, and calls a person.',
    ],
    `ANSWERS (5 min)
1 (E6.2): also after the check of the name the robot knows only that the sender has written an allowed name.
A seal shows that somebody with the key wrote the message. It points to one device only if this device alone has the key.\n2 (E6.2): authentication was successful, authorisation was not.
3 (E6.3): everybody can calculate a checksum. Also right: a genuine command that is a mistake.
4 (E6.3): experiment 7. In the example we calculate 17 minutes.
5 (E6.4): ask also when the maker may raise this number.
6 (E6.5): experiment 5.
7 (E6.5): a limit in a settings file does not count. A map with forbidden areas does not count.
8 (E6.5): if no command were accepted any more, the watchdog would order speed zero.`,
  );

  D.terms(
    [
      ['Security', 'Protection of a robot and its data against use, change or reading by people and programs that have no right to it.', 'E6.1'],
      ['Zone', 'A part of the network whose devices work together. Between two zones only a short list of rules lets something pass.', 'E6.1'],
      ['Authentication', 'The answer to “Who are you?”: a proof that a person or a device is the one that it claims to be.', 'E6.2'],
      ['Authorisation', 'The answer to “What may you do?”: the list of acts that are allowed to this person or program.', 'E6.2'],
      ['Least privilege', 'Every person and every program gets the smallest set of rights that is enough for the work.', 'E6.2'],
      ['Key', 'A long random number. Whoever has it can make or check a seal, or read encrypted data.', 'E6.2'],
      ['Checksum', 'A short number calculated from a message. It finds changes by noise. Everybody can calculate it.', 'E6.3'],
      ['Seal (message authentication code)', 'A short text made from a message and a secret key that both sides share. It shows that somebody with this key wrote the message, and that it was not changed.', 'E6.3'],
      ['Signature', 'A seal made with a private key. Everybody can check it with the public key, but only the owner can make it.', 'E6.3'],
      ['Certificate', 'A small signed document that connects a name with a public key, for a limited time.', 'E6.G5'],
      ['Encryption', 'It makes data unreadable for everybody who does not have the key.', 'E6.3'],
      ['Replay protection', 'A number that only goes up (sequence number) or a time in every message, so that no message is accepted a second time.', 'E6.3'],
      ['Secure boot', 'Each program checks the signature of the next one before it starts it. The first one is fixed in the chip.', 'E6.4'],
      ['Lowest allowed version', 'A stored number that only goes up. The robot does not install anything older, even with a correct signature.', 'E6.4'],
      ['Lowest layer', 'Limits, watchdog and the robot\'s own sensors directly in front of the motors. No message by radio can change them.', 'E6.5'],
      ['Record (event log)', 'Lines that say when, who, what, and why something was refused. A copy lies outside of the robot.', 'E6.5'],
      ['Weak point (vulnerability)', 'A fault in a product through which somebody could get in or change something without a right.', 'E6.6'],
      ['Support period', 'The time in which the maker repairs weak points and sends updates.', 'E6.6'],
    ],
    `WORDS (for reading)
The English words on these pages are the ones in documents and laws. The full glossary with Turkish words is in the book.`,
  );

  D.sources(
    [
      { head: 'Methods', ids: ['saltzer1975', 'rivest1978', 'rfc2104', 'nist2015sha', 'rfc8032', 'nist_fips186_5', 'rfc6479', 'threat_manifesto'] },
      { head: 'Guides', ids: ['nist_sp800_63b', 'nist_sp800_82', 'nist_sp800_61', 'nist_sp800_88', 'nist_sp800_193', 'etsi303645'] },
      { head: 'Robots, messages and updates', ids: ['ros2_docs_security', 'ros2_docs_sros2_setup', 'ros2_docs_access', 'ros2_design_dds', 'ros2_design_enclaves', 'mayoral2022sros2', 'kim2018ros', 'mavlink_signing', 'vda5050', 'rfc9019', 'tuf_spec', 'uptane_std', 'python_hmac', 'python_secrets', 'python_pickle', 'safetensors_docs'] },
      { head: 'Weak points and reports', ids: ['certcc_cvd', 'rfc9116', 'osv_dev', 'cvss4', 'epss_first', 'enisa_srp', 'eu_cra_reporting'] },
      { head: 'Standards', ids: ['iec62443_3_2', 'iec62443_3_3', 'iec62443_4_1', 'iec62443_4_2', 'en50742_2026'] },
      { head: 'Laws, official texts', ids: ['eu2024-2847', 'eu2023-1230', 'eu2022-30', 'eu2023-2444', 'eu2026-339', 'eu2016-679', 'kvkk6698', 'tr7545'] },
      { head: 'Models, programs and icons', ids: [['menagerie', 'TIAGo on the title picture, Apache 2.0'], ['material_icons', 'Apache 2.0']], lines: ['Exercise: Webots R2027a, Cyberbotics'] },
      { head: 'Made for this course', lines: ['All drawings, animations, charts and simulations: own work. You may use and change them; the robot model keeps the licence of its maker.'] },
    ],
    `Full references are in the database of the course (lib/references). All sources of this lecture were opened in December 2026.

READ COMPLETELY OR IN PARTS: the laws (the articles that are named), the guides of NIST and ETSI, the RFCs, the documents of ROS 2, MAVLink, VDA 5050, TUF and Uptane, Kim et al. (2018).
PUBLIC PAGES ONLY: the standards IEC 62443 and EN 50742. Their full texts were not opened, and nothing is copied from them.

The laws are described in their state of 27 December 2026. The lecture is no legal advice.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['E6.G1', 'Four questions for a design', 'A list of dangers for our tablet, and its tests'],
      ['E6.G2', 'A network in zones', 'Which message may pass which border'],
      ['E6.G3', 'Rights as a program', 'Roles, an end for each right, two people, and tests'],
      ['E6.G4', 'A signature with small numbers', 'Calculated by hand, and the sizes of real keys'],
      ['E6.G5', 'Certificates', 'Who vouches for a key, and what if it is lost'],
      ['E6.G6', 'Number, clock or question', 'Three ways to refuse old messages, and a restart'],
      ['E6.G7', 'Protected ROS 2', 'How to switch it on, files, and a list of rights'],
      ['E6.G8', 'What protection costs', 'Microseconds, bytes, and measurements by others'],
      ['E6.G9', 'Keys for starts and updates', 'Four roles, and what a release says about itself'],
      ['E6.G10', 'Reports and priorities', 'The way of a weak point, and which one comes first'],
      ['E6.G11', 'A record you can trust', 'A chain of fingerprints, and the limit for an alarm'],
      ['E6.G12', 'Standards and laws', 'IEC 62443, EN 50742, the EU rules and Türkiye'],
    ],
    `GO DEEPER
Twelve items for readers. None of them is needed for the exercise.
Good first items: E6.G1 for people who design a robot, E6.G3 for people who write programs, E6.G12 for people who sell a robot.
All items are about protection. E6.G4 needs powers and remainders, nothing else.`,
  );

  // ---- G1
  s = D.deep(
    'E6.G1',
    'Text top',
    'Four questions on one page',
    [''],
    `FOR READERS
The four questions are from the Threat Modeling Manifesto, written by a group of people who do this work. A threat model is a written answer to them. It does not need a special program.
When? Before the first line of the program, and again after each large change. Do it together, in a small group. Invite a nurse.
What is a good size? One page for each door. If a list has 200 lines, nobody reads it.
The third question has four possible answers: remove the door, make the danger smaller, give it to somebody who can handle it (for example a service with a contract), or accept it, with a name and a date.
The fourth question is for the next meeting: which protection did we plan and never build?`,
  );
  gain(s, 'You get a way to look for dangers in a design, with one filled example.');
  table(
    s,
    [
      ['Question', 'For the tablet of our ward'],
      ['1  What are we working on?', 'A tablet sends “go to room 12”, “stop” and slow driving, by radio, inside one house.'],
      ['2  What can go wrong?', 'Six kinds of trouble: see the next page.'],
      ['3  What are we going to do about it?', 'One protection for each kind, and a limit that holds without the tablet.'],
      ['4  Did we do a good enough job?', 'A test for every protection. A look at the list once a year and after each change.'],
    ],
    { y: 1.75, colW: [4.2, 7.93], rowH: 0.82, fs: 18 },
  );
  wide(s, 'Ask them for **every door**, together with somebody who works beside the robot.', 6.0, 0.7, 19);
  src(s, `Source of the questions: ${cites('threat_manifesto')}`);

  s = D.deep(
    'E6.G1',
    'Text top',
    'Six properties, and what protects them',
    [''],
    `FOR READERS
Read each row as a question to the design: “Can somebody ... ?” The first column is the property that we want to keep.
Order of the rows: as in the lecture, except the last one.
TRACEABLE needs a remark (documents say non-repudiation): with a shared key both sides can make the seal. So the record shows it to us, but it does not convince a third person. A signature does.
STILL WORKS is the difficult one for radio. Nobody can guarantee that a radio link works. So the design question is another one: what does the robot do without it? See C6.7.
This list of six is a common one in software. For a robot we add a seventh question to each row: what happens to the people if this property is lost?`,
  );
  gain(s, 'You get six questions that find most gaps, and the topic that answers each one.');
  table(
    s,
    [
      ['We want', 'The gap, as a question', 'Our protection', 'Topic'],
      ['The right sender', 'Can another device use our name?', 'own key, seal', 'E6.2'],
      ['Unchanged', 'Can a digit change on the way?', 'seal', 'E6.3'],
      ['Traceable', 'Can we find out later who sent it?', 'record, signature', 'E6.5'],
      ['Not readable', 'Can others see where people live?', 'encryption, send less', 'E6.3'],
      ['Still works', 'What if the radio is silent?', 'watchdog, work by hand', 'E6.5'],
      ['Only own rights', 'Can the tablet change the limits?', 'table of rights', 'E6.2'],
    ],
    { y: 1.75, colW: [2.6, 4.7, 3.53, 1.3], rowH: 0.56, fs: 17 },
  );
  wide(s, 'For a robot, add to every row: **what happens to the people if this is lost?**', 5.95, 0.75, 19);

  s = D.deep(
    'E6.G1',
    'Text top',
    'From a wish to a test: one page for our cart',
    [''],
    `FOR READERS
Every protection of the lecture as a line that somebody can test. The team keeps this page with the date, the version of the program and the name of the person who has tested.
WHERE THE NUMBERS COME FROM: the exercise, all six protections on, ${DAYS} days in Webots; the rights from E6/E6_rights_example.py. The time to stand still is from day 1: from the last accepted command before the silent radio until the cart is slower than 0.02 m/s and 0.05 rad/s. Of this time, 0.3 s are the watchdog and the rest is braking.
WHAT EACH LINE DOES NOT SHOW. 1: who else has the key. If another device also has this key, this test can fail, as experiment 8 shows. And it passes if this device is silent during the test. 2: how old a command is (E6.G6). 3: if standing still is the safe state in this place (E3.5), and what happens if a wrong command is accepted and keeps the watchdog quiet. 4: the measured speed is above the limit for moments, and it is smoothed over about 0.05 s; with only the lowest layer we measured ${VLOW} m/s. A real machine measures its speed. 5: if the clock of the tablet is wrong. 6: who has logged in with a card of somebody else.
AFTER REPAIRS AND UPDATES all lines are tested again. A test in a simulation is a beginning, and the same page is needed for the real robot.`,
  );
  gain(s, 'You get a page of tests that you can copy for your own robot.');
  table(
    s,
    [
      ['What we want', 'Protection', 'The test must show', 'Measured'],
      ['Only our tablet moves the cart', 'own key, seal', '0 wrong commands', `0 on all ${N6.n} days`],
      ['No old command is driven', 'number', '0 old commands', `0 on all ${N6.n} days`],
      ['Commands stop: the cart stands', 'watchdog, 0.3 s', 'within 1 s', `${STAND} s`],
      ['A mistake stays slow', 'limit, 0.5 m/s', 'at most 0.55 m/s', `at most ${VMAX} m/s`],
      ['A new battery is no problem', 'number from the clock', 'tea in time', `${N9.tea} of ${N9.n} days`],
      ['A right can end', 'table of rights', 'answer: no', 'answer: no'],
    ],
    { y: 1.75, colW: [3.9, 3.0, 2.7, 2.53], rowH: 0.55, fs: 17 },
  );
  wide(s, 'Test again after every repair and every update. **Write down who has tested, and when.**', 5.9, 0.75, 19);

  // ---- G2
  // FIGURE E6_G2_zones.png | E6/E6_deeper_pictures.py zones
  s = D.deep(
    'E6.G2',
    'Text top',
    'The house, drawn as zones',
    [''],
    `FOR READERS
Draw it for your own robot before you buy hardware. The number of arrows is more important than the number of zones.
IEC 62443-3-2 asks for this step: divide the system into zones and conduits (the ways between them), judge the risk of each, and set a target for its protection. We did not open the full text of the standard; this is from its public description.
The last zone is inside the robot. Robot 12 has its own small network: planner, sensors, motor board. The outside may send a goal and a stop. It may not send a speed.
NIST SP 800-82 Rev. 3 gives the same advice for factories: separate networks, and as few connections as possible between them.
Also separate the test system from the working system. A program on the desk should not be able to move a robot on the ward (C1.5).`,
  );
  gain(s, 'You get a drawing that says for each border what may pass.');
  await D.fit(s, A + 'E6_G2_zones.png', 0.6, 1.65, 12.13, 4.3, 'Four zones: guests, office, robots, inside robot 12. Between guests and office nothing passes. From office to robots only orders. From robots into robot 12 only goals and stop');
  wide(s, 'Write one line for each arrow. **What has no line does not pass.**', 6.0, 0.7, 19);
  src(s, `Sources: ${cites('iec62443_3_2', 'nist_sp800_82')}`);

  s = D.deep(
    'E6.G2',
    'Text top',
    'Rules for a message broker',
    [''],
    `FOR READERS
Many fleets send all messages through one computer, the message broker (E1.6, D4). It sees who writes and who reads, so it is a good place for rules.
A topic is a name for a kind of message. In the table, <own number> means that robot 12 may only use its own branch. Otherwise robot 12 could answer for robot 13.
Each device logs in with its own certificate, and the connection is protected (TLS). VDA 5050 describes the messages and leaves this set-up to the owner of the broker.
The broker sees everything. So it is an important door itself: few people, updates, a record. A seal inside the message, from the sender to the robot, holds even if the broker is wrong.
Test the rules of your own broker, with one test for each “nothing” in the table. The expected answer is always a refusal.`,
  );
  gain(s, 'You get the rights of three senders, written as a table for the broker.');
  table(
    s,
    [
      ['Who', 'May write', 'May read'],
      ['Fleet manager', 'orders for all robots', 'the state of all robots'],
      ['Robot 12', 'its own state', 'its own orders'],
      ['Screen of the ward', 'nothing', 'the state of the robots on this ward'],
      ['All others', 'nothing', 'nothing'],
    ],
    { y: 1.8, colW: [3.4, 4.2, 4.53], rowH: 0.68, fs: 18 },
  );
  wide(s, 'Write a test for each “nothing”: **robot 13 must not be able to write in the place of robot 12.**', 5.5, 1.0, 19);
  src(s, `VDA 5050 leaves this set-up to the owner of the broker: ${cites('vda5050')}`);

  // ---- G3
  s = D.deep(
    'E6.G3',
    'Text top',
    'The table of rights as a program',
    [''],
    `FOR READERS
The complete program with its tests is E6/E6_rights_example.py. It runs with plain Python 3.
RIGHTS is a part of the table of E6.2. Missing here: the fleet manager, the updater with its rule “only if signed”, and the finder of cups.
request says exactly what is wanted: the act, the robot, and for an update the version. yes contains the people who have said yes. Each of them has proven before who he or she is (E6.2). Two people count only if both have said yes to the SAME request. That two technicians are logged in is not enough.
RIGHTS.get(role, set()) is the most important place: an unknown role gets an empty set, so the answer is no. If a program breaks here and the caller goes on, the answer would be yes by mistake. So the caller must treat an error as no.
now < end: the right has an end. Where does “now” come from? If the clock of the robot is wrong, the right can last too long. E6.G6.
THE STOP BUTTON is not in this program. It has its own wire and asks no program. “ask to stop” is the message by radio.
Who may change RIGHTS? It is an act like the others, and it needs two people.`,
  );
  gain(s, 'You get ten lines that decide who may do what.');
  D.code(
    s,
    `RIGHTS = {"nurse": {"send", "ask to stop"},
          "technician": {"ask to stop", "set speed", "install"},
          "planner": {"drive"}}
TWO_PEOPLE = {"set speed", "install"}

def may(request, yes, now):         # yes: {name: (role, end, request)}
    act = request[0]                # ("install", "robot 12", "version 7")
    able = [name for name, (role, end, said_yes_to) in yes.items()
            if said_yes_to == request and now < end
            and act in RIGHTS.get(role, set())]
    return len(able) >= (2 if act in TWO_PEOPLE else 1)`,
    0.6, 1.75, 12.13, 4.1, 18,
  );
  wide(s, 'An unknown role, an unknown act, a right that has ended: the answer is **no**, without a special line for it.', 6.0, 0.8, 18);

  s = D.deep(
    'E6.G3',
    'Text top',
    'Seven tests that belong to it',
    [''],
    `FOR READERS
All seven tests pass (own run). Five of the seven expect a “no”. In most projects only the “yes” is tested, because a missing right is noticed at once. A right that is too wide is not noticed.
Row 4: both have said yes, but to different versions. This happens on a busy day.
Row 6 is the end of a right: the two technicians have it until 17:00.
Row 7: a visitor may press the button on the robot. A message from the phone of the visitor is refused.
Run the tests after each change of the table. If a new role is added, add at least one “no” for it.
A next step for larger teams: write the rules into a file, let a second person read each change, and keep the history.`,
  );
  gain(s, 'You get tests that also check the “no”.');
  table(
    s,
    [
      ['Who says yes', 'To what', 'Answer'],
      ['a nurse', 'send robot 12 to room 7', '[[k|yes]]'],
      ['one technician', 'install version 7', '[[a|no]]'],
      ['two technicians', 'both: install version 7', '[[k|yes]]'],
      ['two technicians', 'one: version 7, the other one: version 6', '[[a|no]]'],
      ['a nurse', 'change the working speed', '[[a|no]]'],
      ['two technicians, after their right has ended', 'both: install version 7', '[[a|no]]'],
      ['the phone of a visitor', 'stop, by radio', '[[a|no]]'],
    ],
    { y: 1.75, colW: [5.3, 4.9, 1.93], rowH: 0.48, fs: 17 },
  );
  wide(s, 'A missing right is noticed on the first day. **A right that is too wide is found only by a test.**', 5.85, 0.85, 18);

  // ---- G4
  // FIGURE E6_G4_clock_of_33.png | E6/E6_deeper_pictures.py clock33
  s = D.deep(
    'E6.G4',
    'Text left',
    'Calculating on a clock with 33 numbers',
    [
      '//You can calculate a signature by hand after two slides.//',
      'On a normal clock, 10 + 5 is 3. We calculate in the same way on a clock with 33 numbers: divide by 33 and keep the **remainder**.',
      'Start with the message 5 and multiply by 5 again and again: 5, 25, 26, 31, 23, 16, 14.',
      'The results jump around. Methods with two keys use such jumps.',
    ],
    `FOR READERS
“mod 33” means: the remainder after a division by 33. 5 times 25 is 125, and 125 = 3 · 33 + 26. So the next number is 26.
The method on the next slide is RSA, published by Rivest, Shamir and Adleman in 1978. It is not the newest one, but it can be calculated by hand.
Newer methods, for example Ed25519, use points on a curve instead of a clock. They need shorter keys for the same strength.
The example is for understanding and protects nothing. Real numbers have more than 600 digits.`,
  );
  await H.fig(s, A + 'E6_G4_clock_of_33.png', 'A clock with the numbers 0 to 32. Arrows show the way 5, 25, 26, 31, 23, 16, 14, each step multiplies by 5');

  s = D.deep(
    'E6.G4',
    'Text top',
    'Sign with 7, check with 3',
    [''],
    `FOR READERS
The keys: choose two prime numbers, 3 and 11. Their product 33 is the size of the clock. Then choose two numbers whose product leaves the remainder 1 after a division by (3 − 1)(11 − 1) = 20. We take 3 and 7, because 21 = 20 + 1.
Public: 33 and 3. Private: 7. The two prime numbers and the 7 stay with the signer. The example is so small that it protects nothing. Real keys have 617 digits or more (2,048 bits), and a library makes them.
The check with a changed message: the robot receives message 6 with the signature 14. It calculates 5, and 5 is not 6.
In reality the message is first made short with a hash function (SHA-256) and filled up to the full length in a fixed way (FIPS 186-5). Without these steps the method is not safe. Never write it yourself for a product; use a tested library.
All numbers: E6/E6_numbers.py.`,
  );
  gain(s, 'You see why one key can make a signature and the other one can only check it.');
  H.formula(s, E + 'keys', '**The keys.** Public: 33 and 3. Private: 7.', 0.6, 1.75, 12.13, 0.95, { fs: 20, split: 8.0, size: 17 });
  H.formula(s, E + 'sign', '**Sign** the message 5 with the private 7.', 0.6, 2.85, 12.13, 0.95, { fs: 20, split: 8.0, size: 17 });
  H.formula(s, E + 'check', '**Check** with the public 3: the message comes back.', 0.6, 3.95, 12.13, 0.95, { fs: 20, split: 8.0, size: 17 });
  D.txt(s, ['- Somebody changes the message to 6 and keeps the signature 14. The check gives 5, and the robot refuses it.', '- The robot stores only the public 33 and 3. With them it can check signatures and cannot make any.'], { x: 0.6, y: 5.05, w: 12.1, h: 1.0, fontSize: 17, paraSpaceAfter: 6 });
  wide(s, 'This toy protects nothing: **33 is too small**. Real numbers have more than 600 digits.', 6.0, 0.62, 18);
  src(s, `Sources: ${cites('rivest1978', 'nist_fips186_5')}`);

  s = D.deep(
    'E6.G4',
    'Text top',
    'The seal with a shared key, and real sizes',
    [''],
    `FOR READERS
HMAC (RFC 2104) first brings the key to the length of one block of the hash function, 64 bytes for SHA-256: a shorter key is filled up with zeros, a longer one is hashed first. This is k₀. Then it is combined with two fixed patterns: b (inner, the byte 36 in hexadecimal, repeated) and a (outer, the byte 5c, repeated). “Exclusive or”, the plus in a circle, gives 1 where two bits differ and 0 where they are equal. The two bars mean: write one after the other. The hash H is calculated twice, inside and outside.\nThis form was examined in public for decades. Use it from a library and do not build a shorter one.
In the exercise and in the numbers of E6.3, H is SHA-256.
SIZES: the seal of HMAC-SHA-256 has 32 bytes. Many protocols send only the first 16 bytes or fewer. A public key of Ed25519 has 32 bytes, its signature 64 (RFC 8032). RSA with 3,072 bits has signatures of 384 bytes.
The command of the example has 24 bytes. With the full seal it is 56.
Compare seals with hmac.compare_digest. The Python documentation recommends it for this work.
FUTURE: large quantum computers would break RSA and Ed25519, but not HMAC with a long key. New signature methods are standardised (NIST FIPS 204 and 205, 2024). A robot that lives for ten years should be able to change its method by an update.`,
  );
  gain(s, 'You know the formula behind the seal of E6.3, and how many bytes each method adds.');
  H.formula(s, E + 'hmac', '**HMAC.** k₀: the key, filled up to 64 bytes. m: the message. H: a hash function. a, b: two fixed patterns.', 0.6, 1.75, 12.13, 1.1, { fs: 20, split: 6.6, size: 17 });
  table(
    s,
    [
      ['Method', 'Who can make it', 'Bytes that it adds'],
      ['CRC-32 (checksum)', 'everybody', '4'],
      ['HMAC-SHA-256', 'both sides', '32, often shortened to 16'],
      ['Ed25519 (signature)', 'the owner of the private key', '64'],
      ['RSA with 3,072 bits (signature)', 'the owner of the private key', '384'],
    ],
    { y: 3.05, colW: [4.6, 4.3, 3.23], rowH: 0.5, fs: 17 },
  );
  wide(s, 'The command “tablet-1;418;0.450;0.120” has **24 bytes**. Its seal is longer than the message.', 5.85, 0.75, 19);
  src(s, `Sources: ${cites('rfc2104', 'rfc8032')}`);

  // ---- G5
  // FIGURE E6_G5_chain_of_certificates.png | E6/E6_deeper_pictures.py cert
  s = D.deep(
    'E6.G5',
    'Text left',
    'Who vouches for a key?',
    [
      '//You know what a certificate says, and why three of them form a chain.//',
      'A new tablet shows its public key. How does the robot know that it is really our tablet?',
      'Somebody whom the robot trusts signs a small document: **this name belongs to this key, until this date**. This is a certificate.',
      'The robot stores the **public** key of the first authority. From it the robot checks the chain down to the tablet.',
      'The **private** key of the first authority stays offline. If the second one is lost, it signs a new one, and the old one is blocked.',
    ],
    `FOR READERS
The common format is X.509. It is used by browsers, by ROS 2 (E6.G7) and by many machines.
CHECKS OF THE ROBOT. For every certificate of the chain: is the signature correct? Is today between the two dates? Is it absent from the current list of blocked certificates? For the two authorities also: may this key sign other certificates? For the tablet: is this the name that I expect, and may its key be used for this work? Every answer must be yes. One no, and the robot refuses.
After the certificate comes a second step: the tablet must show that it HAS the private key. It signs a new random number for this. A certificate alone is public and proves nothing.
FIRST DAY: how does the tablet get its certificate? The tablet makes the key pair itself, and the private key never leaves it. A person with the right to do it compares a number on both screens and says yes. This moment deserves the most care.`,
  );
  await H.fig(s, A + 'E6_G5_chain_of_certificates.png', 'Three documents: authority of the house, valid for 10 years, signed by itself; authority for tablets, valid for 2 years; tablet-1, valid until 1 March. Each is signed by the one above. The robot knows only the first key');

  s = D.deep(
    'E6.G5',
    'Text top',
    'A tablet is lost: short dates or a list?',
    [''],
    `FOR READERS
Both ways are used, often together.
SHORT DATES: the certificate of a tablet is valid for one day or one week, and the tablet fetches a new one by itself. A lost tablet must not get a new one: somebody tells the service that renews. The robot does not have to know anything.
LIST: the robot fetches a list of blocked certificates. This is quick if the robot has a network. A robot in the cellar works with the old list.
What does the robot do if it has no fresh list? This is a decision for the table of E6.5: for driving slowly to a room perhaps go on for one day; for updates and new rights, no.
Both ways need a clock that is right. After a long time without power the clock can be wrong by years. Then every certificate is “not yet valid”, and the robot refuses everybody. Test this case.
Calendar: certificates end on a Sunday. Write the dates down, and let the system warn 30 days before.`,
  );
  gain(s, 'You can choose how a robot learns that a device is blocked.');
  table(
    s,
    [
      ['', 'Short dates', 'List of blocked devices'],
      ['How it works', 'valid for one day, renewed automatically', 'the robot fetches the list every few minutes'],
      ['How long can a lost tablet still work?', 'until its date', 'until the next list'],
      ['Needs', 'a renewal that never fails, a right clock', 'a network, a right clock'],
      ['A robot without a network', 'refuses everybody after the date', 'works with an old list'],
    ],
    { y: 1.8, colW: [3.5, 4.3, 4.33], rowH: 0.68, fs: 17 },
  );
  wide(s, 'Decide before the first day what the robot does **without a fresh list**. And test a clock that is wrong.', 5.6, 0.95, 19);

  // ---- G6
  s = D.deep(
    'E6.G6',
    'Text top',
    'Three ways to know that a message is new',
    [''],
    `FOR READERS
THREE DIFFERENT PROPERTIES: in the right order, recent, and made for this moment. A number shows only the first one: a command that was delayed for a minute, with no newer one behind it, still has the highest number. For speed commands the watchdog and a time in the message close this gap.\nNUMBER: no clock is needed. Both sides must remember something, also without a battery.\nTIME: two clocks must agree, and also stay right after a restart. Decide what happens with a time that lies in the future, and what the robot does if it has no time at all. Example: a message may be 0.3 s old, and it travels for 0.02 s. If the clock of the tablet is 0.5 s behind, the message looks 0.52 s old, and every good command is refused. C1.G14 shows how clocks are compared.
A time alone lets the same message pass twice within the allowed 0.3 s. So many systems use a time that must also grow. This is the number again. MAVLink 2 does it (it calls its seal “signing”, but the key is shared by both sides): a time stamp in steps of 10 µs since 2015, that must always be higher than the last one.
QUESTION AND ANSWER: the robot sends a new random number, and the sender seals this number together with its command. It is the strongest way, because the robot itself has made the “new”. It costs one trip there and back for each command. Good for rare acts: unlock, update, change of a limit.`,
  );
  gain(s, 'You can choose between a number, a clock and a question.');
  table(
    s,
    [
      ['', 'Number that goes up', 'Time stamp', 'Question and answer'],
      ['The robot accepts', 'higher than the last one', 'not older than 0.3 s', 'the answer to its own random number'],
      ['What this shows', 'it comes after the last one', 'it is recent', 'it was made after the question'],
      ['Must be stored', 'the last number, on both sides', 'the last time, against repeats', 'the open question'],
      ['Needs', 'a memory that survives', 'two clocks that agree', 'a way there and back'],
      ['Good for', 'many commands', 'commands, in a house with good clocks', 'rare acts: unlock, update'],
    ],
    { y: 1.8, colW: [2.2, 3.3, 3.2, 3.43], rowH: 0.62, fs: 16 },
  );
  wide(s, 'Often two are combined: MAVLink uses **a time that must also go up**.', 5.8, 0.8, 19);
  src(s, `Source: ${cites('mavlink_signing')}`);

  // FIGURE E6_G6_window.png | E6/E6_deeper_pictures.py window
  s = D.deep(
    'E6.G6',
    'Text top',
    'When messages overtake each other',
    [''],
    `FOR READERS
In some networks message 416 arrives after 418. With the simple rule “higher than the last one” it is refused. For speed commands this is right: we want the newest one only.
For other messages, for example parts of a map, every one is needed. Then the receiver remembers a window: the highest number and, for each of the last numbers, if it has been seen.
Example with a window of 8: the highest is 418. Seen: 411, 412, 414, 415, 417, 418. 416 is accepted once. 415 was seen before. 409 is too old to know, so it is refused. 419 moves the window.
Real windows are larger, for example 32 or 64 numbers. RFC 6479 describes a way to store them that is fast also for larger ones.
In every case: first check the seal, then touch the window.`,
  );
  gain(s, 'You can accept late messages, and still accept each one only once.');
  await D.fit(s, A + 'E6_G6_window.png', 0.6, 1.75, 12.13, 2.95, 'Numbers 408 to 421. The window contains 411 to 418. 409 is too old, 415 was seen before, 416 is late but new, 419 is higher and moves the window');
  D.txt(s, ['- **For commands** take the simple rule: only higher numbers. An old speed is of no use.', '- **For parts of a map** take a window: each part is needed, in any order.'], { x: 0.6, y: 4.85, w: 12.1, h: 0.95, fontSize: 18, paraSpaceAfter: 6 });
  wide(s, 'What is older than the window is refused, **because the robot cannot know any more**.', 5.95, 0.75, 19);
  src(s, `Source: ${cites('rfc6479')}`);

  s = D.deep(
    'E6.G6',
    'Text top',
    'After a restart',
    [''],
    `FOR READERS
These protections need care at every restart, and restarts happen on ordinary days.
THE TABLET FORGETS ITS NUMBER: exercise, experiment 7.
THE ROBOT FORGETS THE LAST NUMBER: then an old message would be new for it. It must not guess. If it stores the last accepted number after every message, it can go on. If it stores it less often, it asks a question first: the robot sends a random number, and the first message must contain it.\nTHE TABLET CAN RESERVE NUMBERS: before it uses 1,000 to 1,999 it writes 2,000 into its memory. After a restart it goes on with 2,000. The numbers between are lost, and this does no harm.\nReady-made protocols have both parts. Use one of them.
THE CLOCK IS WRONG: many small computers have no battery for the clock. After the start they believe that it is 1970 or the day on which the program was built. MAVLink advises to store the time stamp regularly.
BOTH ARE NEW: a new robot and a new tablet have no common past. Then a person brings them together, on the first day (E6.G5).
Put these four cases into the automatic tests. They are cheap to test and expensive on the ward.`,
  );
  gain(s, 'You have four test cases that are often forgotten.');
  table(
    s,
    [
      ['What happens', 'What goes wrong', 'What helps'],
      ['The tablet forgets its number', 'its good commands are refused', 'start with the clock, or reserve 1,000 numbers at a time'],
      ['The robot forgets the last number', 'an old message looks new', 'store it, or ask a question before the first command'],
      ['The clock starts in 1970', 'all certificates are “not yet valid”', 'get the time first, from a source with a seal'],
      ['Both are new', 'they have no common key', 'a person brings them together'],
    ],
    { y: 1.8, colW: [3.8, 4.0, 4.33], rowH: 0.7, fs: 17 },
  );
  wide(s, 'Restart the tablet, the robot and the network **in every order**, as a test, before the first day.', 5.7, 0.9, 19);

  // ---- G7
  s = D.deep(
    'E6.G7',
    'Text top',
    'ROS 2 with protection: what is in the folder',
    [''],
    `FOR READERS
State of the documents: 27 December 2026. We have read them and have not measured: Docker, which our course uses for ROS 2, was not available on the computer on which this lecture was made.
SROS 2 is the set of tools; the protection itself is a part of DDS, the message system under ROS 2 (C1). Three parts are used: authentication with certificates, access control with signed lists of rights, and encryption with a seal (AES-GCM).
An enclave is a set of keys and rights. One program or several programs can use the same one. If ten programs share an enclave, they share all rights.
The tools: ros2 security create_keystore, create_enclave, create_permission.
TWO ROLES: one authority vouches for names (identity), one signs the rights (permissions). By default the tools use ONE certificate and ONE private key for both roles: identity_ca.cert.pem and permissions_ca.cert.pem then point to the same certificate, and the private key is private/ca.key.pem in the keystore. Whoever has this key can make new names and new rights. So it does not belong on the robot. Only the folder of the own enclave does. For a product, two separate authorities are possible.`,
  );
  gain(s, 'You know the six files that a protected ROS 2 program reads.');
  table(
    s,
    [
      ['File', 'What it says', 'Question'],
      ['identity_ca.cert.pem', 'the authority that vouches for names', 'Who are you?'],
      ['cert.pem', 'the certificate of this program', 'Who are you?'],
      ['key.pem', 'its private key: stays here, is never sent', 'Who are you?'],
      ['permissions_ca.cert.pem', 'the authority that vouches for rights', 'What may you do?'],
      ['governance.p7s', 'the rules for the whole system: check, encrypt, or not', 'What may you do?'],
      ['permissions.p7s', 'the topics that this program may write and read', 'What may you do?'],
    ],
    { y: 1.75, colW: [3.6, 5.9, 2.63], rowH: 0.55, fs: 17 },
  );
  wide(s, 'By default **one key signs both**, names and rights. Keep it on another computer, not on the robot.', 5.85, 0.8, 18);
  src(s, `Sources: ${cites('ros2_docs_security', 'ros2_design_enclaves')}`);

  s = D.deep(
    'E6.G7',
    'Text top',
    'How protection is switched on in ROS 2',
    [''],
    `FOR READERS
These lines are from the official tutorial for ROS 2 Lyrical (“Setting up security”), seen on 27 December 2026. We have read them and have not run them: Docker was not available on our computer.
The first line makes a folder in your home folder and goes into it; the later line with KEYSTORE expects the keys there.\ncreate_keystore makes the folder with the authority: by default one certificate and one private key, used for names and for rights. create_enclave makes the six files of the page before for one program, here the talker, a small example that comes with ROS 2.
THREE SETTINGS: where the folder is, that protection is on, and Enforce: a program without valid files does not start. They must be set in every terminal or in the start file of the robot.
--enclave tells the program which set of keys it uses. The listener gets its own enclave in the same way.
On a robot, only the folder of the own enclave and the public files are needed. The private key of the authority stays on another computer.
The tutorial also shows how to try it: a talker and a listener with files hear each other; one without the settings does not.`,
  );
  gain(s, 'You can protect a first small program with a few lines, and check that it worked.');
  D.code(
    s,
    `# once: a folder for all keys, and one set of keys for each program
mkdir -p ~/sros2_demo && cd ~/sros2_demo
ros2 security create_keystore demo_keystore
ros2 security create_enclave demo_keystore /talker_listener/talker

# in every terminal, or in the start file of the robot
export ROS_SECURITY_KEYSTORE=~/sros2_demo/demo_keystore
export ROS_SECURITY_ENABLE=true
export ROS_SECURITY_STRATEGY=Enforce

ros2 run demo_nodes_cpp talker --ros-args --enclave /talker_listener/talker`,
    0.6, 1.75, 12.13, 3.75, 17,
  );
  wide(s, 'Then test the “no”: start a program **without** its files. It must not start.', 5.7, 0.85, 20);
  src(s, `Commands from the tutorial, read and not run by us: ${cites('ros2_docs_sros2_setup')}`);

  s = D.deep(
    'E6.G7',
    'Text top',
    'A list of rights in ROS 2',
    [''],
    `FOR READERS
This is an extract and does not work alone. subject_name must be the name in the certificate of the program: it connects the rights with the proof. In the real file there are also dates between which the rights are valid, and a domain number. It is signed with the key of the permissions authority; an unsigned or changed file is refused.
Topic names begin with “rt/” for ROS topics. The camera program may write “rt/things_seen”. It may read “rt/image”. DENY at the end means: nothing else. It is our rule “what is not in the table is not allowed”.
Some topics are needed by every ROS 2 program (parameters, time, discovery). So real files are longer. The tool create_permission makes a file from a list of rules, and a running system can be observed to get a first draft. Read the draft before you sign it: it allows everything that was used on this day.
The rights hold for topics. A program that may write the speed can write any speed. For this we need the lowest layer.`,
  );
  gain(s, 'You can read a file of rights and find what is missing.');
  D.code(
    s,
    `<grant name="camera_program">
  <subject_name>CN=/camera_program</subject_name>  <!-- who -->
  <allow_rule>
    <publish>  <topics><topic>rt/things_seen</topic></topics>  </publish>
    <subscribe><topics><topic>rt/image</topic></topics></subscribe>
  </allow_rule>
  <default>DENY</default>                     <!-- the rest: no -->
</grant>`,
    0.6, 1.8, 12.13, 2.95, 17,
  );
  D.txt(s, ['- The camera program writes one topic and reads one topic. It cannot write the speed of the wheels.', '- The rights hold for **names of topics**, not for values. “Speed 1.4” and “speed 0.4” are the same for this list.'], { x: 0.6, y: 4.85, w: 12.1, h: 1.0, fontSize: 18, paraSpaceAfter: 6 });
  wide(s, 'DENY is the rule of E6.2: **what is not in the table is not allowed**.', 5.9, 0.75, 19);
  src(s, `Extract, own example after: ${cites('ros2_docs_access')}`);

  s = D.deep(
    'E6.G7',
    'Text top',
    'What you have to decide and to test yourself',
    [''],
    `FOR READERS
THREE THINGS TOGETHER (two pages before): protection switched on, the folder with the keys, and Enforce. ENFORCE: without this setting, a program whose files are missing or wrong starts without protection and writes a warning. The documentation says that it “will still launch successfully but without security features”. So the test is part of the work: start a program without files and expect that it does not start, and that nobody hears it.
ONE MAKER OF DDS: according to the tutorial for ROS 2 Lyrical, protected communication between different DDS products is not supported.
ZENOH: ROS 2 can use another message system. Then the router needs its own enclave.
ADMINISTRATION: hundreds of files for a robot with fifty programs. Mayoral-Vilches and others (2022) describe a way of working in six steps: model, authenticate, authorise, generate, deploy, monitor, and repeat.
THE LIMIT: SROS 2 protects messages between programs. It does not check updates, passwords, USB sockets or the start of the robot.
Two of the plugins of the DDS standard, logging and data tagging, are not used by ROS 2.`,
  );
  gain(s, 'You have a list of five points for your own robot.');
  table(
    s,
    [
      ['Point', 'What the documents say', 'Your test or decision'],
      ['Is it on?', 'off by default', 'switch it on in the start file'],
      ['Are files missing?', 'the program starts without protection, unless Enforce is set', 'start one without files, it must fail'],
      ['Other DDS products', 'protected talk between them is not supported', 'one product in one robot'],
      ['How many sets of rights?', 'programs can share an enclave', 'one for each program with risk'],
      ['What is not covered?', 'updates, passwords, sockets, the start', 'E6.1, E6.2, E6.4'],
    ],
    { y: 1.8, colW: [3.0, 5.2, 3.93], rowH: 0.62, fs: 17 },
  );
  wide(s, 'Protected messages are **one layer**. The lowest layer stays.', 5.85, 0.8, 19);
  src(s, `Sources, seen on 27 December 2026: ${cites('ros2_docs_security', 'ros2_docs_sros2_setup', 'mayoral2022sros2')}`);

  // ---- G8
  s = D.deep(
    'E6.G8',
    'Text left',
    'Microseconds, measured on one computer',
    [
      '//You see which method fits into a fast loop, and which one does not.//',
      'We repeated each act many thousand times.',
      `A signature takes more time than a seal with a shared key. Compared with the ${'100,000'} µs between two commands of our cart, both are small.`,
      'A motor loop that runs every 1,000 µs on a small chip is another case. There, use the shared key, and measure.',
    ],
    `FOR READERS
Own measurement: ${J.times_on ? J.times_on.processor + ', Python ' + J.times_on.python + ', ' + J.times_on.openssl : 'see E6_numbers.py times'}. Repeat it with: python3 E6/E6_numbers.py times.
The Python rows are the middle value of 15 rounds of 20,000 calls; the seal of a command took between ${T_['python hmac, 24 bytes'][1].toFixed(2)} and ${T_['python hmac, 24 bytes'][2].toFixed(2)} µs. The other rows come from the program openssl: middle value of nine rounds of two seconds; checking a signature took between ${T_['openssl ed25519 check'][1]} and ${T_['openssl ed25519 check'][2]} µs, because other programs were running.
In Python most of the time is the call itself and not the mathematics. A library in C does the same seal in a fraction of the time. So the bars compare what a Python programmer gets with what the program openssl measures.
A computer in a robot is slower, and a microcontroller much slower. Many of them have a small extra part for AES and SHA-256. Look into the data sheet before you say “too slow”.
The values change by some percent from run to run; the order does not.`,
  );
  if (J.times_us) {
    const t = J.times_us,
      list = [['Checksum, Python', 'python crc32, 24 bytes'], ['Seal of a command, Python', 'python hmac, 24 bytes'], ['Sign, Ed25519', 'openssl ed25519 sign'], ['Check, Ed25519', 'openssl ed25519 check'], ['Encrypt 44,000 bytes, AES', 'openssl aes-256-gcm, 44,000 bytes']];
    bars(s, list.map((q) => q[0]), [['µs', list.map((q) => { const v = Array.isArray(t[q[1]]) ? t[q[1]][0] : t[q[1]]; return Math.round(v * 100) / 100; }), 's']], 5.7, 1.35, 7.03, 4.2, { title: 'Time in µs, one laptop', fmt: '0.0#', gap: 45 });
  }
  key(s, 'Do not copy these numbers. **Copy the measurement.**', 5.75, 0.8, { fs: 19 });

  s = D.deep(
    'E6.G8',
    'Text top',
    'Bytes on the radio, and what others measured',
    [''],
    `FOR READERS
OWN CALCULATION, a separate example with 20 commands per second (our exercise sends 10, and its messages are written as text and are a little longer): 24 bytes for “tablet-1;418;0.450;0.120”, 480 bytes per second. The seals are counted as plain bytes. What the radio itself adds to each message is not counted. With 32 bytes of seal: 56 · 20 = 1,120 bytes per second. For Wi-Fi this is nothing. For a slow radio link it can matter; MAVLink uses only 13 bytes for link number, time stamp and a short seal.
A picture of 44,000 bytes grows by 28 bytes with AES-GCM (12 bytes for a number that is used once, 16 bytes of seal).
KIM AND OTHERS (2018) measured ROS 2 with and without protection, on old versions (2018). Their result on a cable: the delay “almost doubled in some instances”, and up to almost half of the data rate was lost. The delay grew with the size of the messages. Newer versions and computers will give other numbers. So measure your own robot, with your own messages, with and without protection.
THE REAL COST: somebody makes keys, brings them into the devices, renews and blocks them. Plan hours for it each month.`,
  );
  gain(s, 'You can estimate the load of your radio link before you build it.');
  table(
    s,
    [
      ['20 commands per second', 'Bytes each', 'Bytes per second'],
      ['only the command', '24', '480'],
      ['with time and short seal (as MAVLink: 13 bytes)', '37', '740'],
      ['with HMAC-SHA-256 (32 bytes)', '56', '1,120'],
      ['with Ed25519 (64 bytes)', '88', '1,760'],
    ],
    { y: 1.8, colW: [7.2, 2.2, 2.73], rowH: 0.54, fs: 17, align: ['left', 'center', 'center'] },
  );
  D.txt(s, 'Others measured ROS 2 in 2018: with protection the delay on a cable **almost doubled in some instances**. It grew with the size of the messages. The versions are old, so measure on your own robot.', { x: 0.6, y: 4.75, w: 12.1, h: 0.85, fontSize: 18 });
  wide(s, 'For commands the bytes hardly matter. **For video, measure before you promise anything.**', 5.8, 0.8, 19);
  src(s, `First table: own calculation. Measurement: ${cites('kim2018ros')}`);

  // ---- G9
  // FIGURE E6_G9_key_roles.png | E6/E6_deeper_pictures.py roles
  s = D.deep(
    'E6.G9',
    'Text left',
    'Four roles instead of one key',
    [
      '//You know why one lost key does not have to be the end.//',
      'With one key for everything, the loss of this key is the loss of all robots.',
      'So the work is divided. The keys that are used every day can do little. The key that can do everything lies in a safe.',
      'The root role says which other keys are valid. If a release key is lost, it names a new one.',
      'Its three keys are with three people, and two of them must sign.',
    ],
    `FOR READERS
This division is the idea of The Update Framework (TUF). Its four roles are called root, targets, snapshot and timestamp. The words in the picture are ours: root, release, list, time.
WHAT EACH ONE IS GOOD FOR: the release key signs what is in a version. The list key says which versions of all files belong together, so nobody can mix an old part with a new one. The time key says every day “this list is still the newest”, so a robot notices that its list is too old. It cannot know the reason: the network, the server, or somebody who holds updates back. It installs nothing and tells the service.
A role can have several keys. Threshold: “two of three” means that two signatures are needed. One person cannot do it alone, and one person can be ill.
UPTANE is a version for vehicles with many small computers. It adds the number of the hardware for which an update is made, and a counter for each release.
The server that hands out the files can be a normal one. It holds only the two keys with little power.`,
  );
  await H.fig(s, A + 'E6_G9_key_roles.png', 'Four roles: the root keys say which other keys are valid, three keys offline, two of three must sign. The release key signs one version. The list key says which versions belong together. The time key says that the list is fresh');
  src(s, `Sources: ${cites('tuf_spec', 'uptane_std')}`);

  s = D.deep(
    'E6.G9',
    'Text top',
    'What a release says about itself',
    [''],
    `FOR READERS
RFC 9019 describes updates for small devices. Its central idea: next to the program there is a list, called manifest, and the list is signed. The robot reads and checks the list first. Then it decides if it wants the file at all. The file is loaded into the free place and compared with the list: size and fingerprint.
Each line answers one question. If one answer is no, nothing is installed.
FINGERPRINT: SHA-256 of the file. It connects the signed list with the large file, so the file itself does not have to be signed.
COUNTER: for the rule of E6.4. The robot compares it with its lowest allowed number.
FOR WHICH ROBOT: a correct program for another model can be dangerous. The seal would be genuine.
CONDITIONS: battery above a limit, robot parked, nobody waits for it.
The start of the robot does a part of this again: signature and counter. NIST SP 800-193 gives three verbs for the program in the chip: protect it, detect a change, recover from it.`,
  );
  gain(s, 'You can write the signed list that travels with an update.');
  table(
    s,
    [
      ['Line in the signed list', 'Example', 'The robot refuses if'],
      ['Counter of the release', '7', 'it is below the lowest allowed number'],
      ['For which robot', 'tea robot, model B', 'it is another model'],
      ['Fingerprint and size of the file', 'SHA-256: 7c1e 09ab ..., 412 MB', 'the file does not fit to it'],
      ['Conditions', 'parked, battery above 50%', 'one is not fulfilled: it waits'],
      ['Signature over all lines', 'release key', 'it is not correct, or the key is not valid any more'],
    ],
    { y: 1.8, colW: [4.0, 3.6, 4.53], rowH: 0.6, fs: 17 },
  );
  wide(s, 'First the list is checked, then the file. **Only then** is it installed.', 5.75, 0.8, 19);
  src(s, `Sources: ${cites('rfc9019', 'nist_sp800_193')}. The example is invented.`);

  // ---- G10
  // FIGURE E6_G10_way_of_a_report.png | E6/E6_deeper_pictures.py report
  s = D.deep(
    'E6.G10',
    'Text top',
    'The way of a report',
    [''],
    `FOR READERS
The guide of the CERT Coordination Center (Carnegie Mellon University) describes this way in detail. The usual name is coordinated vulnerability disclosure.
FINDERS: write to the maker, describe what you have seen and in which version. Test only on your own robot or with permission. Do not look at data of other people. Agree on a date for the publication. What is allowed differs from country to country; ask before you begin.
MAKERS: a public address, a first answer within days, no threats. RFC 9116 describes the file security.txt: a text file at a fixed place on the website with a contact and an end date.
CUSTOMERS: which versions are concerned, what to do now, since when is there an update.
The Cyber Resilience Act asks makers for a policy for this and for a contact address (Annex I, Part II), and to publish information about a repaired weak point once the update is available. In cases with good reasons this may wait until users could install it (Annex I, Part II, point 4).
A NEUTRAL PLACE helps if maker and finder do not agree or if many makers are concerned: the national CERT.`,
  );
  gain(s, 'You know what a finder, a maker and a neutral office do, and when.');
  await D.fit(s, A + 'E6_G10_way_of_a_report.png', 0.6, 1.7, 12.13, 3.3, 'Six steps: found, reported to the maker and not to the public, answered with thanks and a first date, repaired, update offered to all robots, published. Customers who must act are told at once. Finder and maker agree on a date; a neutral coordinator helps');
  D.txt(s, ['- **If you find something:** test only your own robot or with permission, and write to the maker first.', '- **If you are the maker:** put a contact on your website, for example in the file //security.txt//.'], { x: 0.6, y: 5.0, w: 12.1, h: 0.95, fontSize: 18, paraSpaceAfter: 6 });
  wide(s, 'Publish it when **the update is available**. Customers who must act earlier hear it at once.', 6.02, 0.68, 19);
  src(s, `Sources: ${cites('certcc_cvd', 'rfc9116')}`);

  s = D.deep(
    'E6.G10',
    'Text top',
    'Fifty open weak points: which one first?',
    [''],
    `FOR READERS
A parts list of the software (E4.3) can be compared with public lists of known weak points, for example OSV. For a robot with hundreds of packages the first comparison often gives a long list. Nobody can repair all of it this week.
CVSS 4.0 gives a number from 0 to 10 for how severe a weak point is in general. It does not know your robot. EPSS estimates how probable it is that a weak point is used against somebody in the next 30 days. It does not know your robot either.
The first question is therefore the second row: does our robot use this part at all, and can anything from outside reach it?
The last row is the one that generic lists do not have: could it move the robot or touch the protection of people? Then it goes to the top, also with a low number.
Example with invented weak points: A, severity 9.8, in a package for printing that is installed and never started: remove the package. B, severity 6.5, in the program that reads the commands of the tablet: repair today.
Write the decision down, also for “later”, with a name and a date.`,
  );
  gain(s, 'You can sort a long list with four questions.');
  table(
    s,
    [
      ['Question', 'Where the answer comes from', 'If yes'],
      ['Is it already used against somebody?', 'warnings of the maker or the national office', 'today'],
      ['Can it be reached from a door?', 'your own drawing of the doors (E6.1)', 'high up on the list'],
      ['Could it move the robot, or switch a protection off?', 'your own risk assessment (E3.1)', 'at the top, whatever its number says'],
      ['Is it severe in general, or likely to be used soon?', 'CVSS (0 to 10), EPSS (next 30 days)', 'before the others'],
    ],
    { y: 1.8, colW: [4.7, 4.5, 2.93], rowH: 0.74, fs: 17 },
  );
  wide(s, 'A general number does not know your robot. **Doors and people come first.**', 5.75, 0.85, 19);
  src(s, `Sources: ${cites('cvss4', 'epss_first', 'osv_dev')}`);

  // ---- G11
  // FIGURE E6_G11_chain_of_lines.png | E6/E6_deeper_pictures.py hash
  s = D.deep(
    'E6.G11',
    'Text left',
    'A record in which a change is noticed',
    [
      '//You can build a record that shows if a line was changed later.//',
      'Every line gets a fingerprint. It is calculated from the line **and from the fingerprint of the line before**.',
      'If somebody changes line 2, its fingerprint changes, and all later ones as well.',
      'The last fingerprint goes to another computer, for example every minute. Then the whole record up to this point is fixed.',
      'The chain does not prevent a change. It shows it.',
    ],
    `FOR READERS
H is SHA-256; the picture shows the first 8 of 64 signs. The numbers are real: E6/E6_numbers.py.
Why the last fingerprint must leave the robot: whoever can change the file can also calculate a new chain. But the copy of the last fingerprint on the other computer does not fit any more.
A stronger form: the robot signs the last fingerprint with its own key.
What to record: time, name, act, accepted or not, reason, version of the program. What not to record: passwords, keys, pictures without need.
SIZE: a line of 80 bytes for each of 10 commands per second is about 69 MB per day. So accepted commands are often counted, and only the refused ones are written out.
The Machinery Regulation asks for evidence of interventions in the safety software (Annex III, 1.1.9). A chain like this is one way to build it.`,
  );
  await H.fig(s, A + 'E6_G11_chain_of_lines.png', 'Above: four lines of a record with their fingerprints 25a2d32c, 28ede226, aa9248b0, e99a2145. Below: after a change of line 2, the fingerprints of lines 2, 3 and 4 are different');
  H.formula(s, E + 'chain', '', 0.6, 5.75, 4.75, 0.85, { fs: 20 });

  s = D.deep(
    'E6.G11',
    'Text left',
    'When should the robot call a person?',
    [
      '//You can choose the limit for an alarm with a calculation.//',
      'Our cart gets about 20 messages in two seconds. For each one the chance of noise is 2%. So sometimes two or three are refused without any reason to worry.',
      'With the limit 3, noise alone would reach it in about 100 of the 14,400 two-second intervals of an eight-hour day. After a week people stop coming.',
      'With the limit 10 this practically never happens, and a real problem is still reported after one second.',
    ],
    `FOR READERS
Own calculation, E6/E6_numbers.py. The formula is the binomial distribution (A0): the chance that at least k of 20 messages are damaged if each one is damaged with the probability 0.02, independent of the others. A day of eight hours has 14,400 windows of two seconds.
Results, expected intervals in 8 hours: k = 2: about 860. 3: 102. 4: 8.6. 5: 0.56. 10: practically none.\nTHE CART WORKS A LITTLE DIFFERENTLY: it looks at the last two seconds at every moment (a moving window), and it calls only once in a run. So these numbers compare limits. They do not predict the number of calls.
The delay on the right side: if every message is refused, 10 per second, k messages need k/10 s. In the exercise the wrong sender comes on top of the good commands. The call came 0.9 s after the first message of the next ward.
TRY IT (README of the exercise, “Going further”): on day 1 the call comes with the limits 3, 10 and 30 after 3.6 s, 4.3 s and never if the three checks are on, and after 3.7 s, 4.4 s and 15.4 s with numbers alone. Without any check there is never a call, because nothing is refused.
The assumption “independent” is weak: a real radio damages several messages in a row. So look at a week of real data before you fix the limit. D4.6 has the same choice for a fleet.
A second kind of alarm is slow: more refused messages today than on a normal day. It finds what stays below every fast limit.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'intervals', labels: ['2', '3', '4', '5', '10'], values: ['2', '3', '4', '5', '10'].map((k) => { const v = J.alarm[k].intervals_in_8_hours; return v > 20 ? Math.round(v) : Math.round(v * 10) / 10; }) }], {
    x: 5.7, y: 1.35, w: 7.03, h: 3.35, barDir: 'col', chartColors: [H.HX.s], barGapWidthPct: 45, ...D.chartFonts, showValue: true, dataLabelFontSize: 15, dataLabelColor: X.INK, dataLabelFormatCode: '#,##0.#', dataLabelPosition: 'outEnd',
    catAxisLabelFontSize: 15, valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 1000, showLegend: false, showCatAxisTitle: true, catAxisTitle: 'limit: refused messages within two seconds', catAxisTitleFontSize: 15, catAxisTitleColor: X.INK,
    showTitle: true, title: 'Two-second intervals that reach the limit, in 8 hours', titleFontSize: 15, titleColor: X.INK, altText: 'Expected two-second intervals that reach the limit in eight hours, for the limits 2, 3, 4, 5 and 10: 863, 102, 8.6, 0.6 and 0', objectName: 'Intervals above the limit',
  });
  H.formula(s, E + 'alarm', '', 5.7, 4.8, 7.03, 0.95, { fs: 17 });
  key(s, 'An alarm that calls too often is **switched off by people**.', 5.9, 0.75, { fs: 19 });

  // ---- G12
  // FIGURE E6_G12_dates.png | E6/E6_deeper_pictures.py dates
  s = D.deep(
    'E6.G12',
    'Text top',
    'The dates on one line',
    [''],
    `FOR READERS
STATE OF 27 DECEMBER 2026. No legal advice. All dates were read in the official texts.
TÜRKİYE, LAW NO. 7545: accepted on 12 March 2025, published on 19 March 2025 (Resmî Gazete no. 32846), in force since then.
RADIO RULES, Delegated Regulation (EU) 2022/30, for radio equipment that can use the internet: protection of the network; of personal data, if the product handles them; against fraud, if it can move money. Applied since 1 August 2025; this date comes from the change (EU) 2023/2444. They end when the Cyber Resilience Act applies in full: Delegated Regulation (EU) 2026/339 repeals them from 11 December 2027.
CYBER RESILIENCE ACT, Regulation (EU) 2024/2847, Article 71(2): the rules for the bodies that check products (Chapter IV) from 11 June 2026, the duty to report (Article 14) from 11 September 2026, the rest from 11 December 2027.
MACHINERY REGULATION (EU) 2023/1230: from 20 January 2027. The Turkish regulation for machines has the same date (E3.4).
A robot is often a machine, a radio product and a product with software at the same time. Then all of them hold together.`,
  );
  gain(s, 'You see which rule starts when, for a robot on the market of the EU or of Türkiye.');
  await D.fit(s, A + 'E6_G12_dates.png', 0.6, 1.65, 12.13, 3.7, 'A line from 2025 to 2028: 19 March 2025 law no. 7545 in Türkiye; 1 August 2025 radio rules; 11 June 2026 rules for the bodies that check products under the Cyber Resilience Act; 11 September 2026 reports under the Cyber Resilience Act; 20 January 2027 Machinery Regulation; 11 December 2027 Cyber Resilience Act in full, and the end of the radio rules');
  wide(s, 'With wheels, Wi-Fi and software, a robot is **a machine, a radio product and a digital product**.', 5.5, 0.95, 19);
  src(s, `27 December 2026, no legal advice. ${cites('eu2024-2847', 'eu2023-1230', 'eu2022-30', 'eu2023-2444', 'tr7545')}`);

  s = D.deep(
    'E6.G12',
    'Text top',
    'The Cyber Resilience Act for a robot maker',
    [''],
    `FOR READERS
STATE OF 27 DECEMBER 2026. No legal advice. Regulation (EU) 2024/2847; the articles are named so that you can read them.
SCOPE (Article 2): products with digital elements whose use includes a data connection, made available on the EU market in the course of business (Article 3), sold or free of charge. Not for the products of a few named laws: medical devices (2017/745, 2017/746), cars, buses, lorries and trailers under Regulation (EU) 2019/2144, certified aviation (2018/1139), equipment for ships (2014/90/EU), and products made only for defence or national security. So a care robot that is a medical device follows the medical rules instead. A mobile robot in a house is no vehicle in this sense. Not every vehicle is excluded: only the products to which one of these laws applies.
SUPPORT PERIOD (Article 13(8)): it must reflect the expected time of use. At least five years; if the product is expected to be used for less than five years, this shorter time. Each security update stays available for at least ten years after it was issued, or for the rest of the support period if this is longer (13(9)).
AT THE PURCHASE (13(19)): the end of support, with month and year.\nUPDATES are free of charge. For a product that is made to order for a business user, the two can agree on something else (Annex I, Part II (8)).\nDATES (71(2)): 11 June 2026 Chapter IV, 11 September 2026 Article 14, 11 December 2027 the rest. Products that were placed on the market before 11 December 2027 have the duty to report, too (69(3)); the other rules reach them only after a substantial modification (69(2)).
Annex I has two parts: properties of the product, and handling of weak points.
Article 14: reports, see E6.6. The site of ENISA has the platform, and the Commission has a page with questions and answers.`,
  );
  gain(s, 'You have a list of duties.');
  table(
    s,
    [
      ['When', 'What the maker does', 'Where'],
      ['Before the sale', 'judge the risks, also for people', 'Art. 13(2)'],
      ['In the product', 'secure settings, updates, a record, erasing of data', 'Annex I, Part I'],
      ['At the purchase', 'tell the month and year in which support ends', 'Art. 13(19)'],
      ['For years', 'support for the expected use, at least five years *', 'Art. 13(8)'],
      ['All the time', 'a parts list, a contact, updates (usually free)', 'Annex I, Part II'],
      ['Weak point in use, severe incident', 'reports within 24 and 72 hours, and a final one', 'Art. 14'],
    ],
    { y: 1.75, colW: [3.5, 6.2, 2.43], rowH: 0.56, fs: 16 },
  );
  wide(s, 'Excluded (Article 2): products under the EU laws for medical devices, cars, buses, lorries, trailers. * Less only for a shorter use.', 5.9, 0.8, 16);
  src(s, `State of 27 December 2026, no legal advice. ${cites('eu2024-2847', 'enisa_srp')}`);

  s = D.deep(
    'E6.G12',
    'Text top',
    'Machines, factories, and the way between laws and standards',
    [''],
    `FOR READERS
STATE OF 27 DECEMBER 2026. No legal advice.
MACHINERY REGULATION, Annex III: 1.1.9 “Protection against corruption”, and 1.2.1 on control systems, which must withstand, among other things, “reasonably foreseeable malicious attempts from third parties leading to a hazardous situation”. This is the sentence that brings security into the safety file of a machine.
EN 50742:2026 “Safety of machinery. Protection against corruption” was made for 1.1.9. CEN and CENELEC announced it on 11 December 2026. We have not found the citation in the Official Journal yet; only after it does the standard give a presumption that the requirement is met. We have not opened its text.
IEC 62443 is a family for industrial automation. 3-2: zones and risks. 3-3: requirements for a system, in seven groups and with security levels. 4-1: how a maker develops. 4-2: requirements for a single component. We know the public descriptions, not the full texts.
ISO 10218:2025 for industrial robots asks for a look at security, too (E3.4).
Law no. 7545, Article 7: those who work with information systems take the measures that the rules ask for and report weak points and incidents to the Presidency without delay.`,
  );
  gain(s, 'You know which document answers which question.');
  table(
    s,
    [
      ['Document', 'The question that it answers', 'State'],
      ['Machinery Regulation, Annex III, 1.1.9 and 1.2.1', 'Can somebody change the safety of the machine?', 'from 20 January 2027'],
      ['EN 50742:2026', 'How do I show that 1.1.9 is met?', 'published; citation by the EU not found yet'],
      ['IEC 62443-3-2 and 3-3', 'Which zones, and how strong is their protection?', 'in use in factories'],
      ['IEC 62443-4-1 and 4-2', 'How does a maker develop, and what can a component do?', 'in use in factories'],
      ['Law no. 7545, Article 7 (Türkiye)', 'What must a company do and report?', 'in force'],
    ],
    { y: 1.75, colW: [4.4, 4.9, 2.83], rowH: 0.66, fs: 16 },
  );
  wide(s, 'The **law** says what must be reached. A **standard** describes a way to reach it.', 5.95, 0.75, 19);
  src(s, `State of 27 December 2026, no legal advice. ${cites('eu2023-1230', 'en50742_2026', 'iec62443_3_3', 'iec62443_4_2', 'tr7545')}`);

  await D.save(path.join(__dirname, '../decks/E6_Who_May_Move_My_Robot.pptx'));
})();
