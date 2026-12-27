// first part of deck E1_1: opening, E1.1, E1.2
// Running example: ten small round robots on a field (0.6 m/s, radio with a range of 2.5 m, five messages per second, three guides)
module.exports = async (H, J, E) => {
  const { D, X, A, G, tb, src, opener, big, rows, fig, cites, lines, bar, key, net, HX } = H;
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    'Many robots without a boss',
    ['Introduction to Robotics, lecture E1, part 1', 'Teams, swarms, shared maps, and robots that learn together', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture: 320 drones write a butterfly into the sky above an old stone bridge. Two of them are close to us.

Ask: "Who tells each drone where to fly?" Collect the answers. Usually there are two camps: "a computer on the ground" and "they talk to each other". The answer comes in five minutes.

WHERE WE ARE
In the lectures A to D there was one robot. It had sensors, a map, a plan, and its own mistakes. From today there are many. The things between the robots are new: messages, agreement, and what happens when one of them is silent.

HOW E1 IS DIVIDED
Part 1, this deck: with or without a boss (E1.1), swarms (E1.2), one map for many (E1.5), learning together (E1.7).
Part 2: who does which job (E1.3), how fifty robots pass each other in one hall (E1.4), and the standards for fleets (E1.6).

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (E1.G1 to E1.G10) are for readers who want formulas, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

E1.5 and E1.7 can be hidden without damage to the rest.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 255 minutes. Opening 15, E1.1 56, E1.2 66, E1.5 45, E1.7 39, exercise 19, take-home sentences and quiz 14 minutes. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the opening, E1.1 and E1.2 (about 137 minutes; this is everything that the exercise needs), then E1.5, E1.7, exercise and quiz (about 117 minutes).

SHORT VERSION (about 95 minutes): the opening; from E1.1 the three ways, the broken robots, the silent boss, the table of costs and the two bosses; from E1.2 the three rules, one rule less, the guides, the ten thermometers and the broken one; from E1.5 the two zeros, the echo and the common mistake; from E1.7 the corridor and the partners that never met; the exercise.

WHAT THEY NEED: adding, averages and percentages. Everything else is explained here.

THE RED THREAD: every robot sees a small part of the world. How much does each one have to know, and from whom?

For computer engineers: this is a lecture about distributed systems with wheels. Lost messages, elections, agreement, double counting: they know it from databases and networks.`,
  );
  H.roadmap(s, [
    ['E1.1', 'Does a team need a boss?', 'What both ways cost in time, messages and failures', '56 min', X.T],
    ['E1.2', 'How do a hundred robots agree?', 'Flocks, averages and formations from simple rules', '66 min', X.S],
    ['E1.5', 'How do four maps become one?', 'A common zero, and measurements that are counted twice', '45 min', X.A],
    ['E1.7', 'What if all of them learn at the same time?', 'Partners that fit together, and strangers', '39 min', X.G],
  ]);
  D.txt(s, '**This week in simulation:** ten small robots cross a field together, and their radio is bad.', { x: 0.6, y: 5.8, w: 12.1, h: 0.5, fontSize: 18 });

  //   animation E1_part1_slide04_opening_two.gif made by E1/E1_part1_animations_2d.py, part "two"
  s = D.slide(
    'Text left',
    'The same evening sky, two different ideas',
    [
      'Left: a **drone show**. The way of every light was planned before the start. If one light fails, its place stays empty.',
      'Right: a **flock**. No path is planned. Each bird looks at a few neighbours and reacts.',
      'The record in December 2026: **33,615 drones** in the air at the same time, in China. From **one** computer it is 22,580. Such a show is like a film.',
      'Today is mostly about the right side.',
    ],
    `FILM OR FLOCK (4 min)
Now the answer to the question from the title slide. In drone shows the motions are typically choreographed and programmed before. The operator gives only commands such as "take off" and "land" (report from ETH Zurich and Verity Studios, 2017). During the flight each drone compares its position with its own path.

THE ANIMATION: left, 100 lights move along given paths. One light has failed. Watch its place, the grey ring: the hole stays. Right: 110 birds. Their paths were calculated before with three simple rules, and the picture only plays them again. But no path was given to a bird: each one follows from its neighbours.

QUESTIONS
"Which one would you take for an advertisement?" The left one. You want exactly this picture at exactly this second.
"Which one for a search in a forest?" The right one. The trees are not known in advance.

FACTS, as of December 2026. Records get old, so look them up before the lecture.
Guinness World Records lists 33,615 multirotors airborne at the same time: three companies, Dujiangyan, Sichuan, China, 20 May 2026. The page says that this swarm had "distributed control". It does not explain what this means.
From a single computer, outdoors, it lists 22,580: Guangdong EHang Egret Media Technology, Hefei, China, 3 February 2026.

SAFETY: nobody stands under flying drones, also not the people who prepare the show. A drone that loses its power or its computer falls. A calculated distance between the drones protects the drones from each other, and no person.

LINK TO AI: a film is like a look-up table, a flock is like a policy that reacts (D2).`,
  );
  await fig(s, G + 'E1_part1_slide04_opening_two.gif', 'Animation: left, a hundred lights change from a circle to a star on fixed paths, one light is missing. Right, a flock of 110 birds turns inside its box', {
    key: 'A film shows what somebody has planned. A flock **reacts** to what happens now.',
    src: `Records: ${cites('guinness2026b')}. Shows: ${cites('waibel2017')}. Both pictures: own simulation`,
  });

  //   picture E1_part1_opening_team.png made by E1/E1_part1_pictures.py, part "team"
  s = D.slide(
    'Text left',
    'The team of today',
    [
      'Ten small round robots stand on a field. The same ten return in the whole lecture, and in the exercise.',
      'They drive up to **0.6 metres per second**. Each one sends **five messages per second**: my place, my speed.',
      'The radio reaches **2.5 metres**. Robots inside this circle are called **neighbours**.',
      'Three of the ten are **guides**. They know that the goal is in the east. The other seven know only their neighbours.',
    ],
    `OUR TEAM (2 min)
Introduce the ten robots with their numbers. Later slides use the same speed, the same radio range and the same five messages per second, unless they say something else.

The violet circle belongs to one robot. The thin violet lines are its connections.

Ask: "How far does a robot drive between two of its messages?" 0.6 m/s divided by 5 = 12 cm. So a message that is one second old describes a place 60 cm away from the true one. This will decide the exercise.

The robots are 34 cm wide. The three bales of straw are in the way on purpose.`,
  );
  await fig(s, A + 'E1_part1_opening_team.png', 'Field seen from above: ten robots on the left, three of them guides; a circle of 2.5 metres shows the radio range of one robot; three bales of straw and the goal line on the right', {
    key: 'Nothing on the field sees everything. What can the ten do together?',
  });

  s = D.slide(
    'Title only',
    'Why ten small robots, and not one big one?',
    null,
    `WHY MANY? (4 min)
Let the class find the left column first: "You can buy one big robot or ten small ones for the same money. When do you take the ten?"

LEFT
Faster: our own simulation in 40 random offices (E1.5). Four robots know the office 2.9 times faster than one.
In several places at once: one robot cannot hold both ends of a long table.
One may fail: if the only robot is broken, the work stands still. If one of ten is broken, nine continue.

RIGHT
They have to talk. Messages take time, get lost, and can be wrong.
Twice as many robots are not twice as fast. In the same offices twelve robots are only 3.8 times faster than one.
Somebody has to look after them: ten batteries, twenty wheels, ten copies of the software that must fit together.

Compare with people: a group project of four students is not four times faster.

RULE OF THUMB: use many robots when the work can be cut into pieces that hardly touch each other.`,
  );
  {
    const LL = [
        ['They are faster', '4 robots explore an office **2.9 times** faster than one', tb.TbBolt],
        ['They are in several places', 'Both ends of a long table, or four fields', tb.TbMapPins],
        ['One may fail', 'One of ten is broken: nine go on', tb.TbHeartHandshake],
      ],
      R = [
        ['They have to talk', 'Messages are late, get lost, and can be wrong', tb.TbWifi],
        ['More is not always faster', '12 robots explore the office only **3.8 times** faster', tb.TbTrafficCone],
        ['They need care', 'Ten batteries, ten copies of the software', tb.TbTool],
      ];
    D.txt(s, 'What you win', { x: 0.6, y: 1.25, w: 5.9, h: 0.45, fontSize: 21, bold: true, color: X.OK });
    D.txt(s, 'What you pay', { x: 6.83, y: 1.25, w: 5.9, h: 0.45, fontSize: 21, bold: true, color: X.A });
    for (const [k, a] of [[0, LL], [1, R]])
      for (let i = 0; i < 3; i++) {
        const x = 0.6 + k * 6.23,
          y = 1.85 + i * 1.55;
        D.card(s, x, y, 5.9, 1.4);
        D.dot(s, x + 0.2, y + 0.28, 0.84, k ? X.A : X.OK, '');
        await D.icon(s, a[i][2], x + 0.36, y + 0.44, 0.52, 'FFFFFF', 'Symbol');
        D.txt(s, a[i][0], { x: x + 1.25, y: y + 0.12, w: 4.5, h: 0.42, fontSize: 19, bold: true });
        D.txt(s, a[i][1], { x: x + 1.25, y: y + 0.55, w: 4.5, h: 0.75, fontSize: 17 });
      }
    src(s, 'Offices: own simulation, average of 40 random offices, see E1.5', 0.6, 6.66);
  }

  D.courseMap(
    'E1',
    `COURSE MAP (1 min)
Module E is about robots among people and systems. E1 is the first step: robots among robots.

What we use from before: messages that are late or lost (C1), maps and common places (C4), measurements with errors (C3), rewards and policies (D2). Each of them gets one plain sentence here, so this lecture can be read alone.

What comes next: people (E2), safety (E3), and the design of a whole system (E4).`,
  );

  // ════════════════ E1.1
  D.section('E1.1 With or without a boss', 'E1.1');

  //   animation E1_part1_slide05_topic1_opener.gif made by E1/E1_part1_opener_animations.py, part "o1"
  s = opener(
    'E1.1',
    'Does a team need a boss?',
    ['A boss sees the whole team and decides well, as long as the boss can be heard.'],
    'About 56 minutes',
    `OPENER (1 min)
Twelve robots around a centre. First every message goes through the middle. Then the middle becomes dark, and all stop. After a moment they begin to talk to their neighbours, and the work goes on.

Ask: "What is missing in the second picture?" There is no place any more where somebody sees the whole team. The team works, but its owner cannot easily ask how it is doing.`,
  );
  await D.fit(s, G + 'E1_part1_slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: twelve robots exchange lights with a centre; the centre goes dark; after a pause the robots exchange lights with their neighbours');

  s = D.slide(
    'Title only',
    'Three ways to organise a team',
    null,
    `THREE WAYS (4 min)
CENTRALISED: all robots report to one computer, and it sends orders to all. It is the easiest one to program and to test, and it can find the best plan, because it has all the data.

DECENTRALISED: there is no centre. Each robot talks to the robots nearby. If one robot fails, the others can go on. This is true only if they can still reach each other without it, and if they can do its work. A single robot that connects two halves of the net, or the only one with a gripper, is again a place where one failure stops much. And no robot has all the data, so the plan is usually good and not the best. It is also harder to test, because the behaviour of the group is written nowhere.

MIXED: groups with a local leader, and the leaders talk to each other. Another mixture: the plan of the day comes from the centre, the reaction in the next second comes from the robot.

A HELPFUL QUESTION: who has to be alive and reachable, so that this decision can be made? You can answer it differently for each decision. A warehouse robot can get its jobs from the centre and still stop for a person by itself.

SAFETY: this stop for people is a separate part of each robot, with its own sensors and brakes (E3). It works without the centre, without the radio and without the program that plans the ways. No traffic rule and no message replaces it.

COMPUTER SCIENCE: client and server, peer to peer, and a cluster with several coordinators.`,
  );
  {
    const card = (x0, t, sub, col, P, links, ex) => {
      D.card(s, x0, 1.35, 3.9, 5.2);
      D.txt(s, t, { x: x0 + 0.22, y: 1.45, w: 3.5, h: 0.45, fontSize: 21, bold: true, color: col });
      net(s, x0, 2.0, P.map((p) => (p[2] ? [p[0], p[1], 0.46, col] : [p[0], p[1], 0.3, X.DK])), links, { line: col });
      D.txt(s, sub, { x: x0 + 0.22, y: 4.55, w: 3.5, h: 1.15, fontSize: 17 });
      D.txt(s, ex, { x: x0 + 0.22, y: 5.8, w: 3.5, h: 0.65, fontSize: 15, color: X.G });
    };
    const cx = 1.95,
      cy = 1.22,
      ri = Array.from({ length: 10 }, (_, i) => [cx + 1.42 * Math.cos((2 * Math.PI * i) / 10 + 0.2), cy + 1.0 * Math.sin((2 * Math.PI * i) / 10 + 0.2)]);
    card(0.6, 'Centralised', 'One computer has all the data and gives the orders. If it fails, **all stop**.', X.T, [[cx, cy, 1], ...ri], ri.map((_, i) => [0, i + 1]), 'Example: shelves in a warehouse with a good network');
    card(
      4.715,
      'Decentralised',
      'Every robot talks to its neighbours. No robot has **all** the data.',
      X.S,
      [[0.55, 0.5], [1.25, 0.3], [2.1, 0.45], [3.0, 0.25], [3.45, 1.0], [2.75, 1.25], [1.75, 1.3], [0.8, 1.35], [1.3, 2.1], [2.5, 2.1]],
      [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [2, 5], [5, 6], [2, 6], [6, 7], [0, 7], [1, 7], [7, 8], [6, 8], [8, 9], [6, 9], [5, 9]],
      'Example: robots in a mine without a network',
    );
    card(
      8.83,
      'Mixed',
      'Small groups with a leader. The leaders talk to **each other**.',
      X.A,
      [[1.0, 0.75, 1], [2.95, 0.75, 1], [1.95, 1.68, 1], [0.4, 0.3], [0.35, 1.15], [3.5, 0.3], [3.55, 1.1], [2.9, 0.12], [1.15, 2.08], [2.75, 2.08]],
      [[0, 1], [1, 2], [0, 2], [0, 3], [0, 4], [1, 5], [1, 6], [1, 7], [2, 8], [2, 9]],
      'Example: plan of the day from the centre, the stop for people in each robot',
    );
  }

  s = D.slide(
    'Text left',
    'In a big team somebody is always broken',
    [
      'Suppose a robot works on **98 of 100** days. For one robot this is good.',
      'With 20 robots, all of them work on only **67%** of the days. With 100 robots it is **13%**.',
      'A plan that needs **every** robot fails often. A plan that needs any 18 of 20 robots works on **99.3%** of the days.',
      'So we ask of every design: whose failure stops the others?',
    ],
    `SOMEBODY IS ALWAYS BROKEN (4 min)
0.98 to the power of 20 = 0.668. To the power of 100 = 0.133. The 98% is an example. We assume that the failures have nothing to do with each other: one storm that hits all robots is a different case.

Ask before you show the curve: "How many of 20 robots do you expect to be broken today?" 20 x 0.02 = 0.4. On average less than half a robot. And still, on every third day at least one is missing.

ANY 18 OF 20: probability of at most two failures = 0.668 + 0.272 + 0.053 = 0.993. The robots are the same. Only the software between them is different.

DEMONSTRATION: let everybody in the room roll a die on the phone. Whoever has a six is broken today. In a class of 30 it is about five people. Now ask the class to do something that needs everybody, for example to pass a pen along the rows.`,
  );
  {
    const n = [1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100];
    lines(s, n, [['All robots work', n.map((v) => +(100 * 0.98 ** v).toFixed(1)), 'a']], 5.7, 1.35, 7.03, 3.75, {
      title: 'On how many days do ALL robots work? (each one: 98%)', xt: 'Number of robots in the team', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 100, unit: 25, fmt: '0"%"', ls: 4,
    });
  }
  big(s, 5.7, 5.25, 2.2, '67%', 'of the days: all 20 robots work', X.A, 1.35);
  big(s, 8.115, 5.25, 2.2, '13%', 'of the days: all 100 robots work', X.A, 1.35);
  big(s, 10.53, 5.25, 2.2, '99.3%', 'of the days: at least 18 of 20', X.OK, 1.35);

  //   animation E1_part1_topic1_boss.gif made by E1/E1_part1_animations_2d.py, part "boss"
  s = D.slide(
    'Text left',
    'What happens when the boss falls silent?',
    [
      'Ten robots mow a field of 30 strips. Left: one computer has the list of free strips. Right: every robot has its own list and tells its neighbours.',
      'After 12 s one robot breaks in both teams. On the right others finish its strip later.',
      'After 30 s the **computer** on the left fails. Nine healthy robots finish their strips and then wait. **62%** is mown.',
      'On the right a second robot fails. The other eight finish the field after 69 s.',
    ],
    `THE CENTRAL ANIMATION OF E1.1 (5 min)
A simulation with every message: 30 strips of 0.5 x 9 m, ten robots with 0.6 m/s (15 s for a strip), five radio rounds per second. The rule for the next strip is the same on both sides: take the nearest free one. The difference is where the list of free strips lives: in one computer, or as a copy in every robot. On the right the radio reaches 2.5 m, and news travels from robot to robot.

A robot that has not been heard of for 3 seconds counts as broken. Then its strip is free again. Look at the strip of robot 4, the first one that breaks: 7 of its 9 metres are mown. On the right another robot comes back for the rest. On the left the computer fails before anybody has been sent there, so the rest stays.

SAFETY, say it clearly: SILENT DOES NOT MEAN STOPPED. Perhaps only the radio of the robot is broken, and its blades still turn. And a team without a boss goes on by itself: while you walk to the broken robot, eight others are still mowing. So before a person walks onto the field, ALL robots are stopped so that none can start again by itself. Then, before anybody touches a robot: robot down on a support, power disconnected, checked. A stop message by radio is not enough, because it can be lost. Every machine needs its own protection against people in its way (E3).

Let it run twice. First watch the robots, then the percentage at the bottom.

"Why do the robots on the left stop?" They have wheels, batteries and blades. They have no order.
"How could we repair the left side without changing the whole idea?" Give each robot its work for the next ten minutes in advance. Or a second computer that takes over, but then: who decides that the first one is dead? Or let the robots choose a new boss.
"What must be true on the right side so that no strip is mown twice?" All copies of the list must say the same. This is the difficult part of the right side, and the subject of E1.2.`,
  );
  await fig(s, G + 'E1_part1_topic1_boss.gif', 'Animation: two teams of ten robots mow a field. After the computer of the boss fails, the left team stops at 62 percent; the right team loses two robots and finishes', {
    key: '**The same robots, the same rule.** Left: one list in one place. Right: ten copies of the list.',
    src: 'Own simulation of all messages, one run. The next slide has the averages',
  });

  s = D.slide(
    'Title only',
    'What both ways cost',
    null,
    `WHAT BOTH WAYS COST (5 min)
Every number is the average of 300 runs of the same simulation, with other start places, other lost messages and other moments of failure. Nine of ten runs with a working radio lie between 50 and 68 s (boss) and between 52 and 68 s (neighbours).

READ THE TABLE ROW BY ROW and let the class guess the next number.

WHY IS THE BOSS FASTER AT FIRST? One list, no strip that two robots want. The least possible time is 45 s: three strips for each robot, without a way between them. If the boss divides the field before the start, three strips next to each other for everybody, it needs 48 s. Neighbours that react without a plan cannot do that.

WHY DOES THE BOSS SUFFER MORE FROM LOST MESSAGES? A robot waits for its order. With 80% loss the report arrives with 20%, the order with 20%, so an exchange works in 4 of 100 rounds. Neighbours decide with their own list and do not wait.

DATA, our choice of a packet: a report and an order have 8 bytes each: 10 x 16 = 160 bytes per round. A robot with a list sends 118 bytes: 8 for itself, 3 for each of the 30 strips (free, taken or done; by whom; since when), and 2 for each of the ten signs of life. 10 x 118 = 1,180 bytes per round.

THE RADIOS ARE NOT EQUAL: the radio of the boss reaches the whole field. The neighbours hear each other up to 2.5 m.

"ONE ROBOT FAILS" costs both teams about 7 to 17 seconds, because the strip is free again only after 3 s, and near the end somebody has to come back for it.

THE COMPUTER OF THE BOSS FAILS at a random moment between 5 and 40 s. In 20% of the runs all strips had been given out by then, and the work was finished. In the other 80% the robots stopped with 54% mown on average. All runs together: 63%.

THE SUMMARY: the boss is a little faster and needs less data. The neighbours do not depend on one machine or on one good connection.`,
  );
  D.table(
    s,
    [
      ['Ten robots, 30 strips', 'With a boss', 'With neighbours'],
      ['Everything works', '**56 s**', '61 s'],
      ['Half of all messages get lost', '64 s', '62 s'],
      ['80% of all messages get lost', '84 s', '**64 s**'],
      ['One robot fails', '73 s', '68 s'],
      ['The computer of the boss fails', '[[a|63% mown, 1 run of 5 finished]]', '**has no such computer**'],
      ['Data in each radio round', '**160 bytes**', '1,180 bytes'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.9, 3.6, 3.63], fs: 18, rowH: [0.5, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  key(s, 'With a good radio the boss is faster and needs less data. With a plan made before the start it needs only 48 s. The neighbours are better when messages or machines fail.', 0.6, 5.45, 12.13, 1.05);
  src(s, 'Own simulation, average of 300 runs for each number. The least possible time is 45 s', 0.6, 6.66);

  s = D.slide(
    'Text left',
    'How many messages does a team need?',
    [
      'If every robot writes a letter to every other one, the number grows with the **square** of the team.',
      'With a boss there are two letters for each robot: one report, one order. With six neighbours there are six.',
      'A radio call is no letter. **All** robots in range hear it. So ten calls are enough for ten robots.',
      'But all calls share the same air.',
    ],
    `COUNTING MESSAGES (4 min)
Let the students find the formula with people: "Everybody shakes hands with everybody. How many hands does each one shake?" n - 1. As messages, both directions count: n (n - 1).

10 robots: 10 x 9 = 90. 100: 9,900. 1,000: 999,000.
Boss: each robot sends one report and receives one order: 2 n.
Six neighbours: 6 n.

LETTERS OR CALLS: over a cable or over the internet each receiver needs its own copy. By radio one call reaches everybody in range (C1 calls this multicast). The table counts letters.

COMPUTER SCIENCE: the same calculation is behind group chats, video conferences, and the attention of transformers. There every word looks at every other word, and the work also grows with the square.`,
  );
  D.table(
    s,
    [
      ['Robots', 'All to all', 'With a boss', 'Six neighbours'],
      ['**10**', '90', '20', '60'],
      ['**100**', '9,900', '200', '600'],
      ['**1,000**', '**999,000**', '2,000', '6,000'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.4, 1.95, 1.75, 1.93], fs: 19, rowH: [0.55, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'Letters in each round. For n robots: n × (n − 1), 2 × n and 6 × n.', { x: 5.7, y: 4.2, w: 7.03, h: 0.45, fontSize: 16, color: X.G });
  key(s, 'Large teams do not talk all to all. **Neighbours** are enough for flocks, averages and formations.', 5.7, 4.95, 7.03, 1.15, { fs: 19 });

  //   animation E1_part1_topic1_radio.gif made by E1/E1_part1_animations_2d.py, part "radio"
  s = D.slide(
    'Text left',
    'Quiet radios can speak at the same time',
    [
      'The air is shared. If a robot hears two calls at once, it understands neither. So robots take turns in short **time slots**.',
      'Left: loud. Every call reaches everybody, so only **one** robot may speak in a slot.',
      'Right: quiet, 3 metres. Robots that are at least 6 metres apart can speak at the same time.',
      'Twelve time slots: **12** calls on the left, **46** on the right. But a quiet call reaches few robots.',
    ],
    `THE SHARED AIR (4 min)
The animation: 26 robots in a field of 13 x 11 metres, twelve time slots. Orange robots speak. Coloured robots hear them. The rule on the right is strict: two speakers are at least twice the range apart, so no robot stands inside two circles. In every slot the robot that has waited longest speaks first.

CALCULATE WITH THE CLASS: one call needs 1 millisecond of air (an example), and every robot wants to report 5 times per second. How many robots fit, if all are loud? One second has 1,000 slots, each robot needs 5 of them: 200 robots. In reality fewer, because the slots are not used perfectly.

DEMONSTRATION: ask half of the class to read a sentence aloud at the same time across the whole room. Nobody understands. Now the same with whispering to the neighbour. Fifteen conversations work at once.

LARGER TEAMS, same space for each robot: in a loud team of 416 every robot speaks once in 416 slots. In a quiet team it speaks once in 10 slots, and three or four robots hear it. E1.G4 has the table.

COMPUTER SCIENCE: mobile phone networks do the same with many small cells. The word for it is spatial reuse.

C1 has the other side of the topic: which connection repeats lost messages, and what that costs.`,
  );
  await fig(s, G + 'E1_part1_topic1_radio.gif', 'Animation: left, one robot after the other calls through the whole field; right, two to five robots call at the same time in small circles', {
    key: 'Loud: few calls, all hear them. Quiet: many calls, only **neighbours** hear them.',
    src: 'Own simulation: 26 robots in a field of 13 × 11 m',
  });
  D.deeper(s, 'E1.G4', 'Range and air time');

  //   animation E1_part1_slide11_topic1_gossip.gif made by E1/E1_part1_animations_2d.py, part "gossip"
  s = D.slide(
    'Text left',
    'News travels from neighbour to neighbour',
    [
      'One robot finds something. It tells all in range. They tell all in range. This is called **gossip**.',
      'The number in a circle is the **round** in which this robot heard the news.',
      '30% of all messages get lost here. After 12 rounds all 40 robots know it.',
      'Every robot **repeats** what it knows in every round. If a message is lost, the news comes later, or on another way.',
    ],
    `GOSSIP (4 min)
Real systems do the same. In 1987 engineers at Xerox used such a method to keep the copies of a database in a large company equal, and called it an epidemic algorithm. The news spreads like an infection.

HOW LONG IS A ROUND? With five messages per second a round takes 0.2 s. Twelve rounds are 2.4 seconds for the whole field.

THE WEAK POINT: a rumour does not stop by itself. Each message needs a number and an age, so that old news can be thrown away. And wrong news travels as fast as true news. We come back to this in E1.5, "the echo of my own voice".

DEMONSTRATION: whisper a five digit number to one student. Rule: tell it to two people next to you, twice. Stop the time until it reaches the last row, and check if the number is still correct.`,
  );
  await fig(s, G + 'E1_part1_slide11_topic1_gossip.gif', 'Animation: news spreads through a net of 40 robots in 12 rounds although 30 percent of the messages get lost', {
    key: 'With five messages per second, 12 rounds are 2.4 seconds.',
    src: `Own simulation. Idea: ${cites('demers1987')}`,
  });

  s = D.slide(
    'Text left',
    'Lost messages make gossip slower',
    [
      'We repeated the experiment with 2,000 random fields for each bar: 40 robots, 10 by 10 metres, range 3 metres. Every net was in **one piece**.',
      'Without losses the news needs about 5 rounds. With 40% loss it needs 6. With **80%** loss it needs 13.',
      'There are several ways to each robot, and every round tries all of them again.',
      'The team becomes slower step by step. It does not stop suddenly.',
    ],
    `LOSSES (3 min)
Averages of 2,000 fields: 4.8, 5.3, 6.1, 7.8, 13.0 and 23.3 rounds. Nine of ten runs without loss need 3 to 6 rounds, with 80% loss 8 to 22, with 90% loss 13 to 39.

Only fields in which the net is in one piece were counted, about nine of ten. Otherwise some robots never hear the news.

The animation on the slide before is a longer and thinner field. Therefore it needs more rounds.

Ask: "Why does 80% loss not mean five times longer?" A robot with six neighbours that know the news has six chances in each round.

Engineers call this behaviour graceful degradation.`,
  );
  bar(s, J.gossip.map((r) => Math.round(r[0] * 100) + '%'), [['Rounds', J.gossip.map((r) => +r[1].toFixed(1)), 's']], 5.7, 1.35, 7.03, 4.1, {
    title: 'Rounds until all 40 robots know the news', gap: 45, hi: 27, fmt: '0.0', xt: 'Part of the messages that get lost',
    alt: 'Bar chart: rounds until all know the news. 4.8 without loss, 5.3 with 20 percent, 6.1 with 40, 7.8 with 60, 13.0 with 80, 23.3 with 90 percent loss',
  });
  key(s, 'Repeat, and use **several ways**. Then lost messages cost time, and the news still arrives.', 5.7, 5.6, 7.03, 0.95);

  //   picture E1_part1_topic1_pieces.png made by E1/E1_part1_pictures.py, part "pieces"
  s = D.slide(
    'Text top',
    'How far must the radio reach?',
    ['Gossip needs a net in **one piece**: from every robot there is a way to every other one. The same 20 robots stand in a field of 10 by 10 metres. Only the range of the radio changes.'],
    `ONE PIECE OR SEVERAL (3 min)
Each colour is one piece of the net. Inside a piece all can hear from all, over several steps. Between two pieces there is no way.

LEFT: with 2 m the team falls into six pieces. MIDDLE: with 3 m there are still two. RIGHT: with 4 m the net is in one piece.

WHY IS THIS DANGEROUS? A robot cannot see that the net is cut. It only hears less. Each piece works on, and its lists begin to differ from the lists of the other piece. Databases have the same problem, and call it a split brain.

Ask: "What would you do if the robots notice that they hear fewer and fewer others?" Move closer together, use one robot as a relay, or agree before the start: every ten minutes we meet at the gate.`,
  );
  await D.fit(s, A + 'E1_part1_topic1_pieces.png', 0.6, 2.15, 12.13, 3.85, 'The same 20 robots with three radio ranges: with 2 metres the net has six pieces, with 3 metres two, with 4 metres it is one piece');
  D.txt(s, 'Each colour is a piece of the net. A robot cannot see the cut. It only hears **fewer** others.', { x: 0.6, y: 6.12, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Text left',
    'One metre decides',
    [
      'How often is the net in one piece, if 20 robots stand at random places? We tried 3,000 fields for each range.',
      'With 3 m it works in **31%** of the fields, with 4 m in **88%**. Between them lies a steep slope.',
      'With 60 robots in the same field the slope lies at about 2 m. More robots pass the news on, so each one can be quieter.',
      'Build far away from the slope. Rain or a weak battery makes the range shorter.',
    ],
    `THE STEEP SLOPE (3 min)
20 robots: 2.5 m 3%, 3 m 31%, 3.5 m 67%, 4 m 88%, 5 m 99%. One half is reached at 3.2 m. 60 robots: 1.75 m 11%, 2 m 47%, 2.5 m 91%, 3 m 99%. One half at 2.0 m.

The more robots, the steeper the slope. E1.G4 has the formula.

IN THE EXERCISE you can try it: reduce RADIO_RANGE from 2.5 to 1.5 metres, and the flock falls into pieces.

Ask: "Our robots of today have 2.5 m. Is that enough for 20 robots at random places in this field?" No: 3 of 100 fields. It works for the ten because they start close together and the rule "stay near the others" keeps them there.`,
  );
  lines(
    s,
    J.conn['20'].map((r) => r[0]),
    [
      ['20 robots', J.conn['20'].map((r) => Math.round(r[1] * 100)), 'a'],
      ['60 robots', J.conn['60'].map((r) => Math.round(r[1] * 100)), 's'],
    ],
    5.7, 1.35, 7.03, 5.1,
    { title: 'How often is the net in one piece? (field of 10 × 10 m)', xt: 'Range of the radio (m)', xu: 1, xf: '0', x0: 1, x1: 6, lo: 0, hi: 100, unit: 25, fmt: '0"%"', ls: 4 },
  );
  D.deeper(s, 'E1.G4', 'Range and air time');

  s = D.slide(
    'Title only',
    'The boss is silent. Who is next?',
    null,
    `ELECTION (5 min)
A team with a boss can choose a new one. A simple rule: the highest number wins. In computer science it is known as the bully algorithm (Garcia-Molina, 1982).

PLAY IT IN CLASS, three minutes:
Give eight students numbers from 1 to 8 on paper. Number 8 is the boss and says "I am alive" every three seconds. Tell number 8 quietly to stop at some moment. The others count silently to ten since the last sign of life. Whoever is first shouts "Election!" and says his or her number. Everybody with a higher number answers "Stop, I am higher". Whoever hears no answer says: "I am the new boss."

SAFETY: the election decides only who gives orders. It does not say that number 8 stands still. Perhaps only its radio is broken. Before a person goes near it, all robots are stopped, and before somebody touches it: robot down on a support, power disconnected, checked.

How long should they wait for a sign of life? With five signs per second and 30% loss, a waiting time of one second gives a false alarm almost surely within an hour, because five signs in a row get lost sometimes. With three seconds it is rare: 2 of 10,000 hours. E1.G5 has the numbers.

Ask: "How do you know that number 8 is dead?" You do not. You only know that you hear nothing. That is the next slide.`,
  );
  [
    ['Silence', 'For three seconds number 8 has not been heard.', () => X.DK],
    ['“Election!”', 'Number 3 notices it first and calls all higher numbers.', (n) => (n === 3 ? X.A : X.DK)],
    ['“I am higher”', '4 to 7 answer. So 3 gives up, and the higher ones go on.', (n) => (n > 3 ? X.T : X.DK)],
    ['New boss', 'Number 7 gets no answer from a higher one. It tells all: I am the boss.', (n) => (n === 7 ? X.A : X.DK)],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 1.35, 2.86, 3.75);
    D.txt(s, `${i + 1}  ${r[0]}`, { x: x + 0.2, y: 1.45, w: 2.5, h: 0.45, fontSize: 19, bold: true, color: X.T });
    for (let k = 0; k < 8; k++) D.dot(s, x + 0.28 + (k % 4) * 0.6, 2.05 + Math.floor(k / 4) * 0.62, 0.5, k === 7 ? 'B9C3CB' : r[2](k + 1), String(k + 1), { fs: 16 });
    D.txt(s, r[1], { x: x + 0.2, y: 3.45, w: 2.5, h: 1.55, fontSize: 17 });
  });
  key(s, 'This is an **election**. All robots use the same rule: the highest number that still answers becomes the boss.', 0.6, 5.35, 12.13, 0.95, { fs: 19 });
  src(s, `Method: ${cites('garciamolina1982')}`, 0.6, 6.55);
  D.deeper(s, 'E1.G5', 'Electing a leader');

  s = D.slide(
    'Text left',
    'Two bosses are worse than none',
    [
      'Perhaps number 8 is not broken. The net may be **cut in two pieces**, and 8 is in the other piece.',
      'Then an election gives a second boss. Two robots drive to the same strip, and other strips are forgotten.',
      'Rule: a boss needs the votes of **more than half** of the team. Two pieces cannot both have more than half.',
      'The piece without a majority finishes its work and waits. The **old boss** there must stop giving orders, too.',
    ],
    `THE MAJORITY (3 min)
Ten robots, cut into six and four. More than half of ten is six. The six can choose a boss. The four cannot, although number 8 is among them. The rule holds for number 8, too: as soon as it hears fewer than half of the team, it stops giving orders. Without this second part there would still be two bosses.

WHAT IF NUMBER 8 NOTICES IT LATE? Every order carries the number of the election. A robot ignores orders with an older number than the newest one that it knows. E1.G5 has the details.

Ask: "What if ten robots are cut into five and five?" No piece has more than half, both wait. That is safe, but the work stands still. An odd number of members avoids this case. That is why such systems often have three, five or seven voters.

WHAT IT COSTS: the four robots could work and do not. The rule prefers waiting to contradiction. For a parcel that must not be delivered twice this is right. For mowing it may be too careful.

COMPUTER SCIENCE: Raft and Paxos are the exact versions of this idea.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.6);
    const P = [[0.9, 1.0, 0.5, X.T, '7'], [1.9, 0.65, 0.5, X.DK, '1'], [2.9, 1.1, 0.5, X.DK, '2'], [0.8, 2.2, 0.5, X.DK, '3'], [1.9, 2.0, 0.5, X.DK, '5'], [2.8, 2.5, 0.5, X.DK, '6'], [4.9, 0.9, 0.5, X.A, '8'], [6.1, 1.0, 0.5, 'B9C3CB', '4'], [4.9, 2.3, 0.5, 'B9C3CB', '9'], [6.1, 2.4, 0.5, 'B9C3CB', '10']];
    net(s, 5.7, 1.45, P, [[0, 1], [1, 2], [0, 3], [3, 4], [4, 1], [2, 5], [4, 5], [0, 4], [6, 7], [6, 8], [7, 9], [8, 9]], { fs: 16 });
    s.addShape(H.S.line, { x: 9.5, y: 1.55, w: 0, h: 3.2, line: { color: X.A, width: 3, dashType: 'dash' }, objectName: 'cut' });
    D.txt(s, '6 votes: new boss', { x: 5.95, y: 4.4, w: 3.4, h: 0.4, fontSize: 17, bold: true, color: X.T, align: 'center' });
    D.txt(s, '4 votes: wait', { x: 9.65, y: 4.4, w: 2.95, h: 0.4, fontSize: 17, bold: true, color: X.A, align: 'center' });
  }
  key(s, ['With ten robots a boss needs **six** votes.', '**Silent does not mean stopped:** before a person walks to robot 8, all robots must stand still.'], 5.7, 5.1, 7.03, 1.25, { fs: 17 });
  src(s, `Such rules are used in real systems, for example Raft: ${cites('ongaro2014')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'E1.G5', 'Electing a leader');

  const cases = [
    ['500 drones write a picture into the sky', 'Centre: a plan before the start', 'Everything is known before'],
    ['300 robots carry shelves in a warehouse', 'Centre, but each robot stops for people', 'Good network, much traffic'],
    ['Six robots map an old mine', 'Neighbours: they exchange maps', 'No network in the mine'],
    ['Ten robots remove weeds on a large field', 'Mixed: strips in the morning, then neighbours', 'Weak radio on a large field'],
    ['Four robots carry one heavy table', 'Mixed: one leads, all feel the forces', 'The table connects them'],
    ['Two robots clean the windows of an office', 'Two lists, no swarm', 'They hardly meet'],
  ];
  s = D.slide(
    'Title only',
    'Who should decide here?',
    null,
    `SIX CASES (4 min)
Groups of three, three minutes. One vote for each case: C for centre, N for neighbours, M for mixed. Let them write down one reason. The next slide has our answers.

Help with two questions:
How good is the network?
What does a second-best solution cost?`,
  );
  D.table(s, [['The job', 'Centre, neighbours or mixed?', 'Your reason'], ...cases.map((c, i) => [`**${i + 1}**  ${c[0]}`, '', ''])], {
    x: 0.6, y: 1.35, w: 12.13, colW: [5.2, 3.8, 3.13], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62],
  });
  D.txt(s, 'Two questions help: how good is the network, and what does a second-best solution cost?', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 19 });

  s = D.slide(
    'Title only',
    'Who should decide here? Our answers',
    null,
    `OUR ANSWERS (4 min)
There is more than one good answer. Ask for the reason.

1 LIGHT SHOW: a central plan that is made before. During the flight each drone follows its own path. Nobody stands under the drones.
2 WAREHOUSE: central. The network inside is good and everything is known. But the stop for a person is always in the robot itself, as a separate protection (E3). It may not depend on the network.
3 MINE: decentralised, with meeting points where the robots exchange their maps.
4 WEEDS: mixed. The field is divided in the morning, each robot works alone, neighbours agree about the borders.
5 TABLE: the robots are coupled by the table. One can lead and the others follow the force that they feel. Part 2 has an animation of robots that lift together.
6 WINDOWS: two robots that share a list. Not every job with two robots needs a swarm.`,
  );
  D.table(s, [['The job', 'One good answer', 'Why'], ...cases.map((c, i) => [`**${i + 1}**  ${c[0]}`, c[1], c[2]])], {
    x: 0.6, y: 1.35, w: 12.13, colW: [4.55, 4.4, 3.18], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7],
  });

  // ════════════════ E1.2
  D.section('E1.2 Swarms', 'E1.2');

  //   animation E1_part1_slide15_topic2_opener.gif made by E1/E1_part1_opener_animations.py, part "o2"
  s = opener(
    'E1.2',
    'How do a hundred robots agree?',
    ['Every bird knows a few neighbours. The shape of the flock is written nowhere.'],
    'About 66 minutes',
    `OPENER (1 min)
95 birds with three rules, calculated for this slide. Every tenth one is painted gold, so that the eye can follow it. The gold ones are no leaders. They have the same rules as the others.

Let it run without a word for ten seconds. Then ask: "Who is the leader?" People point at a bird in front. A moment later another one is in front.`,
  );
  await D.fit(s, G + 'E1_part1_slide15_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a flock of glowing birds turns in the night sky');

  //   picture E1_part1_slide16_topic2_rules.png made by E1/E1_part1_pictures.py, part "rules"
  s = D.slide(
    'Text top',
    'Three rules are enough for a flock',
    ['In 1987 Craig Reynolds drew flocks of birds for computer films. To move every bird by hand was too much work. So each bird got three rules, and a flock appeared.'],
    `REYNOLDS (4 min)
Three pictures, one dark bird. The arrow shows what it wants to do in this moment. The circle shows which neighbours count.

SEPARATION: do not touch the others. Only the birds inside the small circle count. The closer, the stronger the push.
ALIGNMENT: fly in the average direction of the birds that you see.
COHESION: fly to the middle of the birds that you see (the cross).

The three arrows are added with weights. That is the whole program.

WHAT IS NOT IN THE RULES: the shape of the flock, its size, its direction, a leader. The word for this is emergence: a behaviour of the group that is written in no single rule. It follows from the rules, and we can calculate it.

STARLINGS: researchers calculated the places of thousands of birds in flocks from photographs. On average a bird reacts to six to seven neighbours, no matter how far away they are (Ballerini and others, 2008).

DEMONSTRATION WITHOUT EQUIPMENT (5 minutes): ten volunteers walk slowly in the free space of the room with three rules: one arm's length of distance, the same direction as the neighbours, stay near the others. Tell ONE of them secretly to go to the door. See what happens. Before you begin: put bags and cables away, stay far from steps and stairs, all keep their eyes open, nobody runs or pulls, and everybody may say "stop".`,
  );
  await D.fit(s, A + 'E1_part1_slide16_topic2_rules.png', 0.6, 2.18, 12.13, 3.175, 'Three drawings of a bird with its neighbours: pushed away from near ones, turning to the common direction, pulled to the middle');
  [
    ['1  Separation', 'Too close? Move away.', X.A],
    ['2  Alignment', 'Turn like your neighbours.', X.T],
    ['3  Cohesion', 'Stay near their middle.', X.S],
  ].forEach((r, i) => {
    const x = 0.75 + i * 4.127;
    D.txt(s, r[0], { x, y: 5.45, w: 3.8, h: 0.45, fontSize: 21, bold: true, color: r[2] });
    D.txt(s, r[1], { x, y: 5.9, w: 3.8, h: 0.45, fontSize: 18 });
  });
  src(s, cites('reynolds1987'), 0.6, 6.6);

  s = D.slide(
    'Text left',
    'The program of one robot',
    [
      'This function runs in **every** robot. It is the one from the exercise, a little shorter.',
      '//heard// is the list of neighbours whose messages have arrived. It can be short, old or empty.',
      'The three parts are the three rules. SEPARATION, ALIGNMENT and COHESION are weights: 1.6, 0.8 and 0.4.',
      'The number of robots does not appear. The same program runs in 10 robots and in 1,000.',
    ],
    `READ THE CODE (4 min)
Go through it line by line. Every student should be able to say which line belongs to which rule.

Separation: "push" is 0 at the distance SPACE (0.9 m) and grows when they come closer. Example: a neighbour is 0.45 m away. (0.9 - 0.45) / 0.9 = 0.5, times 1.6 is a push of 0.8. The minus sign means: away from the neighbour.
Alignment: the average speed of the neighbours, as a part of the full speed.
Cohesion: the middle of the neighbours minus my own position.

hypot() from the module math gives the length of an arrow, and mean() from the module statistics the average of a list. me.full_speed is the highest speed of our robots, 0.6 m/s. Every robot knows its own. The real file writes the average out.

THE GUIDES: the line with 0.6 is no fourth rule of Reynolds. It belongs to our exercise: a guide wants to go east, also if it hears nobody.

QUESTIONS
"What happens if a robot hears nobody?" If it is no guide, the function returns zero, no wish. In our exercise the robot then drives slowly and keeps its last direction. That is allowed only because nobody walks on this simulated field. A real robot that loses its radio has to go to a safe state, for most ground robots: stop. Somebody has to decide this case, too. The first version of the exercise forgot it: the steering read "no wish" as the direction 0, and 0 is east, by chance the direction of the goal. So lost robots found the goal for a wrong reason.
"What do we have to change for 1,000 robots?" Nothing in this function. Each robot still has a few neighbours.

LINK TO AI: this is a small graph neural network by hand. Each node collects messages from its neighbours, takes a sum or an average, and calculates something new. If you make the function learnable, you have a graph neural network.`,
  );
  D.code(
    s,
    `def decide(me, heard):
    vx = vy = 0
    for n in heard:    # 1 separation, SPACE = 0.9 m
        dx, dy = n.x - me.x, n.y - me.y
        d = max(hypot(dx, dy), 0.01)
        if d < SPACE:
            push = SEPARATION * (SPACE - d) / SPACE
            vx -= push * dx / d
            vy -= push * dy / d
    if heard:          # 2 alignment, 3 cohesion
        a = ALIGNMENT / me.full_speed        # 0.6 m/s
        vx += a * mean(n.vx for n in heard)
        vy += a * mean(n.vy for n in heard)
        vx += COHESION * mean(n.x - me.x for n in heard)
        vy += COHESION * mean(n.y - me.y for n in heard)
    if me.number < GUIDES:
        vx += 0.6      # a guide knows: go east
    return vx, vy`,
    5.7, 1.35, 7.03, 5.1, 14,
  );

  //   animation E1_part1_slide18_topic2_miss.gif made by E1/E1_part1_animations_2d.py, part "miss"
  s = D.slide(
    'Text left',
    'Take one rule away',
    [
      'Our ten robots cross the field four times: once with all rules, and three times with one rule missing.',
      '**No separation:** they arrive as a heap and bump into each other.',
      '**No alignment:** the seven others do not take over the direction of the guides. The group is slow and does not arrive in time.',
      '**No cohesion:** they arrive, but far apart. The bales split the group.',
    ],
    `ONE RULE IS MISSING (3 min)
The animation comes from a quick calculation with the rules of the exercise. The measured numbers from Webots are on the next slide.

BEFORE YOU SHOW THIS SLIDE, ask: "Which of the three rules do they need most?" Write the votes on the board. Most people expect that the flock without cohesion does not arrive. It does, because the direction still travels from robot to robot by alignment.

If a robot does something strange, ask which rule is strongest at this moment.`,
  );
  await fig(s, G + 'E1_part1_slide18_topic2_miss.gif', 'Animation with four fields: with all rules the group passes three bales and crosses a line; without separation it becomes a heap; without alignment it does not get through; without cohesion it breaks into pieces', {
    cap: 'Orange: the three guides. Teal: knows only its neighbours. Line: the goal.',
  });

  s = D.slide(
    'Title only',
    'What each rule is for',
    null,
    `MEASURED (3 min)
Webots with wheels and friction, ten different starts for each row, 60 seconds.

ALL THREE RULES: 10 of 10 in every run, the last one after 46 to 49 s, no bump.
NO SEPARATION: 10 of 10, after 32 to 46 s. 27 to 43 bumps. It is faster, because the robots do not push each other back.
NO ALIGNMENT: on average 0.5 of 10 robots arrive in 60 seconds. The group comes 10 metres far and is still 2 metres in front of the line. Only the three guides pull, and the others follow them only by cohesion.
NO COHESION: 9.7 of 10. Up to 4.9 m from the middle.

Ask: "Which rule would you call the most important one?" It depends on the goal. For arriving: alignment. For not breaking anything: separation. For staying together: cohesion.

The word "bump" means a new contact between two robots.`,
  );
  D.table(
    s,
    [
      ['Rules', 'Over the line after 60 s', 'Bumps', 'Farthest from the middle'],
      ['**All three**', '10 of 10', '0', '1.8 m'],
      ['Without separation', '10 of 10', '[[a|39]]', '1.4 m'],
      ['Without alignment', '[[a|0.5 of 10]]', '0', '2.0 m'],
      ['Without cohesion', '9.7 of 10', '0', '[[a|4.4 m]]'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 3.3, 2.0, 3.23], fs: 20, rowH: [0.6, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'Each rule has one job. Separation prevents bumps, alignment carries the **direction** from robot to robot, cohesion keeps the group **together**.', 0.6, 5.1, 12.13, 1.2, { fs: 20 });
  src(s, 'Own measurement in Webots R2027a, average of ten different starts for each row', 0.6, 6.55);

  s = D.slide(
    'Text left',
    'How many must know the way?',
    [
      'The guides have no louder voice and give no orders. Their messages look like all others. They only have one more wish: go east.',
      'Without a guide the group stays together and drives somewhere.',
      '**One** guide of ten is enough. The other nine follow the direction of their neighbours.',
      'With five guides the group needs half the time. Fewer robots have to be pulled.',
    ],
    `GUIDES (3 min)
Measured in Webots with ten different starts: 0 guides: no robot crosses the line in 60 s, in none of the ten runs. 1 guide: all ten, the last one after 58 s (57 to 60). 3 guides: 48 s (46 to 49). 5 guides: 30 s (28 to 32).

RESEARCH: Couzin and colleagues showed with a simulation, in Nature in 2005, that the larger the group, the smaller the part of informed animals that is needed to lead it.

USE IN ROBOTICS: it can be enough to tell a few robots where to go. What the others do not know here is the direction of the goal. Their own place they do know, in this simulation.

Ask: "Where have you seen this with people?" Leaving a stadium, or finding the exit at an airport.`,
  );
  bar(s, ['no guide', '1 guide', '3 guides', '5 guides'], [['Seconds', [60, 58, 48, 30], 's']], 5.7, 1.35, 7.03, 4.0, {
    title: 'Seconds until the last of ten robots crosses the line', hi: 72, cols: ['B9C3CB', HX.s, HX.s, HX.s],
    alt: 'Bar chart: without a guide the group does not arrive within 60 seconds, with one guide it needs 58, with three 48, with five 30 seconds',
  });
  D.txt(s, 'Grey: stopped after 60 s, the group had not arrived.', { x: 5.7, y: 5.35, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  key(s, 'One robot that knows the way can lead nine that do not.', 5.7, 5.75, 7.03, 0.7);
  src(s, `Own measurement, ten starts for each bar. Idea: ${cites('couzin2005')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'One wrong guide',
    [
      'Now robot 7 is broken. It drives **west**, as strongly as a guide drives east.',
      'With no other guide, the flock follows it: in 60 seconds it goes 13 metres to the west.',
      'One right guide against one wrong guide: no robot arrives.',
      'With **three** right guides, 9.8 of 10 arrive on average. When all arrive, they need 58 instead of 48 seconds.',
    ],
    `WRONG INFORMATION (3 min)
Measured in Webots, ten starts for each bar. Robot 7 gets the line "if me.number == 7: vx -= 0.6", the guides have vx += 0.6. You can try it in the exercise, it is one of the suggestions at the end of the README.

No right guide: 0 of 10. On average the robots end 19.2 metres west of the middle of the field (it has no fence at this side). They started at 5.7 m, so this is 13.5 m of way.
One right guide: 0 of 10 in all ten runs. The two wishes cancel. On average the group ends 3.5 metres west of its start.
Three right guides: 9.8 of 10. In 8 of the 10 runs all arrive, the last one after 58 s on average.

WHY DO THE OTHERS FOLLOW? They cannot see who is right. All messages look equal: a place and a speed. The method that lets one guide lead nine robots also lets one wrong robot lead them.

Ask: "How could the seven find out who is wrong?" They need a second source: a compass of their own, or a majority. Both ideas return on the slides about the thermometer.`,
  );
  bar(s, ['no right guide', '1 right guide', '3 right guides'], [['Robots', [0, 0, 9.8], 's']], 5.7, 1.35, 7.03, 4.0, {
    title: 'Robots that arrive, although robot 7 pulls west (of 10)', hi: 12, fmt: '0.0', cols: [HX.a, HX.a, HX.s],
    alt: 'Bar chart: with one wrong robot and no right guide 0 of 10 robots arrive, with one right guide 0, with three right guides 9.8',
  });
  key(s, 'The others cannot see who is right. The rule that spreads good news also spreads **wrong** news.', 5.7, 5.5, 7.03, 0.95);
  src(s, 'Own measurement in Webots R2027a, average of ten starts for each bar', 5.7, 6.55, 7.03);

  //   animation E1_part1_topic2_agree.gif made by E1/E1_part1_animations_2d.py, part "cons"
  s = D.slide(
    'Text left',
    'Agree on a number without a boss',
    [
      'The ten robots measure the temperature of the field. Some stand in the shade, some in the sun: 12 to 25 °C. They want **one** common value.',
      'The robots stand in a ring. Rule: take the average of three values, my own and those of my two neighbours. Then again.',
      'After 29 rounds, about 6 seconds, all are within 0.1 of **19.0 °C**. This is the average of all ten.',
      'This is called **consensus**: agreement by talking to neighbours only.',
    ],
    `CONSENSUS (4 min)
This is the central idea of the lecture. The alignment rule of the flock does the same with directions.

THE NUMBERS: 16, 14, 12, 18, 20, 25, 23, 21, 19, 22. Sum 190, average 19.0. After one round the largest error is 5.0 degrees, after five rounds 2.4, after ten 1.2, after twenty 0.3, after 29 below 0.1. With five messages per second 29 rounds are 5.8 seconds.

No robot has ever seen all ten values. Each one has only spoken with two others.

It works for everything that has an average: a time, a direction, a place, a speed.

DEMONSTRATION: ten students in a circle, each writes a number between 0 and 20 on a sheet. In each round everybody calculates the average of three numbers: left, own, right. After five or six rounds the numbers are much closer. One student calculates the true average on the phone, and all compare.

LINK TO MACHINE LEARNING: in decentralised training, computers train on their own data and average their weights with their neighbours. It is this rule with a million numbers instead of one.`,
  );
  await fig(s, G + 'E1_part1_topic2_agree.gif', 'Animation: ten thermometers in a ring exchange values with two neighbours; ten curves run together at 19.0 degrees', {
    key: 'Everybody knows the average of all, although everybody asked only **two** others.',
    src: `Own calculation. Theory: ${cites('olfatisaber2007')}`,
  });

  s = D.slide(
    'Text left',
    'One round by hand',
    [
      'Take four robots in a ring with the values 10, 20, 30 and 40. Each one has two neighbours.',
      'The first robot sees 40 on one side and 20 on the other. Its new value is (10 + 20 + 40) / 3 = **23.3**.',
      'All values change, but their **sum stays 100**. What one robot gains, its neighbours lose.',
      'In the end all values are equal, and the sum is still 100. So each robot must have 100 / 4 = **25**.',
    ],
    `WHY THE AVERAGE? (4 min)
Let the students calculate the second row: (10 + 20 + 30) / 3 = 20. (20 + 30 + 40) / 3 = 30. (30 + 40 + 10) / 3 = 26.7. Sum: 23.33 + 20 + 30 + 26.67 = 100.

Second round: (26.67 + 23.33 + 20) / 3 = 23.33, 24.44, 25.56, 26.67. Sum 100.

WHY DOES THE SUM STAY? The new value of robot 1 is the old one plus one third of the difference to each neighbour. If I move up by one third of our difference, my neighbour moves down by the same amount. It is like two connected glasses of water: water flows, but no water is lost.

This is certain if two things are true: every connection works in both directions, and both sides use the same factor. If a message is lost in one direction only, the sum changes a little. E1.G2 shows what happens then.`,
  );
  D.table(
    s,
    [
      ['Round', 'Robot 1', 'Robot 2', 'Robot 3', 'Robot 4', 'Sum'],
      ['0', '10', '20', '30', '40', '**100**'],
      ['1', '**23.3**', '20', '30', '26.7', '**100**'],
      ['2', '23.3', '24.4', '25.6', '26.7', '**100**'],
      ['later', '25', '25', '25', '25', '**100**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.1, 1.2, 1.2, 1.2, 1.2, 1.13], fs: 18, rowH: [0.55, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Give and take between neighbours changes every value, but never the **sum**. So they must meet at the average.', 5.7, 4.6, 7.03, 1.3, { fs: 20 });
  D.deeper(s, 'E1.G2', 'One-way, broken links');

  s = D.slide(
    'Title only',
    'Who talks to whom decides the speed',
    null,
    `THE NET (4 min)
The same ten thermometers, the same rule: average of my own value and the values of all my neighbours. In the row, the two robots at the ends have only one neighbour and give their own value the weight two thirds.

THE ROW: 111 rounds. News from one end needs nine steps to the other end, and it is mixed with other values on the way.
THE RING: 29. One additional connection, from the last to the first, makes it almost four times faster.
FOUR NEIGHBOURS: 9.
ALL TO ALL: 1. Everybody can calculate the average at once.

ARE THESE NUMBERS TYPICAL? With 1,000 other random starting values the averages are 72, 22, 7 and 1. Our example is a hard case, because the cold robots stand next to each other.

LARGER RINGS: 10 robots need 23 rounds on average, 20 need 79, 40 need 279, 80 need 952. Twice as many robots need about three to four times as many rounds. For a large team, a ring is a bad net.

Ask: "Which net would you build for 100 robots?" A few long connections in addition to the short ones help a lot. E1.G1 shows the number that measures it.`,
  );
  {
    const R = 0.98,
      P = Array.from({ length: 10 }, (_, i) => [1.35 + R * Math.sin((2 * Math.PI * i) / 10), 1.35 - R * Math.cos((2 * Math.PI * i) / 10)]);
    const ringL = P.map((_, i) => [i, (i + 1) % 10]),
      two = P.map((_, i) => [i, (i + 2) % 10]);
    [
      ['A row', ringL.slice(0, 9), '111', '1 or 2 neighbours'],
      ['A ring', ringL, '29', '2 neighbours'],
      ['A ring with short cuts', [...ringL, ...two], '9', '4 neighbours'],
      ['All to all', P.flatMap((_, i) => P.slice(0, i).map((_, j) => [i, j])), '1', '9 neighbours'],
    ].forEach((r, i) => {
      const x = 0.6 + i * 3.09;
      D.card(s, x, 1.35, 2.86, 4.35);
      D.txt(s, r[0], { x: x + 0.15, y: 1.45, w: 2.56, h: 0.4, fontSize: 17, bold: true, align: 'center' });
      net(s, x + 0.08, 1.85, P, r[1], { line: i === 3 ? 'C9D2D9' : X.T, w: i === 3 ? 1 : 2.5, r: 0.24, col: X.S });
      D.txt(s, r[2], { x: x + 0.15, y: 4.35, w: 2.56, h: 0.65, fontSize: 34, bold: true, color: X.A, align: 'center', valign: 'middle' });
      D.txt(s, 'round' + (r[2] === '1' ? '' : 's') + '. ' + r[3], { x: x + 0.15, y: 5.03, w: 2.56, h: 0.5, fontSize: 15, color: X.G, align: 'center' });
    });
  }
  D.txt(s, 'Rounds until all ten thermometers agree on 19.0 °C (error below 0.1). One more connection turns the row into a ring, and makes it almost **four times** faster.', { x: 0.6, y: 5.8, w: 12.1, h: 0.75, fontSize: 18 });
  D.deeper(s, 'E1.G1', 'Consensus on graphs');

  //   equations E1_part1_eq_cons (E1/E1_shared_equations.py)
  s = D.slide(
    'Text left',
    'Do not move too far in one step',
    [
      'The rule has one number, the **step size** ε. Each robot moves by ε times the difference to every neighbour.',
      'In our ring ε = 1/3 gives the average of three. A smaller step is slower.',
      'A step that is too large is worse. With ε = 0.52 two neighbours jump past each other, and the next time even further.',
      'Safe rule: ε smaller than 1 divided by the largest number of neighbours.',
    ],
    `STEP SIZE (3 min)
READ THE FORMULA: x_i is my value, x_j the value of a neighbour. The sum goes over all my neighbours. New value = old value + ε times the sum of the differences.

THE CHART: the ring with ε = 0.52. The largest error is 7.0 at the start, 2.7 after 10 rounds, and then it grows: 6.4 after 24 rounds, 10.1 after 30. Two neighbours have a different opinion, both jump over the middle, and so on. The limit for this ring is 0.5: 1 divided by 2 neighbours. With exactly 0.5 the values also do not agree: they swing for ever and do not become smaller. So the step must be smaller than the limit.

THREE OTHER LECTURES have the same effect: too much gain in a controller (A2), gain together with delay (A6), and a learning rate that is too large (D0).

EVERYDAY LIFE: in a narrow corridor two people step aside to the same side, then both to the other side.

OLD NEWS makes it worse. If all values in the formula, also my own one, are one round old, the limit of this ring falls from 0.50 to 0.25. The step must be smaller than this, and 1/3 is not. E1.G1 has the table.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'E1_part1_eq_cons', 5.85, 1.4, { fs: 20, w: 6.7, h: 1.25 });
  {
    const xs = Array.from({ length: 31 }, (_, i) => i);
    lines(s, xs, [['One robot', 0, 'a'], ['Its left neighbour', 9, 's'], ['Its right neighbour', 1, 't']].map((q) => [q[0], J.cons.bad.map((r) => +r[q[1]].toFixed(2)), q[2]]), 5.7, 2.85, 7.03, 3.6, {
      title: 'Step too large (ε = 0.52): the values swing', xt: 'Round', xu: 5, xf: '0', x1: 30, lo: 5, hi: 35, unit: 5, fmt: '0" °C"', ls: 3,
    });
  }
  src(s, `Own calculation. Theory: ${cites('olfatisaber2007')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G1', 'Consensus on graphs');

  s = D.slide(
    'Text left',
    'One broken thermometer',
    [
      'Each robot now has four neighbours. Robot 6 is broken: it always says **60 °C**, and it never listens.',
      'With the average rule the other nine move towards 60. After 10 rounds they are at 40 °C, after 30 rounds at **55 °C**.',
      'The healthy robots give and take. The broken one never gives way, so all others come to it.',
      'It is the same effect as the wrong guide in the flock.',
    ],
    `THE STUBBORN ONE (3 min)
Net: ring with four neighbours. New value = average of my own and my four neighbours' values (weight 1/5 each). Robot 6 is at 60 from the beginning. The other nine have their old values, with the average 18.3.

WHY DOES IT GO WRONG? The rule keeps the sum only if everybody gives and takes. The broken robot only gives. It is like a tap that runs all the time.

COMPARE with the slide "How many must know the way?": there, one robot that knew something was good for all. Here one that is wrong is bad for all. The calculation is the same.

Ask before the next slide: "The healthy robots do not know who is broken. What can they do?"`,
  );
  const x61 = Array.from({ length: 61 }, (_, i) => i);
  lines(s, x61, [['Average of the nine healthy robots', J.liar.mean.map((v) => +v.toFixed(2)), 'a']], 5.7, 1.35, 7.03, 4.0, {
    title: 'What the nine healthy robots say (average)', xt: 'Round', xu: 10, xf: '0', x1: 60, lo: 0, hi: 60, unit: 20, fmt: '0" °C"', ls: 4,
  });
  key(s, 'A swarm survives robots that are **silent**. The average rule does not survive a robot that is **wrong**.', 5.7, 5.5, 7.03, 1.0, { fill: 'FBE9E4' });

  s = D.slide(
    'Text left',
    'Throw away the highest and the lowest',
    [
      'New rule: collect five values, my own and those of four neighbours. **Throw away** the highest and the lowest. Take the average of the other three.',
      'Then the nine healthy robots agree on **19.2 °C**. Their true average is 18.3.',
      'The rule also throws away good values. So the result is close, but not exact.',
      'It needs enough neighbours. With two neighbours only the middle one of three values would be left.',
    ],
    `ROBUST AGREEMENT (4 min)
In figure skating and in ski jumping the highest and the lowest mark were often left out for the same reason.

HOW GOOD IS IT? We tried 3,000 other teams with other temperatures (12 to 26 degrees) and another broken robot. The healthy robots always agreed, always on a value between their own lowest and highest, on average 1.1 degrees away from their true average, at most 3.6.

WHAT IT DOES NOT DO: with two broken robots next to each other, in the same net, the healthy ones go to 60 again. Then one has to throw away two on each side, and each robot needs six neighbours. E1.G3 has the exact condition. It also says what "wrong" means there: a wrong robot tells all its neighbours the same value, as over a radio.

LINK TO MACHINE LEARNING: median instead of mean, clipping of gradients, RANSAC in the camera lecture (C3). One crazy value must not decide.

COMPUTER SCIENCE: robots that say different things to different neighbours are even harder. They are known as Byzantine faults.`,
  );
  lines(
    s, x61,
    [
      ['Average of all five values', J.liar.mean.map((v) => +v.toFixed(2)), 'a'],
      ['Without the highest and the lowest', J.liar.trim.map((v) => +v.toFixed(2)), 's'],
    ],
    5.7, 1.35, 7.03, 4.0,
    { title: 'What the nine healthy robots say (average)', xt: 'Round', xu: 10, xf: '0', x1: 60, lo: 0, hi: 60, unit: 20, fmt: '0" °C"', ls: 4 },
  );
  key(s, 'One wrong value cannot pull the team away any more. The result is a little less exact.', 5.7, 5.5, 7.03, 0.95);
  src(s, `Own calculation with a simple rule. A similar rule with a proof: ${cites('leblanc2013')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G3', 'Agreement with liars');

  //   animation E1_part1_topic2_form.gif made by E1/E1_part1_animations_formations_ants_drones.py, part "form"
  s = D.slide(
    'Text left',
    'From a meeting point to a formation',
    [
      'Use the same rule for **places**: move towards your neighbours. Then all robots meet in one point.',
      'Now give every robot an **offset**, its place in the picture: “two metres left of the common point”. They compare how far a neighbour is with how far it should be.',
      'Other offsets give another formation. The program stays the same.',
      'All need the same direction “north”. Otherwise “left” means something else for each robot.',
    ],
    `FORMATION (4 min)
The animation: ten robots, each knows only four neighbours. The same program all the time. Only the table of offsets changes: zero, circle, wedge, two rows.

IF ONE ROBOT BREAKS: we calculated it. The circle of ten drives east with 0.6 m/s, and after 10 seconds robot 1 stops for ever. If the others go on using its last message, they are held back: two minutes later the nine are only 0.9 m ahead of it. With the rule "whoever is silent for 2 seconds does not count", they are 69 m ahead (72 m would be the full way). The messages need an age, as in C1.

THREE METHODS IN PRACTICE:
Leader and followers: easy to program, but errors grow towards the end (next slides), and the leader is a single point of failure.
Virtual body: a central computer moves an invisible picture, each robot has its place in it. That is the drone show.
Agreement with offsets: this slide. No centre.

USES: several tractors side by side, ships that search the sea floor in a wide line, satellites that work together as one large telescope.`,
  );
  await fig(s, G + 'E1_part1_topic2_form.gif', 'Animation: ten robots meet in one point, then form a circle, a wedge and two rows', {
    key: 'If one robot breaks, the others must **forget** it. Otherwise its last message holds the whole formation back.',
    src: 'Own simulation',
  });
  D.deeper(s, 'E1.G6', 'Formations, rows, shows');

  //   animation E1_part1_slide24_topic2_chain.gif made by E1/E1_part1_animations_formations_ants_drones.py, part "chain"
  s = D.slide(
    'Text left',
    'Do not only look at the one in front',
    [
      'Eight robots drive in a row. Each one keeps 2 metres to the robot in front, and reacts half a second late.',
      'Upper row: the first one brakes for a moment, from 1.0 to **0.6 m/s**. Each robot brakes harder than the one in front. The sixth **stands still**.',
      'Traffic jams without a visible reason grow in the same way.',
      'Lower row: all also hear the first robot by radio. The wave stays small.',
    ],
    `THE WAVE (3 min)
Own simulation: every robot reacts to the distance and to the speed difference to the robot in front, with a delay of 0.5 s.

WHY DOES IT GROW? Everybody notices the braking late. In this time the gap has become smaller, so one has to brake harder than the one in front. This repeats from robot to robot. The technical term is string instability.

DEMONSTRATION: eight students walk in a row with one arm's length between them and look only at the back of the person in front. The first one becomes slower for a second. The last one will probably stand. Walk slowly, on a free floor without steps, and nobody touches the person in front.

Also a warning for "leader and followers": the longer the chain, the worse the end.`,
  );
  await fig(s, G + 'E1_part1_slide24_topic2_chain.gif', 'Animation: two rows of eight robots. In the upper row a slow-down of the first robot grows until the sixth stands still; in the lower row all drive on', {
    key: 'A small delay in every robot becomes a large wave at the end of the row.',
    src: 'Own simulation: 2 m from robot to robot, 0.5 s delay',
  });

  s = D.slide(
    'Text left',
    'News from the first robot stops the wave',
    [
      'The bars show the lowest speed of each robot while the wave passes.',
      'If each one looks only at the robot in front, robots 6, 7 and 8 stop completely.',
      'If each one also hears the first robot all the time, the last ones never drive slower than about **0.66 m/s**.',
      'Trucks that drive close behind each other use this method. Every truck hears by radio what the one in front is doing, and can brake before it sees something.',
    ],
    `THE WAVE IN NUMBERS (3 min)
Only the robot in front: 0.60, 0.53, 0.43, 0.31, 0.16, 0, 0, 0 m/s. With the news from the first robot: 0.60, 0.53, 0.56, 0.63, 0.65, 0.66, 0.66, 0.66 m/s.

In the second case the first robot sends its place and its speed all the time. Each robot reacts half to the one in front and half to the first one.

Did they bump? The smallest distance from front to front was 1.13 m in the upper case and 1.65 m in the lower one. The robots in the animation do not touch, but it becomes tight.

THE WORD in the car industry is cooperative adaptive cruise control. Tests with real vehicles are described by Ploeg and others (2014). The radio makes the row smooth. It does not replace the brakes and the sensors of each vehicle: a message can be lost.

E1.G6 shows with one curve why a row that looks only to the front must fail with this delay.`,
  );
  bar(
    s, ['1', '2', '3', '4', '5', '6', '7', '8'],
    [
      ['Looks only at the one in front', J.chain_front.vmin.map((v) => +v.toFixed(2)), 'a'],
      ['Also hears the first one', J.chain_leader.vmin.map((v) => +v.toFixed(2)), 's'],
    ],
    5.7, 1.35, 7.03, 4.1,
    { title: 'Lowest speed of robot 1 to 8 (m/s)', gap: 30, hi: 0.78, fmt: '0.00', lf: 11, xt: 'Place in the row', alt: 'Bar chart of the lowest speed. Looking only at the one in front: 0.60, 0.53, 0.43, 0.31, 0.16, 0, 0, 0. With news from the first: 0.60, 0.53, 0.56, 0.63, 0.65, 0.66, 0.66, 0.66 metres per second' },
  );
  key(s, 'All hear the first robot at once. The news does not have to pass through seven robots.', 5.7, 5.6, 7.03, 0.85);
  src(s, `Own simulation. Trucks: ${cites('ploeg2014')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G6', 'Formations, rows, shows');

  //   animation E1_part1_topic2_ants.gif made by E1/E1_part1_animations_formations_ants_drones.py, part "ants"
  s = D.slide(
    'Text left',
    'Talking without a radio: leave a trace',
    [
      'Ants leave a scent on the ground. Others smell it and prefer this way.',
      'On the short way an ant comes back earlier, so more scent collects there. More scent brings more ants.',
      'In the end almost **all** ants use the short way. No ant has measured the two ways. The scent on the ground has compared them.',
      'Robots can do it with a common map: “here I have already cleaned”.',
    ],
    `TRACES (3 min)
The technical word is stigmergy: communication through a change in the surroundings. In the animation 40 ants choose between two ways. One needs 30 steps, the other 60. The scent loses 1.5% per step.

THE EXPERIMENT WITH REAL ANTS: Goss and others gave a nest of Argentine ants two bridges of different length to the food (1989). After a few minutes most ants used the short one.

IN ROBOTICS: real scent on the floor is not practical. A shared digital map does the same work. A cleaning robot marks "cleaned" on its map. Two robots with the same map talk to each other in this way.

IN SOFTWARE: a list of open tasks on a board, or a shared document.

ALGORITHM: ant colony optimisation uses the idea to look for short routes (Dorigo and others, 1996).`,
  );
  await fig(s, G + 'E1_part1_topic2_ants.gif', 'Animation: ants choose between a short and a long way; the scent on the short way becomes stronger until almost all take it', {
    key: 'Everybody **writes** into a common place and **reads** only the spot where it is.',
    src: `Own simulation. Experiment with real ants: ${cites('goss1989')}. Algorithm: ${cites('dorigo1996')}`,
  });

  s = D.slide(
    'Text left',
    'Old traces must fade',
    [
      'After 420 steps we **block** the short way. The old scent is still there, and it still calls the ants.',
      'If the scent loses 1.5% per step, 90% of the ants are on the long way after about **300** steps.',
      'If it loses only 0.3%, they need about **950** steps.',
      'If it never fades, most groups had not changed after 4,000 steps. They kept running into the dead end.',
    ],
    `FORGETTING (3 min)
Own simulation, 1,000 runs for the first two cases, 200 for the last one. Averages: 304 and 953 steps. Without fading only 35% of the groups had changed after 4,000 steps.

Before the way is blocked: with fading 97% of the groups end on the short way (more than 90% of the ants), without fading 91%.

THE SAME CONSTANT IN OUR EXERCISE: FORGET = 1.0. News that is older than one second is thrown away. Too short: the robots hear nobody when messages are lost. Too long: they react to old news. You can try both.

Ask: "The robots clean with a common map. When should 'already cleaned' fade?" When it gets dirty again: after a day in an office, after an hour in a kitchen.`,
  );
  bar(s, ['1.5% per step', '0.3% per step', 'never fades'], [['Steps', [304, 953, 4000], 's']], 5.7, 1.35, 7.03, 4.0, {
    title: 'Steps until 90% of the ants use the free way', hi: 4700, fmt: '#,##0', cols: [HX.s, HX.s, 'B9C3CB'],
    alt: 'Bar chart: 304 steps if the scent loses 1.5 percent per step, 953 steps with 0.3 percent, and more than 4,000 for most groups if it never fades',
  });
  D.txt(s, 'Grey: stopped after 4,000 steps. 65% of the groups were still wrong.', { x: 5.7, y: 5.35, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  key(s, 'A common memory needs a **date**, or it keeps old mistakes.', 5.7, 5.8, 7.03, 0.65);
  src(s, 'Own simulation, average of 1,000 runs (grey bar: 200 runs)', 5.7, 6.6, 7.03);

  //   animation E1_part1_topic2_show.gif made by E1/E1_part1_animations_formations_ants_drones.py, part "show"
  s = D.slide(
    'Text left',
    'How 320 drones change their picture',
    [
      'Back to the film. An orange shall become a butterfly. Which drone flies to which place?',
      'If chance decides, the paths cross in the middle. Two drones come closer than **1 cm**. The longest flight is 103 m.',
      'A program can look for the **best** distribution of the places. Then the smallest gap is **1.8 m** and the longest flight 31 m.',
      'This problem is called **assignment**. Part 2 begins with it.',
    ],
    `LIGHT SHOW (4 min)
Own calculation with 320 points and a picture about 110 metres wide. All drones fly on straight lines, start together and arrive together.

BY CHANCE: we tried 300 random distributions. In every one of them two drones came closer than 1 cm. Average flight 46 m, longest flight 106 m on average (103 m in the animation).
BEST ASSIGNMENT, smallest sum of the SQUARED distances: average flight 16 m, longest 31 m, smallest gap 1.8 m. In the standing pictures the drones are 1.8 and 2.0 m apart.

WHY SQUARED? If you take the plain distances, the longest flight is 62 m and the smallest gap only 7 cm. With the squares there is a guarantee, if all drones have done the same part of their way at every moment: the gap never falls below 70% of the smallest gap in the two standing pictures. Here that would be 1.3 m. The proof is in E1.G6.

SAFETY: 1.8 m is a calculated distance between lights, without wind, without errors of the position and without a drone that fails. It protects no person. In a real show nobody stands under the drones, the space below and around them is kept free, and it is decided before the start what a drone does when it loses its radio or its position (B1.4).

THE STEPS OF A SHOW: the artist draws pictures, a program puts points into them, assignment, paths with a limited speed, copy into the drones, one command: start.

"Is this a swarm?" The drones do not react to each other. Everything was known before. In a forest or a mine it is not.`,
  );
  await fig(s, G + 'E1_part1_topic2_show.gif', 'Animation: 320 lights change from an orange to a butterfly, on the left with random places, on the right with calculated places', {
    key: 'The plan decides how close the drones come. Even with the best plan **nobody** stands under them.',
    src: 'Own calculation, straight flights, all start and arrive together',
  });
  D.deeper(s, 'E1.G6', 'Formations, rows, shows');

  s = D.slide(
    'Title only',
    'What real swarms can do',
    null,
    `REAL SWARMS (3 min)
1,024 KILOBOTS: Harvard, published in Science in 2014. Robots of about 3 cm move on stiff legs by vibration. They get the outline of a shape and arrange themselves into a star or a letter. Each one hears only robots within about three times its own width.

30 DRONES: Budapest, published in Science Robotics in 2018. They fly outdoors as a flock, without a central computer, between walls and obstacles. Real drones have delay, limited acceleration and noisy positions, so the simple rules needed many more parameters. A computer searched for good values in simulation. Compare with our exercise: old news is the difficult part there, too.

STARLINGS: the measurement of 2008, flocks of up to a few thousand birds.

Ask: "Where would you accept that no single person knows exactly what the group does next?" Possible answers: mowing, cleaning, or looking for something in a large area. Then ask where not.`,
  );
  {
    const R = [
      ['1,024', 'Kilobots', 'Small robots that vibrate over a table build the shape of a star. Each one hears only robots within **three times its own width**.', 'rubenstein2014', X.T, tb.TbStar],
      ['30', 'drones outdoors', 'A flock without a central computer flies between obstacles. Delay and noisy positions made it hard, more than the three rules.', 'vasarhelyi2018', X.S, tb.TbDrone],
      ['6 to 7', 'neighbours', 'So many others does a starling react to on average, however far away they are.', 'ballerini2008', X.A, tb.TbFeather],
    ];
    for (const [i, r] of R.entries()) {
      const x = 0.6 + i * 4.115;
      D.card(s, x, 1.35, 3.9, 4.3);
      D.txt(s, r[0], { x: x + 0.25, y: 1.5, w: 2.7, h: 0.8, fontSize: 38, bold: true, color: r[4], valign: 'middle' });
      D.txt(s, r[1], { x: x + 0.25, y: 2.3, w: 3.4, h: 0.42, fontSize: 20, bold: true });
      D.txt(s, r[2], { x: x + 0.25, y: 2.85, w: 3.4, h: 2.2, fontSize: 18 });
      D.txt(s, cites(r[3]), { x: x + 0.25, y: 5.2, w: 3.4, h: 0.3, fontSize: 11, color: X.G });
      D.dot(s, x + 2.95, 1.55, 0.72, r[4], '');
      await D.icon(s, r[5], x + 3.09, 1.69, 0.44, 'FFFFFF', 'Symbol');
    }
  }
  D.txt(s, 'A **swarm** is a large team that uses only neighbours and simple rules. The first two are experiments with robots, the third is a measurement of birds.', { x: 0.6, y: 5.9, w: 12.1, h: 0.6, fontSize: 18 });
};
