// D1, part 2: D1.3 (who chooses the grasp), D1.7 (what is still hard). Loaded by D1_part2_deck.js
module.exports = async (H, M, N) => {
  const { D, pres, X, A, G, S, md, src, opener, lines, big, box, rows, fig, formula, HX, cites } = H;
  const p0 = (v) => Math.round(100 * v);
  // horizontal bars with a name, a value and a remark. list: [name, value, text, colour, remark]
  const bars = (s, list, x, y, w, o = {}) => {
    const h = o.h || 0.62,
      nw = o.name || 2.4,
      rw = o.remark ?? 1.3,
      full = w - nw - rw - 0.95;
    list.forEach((r, i) => {
      const Y = y + i * (h + (o.gap ?? 0.16));
      D.txt(s, r[0], { x, y: Y, w: nw - 0.1, h, fontSize: o.fs || 16, valign: 'middle', bold: !!o.bold });
      s.addShape(S.rect, { x: x + nw, y: Y + h * 0.12, w: (full * r[1]) / (o.max || 100), h: h * 0.76, fill: { color: r[3] }, line: { type: 'none' }, objectName: 'Bar ' + r[0] });
      D.txt(s, r[2], { x: x + nw + (full * r[1]) / (o.max || 100) + 0.08, y: Y, w: 0.95, h, fontSize: o.fs || 16, bold: true, color: r[3], valign: 'middle' });
      if (r[4]) D.txt(s, r[4], { x: x + w - rw, y: Y, w: rw, h, fontSize: 15, valign: 'middle', align: 'right' });
    });
  };
  let s;
  // ════════════════════════════════════════════════ D1.3
  D.section('D1.3 Who chooses the grasp', 'D1.3');
  s = opener(
    'D1.3',
    'Know it, or grab it?',
    ['One way: find out what the thing is and how it lies. Another way: do not ask what it is, and look for a good place for two fingers.'],
    'About 50 minutes',
    `TOPIC OPENER (1 min)
The animation shows both answers for the same cup. First three arrows: the place and the turn of the cup. This is its pose. Then a crowd of forks: possible grasps with marks, without any idea that this is a cup.

Ask: “Which way do you use when you take your phone out of your bag without looking?” Most people grab. “And when you put a key into a lock?” Then you must know how the key lies in your hand.`,
  );
  await D.fit(s, G + 'D1_part2_slide12_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a cup, first with the three axes of its pose, then with many possible grasps');

  s = D.slide(
    'Text top',
    'Remember the grasp, or look for one',
    ['Both ways are in daily use. They need different things, and they fail in different ways.'],
    `TWO WAYS (3 min)
Go through the table line by line with one example for each column.

REMEMBER: a person decides once, on the computer, where this thing is held. The robot has to find the pose. After the grasp the robot knows how the thing lies in the hand, so it can put a gear on a shaft.

LOOK FOR ONE: a program gives marks to many grasps on the points in front of the camera, as in D1.2. It works for things that it has never seen. For “take it out of the box and drop it on the belt” nobody needs to know more.

THE COST IS AT DIFFERENT PLACES: the first way needs a model of every single object. The second way needs a good program for the marks, once.

MIXED FORMS are common: grab first, then hold the thing in front of a camera, find out how it lies in the hand, and put it down properly.`,
  );
  D.table(
    s,
    [
      ['', 'Remember the grasp', 'Look for a grasp'],
      ['**It needs**', 'a model of the thing, or pictures of it', 'the points in front of the camera'],
      ['**It finds**', 'the pose: place and turn', 'many grasps, each with a mark'],
      ['**After the grasp**', 'it knows how the thing lies in the hand', 'it does not know this'],
      ['**It fails when**', 'the thing is new, or looks the same from two sides', 'the job needs one certain place'],
    ],
    { x: 0.6, y: 2.1, w: 12.13, colW: [2.4, 4.9, 4.83], fs: 17.5, rowH: [0.5, 0.78, 0.78, 0.78, 0.78] },
  );
  D.txt(s, 'We look at the first way with the cup, then at the second way with a network.', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Text left',
    'Teach the grasp once',
    [
      'If the robot knows the pose of the cup, it does not have to search for a grasp.',
      'Somebody stores one good grasp **as seen from the cup**: “on the axis of the handle, 76 mm from the middle”. This never changes.',
      'Now the cup may stand anywhere, turned in any way. The hand keeps its place relative to the cup.',
      'One can store ten grasps and use one that the arm can reach.',
    ],
    `ONE STORED GRASP (3 min)
The cup drives around on the table and turns. The hand keeps its place relative to the cup. The transformation from the cup to the hand (green arrow) is constant, everything else changes.

This is the chain of frames from A2.1 and part 1: from the base to the cup (measured), from the cup to the grasp (stored).

A FREQUENT ERROR: the frame of the CAD model does not lie where one believes. It may lie at a corner of the thing. And some models use millimetres while the program expects metres. If the hand wants to go 1,000 times too far, look at the units.

SYMMETRY: a can looks the same after every turn. Then one stored grasp becomes a whole circle of grasps, and the robot may choose the one that is easiest to reach.

MARKS FOR JOBS: some stored grasps can carry a note: “for pouring”, “for handing over”.`,
  );
  await D.fit(s, G + 'D1_part2_slide14_topic3_follow.gif', 5.7, 1.35, 7.03, 4.15, 'Animation: a cup moves and turns on a table, and a gripper keeps the same place relative to the cup');
  formula(s, 'D1_part2_new_chain', '[[a|wanted]] = [[s|measured]] × [[t|stored]]', 5.7, 5.62, 7.03, 0.98, { fs: 23, split: 4.0, size: 16 });

  s = D.slide(
    'Text left',
    'One grasp in numbers',
    [
      '**Measured:** the cup stands at (400, 100) mm. It is turned by 90°, so its x axis, the axis of the handle, points along the y axis of the base.',
      '**Stored:** the grasp is 76 mm from the middle of the cup, on its x axis.',
      '**Wanted:** 76 mm along y. So the hand goes to (400, 176).',
      'If the turn is measured 5° wrong, the hand misses the handle by 6.6 mm.',
    ],
    `CALCULATE ONE GRASP (4 min)
Let the students do it on paper: cup at (400, 100), turned by 90 degrees. Where is a point 76 mm in front of the handle side?

THE STEP IN THE MIDDLE: a turn by 90 degrees moves the point (76, 0) to (0, 76). In general (A2.1): x' = x cos a - y sin a, y' = x sin a + y cos a.

NOW WITH 0 DEGREES: the grasp is at (476, 100). WITH 180 DEGREES: at (324, 100).

THE ERROR OF THE TURN: 76 mm times 5 degrees in radians (0.087) = 6.6 mm. So for grasps far from the middle of the thing, the turn matters as much as the place. A grasp at the middle of the cup would not notice an error of the turn.

The hand must turn too: its closing direction is stored in the frame of the cup in the same way.`,
  );
  await D.fit(s, A + 'D1_part2_topic3_chain.png', 5.7, 1.35, 7.03, 3.74, 'Map from above in millimetres: base of the arm at (0, 0), cup at (400, 100) turned by 90 degrees, grasp at the handle at (400, 176)');
  formula(s, 'D1_part2_new_point', '[[s|the cup]] plus [[t|the turned grasp]] gives [[a|the target]]', 5.7, 5.25, 7.03, 1.3, { fs: 19, split: 4.4, size: 16 });

  s = D.slide(
    'Text left',
    'Guess, draw, compare',
    [
      'How does a program find the pose in a picture?',
      '**Guess** a pose. **Draw** the model in this pose. **Compare** the drawing with the picture. Then change the guess a little and keep what is better.',
      'Our program starts with 504 guesses from all directions. It keeps twelve good ones that differ, and improves each of them in 26 rounds.',
      'Some find the right pose. Others stop at a wrong one: the body of the cup fits, but the handle is on the wrong side.',
    ],
    `RENDER AND COMPARE (4 min)
This is our own small program without any network. Left: the measured picture. Right: twelve guesses, chosen so that any two differ by at least 25 degrees. The bar shows the mean difference of the distances; it is green below 2 mm.

TWO DIFFERENT NUMBERS: the 1.8 mm compare two pictures. They are not the error of the place. The program can calculate them without knowing the truth. In a simulation we also know the true pose: here the place is 0.3 mm wrong and the turn 2 degrees.

504 = 42 directions of view times 12 turns of the picture. FoundationPose, two slides later, starts with the same number.

THE WRONG POSE is a local minimum, the wrong valley of ICP from part 1. So one needs both: many different starts, and a comparison at the end.

WHAT A NETWORK CHANGES: our program improves a guess by small random changes. A network looks at the drawing and at the picture and says at once: “turn it 8 degrees to the left”. A second network compares the results.

The technical name is render and compare. Ask: “What happens if the handle is hidden behind the cup?” The next slide has the answer.`,
  );
  await fig(s, G + 'D1_part2_slide15_topic3_rc.gif', 'Animation: twelve drawn guesses of a cup become more and more similar to the measured picture', {
    key: '504 starts, 12 kept, 26 rounds. The best drawing differs from the picture by **1.8 mm** on average, and its turn is **2°** wrong.',
    src: 'Own simulation with depth pictures, no network. Same idea: ' + cites('wen2024'),
  });

  s = D.slide(
    'Text left',
    'A hundred random views',
    [
      'One example proves little. So we repeated it with 100 random views of the cup.',
      'In **87** of them the turn was right within 5°, typically within half a degree.',
      'In **7** the handle was completely hidden behind the cup. The wrong drawing fits as well as the right one. **No program can know the turn from this picture.**',
      'In **6** the search got stuck, although the handle was visible. Here the drawing does not fit well, so the program can notice it.',
    ],
    `100 VIEWS (3 min)
HOW THE TWO KINDS OF FAILURE DIFFER
Hidden handle: the mean difference is 0.75 to 0.87 mm. In the right cases it is about 1.0 mm. So the number says “very good”, and the pose is up to 49 degrees wrong. A good program reports “I do not know this turn”. The robot can move the camera, or use a grasp that works for every turn, for example at the rim.
Stuck: the difference is 2.4 to 6.4 mm. A limit at 2 mm finds all six. Then one starts again with other guesses. One right case also had more than 2 mm.

In 10 of the 100 views the handle was hidden. In 3 of them the program was right by luck.

This is the same rule as in part 1: the remaining difference shows that a search got stuck. It does not show what the camera cannot see.

Noise of the camera here: 0.8 mm. Real cameras are worse.`,
  );
  [
    ['87', 'right within 5°', 'the drawing fits', X.OK],
    ['7', 'handle hidden', 'fits too: more views are needed', X.A],
    ['6', 'search got stuck', 'does not fit: start again', 'B87503'],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.65;
    D.card(s, 5.7, y, 7.03, 1.48);
    D.txt(s, r[0], { x: 5.95, y, w: 1.5, h: 1.48, fontSize: 48, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[1], { x: 7.6, y: y + 0.25, w: 4.9, h: 0.5, fontSize: 21, bold: true });
    D.txt(s, r[2], { x: 7.6, y: y + 0.76, w: 4.9, h: 0.45, fontSize: 17, color: X.G });
  });
  src(s, 'Own simulation: 100 random views of the cup, 504 starts each, noise 0.8 mm', 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'A network that compares: FoundationPose',
    [
      'Older networks for poses had to be trained for **each single object**. **FoundationPose** needs no new training for a new thing.',
      'You give it a 3D model, or about 16 pictures of the thing.',
      'It works like our small program: 504 starts, 5 rounds of improvement with a network, then a second network compares.',
      'Another program must first say **where** in the picture the thing is (part 1, D1.6).',
    ],
    `FOUNDATIONPOSE (3 min)
Statements of the authors (NVIDIA, CVPR 2024), measured on an RTX 3090 graphics card: 1.3 seconds for the first pose of one thing, about 32 pictures per second when it follows a moving thing. When it follows, the last pose is the start, so it needs one guess and not 504.

TRAINING: 1.2 million artificial pictures. In a simulator the true pose is known without measuring. The surfaces were changed again and again, so that the network does not learn the look of certain things. This is domain randomisation (C2.3).

STATE OF DECEMBER 2026: it is part of Isaac ROS 5.2. The maker recommends a graphics card with at least 8 GB.

WEAK POINTS that the authors name: things with little texture that are mostly hidden and have few edges. And everything that has no fixed shape: a towel has no pose (D1.7).

LICENCES are on a slide at the end of D1.3.`,
  );
  [
    ['504', 'start guesses: 42 directions × 12 turns', X.A],
    ['1.3 s', 'for the first pose of one thing', X.T],
    ['32 per second', 'when it follows a moving thing', X.S],
    ['1.2 million', 'artificial pictures for the training', X.INK],
  ].forEach((r, i) => big(s, 5.7 + (i % 2) * 3.63, 1.35 + Math.floor(i / 2) * 1.72, 3.4, r[0], r[1], r[2], 1.55));
  [
    ['Where is it?', X.G],
    ['504 guesses', X.A],
    ['Improve, 5 ×', X.T],
    ['Compare', X.OK],
  ].forEach((r, i) => {
    const x = 5.7 + i * 1.82;
    box(s, r[0], '', x, 5.0, 1.57, 0.95, r[1], { fs: 15 });
    if (i < 3) D.line(s, x + 1.58, 5.475, x + 1.81, 5.475, { color: X.INK, w: 2.25, arrow: true });
  });
  src(s, 'Statements of the authors, measured on an RTX 3090: ' + cites('wen2024'), 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'How good are programs for poses?',
    [
      'In the **BOP Challenge**, many teams test their programs on the same pictures. 100 points would be perfect.',
      'For things that a program has never seen, the best result of 2024 was 82 points. For things from the training, 86 points were reached in 2023.',
      'Look at the time too. The best program for new things needed 25 seconds for one picture: too long for most robots. Another one needed 0.8 seconds.',
    ],
    `A BENCHMARK (3 min)
BOP means Benchmark for 6D Object Pose. The points are an average: how often is the pose right, for several limits from strict to loose (D1.G15).

HOW TO READ SUCH A LIST: the first line wins the competition. For a robot that packs 600 parts per hour, 6 seconds are left for everything, with the movement. So the third line may be the better choice.

FoundationPose stands here with 29.3 seconds per picture. This is the time for all things in a picture, in the version that was sent to the competition. Do not compare it with the 1.3 seconds per object of the paper.

ANOTHER STEP comes before the pose: finding the thing in the picture. It has its own points (average precision), so do not compare them with the points for poses. Within this step: 52 points for new things in 2024, 80 for known things in 2023. The gap between new and known things is larger here, 28 points against 4. If this step fails, the best pose program does not help.

State: the report on the 2024 round, published in 2025. It names GPose2023 as the best program for known things; it is from the round of 2023.`,
  );
  D.txt(s, 'Points of 100', { x: 8.75, y: 1.35, w: 2.5, h: 0.35, fontSize: 15, bold: true, color: X.G });
  D.txt(s, 'Time per picture', { x: 10.9, y: 1.35, w: 1.83, h: 0.35, fontSize: 15, bold: true, color: X.G, align: 'right' });
  bars(
    s,
    [
      ['**Known things**\nGPose2023 (2023)', 85.6, '86', X.G, '2.7 s'],
      ['**New things**\nFreeZeV2.1 (best)', 82.1, '82', X.T, '24.9 s'],
      ['**New things**\nfast (Co-op)', 75.9, '76', X.T, '0.8 s'],
      ['**New things**\nFoundationPose', 73.4, '73', X.T, '29.3 s'],
    ],
    5.7,
    1.8,
    7.03,
    { h: 0.78, gap: 0.14, name: 2.3, remark: 1.15 },
  );
  D.card(s, 5.7, 5.6, 7.03, 0.85);
  D.txt(s, '**Finding** the thing in the picture has its own points: 52 for new things, 80 for known things. Here the gap is larger.', { x: 5.95, y: 5.6, w: 6.55, h: 0.85, fontSize: 17, valign: 'middle' });
  src(s, 'Report on the 2024 round, rounded: ' + cites('nguyen2025'), 5.7, 6.55, 7.03);
  D.deeper(s, 'D1.G15', 'Scores for poses');

  s = D.slide(
    'Text left',
    'Let a simulation test the grasps',
    [
      'Now the second way: look for a grasp on a thing without a stored one. Who gives the marks?',
      'In D1.2 a **formula** did it. A formula knows only what we wrote into it.',
      'A **test** in simulation sees more: a hand closes on the thing and shakes it. If the thing is still there, the grasp gets the mark “good”.',
      'One big collection has 17.7 million grasps on 8,872 things, all tested by shaking.',
    ],
    `THE SHAKING TEST (3 min)
The animation shows the first twelve random grasps of the next slide. Five bottles stay, seven are lost.

HOW OUR TEST WORKS: the hand is open 85 mm. Starts at which a finger would already touch the bottle are thrown away. For the closing, gravity is off, a motor pulls each finger with 16 N, and the movement of the bottle is braked, so that the first touch does not throw it away. After 0.6 seconds gravity comes on, by the clock. At this moment both pads touched the bottle in 399 of our 400 grasps, with 14.7 to 16 N, and the fingers stood still; the last one missed it and was lost. Then the hand shakes for 1.4 seconds. “Held” means: at the end both fingers still touch the bottle, and it moved less than 20 mm and turned less than 25 degrees in the hand. These limits are our choice.

OTHER COLLECTIONS HAVE OTHER RULES: ACRONYM (2021) closes the hand, moves it up and down and then turns it, without gravity. So “good” does not mean exactly the same everywhere.

WHY A SIMULATION? To test 17.7 million grasps with a real arm, at 10 seconds each, would take more than five years without a break. In simulation thousands of hands work at the same time (C2).

WHAT THE SIMULATION TESTS: the numbers that we gave it. The real friction, soft things and the real middle of the weight can be different. The hammer showed that simulated contact is a model too.

Ask: “What would you shake to test your own grasp?” People do this: they lift a heavy bag a little before they carry it.`,
  );
  await fig(s, G + 'D1_part2_slide18_topic3_shake.gif', 'Animation: twelve hands try random grasps on a bottle and shake it. Seven bottles are lost, five stay', {
    key: 'What stays in the hand gets the mark “good”.',
    src: 'Own simulation (MuJoCo). Collection: ' + cites('eppner2021'),
  });

  s = D.slide(
    'Text left',
    'Formula and test do not always agree',
    [
      'We asked both about 400 random grasps on the bottle.',
      '**Inside the cone**, 88 of 96 held. The other 8 had a long arm to the heavy middle.',
      '**Outside the cone**, 105 of 304 held as well. The closing pads turn the bottle, and then it often lies better.',
      'The formula is fast. The test is slower, but it finds more good grasps.',
    ],
    `TWO JUDGES (3 min)
400 random grasps on the round side of the bottle, friction 0.45, so the cone goes 24 degrees to each side. A motor pulls each finger with 16 N.

WHAT THE FORMULA LOOKS AT: one line between the middles of the two pads. For this line it calculates how crooked the fingers press.

THE EIGHT LOST ONES had arms of 34 to 49 mm and slid 26 to 40 mm. With both marks, cone and arm below 25 mm, all 51 grasps held. This is no proof: with 51 of 51 the true share can still be 94% (lower limit, 95% confidence, C2.G19). The hammer showed the same: both marks are needed.

THE 105: a pad is not a point. It is 20 mm wide and 28 mm high, and the bottle touches it first beside its middle. Then the closing pads turn the bottle, by typically 20 degrees, until it lies better between them. By angle: 74 of 80 held between 20 and 30 degrees, 62 of 85 between 30 and 40, 2 of 52 between 40 and 50, none of 123 above 50.

IS THIS GOOD? It depends. The thing moved in the hand. For “drop it in the box” this does not matter. For “put the bottle on its label side” it does: the robot does not know any more how the bottle lies in the hand.

A network that learns from the test can use such grasps. A network that learns from the formula never proposes them.`,
  );
  {
    const c = M.shake.cone;
    D.table(
      s,
      [
        ['Friction cone says', 'Held', 'Lost', 'Share held'],
        ['**inside**, 96 grasps', { t: '[[k|' + c.good_held + ']]' }, { t: '[[a|' + c.good_lost + ']]' }, '**' + p0(c.good_held / 96) + '%**'],
        ['**outside**, 304 grasps', { t: '[[k|' + c.bad_held + ']]' }, { t: '[[a|' + c.bad_lost + ']]' }, '**' + p0(c.bad_held / 304) + '%**'],
      ],
      { x: 5.7, y: 1.4, w: 7.03, colW: [2.8, 1.25, 1.25, 1.73], fs: 18, rowH: [0.55, 0.85, 0.85], align: ['left', 'center', 'center', 'center'] },
    );
  }
  D.card(s, 5.7, 4.0, 7.03, 2.2);
  D.txt(s, ['**Two marks together:** inside the cone, and less than 25 mm from the heavy middle.', 'All 51 grasps of this kind held.'], { x: 5.95, y: 4.05, w: 6.55, h: 2.1, fontSize: 19, valign: 'middle', paraSpaceAfter: 8 });
  src(s, '“Held”: moved less than 20 mm, turned less than 25°. Own simulation, friction 0.45', 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'From marks to a network',
    [
      'A **neural network** can learn to give the marks. It needs examples: a picture between two fingers, the opening, and the mark “good” or “bad”.',
      'We made a small one for flat shapes. “Good” means: less than 24° crooked, arm below 25 mm, room above 5 mm. So we can check every answer.',
      'Then it looks at 60 grasps on a **new** shape and chooses one. A random choice is good in 24% of the cases.',
      '**Predict:** how many examples does it need to be right in 8 of 10 cases? 400, 4,000 or 40,000?',
    ],
    `PREDICT FIRST (3 min)
The four pictures show what the network gets: 25 times 17 pixels around the hand, always turned so that the fingers are left and right, and the width of the opening. “mark” is the answer of the network after 40,000 examples, between 0 and 1. “formula” is the truth in this small world: good means less than 24 degrees crooked, less than 25 mm from the heavy middle, more than 5 mm to the next corner.

WHAT THE NETWORK DOES NOT GET: the angle, the arm and the room. It gets only the pixels and the width. It has to find out what matters.

THE RULE HERE IS A YES/NO RULE with three limits. The marks in D1.2 were a sum. So the network learns “good or bad”, not the sum.

WHY A NETWORK IF WE KNOW THE RULE? To see how such learning works, with a known truth. In a real job one uses a network when nobody can write the rule, or when the camera does not see all that the rule needs. One thing no network can see: two hammers with the same outline, one with a steel head and one with a plastic head, look the same, but their heavy middles differ.

HOW IT LEARNS is the topic of D0: many numbers inside the network are changed a little after each example, so that the answer comes closer to the given mark.

A CORNER is a corner of a box or triangle, or a place where two parts of the shape meet. The points of a round edge are no corners.

Write the guesses of the class on the board: 400, 4,000 or 40,000.`,
  );
  await fig(s, A + 'D1_part2_topic3_net.png', 'Four examples: a pixel picture of the shape between two fingers, the mark of the network (0.83, 0.00, 1.00, 0.00) and the answer of the rule (good, bad, good, bad)', {
    key: 'It gets only pixels and the width. It must find out by itself that the angle and the arm matter.',
    src: 'Own small network with two hidden layers of 64 numbers',
  });

  s = D.slide(
    'Text left',
    'More examples, better choice',
    [
      'About **40,000 examples** are needed for 8 of 10.',
      'With 30 examples the result depends on luck: between 21% and 58%.',
      'After that, each tenfold number of examples brings about ten points more. From 1,000 to 10,000 it goes from 62% to 73%.',
      'This is why the big networks learn from millions of simulated grasps.',
    ],
    `LEARNING CURVE (2 min)
Ten trainings for each number of examples, each with other examples and another start. The test: 300 new shapes with 60 grasps each. Only shapes with at least one good grasp among the 60 count. 12 others had none: there every choice is wrong. If one counts them too, the last number is 77% and not 80%, and the random choice 23% and not 24%.

With 40,000 examples all ten trainings see the same examples, in another order and with another start.

mean (worst to best training): 30 examples 41% (21 to 58), 100: 50% (34 to 58), 300: 57% (54 to 60), 1,000: 62% (57 to 66), 3,000: 69% (65 to 72), 10,000: 73% (70 to 76), 40,000: 80% (77 to 82).

WHERE ARE THE LAST 20%? One reason: a pixel of the picture is 6 mm wide, and the rule asks whether the next corner is nearer than 5 mm. So the network cannot see it exactly.

The horizontal axis is not even: each step is about three times more examples. This is common for learning curves, because the last points are the expensive ones.

DO NOT TRUST ONE TRAINING: if somebody shows you one result with few examples, ask how often it was repeated.`,
  );
  {
    const k = ['30', '100', '300', '1000', '3000', '10000', '40000'],
      L = M.learn;
    s.addChart(
      pres.charts.LINE,
      [
        ['best of ten', 'high', 'high'],
        ['mean', 'mean', 'mean'],
        ['worst of ten', 'low', 'low'],
      ].map((q) => ({ name: q[0], labels: k.map((v) => (+v).toLocaleString('en-US')), values: k.map((v) => +(100 * L[v][q[1]]).toFixed(1)) })),
      {
        x: 5.7, y: 1.35, w: 7.03, h: 4.3, chartColors: ['A9B8C2', HX.t, 'A9B8C2'], lineSize: 3, lineDataSymbolSize: 7, ...D.chartFonts, catAxisLabelFontSize: 13, valAxisLabelFontSize: 13,
        valAxisMinVal: 0, valAxisMaxVal: 100, valAxisMajorUnit: 25, showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK, showCatAxisTitle: true, catAxisTitle: 'Number of examples', catAxisTitleFontSize: 13,
        catAxisTitleColor: X.G, showTitle: true, title: 'Good grasp on a new shape, percent', titleFontSize: 15, titleColor: X.INK, objectName: 'Learning curve',
        altText: 'Line chart: good choices on new shapes rise from 41 percent with 30 examples to 80 percent with 40,000; the spread between trainings becomes smaller',
      },
    );
  }
  D.card(s, 5.7, 5.8, 7.03, 0.7);
  D.txt(s, `A random choice is good in ${p0(M.learn.random_choice)}% of the cases.`, { x: 5.95, y: 5.8, w: 6.55, h: 0.7, fontSize: 17, valign: 'middle' });
  src(s, 'Own calculation: ten trainings for each number, 300 new shapes with at least one good grasp among 60 guesses', 5.7, 6.58, 7.03);
  D.deeper(s, 'D1.G16', 'Training and tests');

  s = D.slide(
    'Text left',
    'It knows what it has seen',
    [
      'We trained one network with **round** shapes only, and one with **straight-sided** shapes only. Both had 10,000 examples.',
      'Then both chose grasps on new shapes of both kinds.',
      'The network that saw round shapes is good at round ones: 82%. On straight-sided shapes it reaches only 59%.',
      'Trained on both kinds, it is better balanced: 78% and 72%.',
    ],
    `WHAT THE NETWORK HAS NOT SEEN (2 min)
Five trainings for each network, 200 new shapes for each test. Mean values. A random choice is good in 24% (round) and 25% (straight) of the cases.

The network does not say “I have never seen this”. It gives a mark for everything. This is the danger with new things, new hands and new cameras. The technical name is out of distribution.

THE SECOND NETWORK is less one-sided: straight-sided shapes also teach something about round ones (70%), because a polygon with many corners looks almost round on the small picture.

WHAT TO ASK about a network that you download: which things, which hand and which camera has it seen? The next slides do this for two real networks.`,
  );
  {
    const r = M.seen;
    D.txt(s, 'New **round** shapes', { x: 5.7, y: 1.35, w: 7, h: 0.4, fontSize: 18 });
    bars(s, [['learned from round', p0(r.round.round.mean), p0(r.round.round.mean) + '%', X.OK], ['learned from straight', p0(r.straight.round.mean), p0(r.straight.round.mean) + '%', X.A], ['learned from both', p0(r.both.round.mean), p0(r.both.round.mean) + '%', X.T]], 5.7, 1.8, 7.03, { h: 0.55, gap: 0.12, name: 2.5, remark: 0 });
    D.txt(s, 'New **straight-sided** shapes', { x: 5.7, y: 4.0, w: 7, h: 0.4, fontSize: 18 });
    bars(s, [['learned from round', p0(r.round.straight.mean), p0(r.round.straight.mean) + '%', X.A], ['learned from straight', p0(r.straight.straight.mean), p0(r.straight.straight.mean) + '%', X.OK], ['learned from both', p0(r.both.straight.mean), p0(r.both.straight.mean) + '%', X.T]], 5.7, 4.45, 7.03, { h: 0.55, gap: 0.12, name: 2.5, remark: 0 });
  }
  src(s, 'Own calculation: good choices on 200 new shapes, mean of five trainings', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text top',
    'Two networks that propose grasps',
    ['Both look at points and propose grasps with marks. They learned from very different examples.'],
    `TWO REAL NETWORKS (3 min)
State of December 2026, statements of the authors.

ANYGRASP (2023, Shanghai): learned from pictures of real things on real tables. A program calculated the marks. It sees the whole scene and proposes grasps everywhere. Under 0.2 seconds for one decision on an RTX 2060 card.

GRASPGEN-X (NVIDIA, CVPR 2026; the 2025 version was called GraspGen): learned only in simulation, with the shaking test. It gets the points of one single thing, so another program must first cut the thing out (part 1). The new idea: it also gets a description of the hand, namely the space through which its fingers move. So it can work with hands that it has never seen. The 2 billion grasps are written on the page of the published model. The paper does not say that exactly this model made the results of its tests.

READ THE LAST LINE AGAIN after the slide “The same network, another test”.

THERE ARE MANY MORE. An overview with names, data and robots: Newbury and others, 2023. A classic free program: GPD. Dex-Net (2017) was one of the first to learn from millions of simulated grasps.`,
  );
  D.table(
    s,
    [
      ['', 'AnyGrasp', 'GraspGen-X'],
      ['**It looks at**', 'all points in front of the camera', 'the points of one thing'],
      ['**It learned from**', '144 real things in 268 real scenes', 'more than 8,000 things, 2 billion simulated grasps'],
      ['**Who gave the marks**', 'a formula with friction', 'a shaking test in simulation'],
      ['**Which hand**', 'two fingers, one kind of hand', 'also hands that it has never seen'],
    ],
    { x: 0.6, y: 2.1, w: 12.13, colW: [2.75, 4.5, 4.88], fs: 17.5, rowH: [0.5, 0.78, 0.78, 0.78, 0.78] },
  );
  src(s, 'State of December 2026, statements of the authors: ' + cites('fang2023', 'han2026', 'graspgenx_code'));

  s = D.slide(
    'Text left',
    'What does “93%” mean?',
    [
      'AnyGrasp was tested with over 300 things that it had not seen. **93.3%** of its grasps worked. Two people did the same job with a gripper in the hand: 93.9%.',
      'Before you believe a number, ask:',
      '- **Which things?** Tools: 82%. Packs of snacks: 100%',
      '- **Who counted?** An operator of the authors',
      '- **How many tries?** We found no number in the paper',
    ],
    `READ A SUCCESS RATE (3 min)
THE TEST, from the paper: a UR5 arm with a two-finger hand, things in a pile on a table. A grasp counts as success if the thing arrives in the other box. The 93.3% are successful tries divided by all tries. A thing that stays on the table can be tried again, so this is not the rate of first tries. Things that rolled out of the working area were pushed back by hand. The two people used a jaw with the same opening, and they were not allowed to correct a grasp after they had begun.

THE KINDS OF THINGS, robot against people: tools and hardware 81.5 against 91.4%, household things 85.5 against 94.4, toys 93.1 against 91.8, snacks 100 against 93.9, soft toys 100 against 96.6. So the mean depends on the mixture of things.

WHAT WAS LEFT OUT: the authors write that they did not collect things that are mostly transparent or black for the training.

WHY THE NUMBER OF TRIES MATTERS: 28 of 30 is also 93%, but the true rate can then be between 79 and 98%. With 280 of 300 it is between 90 and 96%, with 933 of 1,000 between 92 and 95% (B2.G25 has the formula; C2.G19 shows what a success rate proves; D2.G23 calculates how many tries a comparison needs).

THE RIGHT QUESTION is always: 93% of what?`,
  );
  {
    s.addChart(
      pres.charts.BAR,
      [
        { name: 'AnyGrasp', labels: ['Tools', 'Household', 'Toys', 'Snacks', 'Soft toys', 'All'], values: [81.5, 85.5, 93.1, 100, 100, 93.3] },
        { name: 'people with a gripper', labels: ['Tools', 'Household', 'Toys', 'Snacks', 'Soft toys', 'All'], values: [91.4, 94.4, 91.8, 93.9, 96.6, 93.9] },
      ],
      {
        x: 5.7, y: 1.35, w: 7.03, h: 3.55, barDir: 'col', chartColors: [HX.t, 'A9B8C2'], barGapWidthPct: 45, ...D.chartFonts, catAxisLabelFontSize: 14, valAxisLabelFontSize: 13, valAxisMinVal: 50, valAxisMaxVal: 100, valAxisMajorUnit: 10,
        showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK, showTitle: true, title: 'Grasps that worked, percent (axis starts at 50)', titleFontSize: 15, titleColor: X.INK, objectName: 'Success by kind of thing',
        altText: 'Bar chart, AnyGrasp against people: tools 82 and 91 percent, household 86 and 94, toys 93 and 92, snacks 100 and 94, soft toys 100 and 97, all 93 and 94',
      },
    );
    D.table(
      s,
      [
        ['If it was …', '28 of 30', '280 of 300', '933 of 1,000'],
        ['the true rate is probably', '79 to 98%', '90 to 96%', '92 to 95%'],
      ],
      { x: 5.7, y: 5.1, w: 7.03, colW: [2.53, 1.45, 1.5, 1.55], fs: 15, rowH: [0.45, 0.6], align: ['left', 'center', 'center', 'center'] },
    );
  }
  src(s, 'Statement of the authors: ' + cites('fang2023') + '. Intervals (95%, Wilson): own calculation', 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'The same network, another test',
    [
      'In 2026 another team tested AnyGrasp on their own robot. Now it reached **61%**.',
      'The hand was larger, and some things stood in a **shelf**. AnyGrasp had not learned from shelves.',
      'The network of this team reached 79% in the same test. It also learned with many hands and many things.',
      'A success rate belongs to a **test**, not only to a network. Before you buy or build, test with **your** things.',
    ],
    `ANOTHER TEST, ANOTHER NUMBER (2 min)
The test of the GraspGen-X paper: a UR10 arm with a Robotiq 2F-140 hand. 12 things alone on a table, 5 poses each, and 5 things in a full shelf, 3 poses each.

AnyGrasp: 80.0% alone, 42.9% in the shelf, 61.4% as the mean of both.
GraspGen (2025): 73.3 and 57.1, mean 65.2%.
GraspGen-X: 85.7 and 71.4, mean 79% (as printed in the paper).

BE FAIR IN BOTH DIRECTIONS: here the authors test their own network against others, on their own robot. In the AnyGrasp paper it was the other way round. The authors write themselves that the shelf is outside of what AnyGrasp was trained for.

THE NUMBER OF TRIES IS SMALL and not clear: the text describes 15 poses in the shelf, but no share of 15 tries is 42.9%, 57.1% or 71.4%. So we do not know how these rates were calculated. With so few tries, one success more or less changes the rate by many points. The paper gives no intervals.

Ask: “How would you compare two networks for our breakfast table?” The same things, the same poses, the same hand, many tries, and somebody who counts without knowing which network it was.`,
  );
  bars(
    s,
    [
      ['**AnyGrasp**\nits own authors, things on a table', 93.3, '93%', X.T],
      ['**AnyGrasp**\nanother team, table and shelf', 61.4, '61%', X.A],
      ['**GraspGen-X**\nits own authors, same table and shelf', 79.0, '79%', X.S],
    ],
    5.7,
    1.5,
    7.03,
    { h: 1.05, gap: 0.3, name: 3.0, remark: 0 },
  );
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.txt(s, '93% of **what**, where, with which hand?', { x: 5.95, y: 5.5, w: 6.55, h: 0.85, fontSize: 19, valign: 'middle' });
  src(s, 'Statements of the authors: ' + cites('fang2023', 'han2026'), 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Nine hundred tries, sixty failures',
    [
      'AnyGrasp reaches more than 900 picks per hour. If a robot tries 900 grasps and 93.3% of them work, **about 60 fail in every hour**. That is one per minute.',
      'So a robot needs a plan for a failed grasp: check the hand, look again, take another grasp.',
      'If the second try works as often as the first, only about **4** of the 900 things are left.',
      'But this is not certain. If the same grasp fails for the same reason, a second try does not help.',
    ],
    `FAILURES AND SECOND TRIES (2 min)
THE CALCULATION: 900 times (1 - 0.933) = 60. Then 60 times 0.067 = 4. These are mean values.
SECOND TRIES NEED TIME TOO: 900 things then need 960 tries, so one hour and four minutes.
The 900 is a round number for this example. The paper reports “over 900 mean picks per hour” for the robot, and 1,000 to 1,200 for people.

TWO DIFFERENT QUESTIONS: is the thing in the hand, and did it arrive? For the first: the fingers close completely if the hand is empty, or the wrist feels no weight. For the second: a light barrier or a camera at the target. A thing can be lost on the way. D2 shows a robot that only looked as if it had grasped: one check is not enough.

WHAT TO CHANGE FOR THE SECOND TRY: another grasp from the list, a new picture, another direction. The same grasp again is the worst choice.

HOW OFTEN MAY IT FAIL? In a parcel centre a dropped parcel costs some seconds. A robot that carries a glass of hot tea is something else. The job decides, not the network.

D1.G17 calculates what happens if some things can never be held.`,
  );
  big(s, 5.7, 1.4, 7.03, 'about 60 of 900', 'fail at the first try, one per minute', X.A, 1.35);
  big(s, 5.7, 2.95, 7.03, 'about 4 of 900', 'are left after a second try, if it works as often as the first', X.OK, 1.35);
  D.card(s, 5.7, 4.6, 7.03, 1.0);
  D.eq(s, 'D1_part2_new_drops', 5.85, 4.62, { fs: 24, w: 6.7, h: 0.96 });
  src(s, 'Speed and rate: statement of the authors, ' + cites('fang2023') + '. The rest: own calculation', 5.7, 5.8, 7.03);
  D.deeper(s, 'D1.G17', 'Second tries');

  s = D.slide(
    'Text top',
    'May I use it?',
    ['“It is on GitHub” does not mean “I may use it for everything”. The **program** and the trained **weights** can have different licences.'],
    `LICENCES (1 min)
State of December 2026, read in the repositories. This is information, not legal advice. Read the licence yourself on the day when you start, and ask a lawyer before you sell something.

WEIGHTS are the numbers that the network has learned. Without them the program is empty.

ANYGRASP: the authors give out a finished library, not the source. Each computer must be registered with the authors through a form. The pages of the project say nothing about the terms for the weights: ask the authors.
GRASPGEN-X: free program; the weights have a licence of NVIDIA with its own rules.
FOUNDATIONPOSE: the research version may be used for research and evaluation only. The version in Isaac ROS has a free program package, but the model files come with their own licence contract.
GPD: older, with a short free licence (BSD). The files of the network lie in the same folder; the licence does not mention them.

D4 has more about licences.`,
  );
  D.table(
    s,
    [
      ['Name', 'Program', 'Weights'],
      ['**AnyGrasp**', 'closed library, registration needed', 'terms not stated: ask the authors'],
      ['**GraspGen-X**', 'Apache 2.0', 'NVIDIA Open Model License'],
      ['**FoundationPose** (research)', 'research and evaluation only', 'research and evaluation only'],
      ['**FoundationPose** (Isaac ROS)', 'Apache 2.0', 'its own licence contract'],
      ['**GPD** (older)', 'BSD 2-Clause', 'in the same package, not mentioned'],
    ],
    { x: 0.6, y: 2.1, w: 12.13, colW: [4.0, 4.0, 4.13], fs: 17, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  src(s, 'Licence files of the five projects, read on 27 December 2026 (addresses: Sources, 2 of 3). No legal advice');

  s = D.slide(
    'Text top',
    'Which way for which job?',
    ['**Remember** a stored grasp, or **look for** a new one? Decide for each job, and write down your reason.'],
    `FOUR JOBS, PREDICT FIRST (1 min)
One minute alone, then compare with a neighbour. The next slide has one possible answer for each job.

A hint: ask for each job “What is the same every time?” and “Must the robot know how the thing lies in the hand?”`,
  );
  [
    ['Gears on a tray', 'Each gear must go onto a shaft of a machine.', X.DK],
    ['Mixed waste', 'Bottles, paper and food on a belt. Take out the bottles.', X.DK],
    ['Medicine boxes', 'Find the bar code of each box, then put it into a bag.', X.DK],
    ['Your own cup at home', 'Bring it, put it away, hand it over.', X.DK],
  ].forEach((r, i) => {
    const y = 2.15 + i * 1.09;
    D.card(s, 0.6, y, 12.13, 0.95);
    D.dot(s, 0.85, y + 0.2, 0.55, r[2], String.fromCharCode(65 + i), { fs: 18 });
    D.txt(s, r[0], { x: 1.65, y, w: 3.4, h: 0.95, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 5.1, y, w: 7.4, h: 0.95, fontSize: 18, valign: 'middle' });
  });

  s = D.slide(
    'Text top',
    'Four jobs: one possible answer',
    ['The reason is more important than the answer. What is the same every time, and what changes?'],
    `FOUR JOBS, THE ANSWERS (1 min)
Let the students give their reasons before you say yours.

GEARS: the robot must know how the gear lies in the hand. The shape is known and does not change. Remember.
MIXED WASTE: every thing is new, broken or dirty. Nobody has a model. Look for one.
MEDICINE BOXES: grab anywhere, because the box is simple. Then turn it in front of a camera to find the bar code. First look for one, then find the pose in the hand.
YOUR OWN CUP: one can teach a home robot three grasps for this cup, for example for drinking, for putting away and for handing over. Then it needs only the pose.

No way is the best one everywhere.

BREAK: here is a good place for a break.`,
  );
  rows(
    s,
    [
      ['A  Gears on a tray', '**Remember.** The gear must go onto a shaft, so its pose in the hand must be known.', X.A],
      ['B  Mixed waste', '**Look for one.** Every thing is new, and it only has to leave the belt.', X.T],
      ['C  Medicine boxes', '**Look for one**, then turn the box in front of a camera and find the bar code.', X.T],
      ['D  Your own cup', '**Remember** three grasps: for drinking, putting away and handing over.', X.A],
    ],
    0.6,
    2.15,
    12.13,
    0.95,
    0.14,
    3.2,
    { f1: 19, f2: 18 },
  );

  // ════════════════════════════════════════════════ D1.7
  D.section('D1.7 Heaps, glass and towels', 'D1.7');
  s = opener(
    'D1.7',
    'What is still hard?',
    ['A single cup on a table is the easy case. Now the box is full, the glass is invisible, and the towel has no shape.'],
    'About 30 minutes',
    `TOPIC OPENER (1 min)
A box full of things, as in a store or in a drawer. Ask: “Which thing would you take first, and why?” Usually one hears: one that lies on top and is free.

This topic can be left out if time is short. It needs D1.2.`,
  );
  await D.fit(s, G + 'D1_part2_slide22_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a box full of balls, boxes and capsules, seen from all sides');

  s = D.slide(
    'Text left',
    'Everything touches everything',
    [
      'In a heap, the things hide each other. And there is **no room for the fingers** beside them.',
      'We filled a box in simulation and counted: how many things can two fingers reach from above?',
      'With 3 things it is 95%. With 25 things it is only 39%.',
      'But even then about 10 things are free. The robot does not have to solve the heap. **One free thing is enough.**',
    ],
    `THE HEAP (3 min)
Our own simulation: a box of 34 by 26 cm, 40 random heaps for each number of things. For each thing, twelve directions of the hand are tested. A thing counts as reachable if both fingers find free space beside it.

IN NUMBERS: from 12 things on, the number of reachable things stays at about 8 to 10. The others wait below. In none of the 320 heaps was everything blocked. This is our simple world with smooth things; real heaps with long or bent parts can lock.

WHICH ONE FIRST? Often the highest. It lies free, and nothing lies on it.

THE CORNER: a thing that lies flat against the wall of the box has no room on one side. There, a push, another direction or a suction cup helps.

The technical name of the job is bin picking.`,
  );
  {
    const r = M.reach.by_number,
      k = Object.keys(r).map(Number).sort((a, b) => a - b);
    s.addChart(pres.charts.BAR, [{ name: 'reachable', labels: k.map(String), values: k.map((q) => p0(r[q].mean)) }], {
      x: 5.7, y: 1.35, w: 7.03, h: 4.3, barDir: 'col', chartColors: [HX.s], barGapWidthPct: 40, ...D.chartFonts, catAxisLabelFontSize: 15, showCatAxisTitle: true, catAxisTitle: 'Things in the box', catAxisTitleFontSize: 14, catAxisTitleColor: X.G,
      valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 110, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0"%"', dataLabelFontSize: 16, dataLabelFontBold: true, showLegend: false,
      showTitle: true, title: 'Things that two fingers can reach from above', titleFontSize: 15, titleColor: X.INK, objectName: 'Reachable things',
      altText: 'Bar chart: ' + k.map((q) => `${p0(r[q].mean)} percent with ${q}`).join(', ') + ' things',
    });
  }
  D.card(s, 5.7, 5.75, 7.03, 0.72);
  D.txt(s, '25 things: 39% of them are **10 things** to choose from.', { x: 5.95, y: 5.75, w: 6.55, h: 0.72, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation: 40 random heaps for each number of things', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Take the free one, then look again',
    [
      'The plan is short: take a picture, find all grasps, take the best one that is free. Then take a **new** picture.',
      'After every grasp the heap moves a little. A plan for all 14 things would be wrong after the first one.',
      'If nothing is free, the robot can make room: it pushes the heap with a finger, or it shakes the box. More about pushing comes in B3.',
    ],
    `ONE BY ONE (3 min)
The animation takes the highest thing, then again the highest. The heap is a real simulation. Look at the balls and capsules: they roll a little when a neighbour is gone. The hand is only drawn: the thing sticks to it as soon as the fingers close.

Ask: “Why do we not plan all 14 grasps in advance?” The world changes with every action. Plan, do one step, look again: the same rule helps an arm (B2) and a moving robot (C4).

DID I GET IT? The check after each grasp is part of the plan: the last box in the row.

Demonstration: put ten pens on the table, close together. Ask a student to take one from the middle with two fingers. Many people first push with one finger.`,
  );
  await D.fit(s, G + 'D1_part2_slide24_topic7_pick.gif', 5.7, 1.35, 7.03, 4.2, 'Animation: a gripper takes the highest thing out of a box, again and again, and the rest of the heap moves');
  [
    ['Look', X.S],
    ['Find grasps', X.T],
    ['Take one', X.A],
    ['Did I get it?', X.INK],
  ].forEach((r, i) => {
    const x = 5.7 + i * 1.82;
    box(s, r[0], '', x, 5.75, 1.57, 0.75, r[1], { fs: 15 });
    if (i < 3) D.line(s, x + 1.58, 6.125, x + 1.81, 6.125, { color: X.INK, w: 2.25, arrow: true });
  });

  s = D.slide(
    'Text top',
    'Fingers or suction?',
    ['Two fingers need free space on both sides. A suction cup needs one free side, but this side must be **smooth and tight**.'],
    `FINGERS OR SUCTION (2 min)
Go through the four things and ask each time: “Is there room for fingers? Is there a smooth, tight place for a cup?”

A PARCEL IN A FULL BOX: no room beside it, but a flat top. Suction.
A NET OF ORANGES: air goes through the net. Fingers.
A CAN OF THE BREAKFAST TABLE: both work. The cup can take the flat lid; two fingers can take the side if there is room.
A TOWEL: air goes through it, and it has no stiff side. Fingers that pinch a fold.

Many industrial hands have both, and a program must choose. Dex-Net 4.0 (Mahler and others, 2019) has two networks, one for each hand. Each one gives marks to the grasps of its own hand. Then a rule compares the best mark of both and takes the hand with the higher one. This works only because both marks mean the same: the chance that the grasp holds.

THE NUMBERS of a cup are in A4.7 (40 mm, 0.6 bar less pressure, 75 N). What happens if the cup does not sit above the heavy middle: D1.G13.

SAFETY: if the power fails, the pump stops. The thing can fall at once, later, or stay for a while: this depends on the valves, on a store of vacuum and on the leaks. Read it in the manual, and test it with a light thing low above the table. Nobody stands or reaches under a load.`,
  );
  D.table(
    s,
    [
      ['The thing', 'Two fingers', 'Suction cup'],
      ['**Parcel in a full box**', '[[a|no]], there is no room beside it', '[[k|yes]], on the flat top'],
      ['**Net of oranges**', '[[k|yes]]', '[[a|no]], air comes through the net'],
      ['**Can on the table**', '[[k|yes]], at the side', '[[k|yes]], on the lid'],
      ['**Towel**', '[[k|yes]], pinch a fold', '[[a|no]], air comes through the cloth'],
    ],
    { x: 0.6, y: 2.15, w: 12.13, colW: [3.5, 4.3, 4.33], fs: 18, rowH: [0.52, 0.8, 0.8, 0.8, 0.8] },
  );
  src(s, 'One network for each hand, and a rule that takes the better mark: ' + cites('mahler2019'));

  s = D.slide(
    'Text left',
    'The glass is not there',
    [
      'Left is the colour picture. Right is the depth picture: near is yellow, far is blue.',
      'The cup and the can are there. The glass is **missing**. The camera reports the table behind it, and at the edges it finds no answer at all: black holes.',
      'So the robot sees an empty table and drives its hand into the glass.',
      'Every method that needs depth points misses this glass. The colour picture still shows it.',
    ],
    `GLASS (3 min)
THE RIGHT PICTURE IS A SIMULATION: we removed the glass from the depth and added holes at the edges, where depth cameras typically fail. Real pictures differ from camera to camera.

THE SAME FAMILY of problems: mirrors, polished steel, water, clear plastic film. And very dark cloth, which sends back too little light. A kitchen is full of these things.

Ask: “How do YOU see a glass?” By bright lines at the edge, by reflections, by the bent picture of the table behind it, and because you expect a glass on a table. All this is in the COLOUR picture. So this is where solutions look.

SAFETY: glass breaks, and a robot that does not see it drives into it. Test with cups of clear plastic. A test with real glass needs safety glasses and nobody near the arm. Broken pieces are picked up only when the arm lies on a support, its power is disconnected, and this is checked.`,
  );
  await fig(s, A + 'D1_part2_slide25_topic7_glass.jpg', 'Left: a cup, a glass and a can on a table. Right: the depth picture, in which the glass is missing', {
    key: 'The camera does not say “I cannot see”. It gives a wrong distance.',
    src: 'Own simulation: we took the glass out of the depth picture. Real examples: ' + cites('sajjan2020'),
  });

  s = D.slide(
    'Text left',
    'Where does the light go?',
    [
      'Many depth cameras send out their own light and wait for it to come back (A3.2).',
      'A surface of glass sends back about 4% of light that comes straight on. One wall has two surfaces, so about 8% come back.',
      'The other 92% go through and hit the table.',
      'The camera takes the strong light from the table. It measures correctly, but it measures the **wrong thing**.',
    ],
    `THE LIGHT IN NUMBERS (3 min)
FRESNEL, straight on: the share that comes back from one surface is ((n - 1)/(n + 1)) squared. For glass with n = 1.5 this is 0.04. Two surfaces with all the light that goes back and forth between them: 7.7%, about 8%.

And the 8% go back in one direction like from a mirror. If the glass is not at a right angle to the camera, they miss it completely.

A drinking glass has two walls: about 14% are lost on the way through.

A GLASS FULL OF WATER is even harder to see from the side: between glass and water only 0.4% come back.

AT THE EDGE the light meets the glass at a flat angle. Much more is reflected there and the rest is bent. This is why one sees the edge of a glass so well, and why the depth picture has holes there.

Cameras with two eyes have the same problem in another form: both eyes see the table through the glass.`,
  );
  await fig(s, A + 'D1_part2_topic7_light.png', '100 parts of light hit one wall of glass. 4 and 4 parts come back from its two surfaces, 92 go through to the table', {
    key: 'A hole in the depth picture is a **hint**: here is something strange.',
    src: 'Own calculation, refractive index 1.5, light at a right angle',
  });

  s = D.slide(
    'Text top',
    'Four ways to a glass',
    ['No single way is always right. Good systems combine two of them.'],
    `WHAT ONE CAN DO (3 min)
1 KNOW ITS PLACE: glasses stand in a rack with fixed places. Laboratory robots work like this. This is often the cheapest way.

2 USE THE COLOUR PICTURE: a network marks the glass. Then one knows the direction, but not the distance. The bottom edge stands on the table, and the place of the table is known: this gives the distance.

3 REPAIR THE DEPTH: a network takes the colour picture and the broken depth picture and guesses the missing points. TransGraspNet (IROS 2026) is one example, for transparent things in a laboratory. Statement of the authors: 48 of 50 tries with one thing alone, 43 of 50 with several things close together. Putting the thing down is included. With 50 tries the true rates are probably 87 to 99% and 74 to 93%.

4 TOUCH: close the fingers slowly and with little force, and stop when something is there. This is slow, but it does not need any light. B3 is about touch.

ANOTHER SENSE also helps: sound comes back from glass, so an ultrasonic sensor sees it (A3.2).

Ask: “Which way would you choose for a robot in a bar?” Usually 1 and 4: the bar is built around the robot.`,
  );
  rows(
    s,
    [
      ['1  Know its place', 'Glasses stand in a rack. The robot does not need to see them.', X.OK],
      ['2  Use the colour picture', 'A network marks the glass. The bottom edge stands on the table, and this gives the distance.', X.T],
      ['3  Repair the depth', 'A network guesses the missing points. One system of 2026: 48 of 50 single things, 43 of 50 when they stand close together.', X.S],
      ['4  Touch it', 'Close slowly, with little force, and stop when something is there.', X.A],
    ],
    0.6,
    2.1,
    12.13,
    0.95,
    0.14,
    3.4,
    { f1: 19, f2: 17.5 },
  );
  src(s, 'Way 3, statement of the authors, transparent laboratory things: ' + cites('hu2026transgrasp'));

  s = D.slide(
    'Text left',
    'A towel has no pose',
    [
      'Six numbers say how a cup lies. Our simulated towel has 676 points, and each of them can be almost anywhere.',
      'Lift it at four different places, and you get four different shapes.',
      'So “find the pose, then use the stored grasp” does not work here.',
      'The question changes from “where is it?” to “**which point do I need?**” For folding, these are two neighbouring corners.',
    ],
    `CLOTH (3 min)
The towel is our own simulation: 26 by 26 points, connected with springs. The cloth does not notice when it touches itself, so the folds are a little too deep.

COUNT: 676 points times 3 = 2,028 numbers for one towel, against 6 for a cup. And most of the towel is hidden inside the folds, so no camera can see all of it.

WHAT ROBOTS LOOK FOR: features that exist in every state: a corner, an edge, a collar, a button.

Cables, bags, dough and clothes belong to the same family: deformable objects. D1.G18 shows four ways to describe them, D1.G19 a small model of a cable.

Demonstration: a jacket on a chair. Close your eyes and find the end of a sleeve. You use your hands and slide along the edge.`,
  );
  await D.fit(s, G + 'D1_part2_slide27_topic7_cloth.gif', 5.7, 1.35, 7.03, 3.3, 'Animation: a towel is lifted at four different places and takes a different shape each time');
  [
    ['6 numbers', 'for a cup', X.S],
    ['2,028 numbers', 'for the towel in our simulation', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 3.63, 4.85, 3.4, r[0], r[1], r[2], 1.35));
  src(s, 'Own simulation: 26 × 26 points, 3 numbers each', 5.7, 6.4, 7.03);
  D.deeper(s, 'D1.G18', 'Describe a towel');

  s = D.slide(
    'Text left',
    'Step by step to a known shape',
    [
      'A robot does not have to understand the whole towel. It brings the towel into a **known shape** first.',
      'Hold it anywhere and let it hang. The lowest point is often a corner. Take this one with the other hand, and look for the next corner.',
      'In 2010 a robot folded 50 of 50 towels. It turned the hanging towel in front of cameras until it found a corner: about **25 minutes** for each towel.',
      'In 2022 another robot folded clothes in **less than 2 minutes**.',
    ],
    `FROM A HEAP TO A FOLDED TOWEL (3 min)
Gravity does a part of the work: whatever the towel looked like before, it hangs down from the hand.

THE LOWEST POINT is a simple rule of thumb, and often it is a corner.

2010, Berkeley (Maitin-Shepard and others) did more than this: the robot turned the hanging towel in steps of 12 degrees, looked for corners with cameras, and tried again if it found none. For the second corner it left out the lowest one, so that it held two neighbouring corners. Result: 50 of 50 towels, on average 1,478 seconds each, so about 25 minutes. In 28 of 50 cases everything went without a repetition.
2022, SpeedFolding (Avigal and others): clothes in under 120 seconds on average, 30 to 40 per hour, 93% success. The authors count 15 trials for each experiment. A network with two hands spreads the cloth on the table; then it is folded along fixed lines.
DO NOT COMPARE the two times as if it were a race: other things, other robots, other start.

STATE OF DECEMBER 2026: robots that learn from people fold laundry too. How they learn it is the topic of D2 and D3.

Controlling a shape step by step, with a formula: D1.G20.`,
  );
  await fig(s, A + 'D1_part2_topic7_fold.png', 'Four steps: take any point of the towel; take the lowest point, often a corner; hold two corners; fold on the table', {
    key: 'After two or three steps the towel is in a shape that the program knows.',
    src: 'Statements of the authors: ' + cites('maitinshepard2010', 'avigal2022'),
  });
  D.deeper(s, 'D1.G20', 'Controlling a shape');

  s = D.slide(
    'Title only',
    'What makes a thing hard to hold?',
    null,
    `SUMMARY OF D1.7 (2 min)
For each row ask: “What is hard here: seeing, deciding, or holding?”

KNOWN PARTS: nothing is very hard if the parts are always the same and the light is good.
NEW, BUT STIFF THINGS: deciding. Networks for grasps help.
A FULL BOX: seeing and room.
GLASS AND SHINY METAL: seeing.
CLOTH AND CABLES: deciding, because most of the thing is hidden and it changes all the time.
FOOD: holding. A tomato, a slice of cake, a fish: soft, wet, and each one is different. The hand matters more than the network here (A4.6, A4.7).

Look at the right column: there are networks, but also mechanical ideas and a better arrangement of the place. An engineer uses both.

Ask: “Where would you put a child's toy box?” It belongs to several rows at the same time.`,
  );
  D.table(
    s,
    [
      ['The thing', 'What is hard', 'What helps'],
      ['**Known parts on a tray**', 'little', 'the pose, and a stored grasp'],
      ['**New, but stiff**', 'deciding where to hold it', 'networks that give marks'],
      ['**A full box**', 'seeing, and room for the fingers', 'take the free one, look again, suction'],
      ['**Glass, shiny metal**', 'seeing it at all', 'the colour picture, a rack, touch'],
      ['**Cloth, cables**', 'most of it is hidden, and it changes', 'a known shape first, two hands'],
      ['**Food**', 'soft, wet, never the same', 'soft fingers, a good design of the hand (A4)'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.4, 4.2, 4.53], fs: 17.5, rowH: [0.5, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  D.deeper(s, 'D1.G19', 'A model of a cable');

  const FIVE = [
    ['Eggs', 'from a tray into a box'],
    ['Wine glasses', 'out of a dishwasher'],
    ['Screws', 'out of a full box, for a machine'],
    ['T-shirts', 'from a basket, fold them'],
    ['Oranges', 'from a crate into bags'],
  ];
  s = D.slide(
    'Text top',
    'Five jobs: what would you try first?',
    ['Work in pairs. For each job write down three words: which **hand**, how to **see** the thing, and what can go **wrong**.'],
    `FIVE JOBS (2 min)
One job for each group of students, one sentence per group. There is no single right answer. Pay attention to the reasons.

Two questions that help: “What is always the same in this job?” and “What may never happen?”`,
  );
  FIVE.forEach((r, i) => {
    const y = 2.15 + i * 0.88;
    D.card(s, 0.6, y, 12.13, 0.76);
    D.dot(s, 0.8, y + 0.13, 0.5, X.DK, String.fromCharCode(65 + i), { fs: 17 });
    D.txt(s, r[0], { x: 1.55, y, w: 2.9, h: 0.76, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: 4.5, y, w: 8, h: 0.76, fontSize: 18, valign: 'middle' });
  });

  s = D.slide(
    'Title only',
    'Five jobs: one possible answer',
    null,
    `ONE POSSIBLE ANSWER FOR EACH (1 min)
A EGGS: the tray gives the place, so the robot hardly needs to see. A soft suction cup from above is common in egg packing machines. Too much force breaks the shell.
B WINE GLASSES: the rack gives the place. Hold the stem or the foot with little force. The depth camera does not help.
C SCREWS: bin picking of known parts. A magnet can lift steel screws, but it may lift five at once: check the weight or look again.
D T-SHIRTS: hold, let hang, find the collar or the shoulders, spread, fold.
E ORANGES: round and stiff enough: every line through the middle is a good grasp for two fingers. A suction cup must be soft, because the skin is not smooth.

Compare with the words of the students. Which of their answers would be cheaper?`,
  );
  rows(
    s,
    [
      ['A  Eggs', 'Soft suction cups. The tray gives the place. Too much force breaks the shell.', X.OK],
      ['B  Wine glasses', 'Hold the stem with little force. The rack gives the place, not the depth camera.', X.S],
      ['C  Screws', 'Known shape: find the pose, or use a magnet and count what comes up.', X.T],
      ['D  T-shirts', 'Let it hang, find the shoulders, spread it, fold it. Slow, and it needs two hands.', X.A],
      ['E  Oranges', 'Any line through the middle is good. Room beside the orange is the problem.', X.INK],
    ],
    0.6,
    1.4,
    12.13,
    0.9,
    0.14,
    2.7,
    { f1: 20, f2: 18 },
  );

  s = D.slide(
    'Text left',
    'Fingers crush, and things fall',
    [
      'A gripper does not know the difference between a cup and a finger. The Robotiq 2F-85 can push with up to 235 N, the weight of 24 kg.',
      '**While it has power:** no hand between the fingers of the gripper, nobody within reach of the arm, no foot under the thing. A small force alone protects nobody.',
      '**Before you touch it:** arm down on a support, power disconnected, checked.',
      '**When something falls:** let it fall.',
    ],
    `SAFETY (1 min)
235 N is the largest force of the Robotiq 2F-85 according to its manual (A4.7). 235 / 9.81 = 24 kg.

BEFORE ANYBODY TOUCHES the gripper, for example to change a pad or to take out a thing that is stuck: arm down on a support, power disconnected, checked (A5.7). An emergency stop is not enough. It is an additional measure and replaces no other protection.

WHEN THE POWER GOES OFF, some grippers keep holding and some open. A suction cup may lose the thing at once or later (D1.7, fingers or suction). Read it in the manual before the first test. A gripper that keeps holding also keeps holding a finger.

HABITS FOR THE THINGS: begin with an empty plastic cup, with little force and low speed. This protects the cup. It does not protect a person: an edge presses the whole force onto a small area (E3.1).

Rules for robots that work beside people are in E3. This slide does not replace them, and it does not replace the instructions of your laboratory.`,
  );
  {
    const L = [
      [md.MdPanTool, 'No hand between the fingers', X.A],
      [md.MdPersonOff, 'Nobody below or within reach', X.A],
      [md.MdPowerOff, 'Touch it only without power', X.S],
      [md.MdSouth, 'Power off: does the thing fall?', X.T],
    ];
    for (const [i, r] of L.entries()) {
      const y = 1.4 + i * 1.28;
      D.card(s, 5.7, y, 7.03, 1.12);
      D.dot(s, 5.95, y + 0.16, 0.8, r[2], '');
      await D.icon(s, r[0], 6.11, y + 0.32, 0.48, 'FFFFFF', r[1]);
      D.txt(s, r[1], { x: 7.05, y, w: 5.5, h: 1.12, fontSize: 20, bold: true, valign: 'middle' });
    }
  }
  src(s, 'Largest force: ' + cites('robotiq_manual'), 5.7, 6.55, 7.03);
};
