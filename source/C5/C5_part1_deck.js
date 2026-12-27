// Deck C5_1 "How do you find a way?": search on a map, random trees, the local planner.
//   node C5/C5_part1_deck.js            writes decks/C5_1_How_Do_You_Find_a_Way.pptx
// Numbers: C5_part1_numbers_all.py (writes the .json file read here). Pictures: see the comment at each slide.
const fs = require('fs'),
  path = require('path');
const NAME = 'How do you find a way?';
const H = require('../lib/head.js')('C5', NAME, 1, 'C5_part1_title_picture.jpg');
const { D, pres, X, C, A, G, S, md, fa, tb, src, opener, cap, lines, big, box, rows, roadmap, takeaway, check, HX, cites } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'C5_part1_numbers_all.json'), 'utf8'));
const P = A + 'C5_part1_',
  M = G + 'C5_part1_';
// a bar chart with the look of the course
const bar = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(
    pres.charts.BAR,
    series.map((q) => ({ name: q[0], labels, values: q[1] })),
    {
      x, y, w, h,
      barDir: o.dir || 'bar',
      barGrouping: 'clustered',
      chartColors: series.map((q) => HX[q[2]] || q[2]),
      barGapWidthPct: o.gap || 45,
      ...D.chartFonts,
      catAxisLabelFontSize: o.cf || 14,
      catAxisLabelColor: X.INK,
      catAxisOrientation: (o.dir || 'bar') === 'bar' ? 'maxMin' : 'minMax',
      valAxisHidden: o.val !== true,
      valAxisLabelFontSize: 13,
      valGridLine: o.val ? { color: 'E3E8EC', size: 0.75 } : { style: 'none' },
      showValue: o.show !== false,
      dataLabelPosition: 'outEnd',
      dataLabelFormatCode: o.fmt || '#,##0',
      dataLabelFontSize: o.df || 15,
      dataLabelFontBold: true,
      dataLabelColor: X.INK,
      valAxisMinVal: o.lo ?? 0,
      valAxisMaxVal: o.hi,
      valAxisMajorUnit: o.unit,
      valAxisLogScaleBase: o.log,
      showLegend: series.length > 1,
      legendPos: 'b',
      legendFontSize: 14,
      legendColor: X.INK,
      showTitle: !!o.title,
      title: o.title,
      titleFontSize: 15,
      titleColor: X.INK,
      showCatAxisTitle: !!o.xt,
      catAxisTitle: o.xt,
      catAxisTitleFontSize: 13,
      catAxisTitleColor: X.G,
      showValAxisTitle: !!o.yt,
      valAxisTitle: o.yt,
      valAxisTitleFontSize: 13,
      valAxisTitleColor: X.G,
      altText: o.alt,
      objectName: (o.title || o.alt).slice(0, 60),
    },
  );
// three cards with a large number each, below a picture
const three = (s, list, y, h) => list.forEach((r, i) => big(s, 5.7 + i * 2.39, y, 2.25, r[0], r[1], r[2], h));
(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture C5, part 1', 'Search on a map, random trees, local planning', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture shows a labyrinth that a computer has searched. Every coloured tile is a place the program looked at: orange early, violet late. It did not look at the dark tiles. The white line is the way it found, and the small robot is driving it.

Ask: "How would YOU find the way out of a labyrinth if you stand inside it? And how if you have the plan of the labyrinth in your hand?" These are two different problems. With the plan you can compare many ways before you take the first step. Today the robot has the plan.

HOW C5 IS DIVIDED
Part 1, this deck: finding a way on a map (C5.1), what to do when the map has too many dimensions (C5.2), and what to do when something stands in the way that is not on the map (C5.3).
Part 2: ways for real machines. Cars that cannot turn on the spot, smooth paths for arms, cleaning a whole floor, road networks, and planners that learn (C5.4 to C5.8).

TWO LAYERS
The slides up to "Sources" are for everybody. They need school maths and no programming. The slides after "Go deeper" (C5.G1 to C5.G9) are for readers who want the program, the conditions and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is its own PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 190 minutes, without the quiz at the end. Suggested split over two sessions: first C5.1 (about 90 minutes with the opening), then C5.2, C5.3 and the exercise (about 100 minutes).

SHORT VERSION (90 minutes): in C5.1 the slides on the size of the robot, the graph, prices, water, "which cell is next?", the guess that must not be too high, and the string that is tested again. In C5.2 the grid that explodes, the tree, narrow doors, and the table. In C5.3 the two clocks, the cat, the movements and their points, and the new plan. Then the exercise.

THE THREAD: a planner answers the question that it is given. Which places are allowed? What does a step cost? Many bad robot paths come from a badly asked question. Watch for it on every slide.

IF THE STUDENTS KNOW DIJKSTRA'S ALGORITHM from an algorithms course: go quickly over the water and the example by hand, and spend the time on what the nodes and the prices are.`,
  );
  roadmap(
    s,
    [
      ['C5.1', 'What is the shortest way on a map?', 'Turning a floor into a graph, prices, two search methods, and what a good guess is worth', '80 min', X.T],
      ['C5.2', 'What if there are too many places to list?', 'Random points and random trees', '45 min', X.S],
      ['C5.3', 'What if something stands in the way?', 'A second, quick planner that reacts to what the sensors see now', '35 min', X.A],
    ],
    12.13,
    0.98,
    1.2,
  );
  D.txt(s, '**In the exercise** a robot plans a way through a labyrinth, and the floor shows every cell that the search looks at. How closely may the plan pass the walls? Guess before you open it.', {
    x: 0.6, y: 5.2, w: 12.1, h: 0.9, fontSize: 18,
  });

  s = D.slide(
    'Text top',
    'Every planner asks for three things',
    ['What is a **state**? Which **moves** are possible? What does each move **cost**? When these questions are answered, the same search methods work for a robot, an arm and a van.'],
    `STATES, MOVES, PRICES (4 min)
This slide is the key to the whole lecture. Let the students fill in one more column: a lift, a sliding puzzle, cooking a dinner.

Lift: state = floor and direction, move = go up or down one floor, price = seconds.
Sliding puzzle: state = the order of the tiles, move = shift one tile, price = 1.
A language model that writes a sentence: state = the words so far, move = the next word, price = minus the logarithm of its probability. A method called beam search uses exactly this view.

A STATE must contain everything that matters for the future. For a round robot that can turn on the spot, x and y are enough. For a car the direction matters, too, because it cannot go sideways (part 2). If something is missing in the state, the plan looks fine and cannot be driven.

QUESTION: "What is the state if the robot also has a battery?" x, y and the charge. The number of states grows with every number that you add. This is the topic of C5.2.

QUESTION: "A driver parks between two cars. States, moves, prices?" State: x, y, the direction of the car, and whether it drives forwards or backwards now. Moves: short arcs, forwards and backwards. Price: the length, and something extra for driving backwards, for every change between forwards and backwards, and for places close to the other cars. (Without a price for the change, the fourth number is not needed.)`,
  );
  [
    ['Robot in a library', X.S, ['a place: x and y', 'one step to a free place next to it', 'metres, seconds, or risk']],
    ['Robot arm', X.T, ['all joint angles, for example six', 'turn the joints a little', 'time, or distance to the table']],
    ['Delivery van', X.A, ['a crossing', 'drive along one road', 'minutes, or money']],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 2.55, 3.89, 4.1);
    D.dot(s, x + 0.22, 2.77, 0.8, r[1], '');
    D.txt(s, r[0], { x: x + 1.2, y: 2.77, w: 2.6, h: 0.8, fontSize: 19, bold: true, valign: 'middle' });
    ['State', 'Moves', 'Price'].forEach((k, j) => {
      D.txt(s, k, { x: x + 0.25, y: 3.85 + j * 0.92, w: 0.85, h: 0.4, fontSize: 16, bold: true, color: r[1] });
      D.txt(s, r[2][j], { x: x + 1.12, y: 3.85 + j * 0.92, w: 2.6, h: 0.8, fontSize: 17 });
    });
  });
  await D.icon(s, md.MdSmartToy, 0.95, 2.9, 0.54, 'FFFFFF', 'Robot');
  await D.icon(s, md.MdPrecisionManufacturing, 5.07, 2.9, 0.54, 'FFFFFF', 'Arm');
  await D.icon(s, md.MdLocalShipping, 9.19, 2.9, 0.54, 'FFFFFF', 'Van');

  s = D.slide(
    'Text left',
    'The planner sits between the map and the wheels',
    [
      'The **map** says what is free (C4). The **localisation** says where the robot is (C3). A person or a program gives a **goal**.',
      'From these three the planner makes a way, written as a list of points: a **path**.',
      'A path is not yet a movement. The **controller** turns it into speeds for the wheels (B1).',
      'The planner is asked again and again, so it has to be quick.',
    ],
    `WHERE PLANNING SITS (3 min)
Go through the boxes from left to right and let the students say which lecture each box belongs to.

THREE QUESTIONS FOR THE CLASS
1. "What happens if the localisation is wrong by 30 cm?" The path starts in the wrong place. The robot follows it well and is still 30 cm beside it, perhaps in a wall.
2. "What happens if a chair is moved?" The map is old. The quick part of the planner has to see the chair (C5.3).
3. "Who asks the planner?" The program for the whole task (lecture C6): "go to the kitchen", and if there is no way, "ask a person to open the door".

Some robots replace the whole chain with one learned network, from camera picture to wheel speed (D3). When it goes wrong, it is harder to say which part failed, because there are no parts.`,
  );
  [
    ['Map', 'What is free?', X.S, 5.75, 1.6],
    ['Localisation', 'Where am I?', X.S, 5.75, 3.35],
    ['Goal', 'Where to?', X.G, 5.75, 5.1],
  ].forEach((r) => box(s, r[0], r[1], r[3], r[4], 1.95, 1.1, r[2], { fs: 18, fs2: 15 }));
  box(s, 'Planner', 'Which way?', 8.5, 3.2, 1.75, 1.4, X.T, { fs: 20, fs2: 15 });
  box(s, 'Controller', 'How fast do the wheels turn?', 10.98, 3.2, 1.75, 1.4, X.A, { fs: 18, fs2: 14 });
  D.line(s, 7.72, 2.15, 8.45, 3.45, { arrow: true, w: 2.25 });
  D.line(s, 7.72, 3.9, 8.45, 3.9, { arrow: true, w: 2.25 });
  D.line(s, 7.72, 5.65, 8.45, 4.35, { arrow: true, w: 2.25 });
  D.line(s, 10.28, 3.9, 10.93, 3.9, { arrow: true, w: 2.25 });
  D.txt(s, 'path', { x: 10.24, y: 3.5, w: 0.72, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
  D.line(s, 11.85, 4.65, 11.85, 6.45, { w: 1.5, dash: 'dash' });
  D.line(s, 5.45, 6.45, 11.85, 6.45, { w: 1.5, dash: 'dash' });
  D.line(s, 5.45, 2.15, 5.45, 6.45, { w: 1.5, dash: 'dash' });
  D.line(s, 5.45, 2.15, 5.72, 2.15, { w: 1.5, arrow: true });
  D.line(s, 5.45, 3.9, 5.72, 3.9, { w: 1.5, arrow: true });
  D.txt(s, 'the robot moves, the sensors see something new', { x: 7.75, y: 6.08, w: 4.05, h: 0.3, fontSize: 14, color: X.G, align: 'center' });

  D.courseMap(
    'C5',
    `COURSE MAP (1 min)
C5 takes the map and the position from C4 and C3, and gives a path to the controller of B1. Random trees for arms appeared in B2; here we look inside them.

What comes later: C6 decides which goal is next. C7 improves a whole movement at once. C8 plans when the position or the map is uncertain.`,
  );

  // ════════════════ C5.1
  D.section('C5.1 Search on a map', 'C5.1');

  // animation: C5_part1_pictures_grid_search.py, part "o1"
  s = opener(
    'C5.1',
    'The shortest way on a map',
    ['First we turn the floor into places and steps. Then a search spreads out from the start, always from the cheapest place it knows.'],
    'About 80 minutes',
    `Transition slide.
The animation shows a search in a labyrinth. The colour is the distance from the start: orange is near, violet is far. When the wave touches the green goal, the shortest way back is already known.

Ask: "Does the robot walk into dead ends here?" No. Only the program goes there. The robot stands still until the way is found.`,
  );
  await D.fit(s, M + 'slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a coloured wave spreads through a labyrinth from the start until it reaches the goal, then the shortest way appears');

  // animation: C5_part1_pictures_grid_search.py, part "fat"
  s = D.slide(
    'Text left',
    'Make the robot small and the walls fat',
    [
      'A robot has a size. For every place on the floor we would have to ask whether the whole robot fits there.',
      'It is easier to **shrink the robot to a point** and to make every wall fatter by the radius of the robot. Then only one point has to be tested.',
      'The robot in the picture is 66 cm wide. The wide door stays open. The narrow door closes by itself.',
      'In robot software this is called **inflation**.',
    ],
    `INFLATION (4 min)
Let the animation run twice. First ask the students to watch the robot, then to watch the two doors.

WHY IT WORKS: the centre of a round robot may never be closer to a wall than its radius. So all forbidden places of the centre form a strip of this width along the walls. In mathematics this is the Minkowski sum of the obstacle and the robot. In image processing the same operation is called dilation.

DEMONSTRATION: hold up a cup and a pen. "Where can the centre of the cup be, if the cup must not touch the pen?" Move the cup around the pen. The centre draws a circle.

IN PRACTICE the strip has two parts: a hard one (inside the radius the robot would touch the wall) and a soft one (allowed, but expensive). The soft part follows in a few slides.

EXERCISE: this week the walls are made fatter by a number called MARGIN. As delivered, it is zero.

QUESTION: "Our robot is a square of 60 x 60 cm. Which radius do you take?" Half the diagonal is 42.4 cm, so 43 cm is safe at every angle, but it closes doors where the robot could fit. Half the width, 30 cm, is too small when it turns. The next slide has the answer.`,
  );
  await H.fig(s, M + 'slide06_topic1_fat.gif', 'Animation: a round robot shrinks to a point while the walls grow by the same amount, the narrow door closes, the wide door stays open');
  big(s, 5.7, 5.45, 3.4, '29 cm left', 'wide door: 95 − 66', X.OK, 1.15);
  big(s, 9.33, 5.45, 3.4, '14 cm missing', 'narrow door: 52 − 66', X.A, 1.15);

  // animation: C5_part1_pictures_grid_search.py, part "sofa"
  s = D.slide(
    'Text left',
    'A sofa needs three numbers',
    [
      'For a round robot, x and y are enough. For a sofa the **angle** matters, too. So its state has three numbers.',
      'On the right the same sofa is one point. In the pale red area it would hit something at this angle. When it turns, the area changes.',
      'The program finds out by itself that the sofa must turn before the door. It looked at 14% of all states.',
    ],
    `THE SOFA (3 min)
Let the animation run once without a word. Then ask: "What does the right half show?" The amber point is the centre of the sofa.

COMPUTED: the flat is 6.2 x 4.4 m. The centre can stand on squares of 5 cm, the angle has steps of 5 degrees. 124 x 88 x 36 = 392,832 states. The sofa is 1.80 x 0.80 m, the door 1.00 m wide, and the sofa keeps 3 cm from the walls. The search looked at 53,525 states, 13.6%.

DEMONSTRATION: take a long ruler and a door made of two books. Try to push the ruler through crosswise, then lengthwise.

QUESTION: "How many numbers does a table have that you carry up a staircase?" Six: x, y, z and three angles. With 100 steps for each number that is 10 to the 12th states. C5.2 has another idea for this.

A CURIOSITY: mathematicians have a name for the question which is the largest sofa that fits around the corner of a corridor: the moving sofa problem.`,
  );
  await H.fig(s, M + 'topic1_sofa.gif', 'Animation. Left: a sofa turns and goes through a door. Right: the same sofa as a point; the forbidden area changes with the angle.');
  three(s, [['124 × 88', 'places, 5 cm apart', X.S], ['× 36', 'angles, 5° apart', X.T], ['392,832', 'states', X.A]], 4.6, 1.4);
  src(s, 'Own calculation. Sofa 1.80 × 0.80 m, door 1.00 m wide, at least 3 cm of space.', 5.7, 6.2, 7);

  // picture: C5_part1_pictures_grid_search.py, part "angles"
  s = D.slide(
    'Text left',
    'Every angle has its own map',
    [
      'The same flat three times, with the sofa at 0°, 45° and 90°. White places are free for its centre.',
      'With steps of 5° there are 36 maps. The door is open in only five of them: at 0°, 5°, 165°, 170° and 175°.',
      'All places and angles together, free or not, are called the **configuration space** of the sofa.',
      'An arm has one, too, with one number for each joint (B2).',
    ],
    `CONFIGURATION SPACE (2 min)
WHY 36 MAPS AND NOT 72: a sofa turned by 180 degrees covers the same floor. So the angles from 0 to 175 degrees are enough. 180 degrees is 0 degrees again, and 175 is as near to 0 as 5 is.

COMPARE WITH THE CLASS on the pictures: at 90 degrees 3,103 of the 10,912 places are free (28%), but the door is closed. At 0 degrees fewer places are free (2,402, 22%), and the door is open. Free space and a free way are different things.

THE FIVE ANGLES belong to our margin of 3 cm. With almost no margin the door is open at seven angles, also at 10 and 160 degrees.

A GOOD QUESTION FROM THE CLASS: why 165 and 170 degrees, but not 10 and 15? The block in the corner to the right of the door stands in the way when the sofa leans to that side. Without this block, 10 and 15 degrees work too.

The idea of planning for a point in such a space was worked out for robots by Tomas Lozano-Perez around 1980.

THE WORDS: a configuration is one complete setting of the machine: all numbers that you need to draw it. The part of the configuration space without collisions is the free space. The state of a planner can contain more than that, for example the speed or the charge of the battery.`,
  );
  await H.fig(s, P + 'topic1_angles.png', 'Three maps of the same flat for the centre of the sofa: at 0 degrees the door is open, at 45 and 90 degrees it is closed', {
    key: 'However complicated the machine is: in its configuration space it is **one point**, and planning means moving this point through the free places.',
    src: `The idea: ${D.cite('lozanoperez1983')}. Pictures: own calculation.`,
  });

  // picture: C5_part1_pictures_grid_search.py, part "graph"
  s = D.slide(
    'Text left',
    'From a floor to a graph',
    [
      'A program needs things that it can count. We cut the floor into squares, called **cells**.',
      'A cell is **blocked** as soon as a wall or a piece of furniture touches it. All other cells are free.',
      'Every free cell becomes a point, with a line to each free cell next to it. Points with lines between them are called a **graph**.',
      'From now on the search sees only the graph.',
    ],
    `FLOOR, CELLS, GRAPH (3 min)
Let the students find the door again in all three pictures. In the graph it is a narrow bridge of a few lines.

A cell that is touched only a little is still blocked. This is the careful choice: the map may close a gap that exists, but it does not show a gap that does not exist.

In mathematics the points are called nodes or vertices, and the lines are called edges.

OTHER GRAPHS: crossings and streets (part 2, C5.7), or triangles between the obstacles, as in many computer games. They have far fewer points than a grid.`,
  );
  await H.fig(s, P + 'topic1_graph.png', 'The same room three times: as a floor with a wall, a plant and a table, as free and blocked cells, and as points with lines between them', {
    key: 'The search methods of this topic work on **every graph**: on cells, on a road network, on the states of a puzzle.',
  });

  // picture: C5_part1_pictures_grid_search.py, part "cells"
  s = D.slide(
    'Text left',
    'How large should a cell be?',
    [
      'The same room of 4 × 4 m three times. The door is 75 cm wide.',
      'With cells of 50 cm the door is **closed**: no cell lies completely in the opening.',
      'Half the cell size gives four times as many cells.',
      'So choose the cells small enough that the narrowest door is still several cells wide **after** the walls have become fatter.',
    ],
    `CELL SIZE (3 min)
NUMBERS: 4 m / 0.5 m = 8, 8 x 8 = 64 cells. With 0.2 m: 20 x 20 = 400. With 0.05 m: 80 x 80 = 6,400. In three dimensions, half the cell size means eight times as many cells.

A BUILDING: a floor of 60 x 40 m with cells of 5 cm has 1,200 x 800 = 960,000 cells. On one core of a notebook from 2026 a search through all of them took 0.06 seconds as a compiled program and 2.5 seconds in plain Python (measured for this lecture). So it pays not to look at all cells. This is the reason for the guess that comes soon.

QUESTION: "Why does the first picture have no way, although the door is 75 cm wide and the cells only 50 cm?" The door does not begin at the edge of a cell. It covers one and a half cells, but no cell completely. If the grid were shifted by 25 cm, a cell would fit. A result that depends on where the grid happens to lie is a warning: the cells are too large.`,
  );
  await H.fig(s, P + 'slide08_topic1_cells.png', 'The same room with cells of 50, 20 and 5 cm: 64, 400 and 6,400 cells; with the largest cells the door is closed', {
    key: 'The way found is the shortest one **on this grid**. With another cell size it can be another way, or none.',
  });

  // picture: C5_part1_pictures_grid_search.py, part "neighbours"
  s = D.slide(
    'Text left',
    'Four neighbours or eight?',
    [
      'With four neighbours the robot moves along rows and columns only. Across a room this is up to about 41% longer than the straight line.',
      'With eight neighbours it may also move diagonally. The way is then at most about 8% longer.',
      'A diagonal step is longer than a straight one: √2 ≈ **1.41** cells. If a program counts it as 1, it takes detours over diagonals.',
      'The remaining corners are removed later.',
    ],
    `NEIGHBOURS (2 min)
The green line is the straight way, 9.2 cells long. With four neighbours the length is 7 + 6 = 13, no matter which staircase you take. With eight neighbours: 6 diagonal steps and 1 straight step, 6 x 1.41 + 1 = 9.5.

THE WORST CASES, without obstacles: with four neighbours, the direction of 45 degrees: 2 / 1.414 = 1.41. With eight neighbours, the direction of 22.5 degrees: 1 / cos(22.5 degrees) = 1.082.

A TYPICAL MISTAKE: diagonal steps with the price 1. The way goes zigzag although a straight line would be shorter. Let the students count: two diagonal steps, down and up again, then cost 2, the same as two straight steps.

ANOTHER ONE: a diagonal step between two blocked cells that touch at a corner. The point fits through, the robot does not. Forbid this step, or make the walls fat enough.

IN THE EXERCISE the switch DIAGONAL chooses between four and eight neighbours.`,
  );
  await H.fig(s, P + 'topic1_neighbours.png', 'The same way with four neighbours, 13.0 cells, with eight neighbours, 9.5 cells, and in any direction, 9.2 cells', {
    key: 'In all pictures from here on the robot has **eight neighbours**, except where we count by hand.',
  });

  // picture: C5_part1_pictures_grid_search.py, part "costs"
  s = D.slide(
    'Text left',
    'Shortest or safe? You set the price',
    [
      'A library of 24 × 15 m, with cells of 50 cm. The robot is 40 cm wide and goes from A to B.',
      '[[a|Orange:]] every cell costs its length. The way is short, 25.7 m, and its middle passes a wall at 25 cm.',
      '[[s|Teal:]] cells near a wall cost more, the darker the more. The way is 28.8 m long and keeps 71 cm.',
      'A map with a price in every cell is called a **costmap**.',
    ],
    `COSTS (4 min)
Two ways from A to B, made by the same program with two price lists.

Orange: every cell costs its length.
Teal: a cell directly at a wall costs up to 7.6 times its length, and this fades away within 1.6 m.

The distances are measured from the middle of the robot. Its radius is 20 cm, so on the orange way 5 cm of air remain.

ASK: "Which way would you choose at three o'clock in the morning? And at noon?" Prices can change with the time of the day.

NO PRICE LIST PROTECTS A PERSON. The robot must be able to stop for people at every hour, with a separate safety function (E3).

WHERE DO THE PRICES COME FROM? A person chooses them, or a program learns them: it watches how people walk and calculates which prices would explain their ways. This is called inverse reinforcement learning. In reinforcement learning (D2) the price has the opposite sign and is called reward.

IN THE EXERCISE the number FEAR does what the teal way shows.`,
  );
  await H.fig(s, P + 'topic1_cost_safe.png', 'Map of a library with two ways from A to B: the orange one is short and passes close to the walls, the teal one stays in the middle of the free space', {
    key: 'Both ways are the cheapest ones, each for **its own price list**.',
  });

  // picture: C5_part1_pictures_grid_search.py, part "costs"
  s = D.slide(
    'Text left',
    'Expensive is not forbidden',
    [
      'In the reading room every cell now costs six times its length. The violet way goes around it: 30.9 m instead of 25.7 m.',
      'If B lies **inside** the reading room, the robot goes in all the same and pays the price.',
      'A **plan** never enters a **blocked** cell. It enters an **expensive** cell when every other way costs more.',
      'So stairs must be blocked. But the robot can leave its plan: stairs also need a sensor that looks down and stops the motors.',
    ],
    `EXPENSIVE OR BLOCKED (3 min)
ASK: "What happens if you make the reading room 1,000 times more expensive, and the goal is inside it?" The robot still goes in, because there is no other way, and it takes a short way inside.

THE TWO MISTAKES
Blocked instead of expensive: the program says "no way", although a person would go through.
Expensive instead of blocked: the robot takes the stairs on the day when the lift is closed. This is dangerous. Places where the robot could fall or hurt somebody must be blocked.

BLOCKED IS NOT PROTECTED: the map can be wrong, the robot can believe that it stands somewhere else, and it can leave its plan: in the exercise it cuts corners through blocked cells. So such places need a separate safety function that does not use the map: at stairs a sensor that looks down and stops the motors (C4.1, E3), or a gate or a wall.

THE NUMBERS: violet way 30.9 m, no cell of it lies in the reading room. All cells outside the reading room cost their length, as for the orange way.`,
  );
  await H.fig(s, P + 'topic1_cost_quiet.png', 'The same library: the orange way crosses the reading room, the violet way goes around it and is about five metres longer', {
    key: 'The prices are part of the question. Set them **before** you blame the search.',
  });

  // animation: C5_part1_pictures_grid_search.py, part "water"
  s = D.slide(
    'Text left',
    'Dijkstra: pour water on the map',
    [
      'Imagine water that starts at A and spreads in all directions with the same speed, around the shelves and through the doors.',
      'The search does the same with cells. It always continues from the cell with the **smallest price so far**.',
      'When B is reached, go back from cell to cell to where the water came from. This is the cheapest way.',
      'The method is called **Dijkstra’s algorithm**, after a paper from 1959.',
    ],
    `DIJKSTRA AS WATER (4 min)
ASK BEFORE YOU START THE ANIMATION: "Through which doors will the way go?" Let them vote.

The search finishes the cells in the order of their price. So when it goes through the upper door, the other side of the wall is still untouched.

E. W. Dijkstra, a Dutch computer scientist, published the algorithm in 1959 in a paper of three pages.

IN OTHER FIELDS: first calculate values forwards and remember where each best value came from, then go back along these choices. The Viterbi algorithm for speech recognition works in the same way.

THE PICTURE: colour = price from A, light is near and dark is far. Amber: the way.`,
  );
  await H.fig(s, M + 'topic1_water.gif', 'Animation: from A a violet area spreads through the library until it reaches B, then the cheapest way of 25.7 m appears');
  src(s, `${D.cite('dijkstra1959')}. Library: invented for this course.`, 5.7, 6.45, 7);

  // picture: C5_part1_pictures_grid_search.py, part "water"
  s = D.slide(
    'Text left',
    'What the wave knows, and what it wastes',
    [
      'Each band of colour is 5 m wide. For every coloured cell the program knows the cheapest way from A, and not only for B.',
      'One wave from the robot therefore finds the **nearest** of many charging stations.',
      'But the wave also spreads into corners that have nothing to do with B. It finished 984 of the 1,053 free cells.',
      'It has no idea where B is. The next method will use this knowledge.',
    ],
    `WHAT THE WAVE KNOWS (3 min)
QUESTION: "What do you know after the wave has covered everything?" The cheapest way to EVERY place. If the start is the charging station, the robot knows the way home from everywhere. Part 2 uses this.

QUESTION: "The robot is to visit the nearest of 20 parcels. How many searches?" One. The first parcel that is finished is the nearest.

"CHEAPEST" has two conditions. It is the cheapest way on this grid, with eight directions and cells of 50 cm. And it is the cheapest for these prices. For the robot in the real room a slightly shorter way exists: we come to it with the string.`,
  );
  await H.fig(s, P + 'topic1_wave.png', 'The library in bands of five metres: the colour shows the distance from A along the free floor, up to 25 metres near B', {
    key: 'The way is the cheapest one **on this grid and for these prices**.',
  });

  // animation: C5_part1_pictures_grid_search.py, part "hand"
  s = D.slide(
    'Text left',
    'Dijkstra by hand',
    [
      'Six places, the numbers are minutes. How do you get from the desk to the reading room?',
      '**1.** Take the waiting place with the smallest price. Its price is now final.',
      '**2.** Look at its neighbours. If the way through here is cheaper, write down the new price.',
      '**3.** Repeat until the goal is taken.',
      'Watch the shelves: first 5, then 2 + 1 = **3** through the café.',
    ],
    `BY HAND (5 min)
Do this one on the board before you show the animation. Draw the graph, give the students two minutes, then let one of them do it aloud.

THE STEPS
1. Desk 0. Neighbours: shelves 5, café 2.
2. Café 2 is the smallest and final. Shelves: 2 + 1 = 3 instead of 5. Office: 2 + 7 = 9.
3. Shelves 3, final. Stairs: 3 + 4 = 7. Office: 3 + 4 = 7 instead of 9.
4. Office 7, final. Reading room: 7 + 2 = 9. (Stairs also cost 7. Which of the two is first does not matter for the result.)
5. Stairs 7, final. Reading room: 7 + 4 = 11, not better than 9.
6. Reading room 9. Finished: desk, café, shelves, office, reading room.

The first picture shows the result: all six rooms are finished, and five of them lie on the way (not the stairs). Then the animation starts from the beginning.`,
  );
  await H.fig(s, M + 'slide12_topic1_hand.gif', 'Animation: six places with walking times between them; one after the other gets its final price, the reading room costs 9 minutes', {
    key: 'Desk, café, shelves, office, reading room: 2 + 1 + 4 + 2 = **9 minutes**.',
  });

  s = D.slide(
    'Text left',
    'Why is a finished price final?',
    [
      'In step 2 the café is taken for 2 minutes. Could a cheaper way to the café turn up later?',
      'Every other way leads through a place that is still waiting. These places already cost 5 or more, and every further step adds minutes.',
      'So the price is final, **as long as no step has a negative price**.',
      'A “bonus” for passing a charging station would break this rule.',
    ],
    `THE KEY ARGUMENT (3 min)
Go through the table line by line. Cover the right column and let the class fill it in.

WHY FINAL: everything that waits costs at least as much as the place that is taken, and every further step costs something or nothing. A way through another place cannot become cheaper.

WHEN DOES THE ARGUMENT BREAK? If a step has a negative price: then a detour could earn money. A student who wants to give the robot a bonus for passing the charging station must find another way, for example make all other steps a little more expensive.

In step 4 and 5 two places cost 7. Either may be taken first. The price of the reading room is 9 in both cases.`,
  );
  D.table(
    s,
    [
      ['Step', 'Taken, price final', 'New prices of the neighbours'],
      ['**1**', 'Desk 0', 'Shelves 5, Café 2'],
      ['**2**', 'Café 2', 'Shelves 2 + 1 = **3**, Office 2 + 7 = 9'],
      ['**3**', 'Shelves 3', 'Office 3 + 4 = **7**, Stairs 3 + 4 = 7'],
      ['**4**', 'Office 7', 'Reading room 7 + 2 = **9**'],
      ['**5**', 'Stairs 7', '7 + 4 = 11: not better, the 9 stays'],
      ['**6**', 'Reading room 9', 'the goal: finished'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [0.7, 2.15, 4.18], fs: 17, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );

  // picture: C5_part1_pictures_grid_search.py, part "lists"
  s = D.slide(
    'Text left',
    'What the program remembers',
    [
      'A small floor with 7 × 5 cells and four neighbours. Every step costs 1. The dark cells are a wall.',
      '[[t|Violet:]] finished. The price is final.',
      '[[p|Amber:]] waiting. The cell is known, but a cheaper way to it could still turn up.',
      '**Arrows:** where the price came from. At the end they lead back from B to A.',
      'The waiting cells are kept in a **queue** that always gives out the cheapest one.',
    ],
    `THREE LISTS (3 min)
The picture shows Dijkstra's algorithm after 9 finished cells. Two cells wait, both with the price 5.

ASK: "Which cell comes next, and which numbers will its neighbours get?" Either of the two cells with 5; its neighbour gets 6.

A cell waits until it is taken from the queue. Only then its price is final. A frequent mistake in student programs is to call a cell finished when it is put INTO the queue. With prices that differ, or with the guess of A* (next slides), the result can then be a more expensive way.

GO DEEPER: C5.G1 is the program in Python, with the mistakes that cost most time.`,
  );
  await H.fig(s, P + 'topic1_lists.png', 'A small grid after nine steps of the search: violet cells are finished, two amber cells with the price 5 are waiting, arrows point back to A');
  D.deeper(s, 'C5.G1', 'The program');

  s = D.slide(
    'Text left',
    'A* adds a guess',
    [
      'Dijkstra asks: how far have I come? The method **A*** (say “A star”) also asks: how far is it probably still?',
      'This is not known yet, so the program uses a **guess**, for example the way to B **as if there were no walls**.',
      'The cell with the smallest **sum** comes next. So cells towards B are finished first.',
      'In books the guess is called a **heuristic**.',
      'A* was published in 1968 at the institute that built the robot **Shakey**.',
    ],
    `A STAR (3 min)
THE SUM: g is what we know, the price so far. h is a guess: from here to B as if there were no walls. f = g + h is the length of the whole trip, if everything goes well from here on. The letters g, h and f are used in nearly all books.

A PICTURE FOR THE CLASS: you look for a restaurant near the station. Dijkstra tries all streets around the station, sorted by distance. A* also knows in which direction the restaurant lies.

HISTORY: Hart, Nilsson and Raphael published A* in 1968 at the Stanford Research Institute, where the robot Shakey was built. A robot that drove through rooms needed it.

DIJKSTRA IS A* WITH THE GUESS ZERO. If nothing is known about the goal, zero is a correct guess.

In the program one number changes: the one that sorts the queue.`,
  );
  H.formula(s, 'C5_part1_eq_sum', null, 5.7, 1.35, 7.03, 1.35, { fs: 40 });
  rows(
    s,
    [
      ['g  so far', 'price from A to this cell: **known**', X.S],
      ['h  guess', 'price from this cell to B: **estimated**', X.T],
      ['f  sum', 'the whole way through this cell, estimated', X.A],
    ],
    5.7, 2.9, 7.03, 0.85, 0.14, 1.75, { f1: 20, f2: 17 },
  );
  src(s, `${D.cite('hart1968')}; ${D.cite('sri_shakey')}.`, 5.7, 6.5, 7);
  D.txt(s, 'Example: 3 steps from A, and the guess says 6 to B. Sum: **3 + 6 = 9**.', { x: 5.7, y: 5.95, w: 7.03, h: 0.45, fontSize: 18, valign: 'middle' });

  // picture: C5_part1_pictures_grid_search.py, part "byhand"
  s = D.slide(
    'Text left',
    'Your turn: which cell is next?',
    [
      'Four neighbours, every step costs 1. The guess counts the steps to B as if there were no walls. From A: 5 to the right and 2 down, so 7.',
      'In each cell, bottom left the steps [[s|so far]], bottom right the [[t|guess]]. The large number is the **sum**.',
      'A is finished. Two cells wait now. Left: 1 + 8 = 9. Right: 1 + 6 = 7.',
      '**Which one does A* take, and is it a good choice?**',
    ],
    `PREDICT (2 min)
Give the class one minute with the picture. Everybody writes down: the next cell, and whether it helps.

ANSWER: the right cell, because 7 is smaller than 9. It leads into a dead end, because the guess knows nothing about walls. This is the point of the example: A* follows the rule and is wrong for one step. It does not matter, because the other cell is still waiting.

The next slide shows the whole search. If you have time, let the students draw the grid on paper first and do all steps themselves. It has 11 steps, and in every step exactly one waiting cell has the smallest sum.`,
  );
  await H.fig(s, P + 'topic1_byhand_two.png', 'A small grid with walls: A is finished, the cell on its left has the sum 9, the cell on its right has the sum 7, B lies at the bottom right');

  // animation: C5_part1_pictures_grid_search.py, part "byhand"
  s = D.slide(
    'Text left',
    'The whole search, step by step',
    [
      'Before each step, look for the amber cell with the smallest sum. The **red frame** then shows the answer.',
      'Step 2 goes to the right, sum 7. It is a dead end, and no new cell appears.',
      'Now the cell on the left is the smallest one, sum 9. The search goes around the wall.',
      'From there on every step to B has the sum 9: one step more so far, one step less to go.',
    ],
    `STEP BY STEP (3 min)
Let the animation run once and let the class say the next cell aloud each time.

THE ORDER: A (0 + 7 = 7). The cell on the right (1 + 6 = 7), a dead end. The cell on the left (1 + 8 = 9). Then down (2 + 7), down (3 + 6), and along the bottom row: 4 + 5, 5 + 4, 6 + 3, 7 + 2, 8 + 1, and B with 9 + 0 = 9.
That is 11 finished cells of 28 free ones. The way has 9 steps.

WATCH THE SUMS: 7, 7, 9, 9 and so on. They never become smaller. This is true for every good guess of the kind used here (C5.G2 has the condition).

ASK: "Why does the search not go up and around the top?" The first cell on that side has the sum 2 + 9 = 11. It waits until the end and is never taken.

IF SOMEBODY ASKS about the last 9: when B itself is taken from the queue, its guess is 0 and the sum is the true price. Everything that still waits has a sum of at least 9. So no other way can be shorter.`,
  );
  await H.fig(s, M + 'topic1_byhand.gif', 'Animation: A* on a small grid. In every step the waiting cell with the smallest sum gets a red frame and is finished, until B is reached after eleven cells', {
    key: 'A* finishes **11 of 28** free cells. The way to B has **9 steps**.',
  });

  // picture: C5_part1_pictures_grid_search.py, part "byhand"
  s = D.slide(
    'Text left',
    'The same floor without the guess',
    [
      'On the left Dijkstra, on the right A*. The numbers are the steps so far.',
      'Both find a way with 9 steps.',
      'Dijkstra finishes 20 cells here, A* 11.',
      'When several cells have the same price, Dijkstra may take any of them. So its number can be between 20 and 24.',
      'The guess changes the **order** of the search. The price of a step stays the same.',
    ],
    `COMPARE (2 min)
Let the class count the violet cells.

20 TO 24: B has the price 9, and some other cells have the price 9 as well. If they are taken before B, the number is larger. We tried all orders: 20 is the smallest number, 24 the largest.

In A* the same happens with equal sums. In this small example there is no choice at any step: we have built it so.`,
  );
  await H.fig(s, P + 'topic1_byhand_compare.png', 'The small grid after both searches. Without a guess 20 cells are finished, with a guess 11. Both ways have 9 steps.', {
    key: 'A good guess saves work. It does **not** make the way shorter.',
  });

  // animation: C5_part1_pictures_grid_search.py, part "astar"
  s = D.slide(
    'Text left',
    'In the library: 984 cells or 156',
    [
      'Back to the library, with eight neighbours. Both searches start at A and stop at B.',
      'Both find a way of 25.7 m. A* finishes about **one sixth** of the cells.',
      'The guess here is the shortest way with eight directions if the library were empty.',
      'How much a guess saves depends on the map. In our exercise, a labyrinth, A* still finishes 70% as many cells as Dijkstra.',
    ],
    `984 OR 156 (2 min)
Both searches run at the same speed in the animation, the same number of cells per second.

THE MEASUREMENT: 1,053 free cells. Dijkstra 984, A* 156. 984 / 156 = 6.3.

THE EXERCISE: with the walls 20 cm fatter, Dijkstra finishes 1,376 cells and A* 965. 965 / 1,376 = 70%. This is with the octile guess. In a labyrinth the direct direction is often the wrong one.

QUESTION: "When does the guess not help at all?" When B cannot be reached. Then A*, too, has to finish every cell it can reach before it can say no.`,
  );
  await H.fig(s, M + 'topic1_astar.gif', 'Animation: Dijkstra colours almost the whole library before it reaches B, A* colours only a narrow band along the way');
  big(s, 5.7, 4.25, 3.4, '984 cells', 'Dijkstra, without a guess', X.T, 1.2);
  big(s, 9.33, 4.25, 3.4, '156 cells', 'A*, with a guess', X.S, 1.2);
  D.txt(s, 'The way is the same length: **25.7 m**.', { x: 5.7, y: 5.65, w: 7.03, h: 0.45, fontSize: 18 });

  // picture: C5_part1_pictures_grid_search.py, part "adm"
  s = D.slide(
    'Text left',
    'The guess must never be too high',
    [
      'From A to the goal G it is truly 6.',
      '**Left:** the guess says 5. A gets 4 + 5 = 9, is taken first, and the way of 10 is found.',
      '**Right:** the guess says 9. A gets 13 and has to wait. The search goes through B, finds a way of **12** and stops.',
      'A guess that is never negative and never higher than the true rest is called **admissible**. With it A* finds a cheapest way on the graph, if it may also correct finished places (C5.G2).',
    ],
    `ADMISSIBLE GUESSES (4 min)
GO THROUGH THE RIGHT PICTURE SLOWLY
Start S. A costs 4, guess 9, sum 13. B costs 5, guess 6, sum 11. B is taken first. From B to the goal: 5 + 7 = 12, guess 0, sum 12. Now the queue holds the goal with 12 and A with 13. The goal is taken. Finished, with 12. A was never taken.
On the left with the guess 5: A has 9, is taken first, goal with 4 + 6 = 10. B has 11 and waits. The goal is taken with 10.

THE REASON IN ONE SENTENCE: if no guess is too high, then there is always a waiting place on the best way whose sum is at most the best price, and it is taken before any goal with a higher price.

WHY "NEVER NEGATIVE"? At the goal the true rest is 0. So the guess there must be exactly 0. A goal with the guess -5 could be taken before a cheaper way is finished.

THE CONDITIONS: no negative prices, and a program that takes a finished place again when a cheaper way to it turns up later. Many programs never do this. Then the guess must fulfil a little more. The guesses on the next slide do, so for them every program works. C5.G2 explains it.

A PICTURE: a friend says "do not even look at that flat, it is far too expensive". He was wrong, but you never checked.`,
  );
  await H.fig(s, P + 'slide15_topic1_adm.png', 'The same small graph twice. With the guess 5 at A the way of 10 is found, with the guess 9 the search takes the other way and finds 12.');
  H.formula(s, 'C5_part1_eq_adm', 'at **every** place', 5.7, 4.75, 7.03, 1.1, { fs: 24, split: 4.9, size: 18 });
  D.deeper(s, 'C5.G2', 'When the guess is safe');

  // picture: C5_part1_pictures_grid_search.py, part "guesses"
  s = D.slide(
    'Text left',
    'Which guess fits which moves?',
    [
      'B lies 6 cells to the right and 3 cells down. How far is it without walls? That depends on the **moves**.',
      '**Manhattan:** 6 + 3 = 9.',
      '**Octile:** 3 diagonal steps and 3 straight ones, 3 × 1.414 + 3 = 7.24.',
      '**Straight line:** √(6² + 3²) = 6.71.',
      'Take the shortest way without walls for your moves. A lower guess is allowed and gives more work.',
    ],
    `WHICH GUESS (3 min)
MANHATTAN is named after the streets of New York. OCTILE: eight directions.

THE OCTILE FORMULA: go diagonally until you are level with the goal, then straight. With dx = 6 and dy = 3: max + 0.414 x min = 6 + 0.414 x 3 = 7.24.

READ THE TABLE BY ROWS: the straight line is never too high, whatever the moves are. The Manhattan guess is safe only when diagonal steps are forbidden.

A CONDITION: the table is for cells that cost at least their length. If some cells cost less, for example half on a fast lane, the guess must be multiplied by the smallest price per unit of length. If some cells cost more, the guess stays safe, but it becomes weaker, and the search takes more cells.

IN THE EXERCISE the four guesses have the names "none", "euclid" (the straight line), "octile" and "manhattan". Diagonal steps are allowed there, so "manhattan" is too high. In our labyrinth it still finds a way of the same length. The next slide shows how often this happens.`,
  );
  await H.fig(s, P + 'topic1_guesses.png', 'Three ways from start to goal without walls: along rows and columns 9, with diagonal steps 7.24, in a straight line 6.71');
  D.table(
    s,
    [
      ['Guess', 'Moves: 4 neighbours', '8 neighbours', 'any direction'],
      ['**Manhattan**', '[[k|exact]]', '[[a|too high]]', '[[a|too high]]'],
      ['**Octile**', '[[k|safe]]', '[[k|exact]]', '[[a|too high]]'],
      ['**Straight line**', '[[k|safe]]', '[[k|safe]]', '[[k|exact]]'],
    ],
    { x: 5.7, y: 3.75, w: 7.03, colW: [1.85, 2.18, 1.5, 1.5], fs: 16, rowH: [0.48, 0.52, 0.52, 0.52] },
  );
  D.txt(s, '“Exact” and “too high” compare with the way without walls.', { x: 5.7, y: 5.95, w: 7.03, h: 0.35, fontSize: 15, color: X.G });

  // chart: C5_part1_numbers_all.py, part "bench"
  s = D.slide(
    'Text left',
    'Good guesses save work on 200 maps',
    [
      'One map says little. We ran the search on 200 random maps with 60 × 60 cells and eight neighbours.',
      '**Octile** needs 24% of the cells that Dijkstra needs. On all 200 maps its way was as short as Dijkstra’s.',
      '**Manhattan** is too high for these moves. It needs even fewer cells, but on 44 of the 200 maps its way was longer, by up to 16%.',
    ],
    `MEASURED (3 min)
THE EXPERIMENT: 200 maps, 60 x 60 cells, 34 random boxes on each, start on the left side, goal on the right side, eight directions, no step between two blocked corners. "Work" is the number of cells finished, compared with Dijkstra on the same map.

VALUES (mean work, mean extra length, largest extra length, maps with a longer way)
Dijkstra 100%, 0, 0, 0
Straight line 32.3%, 0, 0, 0
Octile 23.9%, 0, 0, 0
Manhattan 14.5%, 0.7%, 15.5%, 44 of 200 maps

THE PROGRAM: a finished cell stays finished, as in the program of C5.G1. Among equal sums the cell that was put into the queue first comes out first. With another order among equal sums the last row changes a little: with the program exactly as printed in C5.G1 it is 49 of 200 maps and 0.9%.

ASK: "Is 44 of 200 bad?" It depends. For a robot that drives for ten minutes, a way that is 16% longer costs more than a minute, and the search saves milliseconds.`,
  );
  bar(s, ['Dijkstra, no guess', 'Straight line', 'Octile', 'Manhattan (too high)'], [['Cells', [100, 32.3, 23.9, 14.5], 's']], 5.7, 1.35, 7.03, 3.7, {
    title: 'Finished cells, compared with Dijkstra', fmt: '0"%"', hi: 115, cf: 16, df: 18, alt: 'Bar chart: Dijkstra 100%, straight line 32%, octile 24%, Manhattan 14.5% of the cells',
  });
  D.card(s, 5.7, 5.25, 7.03, 1.0);
  D.txt(s, 'A better guess, still not too high, finishes fewer cells and finds an **equally short** way.', { x: 5.95, y: 5.25, w: 6.55, h: 1.0, fontSize: 18, valign: 'middle' });
  src(s, 'Own measurement, 200 random maps with 60 × 60 cells.', 5.7, 6.45, 7);

  s = D.slide(
    'Text left',
    'In a hurry: multiply the guess',
    [
      'Sometimes a quick answer is worth more than the shortest way. **Weighted A*** multiplies the guess, for example by 2.',
      'The search runs more directly towards the goal. Its way can be longer.',
      'There is a limit: with our guesses and the weight 2, the way costs **at most twice** as much as the cheapest one.',
    ],
    `WEIGHTS (2 min)
The same 200 maps as on the slide before, with the octile guess. A finished cell stays finished, as in the program of C5.G1. A program that takes finished cells again finds shorter ways here and there, and works more.

THE LAST ROW is a search that looks only at the guess and ignores the price so far. It is called greedy best-first search. For it there is no such limit.

THE BOUND: with the weight w and a guess like octile or the straight line, the way costs at most w times the cheapest price. C5.G3 has the exact condition. A bound says what is possible in the worst case. The table says what happened on our maps.

A GOOD USE for a robot with little time: start with a large weight, get a way at once, then repeat with a smaller weight as long as there is time. The method ARA* does this and reuses the old work (C5.G3).

QUESTION: "Which weight would you use in a game with 1,000 moving figures? And for a robot that drives for ten minutes?" A large one; and 1. A few milliseconds of computing are little against ten minutes of driving.`,
  );
  D.table(
    s,
    [
      ['Weight of the guess', 'Finished cells', 'Longer, on average', 'Longer, worst map'],
      ['**1**  (plain A*)', '23.9%', '0', '0'],
      ['**1.5**', '9.2%', '2.6%', '17.8%'],
      ['**2**', '7.1%', '4.4%', '32.5%'],
      ['**5**', '5.8%', '9.1%', '43.0%'],
      ['**only the guess**', '5.2%', '10.2%', '43.0%'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.3, 1.45, 1.64, 1.64], fs: 17, rowH: [0.75, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.card(s, 5.7, 5.3, 7.03, 0.95);
  D.txt(s, 'From 1 to 2 the search saves much, from 2 to 5 little.', { x: 5.95, y: 5.3, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, 'Own measurement, 200 random maps, octile guess. Finished cells compared with Dijkstra.', 5.7, 6.45, 7);
  D.deeper(s, 'C5.G3', 'Weights in numbers');

  // animation: C5_part1_pictures_grid_search.py, part "trap"
  s = D.slide(
    'Text left',
    'A* can walk into a trap, too',
    [
      'Between A and B stands a counter with three sides. The guess knows nothing about it, so all cells inside look good.',
      '**A*** fills the whole pocket before it looks around the outside. It finishes 123 cells. Its way of 12.2 m is the shortest on this grid.',
      'A search that follows **only the guess** finishes 86 cells and takes a way of 13.0 m.',
    ],
    `THE TRAP (2 min)
ASK: "Why does A* go into the pocket at all?" Because the cells in the pocket are nearer to B than the cells outside. Only when the pocket is full, the cells outside have the smallest sums.

COMPARE: Dijkstra finishes 788 cells for the same way. So even here the guess helps.

On a map where the guess is misleading, A* comes close to Dijkstra. The number of cells depends on how misleading the map is, not only on its size.

LOOK FORWARD: the quick planner of C5.3 sees only the surroundings and keeps no list of alternatives. If it drives into such a pocket, it is stuck. A* leaves the pocket because the cells outside are still waiting in its queue.`,
  );
  await H.fig(s, M + 'topic1_trap.gif', 'Animation: A and B on two sides of a U-shaped counter. A* fills the pocket and then finds the short way around, the greedy search takes a longer way', {
    key: 'A* stays correct because it also counts the **price so far** and keeps the alternatives waiting.',
  });

  // animation: C5_part1_pictures_grid_search.py, part "string"
  s = D.slide(
    'Text left',
    'Pull the string tight',
    [
      'The way on the grid has corners where a robot has no reason to turn. Imagine it as a string and pull at both ends.',
      '**The recipe:** stand at A. Which is the farthest point of the way that you can see? Go straight there. Repeat.',
      '45 points become 7. The way shrinks from 25.7 m to 24.4 m.',
      'The string changes the side of an obstacle only where a free straight line leads past it. So it need not be the shortest way of all.',
    ],
    `STRING PULLING (3 min)
Violet: the way on the grid, 25.7 m, 45 points. Amber: after pulling, 24.4 m, 7 points: start, goal and five corners.

HOW TO TEST "CAN I SEE IT": is the straight line between the two points free? It is the same test as for the rays of a laser scanner.

DEMONSTRATION: a real string and four chairs in the classroom. Two students pull. Everybody sees that the string consists of straight parts, and that all corners are at obstacles.

QUESTION: "Is the pulled string always the shortest way of all?" No. If the search on the grid went around the wrong side of a large table, no free straight line leads past the other side, and the string stays where it is.`,
  );
  await H.fig(s, M + 'topic1_string.gif', 'Animation: the way on the grid with many small corners is pulled tight until only five corners remain');

  // picture: C5_part1_pictures_grid_search.py, part "string"
  s = D.slide(
    'Text left',
    'After pulling, test again',
    [
      'A string has no width, but our robot is 40 cm wide. The pulled way passes a shelf at 3 cm: **the robot would hit it**.',
      'So the same recipe is used with the size of the robot. A straight line is allowed only when it keeps 20 cm from everything.',
      'Now the way is 24.7 m long and its middle stays at least 27 cm away.',
      'The shortest possible way for this robot would be 24.3 m.',
    ],
    `TEST AGAIN (3 min)
This mistake is easy to make: the search respects the walls, a later step makes the way "nicer", and the result is not tested again.

NUMBERS: pulled for a point: 24.4 m, smallest distance 3 cm. Pulled for a disc with a radius of 20 cm: 24.7 m, 8 points, smallest distance 27 cm. The shortest possible way for this disc consists of straight lines and of arcs around the corners. We calculated it with 48 short pieces for a full circle: 24.3 m.

The same rule holds for every later step: rounding corners, smoothing for an arm (B2, part 2 of C5), changing the speed.

GO DEEPER: C5.G4 compares the grid, the string, a search that pulls while it searches (Theta*), and the true shortest way.`,
  );
  await H.fig(s, P + 'topic1_string_robot.png', 'The corner of a shelf twice: on the left the pulled way passes so close that the robot hits the shelf, on the right the way was pulled for a robot 40 cm wide and keeps its distance', {
    key: 'Every step that changes a way needs a **new collision test**, with the size of the robot.',
  });
  D.deeper(s, 'C5.G4', 'Paths at any angle');

  // animation: C5_part1_pictures_grid_search.py, part "repair"
  s = D.slide(
    'Text left',
    'A door is locked: repair or start again?',
    [
      'The robot is on its way when a door is locked (red). Many prices of the first search are still right. **D* Lite** keeps them and repairs the others.',
      'For the locked door it repairs 468 cells. A new search needs 538.',
      'For a trolley in the way it repairs 5 cells. A new search needs 46.',
      'So repair pays most for small changes near the robot. In its default settings, Navigation 2 searches anew about once per second.',
    ],
    `REPAIR OR NEW (3 min)
The animation shows the case with the door. Amber: cells that the repair touches. The search runs from B to the robot, because B does not move. The first plan had finished 220 cells.

MEASURED on this map: a trolley in the way: repair 5 cells, new search 46, the way stays 11.6 m long. A locked door: repair 468, new search 538, the way grows from 11.6 to 24.6 m.

ON 200 RANDOM MAPS: a small thing 3 cells ahead of the robot: the repair needs fewer cells in 76% of the cases. A block near the goal: in 49%. C5.G3 has the numbers.

HISTORY: D* (Anthony Stentz, 1994) was made for robots that drive through unknown terrain and discover the map while driving. D* Lite (Sven Koenig and Maxim Likhachev, 2002) gives the same ways with a simpler program.

NAVIGATION 2 is the navigation software of ROS 2. In its default settings the global planner is asked about once per second while the robot drives (documentation, December 2026).

QUESTION: "On which robot would you repair?" On one with a large map, a weak computer and many small surprises.`,
  );
  await H.fig(s, M + 'topic1_repair.gif', 'Animation: the robot is on its way to B, a door on the way is locked, the search repairs its prices and finds a longer way through another door');
  D.deeper(s, 'C5.G3', 'Repair in numbers');

  s = D.slide(
    'Title only',
    'Which search for which job?',
    null,
    `SUMMARY TABLE (3 min)
Go through it as a quiz: read the last column aloud, let the students name the search.

"A SAFE GUESS" has two properties. It is never higher than the true rest of the way, and from one place to the next it falls by at most the price of this step. The second property is called consistent (C5.G2), and with 0 at the goal the first one follows from it. The program of C5.G1 needs both, because it never takes a finished cell again. D* Lite needs them, too, between any two places, because the robot moves (Koenig and Likhachev, 2002). Our three guesses have both, each for its own moves. A guess that is only admissible is enough for an A* that takes finished cells again.

BREADTH FIRST: if every step costs the same, a simple queue is enough and no sorting is necessary.
JUMP POINT SEARCH (Harabor and Grastien, 2011) is not in the table: on grids where every free cell has the same price it leaves out most cells and is much faster than A*. With different prices it does not work directly.

QUESTION FOR THE CLASS: "The robot is to visit the nearest of 20 parcels. Which search?" Dijkstra, once, from the robot.

GO DEEPER: cars and other vehicles that cannot turn on the spot need cells with a direction and moves with a curve: C5.G5.`,
  );
  D.table(
    s,
    [
      ['Search', 'What it does', 'Is the way the cheapest?', 'Good for'],
      ['**Breadth first**', 'spreads step by step', 'if all steps cost the same', 'small puzzles, “is there a way?”'],
      ['**Dijkstra**', 'the cheapest place first', 'yes, without negative prices', 'the nearest of many goals'],
      ['**A***', 'price so far + guess', 'yes, with a safe guess', 'one start, one goal'],
      ['**Weighted A***', 'trusts the guess more', 'no, but there is a limit', 'a quick answer'],
      ['**D* Lite**', 'repairs an old search', 'yes, with a safe guess', 'large maps, small changes'],
      ['**Theta***', 'pulls the string while searching', 'no, but often shorter', 'ships, large halls'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 3.4, 3.3, 3.33], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '“Cheapest”: on this graph, for these prices. “Safe”: never too high, consistent (C5.G2).', { x: 0.6, y: 5.75, w: 12.1, h: 0.4, fontSize: 17 });
  src(s, `${cites('dijkstra1959', 'hart1968', 'pohl1970', 'koenig2002', 'nash2007')}.`, 0.6, 6.4);
  D.deeper(s, 'C5.G5', 'Vehicles with a curve');

  // ════════════════ C5.2
  D.section('C5.2 Random points and trees', 'C5.2');

  // animation: C5_part1_pictures_sampling_planners.py, part "o2"
  s = opener(
    'C5.2',
    'Throw random points',
    ['An arm with six joints has far too many states for a list. So we stop listing them. We throw random points and connect those that work.'],
    'About 45 minutes',
    `Transition slide.
The animation shows a random tree. It starts at the red point and knows nothing about the room. The colour shows how many steps a branch is away from the start.

Ask: "Does it look like something from nature?" Roots, lightning, blood vessels. "Which rule makes it grow into the empty places first?" Keep the question open. The answer comes in this topic.

In lecture B2 such a tree planned the movement of an arm. Today we look inside.`,
  );
  await D.fit(s, M + 'slide21_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a tree grows from one point into all corners of a square');

  s = D.slide(
    'Text left',
    'Every new number makes the grid explode',
    [
      'Take 100 steps for every number of the state. A place on the floor (x, y) gives 100 × 100 = 10,000 cells. With an angle: one million.',
      'An arm with six joints: 100⁶ cells, a one with twelve zeros. A program that finishes ten million cells per second needs **28 hours** for all of them. With seven joints: 116 days.',
      'This growth is called the **curse of dimensionality**.',
    ],
    `THE EXPLOSION (4 min)
CALCULATE TOGETHER: 100 squared = 10,000 cells, at 10 million per second = 1 millisecond. 100 to the third = 1 million = 0.1 seconds. To the fourth: 100 million = 10 seconds. To the fifth: 10 billion = 1,000 seconds, 17 minutes. To the sixth: 10 to the 12th = 100,000 seconds = 28 hours. To the seventh: 10 to the 14th = 10 million seconds = 116 days.

MEMORY: one byte per cell for six joints is a thousand gigabytes.

The chart has a logarithmic axis: each bar stands for 100 times as many cells as the one before. With a normal axis only the last bar would be visible.

"But A* does not look at all cells!" Right. With a good guess and coarse steps, grids are used in more than three dimensions, too. But a guess that is good in seven dimensions, with obstacles, is hard to find.

QUESTION: "Is it enough to use 10 steps per joint instead of 100?" Then seven joints give only ten million cells. But one step is 36 degrees: a hand 85 cm away from the joint jumps by half a metre and could pass through an obstacle between two cells.

The term "curse of dimensionality" comes from Richard Bellman, who worked on such tables in the 1950s.`,
  );
  bar(s, ['10⁴', '10⁶', '10⁸', '10¹⁰', '10¹²', '10¹⁴'], [['Cells', [1e4, 1e6, 1e8, 1e10, 1e12, 1e14], 't']], 5.7, 1.35, 7.03, 3.55, {
    dir: 'col', title: 'Cells for 2 to 7 numbers, 100 steps each: every bar is 100 times the one before', log: 10, lo: 1, hi: 1e15, show: false, cf: 17, gap: 40,
    alt: 'Bar chart with a logarithmic axis: two numbers give ten thousand cells, seven numbers a one with fourteen zeros',
  });
  three(s, [['0.1 s', 'floor with angle: 3 numbers', X.OK], ['28 h', 'arm with 6 joints', 'B9770E'], ['116 days', 'arm with 7 joints', X.A]], 5.05, 1.3);
  src(s, 'Own calculation: ten million cells per second, all cells finished once.', 5.7, 6.5, 7);

  // animation: C5_part1_pictures_sampling_planners.py, part "prm"
  s = D.slide(
    'Text left',
    'Road map: build it once, ask it often',
    [
      '**1.** Throw random points into the room. Points inside an obstacle go away.',
      '**2.** Connect each point with its nearest neighbours, if the straight line between them is free.',
      '**3.** A question comes: from A to B. Connect both with the map and search it, for example with A*.',
      'Steps 1 and 2 take most of the time, but only once. This is a **probabilistic road map**, PRM.',
      'When an obstacle moves, the map must be tested again.',
    ],
    `ROAD MAP (4 min)
In the animation: 177 random points were tried, 150 of them were free. 600 lines between them. Then three questions with ways of 14.0 m, 12.8 m and 16.8 m.

The shortest possible way for the first question is 12.0 m. The road map gives 14.0 m, because it can only go over its own points. With more points the way can become shorter. It never becomes longer if the old points and lines stay on the map. A new map with more points, thrown again, can also give a longer way.

THE EXPENSIVE PART is the test of the lines: is the whole line free? For an arm this means a collision test of all links in many positions.

GOOD FOR: a cell in a factory where nothing moves except the arm, and a thousand tasks per day.
NOT GOOD FOR: a kitchen. Chairs, doors and people change every minute. (There are versions that test a line only when a way needs it. They are called lazy.)

HISTORY: Kavraki, Svestka, Latombe and Overmars, 1996.`,
  );
  await H.fig(s, M + 'topic2_prm.gif', 'Animation: random points are thrown into a room with walls and columns and connected to a road map; then three ways are found on the same map');
  three(s, [['150', 'free points, once', X.S], ['600', 'free lines, once', X.S], ['3', 'questions so far', X.T]], 5.4, 1.1);
  src(s, `${D.cite('kavraki1996')}.`, 5.7, 6.57, 7);

  // picture: C5_part1_pictures_sampling_planners.py, part "step"
  s = D.slide(
    'Text left',
    'One step of a growing tree',
    [
      'For a single question no map of everything is needed. A **tree** grows from the start.',
      '**1.** Throw a random point.',
      '**2.** Find the point of the tree that is nearest to it.',
      '**3.** Grow from there one step towards the random point, here 45 cm. If the step is free, it belongs to the tree.',
      'In 5 of 100 attempts take the goal instead of a random point. So the tree also tries to reach B.',
    ],
    `ONE STEP (3 min)
Let the students explain the three pictures in their own words.

The step has a fixed length. The random point is only a direction. It does not become part of the tree, unless it is nearer than one step.

STEP 3 HAS A TEST: the whole short line must be free, with the size of the robot.

THE 5 IN 100 is called goal bias. We measured the median number of attempts for the room of the next slide: with 0% 340 attempts, with 5% 232, with 20% 194, with 50% 220, with 80% 446. A little helps. Too much, and the tree runs against the wall in front of the goal again and again.

WHERE ARE THE DIMENSIONS? The three steps are the same for 2 and for 12 numbers. Only "nearest" and "is it free" must be written for the machine.

A SMALL EXPERIMENT IN CLASS: the board is the room, one dot in the middle. Students call random coordinates, one person draws a step from the nearest dot.`,
  );
  await H.fig(s, P + 'topic2_step.png', 'Three pictures: a random point beside a small tree, the nearest point of the tree is marked, a new branch of 45 cm grows towards the random point', {
    key: 'The method is called **RRT**: rapidly exploring random tree.',
    src: `${D.cite('lavalle1998')}.`,
  });

  // animation: C5_part1_pictures_sampling_planners.py, part "rrt"
  s = D.slide(
    'Text left',
    'A tree for one question',
    [
      'The room has two walls with a gap and some columns. The first attempts are shown slowly.',
      'After 213 attempts a branch reaches B. Going back from branch to branch gives the way.',
      'It is 14.1 m long and full of corners. The shortest possible way has 12.0 m.',
      'Another start number of the random generator, the **seed**, gives another tree and another way.',
    ],
    `RRT (3 min)
The amber dot is the random point, the dashed line shows the direction.

IN THIS RUN: 213 attempts, a way of 14.1 m. The robot is a point with a safety distance of 6 cm. The shortest possible way, 12.04 m, was calculated with another method: the graph of the corners that see each other (C5.G4).

HISTORY: Steven LaValle, 1998. RRT-Connect (Kuffner and LaValle, 2000) grows two trees, one from the start and one from the goal, that grow towards each other. This is the version from lecture B2.

QUESTION: "Is the way the same tomorrow?" Only with the same seed, the same program and the same room. In a factory people want an arm to move in the same way every time. Then keep a way that was tested and use it again, but only as long as nothing in the cell has changed: a new fixture, another gripper or another part needs a new collision test. And the planner knows no people. They stay outside, behind the guard or another protective device (E3).`,
  );
  await H.fig(s, M + 'topic2_rrt.gif', 'Animation: a random tree grows from A through two gaps to B; the way found is 14.1 m long and has many corners');
  three(s, [['213', 'attempts', X.T], ['14.1 m', 'found by this tree', 'B9770E'], ['12.0 m', 'would be possible', X.OK]], 5.42, 1.15);

  // animation: C5_part1_pictures_sampling_planners.py, part "pull"
  s = D.slide(
    'Text left',
    'Why does the tree run into empty space?',
    [
      'Two trees, 900 steps each, no step longer than 10 cm. They differ in how a step is chosen.',
      '**Left:** first choose a point of the tree, then a random direction. The tree stays a small ball.',
      '**Right:** first throw a point into the room, then grow from the nearest point of the tree.',
      'A tip with much empty space around it is the nearest one for many random points. So it grows more often.',
    ],
    `THE PULL OF EMPTY SPACE (3 min)
Show the animation and ask first: "What is different?" Then give them one minute to find the reason in pairs.

THE GEOMETRY: every point of the tree owns the part of the room that is nearer to it than to all others (its Voronoi region). Its chance to be chosen is the share of this area. Tips at the edge have large regions, points in the middle tiny ones.

THE NUMBERS: the room is divided into 15 x 15 boxes. We count the boxes that contain a point of the tree. In the picture 4% and 75%. Over 30 trees: 3 to 5% and 71 to 78% (the smallest and the largest value).

A SMALL SECOND DIFFERENCE: on the left every step is exactly 10 cm. On the right 188 of the 900 steps are shorter, because there the random point was nearer than one step. So the right tree has less length and still reaches more.

LINK TO MACHINE LEARNING: an agent that adds a little random noise to its actions behaves like the left tree. It trembles around the place that it knows. Exploration needs a goal that is far away.`,
  );
  await H.fig(s, M + 'topic2_empty.gif', 'Animation: two trees with 900 steps each; the left one stays a small ball in the middle, the right one reaches all corners of the square', {
    key: 'No rule says “explore”. It follows from **“the nearest point grows”**.',
  });

  // picture: C5_part1_pictures_sampling_planners.py, part "many"
  s = D.slide(
    'Text left',
    'The same question, 1,000 answers',
    [
      'One run says little about a method that uses chance. So we asked 1,000 trees the same question, each with another seed.',
      'Half of the ways are longer than 15.1 m: this is the **median**. Without the 100 shortest and the 100 longest ones, they lie between 14.1 and 16.8 m: the middle 80%.',
      'The shortest possible way (amber) has 12.0 m. No tree came near it: the best way was 13.2 m long.',
    ],
    `1,000 ANSWERS (3 min)
The picture shows the ways of 100 of the 1,000 trees.

NUMBERS over 1,000 trees: median 15.1 m, middle 80% from 14.1 to 16.8 m, smallest 13.2 m, largest 20.7 m. 77% of the ways are more than 20% longer than the shortest one.

ASK: "A paper reports that its planner found a way of 13.3 m. What do you ask the authors?" How many runs? What is the median? What is the spread? How long did it take?

WHY SO LONG? Each branch goes in the direction of a random point. Later points can never repair an early detour. The next slides show two ways out of this.`,
  );
  await H.fig(s, P + 'topic2_many.png', 'One hundred ways found by one hundred random trees between A and B, spread like a cloud, with the shortest possible way in the middle', {
    key: 'Judge a random planner by **many runs**: the median and the spread.',
    src: 'Own simulation, 1,000 trees. The picture shows 100 of them.',
  });

  // chart: C5_part1_numbers_all.py, part "rrt"
  s = D.slide(
    'Text left',
    'No answer is not a no',
    [
      'How long do we have to wait for a tree? Half of the 1,000 trees found a way within 232 attempts. The slowest one needed 1,047.',
      'If there is no way, the tree grows until somebody stops it. It cannot say “impossible”, only “not found yet”.',
      'A* on a grid can say it: when no cell is waiting any more, there is no way **on this grid**.',
      'So a random planner needs a time limit.',
    ],
    `WAITING FOR LUCK (3 min)
The chart: the room from the animation, 1,000 different seeds, attempts until the first way. Median 232, 95% within 486, fastest 85, slowest 1,047.

THE WORDS
Complete: finds a way if there is one, and says no if there is none. A* on a grid is complete for this grid.
Probabilistically complete: if there is a way, the chance to find it goes towards 1 with more attempts. RRT and PRM are, under conditions that C5.G6 lists.

START AGAIN AFTER A WHILE? We calculated it from the 1,000 recorded runs, with 20,000 random draws. Starting anew after 300 attempts makes the slow cases slower (95% within 785 instead of 486). Four independent trees that grow at the same time help: the first of them is ready after 160 attempts per tree (median), 95% within 239.

QUESTION: "A robot arm at a customer stops with 'planning failed'. What do you tell the customer?" It means: not found in 5 seconds. Possible reasons: the goal itself touches something, the distance that the planner has to keep is too large, the passage is too narrow, or bad luck. Test them in this order.

LOOK AT THIS ON THE SCREEN, with the drawing and the point cloud. Nobody reaches into the area of the robot to look. The arm stands still because it has no plan, and with the next plan it moves. If somebody must go near it: arm down on a support, power disconnected, checked (E3). And do not make the distance smaller only to get a plan.`,
  );
  {
    const h = J.rrt.histogram;
    bar(s, ['0–100', '100–200', '200–300', '300–400', '400–500', '500–600', '600–700', '> 700'], [['Trees', [...h.slice(0, 7), h.slice(7).reduce((a, b) => a + b, 0)], 't']], 5.7, 1.35, 7.03, 3.85, {
      dir: 'col', title: '1,000 trees, the same question', xt: 'Attempts until the first way', cf: 14, df: 16, gap: 25, hi: 460,
      alt: 'Bar chart: 7 trees need up to 100 attempts, 328 up to 200, 400 up to 300, 173 up to 400, 47 up to 500, 22, 14 and 9 need more',
    });
  }
  three(s, [['232', 'attempts: half of the trees are ready', X.T], ['486', 'attempts: 95 of 100 trees are ready', 'B9770E'], ['1,047', 'attempts: the slowest tree', X.A]], 5.3, 1.3);
  D.deeper(s, 'C5.G6', 'What “complete” means');

  // picture: C5_part1_pictures_sampling_planners.py, part "starstep"
  s = D.slide(
    'Text left',
    'RRT*: ask the neighbours',
    [
      'The numbers are the length of the way from the start. A new point (amber) asks all points inside a circle around it.',
      '**First question:** through whom is my way the shortest? 4 + 5 = 9 is better than 7 + 3 = 10, although the point with 7 is nearer.',
      '**Second question:** would one of you be better off through me? One neighbour had 14. Through the new point it is 9 + 4 = **13**, so it changes its branch.',
    ],
    `RRT STAR (3 min)
The usual tree would connect the new point with the nearest point, the one with 7, and get 10. It would leave the 14 as it is.

THE PICTURE is drawn to scale: the small numbers at the lines are their lengths. The circle has a radius of 5.6, so the points with 4, 7 and 14 are asked, and the one with 5 is too far away.

THE FIRST QUESTION is the same comparison as in Dijkstra's algorithm: is the way through here cheaper?

THE SECOND QUESTION is called rewiring. When a branch changes, all points behind it become cheaper as well.

THE STAR has the same meaning as in A*: the result can reach the best one. Here only under conditions, and only with ever more points. The next slides say which.

Each question needs a collision test of a line. In our room RRT* tests about 12,500 lines for 4,000 attempts, the plain tree 3,800.`,
  );
  await H.fig(s, P + 'topic2_star_step.png', 'Two pictures: a new point chooses the neighbour that gives it the shortest way, 9 instead of 10; then a neighbour changes from 14 to 13 through the new point', {
    key: 'The tree corrects itself with every new point. The method is called **RRT***.',
    src: `${D.cite('karaman2011')}.`,
  });

  // animation: C5_part1_pictures_sampling_planners.py, part "star"
  s = D.slide(
    'Text left',
    'The tree straightens itself',
    [
      'The same room, now with RRT*. The first way is as crooked as before.',
      'But the tree goes on. After 4,000 attempts its branches run almost straight away from A, around the columns.',
      'In this run the way ends at 12.2 m. The shortest possible way has 12.0 m.',
      'It gives a usable way early and a shorter one later. Such a method is called **anytime**: you decide when to stop.',
    ],
    `COMPARE THE TREES (2 min)
Go back to the tree of RRT for a moment. There the branches look like roots. Here they look combed: every branch is nearly the shortest way from A to its end.

ANYTIME is useful for robots: the time until the robot must move is limited, but not known beforehand.

THE COST: every new point asks many neighbours. In our program, 4,000 attempts of RRT* take 21 ms, the first way of the plain tree 0.7 ms (one core of a notebook, compiled program).`,
  );
  await H.fig(s, M + 'topic2_star.gif', 'Animation: the tree of RRT* fills the room, its branches become straight, and the way from A to B shrinks to 12.2 m', {
    key: 'More attempts, a shorter way: every point asks **all points around it**.',
  });

  // chart: C5_part1_numbers_all.py, part "star"
  s = D.slide(
    'Text left',
    'How fast does the way get shorter?',
    [
      '200 runs in the same room. The middle line is the median. Between the outer lines lie 80% of the runs.',
      'After 1,000 attempts half of the ways are below 13.6 m, after 4,000 below 12.24 m.',
      'The first metre comes quickly, the last centimetres slowly.',
      'With more and more attempts the length approaches the shortest one, **if** the circle around each point is large enough. After any fixed time some detour remains.',
    ],
    `THE RESULT WITH ITS SPREAD (3 min)
THE NUMBERS: 200 runs. Median, and the middle 80% in brackets:
700 attempts: 14.1 m (13.3 to 15.7)
1,000: 13.6 m (13.0 to 14.8)
2,000: 12.7 m (12.5 to 13.0)
3,000: 12.4 m (12.3 to 12.5)
4,000: 12.24 m (12.18 to 12.33). The worst run then had 12.42 m.

THE LINE AT THE BOTTOM is the shortest possible way: 12.04 m.

THE CONDITION: the circle in which a new point asks may shrink while the tree grows, but not too fast. If it shrinks too fast, the way stays too long for ever. C5.G7 has the formula and an experiment with circles that are too small.

"ASYMPTOTICALLY OPTIMAL" is the word in the literature: the length goes to the shortest one when the number of points goes to infinity.`,
  );
  {
    const x = J.star.x.filter((v) => v >= 700),
      k = J.star.x.indexOf(x[0]);
    lines(
      s,
      x,
      [
        ['90% of the runs are below', J.star.high.slice(k), 'BDB7E6'],
        ['Median', J.star.mid.slice(k), 't'],
        ['10% are below', J.star.low.slice(k), 'BDB7E6'],
        ['Shortest possible', x.map(() => 12.04), 'k'],
      ],
      5.7, 1.35, 7.03, 5.0,
      { title: 'Length of the way in metres', xt: 'Attempts', x0: 500, xu: 500, xf: '#,##0', x1: 4000, lo: 12, hi: 16, unit: 1, ls: 3, alt: 'Line chart: the median length falls from 14.1 m after 700 attempts to 12.24 m after 4,000; the shortest possible way is 12.04 m' },
    );
  }
  src(s, 'Own simulation, 200 runs in the room of the last slides.', 5.7, 6.5, 7);
  D.deeper(s, 'C5.G7', 'How large is the circle?');

  // picture: C5_part1_pictures_sampling_planners.py, part "cut"
  s = D.slide(
    'Text left',
    'Or: cut the corners, then test again',
    [
      'A plain tree is quick. Its crooked way can be improved afterwards.',
      'Choose two random places on the way. If the straight line between them is free, **with the size of the robot**, it replaces the piece between them. Repeat.',
      'After 100 attempts to cut, half of our 1,000 ways are below 12.26 m.',
      'A cut changes the side of an obstacle only where a free straight line leads past it. A way on the wrong side of a large block usually stays there.',
    ],
    `CUTTING CORNERS (3 min)
Violet: the way of the tree, 14.1 m. Amber: the same way after the cuts, 12.3 m.

NUMBERS over 1,000 trees: before 15.1 m (median). After 100 attempts to cut 12.26 m, middle 80% from 12.13 to 12.76 m, worst 14.5 m. After 300 attempts 12.11 m. All ways were tested again afterwards: every one keeps the 6 cm.

TIME: tree 0.74 ms, 100 cuts 0.04 ms, on one core. RRT* needs 21 ms for a similar length. In THIS room the plain tree with cuts is the better choice.

WHEN IS IT NOT? When there are several ways around large obstacles, and the first tree takes a long one. We built such a room: before and after the cuts 26% of the ways go around the wrong side, with RRT* after 4,000 attempts 0.2%. C5.G7 has the picture.

LINK TO B2: the arm planner there also smooths its way, and every smoothed way must be tested again.`,
  );
  await H.fig(s, P + 'topic2_cut.png', 'The crooked way of a random tree and the same way after its corners were cut: almost straight lines from gap to gap');
  three(s, [['15.1 m', 'median of 1,000 trees', 'B9770E'], ['12.26 m', 'median after 100 cuts', X.OK], ['0.8 ms', 'for tree and cuts together', X.T]], 4.95, 1.3);
  src(s, 'Own simulation, 1,000 trees, one core of a notebook, compiled program.', 5.7, 6.45, 7);

  // picture: C5_part1_pictures_sampling_planners.py, part "doors"
  s = D.slide(
    'Text left',
    'Narrow doors are hard to hit',
    [
      'A random point has to lead a branch into the door. The narrower the door, the rarer this is.',
      'We let 1,000 trees with at most 1,000 attempts each look for the way. The robot keeps 6 cm of distance on each side.',
      'A **second tree** that starts at the goal helps much.',
      'An arm that reaches into a shelf has the same problem.',
    ],
    `NARROW PASSAGES (4 min)
THE EXPERIMENT: a room of 10 x 6 m, a wall with one door in the middle, start and goal in opposite corners. A door of 20 cm has only 8 cm of useful width, because every line must keep 6 cm on both sides.

RESULTS, one tree / two trees, share of 1,000 runs that found a way within 1,000 attempts:
100 cm: 99.9% / 100%. 60 cm: 98.6% / 100%. 50 cm: 95.9% / 100%. 40 cm: 89.1% / 99.6%. 30 cm: 72.9% / 96.3%. 25 cm: 58.5% / 90.0%. 20 cm: 38.7% / 72.7%.

WHY IT IS WORSE IN HIGH DIMENSIONS: if the passage is one tenth of the space in every dimension, a random point hits it with a chance of 1/10 in one dimension, 1/100 in two, and 1/10,000,000 in seven.

WHAT PEOPLE DO: a second tree. More points near obstacles (C5.G8). For the last centimetres of an arm a straight movement under program control (B2).

A GRID HAS NO SUCH PROBLEM: if free cells lead through the door, A* finds them. In two dimensions this is a good argument for A*.`,
  );
  await H.fig(s, P + 'topic2_doors.png', 'Three rooms with a door of 100, 50 and 20 cm. The tree passes the first door after 106 attempts, the second after 388, the third not within 1,000.');
  D.table(
    s,
    [
      ['Found within 1,000 attempts', 'Door 100 cm', '50 cm', '20 cm'],
      ['**One tree** from A', '99.9%', '95.9%', '[[a|38.7%]]'],
      ['**Two trees,** from A and B', '100%', '100%', '[[p|72.7%]]'],
    ],
    { x: 5.7, y: 3.6, w: 7.03, colW: [3.1, 1.5, 1.2, 1.23], fs: 17, rowH: [0.72, 0.62, 0.62] },
  );
  src(s, `Own simulation. Two trees: ${D.cite('kuffner2000')}.`, 5.7, 6.4, 7);
  D.deeper(s, 'C5.G8', 'Narrow passages');

  // picture: C5_part1_pictures_sampling_planners.py, part "tests"
  s = D.slide(
    'Text left',
    'Two free points, and a wall in between',
    [
      'The planner tests single points of a line. The robot drives the **whole** line.',
      'With a test every 40 cm the line jumps over the thin wall. With a test every 10 cm the wall is found here.',
      'A safe rule: make the walls fatter by **half of the largest distance** between two tests. Then no collision can hide between them.',
      'The rule costs space: narrow doors close earlier.',
    ],
    `BETWEEN THE POINTS (3 min)
A real and common mistake. An arm goes through a thin plate, although "the planner said it is free".

THE PICTURE: the line is 2.6 m long. With at most 40 cm between two tests it needs 8 tests, with at most 10 cm 27.

MEASURED in the room of the trees (walls 35 cm thick, round columns): 20,000 random lines of 2.6 m with two free ends. 10,380 of them hit something. Share of these collisions that the tests miss:
test every 80 cm: 21.8%, 40 cm: 3.8%, 20 cm: 1.4%, 10 cm: 0.5%, 5 cm: 0.26%. With walls that are fatter by half the distance: none of the 10,380. In a room with thin walls the tests would miss more.

WHY THE RULE IS SAFE: every point of the line is at most half a distance away from a tested point. If the tested point has more than this distance to every wall, the point between cannot touch.

FOR AN ARM the steps are angles, and the hand moves much farther than the shoulder: 2 degrees at the shoulder are 3 cm at a hand 85 cm away. The step has to be chosen for the fastest point of the arm.

Methods that test the whole movement at once come in part 2.

QUESTION: "Does A* on a grid have the same problem?" Less, because a cell is blocked as soon as anything touches it. But a diagonal step between two blocked corners is the same trap.`,
  );
  await H.fig(s, P + 'topic2_tests.png', 'The same line through a thin wall three times: with a test every 40 cm the wall is missed, with a test every 10 cm it is found, with a margin of 20 cm it is found again', {
    key: 'Even with a test every 5 cm we missed **0.26%** of 10,380 collisions. With the margin we missed none.',
    src: 'Own simulation: 20,000 random lines in the room of the trees. The wall in the picture is thinner.',
  });

  s = D.slide(
    'Title only',
    'Grid or random points?',
    null,
    `SUMMARY OF C5.2 (3 min)
Let the class decide for each machine first:
A vacuum cleaner in a flat: grid (x, y).
An arm with six joints in front of a shelf: two trees, then cutting and smoothing.
An arm in a closed cell that never changes, 1,000 different tasks per day: road map.
A drone in a forest with x, y, z: a grid is possible (100 x 100 x 100 = one million cells), trees as well.
A car: x, y and direction, with rules for steering. This is the first topic of part 2.

"UP TO 3 OR 4" is a rule of thumb and depends on the size of the cells, the guess and the computer.

THE LAST ROW is important. No method gives a result that can go directly to the motors. The way has corners and no times.`,
  );
  D.table(
    s,
    [
      ['', 'Grid with A*', 'Road map (PRM)', 'Tree (RRT)', 'Tree that corrects itself (RRT*)'],
      ['**Numbers in the state**', 'few: up to 3 or 4', 'many', 'many', 'many, but slower'],
      ['**Is the way the shortest?**', 'on this grid, yes', 'on its own points, yes', 'no', 'comes closer with more points'],
      ['**Can say “no way”?**', 'yes, for this grid', 'no', 'no', 'no'],
      ['**Good for**', 'robots on a floor', 'many questions, fixed world', 'one question, arms', 'when the length matters'],
      ['**Afterwards**', 'pull the string, test again', 'cut corners, test again', 'cut corners, test again', 'smooth, test again'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.45, 2.3, 2.45, 2.25, 2.68], fs: 16, rowH: [0.72, 0.75, 0.75, 0.75, 0.75, 0.75] },
  );
  D.txt(s, 'The result is always a list of points. It becomes a movement in B1, B2 and part 2.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 18 });

  // ════════════════ C5.3
  D.section('C5.3 Local planning', 'C5.3');

  // animation: C5_part1_pictures_local_planner.py, part "o3"
  s = opener(
    'C5.3',
    'The map does not know the cat',
    ['The plan was good when it was made. Then a cat lies down in the way. A second planner looks only two seconds ahead, ten times per second.'],
    'About 35 minutes',
    `Transition slide.
The dotted line is the global plan. The robot does not follow it blindly. Around the robot you see a fan of short lines. Each one is a possible movement for the next two seconds. Red ones would hit something or come closer to it than 3 cm. The green one has most points.

Ask: "How do YOU walk through a crowded station?" You know the platform, that is the global plan, and you look at the next five metres. You do not make a new plan of the station for every suitcase.

The orange discs move. They are not on the map.

SAY THIS AT THE BEGINNING: everything in this topic is about driving well. Neither of the two planners is a protective device, not for the cat and not for a person. Near people and animals a separate safety function has to stop the robot (E3), and nobody tests a planner with an animal or with their own body.`,
  );
  await D.fit(s, M + 'slide31_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot follows a dotted path and avoids moving discs with a fan of possible movements in front of it');

  s = D.slide(
    'Text top',
    'Two planners, two clocks',
    ['The **global planner** thinks in metres, the **local planner** in speeds. Below them the motors have their own, very fast loop.'],
    `TWO CLOCKS (3 min)
The times are typical values for an indoor robot. They are settings, not laws.

THE GLOBAL PLANNER works on the map of the whole building. Its result is a path without times.
THE LOCAL PLANNER works on a small window around the robot that the sensors fill right now. Its result is a pair of speeds: forward and turning. In ROS it is called the controller.
THE MOTOR CONTROL (A2) makes sure that the wheels really turn at these speeds.

A PICTURE: a company. The director plans the year, the team leader plans the day, the worker looks at the screw.

QUESTION: "Which of the three must never be late?" The lower, the stricter. A global plan that is one second late is annoying. A motor loop that is 10 milliseconds late can shake the robot.`,
  );
  D.table(
    s,
    [
      ['', 'How often', 'What it sees', 'What it gives'],
      ['[[t|Global planner]]', 'about once per second', 'the map of the whole building', 'a path: a list of points'],
      ['[[a|Local planner]]', '10 to 20 times per second', 'a few metres around the robot, from the sensors', 'two speeds: forward and turning'],
      ['[[g|Motor control]]', '100 to 1,000 times per second', 'one wheel', 'a voltage for the motor'],
    ],
    { x: 0.6, y: 2.55, w: 12.13, colW: [2.3, 3.4, 3.6, 2.83], fs: 18, rowH: [0.55, 0.92, 0.92, 0.92] },
  );
  D.txt(s, 'The global planner knows the way and does not see the cat. For the local planner it is the other way round. **A robot needs both.**', {
    x: 0.6, y: 6.05, w: 12.1, h: 0.7, fontSize: 18,
  });

  // animation: C5_part1_pictures_local_planner.py, part "cat"
  s = D.slide(
    'Text left',
    'The cat sits down in the way',
    [
      'The robot follows the dotted global path. The cat is not on the map. The sensors see her when she is near.',
      'Ten times per second the local planner tries **102 movements** in its memory: where would the robot be in the next two seconds?',
      'It throws away every movement that hits something or comes closer than 3 cm, and gives points to the others. The best one is driven, for a tenth of a second.',
      'Then everything begins again.',
    ],
    `THE CAT (3 min)
The idea comes from the dynamic window approach, DWA (Fox, Burgard and Thrun, 1997): try only speeds that the robot can reach in a moment, given its limited acceleration. Our planner is a simplified relative. It tries 102 pairs of speeds and calculates how the robot approaches each of them (C5.G9).

WATCH THE NUMBER at the top: in open space every movement is allowed. Beside the cat up to 52 of the 102 are not, because they hit something or come closer than 3 cm.

COMPUTED: own simulation. The planner is given the place of the cat directly. No sensor is simulated. Speed at most 0.6 m/s, radius of the robot 20 cm. It arrives after 22.2 seconds and passes at 3.3 cm. The program allows 3 cm. For a real robot this is too close. Three slides later the weights change it, but no weight makes this planner a protection.

WHAT IT CAN MISS: the planner knows only what the sensors see and what the calculation tests. A cat that is not seen, or that jumps up, is not in the calculation.

PLAN TWO SECONDS, DRIVE A TENTH OF A SECOND, PLAN AGAIN: this pattern is called receding horizon or model predictive control. MPPI in lecture B1 uses the same pattern with many random movements.

A SMALL WORLD MODEL: "What would happen if I did this?" is asked 102 times, the results are judged, the best action is taken.`,
  );
  await H.fig(s, M + 'topic3_cat.gif', 'Animation: a robot drives along a dotted path; a cat lies in the way; a fan of possible movements turns partly red, and the robot passes beside the cat', {
    key: 'There is no rule for cats, only the test. And this planner **protects no cat and no person** (E3).',
    src: `Own simulation, a simplified form of the method of ${D.cite('fox1997')}.`,
  });

  // picture: C5_part1_pictures_local_planner.py, part "movements"
  s = D.slide(
    'Text left',
    '102 movements for the next two seconds',
    [
      'The wheels take two orders: a forward speed and a turning speed.',
      'The program combines 6 forward speeds with 17 turning speeds: 6 × 17 = 102.',
      'If both stay the same, the robot drives a circle, a straight line, or turns on the spot (B1). At the beginning it still has to speed up.',
      'So every line in the picture is a movement that this robot can really do.',
    ],
    `102 MOVEMENTS (2 min)
At the moment of the picture the robot drives 0.36 m/s straight on. The lines show where its middle would be after two seconds.

17 of the 102 order the forward speed zero: the robot brakes, rolls on for about 5 cm, and then turns on the spot or stands still. These short lines are not drawn. With such a movement the robot can wait. But it is tested like all others: close to a wall even braking can be too late. So “brake” is an order of the program and no emergency stop.

THE LIMITS in our simulation: speed at most 0.6 m/s, limited acceleration forwards and in turning. The robot cannot reach every pair of speeds at once. The program calculates the short time of speeding up as well.

QUESTION: "Why not straight lines in all directions?" Because a robot with two driven wheels cannot drive sideways. A planner that offers movements the wheels cannot make gives plans that nobody can drive.`,
  );
  await H.fig(s, P + 'topic3_movements.png', 'A robot from above with a fan of 102 curved lines in front of it, one of them straight and marked with 0.6 m/s', {
    key: 'The local planner plans with **speeds**. So its plan can be driven at once.',
  });

  // picture: C5_part1_pictures_local_planner.py, part "fan"
  s = D.slide(
    'Text left',
    'How the movements get points',
    [
      'One moment from the animation. Every movement that keeps the 3 cm gets a **score** with three parts.',
      '**Progress:** how much nearer does it come to a point on the global path about 1.5 m ahead?',
      '**Distance:** the smallest gap to an obstacle. More than half a metre brings no further points.',
      '**Speed:** the forward speed.',
      'Each part is multiplied by a **weight**. People choose the three weights.',
    ],
    `THE SCORE (3 min)
OUR WEIGHTS: a = 1 for progress, b = 0.8 for distance, c = 0.3 for speed.

EXACTLY: progress = distance to the point on the path now, minus the distance to it after the two seconds, in metres. It can also be negative. The point lies 1.3 to 1.8 m ahead: the program takes the 26th point of the path after the nearest one. Distance = smallest gap along the movement, at most 0.5 m. Speed in m/s.

ASK: "Why is the distance limited to 0.5 m?" Otherwise the robot would like empty halls so much that it would not go near a door.

A COLLISION IS NOT A LOW SCORE. A movement that comes nearer than 3 cm to something is thrown away before the points are counted. This is the difference between blocked and expensive from C5.1 again.

IN NAVIGATION 2 the parts of the score of the planner DWB are small programs called critics. You choose which ones vote and how strongly.`,
  );
  await H.fig(s, P + 'topic3_fan.png', 'The robot in front of the cat with its fan of movements. Three of them are marked: A passes beside the cat, B is short, C ends at the cat.');
  H.formula(s, 'C5_part1_eq_dwa', null, 5.7, 5.2, 7.03, 0.95, { fs: 22 });
  D.deeper(s, 'C5.G9', 'The method in formulas');

  // picture: C5_part1_pictures_local_planner.py, part "fan"
  s = D.slide(
    'Text left',
    'A wins, and C is not allowed',
    [
      'With the weights 1, 0.8 and 0.3:',
      '**A** goes well forward. It passes the cat at only 4 cm: 1.09 + 0.8 × 0.04 + 0.3 × 0.60 = **1.30**.',
      '**B** is slow and keeps 26 cm. It gets 0.79 points.',
      '**C** would bring most progress, but it touches the cat. So it gets no points at all.',
      'The robot follows the points. If 4 cm are too close for you, change the weights or the limit of 3 cm. Neither of them protects the cat.',
    ],
    `CALCULATE TOGETHER (3 min)
A: 1.09 + 0.8 x 0.04 + 0.3 x 0.60 = 1.09 + 0.03 + 0.18 = 1.30
B: 0.51 + 0.8 x 0.26 + 0.3 x 0.24 = 0.51 + 0.21 + 0.07 = 0.79
C: progress 1.19, more than A. But it hits the cat.

A is the best of all movements that are allowed at this moment. B is an example that we picked.

ASK: "Which weight must change so that B gets more points than A?" The weight b of the distance: 1.09 + 0.18 + 0.04 b = 0.51 + 0.07 + 0.26 b gives b = 0.69 / 0.22 = 3.14. There both have the same number of points, and above it, for example with 3.2, B has more than A. B does not win even then: among all 102 movements a slow curve away from the cat now has the most points. The next slide shows what such a weight does to the rest of the drive.

THE LIMIT OF 3 CM is a number in a program. It holds only if the place of the cat, the drive and the calculation are right. No limit and no weight replaces a separate stop near people and animals (E3).

LINK TO MACHINE LEARNING: this is a linear model with three features. The weights can be learned from people who drive the robot by hand.`,
  );
  await H.fig(s, P + 'topic3_fan.png', 'The same moment: movement A passes the cat closely, B is short and slow, C ends at the cat');
  D.table(
    s,
    [
      ['Movement', 'Progress', 'Distance', 'Speed', 'Score'],
      ['[[k|A]]', '1.09 m', '0.04 m', '0.60 m/s', '[[k|1.30]]'],
      ['[[t|B]]', '0.51 m', '0.26 m', '0.24 m/s', '0.79'],
      ['[[a|C]]', '1.19 m', 'touches', '0.60 m/s', '[[a|not allowed]]'],
    ],
    { x: 5.7, y: 5.1, w: 7.03, colW: [1.35, 1.25, 1.35, 1.45, 1.63], fs: 16, rowH: [0.38, 0.38, 0.38, 0.38] },
  );

  // picture: C5_part1_pictures_local_planner.py, part "weights"
  s = D.slide(
    'Text left',
    'The weights decide how careful it is',
    [
      'The same robot and the same path. Only the weight of the distance changes.',
      '[[a|0:]] it passes the table at 4 cm.',
      '[[s|0.8:]] it keeps 12 cm and is as fast.',
      '[[t|4:]] it does not go through the door. In front of the door it drives to and fro, still after 10 minutes. The door is 70 cm wide, and in the open part of the room it gets more points.',
      'If a robot “does not want to” do something, look at the weights first.',
    ],
    `THE WEIGHTS (3 min)
Own simulation. The weights for progress and speed stay at 1 and 0.3. The robot is 40 cm wide, the door 70 cm. In the middle of the door 15 cm remain on each side.

ALL VALUES (weight of the distance, distance to the round table, time)
0: 4 cm, 22.4 s. 0.2: 4 cm, 22.4 s. 0.8: 12 cm, 22.1 s. 1.6: 24 cm, 22.3 s. 2.4: 14 cm, 23.2 s. 2.8: 25 cm, 51.9 s. 3, 4 and 6: not through the door within 10 minutes.

WHY IT STOPS: with the weight 4 the open part of the room is worth 4 x 0.5 = 2.0 points. In the door the distance is at most 0.15 m: 0.6 points. The progress of a single movement cannot repay this difference.

THE WORD: a place where every small change makes things worse, although a better place exists farther away, is called a local optimum.

A PRACTICAL RULE: change one weight at a time, by a factor of 2, and always test the same three places: a door, a corridor, an open hall. Nobody is in the area of the robot during these tests, because every new weight can give a new behaviour. Write the results down.`,
  );
  await H.fig(s, P + 'topic3_weights.png', 'Three ways of the robot from A to B through a door: with the weights 0 and 0.8 it arrives, with the weight 4 it moves to and fro in front of the door');
  three(s, [['4 cm', 'weight 0: from the table', X.A], ['12 cm', 'weight 0.8: from the table', X.S], ['no arrival', 'weight 4, after 10 minutes', X.T]], 4.6, 1.3);
  src(s, 'Own simulation. A round robot 40 cm wide.', 5.7, 6.15, 7);

  // animation: C5_part1_pictures_local_planner.py, part "person"
  s = D.slide(
    'Text left',
    'A person is not a post',
    [
      'The planner tests the next two seconds. But the person will not be in the same place then.',
      '**Left:** the planner takes the person for a post. It turns to the side to which the person walks, and they touch.',
      '**Right:** it expects that the person walks on with the same speed, and lets the person pass.',
      'In 124 simulated meetings, the first planner touched the person 58 times, the second not once.',
    ],
    `PREDICTION (4 min)
Own simulation. The person walks at a constant speed across the way. The planner and the weights are the same on both sides. The only difference: on the right the place of the person is calculated for every moment of the movement: place + speed x time.

IN THE ANIMATION: left they touch, right the smallest gap is 13 cm.

MANY MEETINGS: 4 walking speeds x 31 starting times = 124. The person always walks evenly along the same line. As a post: 58 touches. With prediction: none, smallest gap 3 cm. Then we let the person STOP on the way: 9 places x 6 starting times = 54 meetings. As a post 17 touches, with the prediction still 1. A prediction is a guess.

People stop, turn, or talk to a friend. A constant speed is a simple prediction. In the tests of Schoeller and others (2020), with recorded walks of people, it kept up with several learned networks of that time.

A gap of 13 cm is no comfortable distance for a person. Politeness is another part of the score. E2 looks at robots among people.

A robot that expects danger everywhere finds no movement at all and stands still in a crowd. This is called the freezing robot problem (Trautman and Krause, 2010).

THIS PLANNER IS NOT A SAFETY SYSTEM, neither the left one nor the right one. "Not once in 124" was calculated with a person who keeps the same speed, and with a robot that knows the place of the person exactly. It is no proof for a real person. A robot among people needs a separate, tested safety function that sees them and stops the motors, with a zone that grows with the speed (E3). A low speed alone protects nobody. Never test such a program with a person who walks in front of the robot. Use a soft dummy on a rope.

FOR THE SENSORS: the robot must know HOW FAST things move, and not only where they are. This is a new task for the sensors (C3).`,
  );
  await H.fig(s, M + 'topic3_person.gif', 'Animation: a person crosses the way of the robot. On the left the robot turns into the way of the person and touches, on the right it lets the person pass', {
    key: '**Neither planner protects a person.** Near people a separate safety function must stop the robot (E3).',
    src: `Own simulation. ${cites('scholler2020', 'trautman2010')}.`,
  });
  D.deeper(s, 'C5.G9', 'Planning with time');

  // animation: C5_part1_pictures_local_planner.py, part "stuck"
  s = D.slide(
    'Text left',
    'Clever for two seconds, blind for ten',
    [
      'Somebody has put up new shelves (brown). The old global plan leads straight into the pocket between them.',
      'The local planner follows the plan to the end of the pocket. There it turns and moves slowly to and fro.',
      'Every movement out of the pocket first leads away from the path and gets fewer points than staying inside.',
      'We waited 10 minutes in the simulation. The robot was still in the pocket.',
    ],
    `STUCK (3 min)
ASK BEFORE THE NEXT SLIDE: "What would you change?" Collect ideas: look farther ahead, turn by chance, drive back, ask the global planner.

From second 14 on the robot mostly creeps, a few centimetres per second. Now and then it makes a small turn inside the pocket and comes back. In 10 minutes it does not leave an area of 60 x 90 cm.

COMPARE WITH A* IN THE POCKET (C5.1): A* also went into the pocket, but only in the calculation. It had a queue with alternatives. The local planner keeps no list. Every tenth of a second it sees the same picture and decides the same.

"COULD WE LOOK 20 SECONDS AHEAD?" With the same movement for 20 seconds the robot would drive in circles. With a new decision every two seconds there are 102 x 102 x ... = 102 to the power of 10 combinations. This is the curse of dimensionality again. A global plan is the cheap way to look far ahead.`,
  );
  await H.fig(s, M + 'topic3_stuck.gif', 'Animation: the robot follows its old path into a pocket between new shelves and does not get out again', {
    key: 'The local planner sees the shelves, but **not the way around them**.',
    src: 'Own simulation.',
  });

  // animation: C5_part1_pictures_local_planner.py, part "stuck"
  s = D.slide(
    'Text left',
    'A new global plan leads out',
    [
      'One more rule helps: **less than 12 cm in five seconds**, then ask the global planner again, now with the shelves on the map.',
      'The robot turns, leaves the pocket and arrives after 54 seconds.',
      'Real programs try several things in a fixed order: clear old obstacles from the local map, plan again, turn, wait, drive back a little.',
      'If nothing helps, the robot has to report it and ask a person.',
    ],
    `OUT OF THE POCKET (2 min)
Own simulation: new plan at 32.8 s, arrival after 53.6 s. The smallest gap is 5 cm.

CHOOSING THE RULE: "the forward speed is zero" would not work. In the pocket the forward speed is zero in 38% of the moments, but never for longer than one second, and the robot keeps turning. In normal driving it is sometimes zero for a moment, too, for example in front of a person. So the rule measures how far the robot has come in five seconds. A robot that waits for a person also comes no farther. Then a new plan does no harm. Too strict a rule asks for a new plan at every slow turn, too loose a rule waits too long.

Navigation 2 calls such actions recovery behaviours. Which ones are used, and in which order, stands in a behaviour tree (C6).

DRIVING BACK is not harmless: many robots have no sensors at the back. The program may do it only where it has tested the space behind the robot. Where people can be, the protective device must watch this direction as well. If it does not, the robot does not drive back. A low speed alone protects nobody.

CLEARING THE LOCAL MAP can also delete a person whom the sensor does not see at this moment. So clear only what the sensors see as empty now.

THE PERSON WHO COMES TO HELP must know that the robot can start again by itself with the next plan. First switch it to stop and make sure that it cannot start, then push it or lift the thing away.

QUESTION: "Why not ask the global planner ten times per second and leave out the local one?" The global planner gives a path without speeds and does not know the limits of the motors. And on a large map it is too slow for a cat.`,
  );
  await H.fig(s, M + 'topic3_newplan.gif', 'Animation: with a new global plan the robot leaves the pocket and drives around the shelves to the goal', {
    key: 'Local and global planner **help each other**. One alone fails here.',
    src: 'Own simulation.',
  });

  s = D.slide(
    'Text left',
    'See farther than you need to stop',
    [
      'A robot must be able to stop inside the space it has tested.',
      'During the **reaction time** t it drives on with the speed v. Then it brakes with the deceleration a.',
      'With v = 1 m/s, t = 0.2 s and a = 1 m/s²: 0.2 + 0.5 = **0.7 m**.',
      'At double speed the reaction takes twice the way, the braking **four times**. So a faster robot must look farther ahead.',
    ],
    `THE WAY TO STOP (3 min)
CALCULATE ONE ROW TOGETHER: 2 m/s: 2 x 0.2 = 0.4 m, and 2 squared / (2 x 1) = 2 m. Together 2.4 m.

REACTION TIME: camera or laser, computer, network and brake together. 0.2 seconds is an example. Measure it on your robot.

THE LAST COLUMN is what our planner of C5.3 tests: the movement of the next two seconds at constant speed. It is longer than the way to stop in the first three rows, but the reserve shrinks: at 4 m/s the robot needs 0.8 + 8 = 8.8 m and tests only 8 m. Then two seconds are not enough.

ON A SLIPPERY FLOOR, with a load, or downhill the deceleration is smaller. With 0.5 m/s^2 the robot at 1 m/s needs 1.2 m.

FOR A CAR: 50 km/h = 13.9 m/s, deceleration 6 m/s^2, 0.2 s: 2.8 + 16.1 = 18.9 m.

THINGS THAT COME TOWARDS THE ROBOT: this formula is only the way of the robot. From 1 m/s it needs 0.2 s + 1 s = 1.2 s to stand still. A person who walks 1.6 m/s towards it comes 1.92 m closer in this time. So 0.70 + 1.92 = 2.62 m are used up, and not 0.7 m. 1.6 m/s is the walking speed that the standard for protective devices calculates with (E3).

This is the calculation behind a plan. A safety function needs its own calculation after the standard for the machine, with more parts than here (E3). Nobody measures the way to stop by standing in front of the robot.`,
  );
  H.formula(s, 'C5_part1_eq_stop', ['reaction + braking'], 5.7, 1.35, 7.03, 1.3, { fs: 30, split: 4.3, size: 20 });
  D.table(
    s,
    [
      ['Speed', 'Reaction, 0.2 s', 'Braking, 1 m/s²', 'Way to stop', 'Tested in 2 s'],
      ['0.5 m/s', '0.10 m', '0.13 m', '**0.23 m**', '1 m'],
      ['1 m/s', '0.20 m', '0.50 m', '**0.70 m**', '2 m'],
      ['2 m/s', '0.40 m', '2.00 m', '**2.40 m**', '4 m'],
      ['4 m/s', '0.80 m', '8.00 m', '[[a|8.80 m]]', '[[a|8 m: too short]]'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [1.05, 1.45, 1.5, 1.4, 1.63], fs: 16, rowH: [0.72, 0.52, 0.52, 0.52, 0.52] },
  );
  D.card(s, 5.7, 5.85, 7.03, 0.75);
  D.txt(s, 'This holds for things that stand still. A **person** walks almost 2 m while the robot stops from 1 m/s.', { x: 5.95, y: 5.85, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Title only',
    'The same parts in Navigation 2',
    null,
    `NAMES IN PRACTICE (3 min)
Navigation 2 (Nav2) is the navigation software of ROS 2. The table shows a part of its planners and controllers, after the documentation for ROS 2 Lyrical, December 2026. A planner can be exchanged with a few lines in the settings file.

WHERE TO BEGIN with a round robot on wheels indoors: NavFn or Smac 2D for the global plan, Regulated Pure Pursuit if the way is mostly free, MPPI or DWB if things move or stand in the way.

NONE OF THESE PARTS PROTECTS PEOPLE. They are programs for driving well, and a separate safety function stops the robot (E3).

NAMES: NavFn = navigation function, the wave of prices from C5.1. DWB = the successor of the DWA planner. MPPI = model predictive path integral (B1): by default 1,000 random movements of 56 steps.

QUESTION: "Our robot is a rectangle of 120 x 60 cm that turns on the spot. Which global planner?" The Smac planners with a direction in the state can use the true outline. NavFn treats the robot as a circle.

If you let an AI assistant write such a settings file, check every name against the documentation: names have changed between the versions.`,
  );
  D.table(
    s,
    [
      ['Part', 'Name', 'Idea', 'Look at it when …'],
      ['**Global**', 'NavFn, Smac 2D', 'Dijkstra or A* on the costmap', 'the robot is round, more or less'],
      ['**Global**', 'Theta*', 'A* that pulls the string', 'there is much open space'],
      ['**Global**', 'Smac Hybrid-A*, Smac State Lattice', 'A* with movements the robot can really do', 'it is a car, or a long robot'],
      ['**Local**', 'Regulated Pure Pursuit', 'follows a point ahead (B1)', 'the path is free'],
      ['**Local**', 'DWB', 'a fan of movements, critics give points', 'you want to see and tune every part'],
      ['**Local**', 'MPPI', 'many random movements, weighted average (B1)', 'many things stand or move in the way'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.1, 3.2, 4.2, 3.63], fs: 16, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.txt(s, 'None of these parts protects people (E3).', { x: 0.6, y: 6.05, w: 12.1, h: 0.4, fontSize: 18 });
  src(s, 'Documentation of Nav2 (2026), edition for ROS 2 Lyrical. Checked in December 2026.', 0.6, 6.5);

  s = D.slide(
    'Title only',
    'The robot behaves strangely. Where do you look?',
    null,
    `DETECTIVE WORK (4 min)
Show only the left column first. Let small groups decide for each case: map, localisation, global planner, local planner. Then compare.

1. ALONG THE WALL: the global plan has no price for the distance (the orange way of the first topic).
2. STOPS IN FRONT OF A WIDE DOOR: the walls are too fat, or the weight for the distance is too large. Look at the costmap: is there a free channel in the door? The margin must still cover the radius of the robot, the error of its drive and a reserve. If the door is then closed, it is too narrow for this robot. Neither the margin nor the weight protects people, so making them smaller is only allowed because a separate safety function does that (E3).
3. LEFT AND RIGHT: two movements have almost the same score, and the winner changes ten times per second.
4. AVOIDS SOMETHING THAT IS NOT THERE: a person was there, and the cells have not been cleared. Clear only cells that a sensor sees as empty now. A cell that no sensor sees can still have somebody in it.
5. BESIDE THE CORRIDOR: the localisation is wrong. The planner did its work.
6. CIRCLES AROUND THE GOAL: the robot must stop within 1 cm, but it can only reach 3 cm.

THE METHOD: put the map, the costmap, the global path and the local movements into one picture (RViz, lecture C1) and look which of them is wrong FIRST. Then change one number.`,
  );
  D.table(
    s,
    [
      ['What you see', 'Look at', 'What to try'],
      ['It drives along the wall, although there is space', 'global planner', 'make cells near walls more expensive'],
      ['It stops in front of a wide door', 'costmap, weights', 'less weight for the distance; margin not larger than needed'],
      ['It moves left and right and does not decide', 'local planner', 'a small bonus for the last movement'],
      ['It drives around something that is not there', 'costmap', 'clear cells that the sensors see as empty'],
      ['It drives a good path, but 30 cm beside the real one', 'localisation', 'correct the position (C3, C4)'],
      ['It circles around the goal and does not stop', 'settings', 'allow a larger distance to the goal'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.9, 2.1, 5.13], fs: 17, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );

  // ════════════════ exercise and wrap-up
  D.section('Exercise and wrap-up', 'C5');

  // animation: recording of the exercise world, C5_shared_exercise_pictures.py film1
  s = D.slide(
    'Text left',
    'This week in simulation: through the labyrinth',
    [
      'A hall of 6 × 4 m has a narrow door and a long way around. The floor is a screen: it shows every cell that the search looks at.',
      '**Guess before you open the world,** because the first run starts by itself. The robot has a radius of 13 cm. The walls on its map have no extra width. Does it arrive without touching a wall?',
      '**1.** Unzip **C5_1_through_the_labyrinth.zip**. Open **worlds/labyrinth.wbt** in Webots and press play.',
      '**2.** A **control panel** opens in your browser. Put it beside the Webots window.',
    ],
    `THE EXERCISE (3 min)
The recording shows experiment 6: the robot wants to go through the narrow door, sees a box there from 60 cm away, puts it on its map, plans again from where it stands, and takes the long way.

ON THE FLOOR: violet = cells the search looked at. Orange = blocked cells, the plan may not use them. Amber = the plan. White = where the robot really drove.

Tested with Webots R2027a. It needs only Python and no downloads. Open the world once on your own computer before the lecture. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

THE ROBOT is a disc with a radius of 13 cm. It is moved along by the program with limits for its speed. It has no wheels with friction, and it knows exactly where it is. How a real robot follows a path is the topic of B1.

THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is the run "no margin" of experiment 1: the robot touches a wall after 1.8 seconds. So collect the guesses first, and do not tell the result.

THE LINE "NO MARGIN PROTECTS PEOPLE" in the panel is meant seriously: people are not on the map, and they move (E3).

ASK FOR MORE GUESSES before anybody starts: "The hall has 60 x 40 = 2,400 cells. How many does Dijkstra look at?" (2,197.) "The robot has a radius of 13 cm. Is an extra width of 15 cm enough?"`,
  );
  await H.fig(s, M + 'simulation_labyrinth.gif', 'Recording: a robot drives through a small labyrinth in Webots, the floor shows the searched cells; at the narrow door it sees a box, plans again and takes the long way', {
    key: 'The floor shows what the program **looked at**, what it **planned**, and where the robot **drove**.',
    src: 'Exercise in Webots R2027a.',
  });

  // pictures: C5_shared_exercise_pictures.py panel1
  s = D.slide(
    'Text left',
    'The control panel',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the values for you.',
      '**This run** shows the hall from above. Below it: the gap between the edge of the robot and the nearest wall or box.',
      'After each run, compare three numbers: the cells, the length of the planned way, and the smallest gap.',
      'Every run becomes a line of a table.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press "no margin", wait for the result.

THE PICTURES: on the left experiment 1 before the run. On the right a run with values that are in none of the six experiments (margin 22 cm, four neighbours, extra price 5), so that the picture gives no result away. The colours of the map are those of the floor: violet = cells the search looked at, orange = blocked cells, amber = the plan. The dark line is where the robot really drove.

"Fast" at the top runs the simulation faster than real time. "Real time" is better for watching.

The same values give the same result, on every computer. So the students can compare their numbers with ours.`,
  );
  await D.fit(s, P + 'exercise_panel_first.png', 5.7, 1.35, 3.4, 4.1, 'Control panel in the browser: experiment 1 is open. It asks which margin is the first one that works, offers four answers, and has four buttons.');
  await D.fit(s, P + 'exercise_panel_run.png', 9.25, 1.35, 3.48, 5.4, 'Control panel after a run with other values: a map with the searched cells, the plan and the way of the robot, and below it the gap to the nearest wall or box.');

  s = D.slide(
    'Text left wide',
    'Six settings',
    [
      'The six settings stand under **Your own values** in the panel, and at the top of the program **way.py**.',
      'Whoever prefers the program changes them there. The panel never changes the file.',
      'The search is one function, Dijkstra and A* in one, almost line by line the program of C5.G1.',
    ],
    `THE SETTINGS (1 min)
THE PROGRAM: controllers/way/way.py. The six values at the top have the same names as in the table. After a change, save the file and reset the simulation.

MARGIN is measured from the wall to the centre of a cell. A cell whose centre is nearer to a wall is blocked. A diagonal step is allowed only if the two cells beside it are free, too.

FEAR is the extra price of a cell near a wall. It fades away within 30 cm. With FEAR = 5 the cells right beside a wall, whose centres are 5 cm away from it, cost about five times as much as a free cell. With MARGIN = 0.20 these cells are blocked, and the highest price is about 2.5.

DIAGONAL is not part of the six experiments. With False the robot has four neighbours. We measured with MARGIN = 0.20: 1,380 cells and a way of 10.10 m with Dijkstra, 886 cells with "manhattan", which is then a safe guess.`,
  );
  D.table(
    s,
    [
      ['In way.py', 'At the start', 'What it is'],
      ['**HEURISTIC**', '"none"', 'The guess: "none" (Dijkstra), "euclid" (straight line), "octile", "manhattan"'],
      ['**WEIGHT**', '1.0', 'Multiplies the guess'],
      ['**MARGIN**', '0.0', 'Extra width of the walls in metres'],
      ['**DIAGONAL**', 'True', 'Eight neighbours. False: four'],
      ['**FEAR**', '0.0', 'Extra price near the walls'],
      ['**SURPRISE**', 'False', 'True: a box stands in the narrow door'],
    ],
    { x: 6.95, y: 1.35, w: 5.78, colW: [1.65, 1.2, 2.93], fs: 15, rowH: [0.48, 1.05, 0.55, 0.75, 0.75, 0.55, 0.75] },
  );
  D.card(s, 0.6, 5.0, 6.1, 1.3);
  D.txt(s, 'The same values give the **same result**. So you can compare your numbers with ours.', { x: 0.85, y: 5.0, w: 5.6, h: 1.3, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers 1 to 6 are the numbers in the panel and in the README. In the program the same experiments are the changes in the second column. From number 3 on the margin is 0.20 and stays there.

Write the prediction down before you press Run. A wrong prediction is the interesting one: it shows where your picture of the search is not right yet.

If students work alone, tell them to stop here. The results are on the next slides.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'In way.py', 'Write down before you run it'],
      ['**1  How large must the margin be?**', 'MARGIN = 0.0, 0.10, 0.15, 0.20', 'The robot has a radius of 13 cm. Which margin works first?'],
      ['**2  Even safer**', 'MARGIN = 0.25, 0.30, 0.70', 'The narrow door is 50 cm wide. What happens?'],
      ['**3  Four guesses**', 'MARGIN = 0.20 and HEURISTIC = "none", "euclid", "octile", "manhattan"', 'Which one needs the fewest cells? Is the way still as short?'],
      ['**4  In a hurry**', 'as 3, "octile", WEIGHT = 1.5, 2, 5', 'How much longer does the way become?'],
      ['**5  Keep away from walls**', 'as 3, "octile", FEAR = 2, 5, 20', 'How much longer, how much farther from the walls?'],
      ['**6  A box in the door**', 'as 3, "octile", SURPRISE = True', 'What does the robot do?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.4, 4.3, 4.43], fs: 16, rowH: [0.48, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );

  s = D.slide(
    'Text left',
    'What we measured: the margin',
    [
      '**Experiments 1 and 2,** with Dijkstra.',
      'Without a margin the plan passes the walls too closely, and the robot crashes.',
      '**20 cm** is the first of our values that works.',
      'With **25 cm** the robot still fits through the middle of the door of 50 cm. With **30 cm** the door is closed. The long way is 3.6 m longer than with 20 cm.',
      'With **70 cm** the robot itself stands in a blocked cell.',
    ],
    `RESULTS 1 AND 2 (3 min)
All values measured in Webots R2027a with the exercise world. They are the same on every computer.

THE LAST COLUMN is the smallest distance between the edge of the robot and the nearest wall or box during the drive.

THE INTERESTING ROW is 15 cm: more than the radius of 13 cm, and still a crash. Ask for reasons before you show the next slide.

THE DOOR is 50 cm wide. In its middle there are cells whose centres lie exactly 25 cm from both sides. With MARGIN 0.25 they are still free, with 0.30 they are blocked.

0.10 AND 0.15 GIVE THE SAME PLAN. Beside a straight wall the centres of the cells lie 5, 15, 25 and 35 cm away from it, so a small change of the margin often changes nothing.`,
  );
  D.table(
    s,
    [
      ['MARGIN', 'What happens', 'Cells', 'Planned way', 'Smallest gap'],
      ['**0**', '[[a|crash]] after 1.8 s', '2,197', '8.47 m', ''],
      ['**0.10 m**', '[[a|crash]] after 2.3 s', '1,790', '8.79 m', ''],
      ['**0.15 m**', '[[a|crash]] after 2.3 s', '1,784', '8.79 m', ''],
      ['**0.20 m**', '[[k|arrives]] after 17.6 s', '1,376', '8.99 m', '9 cm'],
      ['**0.25 m**', '[[k|arrives]] after 17.8 s', '1,350', '9.10 m', '11 cm'],
      ['**0.30 m**', '[[k|arrives]] after 24.2 s', '972', '12.63 m', '20 cm'],
      ['**0.70 m**', 'no search', '0', '', ''],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.15, 2.4, 0.95, 1.33, 1.2], fs: 16, rowH: [0.72, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  src(s, 'Measured in Webots R2027a with the world of the exercise.', 5.7, 6.3, 7);

  // picture: C5_part1_pictures_local_planner.py, part "corner"
  s = D.slide(
    'Text left',
    'Why are 15 cm not enough?',
    [
      'The plan (dotted) passes the corner at 15 cm, and the robot has a radius of 13 cm. So the **plan** just fits.',
      'But the robot does not drive exactly on the plan. It steers to a point 25 cm ahead and **cuts the corner** (B1).',
      'With 20 cm of margin it cuts corners, too. But 9 cm remain at the closest one.',
      'So the margin must cover the size of the robot **and** the error of its drive.',
    ],
    `THE MISSING CENTIMETRES (3 min)
Left: margin 15 cm. The plan passes the corner at 15 cm, which leaves 2 cm beside the robot. The path of the centre (teal) leaves the dotted plan before the corner, and the disc touches the block. If we do not stop the robot, it would go up to 2 cm into the walls at three corners.

Right: margin 20 cm, at the corner where the robot comes closest to a wall. The plan now keeps 25 cm, because the centres of the cells lie 5, 15, 25 cm away from a wall. 25 - 13 = 12 cm would remain beside the robot. It cuts the corner, and 9 cm are left.

The pale cells are the blocked ones.

FOR A REAL ROBOT three errors add up: the error of the position (C3), the error of the drive (B1), and the error of the map (C4). Measure them, add them to the radius, then choose the margin. This margin keeps the robot off the walls. It protects no person: people are not on the map, and they move (E3).

TWO OTHER REPAIRS: look less far ahead (then the robot swings more easily, B1), or make cells near walls more expensive. Experiment 5 does this.`,
  );
  await H.fig(s, P + 'exercise_corner.png', 'Two corners. With a margin of 15 cm the robot leaves the dotted plan, cuts the corner and hits the block. With 20 cm it cuts a corner, too, and 9 cm remain.', {
    key: 'Margin = radius of the robot **+ error of the drive** + a reserve.',
    src: 'Calculated with the program of the exercise.',
  });

  s = D.slide(
    'Text left',
    'What we measured: the search',
    [
      '**Experiment 3:** octile saves 30% of the cells. Manhattan is too high here. That its way is as short was luck.',
      '**4:** the weight 5 saves 401 more cells and costs 3.5 m.',
      '**5:** The plan is 8 cm longer, and the smallest gap grows from 7 to 12 cm. This is our favourite.',
      '**6:** the robot sees the box from 60 cm away, plans again and takes the long way.',
    ],
    `RESULTS 3 TO 6 (4 min)
All with MARGIN 0.20, measured in Webots R2027a.

MORE VALUES
"euclid": 1,061 cells, 8.99 m, 17.1 s. WEIGHT 1.5: 754 cells, 9.40 m, 17.8 s. FEAR 2: 957 cells, 9.07 m, 12 cm. FEAR 20: 1,013 cells, 9.19 m, 12 cm.
WEIGHT 5 drives 23.4 s instead of 17.3 s. The search with 401 fewer cells saves only milliseconds.
SURPRISE: 965 cells in the first search, 817 in the second, together 1,782. First plan 8.99 m, second plan 8.15 m from the place where the robot stands. It drives 11.2 m in 22.7 s.

WHY DOES OCTILE SAVE ONLY 30% HERE? In the library it saved 84%. This hall is full of dead ends that look good to the guess.

EXPERIMENT 5 needs 17.6 s instead of 17.3 s. A third of a second for 5 cm more space.

The last column is measured from the edge of the robot to the nearest wall or box.`,
  );
  D.table(
    s,
    [
      ['With MARGIN 0.20', 'Cells', 'Planned way', 'Smallest gap'],
      ['**3**  "none" (Dijkstra)', '1,376', '8.99 m', '9 cm'],
      ['**3**  "octile"', '965', '8.99 m', '7 cm'],
      ['**3**  "manhattan"', '745', '8.99 m', '8 cm'],
      ['**4**  "octile", WEIGHT 2', '654', '9.65 m', '8 cm'],
      ['**4**  "octile", WEIGHT 5', '[[k|564]]', '[[a|12.50 m]]', '7 cm'],
      ['**5**  "octile", FEAR 5', '962', '9.07 m', '[[k|12 cm]]'],
      ['**6**  "octile", SURPRISE', '1,782', '8.99 m, then 8.15 m', '7 cm'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.95, 1.0, 1.73, 1.35], fs: 16, rowH: [0.72, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55, 0.72] },
  );
  src(s, 'Measured in Webots R2027a with the world of the exercise.', 5.7, 6.3, 7);

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask five students to complete the sentences.

THE THREAD again: a planner answers the question that you give it. States, moves, prices.

NEXT, part 2: a car cannot turn on the spot. An arm should move smoothly. A cleaner has to be everywhere, not only at a goal. A van needs a map of a country. And a network that has seen many plans can guess the next one.`,
  );
  takeaway(s, [
    ['C5.1', 'Say what a state is, what a move is and what it costs. The search answers exactly this question.', X.T],
    ['C5.1', 'A* looks first where the price so far plus a guess is smallest. The guess must not be too high.', X.INK],
    ['C5.1', 'Every step that changes a way needs a new collision test, with the size of the robot and the error of its drive.', X.A],
    ['C5.2', 'Random trees find ways where a grid would be too large. “Nothing found” does not mean “no way”.', X.S],
    ['C5.3', 'The global planner knows the way out, the local planner sees the cat. A robot needs both, and neither of them protects people.', X.T],
  ]);

  H.quiz(
    [
      {
        name: 'the search',
        ask: [
          'A round robot is 60 cm wide and shall keep 10 cm of space on each side. How wide must a door be?',
          'A floor of 30 × 20 m with cells of 5 cm. How many cells? How many states with 72 directions?',
          'The goal is 10 cells to the right and 4 cells up, eight neighbours. The octile guess? Is Manhattan allowed?',
          'A robot looks for the nearest of five charging stations. Dijkstra or A*?',
        ],
      },
      {
        name: 'trees and the cat',
        ask: [
          'A random tree has found nothing after 5 seconds. Is there no way?',
          'A program cuts the corners of a finished way. What has to follow?',
          'A robot drives 1.5 m/s, reacts in 0.2 s and brakes with 1 m/s². How far does it need to stop? Are 2 s of look-ahead enough?',
          'The robot stands in front of a wall. The goal is behind it, and the local planner works. What is missing?',
        ],
      },
    ],
    [
      '60 + 2 × 10 = **80 cm** at least. The walls become fatter by 30 + 10 = 40 cm.',
      '600 × 400 = **240,000 cells**. With 72 directions 17.3 million states.',
      '10 + 0.414 × 4 = **11.7**. Manhattan gives 14. That is too high when diagonal steps are allowed.',
      '**Dijkstra**, once, from the robot. The first station that is finished is the nearest one.',
      '**Not known.** The tree can only say “not found yet”. More time, or another seed.',
      'A new **collision test** along the whole way, with the size of the robot.',
      '1.5 × 0.2 + 1.5² / 2 = **1.43 m**. In 2 s it tests 3 m. Enough for things that stand still.',
      'A **new global plan** with this wall on the map.',
    ],
    `ANSWERS (4 min)
1. 60 cm + 2 x 10 cm = 80 cm at least. The walls are made fatter by 30 + 10 = 40 cm on each side. A door of 75 cm would be closed.
2. 30 m / 0.05 m = 600, 20 m / 0.05 m = 400: 240,000 cells. With 72 directions (every 5 degrees): 17,280,000 states.
3. dx = 10, dy = 4: 10 + 0.414 x 4 = 11.66. Manhattan 14. Straight line 10.8. With eight directions the Manhattan guess is too high.
4. Dijkstra, once, from the robot. It stops at the first station that is finished. A* with a guess for one station would need five searches. One search is enough if the guess is the smallest of the five guesses.
5. Not known. Test whether the goal itself is free and whether a passage is too narrow. Then try more time, another seed, or a second tree from the goal.
6. A new collision test of the whole lines, not only of the end points, with the size of the robot.
7. Reaction 1.5 x 0.2 = 0.30 m, braking 1.5 squared / (2 x 1) = 1.125 m, together 1.43 m. Look-ahead 1.5 m/s x 2 s = 3 m. Enough for things that stand still. With one second it would be 1.5 m: hardly enough. A person who walks 1.6 m/s towards the robot comes 1.6 x (0.2 + 1.5) = 2.72 m closer while it stops: 1.43 + 2.72 = 4.15 m. So this is no calculation for the protection of people (E3).
8. Every movement away from the wall makes the score worse. The robot needs a new global plan with this wall on the map. A longer look-ahead helps only with small pockets.`,
  );

  D.terms(
    [
      ['State', 'All numbers that describe the situation for the planner. For a round robot that turns on the spot: x and y.', 'C5.1'],
      ['Configuration space', 'All settings of a machine together, free or not. One setting has every number that you need to draw the machine: place, direction, joint angles.', 'C5.1'],
      ['Inflation', 'Making the walls on the map fatter by the radius of the robot. Then a round robot can be treated as a point.', 'C5.1'],
      ['Graph', 'Points with lines between them. A grid of cells and a road network are graphs.', 'C5.1'],
      ['Costmap', 'A map with a price in every cell. A plan avoids expensive cells and never enters blocked ones.', 'C5.1'],
      ['Path', 'A way, written as a list of points. It says nothing about speeds and times.', 'C5.1'],
      ['Dijkstra’s algorithm', 'A search that always continues from the cell with the smallest price so far. It finds the cheapest way on the graph if no price is negative.', 'C5.1'],
      ['A*', 'A search that always continues from the cell with the smallest sum of price so far and guess.', 'C5.1'],
      ['Heuristic', 'The guess in A*: the price that is probably still to come from a cell to the goal.', 'C5.1'],
      ['Admissible', 'A guess that is never negative and never higher than the true rest of the way. At the goal it is 0.', 'C5.1'],
      ['Weighted A*', 'A* with a guess that is multiplied by a number. It is faster, and its way can be longer, up to a limit.', 'C5.1'],
      ['D* Lite', 'A search that repairs its old result when the map changes.', 'C5.1'],
      ['Curse of dimensionality', 'With every further number in the state, a grid needs many times more cells.', 'C5.2'],
      ['Road map (PRM)', 'Random free points, connected by free lines. Built once, then searched for every question.', 'C5.2'],
      ['Random tree (RRT)', 'A tree that grows from the start towards random points until it reaches the goal.', 'C5.2'],
      ['RRT*', 'A random tree in which every new point also asks its neighbours for shorter ways. The way becomes shorter with time.', 'C5.2'],
      ['Seed', 'The start number of a random generator. The same seed gives the same random numbers.', 'C5.2'],
      ['Anytime method', 'A method that has a usable answer early and improves it as long as it may run.', 'C5.2'],
      ['Global planner', 'It knows the whole map and gives a path to the goal, about once per second.', 'C5.3'],
      ['Local planner', 'It sees the surroundings and gives the next speeds, 10 to 20 times per second. It is no protective device.', 'C5.3'],
      ['Dynamic window', 'The speeds that the robot can reach in the next moment. A local planner of this kind chooses only among these.', 'C5.3'],
      ['Score, weight', 'The points of a movement are the sum of its parts, each multiplied by a weight that people choose.', 'C5.3'],
      ['Prediction', 'A calculation of where a person or a thing will be in the next seconds.', 'C5.3'],
      ['Way to stop', 'Reaction time × speed, plus the way of braking. At double speed the braking takes four times the way.', 'C5.3'],
    ],
    `WORDS
For repetition at home, or for a quick quiz: read an explanation aloud, the class names the word.

The same words, with their Turkish names, are in the glossary of the book.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['dijkstra1959', 'hart1968', 'sri_shakey', 'pohl1970', 'koenig2002', 'nash2007', 'lozanoperez1983', 'kavraki1996', 'lavalle1998', 'kuffner2000', 'karaman2011', 'fox1997', 'scholler2020', 'trautman2010', 'nav2_docs', 'nav2_rpp', 'nav2_mppi'],
      },
      {
        head: 'Go deeper and notes',
        ids: ['dechter1985', 'stentz1994', 'likhachev2003', 'harabor2011', 'lozanoperez1979', 'pivtoraiko2009', 'dolgov2008', 'hsu1999', 'boor1999', 'hsu2003', 'solovey2020', 'silver2005', 'williams2017'],
      },
      {
        head: 'To read and watch next',
        ids: [['lavalle2006', 'Free online. Chapters 2, 5 and 6'], ['lynch2017', 'Free PDF from the authors. Chapter 10'], ['russell2020', 'Chapter 3'], ['redblob', 'An interactive page'], ['stachniss_teaching', 'Free video lectures']],
      },
      { head: 'Exercise and icons', ids: ['webots_github', 'material_icons'] },
      {
        head: 'Made for this course',
        lines: ['Pictures, animations, charts, exercise and all programs. Library, flat and cat are invented'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv, or on the page itself.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════ Go deeper
  D.deepOpener(
    [
      ['C5.G1', 'The search as a program', 'Eighteen lines of Python, typical mistakes, equal sums'],
      ['C5.G2', 'When may A* trust its guess?', 'Admissible, consistent, and what the program must do with finished cells'],
      ['C5.G3', 'Weights and repair, with numbers', 'The bound of weighted A*, first a quick way and then a better one, D* Lite'],
      ['C5.G4', 'Paths at any angle', 'Theta*, the pulled string, and the true shortest way on 200 maps'],
      ['C5.G5', 'Vehicles that cannot turn on the spot', 'States with a direction, moves with a curve: the state lattice'],
      ['C5.G6', 'What “complete” means', 'Three promises, and how the chance of failure falls'],
      ['C5.G7', 'When does RRT* reach the shortest path?', 'The size of the circle, and an experiment with circles that are too small'],
      ['C5.G8', 'Narrow passages', 'Where to throw the points, two trees, up to ten dimensions'],
      ['C5.G9', 'The dynamic window in formulas', 'Speeds that can be reached and stopped, the program, time as an axis'],
    ],
    `GO DEEPER
Nine items for readers who want the program, the conditions and the literature.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 2 of this lecture continues with C5.G10.`,
  );

  // ──────────────── G1. The program was run: C5_part1_code_test.py
  s = D.deep(
    'C5.G1',
    'Text left',
    'The search as a program',
    [
      'This item gives you a complete search in Python: Dijkstra and A* in one function.',
      '**cost** is the costmap: cell to price. Cells that are not in it are blocked. If **guess** returns 0, the search is Dijkstra.',
      'A cell can be in the queue twice, with an old and a new price. The old one is skipped.',
    ],
    `THE PROGRAM
Read it from the inside to the outside. The line "g = ..." is the heart: price of the new cell = price of this cell + length of the step x price of the ground.

neighbours(cell) gives pairs (new cell, length of the step): 1 for straight steps, 1.414 for diagonal ones. It must leave out a diagonal step when one of the two cells beside it is blocked. way_back follows the parents from the goal to the start and turns the list round.

heappop always gives out the smallest entry. Python compares the first number of the pair, then the second.

TEST START AND GOAL BEFORE THE CALL. With a blocked goal the program finishes every cell it can reach and returns None. A blocked start is not noticed at all.

RUN TIME: every cell is finished at most once. With n cells and 8 neighbours there are at most 8n entries in the queue, and each push and pop takes about log(n) comparisons: together n log n. Measured on one core of a notebook (December 2026), all 960,000 cells of a floor of 60 x 40 m finished: 2.5 s in Python, 0.06 s as a compiled program.

"done" makes the program finish each cell once, and "new in done" keeps the parent of a finished cell as it is. This is correct for the guesses of this lecture. C5.G2 has the condition.`,
  );
  D.code(
    s,
    `def search(cost, start, goal, guess):
    queue = [(guess(start), start)]
    price, parent, done = {start: 0}, {}, set()
    while queue:
        _, cell = heappop(queue)     # smallest sum
        if cell in done:
            continue
        done.add(cell)
        if cell == goal:
            return way_back(parent, goal)
        for new, step in neighbours(cell):
            if new in done or new not in cost:
                continue
            g = price[cell] + step * cost[new]
            if g < price.get(new, inf):
                price[new], parent[new] = g, cell
                heappush(queue, (g + guess(new), new))
    return None                      # no way`,
    5.7, 1.35, 7.03, 5.1, 14,
  );

  s = D.deep(
    'C5.G1',
    'Text top',
    'Mistakes that cost an evening',
    ['Most of these programs still find a way. So compare its price with that of a second method.'],
    `TYPICAL MISTAKES
1. DONE TOO EARLY: with done.add(new) next to heappush, the first way to a cell stays, even if a cheaper one comes later. With equal prices for all steps, breadth first and Dijkstra still find a shortest way, because the first way to a cell is then a shortest one. A* does not always: the guess can bring a longer way to a cell first. In 10,851 small random mazes with four neighbours and the Manhattan guess, A* with this mistake returned a way that was too long in 63 of them. The smallest one has 5 x 5 cells: a way of 7 steps instead of 5. With diagonal steps or a costmap Dijkstra goes wrong, too.
2. UNITS: the costmap counts in cells, the guess in metres, or the other way round. If the guess is 20 times too small, the search is almost Dijkstra. If it is 20 times too large, it is a greedy search.
3. MIRRORED: numpy arrays use [row, column], that is [y, x].
4. CORNERS: a diagonal step between two blocked cells that touch at a corner.
5. EQUAL NUMBERS: with square roots, two sums that should be equal can differ in the last digit. The way can then look different on another computer. Its price is the same.

A GOOD TEST: run Dijkstra and A* on 100 random maps and compare the prices of the ways. They must be equal, except for the last digits.`,
  );
  D.table(
    s,
    [
      ['Mistake', 'What you see', 'Correct'],
      ['A cell is “done” when it goes **into** the queue', 'ways that are too long on costmaps', 'done when it comes **out**'],
      ['Guess in metres, prices in cells', 'almost Dijkstra, or a greedy search', 'the same unit for both'],
      ['(row, column) and (x, y) mixed up', 'the way is mirrored or runs through walls', 'one order in the whole program'],
      ['Diagonal steps between two blocked corners', 'the robot scrapes along corners', 'forbid the step if a neighbour is blocked'],
      ['Diagonal steps cost 1', 'zigzag where straight on is shorter', '1.414'],
    ],
    { x: 0.6, y: 2.4, w: 12.13, colW: [4.4, 4.0, 3.73], fs: 16, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );

  // picture: C5_part1_pictures_grid_search.py, part "ties"
  s = D.deep(
    'C5.G1',
    'Text left',
    'Equal sums: which cell first?',
    [
      'In an open room many cells have **the same sum**. The order among them decides how much work is done.',
      'In this empty room of 48 × 24 cells, the search finishes 364 cells if it takes the cell far from B first, and 40 if it takes the cell near B first.',
      'Both ways have the same length.',
      'One change in the program: put **(round(sum, 6), guess, cell)** into the queue. With equal sums, the smaller guess comes out first.',
    ],
    `EQUAL SUMS
WHY SO MANY: between A and B lie many shortest ways with eight directions, all equally long. Every cell on one of them has the same sum.

WHY ROUND? The sums contain square roots, and two sums that should be equal often differ in the last digit. Then the last digit decides and not the rule. With the program exactly as printed on the slide before, this room needs 104 cells in one direction and 40 in the other. For the picture the sum was rounded to six digits for the order in the queue. The price itself is not rounded.

In our measurement with rounded sums, "first come, first served" gave 364 cells, too.

In a room with many obstacles the effect is small, because few cells have equal sums.

A related method, jump point search (Harabor and Grastien, 2011), uses the symmetry of these ways and leaves out most cells. It needs a grid on which every free cell has the same price.

Multiplying the guess by a number a little larger than 1, for example 1.001, has a similar effect. Then the bound of C5.G3 holds with this weight.`,
  );
  await H.fig(s, P + 'G1_ties.png', 'The same empty room twice: 364 coloured cells when the cell far from the goal comes first, 40 when the near one comes first', {
    key: '364 or 40 cells: the same algorithm, the same guess, **another order** among equal sums.',
    src: `Own measurement. Jump point search: ${D.cite('harabor2011')}.`,
  });

  // ──────────────── G2
  s = D.deep(
    'C5.G2',
    'Text left',
    'Admissible: why A* finds a cheapest way',
    [
      'This item gives you the conditions under which A* returns a cheapest path.',
      'g(n) is the price so far, h(n) the guess, h*(n) the true rest, C* the cheapest price from start to goal.',
      '**Proof idea.** Until the goal is finished, some node n of a cheapest path waits with its true price. Its sum is g(n) + h(n) ≤ g(n) + h*(n) = **C***.',
      'A goal reached at a higher price has a sum above C*. So n comes first.',
    ],
    `ADMISSIBLE
THE PROOF, a little longer: number the nodes of a cheapest path from start to goal. The start has its true price. Take the last node on the path such that it and all nodes before it have been worked on with their true prices. Its successor on the path was then put into the queue with ITS true price. This successor is n. As long as n waits, no goal with a price above C* can come out.

CONDITIONS
1. h(n) is not negative and at most h*(n) for every node. So h(goal) = 0.
2. On a finite graph it is enough that no step has a negative price. On an infinite graph every step must cost at least some fixed positive amount, and every node must have finitely many neighbours. Then the search ends if a way exists.
3. A node that is already finished is put into the queue again when a cheaper way to it is found. This is called reopening. The next slides show when it is not needed.

On a finite graph, A* also ends when there is no way: the queue becomes empty.

The original paper: Hart, Nilsson, Raphael (1968).`,
  );
  H.formula(s, 'C5_part1_eq_admn', 'for every node n', 5.7, 1.35, 7.03, 1.1, { fs: 26, split: 4.6, size: 18 });
  rows(
    s,
    [
      ['Condition 1', 'The guess is **admissible**.', X.T],
      ['Condition 2', 'No step has a negative price. (Infinite graphs: see the notes.)', X.S],
      ['Condition 3', 'A finished node is taken **again** if a cheaper way to it turns up.', X.A],
    ],
    5.7, 2.65, 7.03, 1.0, 0.14, 1.75, { f1: 18, f2: 17 },
  );
  src(s, `${D.cite('hart1968')}.`, 5.7, 6.35, 7);

  s = D.deep(
    'C5.G2',
    'Text left',
    'Consistent: then no cell is taken twice',
    [
      'A stronger property of the guess makes condition 3 unnecessary.',
      'A guess is **consistent** if it never falls by more than the price of the step, c(n, n′). It is a triangle inequality.',
      'Then the sum never becomes smaller along a way. The first time a node is taken, its price is final, as in Dijkstra.',
      'Consistent, with h = 0 at the goal, implies admissible. The reverse is false.',
    ],
    `CONSISTENT
READ THE SECOND FORMULA from left to right: the sum at the neighbour n' = price so far + step + guess at n'. By consistency, step + guess at n' is at least the guess at n.

CONSISTENT IMPLIES ADMISSIBLE: add the inequality along a cheapest path from n to the goal. The left side is h(n), the right side the prices of all steps + h(goal) = h*(n).

OUR GUESSES are all consistent when every cell costs at least its length and the guess fits the moves (table on the main slide): Manhattan for four neighbours, octile for eight, the straight line for all.

WHERE INCONSISTENT GUESSES COME FROM: a table with guesses of different quality, a guess from a neural network (C5.8), or guesses that are switched between regions of the map.

THE MAXIMUM of two consistent guesses is consistent again. The maximum of two admissible guesses is admissible.

THE BEST POSSIBLE: with a consistent guess, every search method that uses only this guess and guarantees a cheapest way must also work on all nodes with a sum below C* (Dechter and Pearl, 1985). The nodes with a sum equal to C* depend on the order among equal sums (C5.G1).`,
  );
  H.formula(s, 'C5_part1_eq_cons', 'for every step from n to n′', 5.7, 1.35, 7.03, 1.1, { fs: 24, split: 4.6, size: 17 });
  D.card(s, 5.7, 2.65, 7.03, 1.1);
  D.eq(s, 'C5_part1_eq_mono', 5.85, 2.65, { fs: 20, w: 6.73, h: 1.1 });
  D.table(
    s,
    [
      ['Guess on a grid', 'Consistent for'],
      ['Manhattan', '4 neighbours'],
      ['Octile', '4 and 8 neighbours'],
      ['Straight line', '4, 8 neighbours, any direction'],
    ],
    { x: 5.7, y: 4.0, w: 7.03, colW: [2.6, 4.43], fs: 17, rowH: [0.48, 0.48, 0.48, 0.48] },
  );
  src(s, `If every cell costs at least its length. ${cites('hart1968', 'dechter1985')}.`, 5.7, 6.15, 7);

  // picture: C5_part1_pictures_grid_search.py, part "reopen"
  s = D.deep(
    'C5.G2',
    'Text left',
    'Admissible, but not consistent: an example',
    [
      'No guess in this graph is too high. But from A to C the guess falls from 5 to 1, and the step costs only 1.',
      'C is taken first, through S, with the price 3. Later A offers C for 2.',
      '**A program that ignores finished nodes** keeps the 3 and returns a way of **7**.',
      '**A program that takes C again** finds the way of **6**.',
    ],
    `THE EXAMPLE STEP BY STEP
S: 0 + 6 = 6. Neighbours: A 1 + 5 = 6, C 3 + 1 = 4.
C is taken with the price 3 (sum 4). G gets 3 + 4 = 7.
A is taken (sum 6). It offers C for 1 + 1 = 2, which is better than 3.
WITHOUT REOPENING: C is finished, the offer is ignored. G is taken with 7: S, C, G.
WITH REOPENING: C goes into the queue again with 2 + 1 = 3, is taken, and G gets 2 + 4 = 6: S, A, C, G.

THE PROGRAM OF C5.G1 is the first kind. It is correct for consistent guesses. To make it safe for all admissible guesses, leave out "done" and skip an entry only if its price is out of date.

A TEST FOR YOUR OWN GUESS: go through all pairs of neighbouring cells of a small map and check the inequality. This takes a few lines and finds most mistakes.`,
  );
  await H.fig(s, P + 'G2_reopen.png', 'Graph with the nodes S, A, C, G. Steps: S to A 1, A to C 1, S to C 3, C to G 4. Guesses 6, 5, 1 and 0, all not higher than the true rest.');
  D.table(
    s,
    [
      ['Taken', 'Price + guess', 'What happens'],
      ['**S**', '0 + 6 = 6', 'A gets 1 + 5 = 6, C gets 3 + 1 = 4'],
      ['**C**', '3 + 1 = 4', 'G gets 3 + 4 = 7'],
      ['**A**', '1 + 5 = 6', 'offers C for 2. [[a|Ignore: 7.]] [[k|Take C again: 6.]]'],
    ],
    { x: 5.7, y: 4.25, w: 7.03, colW: [0.85, 1.75, 4.43], fs: 16, rowH: [0.46, 0.46, 0.46, 0.46] },
  );

  s = D.deep(
    'C5.G2',
    'Title only',
    'Tree search, graph search: what may be forgotten?',
    null,
    `THREE VERSIONS IN THE BOOKS
Textbooks distinguish them, and many arguments about "is A* optimal?" come from mixing them up.

PRICES: on a finite graph the two graph searches only need prices that are not negative. The tree search, and every search on an infinite graph, needs prices with a positive lower limit.

TREE SEARCH has no list of finished states. If two ways lead to the same place, the place is worked on twice, and everything behind it as well. On a grid the number of ways between two places grows exponentially with the distance. For puzzles with a tree structure, or when memory is short, this version is useful.

GRAPH SEARCH remembers the finished states. The version without reopening is the one in most programs, and the one of our exercise.

WITH REOPENING the result is a cheapest way for every admissible guess. In bad cases a state is taken many times.

WEIGHTED A* is a special case: the guess w x h is in general neither admissible nor consistent. If h is consistent, the bound C <= w C* holds also without reopening (used by ARA*, C5.G3).

See Russell and Norvig, chapter 3.`,
  );
  D.table(
    s,
    [
      ['Version', 'Remembers', 'Cheapest way if the guess is', 'Weak point'],
      ['**Tree search**', 'only the queue', 'admissible', 'the same place is worked on again for every way to it'],
      ['**Graph search,** finished stays finished', 'queue and finished states', '**consistent**', 'an inconsistent guess can give a more expensive way'],
      ['**Graph search with reopening**', 'queue and finished states', 'admissible', 'a state can be taken several times'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 2.5, 2.93, 3.5], fs: 18, rowH: [0.55, 0.95, 0.95, 0.95] },
  );
  D.card(s, 0.6, 5.1, 12.13, 1.1);
  D.txt(s, 'On a finite graph the two graph searches also end when there is **no way**. The tree search can walk in circles and never end.', { x: 0.88, y: 5.1, w: 11.6, h: 1.1, fontSize: 18, valign: 'middle' });
  src(s, `${D.cite('russell2020')}, chapter 3; ${D.cite('dechter1985')}.`, 0.6, 6.45);

  // ──────────────── G3
  s = D.deep(
    'C5.G3',
    'Text left',
    'The bound of weighted A*',
    [
      'This item gives you numbers for two choices: quick or good, repair or new.',
      'With the weight w ≥ 1 and a consistent guess, the price C of the way found is at most **w times** the cheapest price C*.',
      '**Why?** With reopening, a node of a cheapest path waits with a sum of g + w·h ≤ w·(g + h) ≤ w·C*. The goal is taken only when its sum, its price C, is not higher.',
      'On our 200 maps the ways stayed far below it.',
    ],
    `THE BOUND
The argument in the text uses that a node of a cheapest path waits with its true price g. With reopening this holds for every admissible guess. Without reopening the bound also holds if the guess is consistent (Likhachev and others, 2003); the proof needs one more step, because a node can then be finished with a price that is up to w times too high.

THE TABLE: 200 random maps, 60 x 60 cells, octile guess. "Allowed" is the bound, "worst" the largest value measured, "mean" the average.

A bound says what can happen. A measurement says what happened on these maps. Report both.

THE OLDEST PAPER on this idea is by Ira Pohl (1970). He gives a weight to both parts of the sum.`,
  );
  H.formula(s, 'C5_part1_eq_bound', 'weight w ≥ 1', 5.7, 1.35, 7.03, 1.1, { fs: 26, split: 4.6, size: 18 });
  D.table(
    s,
    [
      ['Weight', 'Longer: allowed', 'worst map', 'mean'],
      ['**1**', '0', '0', '0'],
      ['**1.5**', '50%', '17.8%', '2.6%'],
      ['**2**', '100%', '32.5%', '4.4%'],
      ['**5**', '400%', '43.0%', '9.1%'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [1.5, 2.13, 1.8, 1.6], fs: 18, rowH: [0.6, 0.56, 0.56, 0.56, 0.56] },
  );
  src(s, `Own measurement, 200 maps. ${cites('pohl1970', 'likhachev2003')}.`, 5.7, 6.1, 7);

  s = D.deep(
    'C5.G3',
    'Text left',
    'First a quick way, then a better one',
    [
      '**ARA*** (anytime repairing A*) starts with a large weight and lowers it as long as there is time.',
      'It keeps the prices and the queue. The next round takes the cells that still wait, and those whose price has improved since they were taken.',
      'After each round its bound is known, for example “at most 1.5 times the cheapest price”.',
      'Starting anew for each weight is simpler. On our maps the four searches together finish 1.9 times as many cells as weight 1 alone.',
    ],
    `ANYTIME SEARCH
THE CHART: mean number of finished cells, compared with Dijkstra on the same map. 5.8 + 7.1 + 9.2 + 23.9 = 46.0. 46.0 / 23.9 = 1.92.

So even the simple version costs less than twice the exact search, and the first way is there after about a quarter of its cells (5.8 of 23.9).

ARA* saves part of this repeated work. We did not measure ARA* itself.

WHEN IT IS WORTH IT: large graphs, or three and more dimensions, when the exact search takes longer than the robot may wait. For a floor with a million cells, a compiled Dijkstra needs 0.06 s, so a weight saves little time.

Likhachev, Gordon and Thrun (2003).`,
  );
  bar(s, ['Weight 5: first way', 'Weight 2', 'Weight 1.5', 'Weight 1: shortest'], [['Cells', [5.8, 7.1, 9.2, 23.9], 't']], 5.7, 1.35, 7.03, 3.6, {
    title: 'Finished cells for each search, compared with Dijkstra', fmt: '0.0"%"', hi: 28, cf: 16, df: 17, alt: 'Bar chart: weight 5 needs 5.8%, weight 2 7.1%, weight 1.5 9.2%, weight 1 23.9% of the cells of Dijkstra',
  });
  D.card(s, 5.7, 5.15, 7.03, 1.0);
  D.txt(s, 'After about a **quarter** of the exact search, the robot has a first way.', { x: 5.95, y: 5.15, w: 6.55, h: 1.0, fontSize: 18, valign: 'middle' });
  src(s, `Own measurement, 200 maps. ARA*: ${D.cite('likhachev2003')}.`, 5.7, 6.4, 7);

  s = D.deep(
    'C5.G3',
    'Text left',
    'D* Lite: how a search repairs itself',
    [
      'It searches **from the goal to the robot**. When the robot drives, the prices to the goal stay true.',
      'Every cell has two numbers: its price, and the price that its neighbours offer now. If they differ, the cell waits in the queue.',
      'After a change, only cells near it differ. The repair spreads from there until the way of the robot is right again.',
    ],
    `D* LITE (Koenig and Likhachev, 2002)
The two numbers are called g and rhs. rhs(s) = the smallest value of (step price to a neighbour + g of the neighbour). For the goal rhs is 0. A cell with g = rhs is called locally consistent. The queue holds the others.

WHEN THE ROBOT MOVES, the guess changes for all waiting cells. Instead of sorting the queue again, the method adds a number to all later entries (k_m). It grows with every move of the robot, by the guess between its old and its new place.

OUR EXPERIMENT: 200 random maps with 60 x 60 cells, octile guess. The robot has driven a third of its way. Case 1: something small, up to 3 x 3 cells, appears 3 cells ahead. Case 2: the same near the goal. We count the cells taken from the queue, a cell that is taken twice counts twice, and compare with a new A* from the robot. The lengths were equal in all cases. In 1 of the 200 maps for case 1 and in 5 for case 2 no way was left; they are not counted.

IN CASE 2 the repair starts near the goal, where all prices begin. So a large part of the map must change.

THE SPREAD IS LARGE: the middle 80% for the repair in case 1 are 13 to 374 cells.

D* by Stentz (1994) solves the same task with a longer program.`,
  );
  D.table(
    s,
    [
      ['Small change', 'Repair, cells', 'New A*, cells', 'Repair needs fewer'],
      ['Near the **robot**', '**78** (13–374)', '202 (98–473)', '[[k|76%]]'],
      ['Near the **goal**', '**244** (42–553)', '225 (116–545)', '[[a|49%]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.38, 1.6, 1.6, 1.45], fs: 17, rowH: [0.75, 0.75, 0.75] },
  );
  D.txt(s, 'Median (middle 80%). 199 maps for the first row, 195 for the second.', { x: 5.7, y: 3.8, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  D.card(s, 5.7, 4.5, 7.03, 1.3);
  D.txt(s, 'Repair pays for **small changes near the robot**. Measure on your own maps first.', { x: 5.95, y: 4.5, w: 6.55, h: 1.3, fontSize: 18, valign: 'middle' });
  src(s, `Own measurement. ${cites('koenig2002', 'stentz1994')}.`, 5.7, 6.4, 7);

  // ──────────────── G4. picture: C5_part1_pictures_grid_search.py, part "any"
  s = D.deep(
    'C5.G4',
    'Text left',
    'Theta*: pull the string while searching',
    [
      'This item gives you ways that are not bound to eight directions.',
      '**Theta*** is A* with one more question. When the search goes from a cell to its neighbour, it asks: can the neighbour see the **parent** of this cell?',
      'If yes, the neighbour takes the parent directly, in a straight line.',
      'So the search compares the lengths of straight pieces. It can choose another side of an obstacle than the grid.',
    ],
    `THETA*
Nash, Daniel, Koenig and Felner (2007).

THE LINE-OF-SIGHT TEST is asked for every neighbour. It costs more than a step on the grid.

IN THE PICTURE: a map from our 200, chosen because the four ways differ clearly. The pulled string stays on the side that the grid chose: 4.7% too long. Theta* passes one box on the other side: 0.9% too long.

NOT OPTIMAL: Theta* only asks for the parent, so a turn can only happen at the centre of a cell that was already on the way, and sometimes at the wrong one.

WITH A COSTMAP the comparison is harder: a straight line may lead through expensive cells. Its price must be added up along the line.

WITH A ROBOT OF REAL SIZE the line-of-sight test must use its radius, as on the main slide.`,
  );
  await H.fig(s, P + 'G4_any_angle.png', 'A map with many boxes and four ways: on the grid 64.4 cells, pulled 63.4, Theta* 61.1, shortest possible 60.6', {
    key: 'The pulled string repairs corners. Theta* can also choose **another side** of an obstacle.',
    src: `Own calculation. ${D.cite('nash2007')}.`,
  });

  s = D.deep(
    'C5.G4',
    'Text left',
    'How far from the true shortest way?',
    [
      'In the plane with straight walls, a shortest way bends only at **corners of obstacles**.',
      'So join all corners that see each other, and search this **visibility graph** with Dijkstra. For a point the result is the true shortest way.',
      'On 200 random maps, pulling the string removes about two thirds of the extra length. Theta* is a little better on average.',
    ],
    `THE EXPERIMENT
200 random maps with 60 x 60 cells. The robot is a point, and it may touch a corner. The visibility graph has the corners of the blocked areas as nodes.

MEAN, WORST and CORNERS PER WAY are in the table. The pulled string found the exact shortest way on 1% of the maps, Theta* and the grid on none. The comparison also found an error in the first version of our program: straight lines slipped through between two blocked cells that touch at a corner.

THE VISIBILITY GRAPH was used by Lozano-Perez and Wesley (1979), together with obstacles that grow by the shape of the robot. With n corners there can be about n squared lines, and each must be tested. So it is for maps with few, simple obstacles.

FOR A ROUND ROBOT the corners become arcs with the radius of the robot. In this way we calculated the 24.3 m on the main slide, with 48 short pieces for a full circle. 24.71 / 24.26 = 1.019.

IN THREE DIMENSIONS shortest ways bend at edges and not at corners. The trick with the graph of corners no longer gives the exact result.

SHORTEST IS NOT BEST: it touches the corners. Use it as a measure for other methods.`,
  );
  D.table(
    s,
    [
      ['Way', 'Longer, mean', 'Longer, worst map', 'Corners'],
      ['Grid, 8 neighbours', '6.7%', '10.9%', '8.9'],
      ['Grid, then pulled', '2.4%', '6.7%', '3.6'],
      ['Theta*', '2.0%', '7.3%', '4.0'],
      ['Visibility graph', '[[k|0]]', '[[k|0]]', ''],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.5, 1.6, 1.75, 1.18], fs: 17, rowH: [0.74, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.35);
  D.txt(s, '“24.7 m” says little. “1.9% longer than the shortest way for this robot” can be checked.', { x: 5.95, y: 4.75, w: 6.55, h: 1.35, fontSize: 18, valign: 'middle' });
  src(s, `Own measurement, 200 random maps, a robot without size. ${D.cite('lozanoperez1979')}.`, 5.7, 6.35, 7);

  // ──────────────── G5. picture: C5_part1_pictures_grid_search.py, part "lattice"
  s = D.deep(
    'C5.G5',
    'Text left',
    'A state with a direction, moves with a curve',
    [
      'This item gives you a grid search whose ways a car can drive.',
      'The **state** is (x, y, direction), here with 8 directions. The **moves** are short pieces that the vehicle can drive: straight on, and curves to the left and right by 45°.',
      'Each piece ends exactly on a cell with one of the 8 directions. So the same pieces fit together everywhere. This graph is called a **state lattice**.',
      'The search itself stays A*.',
    ],
    `STATE LATTICE
Pivtoraiko, Knepper and Kelly (2009) describe it for vehicles with limits on their movement.

IN THE PICTURE: the library, a vehicle with the radius 20 cm and a smallest curve of 1.71 m. The way on the grid has 12 corners, each impossible for this vehicle, and a length of 25.7 m. The lattice finds 31.4 m through the lower door. The search finished 599 of 8,424 states (1,053 cells x 8 directions).

ALL PIECES go forwards. Reversing is possible as a further move with a higher price.

THE FIRST GRID of this lecture is a lattice, too: 8 moves, no direction in the state.

COMPARE WITH HYBRID A*, topic C5.4 in part 2: it keeps the exact place inside the cell and needs no pieces that end on cell centres. In exchange it gives up the guarantee of a cheapest way on the graph.`,
  );
  await H.fig(s, P + 'G5_lattice.png', 'Left: the movements from two directions, straight and curved. Right: the way of the car through the library, 31.4 m with wide curves, next to the way on the grid with sharp corners', {
    key: 'The cheapest way for this vehicle leads through **another door**.',
    src: `Own calculation, radius of the curves 1.71 m. ${D.cite('pivtoraiko2009')}.`,
  });

  s = D.deep(
    'C5.G5',
    'Text left',
    'Building the pieces, and a good guess',
    [
      '**Pieces:** calculate them once. Each ends exactly on a state.',
      '**Collision test:** store the list of cells that the vehicle covers on each piece.',
      '**Guess:** take the larger of two numbers: the shortest curve without obstacles, and the shortest way with obstacles but without a limit on curves.',
      '**Promise:** a cheapest way made of **these** pieces.',
    ],
    `PRACTICAL POINTS
HOW MANY PIECES? More pieces give smoother and shorter ways, and more work. Ours has three for each direction. Real sets use several lengths and curvatures.

THE TWO GUESSES are never too high if both are calculated exactly. Then the larger one is not, either. Dolgov and others (2008) use this combination for a car on a parking area. The first one knows the car and no walls. The second one knows the walls and no car. The first is the length of a Dubins or Reeds-Shepp curve (part 2, C5.4). The second is one Dijkstra from the goal, done once for each plan.

A CAUTION: "with obstacles" means the true shortest way around them, and not the shortest way on a grid. Without obstacles a grid with eight neighbours gives ways that are up to 8% too long. With obstacles the error has no such limit: the grid may forbid a diagonal step between two cells through which the curve just fits, and then it goes a long way around. Our curve that ends 3 cells ahead and 1 cell to the side is 3.27 cells long. The free grid says 3.41. With two blocked cells beside the curve the grid says 4, and even 0.92 x 4 = 3.68 is too high. So no fixed factor repairs this guess. Use the straight line, as our program does, or calculate the prices with the pieces of the vehicle itself.

THE SHAPE OF THE VEHICLE: a long robot covers different cells for each direction. This is the sofa of the first topic. Inflation with one radius is then either too careful or unsafe.

"NO WAY" from a lattice means: no way with these pieces, these directions, this cell size.

NAVIGATION 2 offers both as Smac State Lattice and Smac Hybrid-A*.`,
  );
  D.table(
    s,
    [
      ['Vehicle', 'State', 'Moves'],
      ['Round, turns on the spot', 'x, y', '8 neighbours'],
      ['Long, turns on the spot', 'x, y, direction', 'straight on, turning'],
      ['Long, drives sideways', 'x, y, direction', 'all steps, turning'],
      ['Car', 'x, y, direction', 'curves with a smallest radius'],
      ['Car with a trailer', 'x, y, two directions', 'curves'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.2, 1.8, 3.03], fs: 17, rowH: [0.48, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  src(s, `${cites('pivtoraiko2009', 'dolgov2008')}.`, 5.7, 6.2, 7);

  // ──────────────── G6
  s = D.deep(
    'C5.G6',
    'Text top',
    'Three promises with similar names',
    ['This item gives you the exact meaning of “finds a way if there is one”, and of an answer “no”.'],
    `COMPLETENESS
COMPLETE: in finite time a way if one exists, and "no" if none exists. In the plane with straight walls the visibility graph does this for a point.

RESOLUTION COMPLETE: complete for the graph of the grid. If a way with some free space around it exists, a grid that is fine enough finds it. How fine that is depends on the narrowest place, which is usually not known. The example from the main slides: with cells of 50 cm the door of 75 cm was closed.

PROBABILISTICALLY COMPLETE: the probability that the method has failed goes to zero as the number of points grows, if a way exists that keeps some distance d > 0 from all obstacles. A way that only touches the walls does not count: the chance to hit it exactly is zero.

FOR RRT there are further conditions: the step must be driven exactly, "is it free" must test the whole line, and the random points must be able to fall everywhere.

FOR PRM the rule for the connections matters: if every point is connected with its nearest neighbour only, the method is not probabilistically complete (Karaman and Frazzoli, 2011).

A SAFETY REMARK: "no way found" is also a result that the robot must handle. It needs a time limit and an action: wait, ask, go back.`,
  );
  D.table(
    s,
    [
      ['Promise', 'Methods', 'If a way exists', 'If there is none'],
      ['**Complete**', 'visibility graph, for a point in the plane', 'finds one in finite time', 'says “no”, and this is certain'],
      ['**Resolution complete**', 'A* on a grid or a lattice', 'finds one **if cells, directions and moves are fine enough**', 'says “no”, for this graph'],
      ['**Probabilistically complete**', 'PRM, RRT, RRT*', 'chance of failure goes to zero, **if the way has some width**', 'runs until it is stopped'],
    ],
    { x: 0.6, y: 2.45, w: 12.13, colW: [2.6, 3.0, 3.6, 2.93], fs: 17, rowH: [0.5, 0.95, 0.95, 1.2] },
  );
  src(s, `${cites('lavalle2006', 'karaman2011')}.`, 0.6, 6.4);

  // chart: C5_part1_numbers_all.py, part "cdf"
  s = D.deep(
    'C5.G6',
    'Text left',
    'How the chance of failure falls',
    [
      'The room from C5.2 again, 1,000 trees. The curve shows how many are still without a way.',
      'After a beginning in which no tree can be ready yet, the share falls quickly: here it is about **halved every 80 attempts**.',
      'For RRT such a bound is proved: with constants a and b, the chance of failure is below a falling exponential function.',
      'But b depends on the narrowest place. You learn it only from experiments.',
    ],
    `EXPONENTIAL DECREASE
THE NUMBERS: without a way after 100 attempts 99.3%, 200: 66.5%, 300: 26.5%, 400: 9.2%, 500: 4.5%, 600: 2.3%, 700: 0.9%, 1,000: 0.1%, 1,100: 0. From 200 to 600 attempts the share falls from 66.5 to 2.3%: a factor of 29 in 400 attempts, so a factor of 2 in about 82.

THE BOUND: Karaman and Frazzoli (2011) collect statements of this form for road maps and trees, for problems in which a way with some free space around it exists. The constants are not computed for a real problem. The bound tells you the SHAPE of the curve and not the time limit you need.

HOW TO CHOOSE A TIME LIMIT: run your planner on many typical tasks, at least some hundred times, and look at the 95% or 99% value, separately for easy and difficult tasks.

A DOOR THAT IS HALF AS WIDE can make b several times smaller: compare the narrow doors of C5.2.`,
  );
  lines(s, J.cdf.attempts, [['Without a way (%)', J.cdf.without_way, 't']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Trees without a way, in % of 1,000', xt: 'Attempts', xu: 200, xf: '#,##0', x1: 1100, lo: 0, hi: 100, unit: 20, ls: 3.5, alt: 'Line chart: after 100 attempts 99% of the trees have no way, after 300 26%, after 500 4.5%, after 1,000 0.1%',
  });
  H.formula(s, 'C5_part1_eq_prob', null, 5.7, 5.25, 7.03, 1.0, { fs: 21 });
  src(s, `Own simulation. The bound: ${D.cite('karaman2011')}.`, 5.7, 6.45, 7);

  // ──────────────── G7
  s = D.deep(
    'C5.G7',
    'Text left',
    'The circle may shrink, but not too fast',
    [
      'This item gives you the condition under which RRT* approaches the shortest path.',
      'The first formula is the radius of the circle. n is the number of points, d the number of dimensions, η the step of the tree.',
      'Second formula: μ is the free area or volume, ζ the volume of the unit ball, π in the plane.',
      'Theorem 38 of the original paper: with γ above this limit, the length converges to the shortest one with probability 1. For our room the limit is **7.5**.',
      'In 2020 a gap was found in the proof. The new proof needs a somewhat larger circle.',
    ],
    `THE CONDITION
Karaman and Frazzoli (2011), Theorem 38, for RRT*. It holds for a path length or a similar price, and if a shortest path can be approached by paths with some distance from the obstacles.

THE NUMBER: the free area of our room is 59.0 m^2, seen from a point with a safety distance of 6 cm. d = 2: gamma > (2 x 1.5)^(1/2) x (59.0 / pi)^(1/2) = 1.732 x 4.334 = 7.5.

WHY log(n)/n? With n points spread evenly, each has about area/n for itself. A circle of the area (log n)/n x constant contains about log n points. So the number of questions per new point grows only slowly, and there are still enough neighbours.

THE PLAIN TREE DOES NOT CONVERGE: with probability 1 its way stays longer than the shortest one, however long it runs (Theorem 33). Later points do not change earlier branches.

A CORRECTION: Solovey, Janson, Schmerling, Frazzoli and Pavone (2020) found a gap in the proof of Theorem 38. They prove a similar statement for a circle with the exponent 1/(d + 1) instead of 1/d and with its own constant: the chance that the way is at most (1 + epsilon) times the shortest one goes to 1. In doubt, take the larger circle, or ask all points within one step.

THE LIMIT ITSELF is not above the limit. The next slide uses 7.5 all the same, as the border case.

ALWAYS UNDER "WITH PROBABILITY 1" AND "IN THE LIMIT": for a fixed time neither theorem gives a number.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'C5_part1_eq_rad', 5.85, 1.35, { fs: 24, w: 6.73, h: 1.35 });
  D.card(s, 5.7, 2.85, 7.03, 1.5);
  D.eq(s, 'C5_part1_eq_gam', 5.85, 2.85, { fs: 22, w: 6.73, h: 1.5 });
  H.formula(s, 'C5_part1_eq_gamn', ['our room:', '59.0 m² free, d = 2'], 5.7, 4.5, 7.03, 1.3, { fs: 21, split: 3.9, size: 17 });
  src(s, `${D.cite('karaman2011')}, theorem 38. Corrected proof with a larger radius: ${D.cite('solovey2020')}.`, 5.7, 6.1, 7);

  // chart: C5_part1_numbers_all.py, part "radius"
  s = D.deep(
    'C5.G7',
    'Text left',
    'Circles that are too small',
    [
      'The same room with six rules for the circle, 60 runs each, 20,000 attempts. The chart shows the extra length over the shortest way.',
      'With a γ far below the limit (1.1 and 2.1) the way stays more than **20% too long**. After the first 2,000 attempts it hardly improves in this experiment.',
      'From the limit of 7.5 on, less than 1% remains.',
      'A larger circle needs more line tests: 62,000 with γ = 7.5, 85,000 with a fixed circle of 45 cm.',
    ],
    `THE EXPERIMENT
Median of 60 runs, extra length after 20,000 attempts, and lines tested per run:
gamma 1.1: 25%, 19,900 lines. 2.1: 23%, 27,700. 4.2: 3.1%, 47,800. 7.5: 0.53%, 62,100. 10.6: 0.29%, 72,700. Fixed circle of 45 cm: 0.19%, 85,200.

WHY THE SMALL CIRCLES FAIL: with gamma 1.1 the circle contains only about 0.6 other points on average, even with 20,000 points in the room (pi x 1.21 x ln 20,000 / 59 = 0.64). So a new point rarely finds anybody to ask, and RRT* works almost like a plain RRT.

THE CASE 4.2 IS BELOW THE LIMIT and still improves: from 5.1% after 6,000 attempts to 3.1% after 20,000. The theorem gives a sufficient condition. It does not say that a smaller circle must fail. And 20,000 attempts are not infinitely many.

THE RADIUS with gamma = 10.6: 0.88 m for n = 1,000, limited by the step of 0.45 m; 0.48 m for 4,000; 0.24 m for 20,000. So the first 4,000 attempts ask within one step in both of the last rows.

IN PRACTICE: a fixed circle as large as one step is simple and good up to some ten thousand points. For more points the shrinking circle saves tests.`,
  );
  bar(s, ['γ = 1.1', 'γ = 2.1', 'γ = 4.2', 'γ = 7.5 (limit)', 'γ = 10.6', 'fixed circle, 45 cm'], [['Extra', [25.15, 22.76, 3.08, 0.53, 0.29, 0.19], 'a']], 5.7, 1.35, 7.03, 4.75, {
    title: 'Extra length after 20,000 attempts, in %', fmt: '0.0', hi: 29, cf: 16, df: 17, alt: 'Bar chart: with gamma 1.1 25% extra length remain, with 2.1 23%, with 4.2 3.1%, with 7.5 0.5%, with 10.6 0.3%, with a fixed circle 0.2%',
  });
  src(s, 'Own simulation, median of 60 runs for each rule.', 5.7, 6.35, 7);

  // picture: C5_part1_pictures_sampling_planners.py, part "two"
  s = D.deep(
    'C5.G7',
    'Text left',
    'Cutting corners can leave you on the long side',
    [
      'A hall with one large block. The way above it has 11.3 m, the way below it 12.7 m.',
      'The plain tree takes the side that it reaches first. A cut can change the side only if a free straight line leads past the block. In 500 runs this never happened.',
      '**26%** of the cut ways take the long side. With RRT* after 4,000 attempts it is 0.2%.',
      'A cheap repair: grow **several** trees with different seeds, cut each way, and keep the shortest.',
    ],
    `TWO SIDES
The two ways around the block belong to different classes: no bending of the string turns one into the other without passing through the block. In mathematics such classes are called homotopy classes. A cut is not a bending: it jumps to the straight line. Past a small column it can change the side. Past this block it did not do so in any of the 500 runs.

NUMBERS over 500 runs: shortest way above 11.28 m, shortest way below 12.73 m. The tree alone: median 14.2 m. After 300 cuts: median 11.33 m, but 26.4% of the ways are near 12.8 m. RRT* with 4,000 attempts: median 11.47 m, middle 80% from 11.41 to 11.56 m, 0.2% on the long side.

THE CHEAP REPAIR in numbers: if one tree is wrong in 26% of the runs, and the trees are independent, the chance that all of five trees are wrong is 0.26 to the fifth power = 0.1%. A tree with its cuts takes less than a millisecond here, five of them less than RRT*.

IN PART 2 (C5.5) the same problem comes back for the smoothing of arm movements.`,
  );
  await H.fig(s, P + 'G7_two_ways.png', 'One hundred ways each around a large block. After cutting corners 26 of 100 take the longer way below the block, with RRT* none', {
    key: 'RRT* improves **which way** is taken. Cutting improves **the way that was taken**.',
    src: 'Own simulation. The picture shows 100 runs, the text counts 500.',
  });

  // ──────────────── G8. picture: C5_part1_pictures_sampling_planners.py, part "samplers"
  s = D.deep(
    'C5.G8',
    'Text left',
    'Where should the points fall?',
    [
      'This item gives you ways to get more points into narrow passages.',
      '**Equal chance:** every place is equally likely. 0 of 200 points lie in the door.',
      '**Gaussian:** throw two points close together. If one is free and the other is not, keep the free one. The points lie near walls.',
      '**Bridge test:** throw two blocked points. If the middle between them is free, keep it. The points lie between walls: 71 of 200.',
    ],
    `SAMPLERS
The room is 10 x 6 m, the door 20 cm wide, 8 cm of it usable.

GAUSSIAN SAMPLING: Boor, Overmars and van der Stappen (1999). The second point is the first one plus a random step. In x and in y this step follows a normal distribution with a standard deviation of 0.3 m. The distance between the two points is then not normally distributed: it is never negative, and its mean is 0.38 m.

BRIDGE TEST: Hsu, Jiang, Reif and Sun (2003). Most tries are thrown away: for the 200 points of the picture 245,984 tries were needed. Each try tests one to three single points, which is cheaper than testing a line.

Both need some points with equal chance as well, or open areas stay empty. In the measurement of the next slide about every fifth attempt throws one point with equal chance; the picture shows the samplers alone.

A NEW DANGER: a bridge also finds pockets that lead nowhere. Many points in the wrong place do not help.`,
  );
  await H.fig(s, P + 'G8_samplers.png', 'The same room with a narrow door three times: points with equal chance lie everywhere, Gaussian points along the walls, bridge points in the wall openings', {
    key: 'More points in the door are the aim. Whether they save **time** must be measured: next slide.',
    src: `${cites('boor1999', 'hsu2003')}. Own pictures.`,
  });

  s = D.deep(
    'C5.G8',
    'Text left',
    'What the samplers are worth, measured',
    [
      'The door of 20 cm again, 500 runs for each method, until a way was found.',
      'The two samplers did not save attempts: Gaussian needed about as many, the bridge test twice as many. But both tested **less than half** as many lines, and for an arm the lines are the expensive part.',
      '**Two trees** had by far the smallest median here: 47 attempts.',
      'But in 10% of the runs they needed more than 4,962.',
    ],
    `RESULTS
Median, and the middle 80% in brackets.
Road map, equal chance: 1,613 attempts (167 to 7,675), 1,593 lines.
Road map, Gaussian: 1,548 attempts (302 to 6,261), 2,782 points tested, 605 lines.
Road map, bridge test: 3,497 attempts (540 to 14,405), 3,862 points tested, 732 lines.
One tree: 1,798 attempts (129 to 9,246), 1,799 lines. The slowest run: 28,516.
Two trees: 47 attempts (11 to 4,962), 96 lines (38 to 7,289). The slowest run: 30,291.
In the two road maps with samplers about every fifth attempt throws one point with equal chance.

WHAT IS AN ATTEMPT? For the road map one use of the rule: one point with equal chance, two points for Gaussian, one to three for the bridge test. Many attempts keep no point. For a tree one random target.

WHY TWO TREES ARE OFTEN QUICK HERE: each tree stands on one side of the door, and each tries to connect directly with the other. As soon as two branches face each other through the door, the line is found. With a passage in the middle of nowhere, or with bends, this advantage is smaller.

THE THEORY: Hsu, Latombe and Motwani (1999) describe how hard a space is by its "expansiveness": how much of the space can be seen from each part of it. This matters more than the number of dimensions.`,
  );
  D.table(
    s,
    [
      ['Method', 'Attempts, median', 'Middle 80%', 'Lines tested'],
      ['Road map, equal chance', '1,613', '167–7,675', '1,593'],
      ['Road map, Gaussian', '1,548', '302–6,261', '[[k|605]]'],
      ['Road map, bridge test', '3,497', '540–14,405', '732'],
      ['One tree', '1,798', '129–9,246', '1,799'],
      ['Two trees', '[[k|47]]', '[[a|11–4,962]]', '[[k|96]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.6, 1.45, 1.68, 1.3], fs: 16.5, rowH: [0.74, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.card(s, 5.7, 5.3, 7.03, 0.95);
  D.txt(s, 'Measure on **your** problem: median, spread, and the expensive operation.', { x: 5.95, y: 5.3, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `Own simulation, 500 runs each. The theory: ${D.cite('hsu1999')}.`, 5.7, 6.45, 7);

  // chart: C5_part1_numbers_all.py, part "dims"
  s = D.deep(
    'C5.G8',
    'Text left',
    'Ten dimensions are not always difficult',
    [
      'A wall in the middle of a cube is open over half of its area. Two trees look for a way, in 2 to 10 dimensions.',
      'The median grows from 9.5 to 36 attempts. A grid with 100 steps per number would grow from 10⁴ to 10²⁰ cells.',
      'So the **shape of the free space** decides, more than the number of dimensions alone.',
      'If the opening were narrow in every direction, a random point would hit it ever more rarely.',
    ],
    `DIMENSIONS
THE EXPERIMENT: the unit cube in d dimensions, a wall across the first direction between 0.45 and 0.55, open where the second coordinate is above 0.5. Start and goal lie in the closed half, on both sides. RRT-Connect, step 0.2, 200 runs. Median attempts: 2: 9.5, 3: 14, 4: 15, 5: 17, 6: 24, 7: 25, 8: 27, 10: 36.

A SECOND SHAPE: a window in the middle of the wall that covers 40% of the width in each direction. In ten dimensions its share of the wall is 0.4 to the ninth power = 0.03%. The median still grows only from 5 to 12 attempts, because the two trees aim at each other through it.

A WARNING: these are easy worlds with one wall. They show that the number of dimensions alone does not make a problem hard. They do not show that every problem in ten dimensions is easy.

WHAT GROWS as well is the price of one test: an arm with ten joints has more parts that can collide.`,
  );
  lines(s, [2, 3, 4, 5, 6, 7, 8, 10], [['Attempts', [2, 3, 4, 5, 6, 7, 8, 10].map((d) => J.dims[d].half_open[1]), 's']], 5.7, 1.35, 7.03, 4.75, {
    title: 'Attempts until a way is found, median of 200 runs', xt: 'Number of dimensions', x0: 2, xu: 1, xf: '0', x1: 10, lo: 0, hi: 40, unit: 10, ls: 3.5, alt: 'Line chart: the median number of attempts grows slowly from 9.5 in two dimensions to 36 in ten',
  });
  src(s, `Own simulation with two trees (${D.cite('kuffner2000')}).`, 5.7, 6.35, 7);

  // ──────────────── G9. picture: C5_part1_pictures_local_planner.py, part "window"
  s = D.deep(
    'C5.G9',
    'Text left',
    'Which speeds may the robot choose?',
    [
      'This item gives you the dynamic window in formulas and in a program.',
      'A movement is a pair: forward speed v and turning speed ω. Two rules limit the pairs.',
      '**It must be able to stop.** d is the free way along this circle. The deceleration of the brakes is red.',
      '**It must be reachable** in the next moment Δt, with the accelerations a and α. This is the dynamic window.',
      'Among the pairs that fulfil both, the score decides.',
    ],
    `THE TWO RULES (Fox, Burgard and Thrun, 1997)
FIRST RULE: the way of braking is v^2 / (2 a_b). It must not be longer than the free way d. Solved for v this is the square root. The original paper asks the same for the turning speed.

A MISSING PART: the rule has no reaction time. With the reaction time t the condition is v t + v^2 / (2 a_b) <= d.

THE PICTURE: a robot that brakes with 0.5 m/s^2. An obstacle with a radius of 0.4 m stands 2 m ahead, a little to the right. The violet window is for 0.5 s with accelerations of 0.5 m/s^2 and 1.5 rad/s^2. The robot drives 1 m/s now. Straight on it may not become much faster. In a curve to the left it may.

THE WINDOW MOVES with the present speed. For the next tenth of a second it is much smaller than in the picture.

OUR SMALL PLANNER of C5.3 is a simplified relative. It tries all 102 pairs and calculates the movement with the limited accelerations: a pair that cannot be reached at once gives a movement that approaches it. It has no separate test of the first rule.`,
  );
  await H.fig(s, P + 'G9_window.png', 'Diagram of turning speed and forward speed: a red area of speeds from which the robot cannot stop before the obstacle, and a violet rectangle of speeds that it can reach in half a second');
  D.card(s, 5.7, 5.0, 2.95, 1.35);
  D.eq(s, 'C5_part1_eq_vadm', 5.8, 5.0, { fs: 18, w: 2.75, h: 1.35 });
  D.card(s, 8.75, 5.0, 3.98, 1.35);
  D.eq(s, 'C5_part1_eq_vwin', 8.85, 5.0, { fs: 17, w: 3.78, h: 1.35 });
  src(s, `${D.cite('fox1997')}. Picture: own calculation.`, 5.7, 6.5, 7);

  s = D.deep(
    'C5.G9',
    'Text left',
    'The local planner as a program',
    [
      'The loop of C5.3. It runs ten times per second.',
      '**simulate** gives the places in the next 2 s, one every 0.1 s. **progress** is how much nearer the robot comes to the point ahead.',
      'If no movement is left, the result stays (0, 0). This is an order to brake and **no protective stop** (E3).',
      'A real planner also tests every movement as “drive 0.1 s, then brake”. This program does not.',
      'In the original method the first part is the **heading**, the direction to the goal. All parts are scaled to 0…1, and the sum is smoothed (σ).',
    ],
    `THE PROGRAM
It is a shortened version of C5_part1_local_planner.py. SPEEDS has 6 values from 0 to 0.6 m/s, TURNS 17 values from -1.5 to 1.5 rad/s. R = 0.20 m is the radius of the robot.

progress(robot, end, path) = distance from the robot now to the point ahead, minus the distance from the end of the movement to this point, in metres.

(0, 0) IS AN ORDER, NOT A STOP: the robot still needs its way of braking. And while it brakes it follows another curve than the one that was tested, because its turning stops, too. With the 0.6 m/s of our small robot the braking robot leaves the tested curve by at most 1.6 cm. With 1.2 m/s it is up to 19 cm. An example with 1.2 m/s and 1.5 rad/s: a thin post (radius 5 cm) stands 93 cm ahead and 21 cm to the left. The robot drives around it with a gap of 5.6 cm. But if it drives this curve for 0.1 s and then brakes, it hits the post: the two overlap by 5.9 cm. The original method therefore only allows speeds from which the robot can still stop. A program for a real robot needs this test, too.

BETWEEN TWO PLACES the robot moves up to 6 cm at 0.6 m/s. Half of it, 3 cm, is the smallest distance that the program allows. This is the rule from C5.2: a margin of half the distance between two tests. It is no guaranteed gap. It holds for a straight movement past a thing that stands still, and only if the calculated places are exact. They are not: this program calculates with steps of 0.1 s. Compared with steps of 0.01 s, as our robot is moved in the animations, its places differ by up to 2.6 cm in the first half second and by up to 14 cm at the end of the two seconds. The new decision every tenth of a second corrects most of this. For a real robot the errors of its sensors and of its drive are added.

SCALING: in the original the three parts are scaled to the range from 0 to 1. Our parts have different units (metres and metres per second), so our weights carry the units.

THE PLANNER IS NOT A SAFETY FUNCTION. It can have errors, and its sensors can miss a thing. A robot near people needs a separate, tested safety function that stops the motors (E3). Test this program in simulation, never with a person or an animal in front of a real robot.`,
  );
  D.code(
    s,
    `def local_plan(robot, path, things):
    best, points = (0, 0), -inf
    for v in SPEEDS:                 # 6 values
        for w in TURNS:              # 17 values
            way = simulate(robot, v, w, 2.0)
            gap = min(distance(p, things)
                      for p in way) - R
            if gap < 0.03:           # not allowed
                continue
            s = (1.0 * progress(robot, way[-1], path)
                 + 0.8 * min(gap, 0.5)
                 + 0.3 * v)
            if s > points:
                best, points = (v, w), s
    return best                      # drive 0.1 s`,
    5.7, 1.35, 7.03, 3.95, 14,
  );
  H.formula(s, 'C5_part1_eq_smooth', null, 5.7, 5.45, 7.03, 0.9, { fs: 18 });
  src(s, `The formula: ${D.cite('fox1997')}.`, 5.7, 6.5, 7);

  // picture: C5_part1_pictures_local_planner.py, part "time"
  s = D.deep(
    'C5.G9',
    'Text left',
    'Time as one more direction',
    [
      'If you know where a person will be, you can plan with **time in the state**. The person is an obstacle in this diagram.',
      'Every line is a drive along the same path. Its slope is the speed. Lines never go to the left.',
      'At 0.6 m/s the robot meets the person. With 0.3 m/s at the beginning it passes behind.',
      'Several robots can plan one after the other. Each reserves its places **and times** for the next one.',
    ],
    `PLANNING IN SPACE AND TIME
THE DIAGRAM: horizontal the time, vertical the place on the path. The red area: the disc of the person covers this place of the path at this time, enlarged by the radius of the robot.

SEARCH: the state is (x, y, t), the moves are "one step" and "wait", each takes one unit of time. The guess stays the way without obstacles. The state has one more dimension, but time only runs forwards.

ROBOTS THAT RESERVE: cooperative A* (Silver, 2005) plans one robot after the other. Each writes its cells and times into a common table. The order matters: the last robot may find no way although one would exist if all planned together. E1 looks at fleets.

THE WEAK POINT: the prediction. For a person it is uncertain after a few seconds, and at the next moment the person can stop or turn. So a plan with time protects nobody (E3). So robots plan with time only a short way ahead, and again and again. Planning with uncertainty is the topic of C8.

LINK TO A SPEED PLAN: on a fixed path, choosing the speed is a search in exactly this diagram. Part 2 calculates speeds along a path.`,
  );
  await H.fig(s, P + 'G9_time.png', 'Diagram with time to the right and place along the path upwards. A person is a red disc. The steep red line crosses it, the green line starts flatter and passes it.', {
    key: 'Waiting is a move, too. It costs **time** and no way.',
    src: `Own calculation. Reservations: ${D.cite('silver2005')}.`,
  });

  await D.save(path.join(__dirname, '../decks/C5_1_How_Do_You_Find_a_Way.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
