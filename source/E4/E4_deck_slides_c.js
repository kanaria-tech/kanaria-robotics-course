// Deck E4, part c: topics E4.4 "Failures and repair" and E4.5 "What could go wrong"
module.exports = async (H, J, L) => {
  const { D, X, A, G, S, md, src, opener, lines, big, box, HX } = H;
  const { bar, key, keyR, four, three, AMB } = L;
  let s;

  // ═════════════════════════════ E4.4
  D.section('E4.4 Failures and repair', 'E4.4');

  s = opener(
    'E4.4',
    'What breaks first?',
    ['The demonstration lasts ten minutes. The job lasts five years. In between, things get old, dirty and loose.'],
    'About 32 minutes',
    `TRANSITION (1 min)
We look at a hospital from above. Four couriers drive through the corridors. One stops and calls for help. A person comes, repairs it, and it goes on.
The questions of this topic: how often does it fail, how long does the repair take, and do we learn from it?
Ask: "Which machine in your home has worked longest?"`,
  );
  await D.fit(s, G + 'E4_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: floor plan with four robots, one stops and is repaired by a person');

  s = D.slide(
    'Text left',
    'Three ways to fail: too young, bad luck, too old',
    [
      'Watch many equal motors for years. In a textbook the failures form a **bathtub**:',
      '[[t|Too young:]] a bad solder joint, a loose screw. These faults show up in the first weeks. Let every robot work for some days before you deliver it.',
      '**Bad luck:** somebody spills coffee. This can happen on any day.',
      '[[a|Too old:]] rubber, bearings, batteries. Replace them in time.',
      'Real parts often have only one or two of the three.',
    ],
    `THE BATHTUB CURVE (3 min)
The curve is calculated from three parts with example numbers: early faults that die out within some weeks, a constant part of 0.4% per month, and wear that rises after three years. Month 1: 2.3% of the running motors fail. Month 20: 0.4%. Month 60: 3.0%.

THREE KINDS, THREE ANSWERS
Too young: test before delivery, and look for mistakes in production.
Bad luck: a robust design, spare parts on the shelf.
Too old: replace in time.
The wrong answer costs money and does not help. If you replace a healthy two-year-old motor "to be safe", you get a new one that may have the faults of the young.

HOW GOOD IS THE CURVE? Klutke and others (2003) doubt that it describes many real products. The NASA guide for maintenance shows six different curves from studies of aircraft and ships: parts like tyres and brake pads wear out, but most complicated devices show no clear age of wear. So use the picture to ask questions, and look at your own data.

SOFTWARE does not wear out, but every new version brings young faults. This is why we send updates to one robot first (E4.6).`,
  );
  lines(
    s,
    J.bath.t,
    [
      ['All together', J.bath.tot, 'i'],
      ['Too young', J.bath.early, 't'],
      ['Bad luck', J.bath.rnd, 'g'],
      ['Too old', J.bath.wear, 'a'],
    ],
    5.7,
    1.35,
    7.03,
    4.1,
    {
      title: 'Motors that fail in this month (of 100 running ones)',
      xt: 'Age in months',
      xu: 12,
      x0: 0,
      x1: 60,
      xf: '0',
      lo: 0,
      hi: 3.5,
      unit: 0.5,
      fmt: '0.0',
      alt: 'Line chart: failures are frequent in the first months, rare for three years, and frequent again after four years',
    },
  );
  big(s, 5.7, 5.5, 2.25, '2.3%', 'in the first month', X.T, 1.05);
  big(s, 8.09, 5.5, 2.25, '0.4%', 'in month 20', X.G, 1.05);
  big(s, 10.48, 5.5, 2.25, '3.0%', 'in month 60', X.A, 1.05);
  src(s, 'Own model with example values. Limits of the curve: ' + H.cites('klutke2003', 'nasa_rcm2008') + '.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    '77 years between failures, and no disk is that old',
    [
      'The company Backblaze stores data on hundreds of thousands of hard disks and publishes what fails.',
      'From July to September 2026 its disks worked 32.9 million days in total, and 1,170 failed. This is one failure in **77 years** of work.',
      'Does a disk live for 77 years? No. The number counts **many disks for a short time**. It says: if 1,000 such disks run for a year, about 13 fail.',
      'It is called **MTBF**, mean time between failures.',
    ],
    `A FAILURE RATE FROM REAL DATA (3 min)
Source: Backblaze Drive Stats for Q3 2026. 369,682 disks in the analysis, 32,898,129 disk days, 1,170 failures in the quarter. Annualised failure rate 1.30%.
CALCULATION: 32,898,129 days / 1,170 = 28,118 days for each failure = 77 years = about 675,000 hours.
And 1,170 / (32,898,129 / 365) = 0.0130 failures per disk and year: 13 of 1,000 disks.
THE ANIMATION shows 1,000 disks and 13 failures at random moments of a year.
WHY IS NO DISK 77 YEARS OLD? The number is an average over many models and ages, for one quarter. It does not say what happens to one disk when it gets old.
ASK: "A maker writes: MTBF one million hours, 114 years. What does he promise?" Of 1,000 disks about 9 fail in a year. Nothing about the tenth year.
We use disks because the numbers are public. For robots such open statistics are rare.`,
  );
  await H.fig(s, G + 'E4_topic4_disks.gif', 'Animation: 1,000 squares are running hard disks. In the course of one year 13 of them fail', {
    key: 'MTBF = time of **all** devices together ÷ number of failures',
    src: D.cite('backblaze2026q3') + '. Own drawing.',
  });

  s = D.slide(
    'Text left',
    'Two numbers in the data sheet: luck and age',
    [
      'The laser scanner of our courier has two numbers:',
      '**MTBF 60,000 hours.** This is about bad luck. Ten couriers with 4,000 hours each per year: 0.7 failures per year.',
      '**Service life 15,000 hours.** This is about age: the maker plans with a bearing that is worn after this time. The courier reaches it after 3.75 years.',
      'So keep **one** spare scanner on the shelf now, and plan **ten** new ones for the fourth year.',
    ],
    `MTBF AND SERVICE LIFE (3 min)
Two numbers, two questions.
MTBF: how often does something fail while it is not old yet? Useful for the number of spare parts.
SERVICE LIFE: when is it worn out? Useful for the maintenance plan.

CALCULATION: 10 couriers x 4,000 hours = 40,000 hours per year. 40,000 / 60,000 = 0.67 failures per year. 15,000 / 4,000 = 3.75 years.
THE CHART: the grey line shows luck alone, with a constant failure rate: probability to survive = e^(-t/60,000). After 4,000 hours 94%, after 15,000 hours 78%. After 60,000 hours it would be 37%.
The orange line adds wear. Its form is our own example. A service life is no sharp border: at 15,000 hours 62 of 100 scanners still run in this example, at 18,000 hours 10.
With luck alone, two or more failures in one year happen with a probability of 14%. Then one spare scanner is not enough (E4.G5).

All numbers of the scanner are example values. Read real data sheets carefully: some give the MTBF at 25 °C and with a few hours of work per day.`,
  );
  lines(
    s,
    J.surv.x,
    [
      ['Bad luck alone', J.surv.luck, 'g'],
      ['Bad luck and age', J.surv.both, 'a'],
    ],
    5.7,
    1.35,
    7.03,
    4.2,
    {
      title: 'Scanners that still work (of 100)',
      xt: 'Hours of work (thousand)',
      xu: 4,
      x0: 0,
      x1: 24,
      xf: '0',
      lo: 0,
      hi: 100,
      unit: 20,
      alt: 'Line chart: with bad luck alone 78 of 100 scanners work after 15,000 hours. With wear nearly all have failed after 20,000 hours',
    },
  );
  keyR(s, 'Ask both: **how often** does it fail, and **how long** does it live?', 5.7, 0.8, 18);
  src(s, 'Own calculation with example values.', 5.7, 6.62, 7.03);
  D.deeper(s, 'E4.G5', 'Reliability numbers');

  s = D.slide(
    'Text left',
    'A robot is a chain of parts',
    [
      'Suppose each part works without a fault in 99 of 100 weeks, **independently**: a fault of one part says nothing about the others.',
      'But the robot needs **all** its parts, like a chain needs all its links. With 10 parts it works in 90 of 100 weeks. With 50 parts only in 61.',
      'So a robot with many parts fails often, although every part is good.',
      'What helps: fewer parts, better plugs, and care for the parts that fail most.',
    ],
    `SERIES (3 min)
The question of the lecture again: every part works, and the robot does not.
CALCULATION: 0.99 x 0.99 x ... This needs independent parts. It is not enough that no fault causes another one: if one event, for example a power cut, stops all 50 parts together in 1 of 100 weeks, the robot works in 99 of 100 weeks and not in 61 (common cause, E4.5). 0.99^10 = 90.4%, 0.99^20 = 81.8%, 0.99^50 = 60.5%.
WITH BETTER PARTS (99.9% each): 10 parts 99.0%, 50 parts 95.1%.
ASK: "How many parts with 99% can a robot have, so that it works in half of the weeks?" 69.
COUNT the plugs of a robot: each one has two or more contacts. Many faults in the field sit in plugs and cables. This is why we spent so much time on them in E4.2.
A second part that takes over is called redundancy. It helps only if both parts do not fail for the same reason (E4.5, E4.G5).
In lecture A1 the same calculation appeared with steps of a job: five steps with 90% each give 59%.`,
  );
  await H.fig(s, A + 'E4_topic4_chain.png', 'Chains with 1, 10 and 50 links. If each part works in 99 of 100 weeks, the whole works in 99, 90 and 61 of 100 weeks', {});
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.eq(s, 'E4_eq_chain', 5.8, 5.5, { fs: 20, w: 6.8, h: 0.6 });
  D.txt(s, 'R: probability that the whole robot works, n: number of parts', { x: 5.95, y: 6.05, w: 6.6, h: 0.38, fontSize: 15, color: X.G, align: 'center', valign: 'middle' });
  D.deeper(s, 'E4.G5', 'Reliability numbers');

  s = D.slide(
    'Text left',
    'The repair counts as much as the fault',
    [
      'Both groups of robots are **equally good**: on average one fault in 60 hours of work. In the upper group a repair takes 8 hours: call somebody, find the fault, get the part. In the lower group it takes half an hour.',
      'The upper robots are ready 88% of the time, the lower ones **99%**. This share is called **availability**.',
      'A quick repair needs four screws, one plug, a spare part on the shelf, and a clear error message.',
    ],
    `AVAILABILITY (3 min)
Orange: the robot is broken and waits. Both pictures use the same random list of working hours between two faults. A robot in repair cannot fail. In 300 hours this gives 36 faults above and 40 below, because the lower robots work more. The list was chosen from many random ones because its average fits the formula.
THE FORMULA: time that it works, divided by this time plus the repair time. Upper: 60 / 68 = 88%. Lower: 60 / 60.5 = 99%.
To reach 99% with a repair time of 8 hours, the robot would need 792 hours between faults, 13 times better. A good plan for spare parts is easier.
REAL ROBOTS: Carlson (2004) collected 13 studies of ground robots in the field. The mean time between failures was between 6 and 20 hours, depending on what was counted as a failure. These robots are from the years around 2000. For a student robot such numbers are still a good first guess.
WHAT MAKES A REPAIR FAST? Let the class collect: parts that can be changed as a block, no glue, screws that cannot fall into the robot, labels, a lamp that shows the state, a clear message ("camera plug front left"), the same screw everywhere, a log file.
ASK: "What is the repair time of your laptop?" For many students: one week, because there is no copy of the data.`,
  );
  await D.fit(s, G + 'E4_topic4_avail.gif', 5.7, 1.35, 7.03, 4.31, 'Animation: time lines of eight robots, long repairs above and short repairs below');
  D.card(s, 5.7, 5.74, 7.03, 0.8);
  D.eq(s, 'E4_eq_avail', 5.8, 5.74, { fs: 15, w: 6.8, h: 0.8 });
  src(s, 'A: availability. Own simulation. Field robots: 6 to 20 hours between failures, ' + D.cite('carlson2004') + '.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Replace before it breaks, but not too early',
    [
      'The rubber of the wheels lasts about 1,000 hours. A planned change costs 60 euros. A breakdown at night costs **300**.',
      '**Wait until it breaks:** 327 euros for 1,000 hours of work.',
      '**Change by the calendar:** too early wastes good wheels, too late does not help. The best moment is after about 550 to 600 hours: 132 euros.',
      '**Watch the motor current:** a worn wheel needs more. In our simulation this warning misses about 2 of 100 wheels, and we pay 81 euros.',
    ],
    `MAINTENANCE (3 min)
THE CURVE is calculated with the formula for replacement by age (Barlow and Hunter 1960, E4.G6). Life of a wheel: on average 918 hours, with a spread (Weibull distribution, shape 5, scale 1,000 h). Planned change 60 euros, breakdown 300 euros. All example values.
Change at 300 h: 202 euros per 1,000 h. At 550 h: 132. At 1,000 h: 243. Never: 327. At 550 hours 5% of the wheels still break before the change. The curve is flat there: 500 h give 135, 600 h give 132, the exact minimum is at 575 h.
THE THIRD WAY: we assume that the current shows the wear at about 88% of the life, not exactly. For about 2 of 100 wheels the warning comes too late, and they cost a breakdown. Result 81 euros, with these missed warnings inside. A warning that always comes in time would give 74 euros. This is a simulation with these assumptions, and we did not measure any wheel. False alarms are not in the model and cost extra.
THE NAMES: reactive, preventive, predictive maintenance.
WHAT CAN A ROBOT WATCH? Motor current, temperature, vibration (A5), battery resistance, time for the same way.
FOR AI STUDENTS: often the model is not the difficulty. There are thousands of hours of good operation and few examples of failures. Start with one comparison: current today and last month.
ASK: "When is it right to wait until it breaks?" If the breakdown is cheap: a lamp in the corridor. Or if age plays no role.`,
  );
  lines(
    s,
    J.mnt.x.filter((v) => v >= 200),
    [['Change by the calendar', J.mnt.y, 's']],
    5.7,
    1.35,
    7.03,
    3.95,
    { title: 'Cost for 1,000 hours of work (euros)', xt: 'Change the wheels after … hours', xu: 200, x0: 200, x1: 1400, lo: 0, hi: 350, unit: 50, xf: '#,##0', alt: 'Line chart: the cost is lowest when the wheels are changed after about 550 hours' },
  );
  big(s, 5.7, 5.35, 2.25, '327 €', 'wait until it breaks', X.A, 1.15);
  big(s, 8.09, 5.35, 2.25, '132 €', 'every 550 hours', X.S, 1.15);
  big(s, 10.48, 5.35, 2.25, '81 €', 'change at the warning', X.OK, 1.15);
  src(s, 'Own calculation with example values.', 5.7, 6.62, 7.03);
  D.deeper(s, 'E4.G6', 'When to replace a part');

  s = D.slide(
    'Text left',
    'The flight recorder',
    [
      '“Yesterday it stopped in the corridor.” “Why?” “No idea, it works again.” Without a recording the search ends here.',
      'But one camera alone would fill **796 gigabytes** in a working day.',
      'So the memory works like a **ring**. It holds the last seconds, and new data overwrite the oldest. When something happens, the robot waits ten more seconds and then saves the ring.',
      'Small data are always stored: events, positions, currents, and the **versions** of everything.',
    ],
    `THE RING BUFFER (3 min)
WATCH THE RING: 40 pieces, one second each. At the orange second somebody presses the help button. The recording goes on for 10 seconds, then the ring freezes and is copied to the disk: 30 seconds before and 10 seconds after. The cause usually lies BEFORE the alarm.
THE NUMBERS: camera 640 x 480 pixels, 3 bytes, 30 pictures per second: 27.6 megabytes per second. Eight hours: 796 GB. Forty seconds: 1.1 GB. Events and numbers, 200 bytes per second: 5.8 MB in eight hours. With video compression the camera needs much less, but the idea stays.
WHEN SHALL IT SAVE? If a person helps, if the robot stops for longer than 10 seconds, if the emergency stop is pressed, if a value is strange. And a button "that was odd" for the nurse.
PRIVACY: a camera in a hospital sees patients. Decide before the first drive what is stored, how long, and who may look (E3).
Recording with ROS 2: lecture C1.
FOR AI STUDENTS: such clips show situations that the network does not know yet. They are valuable for the next training.`,
  );
  await H.fig(s, G + 'E4_topic4_ring.gif', 'Animation: a ring memory holds the last 40 seconds, freezes ten seconds after an event and copies the clip to the disk', {
    key: 'The cause usually lies **before** the alarm.',
  });

  s = D.slide(
    'Text top',
    'A line in the log that helps',
    ['A **log** is the diary of the robot. Weeks later a stranger must understand each line.'],
    `LOG LINES (2 min)
Show only the first line and ask: "What do you know now?" Nothing useful. Then the second one.
THE FIVE THINGS: when, where, what, how much, which version.
"Error 17" needs a book that explains the numbers, and the book is usually lost.
GOOD HABITS
Time with the date and the time zone, the same clock on all computers (C1).
A number with its unit.
Name the plug or the part in the words that stand on the label.
Write the state before the error as well: battery, speed.
Do not write names or pictures of people into the log (E3).
The passport line of E4.6 stands at the top of each file.`,
  );
  D.card(s, 0.6, 2.0, 12.13, 0.95, { fill: 'FDE8E2' });
  L.says(s, 'Error 17', 0.9, 2.0, 9, 0.95, X.A, 20);
  await D.icon(s, md.MdClose, 11.85, 2.2, 0.55, HX.a, 'bad line');
  D.card(s, 0.6, 3.1, 12.13, 0.95, { fill: 'E2F3E8' });
  L.says(s, ['2026-12-14 12:04:31 | corridor B | camera front: silent for 2.0 s', '| program v2.4 | battery 24.1 V'], 0.9, 3.1, 10.9, 0.95, X.INK, 16);
  await D.icon(s, md.MdCheck, 11.85, 3.3, 0.55, HX.k, 'good line');
  [
    ['When', 'date and time', X.T],
    ['Where', 'the place on the map', X.S],
    ['What', 'the part, as on its label', X.A],
    ['How much', 'number and unit', AMB],
    ['Version', 'which program', X.OK],
  ].forEach((r, i) => {
    const x = 0.6 + i * 2.456;
    D.card(s, x, 4.4, 2.3, 1.5);
    D.txt(s, r[0], { x: x + 0.1, y: 4.55, w: 2.1, h: 0.45, fontSize: 21, bold: true, color: r[2], align: 'center' });
    D.txt(s, r[1], { x: x + 0.1, y: 5.08, w: 2.1, h: 0.7, fontSize: 16.5, align: 'center' });
  });
  D.txt(s, 'With such lines the next slide becomes possible.', { x: 0.6, y: 6.12, w: 12.13, h: 0.45, fontSize: 18, align: 'center' });

  s = D.slide(
    'Text left',
    'Ten robots, four weeks: what do you see?',
    [
      'Ten couriers work in one hospital. Every time a person has to help, the robot writes one line into its log. Here are **83 lines** as dots.',
      'One dot tells you little. All of them together tell a story. In fact **three stories** are hidden here, with three different causes.',
      '**Take three minutes with your neighbour.** Look at the rows, the columns, the weekdays.',
      'For each story: what could be the cause? Which test would you do first?',
    ],
    `CLASS EXERCISE (5 min)
Do not show the next slide yet. Give the class three minutes. Then collect the stories on the board.
HINTS, only if the class is stuck:
"Look at one row that is different from all others."
"What happened on the day of the dashed line?"
"Compare robots 1 to 4 with the others on Mondays."
The data are simulated, with three causes and a few random faults mixed in. Tell the students afterwards.
In real life the number of causes is not known. A usual meeting goes like this: one person says "the software is bad", another one says "the robots are bad", and both have seen three dots.
FOR DATA SCIENTISTS: draw the data before you train a model. Sort by robot, by day, by place, by version, by hour.`,
  );
  await H.fig(s, A + 'E4_topic4_fleet0.png', 'Dot chart: days on which a person had to help, for ten robots and four weeks', {
    key: '**Where? When? Since when?** The questions of E4.2 work here too.',
    src: 'Simulated data.',
  });

  s = D.slide(
    'Text left',
    'Three patterns, three causes',
    [
      '**One row:** robot 7 needs help almost every day. Probably the fault sits **in this robot**. Test: swap parts with robot 8.',
      '**All rows, from one day on:** version 2.4 was installed. Before it 27 dots in 17 days, afterwards 56 in 11 days. Test: go back to 2.3 on one robot and compare.',
      '**Mondays, robots 1 to 4:** they work on the ground floor. Is its floor polished on Sunday evening? Test: go there and look.',
      'The black dots are bad luck. Not every dot has a story.',
    ],
    `THE SOLUTION (3 min)
A pattern is a hint and no proof. Each story is an idea that needs its test. Here we know the causes, because we have simulated the data. The colours show these causes: a dot with two colours has two of them on the same day.
ROW = THIS ROBOT. Hardware, calibration, or a setting that only this robot has. First test: swap parts, with the battery out (E4.2), and compare its files with those of robot 8 (E4.6).
COLUMN FROM ONE DAY ON = A CHANGE FOR ALL. A new version, a new map, a new Wi-Fi. First test: go back on one robot and see whether the dots disappear there. Numbers: 27 dots in the first 17 days (1.6 per day), 56 in the last 11 days (5.1 per day).
REPEATING COLUMN = SOMETHING OUTSIDE. Cleaning, visitors, sunlight at a certain hour. First test: go there on a Monday morning and look.
PEOPLE SEE PATTERNS EVERYWHERE, also in noise. Ask: "Would this pattern appear again next month?" Make the prediction first, then wait.
A USEFUL NUMBER for a fleet: how often does a person have to help in 100 trips? Write it on the wall, week by week.
ASK: "What would you repair first?" Version 2.4: it concerns all robots. Then robot 7. Then talk to the cleaning team.`,
  );
  await D.fit(s, A + 'E4_topic4_fleet1.png', 5.7, 1.35, 7.03, 4.31, 'The same dot chart with three marked patterns: robot 7, all robots after version 2.4, robots 1 to 4 on Mondays');
  box(s, 'One robot', 'swap parts', 5.7, 5.75, 2.25, 0.8, X.P, { fs: 17, fs2: 14 });
  box(s, 'One version', 'go back', 8.09, 5.75, 2.25, 0.8, X.A, { fs: 17, fs2: 14 });
  box(s, 'One place, one day', 'go there and look', 10.48, 5.75, 2.25, 0.8, X.T, { fs: 17, fs2: 14 });
  src(s, 'Simulated data.', 5.7, 6.62, 7.03);

  // ═════════════════════════════ E4.5
  D.section('E4.5 What could go wrong', 'E4.5');

  s = opener(
    'E4.5',
    'What could go wrong?',
    ['Think about the faults before they happen. On paper they cost very little.'],
    'About 35 minutes',
    `TRANSITION (1 min)
The white light runs down the left side: from the large idea to the small part. At the bottom something is built (orange). Then it runs up the right side, and at every level a green line goes back to the left: "Is this what we promised here?"
This picture has a name, the V-model. It is on the next slide.`,
  );
  await D.fit(s, G + 'E4_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a light runs down and up a glowing letter V, horizontal lines connect both sides');

  s = D.slide(
    'Title only',
    'The V: every promise gets its own test',
    null,
    `THE V-MODEL (3 min)
READ IT FROM TOP LEFT: what does the hospital need? How do we divide the robot? What must each part do? At the bottom we build and program. Then upwards: test the part, test the parts together, test the robot in the hospital.
LOOK AT THE GREEN LINES. Each promise on the left has a test on the right at the same height. The test is written at the same time as the promise, months before it is used.
ONE REQUIREMENT FROM TOP TO BOTTOM:
Hospital: the robot stands after at most 1.4 m.
Whole robot: reaction at most 0.5 s, brakes 1 m/s². Check: 1.2 x 0.5 + 0.72 = 1.32 m.
Part: the network needs at most 0.11 s per picture. The 0.5 s would allow almost 0.2 s: (0.5 - 0.033 - 0.070) / 2. We give the part a stricter limit and keep the rest as a reserve. With 0.11 s the reaction is 0.32 s.
Test of the part: 10,000 pictures, and the SLOWEST one counts, because we promised "at most". What happens if an answer is late one day, or if the network hangs? The interface sheet of the camera does not help here, because the camera still sends pictures. The network needs its own limit: a small separate program on the motor board brakes if the newest answer belongs to a picture older than 0.4 s. In normal work this age is at most 0.25 s. The way is then 1.2 x (0.4 + 0.07) + 0.72 = 1.28 m.
Test together: camera to brake, measured with a lamp and a video.
Test in the hospital: a dummy steps out of a door.
"ISN'T THIS OLD-FASHIONED?" Some people imagine one big V that takes three years. Small ones are possible: a small V every two weeks, with one new promise, one new part and three tests.
THE EXERCISE is a small V: budget.py is the left side, the drive in the simulation is the right side.
The form of the V was described by Forsberg and Mooz (1991) for space projects.`,
  );
  {
    const lv = [
      ['What the hospital needs', 'It stands after at most 1.4 m', 'Test in the hospital', 'A dummy steps out of a door'],
      ['The whole robot', 'Reaction: at most 0.5 s', 'Test of the whole robot', 'Camera to brake, measured'],
      ['The single part', 'Network: at most 0.11 s', 'Test of the part', '10,000 pictures, slowest one'],
    ];
    lv.forEach((r, i) => {
      const dx = i * 1.15,
        y = 1.4 + i * 1.27,
        w = 3.3,
        x2 = 12.73 - w - dx;
      D.card(s, 0.6 + dx, y, w, 1.05, { fill: X.T });
      D.txt(s, r[0], { x: 0.8 + dx, y: y + 0.12, w: w - 0.3, h: 0.4, fontSize: 18, bold: true, color: X.W });
      D.txt(s, r[1], { x: 0.8 + dx, y: y + 0.55, w: w - 0.3, h: 0.4, fontSize: 15, color: X.W });
      D.card(s, x2, y, w, 1.05, { fill: '1F7A45' });
      D.txt(s, r[2], { x: x2 + 0.2, y: y + 0.12, w: w - 0.3, h: 0.4, fontSize: 18, bold: true, color: X.W });
      D.txt(s, r[3], { x: x2 + 0.2, y: y + 0.55, w: w - 0.3, h: 0.4, fontSize: 15, color: X.W });
      D.line(s, 0.6 + dx + w + 0.08, y + 0.52, x2 - 0.08, y + 0.52, { both: true, arrow: true, w: 2.5, color: X.OK, dash: 'dash' });
    });
    D.txt(s, 'Is this what we promised?', { x: 4.0, y: 1.48, w: 5.33, h: 0.35, fontSize: 17, bold: true, color: '1F7A45', align: 'center' });
    box(s, 'Build and program', '', 4.87, 5.12, 3.6, 0.7, X.A, { fs: 19 });
    D.line(s, 4.0, 5.02, 4.8, 5.4, { arrow: true, w: 3, color: X.T });
    D.line(s, 8.53, 5.4, 9.3, 5.02, { arrow: true, w: 3, color: X.OK });
  }
  key(s, '**Write the test on the day when you write the promise**, long before the robot is finished.', 5.98, 0.62, 18);
  src(s, 'The form of the V: ' + D.cite('forsberg1991') + '.');

  s = D.slide(
    'Text left',
    'The later you find it, the more it costs',
    [
      'A drawing says 97 millimetres for a wheel. It should be 100.',
      '**Found on paper:** ten minutes.',
      '**Found at the first wheel:** a new wheel, one week.',
      '**Found in the hospital:** somebody travels, and ten robots stand still.',
      'NASA engineers estimated the effect for large projects: 1 at the start becomes **21 to 78** in the test phase.',
    ],
    `COST OF LATE DISCOVERY (3 min)
THE SOURCE: Stecklein and others, "Error Cost Escalation Through the Project Life Cycle", NASA Johnson Space Center, 2004. We read the whole paper.
RANGES over three ways of estimation: requirements phase 1, design 3 to 8, building 7 to 16, integration and test 21 to 78, operation 29 to more than 1,500.
THE SCALE of the chart is logarithmic: each line is ten times the line below.
How good these numbers are: next slide.
For a small program with automatic updates the factor can be much smaller. A robot is different: hardware cannot be sent over the air, and somebody has to travel.
THE WHEEL WITH 97 MM comes back in E4.6 and in the exercise. There the robot parks 87 cm beside the mark.
WHAT FOLLOWS? Read requirements and drawings together, with somebody who was not part of the design.
ASK: "What is the cheapest place to find a mistake in a neural network?" In the data, before the training. Look at 200 pictures with your own eyes.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 5.15);
    D.txt(s, 'Cost to repair a mistake in the requirements', { x: 5.95, y: 1.47, w: 6.5, h: 0.35, fontSize: 17, bold: true });
    D.txt(s, 'found at once = 1. Each line is ten times the line below', { x: 5.95, y: 1.84, w: 6.5, h: 0.3, fontSize: 14, color: X.G });
    const y0 = 5.85,
      k = 1.12,
      Y = (v) => y0 - Math.log10(v) * k;
    [
      [1, '1'],
      [10, '10'],
      [100, '100'],
      [1000, '1,000'],
    ].forEach((r) => {
      D.line(s, 6.55, Y(r[0]), 12.5, Y(r[0]), { color: 'C9D2D8', w: 1 });
      D.txt(s, r[1], { x: 5.75, y: Y(r[0]) - 0.16, w: 0.7, h: 0.32, fontSize: 14, color: X.G, align: 'right', valign: 'middle' });
    });
    [
      ['Wishes', 1, 1, '1', X.OK],
      ['Design', 3, 8, '3 to 8', X.P],
      ['Building', 7, 16, '7 to 16', X.P],
      ['Test', 21, 78, '21 to 78', X.A],
      ['In use', 29, 1500, '29 to 1,500+', X.A],
    ].forEach((r, i) => {
      const x = 6.68 + i * 1.18,
        h = Math.max(0.12, Y(r[1]) - Y(r[2]));
      s.addShape(S.roundRect, {
        x: x + 0.12,
        y: Y(r[2]) - (r[1] === r[2] ? 0.06 : 0),
        w: 0.86,
        h,
        rectRadius: 0.04,
        fill: { color: r[4] },
        line: { type: 'none' },
        objectName: r[0] + ' ' + r[3],
      });
      D.txt(s, r[3], { x: x - 0.1, y: Y(r[2]) - 0.42, w: 1.3, h: 0.32, fontSize: 14, bold: true, align: 'center' });
      D.txt(s, r[0], { x: x - 0.02, y: 5.99, w: 1.14, h: 0.35, fontSize: 14, align: 'center', color: X.INK });
    });
  }
  src(s, D.cite('stecklein2004') + '. “Wishes” = requirements phase. Own drawing.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text top',
    'How were these numbers made?',
    ['Many books show such a curve without any data. The NASA paper says openly how it estimated. Look at the three ways:'],
    `READ THE SOURCE (2 min)
WAY 1: five spacecraft projects. The authors took the money spent on changes and spread it over the phases: 1 / 8 / 16 / 21 / 29.
WAY 2: one large aircraft programme. More than 3,300 changes were sorted until 231 hardware errors were left. Part of the cost comes from the knowledge of the authors. Requirements 1, design 3 to 4, building 13 to 16, test 61 to 78, operation 157 to 186.
WAY 3: an invented satellite with 24 invented errors. The costs are estimates, "based heavily" on the experience of the author. Design 4, building 7, test 28, operation 1,615.
WHAT WE LEARN
The direction is the same in all three ways: later is more expensive.
The size of the factor is uncertain, and it comes from space and aircraft projects, not from small robots.
So say "later costs more, in our project perhaps ten times", and do not write "1 : 10 : 100" without a source.
A good habit for every curve: who measured it, on what, and how?`,
  );
  await three(
    s,
    [
      ['Five spacecraft', 'The money for changes in real projects, spread over the phases.\nIn use: **29 times**', md.MdRocketLaunch, X.S],
      ['One aircraft', '231 real errors. Part of the cost was estimated.\nIn use: **157 to 186 times**', md.MdFlight, X.T],
      ['A satellite on paper', '24 invented errors, with costs from the experience of the author.\nIn use: **1,615 times**', md.MdOutlineDescription, X.A],
    ],
    2.05,
    3.45,
  );
  key(s, 'All three agree on the **direction**. The largest number comes from the satellite that was never built.', 5.72, 0.85, 19);
  src(s, D.cite('stecklein2004') + '.');

  s = D.slide(
    'Title only',
    'FMEA: five questions for every part',
    null,
    `HOW AN FMEA WORKS (3 min)
FMEA = failure mode and effects analysis. A long name for a meeting: five people, one table, two hours. The people should come from different fields: mechanics, electronics, software, service, and a nurse. The method is described in the standard IEC 60812.
FIVE QUESTIONS for each part, from left to right.
1. HOW CAN IT FAIL? "It is broken" is not enough. Say: gets loose, stays on, is too slow, tells a wrong value.
2. WHAT HAPPENS THEN, for the robot and for people?
3. WHY? The cause.
4. HOW DO WE NOTICE IT in time?
5. WHAT DO WE DO?
The most valuable line is often the one with an empty field: "We have no idea how we would notice this."
WHEN? Before you build. And again when something changes.
FOR AI STUDENTS: do it for a network too. It sees nothing; it sees something that is not there; it is late; it is sure and wrong. The last one is hard to notice.`,
  );
  [
    ['1', 'How can it fail?', 'The plug of the camera gets loose', X.T],
    ['2', 'What happens then?', 'The robot stops in the corridor', X.A],
    ['3', 'Why?', 'It shakes at every door sill', X.G],
    ['4', 'How do we notice it?', 'No picture for 0.2 seconds', X.S],
    ['5', 'What do we do?', 'A plug with a lock', X.OK],
  ].forEach((r, i) => {
    const x = 0.6 + i * 2.456;
    D.card(s, x, 1.45, 2.3, 3.7);
    D.dot(s, x + 0.7, 1.7, 0.9, r[3], r[0], { fs: 30 });
    D.txt(s, r[1], { x: x + 0.12, y: 2.8, w: 2.06, h: 0.72, fontSize: 19, bold: true, align: 'center', valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.15, y: 3.65, w: 2.0, h: 1.3, fontSize: 18, align: 'center', color: X.INK });
  });
  key(s, 'An **FMEA** (failure mode and effects analysis) is one table and one meeting. Invite people from different fields, and do it **before** you build.', 5.45, 1.05, 19);
  src(s, D.cite('iec60812-2018') + '.');

  s = D.slide(
    'Title only',
    'Three marks: how bad, how often, how hard to notice',
    null,
    `THREE MARKS (2 min)
Each line of the table gets three marks from 1 to 10.
S = severity, how bad. O = occurrence, how often. D = detection. Attention: a high D means that it is HARD to notice in time.
The scale on this slide is our own short example. Companies use longer scales that fit their product.
THE MARKS ARE OPINIONS. Two teams will not give the same numbers. The value lies in the talk about them.
For many years the three marks were multiplied to the "risk priority number", RPN. We do this on the next slide, and after that we see what is wrong with it.
TRY IT: "The Wi-Fi of the courier is gone for ten seconds." Let the class give three marks.`,
  );
  D.table(
    s,
    [
      ['Mark', '1', '5', '10'],
      [{ t: '**S**  How bad is it?', color: X.A }, 'A small scratch', 'The trip fails, a person must help', 'Somebody is hurt'],
      [{ t: '**O**  How often?', color: '8A5A00' }, 'Almost never', 'About once a month', 'Every day'],
      [{ t: '**D**  How hard to notice in time?', color: X.T }, 'The robot notices it at once', 'Somebody notices it in the evening', 'We notice it when it is too late'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [3.7, 2.6, 3.23, 2.6], fs: 19, rowH: [0.6, 1.0, 1.0, 1.0] },
  );
  key(s, 'The marks are **opinions**. Their value is the talk: why do you say 3, and I say 8?', 5.4, 0.9, 20);
  src(s, 'Our own short scale, as an example.');

  s = D.slide(
    'Title only',
    'The failure table of the courier',
    null,
    `THE TABLE (3 min)
Six lines of a table that can have hundreds in real life. The marks are ours. Discuss them: "Would you give another number?"
LID: a warm sample looks like a cold one. The laboratory measures a wrong value, or the blood must be taken again. Severe, happens because people are in a hurry, and hard to see.
CALIBRATION: it is easy to copy the wrong file, and the robot does not complain. We will see it in E4.6 and in the exercise.
BATTERY: it is old and fails on the way.
STOP CIRCUIT: it stays closed although the button was pressed. S = 10. It happens rarely, and a self-test finds it in many cases.
NOW THE QUESTION: "Which one do you repair first?" Let the class vote. By the product: the lid, then the calibration, then the battery. The stop circuit is only number 4. Ask: "Do you feel comfortable with this order?" Next slide.`,
  );
  const c = (t, fill, color) => ({ t, fill, color, align: 'center' });
  D.table(
    s,
    [
      ['Failure', 'What happens', 'S × O × D', 'Product'],
      ['Lid of the cooling box is not closed', 'Samples get warm, new blood test', c('8 × 4 × 6'), c('**192**', X.A, X.W)],
      ['Calibration file of another robot', 'It parks 90 cm beside the mark', c('5 × 4 × 7'), c('**140**', X.P)],
      ['Battery is old', 'It stands still on the way', c('6 × 5 × 3'), c('**90**')],
      ['**Stop circuit does not open**', '**It hits a person**', c('**10** × 2 × 4'), c('**80**')],
      ['Wheel loses its rubber', 'It slips on the ramp', c('5 × 3 × 5'), c('**75**')],
      ['Plug of the camera gets loose', 'It stops in the corridor', c('4 × 6 × 3'), c('**72**')],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.5, 4.23, 2.0, 1.4], fs: 18, rowH: [0.5, 0.63, 0.63, 0.63, 0.63, 0.63, 0.63] },
  );
  key(s, 'The table is sorted by the product of the three marks. **Would you repair the stop circuit fourth?**', 5.85, 0.75);
  src(s, 'Marks and failures: our own example.');

  s = D.slide(
    'Text left',
    'A product can hide the worst case',
    [
      'Two failures, the same product **80**. The first one can kill somebody. The second one is a scratch.',
      'Marks only say “more” or “less”. A 10 is not twice as bad as a 5. So the product has no clear meaning.',
      'Since 2019 the handbook of the car industry uses an **action priority**: severity first, then how often, then how hard to notice.',
      'Many tables still show the product, called RPN. There, read the column S **first**.',
    ],
    `THE WEAKNESS OF THE PRODUCT (3 min)
THE PICTURE: all products of three marks from 1 to 10. There are 1,000 combinations, but only 120 different results. Between 900 and 1,000 there is nothing. A step of one mark changes the product by 1 at one place (1x1x1 to 2x1x1) and by 100 at another (10x10x9 to 10x10x10). 21 different sets of marks give 80.
THE REASON: marks are an order (more, less), not a measurement. In statistics this is called an ordinal scale. You may sort such numbers, but products and averages have no clear meaning (Bowles 2003).
THE NEW WAY: the FMEA handbook of the American and German car industry (AIAG and VDA, 2019) replaced the RPN by an action priority with the levels high, medium and low. We do not copy its table here. More in E4.G7.
ASK: "Where else do people average numbers that are only marks?" Stars in reviews, university rankings.
FOR MACHINE LEARNING: one number for a model hides the rare terrible case in the same way.`,
  );
  D.img(s, A + 'E4_topic5_rpn.png', 5.7, 1.35, 7.03, 1.701, 'Number line with the 120 possible products, dense near zero and with large gaps near 1,000');
  D.table(
    s,
    [
      ['', 'Stop circuit fails', 'Scratch in the cover'],
      ['**S**  how bad', c('**10**', X.A, X.W), c('2')],
      ['**O**  how often', c('2'), c('8')],
      ['**D**  how hard to notice', c('4'), c('5')],
      ['**Product**', c('**80**'), c('**80**')],
    ],
    { x: 5.7, y: 3.25, w: 7.03, colW: [2.63, 2.2, 2.2], fs: 17, rowH: [0.48, 0.48, 0.48, 0.48, 0.48] },
  );
  keyR(s, '**First: can somebody be hurt? Then the rest.**', 5.8, 0.72, 18);
  src(s, H.cites('bowles2003', 'fmea2019') + '.', 5.7, 6.62, 7.03);
  D.deeper(s, 'E4.G7', 'FMEA with care');

  s = D.slide(
    'Title only',
    'Severity first, and a measure for each line',
    null,
    `FROM THE TABLE TO THE WORK (2 min)
The table of two slides ago, now sorted by severity. The stop circuit is first.
STOP CIRCUIT: two independent channels that check each other, and a test at each start. How this is proved is in lecture E3. Do not design it alone.
LID: a switch, and the robot does not start with an open box. A sensor changes D from 6 to 1.
BATTERY: compare the voltage under load every week (A5).
CALIBRATION: the program compares the number in the file with the number of the robot (E4.6).
WHAT CAN A MEASURE CHANGE? Often O or D. It changes S only if the design changes: a slower or lighter robot hurts less.
AFTER THE MEASURE give the marks again, and count how often the failure still comes. If the marks stay the same, there are two possible reasons: the measure does not work, or the marks are too coarse to show the change. From once a month to once in two months is a real success, and O can still be 5.
Each measure needs a name and a date, otherwise it stays in the table.`,
  );
  D.table(
    s,
    [
      ['S', 'Failure', 'Measure', 'What it changes'],
      [c('**10**', X.A, X.W), 'Stop circuit does not open', 'Two channels and a test at each start (E3)', 'less often, noticed at once'],
      [c('**8**', X.P), 'Lid is not closed', 'A switch: it does not start with an open lid', 'noticed at once'],
      [c('**6**'), 'Battery is old', 'Test under load, every week', 'noticed in time'],
      [c('**5**'), 'Calibration of another robot', 'The program checks the robot number', 'noticed at once'],
      [c('**5**'), 'Wheel loses its rubber', 'Watch the motor current', 'noticed in time'],
      [c('**4**'), 'Plug gets loose', 'Plug with a lock', 'less often'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.8, 3.5, 4.83, 3.0], fs: 17.5, rowH: [0.5, 0.75, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Each measure gets a **name** and a **date**. Then give the marks again.', 5.8, 0.75, 19);

  s = D.slide(
    'Text left',
    'The fault tree: start with the accident',
    [
      'The FMEA starts with a part and asks: what happens? A **fault tree** starts with the bad end and asks: how could we get there?',
      'The samples arrive warm. The lid was open, **or** the robot stood for more than an hour **and** the ice pack was too warm.',
      '**OR** is a danger: one fault is enough. **AND** protects: two things must go wrong on the same trip.',
      'In our example the **lid** alone causes four of five warm deliveries.',
    ],
    `THE FAULT TREE (3 min)
THE ANIMATION simulates about 4,000 trips. From time to time a box becomes orange, and you can see how far the fault climbs. An orange ice pack alone stops at the AND. In this run 94 trips were warm, about 24 of 1,000. The calculation says 25. Such small differences are normal.
CALCULATION
Lid open: 2 in 100. Stands and ice pack warm: 0.05 x 0.10 = 0.005, 5 in 1,000. Together 1 - 0.98 x 0.995 = 0.0249: 25 of 1,000 trips. The lid alone: 20 of these 25, 80%.
WHERE DO YOU WORK FIRST? Half as many open lids: 25 becomes 15. Half as many warm ice packs: 25 becomes 22.
WHEN MAY YOU MULTIPLY? Only if the two faults are independent. Next slide.
DESIGN RULE: turn an OR into an AND. A thermometer in the box that calls for help: now the lid must be open AND the alarm must fail.
FOR COMPUTER SCIENTISTS: a logic circuit with probabilities. The standard is IEC 61025.
The probabilities are example values.`,
  );
  await D.fit(s, G + 'E4_topic5_tree.gif', 5.7, 1.35, 7.03, 4.53, 'Animation: fault tree with an OR and an AND gate, about 25 of 1,000 simulated trips deliver warm samples');
  D.card(s, 5.7, 5.95, 7.03, 0.62);
  D.eq(s, 'E4_eq_tree', 5.8, 5.95, { fs: 15, w: 6.8, h: 0.62 });
  src(s, 'P: probability of warm samples. ' + D.cite('iec61025-2006') + '. Example values.', 5.7, 6.65, 7.03);
  D.deeper(s, 'E4.G8', 'Fault trees with numbers');

  s = D.slide(
    'Text left',
    'AND protects best if the causes are separate',
    [
      'We multiplied 5 of 100 and 10 of 100. This is allowed only if the two faults have nothing to do with each other.',
      'Now imagine a **power cut**. The door does not open, so the robot waits for hours. The refrigerator for the ice packs has no power either. Both faults come together.',
      'This is a **common cause**. One power cut in 100 trips makes the AND branch three times as dangerous.',
      'Ariane 5 had two navigation units with the same program. Both stopped.',
    ],
    `COMMON CAUSE (3 min)
CALCULATION: AND branch without a power cut: 0.05 x 0.10 = 0.005. With a power cut on 1 of 100 trips, which causes both: 1 - 0.99 x 0.995 = 0.015. Three times as many. The AND still helps against separate faults: if one of the two alone were enough, 6 or 11 of 100 trips would be warm. But no AND inside this branch protects against the shared cause itself. The numbers are example values.
WHERE TO LOOK for common causes: same power supply, same program, same maker and batch, same place (water, heat, impact), same person who does the maintenance on the same day.
ARIANE 501: the backup computer had the same program and got the same data. It stopped 0.05 seconds before the active one (E4.2).
ASK: "Two cameras on one USB plug. Is this a real second eye?" Against a broken lens yes, against a loose plug no.
WHAT HELPS: different principles (camera and laser), separate supplies, separate places. In safety engineering this is called diversity (E3).
Numbers for pairs with a common cause: E4.G5.`,
  );
  await H.fig(s, A + 'E4_topic5_common.png', 'Two fault trees. With separate causes 5 of 1,000 trips are warm. A power cut causes both faults at once: 15 of 1,000 trips', {
    key: 'Ask of every spare part: **what stops both at once?**',
    src: 'Example values.',
  });

  s = D.slide(
    'Text top',
    'Your turn: the alarm clock before the exam',
    ['Tomorrow at nine you have an exam, and your phone shall wake you at seven. **Find six ways in which this system can fail.** Groups of three, five minutes.'],
    `CLASS EXERCISE (5 min)
Everybody knows this system, so all can take part. Draw the empty table on the board and let the groups fill it.
If a group is quick: "And now the same for your own robot project."
The next slide has possible answers.`,
  );
  four(
    s,
    [
      ['1', 'How can it fail?', 'Say exactly what happens. “It is broken” is not enough.', X.T],
      ['2', 'Give S, O and D', 'Marks from 1 to 10. Not longer than a minute for each line.', X.P],
      ['3', 'Draw the tree', 'The top is: “I miss the exam.” OR or AND?', X.A],
      ['4', 'Find one measure', 'Which one still works in a power cut?', X.OK],
    ],
    2.5,
    1.55,
    1.72,
  );
  D.txt(s, 'A second phone on the same charger: is this a second alarm clock?', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 19, align: 'center' });

  s = D.slide(
    'Title only',
    'Possible answers: one big OR',
    null,
    `POSSIBLE ANSWERS (2 min). The marks are ours.
You press "stop" and sleep on: 9, 6, 9.
Sound is off, or the headphones are connected: 9, 4, 8.
Battery empty at night: 9, 3, 8.
Alarm set to 7 in the evening, or only for weekdays: 9, 2, 7.
Update and restart in the night, the phone waits for the PIN: 9, 1, 9.
You wake up, but the bus does not come: 8, 3, 3.
NOTICE: S is almost the same everywhere, because the bad end is always the same. And each line alone is enough to miss the exam. This is why it is a fault tree with one big OR.
MEASURES
Second phone: turns the OR into an AND, but only against some faults. A power cut alone does not stop two charged phones, they run on their batteries. But if both hang on ONE charger and it is broken, both can be empty in the morning: common cause. Two alarm clocks without batteries on the mains both stop in a power cut.
A friend who knocks at the door: independent of your phone, your electricity and your finger. A friend who calls does not help if the sound is off.
Phone at the other end of the room: works against "stop and sleep on".
Going to bed early: reduces O.
ASK: "When will you do this for your own robot project?"`,
  );
  D.table(
    s,
    [
      ['How it fails', 'S, O, D', 'What helps'],
      ['I press “stop” and sleep on', c('9, 6, 9'), 'Put the phone at the other end of the room'],
      ['The sound is off', c('9, 4, 8'), 'A test alarm in the evening'],
      ['The battery is empty', c('9, 3, 8'), 'Charge it. A clock with its own battery'],
      ['Set for the evening, or for weekdays only', c('9, 2, 7'), 'Read the time aloud to somebody'],
      ['An update restarts the phone', c('9, 1, 9'), 'No updates in the night before'],
      ['The bus does not come', c('8, 3, 3'), 'One bus earlier'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.0, 1.6, 5.53], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'A friend who **knocks at your door** helps against five of the six. She shares no cause with your phone.', 5.7, 0.85, 19);
};
