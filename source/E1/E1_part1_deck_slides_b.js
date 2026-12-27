// second part of deck E1_1: E1.5, E1.7, exercise, closing
module.exports = async (H, J, L, O, E) => {
  const { D, X, A, G, tb, src, opener, box, rows, fig, cites, lines, bar, key, takeaway, HX } = H;
  let s;
  // ════════════════ E1.5
  D.section('E1.5 One map for all', 'E1.5');

  //   animation E1_part1_slide28_topic5_opener.gif made by E1/E1_part1_opener_animations.py, part "o3"
  s = opener(
    'E1.5',
    'How do four maps become one?',
    ['Each robot draws its own map, and each one calls its own starting point “zero”.'],
    'About 45 minutes',
    `OPENER (1 min)
Four pieces of a floor plan float around, turn, and fit together, like a puzzle. There are three difficulties that a puzzle does not have: the pieces overlap, they are slightly bent, and they do not say that they belong to the same picture.

This part needs two ideas: a map as a grid of small squares (C4.1), and a place as numbers in a frame (A2.1).`,
  );
  await D.fit(s, G + 'E1_part1_slide28_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: four coloured pieces of a floor plan turn and come together to one building');

  //   animation E1_part1_topic5_explore.gif made by E1/E1_part1_animations_exploration_and_door.py, part "explore"
  s = D.slide(
    'Text left',
    'Four robots explore an office',
    [
      'The robots do not know the building. Each one drives to a place where the known area ends. Such a place is called a **frontier**.',
      'The four on the right share their map all the time. Each one also keeps away from the goals that the others have chosen.',
      'One robot needs **348 steps**, four robots need **120**.',
      'Here all have the same map from the beginning. In a real team this is the hard part, and the subject of the next slides.',
    ],
    `EXPLORING TOGETHER (4 min)
Own simulation: an office of 16 x 9.5 metres with nine rooms, eyes in all directions with a range of about 2 metres. All robots start at the entrance on the left. The colours show which robot has seen a place first. Robots block each other in narrow places. The animation ends when 98.5% of the floor has been seen.

FRONTIERS are an idea of Brian Yamauchi (1997). The coordination of several robots, "not close to the goal of another one", is described by Burgard and others (2005).

Ask: "How much does the second rule help, to keep away from the goals of the others?" Less than most people think. In the 40 offices of the next slide two robots need 171 steps with the rule and 179 without it. With four robots both numbers are 122. The common map already does most of the work: a place that one robot has seen is no frontier for the others any more. Burgard and others use a better rule, which weighs the way to a frontier against what can be seen there.

WHAT WE ASSUME: all robots have the same map at any moment. This needs a perfect radio and a common zero point. Both are missing in reality.`,
  );
  await fig(s, G + 'E1_part1_topic5_explore.gif', 'Animation: one robot explores nine rooms in 348 steps, four robots explore them together in 120 steps', {
    key: 'Drive where the map ends. What one robot has seen, the others need not see again.',
    src: `Own simulation. Ideas: ${cites('yamauchi1997', 'burgard2005')}`,
  });

  s = D.slide(
    'Text left',
    'Why four robots are not four times faster',
    [
      'We repeated it in 40 random offices. Two robots are twice as fast. Four are **2.9 times** faster, twelve only **3.8 times**.',
      'All start at the same door. The way to the last room does not become shorter, however many robots there are.',
      'Even robots that know the building need 55 steps to look into its last corner. So no team can be much more than **6 times** faster.',
      'Robots also wait for each other. Twelve robots lose 14 steps each in narrow places.',
    ],
    `SPEED-UP (3 min)
Averages of 40 random offices: 350, 171, 135, 122, 106, 99 and 91 steps for 1, 2, 3, 4, 6, 8 and 12 robots. Speed-up: 2.0, 2.6, 2.9, 3.3, 3.5, 3.8. For four robots it lies between 2.3 and 3.3 in the single offices.

A run ends when 98.5% of the free floor has been seen.

THE LIMIT: we let robots start from all twelve places at the door, with a complete map, and drive straight to where the last places can be seen. On average this takes 55 steps (51 to 62 in the single offices). One robot without a map needs 6.3 times as many (5.0 to 7.5).

WAITING: with four robots 11 robot-steps are lost in the whole team, with twelve 166, that is 14 for each robot.

COMPUTER SCIENCE: Amdahl's law (1967) says the same for programs. The part that cannot be divided decides in the end.

Ask: "How could twelve robots use their number better?" Start at two different doors.`,
  );
  {
    const n = [1, 2, 3, 4, 6, 8, 12];
    lines(
      s, n,
      [
        ['If the work could be divided perfectly', n, 'g'],
        ['Measured in 40 offices', n.map((k) => +O[k].faster.toFixed(1)), 's'],
      ],
      5.7, 1.35, 7.03, 4.1,
      { title: 'How many times faster than one robot?', xt: 'Number of robots', xu: 2, xf: '0', x0: 0, x1: 12, lo: 0, hi: 12, unit: 2, fmt: '0', ls: 4 },
    );
  }
  key(s, 'More robots help as long as there is work that they can do **at the same time**.', 5.7, 5.6, 7.03, 0.9);
  src(s, `Own simulation. The same law for computers: ${cites('amdahl1967')}`, 5.7, 6.55, 7.03);

  //   animation E1_part1_slide30_topic5_meet.gif made by E1/E1_part1_animations_exploration_and_door.py, part "meet"
  s = D.slide(
    'Text left',
    'Where is your zero?',
    [
      'Two robots have entered through different doors. Each one calls its own start (0, 0), and its own first direction “forward”.',
      'Both maps are correct. But “the kitchen is at (8, 3)” means **two different** places.',
      'Then they meet. A measures: B is 4.5 metres in front of me, and looks towards me.',
      'This **one** measurement is enough to turn and move the second map into place. From now on (8, 3) means the same for both.',
    ],
    `THE MISSING CONNECTION (4 min)
The two pieces come from the exploration program, with real gaps and ragged edges.

HOW MANY NUMBERS ARE MISSING? On a flat floor three: x, y and one angle. In space, with drones, six. If both measure gravity, only four: x, y, z and the direction of north.

THE CALCULATION has three steps, each one a change of frame as in A2.1: where A stands in its own map, then what A sees, then the way back from robot B to its own zero. E1.G7 writes it down.

DEMONSTRATION: two students draw the way from the door to the window on paper, without saying where north is. A third one has to put the two sheets on top of each other.

Ask: "What if both have a compass?" Then the angle is known, and only the position is missing. Steel in the walls disturbs a compass, so it rarely works well in buildings.`,
  );
  await fig(s, G + 'E1_part1_slide30_topic5_meet.gif', 'Animation: two maps with different zero points; the robots meet, and the second map turns into the right place', {
    key: 'Two maps are three numbers apart: **x**, **y** and one **angle**.',
    src: 'Own simulation',
  });
  D.deeper(s, 'E1.G7', 'From meeting to map');

  //   picture E1_part1_topic5_angle.png made by E1/E1_part1_pictures.py, part "angle"
  s = D.slide(
    'Text left',
    'A small angle error becomes large far away',
    [
      'A measures the direction of B with an error of **2°**. That is little.',
      'But the whole second map turns with it. A room that is 30 metres away is then **1.05 metres** wrong. This is more than the width of a door.',
      'Two meetings in different places help. If they are 10 metres apart, the direction between them fixes the angle.',
      'Then the error of the room is only about 18 centimetres.',
    ],
    `THE ANGLE (3 min)
30 m x sin 2 degrees = 1.05 m.

TWO MEETINGS: own simulation with 20,000 repetitions. Each meeting gives the position of B with an error of 5 cm in each direction, and the angle with 2 degrees. With one meeting the typical error of a room 30 m away is 1.05 m. With two meetings 10 m apart it is 0.18 m. Two exact points fix a direction better than one look at an angle.
By hand: the two positions fix the angle to about 0.41 degrees (0.05 x root 2 / 10 = 0.0071 rad). The two direct measurements of the angle help a little: 0.39 degrees. The room is 25 m from the middle between the two meetings: 25 x 0.0068 = 0.17 m. With the position error of 5 cm this gives 0.18 m.

Let the class estimate first: "2 degrees, 30 metres. How many centimetres?" Most answers are far too small.

EVERYDAY LIFE: two holes for a shelf. If you measure the angle at one hole, the shelf hangs crooked. If you measure the height of both holes, it hangs straight.`,
  );
  await fig(s, A + 'E1_part1_topic5_angle.png', 'Drawing: a robot at the meeting point and a room 30 metres away; with an angle error of two degrees the map shows the room 1.05 metres beside its true place', {
    key: 'One meeting connects two maps. **Two** meetings connect them well.',
    src: 'Own calculation: position error of a meeting 5 cm in each direction, angle error 2°',
  });
  D.deeper(s, 'E1.G7', 'From meeting to map');

  s = D.slide(
    'Title only',
    'Three ways to a common zero',
    null,
    `THREE WAYS (3 min)
1 START TOGETHER. All begin at the same mark on the floor and look in the same direction. Weak point: a robot that has to be switched on again somewhere in the building has lost its zero. And the small errors of each robot grow with the way.

2 MEET. The robots carry a marker or a light, so that others can recognise them and measure distance and direction. Weak point: in a large building they do not meet by themselves. Somebody has to plan it.

3 RECOGNISE THE SAME PLACE. Robot A was here an hour ago, robot B is here now. If both notice that it is the same corner, the maps are connected, and no meeting is needed. Weak point: many places look alike, for example the same corridor on two floors. In C4 this is called a loop closure. Here the loop goes through two robots.

THE TECHNICAL WORDS: known initial poses, mutual localisation, inter-robot loop closure.

The three can be combined: start together, correct when you meet, and look for equal places all the time.

Ask: "Which way for vacuum robots in a hotel? For robots in a cave?" Hotel: a marker at the charging station, number 1. Cave: number 3, with 2 as a help.`,
  );
  {
    const C = [
      ['Start together', 'All begin at the same mark on the floor.', 'A robot that restarts later has lost its zero.', X.S, tb.TbFlag],
      ['Meet', 'One robot sees the other and measures distance and direction.', 'They must meet. Somebody has to plan that.', X.T, tb.TbUsers],
      ['Recognise a place', 'A was here an hour ago, B is here now: the same corner.', 'Many corners look alike, for example on two floors.', X.A, tb.TbPhotoSearch],
    ];
    for (const [i, r] of C.entries()) {
      const x = 0.6 + i * 4.115;
      D.card(s, x, 1.35, 3.9, 4.3);
      D.dot(s, x + 0.25, 1.6, 0.95, r[3], '');
      await D.icon(s, r[4], x + 0.43, 1.78, 0.59, 'FFFFFF', 'Symbol');
      D.txt(s, `${i + 1}  ${r[0]}`, { x: x + 1.35, y: 1.6, w: 2.45, h: 0.95, fontSize: 21, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: x + 0.25, y: 2.8, w: 3.4, h: 1.15, fontSize: 18 });
      D.line(s, x + 0.25, 4.05, x + 3.65, 4.05, { color: 'C9D2D9', w: 1.5 });
      D.txt(s, ['[[a|Weak point]]', r[2]], { x: x + 0.25, y: 4.2, w: 3.4, h: 1.3, fontSize: 17, paraSpaceAfter: 3 });
    }
  }
  D.txt(s, 'Outdoors, satellite navigation gives all robots the same zero. In buildings, mines and under thick trees it does not work well enough.', { x: 0.6, y: 5.85, w: 12.1, h: 0.75, fontSize: 18 });

  //   picture E1_part1_slide32_topic5_clique.png made by E1/E1_part1_pictures.py, part "clique"
  s = D.slide(
    'Text left',
    'Do not believe one single match',
    [
      'A program compares the pictures of both robots. It says: these **five** places look alike.',
      'Each match is a suggestion. Two different doors can look the same.',
      'Matches 1, 2 and 3 form the same triangle in both maps. They support each other.',
      'Matches 4 and 5 lie in the wrong corner. If the program believed them, they would bend the common map.',
    ],
    `SUGGESTIONS (3 min)
In the drawing the green triangle has the same shape in both maps. The two orange matches do not fit.

THE IDEA: a distance does not change when I turn or move a map. So the program can compare distances although it does not know yet how the two maps lie. It tests the matches before the problem is solved.

WHY SO CAREFUL? One wrong match does more damage than ten missing ones. It can glue the third floor onto the second. In C4 one wrong loop bends the whole map.

Ask: "Would you also accept a match that stands alone?" With one match there is nothing to compare it with. Wait for more.`,
  );
  await fig(s, A + 'E1_part1_slide32_topic5_clique.png', 'Drawing: five suggested matches between two maps. Three form the same triangle in both maps, two do not fit', {
    key: 'A match counts when **other** matches agree with it.',
    src: 'Example made for this slide',
  });

  s = D.slide(
    'Text left',
    'Keep the largest group that agrees',
    [
      'The test needs only distances. From 1 to 2 it is 6.0 metres in both maps: they **agree**.',
      'From 1 to 4 it is 8.0 metres in map A and 11.2 in map B. At least one of the two matches is wrong.',
      '3 and 4 agree by chance.',
      'Take the **largest group** in which every pair agrees: 1, 2 and 3. The rest is not used.',
    ],
    `THE LARGEST GROUP (4 min)
Two distances agree here if they differ by less than 30 cm. All ten pairs: 1-2, 1-3, 2-3 and 3-4 agree. The other six do not.

ALGORITHM for computer engineers: draw a node for each match and a line between two matches that agree. Look for the largest group in which every node is connected with every other one, the maximum clique. In general the problem is NP-hard. For a few dozen matches it is quickly solved. E1.G7 has the program.

The method is known as pairwise consistent measurement set maximisation (Mangelson and others, 2018).

THE SAME IDEA as RANSAC in C3 and as the broken thermometer in E1.2: agreement counts more than one loud voice.

Ask: "When does this method fail?" When many wrong matches agree with each other. Two floors with the same plan: every match on the wrong floor agrees with all others.`,
  );
  D.table(
    s,
    [
      ['Two matches', 'Map A', 'Map B', 'Agree?'],
      ['1 and 2', '6.0 m', '6.0 m', '[[k|yes]]'],
      ['1 and 3', '5.9 m', '5.9 m', '[[k|yes]]'],
      ['2 and 3', '5.7 m', '5.7 m', '[[k|yes]]'],
      ['1 and 4', '8.0 m', '11.2 m', '[[a|no]]'],
      ['2 and 5', '10.1 m', '13.9 m', '[[a|no]]'],
      ['3 and 4', '5.5 m', '5.4 m', 'yes, by chance'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.9, 1.55, 1.55, 2.03], fs: 18, rowH: [0.5, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53] },
  );
  key(s, 'One wrong match can bend the whole map. A missing match does little harm.', 5.7, 5.4, 7.03, 0.95);
  src(s, `Method: ${cites('mangelson2018')}. Table: 6 of the 10 pairs`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G7', 'From meeting to map');

  s = D.slide(
    'Text left',
    'What should a robot send?',
    [
      'All robots share a slow radio. A whole grid map would take 40 seconds.',
      'A **fingerprint** is a list of 512 numbers that a neural network makes from a picture. Similar places get similar numbers. It takes 20 milliseconds.',
      'The path of a robot, 1,000 places with x, y and angle, is also small.',
    ],
    `HOW MUCH DATA? (3 min)
Raw numbers without compression:
Laser scan: 360 distances of 2 bytes = 720 bytes.
Fingerprint: 512 numbers of 4 bytes = 2 KB.
Path: 1,000 poses, each x, y and angle with 8 bytes = 24 KB.
Grey picture 640 x 480 pixels, 1 byte each = 307 KB.
Grid map 100 x 100 metres with squares of 5 cm: 2,000 x 2,000 = 4 million squares, 1 byte each = 4 MB.

100 kilobytes per second for the whole team is an example, about the rate that is left when many robots share one weak connection.

LINK TO MACHINE LEARNING: the fingerprint is an embedding, the output of a network that puts pictures of the same place close together (D1). To recognise a place means to look for the nearest neighbour in this space.

PRIVACY: a fingerprint shows less of a private room than a picture. It is still not anonymous.`,
  );
  D.table(
    s,
    [
      ['What', 'Calculation', 'Size', 'At 100 KB/s'],
      ['Laser scan', '360 × 2 bytes', '0.7 KB', '7 ms'],
      ['**Fingerprint**', '512 × 4 bytes', '**2 KB**', '**20 ms**'],
      ['Path of a robot', '1,000 × 24 bytes', '24 KB', '0.24 s'],
      ['Grey picture', '640 × 480 bytes', '307 KB', '3.1 s'],
      ['Grid map, 5 cm squares', '2,000 × 2,000 bytes', '4,000 KB', '**40 s**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 2.15, 1.28, 1.4], fs: 16.5, rowH: [0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'A fingerprint is **150 times** smaller than the picture it comes from.', 5.7, 5.35, 7.03, 0.9, { fs: 19 });
  src(s, 'Own calculation, without compression. KB: 1,000 bytes', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Ask first, send later',
    null,
    `TWO STEPS (2 min)
First the small question, then the large answer, and only if it is needed. The web works in the same way: a browser first asks whether a file has changed, and loads it only then.

Calculate with the class: 100 pictures in an hour, five of them show a place that the other robot knows.
All pictures: 100 x 307 KB = 30.7 MB.
Ask first: 100 x 2 KB + 5 x 307 KB = 0.2 + 1.5 = 1.7 MB. That is 18 times less.

What are "the details"? Usually not the whole picture, but the corner points in it with their descriptions (C3). With them the other robot can calculate distance and direction.

WARNING from a real test (next slides but one): in buildings many places look alike, so the first question is often answered with yes, and the details fill the network.`,
  );
  {
    const st = [
      ['Robot A asks', '“Have you ever seen a place like this?”', 'fingerprint, **2 KB**', X.S],
      ['Robot B compares', 'It looks for the most similar fingerprint in its own list.', 'nothing to send', X.G],
      ['Robot B answers', '“Yes, place 212. Send me the details.”', 'a few bytes', X.T],
      ['Robot A sends', 'The picture, or only its corner points. Now B can measure.', 'up to **307 KB**', X.A],
    ];
    st.forEach((r, i) => {
      const x = 0.6 + i * 3.09;
      D.card(s, x, 1.35, 2.86, 3.5);
      D.dot(s, x + 0.2, 1.55, 0.6, r[3], String(i + 1), { fs: 20 });
      D.txt(s, r[0], { x: x + 0.9, y: 1.55, w: 1.9, h: 0.6, fontSize: 17, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: x + 0.2, y: 2.35, w: 2.5, h: 1.5, fontSize: 17 });
      D.txt(s, r[2], { x: x + 0.2, y: 4.1, w: 2.5, h: 0.5, fontSize: 17, color: r[3] });
      if (i < 3) D.line(s, x + 2.88, 3.1, x + 3.07, 3.1, { color: X.DK, w: 3, arrow: true });
    });
  }
  key(s, ['Example: 100 pictures in an hour, 5 of them show a known place.', 'Send all: **30.7 MB**. Ask first: 100 × 2 KB + 5 × 307 KB = **1.7 MB**.'], 0.6, 5.1, 12.13, 1.3, { fs: 20 });

  s = D.slide(
    'Text left',
    'The echo of my own voice',
    [
      'Robot A believes with 70%: there is a wall. It tells B. B says: “I also think that there is a wall.” A hears it and becomes more certain: **84%**.',
      'But B has only repeated the words of A. There was no second measurement.',
      'After four echoes both are almost **99%** sure, because of one weak measurement.',
      'This is called **double counting**.',
    ],
    `DOUBLE COUNTING (4 min)
From C4.1: a square of the map collects points, and points of INDEPENDENT measurements are added. Before the measurement the belief is 50%, that is 0 points. 70% means ln(0.7 / 0.3) = 0.847 points. Twice: 1.69 points = 84%. Three times 93%, four times 97%, five times 4.24 points = 98.6%.

The calculation is right. The assumption is wrong: the measurements are not independent. They are the same one.

EVERYDAY LIFE: you tell a rumour on Monday, and on Friday somebody tells it to you as news. "I have heard it from three people!" All three have heard it from you.

LINK TO AI: language models that are trained with texts from language models have a similar problem.

E1.G8 follows ten robots that pass their estimates around. After ten rounds they are sure to within 4 millimetres and wrong by 34 centimetres.`,
  );
  bar(s, ['seen once', '1 echo', '2 echoes', '3 echoes', '4 echoes'], [['Belief', [1, 2, 3, 4, 5].map((n) => +(1 / (1 + Math.exp(-n * Math.log(7 / 3)))).toFixed(4)), 'a']], 5.7, 1.35, 7.03, 4.0, {
    title: '“There is a wall”: one measurement, repeated', hi: 1.18, fmt: '0%', cols: [HX.s, HX.a, HX.a, HX.a, HX.a],
    alt: 'Bar chart: belief that there is a wall. 70 percent after one measurement, 84 percent after one echo, 93, 97 and 99 percent after two, three and four echoes',
  });
  key(s, 'To hear the same thing twice is not **more** evidence.', 5.7, 5.5, 7.03, 0.85, { fs: 20 });
  src(s, 'Own calculation with the points of C4.1', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G8', 'When a team is too sure');

  s = D.slide(
    'Title only',
    'Write on every message who saw it, and when',
    null,
    `THREE WAYS TO COUNT ONCE (3 min)
1 LABELS. Send the measurement with name, number and time, and not the finished opinion. A robot that gets the same label twice counts it once. Systems that exchange measurements and calculate the map themselves work in this way (next slide but one).

2 A TREE WITHOUT CIRCLES. News flows only towards one robot, the root. Then nothing can come back. Weak point: it is a boss again, with all that E1.1 said about it.

3 CAREFUL AVERAGING. If a robot does not know whether two opinions are independent, it uses a rule that never claims too much. The rule is called covariance intersection. It is safe, but it uses only a part of the information. C3.G16 introduces it, E1.G8 calculates an example.

COMPUTER SCIENCE: version numbers and time stamps in databases answer the same question: is this new, or do I know it already?

Exercise for the class: robot 3 gets the message on the slide from robot 5. Robot 3 saw this wall itself and told robot 5. What does it do? It reads "seen by: robot 3, number 412", finds this number in its own list, and does not count it again.`,
  );
  {
    D.card(s, 0.6, 1.35, 5.2, 4.2);
    D.txt(s, 'A message with a label', { x: 0.85, y: 1.45, w: 4.7, h: 0.45, fontSize: 20, bold: true, color: X.S });
    [['what', 'wall in square (40, 12)'], ['seen by', 'robot 3'], ['number', '412'], ['time', '14:05:12.4'], ['sent on by', 'robot 5']].forEach((r, i) => {
      const y = 2.05 + i * 0.66;
      D.txt(s, r[0], { x: 0.85, y, w: 1.5, h: 0.56, fontSize: 17, color: X.G, valign: 'middle' });
      D.card(s, 2.35, y, 3.2, 0.56, { fill: 'FFFFFF' });
      D.txt(s, r[1], { x: 2.5, y, w: 3.0, h: 0.56, fontSize: 17, bold: i === 1 || i === 2, valign: 'middle' });
    });
  }
  D.table(
    s,
    [
      ['Method', 'How it works', 'Weak point'],
      ['**Label**', 'The same number counts only once', 'Every robot keeps a list'],
      ['**No circles**', 'News flows only towards one robot', 'That robot is a boss again'],
      ['**Careful average**', 'Never surer than safe', 'Uses only a part of the information'],
    ],
    { x: 6.0, y: 1.35, w: 6.73, colW: [1.75, 2.6, 2.38], fs: 17, rowH: [0.5, 1.0, 1.0, 1.0] },
  );
  key(s, 'Robot 3 hears its own number 412 again, and does **not** count it a second time.', 0.6, 5.7, 12.13, 0.75, { fs: 19 });
  D.deeper(s, 'E1.G8', 'When a team is too sure');

  s = D.slide(
    'Text left',
    'Ten robots, one common mistake',
    [
      'Ten robots measure where a door is and take the average. Each robot has its own error of 1 metre. Own errors go up and down, and partly cancel.',
      'But all use the **same** old map as a base, and it is also wrong by 1 metre. This error does not cancel.',
      'If the team thinks that all errors are independent, it claims **0.45 m**. In truth it is **1.05 m**.',
      'A hundred robots would claim 0.14 m.',
    ],
    `CORRELATED ERRORS (3 min)
"Error" means the typical size (one standard deviation, C3).

ONE ROBOT: own error 1 m and common error 1 m, together the root of 1 + 1 = 1.41 m.
TEN ROBOTS: the part from their own errors becomes 1 / root of 10 = 0.32 m. The common part stays 1 m. Together the root of 0.1 + 1 = 1.05 m.
IF THE TEAM BELIEVES THAT EVERYTHING IS INDEPENDENT: 1.41 / root of 10 = 0.45 m.

THE WORD: errors that go together are called correlated. In one plain line: if I know the error of one robot, I can already guess something about the error of the other.

OTHER COMMON MISTAKES: the same satellite signal reflected by the same building, the same wrong clock, the same neural network trained with the same pictures.

Ten robots with this common error are worth as much as two independent ones.

THE SAFE HABIT: ask for every average "what do all of them have in common?"`,
  );
  {
    const T = J.team.filter((r) => r[0] <= 100);
    lines(
      s, T.map((r) => r[0]),
      [
        ['What the team claims', T.map((r) => +r[4].toFixed(2)), 'a'],
        ['The real error', T.map((r) => +r[3].toFixed(2)), 's'],
      ],
      5.7, 1.35, 7.03, 4.0,
      { title: 'Typical error of the average (m)', xt: 'Number of robots', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 1.5, unit: 0.5, fmt: '0.0', ls: 4 },
    );
  }
  key(s, 'More robots make an average better only if their errors are **different**.', 5.7, 5.5, 7.03, 0.85, { fs: 19 });
  src(s, 'Own calculation: own error 1 m, common error 1 m', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G8', 'When a team is too sure');

  s = D.slide(
    'Text left',
    'Eight robots, almost eight kilometres',
    [
      'At MIT up to eight robots drove over the campus: outdoors, through tunnels, and through buildings.',
      'Their system has no centre. Robots in radio range compare fingerprints and test the matches.',
      'In the tunnels almost **half** of all radio packets got lost.',
      'In another test three of eight robots failed. The other **five** went on.',
    ],
    `A REAL EXPERIMENT (3 min)
Source: Tian and others, "Resilient and Distributed Multi-Robot Visual SLAM", 2023. The system is called Kimera-Multi, its program is public. Paths of all robots together: 6,044 m outdoors with six robots, 6,753 m in the tunnels with eight, 7,785 m in the mixed test with eight.

The test with the three failures (two empty batteries, one broken camera) was another one, similar to the mixed test. Do not add the two stories together.

WHAT THE RESEARCHERS SAY THEY LEARNED
- To recognise a place depends strongly on the surroundings. In the tunnels many different places look alike.
- A camera that drives along the same road in the opposite direction often does not recognise it. Compare with yourself: the way home looks different from the way there.
- The exchange of details can fill the network, so that important messages arrive late.

THE RADIO in the tunnel test: 0.55 megabytes per second on average, 46% of the packets lost, delays up to 8 seconds.

WRONG MATCHES: this system does not look for the largest group. It gives every match between robots a weight, and lowers the weight step by step if the match does not fit to the rest (the technical name is graduated non-convexity). In earlier work the authors found this more exact than the group method.`,
  );
  H.big(s, 5.7, 1.35, 3.42, '7.8 km', 'driven by eight robots together in the longest test', X.S, 1.75);
  H.big(s, 9.31, 1.35, 3.42, '5 of 8', 'robots still worked at the end of another test', X.OK, 1.75);
  rows(
    s,
    [
      ['Fingerprint', 'Have you seen this place?', X.S],
      ['Weights', 'A match that does not fit counts less', X.T],
      ['One graph', 'Every measurement is in it only once', X.A],
      ['No centre', 'Each robot calculates its own part', X.OK],
    ],
    5.7, 3.35, 7.03, 0.66, 0.1, 2.2, { f1: 18, f2: 17 },
  );
  src(s, cites('tian2023'), 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'More robust, and slower',
    [
      'The researchers also calculated the common map with **one** central computer and the same data.',
      'One calculation took 1.65 seconds on average with the central computer, and **174 seconds** without a centre.',
      'With the centre the paths of the robots were also a little more exact: 5.8 against 7.7 metres of error. All paths together are almost eight kilometres long.',
      'The team without a centre does not need that computer, nor a connection to it.',
    ],
    `WITH AND WITHOUT A CENTRE (2 min)
Mixed test, eight robots, 7.8 km, averages of three trials in which all robots were connected all the time. Average time of one calculation: distributed 174 s (plus or minus 15), central 1.65 s (plus or minus 0.16). Error of the paths: 7.7 m against 5.8 m. Error of the map: 1.9 m against 1.6 m. In the outdoor test 12.4 against 9.4 m, in the tunnels 4.5 against 4.4 m.

WHY SO MUCH SLOWER? Each robot corrects its own part, tells its neighbours, waits for their answer, and corrects again. It is the consensus of E1.2 with thousands of places instead of one temperature.

It is the same result as in our mowing table in E1.1: with a boss faster and a little better, without a boss not dependent on one machine.

Ask: "For which job are three minutes acceptable?" Mapping a building: yes. Two robots at one narrow door: no.`,
  );
  bar(s, ['with a central computer', 'without a centre'], [['Seconds', [1.65, 174], 't']], 5.7, 1.35, 7.03, 2.45, { title: 'Average time of one calculation (s)', dir: 'bar', gap: 45, hi: 215, cols: [HX.t, HX.s], fmt: 'General', alt: 'Bar chart: 1.65 seconds with a central computer, 174 seconds without a centre' });
  bar(s, ['with a central computer', 'without a centre'], [['Metres', [5.8, 7.7], 't']], 5.7, 3.9, 7.03, 2.45, { title: 'Average error of the paths (m)', dir: 'bar', gap: 45, hi: 9.5, cols: [HX.t, HX.s], fmt: '0.0', alt: 'Bar chart: 5.8 metres error with a central computer, 7.7 metres without a centre' });
  src(s, `Test with eight robots and 7.8 km: ${cites('tian2023')}`, 5.7, 6.55, 7.03);

  // ════════════════ E1.7
  D.section('E1.7 Learning together', 'E1.7');

  //   animation E1_part1_slide36_topic7_opener.gif made by E1/E1_part1_opener_animations.py, part "o4"
  s = opener(
    'E1.7',
    'What if all of them learn at the same time?',
    ['In lecture D2 one robot learned, and the world stayed as it was. Now the others learn, too.'],
    'About 39 minutes',
    `OPENER (1 min)
Two lights run on the same road in opposite directions. They pass each other: one always goes outside, the other inside. This is a drawing and no result of learning. The real experiment comes in five slides.

Ask: "How do people learn on which side of a corridor to walk?" In some places left, in some right. Both work, as long as all do the same. Keep this in mind for the next slides.`,
  );
  await D.fit(s, G + 'E1_part1_slide36_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: two lights run on a ring road in opposite directions and swing around each other');

  s = D.slide(
    'Text left',
    'Learning by reward, in one minute',
    [
      'A robot can learn by trying. After each step it gets one number, the **reward**. It says how good the step was.',
      'What the robot learns is a **policy**: a rule that says what to do in every situation.',
      'At first it moves by chance. What brought more reward is tried more often. After thousands of rounds the policy is usually good.',
      'This is called **reinforcement learning**. Lecture D2 is about it.',
    ],
    `REMINDER FROM D2 (2 min)
For those who have heard D2 this is a repetition. For the others it is enough for today.

THREE WORDS: state (what the robot sees of the situation), action (what it can do), reward (one number after each step).

The simplest method keeps a table: one row for every state, one column for every action. In each field stands how much reward the robot expects from now on. After every step one field is corrected a little (Q-learning). We use it on the next slides.

EVERYDAY LIFE: a child learns to ride a bicycle in this way, with rewards that hurt.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 5.1);
    box(s, 'Robot', 'follows its policy', 7.9, 1.75, 2.65, 1.15, X.S, { fs: 20, fs2: 15 });
    box(s, 'World', 'answers', 7.9, 4.85, 2.65, 1.15, X.G, { fs: 20, fs2: 15 });
    D.line(s, 10.75, 2.35, 11.7, 2.35, { w: 3, color: X.DK });
    D.line(s, 11.7, 2.35, 11.7, 5.4, { w: 3, color: X.DK });
    D.line(s, 11.7, 5.4, 10.65, 5.4, { w: 3, color: X.DK, arrow: true });
    D.line(s, 7.75, 5.4, 6.75, 5.4, { w: 3, color: X.DK });
    D.line(s, 6.75, 5.4, 6.75, 2.35, { w: 3, color: X.DK });
    D.line(s, 6.75, 2.35, 7.8, 2.35, { w: 3, color: X.DK, arrow: true });
    D.txt(s, ['**action**', '“go left”'], { x: 9.95, y: 3.3, w: 1.65, h: 0.9, fontSize: 18, align: 'right', valign: 'middle' });
    D.txt(s, ['**reward**', '−1, −3 or +10', 'and what it sees now'], { x: 6.9, y: 3.15, w: 2.6, h: 1.2, fontSize: 18, valign: 'middle' });
  }

  s = D.slide(
    'Text left',
    'The world learns back',
    [
      'For robot A, robot B is a part of the world. But B learns, too, and changes its behaviour.',
      'So a move that was good yesterday can be bad today, although A has made **no mistake**.',
      'Example: you find out that the canteen is empty at 12:40. You tell your friends. A week later it is full at 12:40.',
      'With two learners, experience becomes **old**.',
    ],
    `A MOVING TARGET (3 min)
UPPER PICTURE, as in D2: the world answers always in the same way (with some chance). The robot can trust its experience.

LOWER PICTURE: two robots learn. The technical word is non-stationary: the rules of the world change while I learn them.

This is the first of three difficulties. The next slide has all three.

Ask: "Which parts of traffic are like this?" The best way to work changes when all navigation programs recommend it.`,
  );
  {
    const pic = (y0, t, two) => {
      D.card(s, 5.7, y0, 7.03, 2.45);
      D.txt(s, t, { x: 5.95, y: y0 + 0.1, w: 6.5, h: 0.42, fontSize: 18, bold: true, color: two ? X.A : X.S });
      box(s, two ? 'Robot A' : 'Robot', 'learns', 6.1, y0 + 0.7, 1.9, 1.0, X.S, { fs: 18, fs2: 15 });
      box(s, two ? 'Robot B' : 'World', two ? 'learns, too' : 'stays the same', 10.4, y0 + 0.7, 1.95, 1.0, two ? X.A : X.G, { fs: 18, fs2: 15 });
      D.line(s, 8.1, y0 + 1.0, 10.3, y0 + 1.0, { arrow: true, w: 3, color: X.DK });
      D.line(s, 10.3, y0 + 1.45, 8.1, y0 + 1.45, { arrow: true, w: 3, color: X.DK });
      D.txt(s, two ? 'changes B' : 'action', { x: 8.1, y: y0 + 0.6, w: 2.2, h: 0.36, fontSize: 15, align: 'center', color: X.G });
      D.txt(s, two ? 'changes A' : 'reward', { x: 8.1, y: y0 + 1.5, w: 2.2, h: 0.36, fontSize: 15, align: 'center', color: X.G });
      D.txt(s, two ? 'What was right yesterday can be wrong today.' : 'What was right yesterday is right today.', { x: 5.95, y: y0 + 1.92, w: 6.53, h: 0.42, fontSize: 17, align: 'center' });
    };
    pic(1.35, 'One learner', false);
    pic(4.0, 'Two learners', true);
  }

  s = D.slide(
    'Title only',
    'Three difficulties for a team that learns',
    null,
    `THREE DIFFICULTIES (3 min)
MOVING TARGET: the slide before.

TOO MANY COMBINATIONS: with 4 possible actions one robot has 4 choices. Two robots together have 4 x 4 = 16, five robots 1,024, ten robots 1,048,576. One brain that decides for all would have to choose between a million joint actions in every step.

WHO HAS EARNED IT: the team gets 10 points. Did robot C help, or was it in the way? The technical name is credit assignment.

A free book about the whole field: Albrecht, Christianos and Schäfer, Multi-Agent Reinforcement Learning, MIT Press 2024, marl-book.com.

The next slides take one example for each difficulty: a corridor for the first two, ten boxes for the third.`,
  );
  {
    const C = [
      ['A moving target', 'While I learn from B, B learns from me. My experience becomes old.', X.A, tb.TbTargetArrow],
      ['Too many combinations', 'With 4 actions each, 2 robots have 16 joint actions. 5 robots have 1,024, and 10 robots have **1,048,576**.', X.T, tb.TbGridDots],
      ['Who has earned it?', 'The whole team gets one reward. It does not say which robot has helped.', X.S, tb.TbTrophy],
    ];
    for (const [i, r] of C.entries()) {
      const x = 0.6 + i * 4.115;
      D.card(s, x, 1.35, 3.9, 3.9);
      D.dot(s, x + 0.25, 1.6, 0.95, r[2], '');
      await D.icon(s, r[3], x + 0.43, 1.78, 0.59, 'FFFFFF', 'Symbol');
      D.txt(s, r[0], { x: x + 1.35, y: 1.6, w: 2.45, h: 0.95, fontSize: 20, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: x + 0.25, y: 2.85, w: 3.4, h: 2.2, fontSize: 19 });
    }
  }
  key(s, 'The field that works on these three questions is called **multi-agent reinforcement learning**.', 0.6, 5.5, 12.13, 0.9, { fs: 20 });
  src(s, `Free book: ${cites('albrecht2024')}`, 0.6, 6.6);

  //   animation E1_part1_topic7_door.gif made by E1/E1_part1_animations_exploration_and_door.py, part "door"
  s = D.slide(
    'Text left',
    'Two robots, one narrow corridor',
    [
      'A wants to go to the right, B to the left. The corridor is too narrow for two. In the middle there is one **niche**.',
      'Both begin with random moves. Each step brings **one** reward: +10 if both have arrived, −3 for a bump, otherwise −1.',
      'They practise 3,000 rounds. Then they need **8 steps**. This is the best that is possible.',
      'One robot waits in the niche, the other one passes.',
    ],
    `THE CENTRAL ANIMATION OF E1.7 (4 min)
A real learning experiment, done for this slide with Q-learning (D2): two separate tables, one for each robot. Each robot sees both positions, but it does not know what the other one is going to do. The two cannot change places directly. A robot that has arrived stays at its goal. A round ends when both have arrived, or after 40 steps.

THE REWARD: exactly one number in each step. A bump brings -3 and not -4, and the last step +10 and not +9. So the best way, 8 steps without a bump, brings 7 x (-1) + 10 = 3.

UPPER ROW: before training. LOWER ROW: after 3,000 rounds.

RESULT of 200 repetitions with other random numbers: all 200 pairs arrive, 198 of them in 8 steps, two in 9. A computer search shows that fewer than 8 steps are impossible: 6 cells of way, and one step into the niche and one out of it.

QUESTIONS
"Would you program this by hand?" Yes, it is a few lines of code. Learning becomes interesting when there are so many situations that nobody can write them down.
"What if only one of them learns?" Then the world stands still again, and it is as in D2.`,
  );
  await fig(s, G + 'E1_part1_topic7_door.gif', 'Animation with two rows: before training the robots move at random, after training one waits in the niche while the other one passes', {
    key: 'The circles are the goals. No line of the program says who has to give way.',
    src: 'Own calculation with Q-learning, 200 repetitions',
  });
  D.deeper(s, 'E1.G9', 'Learning in teams');

  s = D.slide(
    'Text left',
    'Who gives way? Chance decides',
    [
      'We repeated the training 200 times. In 99 cases A learned to use the niche, in 101 cases B did.',
      'In the beginning one of them gets into the niche by chance. The other one learns that it can pass. After that, both keep it.',
      'Such a custom is called a **convention**. Both customs are equally good. A **mixture** often fails.',
      'Driving on the left or on the right is also a convention.',
    ],
    `CONVENTIONS (2 min)
99 to 101 is what one expects from a coin.

The two robots are the same, and the corridor is symmetric. So no custom is better than the other. The team must choose one, and it does not matter which one.

Ask: "What decides on which side of an escalator people stand?" In some cities right, in others left.

Prepare the next slides: the custom lives only between these two robots. It is written nowhere. What happens when one of them meets a robot from another training?`,
  );
  bar(s, ['A waits in the niche', 'B waits in the niche'], [['Trainings', [L.way.A, L.way.B], 's']], 5.7, 1.35, 7.03, 4.0, { title: 'Result of 200 trainings', gap: 70, hi: 122, cols: [HX.s, HX.t], fmt: '0', cf: 16, alt: 'Bar chart: in 99 of 200 trainings A learned to give way, in 101 trainings B' });
  key(s, 'Two equal robots need a custom. Learning finds **one**, but not always the same one.', 5.7, 5.5, 7.03, 0.95, { fs: 19 });
  src(s, 'Own calculation', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Two small brains or one big one?',
    [
      'We can also train **one** brain that decides for both. It has no moving target, because no other robot learns.',
      'From about 400 rounds on, both robots arrive in at least 95% of the tests. Two separate learners need about **800**.',
      'But the one brain has to choose between all combinations. With ten robots these are more than a million.',
      'And it has to see all robots and reach all robots in every step.',
    ],
    `SEPARATE OR JOINT (3 min)
The chart: share of 200 repetitions in which both arrive. Every 50 rounds we test without random moves. "Separate" = independent Q-learning with two tables. "One brain" = one table with 16 joint actions.

With two robots the one brain wins. For ten robots such a table is not possible any more: 8 places for each robot give 8 to the power of 10, a billion situations, times a million joint actions.

COMPARE with E1.1: with or without a boss? It is the same question again, now for learning.

Ask: "Can we have both, the fast learning of the big brain and the independence of the small ones?" The slide "Train together, work alone" has an answer.

SETTINGS: learning rate 0.2, discount 0.97, random moves from 100% down to 2% during the first 1,800 rounds, at most 40 steps in a round.`,
  );
  {
    const xs = L.ind.map((_, i) => i * 50).slice(0, 41);
    lines(
      s, xs,
      [
        ['Two separate learners', L.ind.slice(0, 41).map((v) => Math.round(v * 100)), 'a'],
        ['One brain for both', L.joint.slice(0, 41).map((v) => Math.round(v * 100)), 't'],
      ],
      5.7, 1.35, 7.03, 3.75,
      { title: 'How often do both arrive? (200 repetitions)', xt: 'Rounds of practice', xu: 500, xf: '#,##0', x1: 2000, lo: 0, hi: 100, unit: 25, fmt: '0"%"', ls: 4 },
    );
  }
  D.table(s, [['Robots', '1', '2', '5', '10'], ['Joint actions', '4', '16', '1,024', '**1,048,576**']], { x: 5.7, y: 5.25, w: 7.03, colW: [2.2, 0.9, 0.9, 1.33, 1.7], fs: 18, rowH: [0.5, 0.6] });
  src(s, 'Own calculation, 4 possible actions for each robot', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G9', 'Learning in teams');

  //   animation E1_part1_topic7_strangers.gif made by E1/E1_part1_animations_exploration_and_door.py, part "strangers"
  s = D.slide(
    'Text left',
    'Good partners that have never met',
    [
      'Now take robot A from one training and robot B from **another** one. With its own partner each of them works every time.',
      'Upper row: both have learned to go **first**. After one step both stand still, and each one waits for the other to move.',
      'Lower row: both have learned to **give way**. Both want to enter the middle cell first, in front of the niche, and bump.',
      'They have not learned “how to pass in a corridor”. They have learned how **one particular** partner behaves.',
    ],
    `STRANGERS (3 min)
Two real pairs from the 200 trainings. Let the class look first: "Both were trained well. What is wrong here?"

MOST PEOPLE GUESS THE OPPOSITE: two that give way should wait, and two that go first should push. But look at what each one has learned with its own partner.

UPPER PAIR: both stand still for ever, A in the second cell from the left and B in the second cell from the right. In both trainings the own partner made the next move here. So each table says: do nothing now, the other one moves.
LOWER PAIR: both stand beside the middle cell, and both drive into it, again and again. Nobody gets in. In both trainings the own partner stayed back here, so that this robot could go through the middle cell into the niche. They never reach the niche.

These two pairs are examples. Not every pair that fails stands in these places.

SAFETY: a learned custom, a rule and a signal help robots to pass each other. None of them protects a person. For that, each robot has its own protection, which does not come from this learning (E3).
WHY IT MATTERS FOR ROBOTS: a delivery robot meets robots of other companies, and people. It was not trained with any of them. For a robot in a public corridor, every person is a stranger.

EVERYDAY LIFE: two people who have danced together for ten years, and then change partners.

LINK TO E2: people are the most difficult strangers, because they are all different, and change.

The field of research is called ad hoc teamwork, or zero-shot coordination. E1.G10 goes on from here.`,
  );
  await fig(s, G + 'E1_part1_topic7_strangers.gif', 'Animation with two rows: two robots that both stand still for ever, and two robots that bump into each other again and again', {
    key: 'Learned together does not mean: works with **others**.',
    src: 'Own calculation: robots from different trainings of the same program',
  });
  D.deeper(s, 'E1.G10', 'Working with strangers');

  s = D.slide(
    'Text left',
    'How often do strangers block each other?',
    [
      'Every A met every B of another training: 39,800 pairs.',
      'If both trainings have found the same custom, 93% of the pairs arrive.',
      'If the customs are different, only **half** of them arrive.',
      'When it fails, about half of the pairs stand still, and the other half bump.',
      'A robot that gets only its own partner as a test shows none of this.',
    ],
    `THE NUMBERS (3 min)
200 x 199 = 39,800 pairs. Success means that both arrive within 40 steps. Own partner: 200 of 200. Same custom: 93%. Different custom: 50%. All strangers together: 72%.

The numbers depend on the groups: with groups of 20 robots the same custom gives between 87% and 98%, a different custom between 41% and 62%.

FAILURES in all 39,800 pairs: 5,688 stand still at the end, 5,515 bump again and again, 56 move to and fro.
Two that both go first: they mostly stand still (4,127 of 4,175 failures). Two that both give way: they mostly bump again and again (5,353 of 5,745 failures).

WHY DOES A DIFFERENT CUSTOM STILL WORK IN HALF OF THE CASES? If A gives way and B gives way, one of them may still have a useful entry in its table for this unusual situation, left over from the time of random moves.

NOBODY FAILS ALWAYS: even the worst robot A arrives with 83 of its 199 strangers, the worst robot B with 91.

FOR PROJECTS: test a team policy with partners that it has not seen. A success rate with its own partner says nothing about strangers.`,
  );
  bar(s, ['its own partner', 'stranger, same custom', 'stranger, other custom'], [['Success', [1, 0.93, 0.5], 's']], 5.7, 1.35, 7.03, 4.0, { title: 'How often do both arrive?', hi: 1.18, fmt: '0%', cols: [HX.k, HX.s, HX.a], cf: 15, alt: 'Bar chart: 100 percent with its own partner, 93 percent with strangers of the same custom, 50 percent with strangers of another custom' });
  key(s, 'Test a learned team also with partners that it has **never** seen.', 5.7, 5.5, 7.03, 0.85, { fs: 19 });
  src(s, 'Own calculation: 200 trainings, 39,800 pairs', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G10', 'Working with strangers');

  s = D.slide(
    'Text left',
    'What helps against strangers?',
    [
      '**Many partners.** We trained A with several finished partners in turn, and tested it with 100 new strangers. With one partner 73% arrive, with 20 partners **92%**.',
      '**A common rule.** If “A gives way” is fixed before **all** trainings, **97%** of the strangers pass each other. If only A knows it, 68%.',
      '**A signal.** An arrow on the floor, a light, or a word.',
      'Road traffic uses the second and the third way.',
    ],
    `THREE WAYS TO HELP (3 min)
MANY PARTNERS: 60 trainings for each bar. 73%, 75%, 80%, 92% on average with 1, 2, 5 and 20 partners. The spread between single trainings is large: with one partner between 28% and 79%, with 20 partners between 72% and 97%. The idea is the same as domain randomisation in C2 and D2: vary what you do not know.

A COMMON RULE: we repeated the 200 trainings with one more rule: B may not drive into the niche. Then all trainings find the same custom, and 97% of the 39,800 pairs of strangers arrive (91% to 100% in groups of 20 trainings).
READ THE LAST BAR WITH CARE: it is another test. There the strangers have learned with the same rule. The robots of the first four bars met 100 strangers that know no rule. If we let 60 robots A that know the rule meet these same 100 strangers, only 68% arrive, a little less than after training with one partner. So a rule helps when all know it. Many partners help also with strangers that know nothing. It is not 100%, because a robot sometimes meets a situation that it has hardly practised. Part 2 comes back to it: rules between robots of different companies are called standards.

A SIGNAL: in the program, one message "I wait" would be enough.

Ask: "Which of the three works with people?" Rules and signals. We cannot train with every person.

SAFETY: also a rule, a light or an arrow does not protect a person. Somebody may not know the rule, not see the light, or be a child. The robot has to stop for people in every case, with a protection of its own (E3).`,
  );
  bar(s, ['1 partner', '2 partners', '5 partners', '20 partners', 'rule, only A', 'rule, all'], [['Success', [0.73, 0.75, 0.8, 0.92, 0.68, 0.97], 's']], 5.7, 1.35, 7.03, 4.0, { title: 'How often do A and a new stranger both arrive?', hi: 1.12, fmt: '0%', cols: [HX.s, HX.s, HX.s, HX.s, HX.a, HX.t], alt: 'Bar chart: 73 percent after training with one partner, 75 with two, 80 with five, 92 with twenty partners. 68 percent if only A knows the rule, 97 percent if all robots know it' });
  key(s, 'A common rule helps only if **all** know it. Many partners help also with strangers that know no rule.', 5.7, 5.5, 7.03, 0.85, { fs: 19 });
  src(s, 'Own calculation. Bars 1 to 5: the same 100 strangers. Bar 6: all robots have the rule', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G10', 'Working with strangers');

  s = D.slide(
    'Text left',
    'Who has earned the reward?',
    [
      'Four robots deliver 10 boxes in an hour, and the team gets 10 points. Robot C gets the same 10 points as the others, even if it was only in the way.',
      'Better: ask what would have happened **without** this robot.',
      'Without A there would be only 6 boxes. So A has earned 4 points. Without C there would also be 10. C has earned **0**.',
    ],
    `CREDIT (3 min)
Let the students fill the right column: 10 - 6 = 4, 10 - 7 = 3, 10 - 10 = 0, 10 - 9 = 1.

4 + 3 + 0 + 1 = 8, not 10. The shares do not have to add up. In this example C and D could both have delivered the last two boxes. If C is missing, D does them, so C "earns" nothing, although it was perhaps C who did the work. E1.G9 shows another way of sharing, with the sum 10.

THE NAME: difference reward, or counterfactual, "against the facts": a world that did not happen. In a simulator one can calculate it: the same hour again, without robot C.

EVERYDAY LIFE: group work at the university, one mark for all. Discuss for two minutes what would be fairer, and what it would cost.

A WARNING: if each robot is rewarded only for its own boxes, no robot helps a neighbour any more.`,
  );
  D.table(
    s,
    [
      ['', 'Team', 'Without this robot', 'Its share'],
      ['**Robot A**', '10 boxes', '6 boxes', '**4**'],
      ['**Robot B**', '10 boxes', '7 boxes', '**3**'],
      ['**Robot C**', '10 boxes', '10 boxes', '[[a|0]]'],
      ['**Robot D**', '10 boxes', '9 boxes', '**1**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.6, 1.6, 2.3, 1.53], fs: 19, rowH: [0.55, 0.68, 0.68, 0.68, 0.68] },
  );
  key(s, ['My share = the result of the team **minus** the result without me.'], 5.7, 4.95, 7.03, 0.95, { fs: 20 });
  D.txt(s, 'You know the question from group projects with one mark for all.', { x: 5.7, y: 6.05, w: 7.03, h: 0.45, fontSize: 17, color: X.G });
  D.deeper(s, 'E1.G9', 'Learning in teams');

  s = D.slide(
    'Title only',
    'Train together, work alone',
    null,
    `CENTRALISED TRAINING, DECENTRALISED EXECUTION (3 min)
The abbreviation in papers is CTDE.

LEFT, in the simulator: a coach program sees everything, all positions, all cameras, all plans. It judges every move: "this was good for the team". In the technical language the coach is a critic with global information (D2.6).

RIGHT, in reality: there is no coach any more. Every robot has its own small policy, and uses only its own sensors.

It is like a sports team: in training the coach stops the game and shows the video from above. In the match all players have only their own eyes.

NAMES THAT YOU WILL MEET: MADDPG (2017) and MAPPO (2022) with a common critic, VDN and QMIX (2018), in which the value of the team is put together from the values of the robots. E1.G9 compares them.

THE LIMIT: the coach can ask for something that a robot cannot know. "Go left, somebody is coming behind the wall." The robot cannot see that. The best it can learn is to be careful at this corner. (For people behind the wall this is not enough. That is a question of safety, E3.)`,
  );
  D.card(s, 0.6, 1.35, 6.95, 4.25);
  D.txt(s, 'In the simulator', { x: 0.85, y: 1.45, w: 4, h: 0.45, fontSize: 20, bold: true, color: X.T });
  box(s, 'Coach', 'sees everything, judges every move', 2.0, 2.05, 4.15, 0.95, X.T, { fs: 19, fs2: 15 });
  [0, 1, 2].forEach((i) => {
    const x = 0.95 + i * 2.15;
    box(s, 'Robot ' + 'ABC'[i], 'own sensors', x, 4.0, 1.9, 0.95, X.S, { fs: 18, fs2: 15 });
    D.line(s, 4.07 + (i - 1) * 1.1, 3.05, x + 0.95, 3.95, { arrow: true, w: 2.5, color: X.T });
  });
  D.txt(s, 'Allowed: positions, cameras and plans of all robots', { x: 0.85, y: 5.08, w: 6.5, h: 0.4, fontSize: 16, color: X.G });
  D.line(s, 7.62, 3.5, 8.05, 3.5, { arrow: true, w: 5, color: X.DK });
  D.card(s, 8.13, 1.35, 4.6, 4.25);
  D.txt(s, 'In reality', { x: 8.38, y: 1.45, w: 4, h: 0.45, fontSize: 20, bold: true, color: X.S });
  [0, 1, 2].forEach((i) => box(s, 'Robot ' + 'ABC'[i], 'own sensors, own policy', 8.5, 2.05 + i * 1.0, 3.85, 0.85, X.S, { fs: 18, fs2: 15 }));
  D.txt(s, 'No coach, and no radio needed', { x: 8.38, y: 5.08, w: 4.1, h: 0.4, fontSize: 16, color: X.G });
  D.txt(s, 'The large brain is used only for **teaching**. Each robot takes home a small policy that needs only its own sensors. In papers this is called **CTDE**: centralised training, decentralised execution.', { x: 0.6, y: 5.75, w: 12.1, h: 0.8, fontSize: 18 });
  D.deeper(s, 'E1.G9', 'Learning in teams');

  s = D.slide(
    'Title only',
    'They do what you reward, not what you mean',
    null,
    `REWARDS FOR TEAMS (3 min)
D2.7 showed that a single robot finds holes in its reward. A team finds more of them, because the robots can use each other.

Cover the right column and let the class invent the failure.

1 HANDED OVER: two robots pass the same box to and fro. The counter runs, the box never leaves the room.
2 TO THE DOOR: several robots fight for the last metre.
3 COLLISIONS: we tried it in our corridor. With -3 for a bump and no other reward, no pair arrived in 200 trainings. 85% did not move any more in the last ten steps. There was no bump at the end of the training.
4 WHOLE TEAM: a fair goal, but slow to learn, and one robot may rest while the others work.

Rows 1, 2 and 4 are examples to think about, not measurements.

WHAT HELPS: reward the result that the customer wants (boxes that have left the building), look at videos and not only at the curve, and test with one robot more and one less.

GOODHART'S LAW holds for people, too: when a number that measured something becomes a goal, people work for the number, and it no longer measures well. The economist Charles Goodhart wrote about it for banks, Marilyn Strathern (1997) for the marks and points of universities.`,
  );
  D.table(
    s,
    [
      ['What you reward', 'What the team can discover'],
      ['One point for every box that is **handed over**', 'Two robots pass the same box to and fro'],
      ['One point for the robot that brings the box **to the door**', 'Several robots fight for the last metre'],
      ['Minus three for every **bump**, nothing else', '[[a|Measured:]] in our corridor no robot arrives, and none bumps'],
      ['One point for the **whole team** per box', 'One robot rests while the others work'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.6, 6.53], fs: 19, rowH: [0.5, 0.75, 0.85, 0.85, 0.75] },
  );
  key(s, 'When a number becomes the goal, it stops being a good measure. This is **Goodhart’s law**.', 0.6, 5.3, 12.13, 1.0, { fs: 19 });
  src(s, `On Goodhart’s law: ${cites('strathern1997')}. Row 3: own calculation, 200 trainings`, 0.6, 6.6);

  s = D.slide(
    'Text left',
    'Do real robot fleets learn like this?',
    [
      'In the summer of 2025 Amazon presented **DeepFleet**, models trained on its warehouse robots. The company reports 10% shorter travel times.',
      'The model that sees only the **surroundings** of a robot predicts better than two much larger ones that see the whole floor.',
      'In 2026 a network learned **who plans first**, and a search made the paths. In simulation robots reached 25% more goals than with a random order.',
    ],
    `TODAY (3 min)
AS OF DECEMBER 2026. This slide gets old, so look for news before the lecture. Part 2 shows fleets with search and rules, and this is still the usual way. Learned models begin to help. We found no newer numbers for DeepFleet than those of 2025.

SOURCES: Amazon's announcement of 30 June 2025 (one million robots, more than 300 facilities; the 10% are a statement of the company), and the paper "DeepFleet: Multi-Agent Foundation Models for Mobile Robots" (2025).

THE FOUR MODELS predict what the robots will do next, as a language model predicts the next word. For each one: number of parameters, and average distance between the predicted and the true paths when the model predicts 60 seconds: robot-centric 97 million and 8.7 m; robot-floor 840 million and 16.1 m; image-floor 900 million and 25.0 m; graph-floor 13 million and 10.8 m.
The robot-centric model gets the 30 nearest robots, the 100 nearest shelves and 100 nearest marks on the floor, and the last few steps.

CAREFUL: the models also differ in the amount of data and in their construction. The authors themselves say that a direct comparison is difficult. But they conclude that models work well if they concentrate on local interactions. The robot-floor model was best at predicting times.

WHO PLANS FIRST (Zheng and others, March 2026, MIT and the company Symbotic): each robot plans its path after the ones before it and has to avoid them. A network that learned by reward chooses this order again and again. The paths still come from a search, not from the network. With 80 to 120 robots in two simulated halls the robots reached on average 25% more goals than with random orders and the same search. In March 2026 the researchers wrote that it is still far from use in a real hall. Part 2 explains planning in an order (E1.4).
No learned order and no learned model protects a person. The stop for people is a separate part in each robot (E3).

It fits with today's lecture: starlings, flocks and graph neural networks also use neighbours.

ANOTHER EXAMPLE: two small humanoids that learned to play football one against one in simulation (Haarnoja and others, 2024).

ADVICE FOR A PROJECT: write the version with simple rules first. Learning has to be better than that.`,
  );
  D.table(
    s,
    [
      ['The model sees', 'Parameters', 'Position error'],
      ['**The surroundings of one robot**', '97 million', '**8.7 m**'],
      ['Linked neighbours (graph)', '13 million', '**10.8 m**'],
      ['Robots and the whole floor', '840 million', '16.1 m'],
      ['The whole floor as a picture', '900 million', '25.0 m'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.7, 1.65, 1.68], fs: 17.5, rowH: [0.55, 0.65, 0.72, 0.65, 0.65] },
  );
  key(s, 'For a project: write **simple rules** first. Learning has to beat them.', 5.7, 4.95, 7.03, 1.1, { fs: 19 });
  src(s, `Predictions for 60 s: ${cites('agaskar2025')}. Travel times: ${cites('amazon2025')}. Order: ${cites('zheng2026')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'E1.G9', 'Learning in teams');

  // ════════════════ exercise
  D.section('Exercise and wrap-up', 'E1');

  //   animation E1_part1_slide45_simulation_sim1.gif made by E1/E1_shared_webots_recordings_to_gif.py
  s = D.slide(
    'Text left',
    'This week: a flock with a bad radio',
    [
      'Ten robots cross a field with three bales of straw. Every robot runs the **same file**. The three with an orange flag know the direction.',
      'You change numbers: the three rules, the guides, the radio. You can also switch on a boss, or break a robot.',
      'At the end a judge prints a report: who has crossed the line, when, and how many bumps.',
      '**Guess before you open the world**, because the first run starts by itself: how many of ten cross the line within 60 seconds?',
    ],
    `EXERCISE 1 OF E1 (2 min)
Folder: E1_1_flock_with_bad_radio. In the browser: choose the experiment in the control panel. On your own computer: Webots R2027a and Python, no other packages.

THE GUESS: let everybody write down two numbers now: how many robots, and after how many seconds the last one. The first run is the program as delivered.

THE RECORDING shows only the first 13 seconds, so that it does not answer the question. It was made with the repaired function where_now, that is experiment 8 of the exercise. The program as delivered is slower. The times are on the slide with the results.

WHAT IS REAL HERE: ten separate programs run at the same time, one for each robot. They share nothing except the messages.

WHAT IS SIMPLIFIED: every robot knows its own position exactly, the bales are known, and the radio loses messages by chance.

THE BOARD on the left shows the robots from above and the radio links as violet lines.

WHAT IS ONLY ALLOWED HERE: a robot that hears nobody drives on slowly. Nobody walks on this field. A real robot that loses its radio must go to a safe state, for a robot on wheels usually: stop. And its protection for people must work without the radio.

ON SLOW COMPUTERS: eleven small programs start at the same time. Give it a few seconds.`,
  );
  await fig(s, G + 'E1_part1_slide45_simulation_sim1.gif', 'Recording of the simulation, the first 13 seconds: ten small robots start in a group and drive around the first of three bales of straw', {
    key: 'How can many simple robots do something together if none of them gives orders?',
    src: 'Webots R2027a. The first 13 seconds, with the program of experiment 8',
  });

  // pictures: E1_panel_pictures.py part1
  s = D.slide(
    'Text left',
    'The control panel',
    [
      'It opens in your browser when the simulation runs. Put it beside the Webots window.',
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'You see the robots from above: orange are the guides, teal are the others. The lower curve counts the pieces of the radio net.',
      'Every finished run becomes a line in a table, so you can compare. Under **Your own values** you can change all numbers yourself.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line.

If it does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

"Fast" at the top runs the simulation faster than real time.

THE PIECES OF THE RADIO NET: 1 means that every robot is in range of every other one, directly or over robots in between. With a short range the number goes up. Lost messages are not counted here. The number shows who is in range of whom, also with a boss. But with a boss only the messages from and to robot 0 are used.

THE PROGRAM has the same values at the top of flock.py. Whoever prefers the program changes them there, saves the file, and reloads the world. The panel never changes the file.`,
  );
  await D.fit(s, A + 'E1_part1_exercise_panel_first.png', 5.80, 1.35, 3.30, 3.68, 'Control panel in the browser: experiment 1 is open. It asks if all ten robots arrive within 60 seconds, offers four answers, and has a button Run');
  await D.fit(s, A + 'E1_part1_exercise_panel_run.png', 9.33, 1.35, 3.30, 5.15, 'Control panel during the run: ten tracks on a map with three bales, and the number of pieces of the radio net');

  s = D.slide(
    'Text left',
    'The numbers that you can change',
    [
      'They stand at the top of //flock.py//. In the browser you find the same numbers in the control panel.',
      'Change **one** thing at a time, and set it back before the next experiment.',
      'Predict before you press start, and write your prediction down.',
      '**START** moves every robot a little, and other messages get lost. The same START: the same places and the same losses.',
    ],
    `THE NUMBERS (2 min)
Connect every line with a slide of today:
SEPARATION, ALIGNMENT, COHESION: the three rules.
GUIDES: how many must know the way?
RADIO_RANGE: how far must the radio reach?
LOSS: lost messages.
FORGET: old traces must fade.
BOSS: robot 0 calculates the orders of all robots that it hears, the others only obey. It has the same radio as all others.
BROKEN: the number of a robot that breaks after 12 seconds.
START: another number is another start. The same number gives the same places and the same random numbers. As long as no robots touch each other, the run is the same again. When they touch, two runs with the same number can differ: without separation the last robot needed 32 to 39 s in six runs with START = 1, with 34 to 42 bumps.

HOW EXACT? We ran every setting with ten different starts. For the settings without losses the results are close together: 46 to 49 seconds as delivered. With 50% loss between 3 and 10 robots arrive. So one run is not enough to compare two programs with a bad radio.`,
  );
  D.code(
    s,
    `SEPARATION = 1.6    # keep a distance
ALIGNMENT = 0.8     # drive like the others
COHESION = 0.4      # stay near their middle
SPACE = 0.9         # closer is too close (m)

GUIDES = 3          # how many know the way
RADIO_RANGE = 2.5   # metres
LOSS = 0.0          # try 0.5 and 0.8
FORGET = 1.0        # seconds

BOSS = False        # True: robot 0 decides
BROKEN = None       # number of a robot
START = 1           # another start`,
    5.7, 1.35, 7.03, 4.4, 16.5,
  );
  D.txt(s, 'From //flock.py//, comments shortened.', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 15, color: X.G });

  s = D.slide(
    'Title only',
    'Experiments 1 to 4: predict first',
    null,
    `PREDICT (2 min)
Let the students write down one prediction for each experiment before they run anything: how many of ten arrive in 60 seconds, and what will it look like?

In the browser: choose the number of the experiment. In the program: change the line, save the file, reload the world.

HINTS, only if somebody asks:
2: three slides of E1.2 are about this.
3: which robots react to a guide that is five metres away?
4: look at the violet lines on the board.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Line in flock.py', 'Think first'],
      ['**1**  As delivered', 'nothing', 'Do all ten arrive? In how many seconds?'],
      ['**2**  Without one rule', 'SEPARATION = 0, then ALIGNMENT = 0, then COHESION = 0', 'Which rule is missed most?'],
      ['**3**  Other guides', 'GUIDES = 0, then 1, then 5', 'How many must know the way?'],
      ['**4**  A weak radio', 'RADIO_RANGE = 1.5, with START = 1, 2, 4', 'What happens to the group?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 5.2, 4.03], fs: 18, rowH: [0.5, 0.78, 0.95, 0.78, 0.78] },
  );
  key(s, 'Write down for each one: how many of ten arrive within 60 seconds? Then run the experiment.', 0.6, 5.45, 12.13, 0.9, { fs: 19 });

  s = D.slide(
    'Title only',
    'Experiments 1 to 4: what we measured',
    null,
    `RESULTS (2 min). Show this slide only after the experiments.
Webots R2027a, averages of ten different starts. In brackets the smallest and the largest value.

1: 10 of 10 every time, 48 s (46 to 49).
2 without separation: 37 s (32 to 46), 39 bumps (27 to 43). Faster and rougher.
2 without alignment: 0.5 of 10. The group stays together, but in 60 seconds it comes only 10 metres far. The line is 12 metres away.
2 without cohesion: 9.7 of 10. In 8 of 10 runs all arrive, and 52 s is the average of these eight.
3: no guide 0 of 10, one guide 58 s, five guides 30 s. Without a guide seven of the ten groups drove west. The other three drove east, but not over the line. (At the start all robots look roughly to the east, at most 34 degrees to the side.)
4: 6.5 of 10 (3 to 10). All ten arrive in only 3 of 10 runs, and 51 s is the average of these three. The net falls into pieces, and a piece without a guide loses the direction. The starts 1, 2 and 4 of the control panel bring 10, 7 and 3 robots over the line. Start 1, the start in the file, is a lucky one.

A BUMP is counted when the middles of two robots come closer than 34.5 cm. It is counted again only after the two were more than 39.5 cm apart. The spread of the group is measured until the first robot crosses the line.
THE GUIDES are the robots with the lowest numbers: with GUIDES = 5 the robots 0 to 4. They carry the orange flags.

Ask: "Which result differed from your prediction?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Arrived in 60 s', 'Last one, if all arrive', 'What happened'],
      ['**1**  As delivered', '10 of 10', '48 s', 'No bumps'],
      ['**2**  Without separation', '10 of 10', '37 s', 'Faster, with 39 bumps'],
      ['**2**  Without alignment', '[[a|0.5 of 10]]', '–', 'Too slow: 10 of 12 metres'],
      ['**2**  Without cohesion', '9.7 of 10', '52 s', 'The group spreads out'],
      ['**3**  0 / 1 / 5 guides', '0 / 10 / 10 of 10', '– / 58 / 30 s', 'One guide is enough'],
      ['**4**  Range 1.5 m', '**6.5 of 10**', '51 s', 'The net falls into pieces'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.3, 2.9, 2.5, 3.43], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'With a weak radio the start decides: in some runs all ten arrive, in others only three.', 0.6, 5.7, 12.13, 0.75, { fs: 19 });
  src(s, 'Own measurement in Webots R2027a, average of ten different starts for each row', 0.6, 6.6);

  s = D.slide(
    'Title only',
    'Experiments 5 to 7: predict first',
    null,
    `PREDICT (2 min)
In the program: set all other numbers back first, the three rules, GUIDES = 3, RADIO_RANGE = 2.5, START = 1. The buttons of the control panel do this alone.

HINTS, only if somebody asks:
5: robot 0 hears where the others are, calculates, and sends each one its order. What happens to the others when robot 0 is silent?
6: the same robot breaks. What is different now?
7: with 80% loss a robot hears a neighbour about once in a second. How far does the neighbour drive in this time?`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Line in flock.py', 'Think first'],
      ['**5**  With a boss', 'BOSS = True', 'Faster or slower than without a boss?'],
      ['**5**  A robot breaks', 'BOSS = True, BROKEN = 5, then BROKEN = 0', 'Who may break, and who may not?'],
      ['**6**  No boss, a robot breaks', 'BOSS = False, BROKEN = 0', 'What changes for the other nine?'],
      ['**7**  Lost messages', 'LOSS = 0.5, then LOSS = 0.8', 'How many of ten arrive?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 4.8, 3.83], fs: 18, rowH: [0.5, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, 'In the program, set the numbers of experiments 2 to 4 back first. Then write down your four predictions.', 0.6, 5.3, 12.13, 0.9, { fs: 19 });

  s = D.slide(
    'Title only',
    'Experiments 5 to 7: what we measured',
    null,
    `RESULTS (3 min). Averages of ten different starts, in brackets the smallest and the largest value.

5 BOSS: 9.9 of 10. In 9 of 10 runs all arrive, after 32 seconds instead of 48. WHY IS THE BOSS FASTER? It uses the same three rules. Our explanation: the boss compares positions that are nearly equally old. A neighbour compares its own new position with the older ones of the others. When experiment 8 calculates where the others are now, both teams need about 30 seconds in the runs in which all arrive. This fits our explanation, but it does not prove it.
5 ROBOT 5 BREAKS: 8.7 of 9 (8 or 9). In 7 of 10 runs all nine arrive, after 42 seconds.
5 ROBOT 0 BREAKS: 0 of 9 in all ten runs. The boss is gone, no orders any more.
6 THE SAME WITHOUT A BOSS: 9 of 9 in all ten runs.
7 LOSS: 50%: 6.1 of 10 (3 to 10). 80%: 1.8 of 10 (0 to 3), with 25 bumps.

WHY DO LOSSES HURT SO MUCH? With 80% loss a robot hears each neighbour only about once per second. In a second a neighbour can move 60 centimetres. The robot reacts to a place that is empty by now.

The next slide repairs it.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Arrived in 60 s', 'What happened'],
      ['**5**  Boss', '9.9 of 10', 'When all arrive: **32 s** instead of 48 s. The boss is faster'],
      ['**5**  Boss, robot 5 breaks', '8.7 of 9', 'Most of the others arrive'],
      ['**5**  Boss, robot 0 breaks', '[[a|0 of 9]]', 'Robot 0 was the boss. No more orders'],
      ['**6**  No boss, robot 0 breaks', '**9 of 9**', 'The others go on'],
      ['**7**  Half of the messages lost', '6.1 of 10', 'Between 3 and 10 arrive'],
      ['**7**  80% of the messages lost', '[[a|1.8 of 10]]', '25 bumps. They react to old news'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 2.3, 5.83], fs: 18, rowH: [0.5, 0.75, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Now the flock is only as good as its radio. Experiment 8 changes this.', 0.6, 5.85, 12.13, 0.65, { fs: 19 });
  src(s, 'Own measurement in Webots R2027a, average of ten different starts for each row', 0.6, 6.62);

  s = D.slide(
    'Text left',
    'Experiment 8: where is my neighbour now?',
    [
      'A message says where the neighbour **was**. If four of five messages are lost, this can be a second ago.',
      'The message also contains its speed. And the robot knows how old the message is.',
      'So it can calculate where the neighbour is **now**. Write this one line yourself, then repeat experiments 1 and 7.',
      'Predict: how many of ten will arrive with 80% loss?',
    ],
    `THE REAL TASK (3 min)
Do not show the solution yet. Let them write it: new place = old place + speed x time.

news.x and news.y: the place in the message, in metres.
news.vx and news.vy: the speed in the message, in metres per second.
news.age: how old the message is, in seconds.

THE SOLUTION: return news.x + news.vx * news.age, news.y + news.vy * news.age

Test by hand: the message is 0.8 s old, x = 2.0 m, vx = 0.6 m/s. Now x = 2.0 + 0.6 x 0.8 = 2.48 m.

WHERE YOU HAVE SEEN IT BEFORE: in the Kalman filter (C3) as the prediction step.

THE LIMIT: the line assumes that the neighbour has kept its speed. In a curve this is a little wrong.`,
  );
  D.code(
    s,
    `def where_now(news):
    # news.x, news.y:   place in the message (m)
    # news.vx, news.vy: speed (m/s)
    # news.age:         age of the message (s)
    return news.x, news.y     # repair this line`,
    5.7, 1.35, 7.03, 2.15, 16,
  );
  {
    D.card(s, 5.7, 3.7, 7.03, 2.75);
    D.txt(s, 'Example: the message is 0.8 seconds old', { x: 5.95, y: 3.8, w: 6.5, h: 0.42, fontSize: 17, bold: true });
    D.line(s, 6.2, 5.35, 12.3, 5.35, { color: 'B9C3CB', w: 2 });
    D.dot(s, 6.75, 5.1, 0.5, 'B9C3CB', '');
    D.dot(s, 10.95, 5.1, 0.5, X.S, '');
    D.line(s, 7.35, 5.35, 10.85, 5.35, { color: X.A, w: 4, arrow: true });
    D.txt(s, ['in the message', '**2.00 m**'], { x: 6.0, y: 5.62, w: 2.1, h: 0.75, fontSize: 16, align: 'center' });
    D.txt(s, ['now', '**?**'], { x: 10.15, y: 5.62, w: 2.1, h: 0.75, fontSize: 16, align: 'center' });
    D.txt(s, '0.6 m/s, for 0.8 s', { x: 7.6, y: 4.75, w: 3.0, h: 0.45, fontSize: 17, align: 'center', color: X.A, bold: true });
  }

  s = D.slide(
    'Text left',
    'One line against a bad radio',
    [
      'With the repaired line all ten arrive, also with 80% loss. Before, fewer than **two** arrived. But there are still 17 bumps.',
      'Even with a perfect radio they need only 30 seconds instead of 48. The news was always a little old.',
      'With 90% loss it is not enough: 8.0 of ten arrive, with 45 bumps.',
      'The radio is as bad as before. The robots **use** its messages better.',
    ],
    `THE REPAIR (3 min)
Averages of ten starts, original and repaired:
No loss: 10 and 10 of 10. 48 and 30 seconds.
50% loss: 6.1 and 10. 2 bumps and less than 1.
80% loss: 1.8 and 10. 25 and 17 bumps. 36 seconds. The repaired runs are shorter, too: per second there are about as many bumps as before (0.42 and 0.46).
90% loss: 2.3 (0 to 6) and 8.0 (3 to 10). 60 and 45 bumps. In 7 of 10 runs all ten arrive.

WHY FASTER EVEN WITHOUT LOSSES? Our explanation: with old positions every robot believes that its neighbours are further back than they are. "The middle of the group" lies behind me, so I brake. All brake.

WHY IS 90% NOT WORSE THAN 80% in the original? With ten starts for each, the difference between 1.8 and 2.3 is much smaller than the spread (0 to 3 and 0 to 6). One more observation: with 90% loss a robot has heard only about four of ten neighbours in range in the last second (1 - 0.9^5 = 41%). So perhaps the guides are held back less: in five of the ten runs exactly the three guides arrived, and the other seven stayed behind.

A SECOND IMPROVEMENT: FORGET = 3.0 instead of 1.0. With the repaired line and 80% loss the bumps fall from 17 to 4. Old news is useful again when it is corrected.

THE BOSS AGAIN: with the repaired line and without losses, all ten arrive in all ten runs without a boss, the last one after 29.6 s on average. With a boss they all arrive in nine of the ten runs, after 29.9 s. In the tenth run (START = 7) only eight arrive. With 80% loss the flock without a boss brings all ten over the line, the boss 1.4 of ten: first the boss must hear a robot, then the robot must hear the boss.
GOING FURTHER, for fast students: a robot can also send on what it has heard, with owner, number and time. Then news travels further than the radio. They must take care that no robot uses its own echo (double counting, E1.5).`,
  );
  bar(
    s, ['no loss', '50% lost', '80% lost', '90% lost'],
    [['Where the neighbour was', [10, 6.1, 1.8, 2.3], 'a'], ['Where the neighbour is now', [10, 10, 10, 8.0], 's']],
    5.7, 1.35, 7.03, 4.1,
    { title: 'Robots that arrive within 60 seconds (of 10)', gap: 50, hi: 12.5, alt: 'Bar chart: robots that arrive. Original: 10, 6.1, 1.8 and 2.3 with 0, 50, 80 and 90% loss. Repaired: 10, 10, 10 and 8.0' },
  );
  D.code(s, `return (news.x + news.vx * news.age,
        news.y + news.vy * news.age)`, 5.7, 5.55, 7.03, 0.95, 15);
  src(s, 'Own measurement in Webots R2027a, average of ten starts for each bar', 5.7, 6.6, 7.03);

  // ════════════════ closing
  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (3 min)
Let a student give an example for each sentence before you explain it.

1 With a good radio the boss was faster and needed less data. The neighbours were better with a bad radio, and when the computer of the boss failed. They went on because the rest of the net was still in one piece and because every robot can do every strip. Both ways can be mixed: a plan from the centre, reactions in the robot. And the lesson for safety: a team without a boss also goes on while somebody walks to a broken robot. So stop all robots first.
2 One idea returns three times: move a little towards your neighbours. For numbers it gives an average, for directions the alignment of a flock, for places a meeting point. It needs three things: news must be able to travel from every robot to every other one, each robot keeps a part of its own value, and the steps are small enough. For the exact average both sides of a link must also give and take the same. A flock also needs distance and cohesion, a formation needs offsets.
3 First the common zero, then the common map. And ask of every message: is it new?
4 Learners change the world of the other learners. Partners that are good together are not automatically good with others.
5 In our flock one line of code changed much: with 80% loss all ten arrive again, as with a radio without losses.

NEXT, part 2: who fetches which box? How do many robots pass each other in narrow aisles? And who speaks with the lift?`,
  );
  takeaway(s, [
    ['E1.1', 'A boss plans better while it and its radio work. Neighbours can go on without one robot, if the others still reach each other.', X.T],
    ['E1.2', 'In a net in one piece, small steps towards the neighbours lead to one common value. A flock also needs distance, a formation offsets.', X.S],
    ['E1.5', 'First a common zero, then a common map. The same measurement counts only once.', X.A],
    ['E1.7', 'While one robot learns, the others learn, too. Test it with partners that it has never met.', X.G],
    ['All', 'Messages are late, lost or wrong. Say who saw it and when, and calculate what is true now.', X.INK],
  ]);

  H.quiz(
    [
      {
        name: 'the team',
        ask: [
          'A robot works on 99 of 100 days. On how many of 100 days do all 50 robots of a team work?',
          '30 robots write letters. How many letters are needed in each round if all write to all? And if each one writes to six neighbours?',
          'The net of nine robots is cut into five and four. Which part may choose a boss, and why?',
          'A flock stays together without bumps. But it follows its three guides much too slowly. Which rule is missing?',
        ],
      },
      {
        name: 'values, maps, learning',
        ask: [
          'Five thermometers show 19, 20, 21, 20 and 100. What is the average? What is it without the highest and the lowest value?',
          'Two robots meet. The measured direction is wrong by 3°. How wrong is a place that is 20 metres away?',
          'Robot B tells you what you told B a minute ago. Why must you not count it, and how do you notice it?',
          'Two robots were trained perfectly, each one with another partner. Why can they block each other?',
        ],
      },
    ],
    [
      '0.99⁵⁰ = 0.605. So on about **61** of 100 days.',
      'All to all: 30 × 29 = **870**. Six neighbours: 30 × 6 = **180**.',
      'The part with **five**: it is more than half of nine. The four wait, also if the old boss is one of them.',
      '**Alignment.** The direction of the guides is not passed on from robot to robot.',
      'Average: 180 / 5 = **36**. Without 19 and 100: (20 + 21 + 20) / 3 = **20.3**.',
      '20 m × sin 3° = **1.05 m**. A small angle error becomes large far away.',
      'It is your own measurement, not a second one. You notice it by the **label**: who saw it, when, and which number.',
      'Each pair has found its own **custom**. Two that both give way, or both go first, often block each other.',
    ],
    `ANSWERS (3 min)
1 The failures are assumed to be independent.
2 Seen from one robot: 29 letters, or 6.
3 Five of nine is a majority. Two parts cannot both have more than half. With an even number of robots, equal parts would both have to wait.
4 Cohesion keeps them together, separation prevents bumps, alignment is missing.
5 One wrong value moves the average by 16 degrees, and the trimmed average hardly at all.
6 sin 3 degrees = 0.0523.
7 More in E1.G8.
8 Two things help: train with many partners, or fix a rule before the training.`,
  );

  D.terms(
    [
      ['Centralised, decentralised', 'Centralised: one computer has all the data and decides. Decentralised: every robot decides with the data that it has.', 'E1.1'],
      ['Neighbour', 'Another robot that can be heard, because it is within the range of the radio.', 'E1.1'],
      ['Gossip', 'Every robot tells its neighbours what it knows, again and again. So news reaches the whole team.', 'E1.1'],
      ['Election', 'Rules by which robots choose a new boss when the old one is silent.', 'E1.1'],
      ['Majority', 'More than half of all members. Two separate parts of a team cannot both have it.', 'E1.1'],
      ['Separation, alignment, cohesion', 'The three rules of a flock: keep a distance, turn like the neighbours, stay near their middle.', 'E1.2'],
      ['Swarm', 'A large team that uses only neighbours and simple rules, without a centre.', 'E1.2'],
      ['Guide', 'A robot in a flock that knows the way. Its messages look like all others.', 'E1.2'],
      ['Consensus', 'Agreement on one value by repeated averaging with neighbours, without a centre.', 'E1.2'],
      ['Step size', 'How far a value moves towards the neighbours in one round. If it is too large, the values swing.', 'E1.2'],
      ['Offset', 'The place of a robot in a formation, seen from the common point.', 'E1.2'],
      ['Stigmergy', 'Communication by traces: one robot changes the surroundings, others react to the change.', 'E1.2'],
      ['Assignment', 'Who gets which place or job, so that the total cost is as small as possible.', 'E1.2'],
      ['Frontier', 'A place where the known part of a map ends and the unknown part begins.', 'E1.5'],
      ['Match', 'A suggestion of a program that two robots have seen the same place.', 'E1.5'],
      ['Fingerprint of a place', 'A short list of numbers, made from a picture by a neural network. Similar places have similar numbers.', 'E1.5'],
      ['Double counting', 'The same measurement is used twice, as if it were two. The team becomes too sure.', 'E1.5'],
      ['Correlated errors', 'Errors that go together, for example because all robots use the same wrong map. They do not cancel.', 'E1.5'],
      ['Reward', 'One number after each step. It says how good the step was.', 'E1.7'],
      ['Reinforcement learning', 'Learning by trying: what brought more reward is tried more often.', 'E1.7'],
      ['Policy', 'The rule that says what to do in every state.', 'E1.7'],
      ['Convention', 'A custom that works because all follow it. Another custom would work as well.', 'E1.7'],
      ['Joint action', 'The actions of all robots in one step, taken together as one choice.', 'E1.7'],
      ['CTDE', 'Centralised training, decentralised execution: a coach that sees everything helps in training, each robot works alone.', 'E1.7'],
    ],
    `WORDS OF THIS LECTURE
For reading at home, or as a quiz: one student reads the explanation, the others say the word.

The same words with the same explanations are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Books and overviews', ids: [['albrecht2024', 'Free book about teams that learn'], ['olfatisaber2007', 'The best first article on consensus']] },
      { head: 'With or without a boss', ids: ['garciamolina1982', 'ongaro2014', 'waibel2017', 'guinness2026b', 'guinness2026', 'demers1987'] },
      { head: 'Swarms and formations', ids: ['reynolds1987', 'couzin2005', 'ballerini2008', 'rubenstein2014', 'vasarhelyi2018', 'leblanc2013', 'ploeg2014', 'goss1989', 'dorigo1996'] },
      { head: 'One map for all', ids: ['yamauchi1997', 'burgard2005', 'amdahl1967', 'mangelson2018', 'tian2023'] },
      { head: 'Learning together', ids: ['strathern1997', 'agaskar2025', 'amazon2025', 'zheng2026', 'haarnoja2024'] },
      {
        head: 'Go deeper',
        ids: ['olfatisaber2004', 'ren2005', 'moreau2005', 'jadbabaie2003', 'xiao2004', 'xiao2005', 'kempe2003', 'lamport1982', 'gupta1999', 'gupta2000', 'seiler2004', 'oh2015', 'turpin2014',
          'julier1997', 'hurley2002', 'battistelli2014', 'choudhary2017', 'bahr2009', 'tian2021', 'lajoie2024',
          'watkins1992', 'tan1993', 'bernstein2002', 'lowe2017', 'yu2022', 'sunehag2017', 'rashid2018', 'foerster2018', 'wolpert2001', 'stone2010', 'shapley1953', 'hu2020', 'strouse2021'],
      },
      { head: 'Robot models, programs, icons', ids: [['menagerie', 'Drones on the title picture: Skydio X2, licence Apache 2.0'], 'tabler'], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures and animations were drawn, simulated or rendered by us',
          'All numbers without a source come from our own programs. The assumptions are in the notes of each slide',
          'The numbers of the flock were measured in Webots R2027a with ten different starts for each setting',
        ],
      },
    ],
    `SOURCES
Figures and animations not listed here were drawn, simulated or rendered for this course.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).

The calculations can be repeated with the programs in the folder E1: E1_part1_numbers.py, E1_part1_mowing_team.py, E1_part1_exploration_offices.py, E1_part1_corridor_learning.py and E1_part1_measure_exercise.py.`,
  );
};
