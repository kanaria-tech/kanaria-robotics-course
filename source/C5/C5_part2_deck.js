// Deck C5_2 "Ways for real machines": cars, smooth paths, whole floors, long distances, learned planners.
//   node C5/C5_part2_deck.js            writes decks/C5_2_Ways_for_Real_Machines.pptx
// Numbers: C5_part2_numbers_all.py (writes the .json file read here). Pictures: see the comment at each slide.
const fs = require('fs'),
  path = require('path');
const NAME = 'Ways for real machines';
const H = require('../lib/head.js')('C5', NAME, 2, 'C5_part2_title_picture.jpg');
const { D, pres, X, C, A, G, S, md, fa, tb, src, opener, cap, lines, big, box, rows, roadmap, takeaway, check, HX, cites, formula } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'C5_part2_numbers_all.json'), 'utf8'));
const P = A + 'C5_part2_',
  M = G + 'C5_part2_';
const AM = 'B9770E'; // dark amber for text
// a bar chart with the look of the course
const bar = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(
    pres.charts.BAR,
    series.map((q) => ({ name: q[0], labels, values: q[1] })),
    {
      x, y, w, h,
      barDir: o.dir || 'bar',
      barGrouping: o.stack ? 'stacked' : 'clustered',
      chartColors: series.map((q) => HX[q[2]] || q[2]),
      barGapWidthPct: o.gap || 45,
      ...D.chartFonts,
      catAxisLabelFontSize: o.cf || 14,
      catAxisLabelColor: X.INK,
      catAxisOrientation: (o.dir || 'bar') === 'bar' ? 'maxMin' : 'minMax',
      valAxisHidden: o.val !== true,
      valAxisLabelFontSize: 13,
      valAxisLabelFormatCode: o.vf || 'General',
      valAxisLabelPos: o.vp,
      valGridLine: o.val ? { color: 'E3E8EC', size: 0.75 } : { style: 'none' },
      showValue: o.show !== false,
      dataLabelPosition: o.stack ? undefined : 'outEnd',
      dataLabelFormatCode: o.fmt || '#,##0',
      dataLabelFontSize: o.df || 15,
      dataLabelFontBold: true,
      dataLabelColor: X.INK,
      valAxisMinVal: o.lo ?? 0,
      valAxisMaxVal: o.hi,
      valAxisMajorUnit: o.unit,
      valAxisLogScaleBase: o.log,
      showLegend: o.leg ?? series.length > 1,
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
// Many random cases in one bar: it begins where 10% of the cases are below, the colour changes at the median,
// and it ends where 90% are below. data: [[10%, median, 90%], ...]
const spread = (s, labels, data, x, y, w, h, o = {}) =>
  bar(
    s,
    labels,
    [
      ['none', data.map((q) => q[0] - (o.lo || 0) + (o.lo || 0)), 'FFFFFF'],
      ['from the lowest tenth to the middle', data.map((q) => q[1] - q[0]), o.c1 || 'B9B3E6'],
      ['from the middle to the highest tenth', data.map((q) => q[2] - q[1]), o.c2 || 't'],
    ],
    x, y, w, h,
    { stack: true, val: true, show: false, leg: false, ...o },
  );
// three cards with a large number each, below a picture
const three = (s, list, y, h) => list.forEach((r, i) => big(s, 5.7 + i * 2.39, y, 2.25, r[0], r[1], r[2], h));
// cards with a question: number, question
const ask = (s, list, x, y, w, h, gap = 0.14, fs = 18) =>
  list.forEach((t, i) => {
    const Y = y + i * (h + gap);
    D.card(s, x, Y, w, h);
    D.dot(s, x + 0.2, Y + (h - 0.56) / 2, 0.56, X.DK, String(i + 1), { fs: 17 });
    D.txt(s, t, { x: x + 0.98, y: Y, w: w - 1.15, h, fontSize: fs, valign: 'middle' });
  });
(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture C5, part 2', 'Cars, smooth paths, whole floors, long roads, learned planners', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture shows a car that wants to go into a parking space. The thin lines are all short pieces of driving that the planner tried: violet forwards, orange backwards. The yellow line is the way that it chose.

Ask: "Why does the planner not draw a straight line from the car into the space?" A car cannot drive such a line. In part 1 the robot was a point and could go in every direction.

THE QUESTION OF THIS PART: a point on a map can go anywhere, but my machine has a steering wheel, a width and a brush. How do I find a way that this machine can really drive?

HOW C5 IS DIVIDED
Part 1: finding a way on a map (C5.1), random trees (C5.2), and what to do when something stands in the way (C5.3).
Part 2, this deck: cars (C5.4), smooth paths and speeds (C5.5), covering a floor (C5.6), long distances (C5.7), and learned planners (C5.8).

TWO LAYERS
The slides up to "Sources" are for everybody. They need school maths and no programming. The slides after "Go deeper" (C5.G10 to C5.G19) are for readers who want the program, the conditions and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is its own PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 225 minutes, without the quiz at the end. Suggested split over two sessions: C5.4 and C5.5 (about 95 minutes with the opening), then C5.6, C5.7, C5.8 and the exercise (about 130 minutes).

SHORT VERSION (90 minutes): in C5.4 the way of part 1, the two metres, the box with one car, and the test of the whole movement. In C5.5 the finished way that is improved, and the speeds. In C5.6 chance against lanes, turns, and overlap. In C5.7 the hospital and the shortcuts. In C5.8 what a network is, what it never saw, and the checker. Then the exercise.

EACH TOPIC NEEDS ONLY PART 1. The order can be changed, with one exception: C5.8 uses the library again, which C5.5 also uses.

THE THREAD from part 1: say what a state is, which moves exist, and what they cost. Every machine of today changes one of the three.

SAY THIS AT THE BEGINNING: parking cars, cleaning robots, tractors and robots in a hospital have people near them. Nothing in this lecture protects these people: no planner, no map of distances, no price, no collision test and no network. For this a machine needs a separate safety function that sees them and stops the motors (E3).`,
  );
  roadmap(
    s,
    [
      ['C5.4', 'How does a car get into a parking space?', 'Smallest circle, reverse gear, and A* with movements that a car can drive', '45 min', X.A],
      ['C5.5', 'How does a way become a smooth movement?', 'Improve a finished way, then give every point a speed', '40 min', X.T],
      ['C5.6', 'How do you cover the whole floor?', 'Lanes for cleaning robots, tractors and drones', '40 min', X.OK],
      ['C5.7', 'How do you plan a route of a thousand kilometres?', 'Road networks, rules, and shortcuts that are prepared before the question', '30 min', X.S],
      ['C5.8', 'Can a network learn to plan?', 'Learned guesses, learned movements, and a checker beside them', '40 min', AM],
    ],
    12.13,
    0.88,
    0.97,
    1.35,
  );
  D.txt(s, '**In the exercise** a robot cleans a room, first by chance and then in lanes.', { x: 0.6, y: 6.25, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Title only',
    'The idea stays, the machine changes',
    null,
    `FIVE MACHINES (3 min)
Read the table row by row and ask each time: "Which of the three has changed: state, moves or price?"

Car: the direction belongs to the state, and there are other moves.
A finished way: the whole way is now one state, a list of more than 100 points. We do not search any more, we improve.
Cleaner: there is no goal. The work is finished when every place has been visited. A complete state would have to say for every spot whether it is clean. So we do not search, we build the way from simple lanes.
Van: the same search as in part 1, but the graph has 18 million crossings, and the answer must come at once.
Network: many searches were done before. The network has learned from their results.

THIS TABLE IS A SMALL MAP OF ARTIFICIAL INTELLIGENCE: search, optimisation, construction with rules, data structures that are prepared in advance, and learning. Real systems use several of them together.`,
  );
  D.table(
    s,
    [
      ['Machine', 'A state is …', 'What is new?', 'What we do'],
      ['**Car**', 'x, y and the direction', 'It cannot go sideways', '[[a|Search with pieces that a car can drive]]'],
      ['**Robot with a finished way**', 'the whole way at once', 'It has to be smooth and quick', '[[t|Improve the way step by step]]'],
      ['**Cleaning robot**', 'which places are clean', 'No goal, only an area', '[[k|Build the way from lanes]]'],
      ['**Delivery van**', 'a crossing', '18 million crossings', '[[s|Prepare shortcuts, then search]]'],
      ['**Each of them**', 'what the sensors see', 'Many solved examples', '[[g|Learn from them, then check]]'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 2.8, 2.93, 3.4], fs: 17, rowH: [0.5, 0.86, 0.86, 0.86, 0.86, 0.86] },
  );

  D.courseMap(
    'C5',
    `COURSE MAP (1 min)
Part 2 uses the turning circle and the path follower of B1, the map of C4, and the way of part 1.

What comes later: C6 decides which goal is next. C7 improves a whole movement at once and says much more about optimisation. C8 plans when the position is uncertain. C9 is about self-driving cars. D2 explains how networks learn from examples and from trying.`,
  );

  // ════════════════ C5.4
  D.section('C5.4 Cars', 'C5.4');

  // animation: C5_part2_pictures_cars.py, part "opener"
  s = opener(
    'C5.4',
    'How does a car get into a parking space?',
    ['The space is beside you, and you cannot drive there directly. The planner has to know what a car can do.'],
    'About 45 minutes',
    `Transition slide.
Seen from above. Violet pieces are driven forwards, orange pieces backwards. The search grows from the car. When one of the pieces reaches the green space with the right direction, the way is found.

Ask: "Who has a driving licence? Describe how you park backwards." Somebody will say: "drive past, stop, turn the wheel, go back." The yellow line does the same. This follows from the moves and the prices; the program contains no rule for parking.`,
  );
  await D.fit(s, M + 'topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a tree of short curves grows in a car park, then a car drives past the free space and goes in backwards');

  // picture: C5_part2_pictures_cars.py, part "corners"
  s = D.slide(
    'Text left',
    'Who can drive the way of part 1?',
    [
      'Part 1 ended with a way of **24.7 m** through a library. It has straight lines and six corners.',
      'A round robot with two driven wheels can drive it: stop at the corner, turn on the spot, go on.',
      'A car cannot turn on the spot. The smallest circle of our car has a radius of 3.9 m, and the corners have no radius at all.',
      'So a way can be free of walls and still be **impossible for this machine**.',
    ],
    `THE BRIDGE FROM PART 1 (3 min)
The way: A* on the grid of the library, then the string was pulled (C5.1). All corners together turn by 193 degrees, the largest one by 49 degrees.

THE ROUND ROBOT needs about 2 seconds more for the six turns (with 90 degrees per second). We come back to this number in C5.5.

WHY NOT ROUND OFF THE CORNERS? For a small robot this works, and C5.5 does it. For the car it does not: with a radius of 3.9 m it would need an area that the library does not have between the shelves.

THE MOST COMMON MISTAKE in student projects: a planner for round robots on a robot that steers like a car. The path has corners, the controller cannot follow them, and everybody looks for the error in the controller.

QUESTION: "Which machines can turn on the spot?" Robots with two driven wheels, vehicles with tracks, platforms with mecanum wheels. Not cars, bicycles, ships and aeroplanes (B1).`,
  );
  await H.fig(s, P + 'topic4_corners.png', 'The library of part 1 with the way of 24.7 metres from A to B: straight lines and six corners of 49, 14, 25, 31, 34 and 40 degrees', {
    key: 'A planner must know the machine, not only the map.',
  });

  // animation: C5_part2_pictures_cars.py, part "circle"
  s = D.slide(
    'Text left',
    'A car cannot go sideways',
    [
      'The rear wheels roll straight ahead. The front wheels turn, here up to δ = 35°.',
      'So the car drives on a circle around a point beside its **rear axle**. L is the distance between the axles, R the radius of the smallest circle.',
      'At no moment can it move to the side. Such a machine is called **nonholonomic**. In open space it still reaches every place and direction, by driving back and forth.',
      'Its state has three numbers, and the driver has only two controls.',
    ],
    `TURNING CIRCLE (4 min)
THE FORMULA is known from B1.1. It comes from one triangle: the two axles and the centre of the circle. tan(delta) = L / R. L = 2.7 m, delta = 35 degrees, tan = 0.700, R = 3.856 m. The slides show 3.9 m, the programs use the exact value. This is the radius for the middle of the rear axle. The front corner on the outside needs a radius of about 6 m.

DEMONSTRATION: a volunteer pushes an office chair sideways: easy. Then a bicycle or a pram with fixed wheels: impossible.

THREE NUMBERS, TWO CONTROLS: x, y and direction on one side, pedal and steering wheel on the other side. NONHOLONOMIC is a statement about the speeds: at every moment one direction of movement is forbidden, and this rule cannot be written as a rule about places. That every state can still be reached in open space is a second statement. B1.G2 explains both.

QUESTION: "A robot with two driven wheels can turn on the spot. Is it nonholonomic, too?" Yes, it cannot go sideways either. But it can turn, drive and turn again. So its planner may ignore the fact.

OTHER ANGLES, same car: 20 degrees: 7.4 m, 30 degrees: 4.7 m, 40 degrees: 3.2 m.`,
  );
  await H.fig(s, M + 'topic4_circle.gif', 'Animation: a car drives on its smallest circle, the centre of the circle lies on the line of the rear axle; it cannot move sideways');
  formula(s, 'C5_part2_eq_R', null, 5.7, 5.45, 7.03, 1.15, { fs: 21 });

  // picture: C5_part2_pictures_cars.py, part "predict"
  s = D.slide(
    'Text left',
    'Predict: two metres to the left',
    [
      'A car has to stand **two metres farther to the left**, with the same direction.',
      'There is enough room on all sides. Its smallest circle has a radius of 3.9 m.',
      'Take a pencil and draw both ways. Then write down two lengths.',
      'The answer is on the next slide.',
    ],
    `PREDICT (3 min)
Let the students draw alone for one minute, then compare in pairs. Collect some lengths on the board before you go on.

A TYPICAL DRAWING is an S curve forwards. It leads two metres to the left, but it ends several metres farther ahead, not beside the start.

A HINT if nobody finds the second way: "How do you leave a parallel parking space?"

Readers without a teacher: stop here and draw. It takes one minute, and the next slide is much more interesting afterwards.`,
  );
  await H.fig(s, P + 'topic4_predict.png', 'A car seen from above, and the same car in pale colour two metres farther to the left with the same direction');
  ask(s, ['How long is the shortest way if the car may only drive **forwards**?', 'How long is it with the **reverse gear**?'], 5.7, 4.2, 7.03, 1.08);

  // animation: C5_part2_pictures_cars.py, part "two_metres"
  s = D.slide(
    'Text left',
    'Two metres to the left: 26 m or 7.5 m',
    [
      '**Only forwards:** a complete loop. Such a shortest curve always consists of arcs of the smallest circle and at most one straight line (Dubins, 1957).',
      '**With the reverse gear:** forwards a little, back in an S, forwards a little (Reeds and Shepp, 1990).',
      'Formulas give both curves at once. A planner uses them for the last metres, when the way to the goal is free.',
    ],
    `DUBINS AND REEDS-SHEPP (4 min)
DUBINS CURVES: only forwards. Six patterns are enough: LSL, RSR, LSR, RSL, LRL, RLR (L = left, S = straight, R = right). The program calculates all six and takes the shortest. Here: LSL, 26.2 m.

REEDS-SHEPP CURVES: forwards and backwards. There are 48 patterns. Here the shortest one is: right (forwards), left (backwards), right (backwards), left (forwards). Four arcs, 7.5 m.

WITHOUT OBSTACLES! Both curves are the shortest ones on an empty field. With walls around, a search is needed.

WHO NEEDS WHICH: an aeroplane or a fast boat cannot go backwards: Dubins. A car or a warehouse truck: Reeds-Shepp.

QUESTION: "Is the shorter way also the quicker way?" Not necessarily. Every change of the direction means braking, stopping and starting again. This is a price, and we come to it soon.

FOR MANY GOALS: 20,000 random goals around the car. The way with the reverse gear is shorter in 87% of the cases, typically by a factor of 1.6. C5.G10 has the chart.`,
  );
  await H.fig(s, M + 'topic4_two_metres.gif', 'Animation: on the left a car needs a loop of 26 metres to stand two metres farther left, on the right it needs 7.5 metres with the reverse gear');
  big(s, 5.7, 5.58, 3.4, '26.2 m', 'only forwards', X.T, 1.08);
  big(s, 9.33, 5.58, 3.4, '7.5 m', 'forwards and backwards', X.S, 1.08);
  src(s, `${cites('dubins1957', 'reeds1990')}. Lengths: own calculation.`, 5.7, 6.69, 7);
  D.deeper(s, 'C5.G10', 'All patterns, many goals');

  // picture: C5_part2_pictures_cars.py, part "pieces"
  s = D.slide(
    'Text left',
    'New moves: short pieces of driving',
    [
      'On the grid a robot had eight neighbours. A car can use at most the one ahead and the one behind.',
      'So we give the search other moves: short **pieces of driving**. Left, straight, right, each forwards and backwards.',
      'Pieces in a row make a tree of ways that the car can drive. It grows quickly: 216 ways after three pieces.',
      'For another machine, take other pieces. The search stays the same.',
    ],
    `MOTION PRIMITIVES (3 min)
The technical word for such a piece is motion primitive.

6 x 6 x 6 = 216 ways of putting three pieces in a row. Some of them end in the same place. After ten pieces it would be 60 million. So the search must throw most of them away. The next slide shows the rule.

TWO WAYS TO DO IT
1. State lattice (Pivtoraiko and Kelly, 2005): the pieces are calculated carefully in advance, so that each one starts and ends on a grid point with one of, for example, 16 directions. Then it is a normal graph. C5.G5 in part 1 shows it.
2. Hybrid A* (next slide): the pieces are simple arcs that end somewhere in a cell. The exact place is stored.

OUR PROGRAM uses ten pieces of 70 cm: five positions of the steering wheel, each forwards and backwards.

PIECES FOR OTHER MACHINES: a drone has pieces like "climb to the right". A long robot with mecanum wheels has "sideways" as well.

A LINK: a language model builds a text from a fixed set of pieces of words. Some driving networks predict pieces of driving in the same way, one after the other.`,
  );
  await H.fig(s, P + 'topic4_pieces.png', 'Pieces of driving: 6 ways after one piece, 36 after two pieces, 216 after three pieces; forwards violet, backwards red');
  three(s, [['6', 'one piece', X.T], ['36', 'two pieces', X.T], ['216', 'three pieces', X.A]], 5.05, 1.25);
  src(s, `The idea: ${D.cite('pivtoraiko2005')}.`, 5.7, 6.45, 7);

  // picture: C5_part2_pictures_cars.py, part "boxes"
  s = D.slide(
    'Text left',
    'One box keeps one car',
    [
      'We cut the car park into squares of 40 cm and the directions into steps of 5°. One square with one step of direction is a **box**.',
      'Each box keeps only one car: the one that the search looks at first. The others are thrown away.',
      'But the box remembers the **exact** place and direction. So the next piece starts exactly where the last one ended.',
      'This search is called **hybrid A***.',
    ],
    `HYBRID A STAR, THE IDEA (4 min)
THE NAME: it is a hybrid between a grid (boxes that can be counted) and exact positions.

WITHOUT THE EXACT PLACE the car would jump to the middle of the box after every piece. The way would have small steps and wrong angles.

WHAT YOU LOSE: the promise of the best way. Two cars in the same box are treated as equal, although one stands 20 cm farther to the left. Only one survives. Perhaps the other one would have come around the next corner. C5.G11 measures how much this costs.

WHICH ONE SURVIVES? As long as a box waits in the queue, a cheaper car replaces the old one, and the old entry of the queue is thrown away. When the search has looked at the box, it is closed. The queue is sorted by price plus guess, so nearly always, but not always, the cheapest car is the one that stays.

COUNT WITH THE CLASS: a car park of 26 x 15 m. 26 / 0.4 = 65, 15 / 0.4 = 37.5, so 38. 360 / 5 = 72. 65 x 38 x 72 = 177,840 boxes. A car park of 100 x 100 m: 250 x 250 x 72 = 4.5 million.

THE METHOD was published by Dolgov, Thrun, Montemerlo and Diebel in 2008.`,
  );
  await H.fig(s, P + 'topic4_boxes.png', 'Two chains of driving pieces on a grid. Left: every car is put into the middle of its box, and the way has jumps. Right: every car keeps its exact place, and the way has no jumps.', {
    key: 'One box for each square **and** direction: 65 × 38 × 72 = 177,840 boxes for our car park.',
    src: `The method: ${D.cite('dolgov2008')}.`,
  });
  D.deeper(s, 'C5.G11', 'Hybrid A* in detail');

  // animation: C5_part2_pictures_cars.py, part "carpark"
  s = D.slide(
    'Text left',
    'The search in the car park',
    [
      'The search looked at 2,424 of the 177,840 boxes. The way is 20.8 m long, with one change to the reverse gear.',
      'The car drives past the space and goes in backwards. The program contains no rule for this. It follows from the moves, the prices and the walls.',
      'Stanford’s car Junior planned like this in a race in 2007. Nav2 has the method, too.',
      '“Free” means: free **on the map**. A child behind the car is not on it. This search **protects no person** (E3).',
    ],
    `HYBRID A STAR, THE RESULT (4 min)
IN THE ANIMATION: first the search, then the way, then the drive.

NUMBERS of our program: 2,424 boxes looked at, 22 milliseconds on one core of a notebook (December 2026). 6.1 m of the 20.8 m are driven backwards. The body keeps at least 13.8 cm from the other cars.

COLLISION TEST: the program tests the rectangle of the car every 10 cm along the way, and makes it 8 cm fatter on every side. The slide "Test the whole movement" explains why.

PEOPLE IN A CAR PARK: they walk between the cars, children are hidden behind them, and the car goes backwards for 6 m. The 13.8 cm are a gap to the cars on the map. A car that parks by itself needs a separate safety function that watches the direction in which it drives, also behind it, and that stops it in time (E3). A low speed alone protects nobody.

Ask: "Why not forwards into the space?" The goal direction says: nose out. And the lane is too narrow for the smallest circle.

JUNIOR came second in the final of the DARPA Urban Challenge in 2007. The paper reports a complete new plan in 50 to 300 milliseconds on the computers of the car, for parking lots and for turning round on a blocked road.

AFTERWARDS the way is usually smoothed, because the pieces know only a few positions of the steering wheel. C5.5 shows how a way is smoothed.

NAV2: the planner is called Smac Hybrid-A*. It uses Dubins or Reeds-Shepp curves (December 2026).`,
  );
  await H.fig(s, M + 'topic4_carpark.gif', 'Animation: the search with 2,424 boxes in a car park, then the car drives past the free space and parks backwards');
  src(s, `Own program after ${D.cite('dolgov2008')}. Junior: ${D.cite('montemerlo2008')}. Nav2: ${D.cite('nav2_docs')}, December 2026.`, 5.7, 6.1, 7.03);

  // picture: C5_part2_pictures_cars.py, part "guesses"
  s = D.slide(
    'Text left',
    'Two guesses, and the larger one counts',
    [
      'A* needs a guess of the rest of the way (C5.1). The straight line is weak here: it says “2 m”, and the car needs 7.5 m.',
      '**Forget the car, keep the walls:** the way of a point through the map, from one Dijkstra search.',
      '**Forget the walls, keep the car:** the shortest curve on an empty field.',
      'Both are never too high. So the **larger** of the two is a safe guess, and the better one.',
    ],
    `TWO GUESSES (4 min)
WHY DOES THE STRAIGHT LINE FAIL? The car stands beside the goal, 2 m away. The straight line says "nearly there". So the search first looks at all boxes near the goal before it accepts that it has to drive away.

HOW TO MAKE A SAFE GUESS: solve an easier problem exactly. "Easier" means: leave out a rule. Without the rule the way can only become shorter. So the guess is never too high. This works for puzzles and timetables, too.

ASK: "Why is the larger of two safe guesses safe?" If both are never above the truth, then the larger one is not above it either. "Would the sum be allowed?" No, it can be too high.

THE MAP GUESS needs care: a point on a grid with eight directions walks up to 8% farther than a straight line. Our program multiplies its length by 0.9238 and takes away one diagonal of a cell. Otherwise it could be too high. C5.G11 has the details.

In the paper about Junior the guess for the empty field is calculated once and stored in a table. It is the same for every map.`,
  );
  await H.fig(s, P + 'topic4_guesses.png', 'Left: guess 1 for any robot, a dotted way that leaves a dead end and goes round the walls. Right: guess 2 for a car, a curve with a piece in reverse gear on an empty field.', {
    key: 'A safe guess comes from an **easier problem** that you can solve exactly.',
    src: `The two guesses: ${D.cite('dolgov2008')}.`,
  });

  // native charts, numbers: "lots" and "yards"
  s = D.slide(
    'Text left',
    'Which guess helps where?',
    [
      'One car park can be luck. So we made 300 random car parks and 200 random yards with dead ends.',
      '**Car park:** the car itself is the problem. The guess that knows the car saves more than 40% of the work.',
      '**Yard:** the buildings are the problem. Here the guess that knows the map helps, too, and both together are best.',
      'The savings differ from case to case: in 8 of 10 yards by a factor of 1.4 to 4.7.',
    ],
    `MANY CASES (4 min)
THE CHARTS show the median: half of the cases need fewer boxes, half need more.

CAR PARKS (300 random ones, 292 solved): straight line 2,231, map 2,318, car 1,266, both 1,264. Eight of ten cases with both guesses lie between 425 and 5,816 boxes. Both guesses against the straight line: typically a factor of 1.7, in eight of ten cases between 1.2 and 2.3, at best 4.2.

YARDS (200 random ones of 60 x 40 m with U-shaped buildings, 168 or 169 solved): straight line 181,408, map 118,465, car 128,987, both 82,144. Factor: typically 2.0, in eight of ten cases between 1.4 and 4.7, at best 13.

FROM THE PAPER ABOUT JUNIOR, two examples: with the guess that knows the car 1,465 instead of 21,515 nodes. In a place with dead ends, both guesses together 10,588 instead of 68,730. Our savings are smaller. Large savings in single examples are possible, and they are not typical in our maps.

WHY WE SHOW SO MANY CASES: a method that is tested on one map is not tested. Ask for the number of cases whenever somebody shows you a factor.`,
  );
  {
    const L = ['Straight line', 'Knows the map', 'Knows the car', 'Larger of both'],
      K = ['straight', 'flat', 'car', 'both'];
    bar(s, L, [['Boxes', K.map((k) => Math.round(J.lots.places[k][1])), 't']], 5.7, 1.35, 7.03, 2.5, {
      title: '292 car parks: boxes looked at (median)', hi: 2600, gap: 35,
      alt: 'Bar chart for car parks: straight line 2,231 boxes, guess that knows the map 2,318, guess that knows the car 1,266, the larger of both 1,264',
    });
    bar(s, L, [['Boxes', K.map((k) => Math.round(J.yards.places[k][1])), 'a']], 5.7, 3.95, 7.03, 2.5, {
      title: '167 yards with dead ends: boxes looked at (median)', hi: 215000, gap: 35,
      alt: 'Bar chart for yards: straight line 181,408 boxes, guess that knows the map 118,465, guess that knows the car 128,987, the larger of both 82,144',
    });
  }
  src(s, 'Own simulation. The charts count the maps that were solved with all four guesses.', 5.7, 6.52, 7);

  // picture: C5_part2_pictures_cars.py, part "street"
  s = D.slide(
    'Text left',
    'Predict: turning round in a street',
    [
      'The car has to turn round in a street that is 7.4 m wide between the houses. On the right there is a square.',
      'Every metre costs 1, and turning the steering wheel costs a little. The planner also gets a **price for each change** between forwards and backwards.',
      'The same search runs three times. Only the price for a change is different.',
      'What do you expect?',
    ],
    `PREDICT (3 min)
Let the students write down a number of changes for each price. Then go on.

THE UNIT: a price of 10 for a change means "I would rather drive 10 metres farther than change the direction once more." Always translate a weight into such a sentence. If the sentence sounds wrong, the number is wrong.

THE PRICE FOR STEERING is 0.15 for a turn of the wheel from straight to full. It is the same in all three runs.

HELP: the smallest circle has a diameter of 7.7 m for the middle of the rear axle. The street is 7.4 m wide. So one bend is not enough.`,
  );
  await H.fig(s, P + 'topic4_street.png', 'A street between houses seen from above, with an open square at its right end. A car stands in the street, the goal is the opposite direction.');
  D.table(
    s,
    [
      ['Price for one change', 'How many changes?', 'How long is the way?'],
      ['**0** (free)', '', ''],
      ['**10** (like 10 metres)', '', ''],
      ['**25** (like 25 metres)', '', ''],
    ],
    { x: 5.7, y: 4.6, w: 7.03, colW: [2.63, 2.2, 2.2], fs: 16, rowH: [0.46, 0.5, 0.5, 0.5] },
  );

  // picture: C5_part2_pictures_cars.py, part "prices"
  s = D.slide(
    'Text left',
    'The price decides how the car drives',
    [
      '**Free:** three changes between the houses, 15 m.',
      '**10 metres each:** two changes, 18 m.',
      '**25 metres each:** the car goes to the square and drives a large loop. 49 m, and no change.',
      'The search is the same every time. People decide what a change is worth: for passengers, for the tyres, for the cars that wait.',
    ],
    `PRICES FOR CARS (3 min)
RESULTS of our program: change free: 15.2 m, 3 changes, 6.4 m backwards. Change = 10: 17.8 m, 2 changes. Change = 25: 49.1 m, 0 changes. With a price of 1 the way is the same as with 0, with a price of 3 it is the same as with 10.

THESE ARE THE WAYS THAT THIS SEARCH FINDS, not always the cheapest ones that exist: each box keeps only one car. With the straight line as the guess the same program finds a loop of 48.7 m for the price 25. It is half a metre shorter.

THE SMALL PRICE FOR STEERING MATTERS, TOO: without it a free change gives 7 changes and 14.6 m. The car then moves to and fro all the time to save half a metre.

IN 300 RANDOM CAR PARKS the price matters less than in this street: with free changes 1.4 changes on average and up to 9, with a price of 25 metres 1.0 on average and up to 7. Most ways need the same changes, whatever they cost.

OTHER PRICES that planners for cars use: a metre backwards costs more than a metre forwards. Turning the wheel costs something, so that the way does not wobble. Being close to other cars costs something. In Nav2 they have names like reverse penalty, change penalty and cost penalty.

DISCUSSION: "A robot taxi with passengers: which price? An empty robot taxi? A forklift in a hall?" For a forklift, driving backwards is normal work.

THE SAME IDEA AS THE LIBRARY in part 1: a planner answers exactly the question that it is asked.`,
  );
  await H.fig(s, P + 'topic4_prices.png', 'Three ways to turn round in a street: three changes of direction between the houses, two changes, or a loop over the square without any change');
  three(s, [['15 m', '3 changes', X.A], ['18 m', '2 changes', AM], ['49 m', 'no change', X.OK]], 5.5, 1.1);
  src(s, 'Own calculation.', 5.7, 6.65, 5);

  // animation: C5_part2_pictures_cars.py, part "between"
  s = D.slide(
    'Text left',
    'Test the whole movement, not only its ends',
    [
      'One piece of driving, 2.8 m long. At the start and at the end the car is free. In between it hits a thin post.',
      'We drove 28,736 random pieces of 70 cm past thin posts. A test only at the end missed **8 of 100** collisions. Seven tests per piece still missed 1 of 100.',
      'The rule of part 1 helps: make the body fatter by **half the distance** that its farthest point moves between two tests. Then none was missed.',
    ],
    `COLLISIONS BETWEEN THE TESTS (4 min)
THE PICTURE: the post has a radius of 5 cm. At the start it is 45 cm away from the car, at the end 6 cm. In the middle of the piece it is 73 cm inside the car.

THE EXPERIMENT: 28,736 pieces of 0.7 m that started free, posts 10 cm thick. 2,670 pieces touched the post. Missed: 210 with one test at the end (7.9%), 98 with two tests (3.7%), 54 with four (2.0%), 25 with seven (0.9%).

THE DISTANCE BETWEEN TWO TESTS is not the way of the rear axle. On the smallest circle the farthest corner of the body moves 1.55 times as far. The rule must use this larger number. Our planner tests every 10 cm: 10 x 1.55 / 2 = 7.8 cm. So its body is 8 cm fatter, not 5 cm. The start and the end are both tested with this fatter body.

TEST MORE OFTEN, WITHOUT A FATTER BODY, helps only a little and guarantees nothing: seven tests still missed 25 collisions.

THE PRICE: a fatter body also refuses some free pieces. With one test at the end, 35 of 100 free pieces were refused. With seven tests, 5 of 100. So test more often, then the body has to grow only a little.

ANOTHER METHOD measures the distance and moves on exactly as far as nothing can be touched. It needed 3 tests on average. C5.G12 shows it, together with the test of a finished movement.

SAY IT TO THE STUDENTS: this is one of the most common errors in planning programs. The picture on the screen looks fine, and the robot hits the edge of a table.

THE TEST KNOWS ONLY THE MAP. It says nothing about people and about things that moved after the map was made (E3).`,
  );
  await H.fig(s, M + 'topic4_between.gif', 'Animation: a car drives a bend. The first and the last position are free, but in between its side sweeps over a thin post.', {
    key: 'Free at both ends does **not** mean free in between.',
    src: 'Own simulation.',
  });
  D.deeper(s, 'C5.G12', 'Test the whole movement');

  s = D.slide(
    'Title only',
    'Which planner for which wheels?',
    null,
    `CHOOSING (3 min)
Cover the right column and let the students decide.

ROUND, TWO DRIVEN WHEELS: the direction does not matter, because the robot turns on the spot and has the same shape in every direction.

LONG, TWO DRIVEN WHEELS: the angle matters because of the shape (the sofa of part 1), although the wheels could do everything.

TRUCK WITH A TRAILER: one more angle, between truck and trailer. Driving backwards is unstable: a small error grows, and the driver has to correct all the time. Special planners exist.

SMALL AND ROUND, BUT WITH HYBRID A*: it works, but it calculates a third number that is not needed.

NAV2 has a planner for each of the first three rows: a search on the grid, a state lattice, and hybrid A* (December 2026).`,
  );
  D.table(
    s,
    [
      ['Robot', 'What it can do', 'State', 'Planner'],
      ['**Small and round, two driven wheels**', 'turns on the spot', 'x, y', 'A* on the grid, then pull the string'],
      ['**Long, two driven wheels**', 'turns on the spot, needs room for it', 'x, y, angle', 'State lattice or hybrid A*'],
      ['**Car**', 'arcs, forwards and backwards', 'x, y, angle', 'Hybrid A* with Reeds-Shepp curves'],
      ['**Aeroplane with wings**', 'only forwards, wide arcs', 'x, y, height, angle', 'Dubins curves between points'],
      ['**Truck with a trailer**', 'like a car, backwards is difficult', 'x, y, two angles', 'Special pieces of driving'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.7, 3.4, 1.93, 3.1], fs: 17, rowH: [0.5, 0.82, 0.82, 0.82, 0.82, 0.82] },
  );
  src(s, `Planners for the first three rows: ${D.cite('nav2_docs')}, December 2026.`, 0.6, 6.45);

  // ════════════════ C5.5
  D.section('C5.5 Smooth paths and speeds', 'C5.5');

  // animation: C5_part2_pictures_smooth.py, part "opener"
  s = opener(
    'C5.5',
    'How does a way become a smooth movement?',
    ['A search gives a way with corners. Now we improve it: many small steps, like pulling a rubber band into place.'],
    'About 40 minutes',
    `Transition slide.
Four rubber bands begin at the red point and end at the green one. The round things push them away. Red points are too close to an obstacle.

Ask: "Do all four bands end at the same place?" No. A band cannot jump over an obstacle. The first guess decides on which side it stays. This becomes important in a few slides.

This topic stays short on purpose. C7 has much more about optimisation.`,
  );
  await D.fit(s, M + 'topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: four dotted paths between two points are pushed out of round obstacles and become smooth');

  // animation: C5_part2_pictures_smooth.py, part "improve"
  s = D.slide(
    'Text left',
    'Improve a finished way, step by step',
    [
      'Here is the way of part 1 again. The program turns it into a list of 121 points.',
      'In every step each point moves a little: towards the middle between its neighbours, and away from things that are too close.',
      'The way grows from 24.7 to **24.9 m**. It has no corners any more.',
      'The space to the nearest thing grows from 27 to **40 cm**, measured from the centre of the robot.',
    ],
    `OPTIMISATION (4 min)
The picture shows the middle of the library. The dashed line is the pulled string of part 1. The violet arrows show the push of the things that are too close.

THE WORD: improving something step by step until it does not get better is called optimisation. The method here is gradient descent: go a small step in the direction in which the price falls fastest.

THE NUMBERS: the robot has a radius of 20 cm. The string of part 1 was allowed to pass things at 27 cm from the centre. Now 40 cm remain nearly everywhere (39.7 at the closest place). The price for this is 24 cm more way.

WHY DO WE START WITH A WAY FROM A SEARCH? Because it is already on the right side of every wall. This division of work is common: a search finds a rough way, optimisation makes it smooth.

QUESTION: "What happens if the steps are too large?" The points jump over the best place and back again. The price goes up instead of down.

THE NUMBER OF POINTS: 121 in the animation, with small steps, so that you can see them. The numbers in this topic were calculated with 201 points.

THE LARGE CHANGES come first. After one large step the price has fallen from 32.7 to 27.1, after ten to 26.2, and at the end it is 26.1.`,
  );
  await H.fig(s, M + 'topic5_improve.gif', 'Animation: the way with corners through the middle of the library becomes smooth step by step, violet arrows push it away from the shelf, the door frame and the tables');
  src(s, 'Own calculation with the library of part 1.', 5.7, 6.45, 7);

  // picture: C5_part2_pictures_smooth.py, part "wishes"
  s = D.slide(
    'Text left',
    'Three wishes, one number',
    [
      'What is a “better” way? We write down three wishes: **short**, **few bends**, **away from things**.',
      'Each wish is a number that should be small. Each gets a weight. The sum is the price of the way.',
      'With wrong weights the result is bad. On the left the way touches the wall. On the right it goes straight through it.',
      'So a wish is **not a promise**: the collision test has to follow at the end.',
    ],
    `THE SUM (4 min)
READ THE PICTURES: left, the wish "away from things" is too weak. The way is short (24.0 m) and touches the wall. Middle: balanced (24.9 m). Right: the wish "few bends" is so strong that the way ignores the wall (23.6 m, 42 cm deep in the wall).

THE THREE NUMBERS in our program
Short: the squared distances between neighbours, added.
Few bends: how far each point is from the middle between its neighbours, squared and added.
Away from things: nothing if the distance is more than 45 cm. Otherwise the missing distance, squared.

MORE WISHES ARE MORE NUMBERS: "hold the cup upright", "keep the elbow low", "stay away from the end of the joint". Everything that can be written as a number that should be small can be added. For a search or a random tree such wishes are more difficult.

FOR ARMS this way of planning became known with CHOMP (2009), STOMP (2011) and TrajOpt (2013).

THE FORMULA and the step of the program come in C7.

QUESTION: "The way cuts a corner by 3 cm. Name two repairs." A larger weight for the third wish, or a larger distance (45 cm).`,
  );
  await H.fig(s, P + 'topic5_wishes.png', 'The same door three times. Left: the way touches the wall. Middle: a smooth way with space on both sides. Right: a nearly straight way that goes through a table and the wall.', {
    key: 'The weights are chosen by people. After every change of the way: **test for collisions again** (C5.1).',
    src: `Own calculation. For arms: ${cites('ratliff2009', 'kalakrishnan2011', 'schulman2013')}.`,
  });

  // picture: C5_part2_pictures_smooth.py, part "distance"
  s = D.slide(
    'Text left',
    'A map of distances',
    [
      'A normal map says “free” or “blocked”. A point inside a shelf learns nothing about the way out.',
      'A **distance field** stores for every place how far the nearest thing is. Inside a thing the number is negative.',
      'So every place also knows a direction: where does the distance grow? These are the arrows.',
      'The field is calculated once. Then every question is one look into a table.',
    ],
    `DISTANCE FIELD (3 min)
The three points in the picture: 1.71 m of space in the open room, 0.50 m under the desk edge, minus 0.10 m inside a shelf.

THE NAMES in the literature: signed distance field, SDF or ESDF. C4 builds such maps from camera pictures.

HOW IT IS MADE: for a grid with n cells there is a method that needs a number of steps in proportion to n. In Python: scipy.ndimage.distance_transform_edt.

FOR A ROBOT ARM: cover the arm with balls. For each ball one look into the table: distance minus radius. If one number is negative, the arm touches something. A graphics card can do this for thousands of positions at the same time.

IT ALSO HELPS THE COLLISION TEST: if the nearest thing is 50 cm away, a point can move 50 cm in every direction without a new test. C5.G12 uses this.

A WEAK POINT: in the middle between two things the direction jumps from one side to the other. And deep inside a large thing the arrows may point to the wrong side.`,
  );
  await H.fig(s, P + 'topic5_distance.png', 'The library as a distance field: pale red near walls, shelves and tables, white in open space; arrows point away from the nearest thing, three points are marked with 1.71 m, 0.50 m and minus 0.10 m', {
    key: 'A distance and a direction for every place.',
    src: 'Own calculation.',
  });

  // picture: C5_part2_pictures_smooth.py, part "tries"
  s = D.slide(
    'Text left',
    'The wrong side of the table',
    [
      'Sometimes there is no way from a search, only a random first guess.',
      'Here the first guess (dashed) goes through two tables that touch each other. They push the way in opposite directions, and the pushes cancel each other.',
      'No small step makes the way better. But it still goes through the tables.',
      'Such a result is called a **local minimum**: no small change makes the price lower, although a better way may exist farther away.',
    ],
    `LOCAL MINIMUM (3 min)
A room of 12.4 x 6 m with twelve round tables. The robot goes from the left to the right.

IS IT REALLY A LOCAL MINIMUM? A program with small steps can also stop too early, on a slope that is nearly flat. So we improved the red way with a second method until its price did not change any more. Then we tested it. Each point moved alone, by 0.001 to 10 mm: never better. 24,000 random changes of all points together, 0.1 mm to 5 cm: never better. 100 new beginnings, 1 cm beside it: all came back to the same way. This is a strong sign, but no proof. The price is 12.5, and the best free way of our 24 tries in this room has 6.5.

AN ERROR THAT WE MADE OURSELVES: in the first version every step had the same length. Between two things the points then jumped to and fro for ever, and many ways were called stuck although a free way was a few centimetres beside them. Now the steps become smaller and smaller. The share of free ways rose from 40 to 52 of 100.

DEMONSTRATION: draw a landscape with several valleys on the board. A ball rolls into the nearest valley. It does not see that the next valley is deeper.

ASK: "What would you do?" Collect the ideas: a larger step, a random kick, another first guess, a search first. All four are used in practice. The next slide takes the simplest one.

COMPARE WITH THE SEARCH IN PART 1: the search remembers all places and can go back to an old one. A small step of improvement knows only its neighbourhood.`,
  );
  await H.fig(s, P + 'topic5_stuck.png', 'A room with round tables. The dashed first guess goes through a group of tables that touch each other. The red result still passes between two of them, violet arrows push in opposite directions.', {
    key: 'Optimisation improves the way that it gets. It does **not search** for another one.',
    src: 'Own calculation.',
  });

  // animation: C5_part2_pictures_smooth.py, part "tries"
  s = D.slide(
    'Text left',
    'Then begin many times',
    [
      'We take 24 random first guesses and improve all of them at the same time.',
      'In this room 16 of 24 end free (green). The other 8 are stuck in a table (red).',
      'We throw the red ones away and take the best green one: 11.4 m.',
      'A graphics card has thousands of small processors. They can improve all 24 ways at once.',
    ],
    `MANY FIRST GUESSES (4 min)
This is the same room as on the last slide. Red and green are decided by the collision test at the end, not by the price.

FREE means here: at least 12 cm between the centre of the robot and every table. 12 cm is the radius of the robot.

THE GREEN WAYS ARE NOT EQUAL: the shortest has 11.4 m, the longest 16.2 m. So the first guess decides also how good the result is.

WHERE DO GOOD FIRST GUESSES COME FROM? A straight line, random bends, a way from a search or a random tree, a movement from yesterday that was similar, or a network (C5.8).

QUESTION: "Is this still planning, or is it gambling?" It is the same idea as the random tree in C5.2: many cheap tries. But every try is improved.`,
  );
  await H.fig(s, M + 'topic5_tries.gif', 'Animation: 24 random ways through a room with round tables are improved at the same time; 16 end free in green, 8 are stuck in red, the best one is amber');
  three(s, [['16 of 24', 'are free', X.OK], ['11.4 m', 'the best one', AM], ['16.2 m', 'the longest free one', X.G]], 5.4, 1.15);
  src(s, 'Own calculation.', 5.7, 6.62, 5);

  // native chart, numbers: "tries"
  s = D.slide(
    'Text left',
    'How many tries are enough?',
    [
      'We repeated this in 200 random rooms. **One** try found a free way in 52 of 100 cases.',
      'With 8 tries 94 of 100 rooms are solved, with 24 tries 99. Then the curve becomes flat.',
      'In one of the 200 rooms even 200 tries found nothing, although there is a way.',
      'More tries help most at the beginning. For a difficult room, begin with a way from a search.',
    ],
    `HOW MANY TRIES (4 min)
THE ROOMS ARE DIFFERENT: in an easy room 79 of 100 tries work, in a difficult one 20 of 100 (the borders of the middle 80%).

THE FORMULA for one room: if one try works with the chance p, and the tries do not depend on each other, then n tries fail together with the chance (1 - p)^n. A difficult room with p = 0.1 needs 44 tries, so that the chance of success is above 99%: ln(0.01) / ln(0.9) = 43.7.

THE FORMULA IS TOO OPTIMISTIC FOR MANY ROOMS: with the average p = 0.52, 8 tries would fail together in 3 of 1,000 rooms. We counted 57 of 1,000. The average does not know that the rooms are different.

THE SAME MISTAKE is made with language models: "one answer is right in half of the cases, so ten answers are nearly always enough." It is true only if every question is equally difficult.

MORE THAN 24 TRIES do not make the way much better either: the best of 24 is typically as short as the best of 200.

WHAT IS A FREE WAY WORTH? In the same room the longest free way is typically 1.2 times as long as the shortest one.

A WAY EXISTS IN EVERY ROOM: we tested this with a search on a fine grid before we used a room. So in one room the method failed 200 times. From the outside this looks the same as a room without a way (C5.2 had the same problem).`,
  );
  {
    const K = [1, 2, 4, 8, 16, 24, 50, 100, 200];
    bar(s, K.map(String), [['Rooms solved', K.map((k) => (k < 100 ? Math.round(100 * J.tries['solved with ' + k][0]) : +(100 * J.tries['solved with ' + k][0]).toFixed(1))), 't']], 5.7, 1.35, 7.03, 4.1, {
      dir: 'col', title: 'Rooms with a free way, of 100', xt: 'Number of tries', hi: 110, gap: 40, fmt: 'General',
      alt: 'Bar chart: 52 of 100 rooms are solved with one try, 72 with 2, 87 with 4, 94 with 8, 98 with 16, 99 with 24 and with 50, 99.5 with 100 and with 200',
    });
  }
  D.card(s, 5.7, 5.55, 7.03, 0.85);
  D.txt(s, 'Every room has its own difficulty. So test on **many rooms**, not many times in one.', { x: 5.95, y: 5.55, w: 6.6, h: 0.85, fontSize: 17, valign: 'middle' });
  src(s, 'Own simulation: 200 random rooms with 12 round tables.', 5.7, 6.5, 7);

  // native chart, source: Sundaralingam and others 2026
  s = D.slide(
    'Text left',
    'Many tries on a graphics card',
    [
      'NVIDIA’s program library **cuRobo** plans for robot arms in this way: many first guesses, improved together on one graphics card.',
      'The version of 2026 also calculates the **torques** of the motors. Without a load, both versions solve nearly everything.',
      'With 3 kg in the hand the older version solves only 77%. Its movements look fine, but the motors are too weak for them.',
    ],
    `CUROBO (4 min)
SOURCE: the paper about cuRoboV2 by its authors at NVIDIA (2026). Measured by the authors, in calculation, not with a real arm: 2,600 problems from two public collections, the arm is a Franka Panda, the graphics card an RTX 4090. A movement counts as solved only if the torques stay inside the limits. The chart is drawn by us.

OTHER PLANNERS IN THE SAME TABLE with 3 kg: 71.5 and 75.4% for VAMP, a very quick planner with random trees on a normal processor. Without load: 95.5 and 95.8%.

TIME: 48 ms for the new version and 36 ms for the older one (three quarters of the problems are quicker than this).

3 kg IS THE PAYLOAD LIMIT of this arm. A2 showed how a load far from the body needs a large torque.

THE GENERAL POINT: what is missing in the plan comes back during the movement. A plan without torques lets the robot stop in the middle of the way with an error.

BE CAREFUL WITH COMPARISONS: a program on a large graphics card against one on a normal processor. Look for the computer in every such table.`,
  );
  bar(s, ['Without load', 'With 3 kg'], [['cuRoboV2 (2026)', [99.7, 99.7], 'k'], ['cuRobo (2023)', [97.9, 77.1], 'g']], 5.7, 1.35, 7.03, 4.0, {
    dir: 'col', title: 'Problems solved, in percent', hi: 118, fmt: '0.0', gap: 60, cf: 16, df: 16,
    alt: 'Bar chart: without load cuRoboV2 solves 99.7 and cuRobo 97.9 percent, with 3 kg 99.7 and 77.1 percent',
  });
  D.card(s, 5.7, 5.45, 7.03, 0.95);
  D.txt(s, 'What is missing in the **plan** goes wrong in the **movement**.', { x: 5.95, y: 5.45, w: 6.6, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `Measured by the authors, 2,600 problems in simulation: ${D.cite('sundaralingam2026')}.`, 5.7, 6.5, 7.03);

  // animation: C5_part2_pictures_smooth.py, part "speed"
  s = D.slide(
    'Text left',
    'How fast along the way?',
    [
      'The way is ready. Now every point gets a **speed**.',
      'In a bend a cup of coffee on the robot slides to the outside. So every bend has a highest speed (B1): R is the radius of the bend, a the sideways acceleration that we allow.',
      'Our smallest bend has a radius of 1.0 m. With a = 0.5 m/s² the robot may drive 0.7 m/s there.',
      'On the straight parts it drives 1.0 m/s.',
    ],
    `SPEED ALONG THE WAY (3 min)
A PATH IS NOT YET A MOVEMENT. In part 1 a path was a list of places. With a speed at every place it becomes a trajectory: a list of places and times.

THE LIMITS HERE are the same as in B1: top speed 1.0 m/s, sideways 0.5 m/s2, speeding up and braking 0.6 m/s2.

CALCULATE WITH THE CLASS: the square root of 0.5 x 1.0 is 0.71 m/s. What about a radius of 2 m? The square root of 1 is 1.0 m/s: no need to slow down.

THE RESULT: 24.9 m in 27 seconds. The robot drives at top speed on 78% of the way. There are five places where it has to be slower.

FOR AN ARM the limits are the torques of the motors, and each joint has its own. The question is the same.`,
  );
  await H.fig(s, M + 'topic5_speed.gif', 'Animation: a robot drives the smooth way through the library, green at 1.0 m/s, red in the bends, with a clock and the speed');
  src(s, 'Own calculation. Limits as in B1.', 5.7, 6.35, 3);
  D.card(s, 0.6, 5.35, 4.75, 1.05);
  D.eq(s, 'C5_part2_eq_v', 0.75, 5.35, { fs: 26, w: 4.45, h: 1.05 });

  // native chart, numbers: "smooth"
  s = D.slide(
    'Text left',
    'Look ahead: brake before the bend',
    [
      'The grey line is the highest speed that the bends allow. The robot cannot jump from 1.0 to 0.7 m/s.',
      '**Forwards** through the list: never speed up more than allowed.',
      '**Backwards** through the list: never brake harder than allowed. So the robot begins to brake before the bend.',
      'If the limits are independent of each other, nothing faster is possible. Friction, motors and gentle starts can change this.',
    ],
    `TWO PASSES (4 min)
B1.G9 has the program. In words:
1. For every point, write down the highest speed from the bend and the top speed.
2. Forwards: the speed at the next point is at most what the acceleration allows.
3. Backwards from the end: the same with the brakes.

WHY BACKWARDS? Only at the bend do we know how slow we have to be. Going back from there, we find the last point where braking is still in time. A driver does the same with the eyes.

WHEN IS THIS THE QUICKEST MOVEMENT? For a point that moves on a fixed path with a speed limit at every place and with constant limits for speeding up and braking, each limit on its own.

WHEN NOT? If braking and turning share the same grip of the tyres: 27.5 s instead of 27.2 s in our example. If the motor is weaker at high speed: 28.0 s. If the acceleration may change only slowly (limited jerk): up to 29.3 s. C5.G13 shows these cases.

QUESTION: "How long is the way from the start to 1.0 m/s?" 1.0 squared / (2 x 0.6) = 0.83 m.`,
  );
  lines(
    s,
    J.smooth.curve.s,
    [
      ['Highest speed in the bends', J.smooth.curve.lim, 'g'],
      ['Speed of the robot', J.smooth.curve.v, 'a'],
    ],
    5.7, 1.3, 7.03, 2.2,
    { title: 'Speed along the way (m/s)', xt: 'Way (m)', xu: 5, xf: '0', x0: 0, x1: 25, lo: 0, hi: 1.2, unit: 0.4, fmt: '0.0', leg: false, alt: 'Line chart: the speed rises from 0 to 1.0 m/s, falls in five bends to between 0.71 and 0.94 m/s, and ends at 0' },
  );
  lines(
    s,
    J.smooth.bend.s,
    [
      ['Highest speed in the bend', J.smooth.bend.lim, 'g'],
      ['Speed of the robot', J.smooth.bend.v, 'a'],
    ],
    5.7, 3.5, 7.03, 2.95,
    { title: 'The first bend, from 6 to 8 m', xt: 'Way (m)', xu: 1, xf: '0', x0: 6, x1: 8, lo: 0.6, hi: 1.1, unit: 0.1, fmt: '0.0', alt: 'Line chart: the highest speed falls from 1.0 m/s at 6.6 m to 0.71 at 7.0 m. The robot brakes from 6.5 m on, 10 centimetres earlier, and reaches 1.0 m/s again at 7.5 m' },
  );
  src(s, 'Own calculation: smooth way through the library, 24.9 m in 27.2 s.', 5.7, 6.5, 7);
  D.deeper(s, 'C5.G13', 'When is it the quickest?');

  // picture: C5_part2_pictures_smooth.py, part "ways"; native chart, numbers: "smooth"
  s = D.slide(
    'Text left',
    'The shortest way is not the quickest',
    [
      'Three ways from A to B, the same robot, the same limits.',
      '[[t|Grid way:]] 25.7 m and 12 corners. The robot stops at each corner and turns.',
      '[[a|Pulled string:]] 24.7 m, the shortest of the three, with 6 corners.',
      '[[k|Smooth way:]] 24.9 m without a stop. It is 20 cm longer than the string and saves **11 seconds**.',
    ],
    `SHORT AND QUICK (3 min)
THE NUMBERS
Grid way: 45.6 s driving and 6.5 s turning (585 degrees at 90 degrees per second), together 52.1 s.
String: 36.4 s driving and 2.1 s turning (193 degrees), together 38.5 s.
Smooth: 27.2 s.

WHY IS THE STRING SO MUCH SLOWER? The turning itself takes only 2 seconds. The time is lost by braking before each corner and starting again after it.

ASK BEFORE YOU SHOW THE CHART: "The string is the shortest. By how much is the smooth way slower?" Most people expect that it is slower.

A FAIR COMPARISON? A real robot can also round off a corner a little without stopping. Then the string becomes a smooth way, too. This is what a path follower does (B1), and then it leaves the path that was tested.

IS THE STRING THE SHORTEST WAY OF ALL? Nearly. It uses only corners of the grid way. If one corner may move by a few centimetres, the way becomes 1 cm shorter. C5.1 names 24.3 m as the shortest way with this gap.

STATES, MOVES, PRICES: the string was the best answer to "how short?". The question "how quick?" has another answer.`,
  );
  await D.fit(s, P + 'topic5_ways.png', 5.7, 1.35, 7.03, 2.75, 'The middle of the library with three ways: violet with many corners from the grid, orange with straight lines, green and smooth');
  bar(s, ['Grid way', 'Pulled string', 'Smooth way'], [['Seconds', [52.1, 38.5, 27.2], 'a']], 5.7, 4.2, 7.03, 2.25, {
    title: 'Seconds from A to B', hi: 60, fmt: '0.0', gap: 35,
    alt: 'Bar chart: grid way 52.1 seconds, pulled string 38.5 seconds, smooth way 27.2 seconds',
  });
  src(s, 'Own calculation: top speed 1.0 m/s, turning on the spot with 90° per second.', 5.7, 6.52, 7);

  s = D.slide(
    'Title only',
    'Three families of planners',
    null,
    `SUMMARY OF TWO LECTURES (3 min)
Go through the rows and let the students name an example for each family.

THE MIX IS NORMAL: a search or a tree finds a rough way through the narrow door, optimisation makes it smooth, and the speeds come at the end.

ASK: "Which family can say for certain that there is no way?" Only the search on a grid, and only for this grid.

THE LABYRINTH is the best test: improvement alone gets stuck there.

"MANY JOINTS": a grid with 100 steps for each of six joints has 10 to the power of 12 cells (C5.2).`,
  );
  D.table(
    s,
    [
      ['', 'Search on a grid', 'Random points', 'Optimisation'],
      ['**A picture for it**', 'water spreads', 'a tree grows', 'a rubber band is pulled'],
      ['**Needs a first guess**', '[[k|no]]', '[[k|no]]', '[[a|yes, or many]]'],
      ['**Many joints**', '[[a|no, 3 or 4 numbers]]', '[[k|yes]]', '[[k|yes]]'],
      ['**Labyrinth**', '[[k|yes]]', 'yes, slowly through narrow doors', '[[a|no, gets stuck]]'],
      ['**Smooth result**', '[[a|no]]', '[[a|no]]', '[[k|yes]]'],
      ['**Good for**', 'robots on a floor', 'arms between obstacles', 'the last step for both'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 2.9, 3.33, 3.0], fs: 17, rowH: [0.5, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );

  // ════════════════ C5.6
  D.section('C5.6 Cover the whole floor', 'C5.6');

  // animation: C5_part2_pictures_cover.py, part "opener"
  s = opener(
    'C5.6',
    'How do you cover the whole floor?',
    ['A tractor has no destination. Its work is finished when the whole field is finished. What counts is what is left over, and how often the machine has to turn.'],
    'About 40 minutes',
    `Transition slide.
A tractor drives lanes over a field. The green stripes are finished.

Ask: "Where does the tractor lose time?" In the turns. "Where does it miss a piece of the field?" At the edges and between the lanes.

Ask: "Which robots have the same work?" Vacuum cleaner, lawn mower, window cleaner, painting robot, a drone that takes pictures of a roof, a ship that measures the sea floor, a 3D printer that fills a layer.

The technical name is coverage path planning.`,
  );
  await D.fit(s, M + 'topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a tractor drives parallel lanes over a field at night and leaves green stripes');

  s = D.slide(
    'Text left',
    'Predict: cleaning by chance',
    [
      'This is the room of this week’s exercise. The free floor has 17 m². The brush of the robot is 30 cm wide, and it drives 0.5 m/s.',
      'The robot has no map and no plan. It drives straight on until something is directly in front of it. Then it turns to a random direction that is free, and goes on.',
      'Many of the first vacuum robots worked in a similar way.',
      'Write down your guesses.',
    ],
    `PREDICT (3 min)
QUESTION 1 can be calculated: 17 m2 / (0.30 m x 0.5 m/s) = 113 seconds.

For questions 2 and 3 collect some guesses on the board. Most people are too pessimistic for the first minutes and too optimistic for the last part of the floor.

THE ROOM: 5 x 4 m, a cupboard in the corner, a chest in the middle. The robot turns with 120 degrees per second.

WHAT THIS ROBOT KNOWS: whether its next small step is free, and whether a random new direction is free for the first 5 cm. A real one feels this with a bumper or sees it with a simple sensor. It does not remember where it was, and it does not know what is clean.

Readers without a teacher: write the three numbers down, then go on.`,
  );
  {
    // the room of the exercise, 5 x 4 m (webots_exercises/C5_2_clean_the_room/controllers/clean/tools.py)
    const k = 0.62, x0 = 7.65, y0 = 1.4;
    s.addShape(S.rect, { x: x0, y: y0, w: 5 * k, h: 4 * k, fill: { color: 'DDE3E8' }, line: { color: '22303C', width: 3 }, altText: 'Floor of the room, 5 by 4 metres', objectName: 'Room' });
    s.addShape(S.rect, { x: x0 + 3.2 * k, y: y0, w: 1.8 * k, h: 1.5 * k, fill: { color: '34424F' }, line: { type: 'none' }, altText: 'Cupboard in the corner', objectName: 'Cupboard' });
    s.addShape(S.rect, { x: x0 + 1.5 * k, y: y0 + 2.1 * k, w: 0.6 * k, h: 0.5 * k, fill: { color: '34424F' }, line: { type: 'none' }, altText: 'Chest', objectName: 'Chest' });
    s.addShape(S.ellipse, { x: x0 + 0.35 * k, y: y0 + 3.3 * k, w: 0.34 * k, h: 0.34 * k, fill: { color: 'E4572E' }, line: { type: 'none' }, altText: 'Robot', objectName: 'Robot' });
    D.txt(s, '5 × 4 m', { x: x0 + 5 * k + 0.12, y: y0 + 1.6 * k, w: 1.2, h: 0.4, fontSize: 16, color: X.G });
  }
  ask(
    s,
    ['A perfect robot, without turns and without a second visit: how many seconds for 17 m²?', 'How much of the floor is clean after **300 seconds** of chance?', 'When are **90 of 100** squares clean?'],
    5.7, 4.1, 7.03, 0.76, 0.1, 17,
  );

  // animation: C5_part2_pictures_cover.py, part "cleaners"
  s = D.slide(
    'Text left',
    'Chance is a slow cleaner',
    [
      'A perfect robot would need 113 seconds.',
      '**By chance** 77% of the floor is clean after 300 seconds. 58% of the squares were visited more than once, others never.',
      '**With lanes** the robot reaches 96% in 200 seconds, and it knows when it is finished.',
      'For lanes the robot needs a map and its place on this map (C3, C4). Chance needs neither, only a look a few centimetres ahead.',
    ],
    `CHANCE AGAINST LANES (4 min)
The room and the robots come from this week's exercise. Blue places were visited again and again.

THE LANES in the animation: always the nearest lane first, and at the end once along all walls. 82 m, 47 turns, 90% after 147 seconds.

CHANCE: 119 m in 300 seconds (150 m without the turns). 119 m x 0.30 m = 36 m2 of brushing for 13.1 m2 of clean floor. So every clean square was visited 2.7 times on average.

WHY DID PEOPLE BUY ROBOTS THAT CLEAN BY CHANCE? They were cheap, needed no map, and worked on when somebody moved a chair.

A LINK TO LEARNING MACHINES: trying at random is a good beginning if you know nothing about a problem. If you have a map of the problem, use it.

IS ONE RUN ENOUGH to say "77%"? The next slide has 200 runs.`,
  );
  await H.fig(s, M + 'topic6_cleaners.gif', 'Animation: two cleaning robots in the same room, the one that drives by chance reaches 77 percent in 300 seconds, the one with lanes 96 percent in 200 seconds');
  three(s, [['113 s', 'perfect, impossible', X.G], ['300 s', 'chance: 77% clean', X.A], ['200 s', 'lanes: 96% clean', X.OK]], 4.85, 1.35);
  src(s, 'Simulation with the program of the exercise.', 5.7, 6.4, 7);

  // native chart, numbers: "chance"
  s = D.slide(
    'Text left',
    'The last tenth takes the most time',
    [
      'We started the robot 200 times, each time with other random numbers.',
      'After 300 seconds between 59 and 84% are clean, typically 77%.',
      'The curve is steep at the beginning and flat later. The more is clean, the more often the robot drives over clean floor.',
      '90% takes typically **788 seconds**. The robot with lanes gets there in 147 seconds.',
    ],
    `200 STARTS (3 min)
THE CHART: the violet line is the median of 200 runs. The two grey lines are the borders of the middle 80%. The green line is the robot with lanes (one run is enough, it always drives in the same way).

90% CLEAN: typically 788 seconds, in the quickest run 523. One of the 200 runs did not get there in 1,200 seconds. The run of the exercise needs 869.

A SIMPLE LAW: if every piece of the way fell on a random place, the dirty part would shrink like exp(-x), where x is "brushed area divided by floor area". After brushing the area of the floor once, 37% are still dirty. Twice: 14%. Three times: 5%. After 300 seconds x is 2.1, and the law says 88% clean. The robot is worse, because it starts at walls, repeats lines and stays in corners. C5.G14 has the law.

QUESTION: "You double the battery. How much cleaner is the floor?" From 77% to about 88%. The second battery cleans only about a tenth of the floor.`,
  );
  {
    const q = J.chance.curve.filter((c) => c[0] <= 900),
      L = J.chance.lanes.curve,
      xs = [0, ...q.map((c) => c[0])];
    const at = (t) => { const e = L[L.length - 1]; if (t >= e[0]) return e[1]; const i = L.findIndex((p) => p[0] >= t); return L[i][1]; };
    lines(
      s, xs,
      [
        ['Lanes', [0, ...q.map((c) => at(c[0]))], 'k'],
        ['Chance, typical run', [0, ...q.map((c) => c[2])], 't'],
        ['A good run', [0, ...q.map((c) => c[3])], 'B0BAC3'],
        ['A bad run', [0, ...q.map((c) => c[1])], '8A97A3'],
      ],
      5.7, 1.35, 7.03, 4.6,
      { title: 'Clean floor in percent', xt: 'Seconds', xu: 100, xf: '0', x0: 0, x1: 900, lo: 0, hi: 100, unit: 20, alt: 'Line chart: with lanes 96 percent after 200 seconds; by chance typically 77 percent after 300 seconds, 88 after 600 and 91 after 900, with a narrow band for 200 runs' },
    );
  }
  src(s, 'Own simulation. Good and bad run: 1 of 10 runs is better or worse than this line.', 5.7, 6.1, 7);
  D.deeper(s, 'C5.G14', 'The law of chance');

  // picture: C5_part2_pictures_cover.py, part "direction"
  s = D.slide(
    'Text left',
    'Turns cost more than metres',
    [
      'The same field of half a hectare in two directions. A lane is 6 m wide. The tractor drives 2.5 m/s, and a turn takes 18 seconds.',
      'The metres are nearly the same: field divided by width. But the number of turns is not: 9 or 20.',
      'So the bad direction takes 41% longer.',
      'A good rule: find the direction in which the field is **narrowest**, and drive at a right angle to it.',
    ],
    `DIRECTION (4 min)
COMPUTED for this field of 0.52 hectares, 2.5 m/s on the lanes.
Best direction (8 degrees): 10 lanes, 854 m, 8.4 minutes. Worst direction (109 degrees): 21 lanes, 870 m, 11.8 minutes.

CHECK ONE VALUE WITH THE CLASS: 854 / 2.5 = 342 s, 9 turns x 18 s = 162 s, together 504 s = 8.4 min.

300 RANDOM FIELDS with straight sides and no inner corners: the worst direction takes typically 25% longer than the best one, in one of ten fields more than 51%. The metres typically differ by only 4%.

THE RULE IN THE LAST LINE always gave the fewest lanes. Its time was typically 1.3% above the best of 180 directions, at worst 7%, because the metres differ a little. "Along the longest side" is nearly as good: typically 1.7%, at worst 17%.

A HILL CHANGES THE ANSWER: on a slope the lanes should follow the height lines, otherwise the rain washes the soil down the lanes.

QUESTION: "What is a turn for a vacuum robot?" Stop, turn 90 degrees, move 30 cm, turn 90 degrees: about 2 seconds. For a lane of 5 m, which takes 10 seconds, this is little. For a lane of 1 m it is as much as the lane itself.`,
  );
  await H.fig(s, P + 'topic6_direction.png', 'The same field twice: 10 long lanes in 8.4 minutes, 21 short lanes in 11.8 minutes');
  D.table(
    s,
    [
      ['', 'Long lanes', 'Short lanes'],
      ['Driving', '854 m', '870 m'],
      ['Turns', '[[k|9]]', '[[a|20]]'],
      ['Time', '[[k|8.4 minutes]]', '[[a|11.8 minutes]]'],
    ],
    { x: 5.7, y: 4.1, w: 7.03, colW: [2.03, 2.5, 2.5], fs: 17, rowH: [0.48, 0.52, 0.52, 0.52] },
  );
  src(s, `Own calculation. The width across the lanes decides: ${D.cite('huang2001')}.`, 5.7, 6.35, 7);
  D.deeper(s, 'C5.G15', 'Which direction is best?');

  // animation: C5_part2_pictures_cover.py, part "pieces"
  s = D.slide(
    'Text left',
    'Cut the floor into easy pieces',
    [
      'Lanes are easy as long as nothing stands in the way. So we cut the floor into pieces **without anything** in the way.',
      'A line sweeps over the plan from left to right. Where a shelf begins or ends, one piece ends and another begins.',
      'Here we get eight pieces. Simple lanes are enough in each of them.',
      'One question remains: in which order?',
    ],
    `PIECES (4 min)
THE NAME is boustrophedon decomposition (Choset and Pignon, 1998). Boustrophedon is Greek: "as the ox turns" when it ploughs a field.

LET THE CLASS DO IT: draw an L-shaped room with one table on the board. One student moves a ruler from left to right, the others say "stop" when a new piece begins.

COUNT THE PIECES in the animation: 1 left, 2 above and 3 below the first shelf, 4 between the shelves, 5 above and 6 below the second shelf, 7 between the second shelf and the shelf at the upper wall, 8 on the right.

THE METHOD OF THE PAPER CUTS LESS: it cuts only where the line is split into two parts or where two parts become one again. At the shelf on the upper wall the free part only becomes shorter. So 5 and 7 would stay one piece, and the floor would have seven. We cut there, too, so that every piece is a rectangle.

IN A PROGRAM: sort all corners by x and go through the list. This is a sweep line, known from the lecture on algorithms.

ORDERS: with eight pieces there are 8 x 7 x 6 x ... = 40,320 orders. In each piece the robot can also start at different corners.

A WEAK POINT: every piece gets lanes in the same direction. A long, narrow piece would like its own direction.`,
  );
  await H.fig(s, M + 'topic6_pieces.gif', 'Animation: a sweep line cuts a room with three shelves into eight pieces, then every piece is filled with lanes', {
    key: '**8 pieces**, and 40,320 possible orders to visit them.',
    src: `A simple form of the method of ${D.cite('choset1998')}.`,
  });

  // picture: C5_part2_pictures_cover.py, part "round_trip" (first picture)
  s = D.slide(
    'Text left',
    'Predict: a round trip through 20 places',
    [
      'A robot starts at the red point, visits 20 places in an area of 114 × 50 m and comes back. In which order?',
      'There are 60,000,000,000,000,000 round trips, far too many to try them all.',
      'The picture shows the easiest rule: always go to the **nearest** place that is left. This gives 429 m.',
      'Where does this rule go wrong? Take a pencil and find a shorter trip.',
    ],
    `PREDICT (3 min)
THE NAME: travelling salesman problem.

COUNT: 20 places with a fixed start: 19 x 18 x 17 x ... x 1, divided by 2, because every trip can be driven in both directions: 6.1 x 10 to the 16th.

WHERE IS THE RULE BAD? At the end. It leaves single places behind and has to come back for them. The two long lines on the right are such a payment.

GIVE THE CLASS TWO MINUTES. Somebody will say: "remove the crossings." This is a good beginning. The next slide exchanges any two lines, also two that do not cross.

IN THE EXERCISE the places are lanes, and each lane can be driven in both directions.`,
  );
  await H.fig(s, P + 'topic6_round_trip_start.png', 'Twenty points joined by a round trip with crossings and two long lines, made by always going to the nearest point: 429 metres', {
    key: 'Your trip: how many metres do you save?',
  });

  // animation: C5_part2_pictures_cover.py, part "round_trip"
  s = D.slide(
    'Text left',
    'Exchange two lines, then look again',
    [
      'Take **any two lines** of the trip, cut both, and connect the ends the other way round. Is the trip shorter? Make the exchange that saves most. Repeat until none helps.',
      'Here four exchanges are enough: 340 m. An exact program finds no shorter trip.',
      'In 200 sets of 20 random places the nearest-first trip was typically **22%** too long. After the exchanges it was typically less than 1% too long, at worst 10%.',
    ],
    `ORDER (4 min)
THE METHOD is called 2-opt (Croes, 1958). Take two lines of the trip that are not neighbours, cut them, connect the ends the other way round, keep the result if it is shorter. The part between the two lines is then driven in the other direction. The program tests all pairs and takes the exchange that saves most.

THE LINES NEED NOT CROSS. In the animation the first exchange takes two lines that do not cross, and it saves most: from 429 to 396 m. Removing a crossing is only the easiest case to see.

WHY A CROSSING IS NEVER GOOD: in a triangle one side is shorter than the two others together. Draw a crossing on the board and show the two triangles.

IS 340 m THE BEST? The exchanges give no guarantee. We checked with the exact method of Held and Karp (1962), which works for about 20 places. With every further place its work doubles.

200 SETS: nearest first: typically 22% too long, eight of ten between 7 and 39%, at worst 54%. After the exchanges: exactly the best trip in 75 of 200 sets, typically 0.6% too long, one of ten more than 3.6%, at worst 9.8%.

A RANDOM ORDER is 2.8 times as long as the best trip. 933 m is the mean of 200 random orders for this set.

A LINK TO C5.5: this is improvement step by step again. It can get stuck, too. Begin again from another trip, and take the best.

QUESTION: "The robot has to empty its box at the station after every five places. What changes?" It becomes several round trips. The name is vehicle routing.`,
  );
  await H.fig(s, M + 'topic6_round_trip.gif', 'Animation: a round trip through 20 points becomes shorter with four exchanges of two lines, from 429 to 340 metres');
  three(s, [['933 m', 'a random order', X.G], ['429 m', 'nearest first', X.A], ['340 m', 'after 4 exchanges', X.OK]], 5.4, 1.1);
  src(s, `Own calculation. Methods: ${cites('croes1958', 'held1962')}.`, 5.7, 6.57, 4.5);
  D.deeper(s, 'C5.G16', 'Near, better, best');

  // picture: C5_part2_pictures_cover.py, part "overlap"
  s = D.slide(
    'Text left',
    'Lanes have to overlap',
    [
      'If the lanes only touch each other, a small error of the position leaves a dirty strip.',
      'So we put the lanes closer together. **Both** neighbours can be wrong, one to the left and one to the right. So we take twice the error.',
      'Brush 30 cm, error up to 4 cm: 30 − 8 = **22 cm** from lane to lane.',
      'This costs time: 23 lanes instead of 17 for a room of 5 m.',
    ],
    `OVERLAP (4 min)
"Error" means here: the robot is at most this far beside its lane.

THE FORMULA is for the worst case. With this spacing no strip can stay between two lanes, as long as the error is never larger than assumed and the robot drives both lanes to their ends. If the error is larger only once, the rule says nothing.

DEMONSTRATION: clean the board with a sponge and look at the lanes. Everybody overlaps them without thinking about it.

LANES: 5 m / 0.30 m = 16.7, so 17 lanes. 5 m / 0.22 m = 22.7, so 23 lanes.

QUESTION: "The brush is 20 cm wide, and the robot knows its place only to 10 cm. What now?" 20 - 20 = 0: no spacing can guarantee a clean floor. Find a better position, take a wider brush, or use a camera that sees the edge of the clean part, as a person does.

FARMERS lose money on both sides: a gap gives weeds, an overlap wastes seed and fertiliser. So a position that is exact to some centimetres is worth something to them (A3).`,
  );
  await H.fig(s, P + 'topic6_overlap.png', 'Three floors. Exact lanes 30 cm apart leave nothing. The same lanes with an error of 4 cm leave dark strips. Lanes 22 cm apart with the same error leave nothing.');
  formula(s, 'C5_part2_eq_cov', null, 5.7, 5.0, 7.03, 1.0, { fs: 24 });
  src(s, 'Own calculation.', 5.7, 6.2, 5);

  // native table, numbers: "error"
  s = D.slide(
    'Text left',
    'How much overlap is enough?',
    [
      '200 runs with each spacing. In every lane the robot is wrong by another amount, at most 4 cm.',
      '**30 cm:** a strip stays dirty in every run.',
      '**26 cm:** no strip in only 18 of 200 runs.',
      '**22 cm**, the rule of the last slide: no strip in any run. It costs 39 seconds more than 30 cm.',
    ],
    `200 RUNS (3 min)
"Dirty strips" are counted in the middle of the room, more than 32 cm from walls and furniture. We calculated the exact area that the brush did not touch.

WITH 30 cm typically 4,581 cm2 stay dirty, about the size of 7 sheets of A4 paper. With 26 cm typically 380 cm2, and in one run of ten more than 1,120.

HOW YOU COUNT CHANGES THE ANSWER: the exercise counts squares of 1 cm, and a square is clean when the brush was over its centre. In this way 33 of 200 runs with 26 cm look clean. In 15 of them a strip narrower than 1 cm is left between two rows of centres, together up to 224 cm2. So before you write "no strip", ask how narrow a strip your test can see.

WHAT THE RULE SAYS: no strip between two neighbouring lanes, if the robot drives both to their ends and is never more than 4 cm beside them. It says nothing about the edges of the room.

WHY DO SOME RUNS WITH 26 cm LEAVE NOTHING? A strip appears only if two neighbours are wrong in opposite directions by more than 4 cm together. For one pair of lanes the chance is 1 in 8. With 26 cm the room has 15 lanes, so 14 pairs, and a run without any strip is rare. DO NOT MULTIPLY (7/8) x (7/8) x ... here: two pairs that are neighbours share a lane, so they depend on each other. Calculated correctly, 15 lanes in a row leave no strip in 11% of the cases, and not in 15%. We counted 18 of 200, this is 9%. The room is not exactly this model: things cut some of the lanes, and near a wall the error is smaller.

WHICH ONE IS RIGHT? It depends on what a strip costs. In a corridor some narrow strips do not matter. Where nothing may be missed, for example when a robot looks for cracks in a tank, you need the rule, and a proof that the error is really never larger than assumed.

WHAT EVEN THE RULE DOES NOT SAY: "the brush was everywhere" is not "nothing is there". A sensor can pass over a thing and not notice it. So nobody walks onto dangerous ground, or climbs into a tank, because a coverage plan is finished. For this there are rules and people who are responsible.

IN THE EXERCISE, experiment 6 uses the same settings, and the random numbers have a fixed start. With 26 cm this start leaves narrow strips, and LUCK = 3 leaves nothing.

THE PERCENTAGE HARDLY CHANGES: the three spacings give 88, 91 and 90% clean (without the drive along the walls). The strips in the middle disappear in this sum. So look at WHERE something is missing, not only at the sum.`,
  );
  D.table(
    s,
    [
      ['Lanes every', 'Runs without a strip', 'Dirty strips, typical run', 'Typical time'],
      ['**30 cm**', '[[a|0 of 200]]', '4,581 cm²', '145 s'],
      ['**26 cm**', '**18 of 200**', '380 cm²', '160 s'],
      ['**22 cm**', '[[k|200 of 200]]', '0 cm²', '184 s'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.45, 2.05, 2.13, 1.4], fs: 18, rowH: [0.75, 0.62, 0.62, 0.62] },
  );
  D.card(s, 5.7, 4.35, 7.03, 1.25);
  D.txt(s, 'How sure do you need to be? The answer decides the spacing, and the spacing the time.', { x: 5.95, y: 4.35, w: 6.6, h: 1.25, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation: program of the exercise, settings of experiment 6.', 5.7, 5.8, 7.03);

  // picture: C5_part2_pictures_cover.py, part "where"
  s = D.slide(
    'Text left',
    'Field, hull, roof',
    [
      'The “brush” can be a plough, a jet of water, a spray gun, or the view of a **camera**.',
      'A drone flies h = 30 m above a roof. Its camera sees an angle of φ = 70°. So one picture is w = **42 m** wide.',
      'If pictures overlap by 70%, the next lane is 12.6 m away.',
      'Higher means fewer lanes, but small cracks disappear. The smallest thing that you want to see decides the height.',
    ],
    `OTHER BRUSHES (3 min)
THE FORMULA: half the width divided by the height is the tangent of half the angle. 2 x 30 x tan(35 degrees) = 2 x 30 x 0.700 = 42.0 m. 30% of 42 m = 12.6 m.

WHY SO MUCH OVERLAP? A program joins the pictures to one large picture. For this it needs the same points in several pictures. 70% is the number of our example.

HOW SMALL CAN WE SEE? With 4,000 pixels across 42 m, one pixel is 1.05 cm wide. A crack of 3 mm is invisible.

DO THE CALCULATION BACKWARDS with the class: a crack of 3 mm should be two pixels wide. So one pixel is 1.5 mm, the picture is 4,000 x 1.5 mm = 6 m wide, and the drone flies at 6 / (2 x 0.700) = 4.3 m. Now a lane is 1.8 m wide. A roof of 40 m needs 23 lanes, and the battery has to last (A5).

PEOPLE BELOW: a drone can fall. So nobody stands under it, and the rules for flying hold, whatever the coverage plan says (E3).

SHIP HULLS are curved. The lanes are planned on a map of the unrolled surface.`,
  );
  await H.fig(s, P + 'topic6_where.png', 'Three drawings: a tractor on a field, a robot that washes the hull of a ship, a drone above a roof with solar panels, with height h and width w');
  formula(s, 'C5_part2_eq_drone', ['w: width of one picture', 'h: height', 'φ: angle of the camera'], 5.7, 4.55, 7.03, 1.35, { fs: 24, split: 4.1, size: 17 });
  src(s, 'Own example.', 5.7, 6.1, 5);

  // animation: C5_part2_pictures_cover.py, part "field_steps"
  s = D.slide(
    'Text left',
    'A tractor needs space to turn',
    [
      '**1.** Keep a strip along the edge. There the tractor turns.',
      '**2.** Put parallel lanes into the rest.',
      '**3.** Choose the order. The next lane is too near for the turning circle. So take every second one, and the others on the way back.',
      '**4.** Connect the lanes with curves that the tractor can drive: Dubins or Reeds-Shepp (C5.4).',
      'The free library **Fields2Cover** does these steps, and Nav2 can use it.',
    ],
    `FOUR STEPS (4 min)
The animation shows our own small program, not the library.

NUMBERS: 8 lanes with 401 m, turns with 106 m. So a fifth of the way (21%) is turning. On a larger field this part is smaller.

THE SMALL CORNERS that the 8 lanes leave at their ends belong to the strip along the edge: two rounds of 4 m there cover 8 m, and nothing is left.

STEP 3: the turning circle has a radius of 2.4 m, the lanes are 4 m apart. A half circle into the next lane would need a radius of 2 m. Too narrow. Two lanes farther it is 4 m: no problem. Once, from number 4 to number 5 in the order of driving (the numbers in the picture), the tractor has to go to the lane beside it. There it needs a wider loop.

NOBODY STANDS ON THIS FIELD in our drawing. A real tractor that drives by itself can meet people and animals. The lanes and the turns say nothing about them. They need a separate safety function (E3).

WHAT THE DRAWING DOES NOT TEST: it plans the way of the middle of the tractor. In the turns this way comes as near as 1.4 m to the edge of the field, and a machine of 4 m width would swing over it. A real planner tests the whole body with its machine (C5.4) and makes the strip at the edge wider.

THE STRIP AT THE EDGE is called the headland. It is worked at the end or at the beginning. A harvester does it at the beginning, so that nobody drives over the corn.

NAV2: the project opennav_coverage connects Fields2Cover with Nav2 (checked in December 2026).

QUESTION: "What is missing for a real field?" Trees and ponds inside the field (cut into pieces), gates, wet corners, a tank that is full and has to be emptied. E5 looks at robots in agriculture.`,
  );
  await H.fig(s, M + 'topic6_field_steps.gif', 'Animation in four steps: a strip along the edge of a field, parallel lanes, numbers for the order, and the driven way with curves');
  src(s, `Own calculation for the middle of the tractor. Library: ${D.cite('mier2023')}. In Nav2: ${D.cite('opennav_coverage')}, December 2026.`, 5.7, 6.3, 7.03);

  // ════════════════ C5.7
  D.section('C5.7 Long distances', 'C5.7');

  // animation: C5_part2_pictures_roads.py, part "opener"
  s = opener(
    'C5.7',
    'How do you plan a route of a thousand kilometres?',
    ['A van does not plan with cells of five centimetres. It needs streets, rules, and an answer at once.'],
    'About 30 minutes',
    `Transition slide.
Dijkstra's search in a small invented city. The thick lines are fast streets. Look how the wave runs ahead on them: the price is time, not distance.

Ask: "A phone finds a way across a whole country at once. Did it look at all crossings in between?" It would take too long. Much of the work was done before the question came.

Robots use the same ideas in a hospital, in a warehouse and on a campus.`,
  );
  await D.fit(s, M + 'topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a coloured wave spreads over the streets of a city at night and finds the way between two points');

  // picture: C5_part2_pictures_roads.py, part "building"
  s = D.slide(
    'Text left',
    'A building is a small road network',
    [
      'A robot carries medicine through a hospital. The floor has 744,000 cells of 5 cm.',
      'But there are only **14 places** where the robot has to decide something, and 15 pieces of corridor between them.',
      'So we draw a graph by hand or from the map. It is called a **route graph**.',
      'Now rules are easy: this corridor slowly, this door: wait 9 seconds, this one only in one direction.',
    ],
    `ROUTE GRAPH (3 min)
NUMBERS: 62 x 30 m = 1,860 m2, divided by 0.0025 m2 = 744,000 cells. The hospital is invented.

THE SAME SEARCH as in C5.1 works on this graph: the points are places, the lines have a price.

WHY NOT ONLY A COSTMAP? You can write "expensive" into cells. But "wait here for the lift", "ask the door to open", "only from east to west" belong to a connection, not to a cell.

A PRICE FOR THIS: the robot stays on the lines. If a trolley stands in the corridor, the local planner goes around it (C5.3). This is for things. For patients, staff and visitors the robot has a separate safety function (E3). If the corridor is blocked completely, the line is closed and the search runs again.

A FLEET of robots uses the same graph. Several robots reserve corridors, so that they do not meet in a narrow one (E1).

QUESTION: "Where does the graph come from?" Often it is drawn in an editor. It can also be calculated: the lines that have the same distance to both walls.`,
  );
  await H.fig(s, P + 'topic7_building.png', 'Floor plan of a hospital with corridors as violet lines and 14 points: pharmacy, kitchen, lift, two wards, laboratory and the crossings between them', {
    key: '**14 points and 15 lines** instead of 744,000 cells.',
    src: 'Own example.',
  });

  // picture: C5_part2_pictures_roads.py, part "two_answers"
  s = D.slide(
    'Text left',
    'One building, two good answers',
    [
      'From the pharmacy to ward B. The robot drives 1.2 m/s, but only 0.5 m/s where many people walk. A door takes 9 seconds.',
      '[[a|Red:]] 76 m, the shortest way: 48 m quick, 28 m crowded (violet dots), and three doors (amber).',
      '[[k|Green:]] 98 m, no door, no crowd, and 41 seconds quicker.',
      'The graph is the same. The **price** on the lines is different: metres or seconds.',
      'Driving slowly alone **protects nobody**. A separate safety function has to stop the robot (E3).',
    ],
    `METRES OR SECONDS (3 min)
LET THE CLASS CALCULATE
Red: 48 m at 1.2 m/s = 40 s. 28 m at 0.5 m/s = 56 s. Three doors, 9 s each = 27 s. Together 123 s.
Green: 98 m / 1.2 m/s = 82 s.

OTHER PRICES: energy, the risk to disturb somebody, the noise at night.

THE PRICES CHANGE DURING THE DAY: at night the plan counts on few people, and the robot may drive 1.2 m/s everywhere. But the doors are still there. Red then needs 76 / 1.2 + 27 = 90 s. Green is still quicker.

THE 0.5 m/s ARE NO PROTECTION. They are chosen so that the robot disturbs less, and they go into the calculation of the time. A low speed alone protects nobody: the robot also has to see a person and stop in time. This is the work of a separate safety function (E3). It stays on at night, too, because a person can walk there at any hour.

QUESTION: "How many seconds may a door take at night, so that both ways are equal?" 98 / 1.2 - 76 / 1.2 = 18.3 s for three doors, so 6.1 s each.`,
  );
  await H.fig(s, P + 'topic7_two_answers.png', 'The hospital with two ways from the pharmacy to ward B: red through three doors and crowded corridors, green along the upper corridor without them');
  D.table(
    s,
    [
      ['Pharmacy to ward B', 'Metres', 'Doors', 'Seconds'],
      ['[[a|Red]]', '[[k|76]]', '3', '123'],
      ['[[k|Green]]', '98', '0', '[[k|82]]'],
    ],
    { x: 5.7, y: 4.95, w: 7.03, colW: [2.83, 1.4, 1.4, 1.4], fs: 17, rowH: [0.46, 0.5, 0.5] },
  );
  src(s, 'Own example.', 5.7, 6.55, 5);

  // native chart, source: Bast and others 2016, table 1
  s = D.slide(
    'Text left',
    'A continent in a tenth of a millisecond',
    [
      'The road map of Western Europe in this test has 18 million crossings. Dijkstra looks at half of them. This takes 2.2 seconds.',
      'With **shortcuts** that were prepared before, the same question looks at 280 crossings and takes 0.11 milliseconds. That is 20,000 times quicker.',
      'The answer is the same shortest way. The preparation took 5 minutes, once.',
      'In the chart every line means ten times more.',
    ],
    `ROAD NETWORKS (4 min)
SOURCE: a survey by Bast and seven other authors (2016), table 1. They measured the methods with the same road map: Western Europe, 18.0 million crossings, 42.5 million streets in one direction, random questions, one core of an Intel processor from 2010 (X5680, 3.33 GHz). The price is the driving time. Delays for turning are not in the model.

ALL VALUES: Dijkstra 9.3 million crossings, 2.2 s. From both sides 4.9 million, 1.2 s. Shortcuts (contraction hierarchies) 280 crossings, 0.11 ms. A large table made from the shortcuts (hub labels): 0.56 microseconds, with much more memory.

CALCULATE: 2,195,080 / 110 = 20,000. In one day one such core could answer 39,000 questions with Dijkstra and nearly 800 million with shortcuts.

WHEN IS PREPARATION WORTH IT? When many questions come for the same map. The road map of random points in C5.2 is the same idea.

TRAFFIC JAMS: if the times change every minute, the preparation is out of date. Other methods split the work: a slow part that depends only on the streets, and a quick part for the present times.`,
  );
  bar(s, ['Dijkstra', 'From both sides', 'With shortcuts', 'With a large table'], [['Milliseconds', [2195, 1200, 0.11, 0.00056], 's']], 5.7, 1.35, 7.03, 4.0, {
    title: 'Milliseconds for one question, Western Europe', cf: 15, val: true, show: false, log: 10, lo: 0.0001, hi: 10000, vp: 'high', leg: false,
    alt: 'Bar chart with an axis in steps of ten: Dijkstra 2,200 ms, from both sides 1,200 ms, with shortcuts 0.11 ms, with a large table 0.00056 ms',
  });
  three(s, [['2.2 s', 'Dijkstra', X.A], ['0.11 ms', 'with shortcuts', X.S], ['5 min', 'preparation, once', X.T]], 5.45, 1.05);
  src(s, `Measured by the authors of a survey, one processor core: ${D.cite('bast2016')}.`, 5.7, 6.58, 7.03);

  // picture: C5_part2_pictures_roads.py, part "by_hand"
  s = D.slide(
    'Text left',
    'A shortcut keeps the length',
    [
      'Five streets in a row. The crossings u and v are not important for the traffic. So we take them out of the map.',
      'For each of them we draw a **shortcut** with the same length: 3 + 2 = 5 and 4 + 1 = 5.',
      'From A to C the length is 10, as before. But now the search takes two steps instead of four.',
      'If another way from A to B is not longer, no shortcut is needed.',
    ],
    `SHORTCUTS BY HAND (4 min)
Do it on the board with the class. First cover the lower half of the picture.

A STORY FOR IT: a village lies on a country road. For people who only drive through, the village is not important. So we remove it from the map and write on the road: "from A to B: 5 minutes".

THE LAST SENTENCE is important. A shortcut is drawn only if the shortest way between two neighbours really goes over the crossing that is taken out. Otherwise the map would fill up with useless lines.

THE SHORTCUT REMEMBERS the crossing that it replaces. At the end the program unfolds the shortcuts again, and the driver gets the list of real streets.

QUESTION: "And if somebody lives at u and wants to go to C?" u is still there. It is only marked as less important. The next slide shows how the search uses this.`,
  );
  await H.fig(s, P + 'topic7_by_hand.png', 'Above: a row of streets A, u, B, v, C with 3, 2, 4 and 1 minutes. Below: u and v are taken out, two shortcuts of 5 minutes each join A with B and B with C.', {
    key: 'The result stays **exact**, because every shortcut has the length of the shortest way that it replaces.',
  });

  // animation: C5_part2_pictures_roads.py, part "shortcuts"
  s = D.slide(
    'Text left',
    'Shortcuts, made before the question',
    [
      '**Before:** take out one crossing after the other, the less important ones first. Draw shortcuts where they are needed.',
      '**Question:** search from both ends, and climb only to **more important** crossings. The two searches meet.',
      'Here it looks at 17 crossings, Dijkstra at 62.',
      'In 20 random cities with 2,500 crossings: 61 instead of 1,238. All 6,000 answers were right.',
    ],
    `CONTRACTION HIERARCHIES (5 min)
Geisberger, Sanders, Schultes and Delling, 2008. This is the method "with shortcuts" of the chart.

WHY ONLY UPWARDS? A long trip goes from a small street to a larger road, to a motorway, and down again. The program learns this order from the map. Looking from both ends, both halves of the trip go up.

WHICH CROSSING IS LESS IMPORTANT? A simple rule: the one that needs the fewest new shortcuts goes first. No person marks the motorways. They end up at the top by themselves, because many shortest ways use them.

OUR PROGRAM: 20 random cities with about 2,490 crossings and 3,920 streets. The preparation adds about 2,770 shortcuts and takes a tenth of a second in Python. 300 questions for each city. For each city we take the mean of its questions. The typical city (median of 20): Dijkstra 1,238, shortcuts 61.

THE LARGER THE MAP, THE LARGER THE GAIN: with 10,000 crossings 137 instead of 4,742.

C5.G17 explains why the answer is exact.`,
  );
  await H.fig(s, M + 'topic7_shortcuts.gif', 'Animation: 64 crossings are taken out one after the other and replaced by violet shortcuts, then two searches climb from both ends and meet');
  three(s, [['2,490', 'crossings (typical)', X.G], ['1,238', 'looked at: Dijkstra', X.A], ['61', 'looked at: shortcuts', X.S]], 5.46, 1.08);
  src(s, `Own simulation. Method: ${D.cite('geisberger2008')}.`, 5.7, 6.57, 4.5);
  D.deeper(s, 'C5.G17', 'Why this is exact');

  // picture: C5_part2_pictures_roads.py, part "three_plans"
  s = D.slide(
    'Text left',
    'Three planners, three clocks',
    [
      'A route through a city is not planned in steps of five centimetres. Three planners share the work.',
      'Each one gives the next one a goal that is a little farther ahead.',
      'If one of them finds no way, it has to tell the planner **before** it. Otherwise the robot waits in front of a closed corridor for ever.',
      'None of the three **protects a person** (E3).',
    ],
    `THREE LEVELS (3 min)
ONE EXAMPLE: a robot brings a parcel from the gate to the office.
Route: "past the library, not past the canteen." This changes when something is closed.
Way: "to the end of this street, around the flower pots." About once per second.
Movement: "a little to the left now, there is a suitcase." 10 to 20 times per second.

Way and movement are the global and the local planner of C5.3. The route is a new level on top of them.

NAV2 has a route server for the first level. Its developers report 0.003 ms for a graph with 100 points and 44 ms with a million points, against 50 to 400 ms for a planner on the free floor (December 2026). On the lines you can write speed limits, and things to do: open a door, change the map.

NONE OF THEM PROTECTS PEOPLE. In the right picture the local planner passes a suitcase. If a person stands there, it tries the same. This is driving well, not protection: its sensors can miss a person, and people move. A separate safety function has to stop the robot (E3).

THE MESSAGE BACK: C6 organises it. If "drive to the door" fails, the program for the whole task needs to know.

A LINK: a language model that plans "book a flight" in steps has the same levels and the same problem. An error in a small step has to reach the large plan.`,
  );
  await H.fig(s, P + 'topic7_three_plans.png', 'Three pictures: a route on a graph of corridors, a way through the rooms of the library, and a fan of short movements in front of a robot, and the chosen one passes a suitcase');
  D.table(
    s,
    [
      ['', 'Route', 'Way', 'Movement'],
      ['Works on', 'graph of corridors', 'map with cells', 'what the sensors see'],
      ['Looks ahead', 'kilometres', '10 to 100 m', '1 to 5 m'],
      ['How often?', 'when something closes', 'about once per second', '10 to 20 times per second'],
    ],
    { x: 5.7, y: 4.15, w: 7.03, colW: [1.3, 1.85, 1.9, 1.98], fs: 15, rowH: [0.42, 0.55, 0.48, 0.65] },
  );
  src(s, `Route server: ${D.cite('nav2_route')}, December 2026.`, 5.7, 6.45, 7);

  // picture: C5_part2_pictures_roads.py, part "campus"
  s = D.slide(
    'Text left',
    'Your turn: a parcel for the office',
    [
      'The numbers are minutes. Dashed: stairs. Arrow: one direction only.',
      '**1.** You walk from the gate to the office. Which way, how long?',
      '**2.** The robot cannot take the stairs. Which way now?',
      '**3.** You walk back to the gate. Is it the same way?',
      '**4.** The street from the dorm to the office is closed. What does the robot do?',
    ],
    `EXERCISE IN CLASS (6 min)
Four minutes in pairs, then two minutes to collect the answers. The answers are on the next slide.

HELP: do it like the water in C5.1. Begin at the gate and always continue from the place with the smallest number.

"Dorm" is short for dormitory, a house where students live.`,
  );
  await H.fig(s, P + 'topic7_campus.png', 'Campus as a graph with minutes: gate, library, garden, lab, canteen, dorm, sports, office; one connection has stairs, one is a one-way street', {
    key: 'Which places and which lines may the machine use? Write this down first, then search.',
  });

  s = D.slide(
    'Text left',
    'The four answers',
    [
      'The graph is always the same. The machine, the direction and the closed street change the answer.',
      'Stairs exist only for people. In a mixed fleet every robot has its own list of allowed lines.',
      'A one-way street makes “there” and “back” two different questions.',
      'One closed street can change the whole way, not only the part near it.',
    ],
    `ANSWERS (3 min)
All four were calculated with Dijkstra.

1. 4 + 2 + 4 + 4 = 14 minutes. The direct street from the lab to the office: 4 + 2 + 9 = 15.
2. 7 + 5 + 4 = 16 minutes. Many will say: library, garden, lab, dorm, office = 4 + 3 + 5 + 4 + 4 = 20.
3. 9 + 2 + 4 = 15 minutes. The street from the lab to the dorm is one-way, so the way back is another one.
4. 4 + 3 + 5 + 9 = 21 minutes. Through the sports hall: 7 + 5 + 4 + 6 = 22.

AN EXTRA QUESTION: "The robot has a battery for 30 minutes and has to come back. Can it do the trip?" 16 + 16 = 32 minutes. No. It needs a charging station at the office.`,
  );
  D.table(
    s,
    [
      ['Question', 'Way', 'Minutes'],
      ['**1** Person, there', 'gate, library, lab, dorm, office', '[[k|14]]'],
      ['**2** Robot, no stairs', 'gate, canteen, dorm, office', '[[k|16]]'],
      ['**3** Person, back', 'office, lab, library, gate', '[[k|15]]'],
      ['**4** Robot, street closed', 'gate, library, garden, lab, office', '[[k|21]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.3, 3.53, 1.2], fs: 17, rowH: [0.5, 0.82, 0.82, 0.82, 0.82] },
  );
  D.card(s, 5.7, 5.45, 7.03, 1.0);
  D.txt(s, 'States, moves, prices: here only the **moves** changed.', { x: 5.95, y: 5.45, w: 6.6, h: 1.0, fontSize: 18, valign: 'middle' });

  // ════════════════ C5.8
  D.section('C5.8 Learned planning', 'C5.8');

  // animation: C5_part2_pictures_learning.py, part "opener"
  s = opener(
    'C5.8',
    'Can a network learn to plan?',
    ['A planner begins from zero every time. A driver with twenty years of experience does not. Can a program learn from solved examples?'],
    'About 40 minutes',
    `Transition slide.
Every small line follows the arrow of the place where it is. All of them arrive at the green goal, from everywhere. This picture is not one way. It is an answer for every place at once.

Ask: "What is the difference between a route on paper and signposts at every corner?" After a wrong turn the paper is useless. The signposts still help.

THIS TOPIC COMES BEFORE D2, where learning is explained from the beginning. So the next slide says in simple words what a network is and what training is.`,
  );
  await D.fit(s, M + 'topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: hundreds of short lines flow around obstacles towards one green goal');

  // picture: C5_part2_pictures_learning.py, part "training"
  s = D.slide(
    'Text left',
    'What is a network, and what is training?',
    [
      'A **neural network** is a formula with many adjustable numbers. It turns an input (what the robot sees) into an output (the next step).',
      '**Training** means: show it many examples with the right answer, and change the numbers a little each time, so that the error gets smaller.',
      'Our small network sees 13 × 13 squares around the robot, and the direction and distance of the goal. It got 200,000 examples from 4,000 maps.',
    ],
    `NETWORK AND TRAINING (4 min)
GO THROUGH THE PICTURE from left to right, then the lower row.

THE FORMULA: every point in a layer takes a weighted sum of the points before it. In the two layers in the middle it then cuts away what is below zero. In the last layer nothing is cut: there are eight numbers, one for each step, and the largest one is the answer. The weights are the adjustable numbers. At the beginning they are random, and so are the answers.

ONE STEP OF THE TRAINING changes the numbers that had an influence on the error. A number behind a point that was cut to zero can stay as it is in this step.

THE TEACHER is Dijkstra's algorithm: for every square of every map it knows the best next step. If two steps are equally good, both count as right. In the picture only one step is right: up. The network says up and to the right. Then it has to go around the box, and the whole way is 0.8 squares longer.

WHAT IS LEFT AFTER THE TRAINING: 43,912 numbers. No map, no list of ways, no rule that a person could read.

THE INPUT: 13 x 13 = 169 squares, two numbers for the direction, one for the distance (up to 32 squares): 172 numbers.

AN EXAMPLE FOR THE CLASS: a child learns to catch a ball. It does not know the formula of the curve. It has seen many balls.

D2 has much more: how the numbers are changed, how one tests a network, and learning by trying without a teacher.`,
  );
  await H.fig(s, P + 'topic8_training.png', 'Above: a question (13 by 13 squares, the direction and the distance of the goal) goes into a network with 43,912 adjustable numbers, the answer is one of eight steps. Below: the teacher knows the right step, the two are compared, and the numbers are changed a little.', {
    key: 'After the training the examples are gone. Only the **numbers** remain.',
    src: 'Own network, trained for this lecture.',
  });

  // animation: C5_part2_pictures_learning.py, part "arrows"
  s = D.slide(
    'Text left',
    'An arrow in every place',
    [
      'A way is **one** answer. If somebody pushes the robot aside, it does not help any more.',
      'An arrow in every place is an answer for everywhere. It is called a **policy**.',
      'The rule for every place: price of a step plus the **value** of the place where it ends. The smallest sum wins, and the arrow points there.',
      'At first only the goal knows its value, 0. It spreads. After 22 rounds nothing changes any more.',
    ],
    `VALUE ITERATION (4 min)
THE COLOUR shows the value, which is the price of the rest of the way: green is near the goal, violet is far away. The arrow is the policy.

THE PRICE OF THE STEP belongs into the sum: a diagonal step costs 1.41, a straight one 1. Whoever compares only the values of the neighbours gets wrong arrows.

THE NAME of the method is value iteration (Bellman, 1957).

COMPARE WITH DIJKSTRA from the goal: the result is the same. Dijkstra needs less work, because it visits the places in a good order. The rounds are simpler, and they still work if the next place is not certain (next slide).

COUNT: 171 free places and the goal, 8 neighbours, 22 rounds: about 30,000 small steps.

THE TABLE GROWS QUICKLY: an arm with six joints and 100 steps for each has 10 to the power of 12 places (C5.2). With one byte for each arrow this is a table of 1,000 gigabytes, and one more joint makes it 100 times larger. So one trains a network that gives the arrow when it is asked. This is the reason for the next slides.

LEARNING BY TRYING (D2.1): there the robot does not know the prices and the next places. It has to try them.`,
  );
  await H.fig(s, M + 'topic8_arrows.gif', 'Animation: arrows spread from the goal over a map with walls until after 22 rounds every free place points towards the goal', {
    key: 'A way answers for **one** start. A policy answers for **every** place.',
    src: `Own calculation. Method: ${D.cite('bellman1957')}.`,
  });

  // picture: C5_part2_pictures_learning.py, part "wet"
  s = D.slide(
    'Text left',
    'A wet floor changes the plan',
    [
      'On a dry floor the best way runs directly beside the stairs: 10 steps.',
      'Now the floor is wet. In 2 of 10 steps the robot slips to the side. The best plan makes a detour: **14 steps**.',
      'With our plan for the dry floor it now falls in 62 of 100 cases. With the new plan this happens once in 26,000.',
      'The program has no rule for “keep away”. The distance follows from the chance and the price of a fall.',
    ],
    `UNCERTAINTY (4 min)
COMPUTED with value iteration. A step costs 1, falling costs 100. On the wet floor the robot slips with 10% to the left and with 10% to the right of its direction.

THE WET PLAN has 14 steps, and its expected price is 19.9, because slipping costs extra steps.

LET THE STUDENTS READ THE ARROWS in the right picture: directly above the stairs the arrows point AWAY from the stairs, not towards the goal. First to a safe place, then on.

WHY A WAY IS NOT ENOUGH HERE: after a slip the robot stands beside its way. It needs an answer for this place, too.

THE SIMPLE SOLUTION in most robots is a margin that is the same everywhere. The better one depends on the danger: much at the stairs, little at a curtain.

QUESTION: "And if a fall costs only 5?" Let the class guess. The best plan then goes straight onto the stairs with its first step. It falls nearly always, after 1.5 steps on average. In this model a fall ends the task, and 5 is cheaper than 20 steps. The program does exactly what the prices say. With a price of 20 the robot falls in 13% of the cases, with 1,000 its first step goes away from the stairs and it never falls.

SO A PRICE IS A DECISION OF PEOPLE, and it needs a test. If something must never happen, do not only give it a price: forbid it (C5.G18).

EVEN A FORBIDDEN SQUARE IS ONLY A RULE IN A PROGRAM. The robot can slip, or believe that it stands somewhere else. A robot that falls down the stairs can hurt or kill somebody below. So a real robot at stairs needs a separate safety function that does not use the map: a sensor that looks down and stops the motors (C4.1, E3), or a gate or a wall. "Once in 26,000" is a number of this small model and no proof for a real floor.

62% BELONGS TO OUR DRY PLAN. On the dry floor several plans with 10 steps are equally good. Another one falls in 48 of 100 cases on the wet floor.

C8 plans with uncertainty in a systematic way. C5.G18 has the formula and the program.`,
  );
  await H.fig(s, P + 'topic8_wet.png', 'Two maps with arrows: on the dry floor the way runs directly beside the stairs with 10 steps, on the wet floor it keeps its distance with 14 steps');
  three(s, [['10 steps', 'dry floor', X.OK], ['62%', 'fall: short way, wet floor', X.A], ['14 steps', 'the plan for the wet floor', X.T]], 4.35, 1.4);
  src(s, 'Own calculation. A step costs 1, a fall costs 100.', 5.7, 5.85, 7);
  D.txt(s, 'A price stops no robot. At real stairs a **sensor that looks down** has to stop the motors, or a gate stands there (E3).', { x: 5.7, y: 6.2, w: 7.03, h: 0.62, fontSize: 16 });
  D.deeper(s, 'C5.G18', 'The plan for bad luck');

  // picture: C5_part2_pictures_learning.py, part "guess"
  s = D.slide(
    'Text left',
    'A network that guesses for A*',
    [
      'First, a careful use of learning. The search stays. Only the **guess** of the rest of the way comes from a network.',
      'We compare it with the **octile** guess of part 1: the way on an empty grid. The violet squares were looked at.',
      'The network learned from 5,000 solved maps. It saves work compared with octile.',
      'But look at the fourth picture: octile **times 1.2**. This is one multiplication, without any training.',
    ],
    `LEARNED GUESS (4 min)
A map that is typical for our 1,000 test maps: 551 squares with Dijkstra, 110 with octile, 72 with the network, 60 with octile times 1.2.

OCTILE (C5.1): the shortest way in eight directions without obstacles. The real straight line is a little shorter, so it is a weaker guess: 130 squares on average instead of 109.

THE NETWORK: input are the place, the goal, the octile guess, 12 points on the line to the goal, and a rough picture of the map. Output is one number: how much longer is the way than octile says? 19,073 adjustable numbers, 250,000 examples.

WHATEVER THE NETWORK SAYS, the way uses only squares that are free on the map, because A* tests every square. A bad guess costs time or a longer way. This is the strong side of this design. What is not on the map, for example a person, is missing for this search, too (E3).

WITHOUT THE PROMISE: the network can guess too high. So the shortest way is not guaranteed any more (C5.1). The next slide has the numbers.`,
  );
  await D.fit(s, P + 'topic8_guess.png', 5.7, 1.35, 7.03, 5.05, 'The same map four times with the squares that A* looked at: 551 without a guess, 110 with the octile guess, 72 with the network, 60 with octile times 1.2');
  src(s, 'Own network, one typical map of 32 × 32 squares.', 5.7, 6.5, 7);

  // native chart, numbers: "learned"
  s = D.slide(
    'Text left',
    'Compare with the best simple rule',
    [
      'We trained the network five times and tested it on 1,000 new maps each.',
      'It needs 75 to 78 squares instead of 109. That looks like a success.',
      'But octile times 1.2 needs only **58**, and its ways are better, too.',
      'Many reports compare a new network only with a weak method. Here this would be Dijkstra: “7 times fewer squares!”',
    ],
    `ASK FOR THE BEST SIMPLE RULE (4 min)
ALL NUMBERS (1,000 maps, five trainings, each with its own random maps and its own random start)
Dijkstra 508 squares, always the shortest way.
Octile 109, always the shortest way.
Network 75 to 78, ways 1.3 to 1.4% longer on average, the worst way 18 to 53% longer.
Octile x 1.2: 58, ways 0.4% longer on average, worst 8%. The bound for this method is 20% (C5.G3).
Even a perfect guess needs 55 squares with our program. Many ways are equally short, and it looks at parts of several of them. So there is not much left to save.

THE NETWORK WITH A LIMIT: if its guess may be at most 1.2 times octile, it needs 68 to 70 squares, and the worst way is 10 to 12% longer. Better, and still behind the simple rule.

IS LEARNING USELESS HERE? On a flat map there is a very good formula. In problems without a good formula (many joints, long walls) learned guesses can win. Our small network does not win there either: on maps with long walls 368 to 370 squares, the simple rule 363.

THE HABIT TO TAKE FROM THIS SLIDE: for every learned method, look for the comparison with a well adjusted simple method. If it is missing, ask.`,
  );
  bar(s, ['Dijkstra, no guess', 'Octile (part 1)', 'Network (typical training)', 'Octile × 1.2'], [['Squares', [508, 109, 76, 58], 's']], 5.7, 1.35, 7.03, 3.35, {
    title: 'Squares looked at, mean of 1,000 new maps', hi: 590, cf: 15, df: 16, gap: 35,
    alt: 'Bar chart: Dijkstra 508 squares, octile 109, network 76, octile times 1.2 58',
  });
  D.table(
    s,
    [
      ['The way is too long', 'Octile', 'Network', 'Octile × 1.2'],
      ['on average', '0%', '1.4%', '[[k|0.4%]]'],
      ['on the worst map', '0%', '[[a|18 to 53%]]', '8%'],
    ],
    { x: 5.7, y: 4.85, w: 7.03, colW: [2.23, 1.6, 1.7, 1.5], fs: 16, rowH: [0.46, 0.5, 0.5] },
  );
  src(s, 'Own networks, own test maps.', 5.7, 6.45, 4);
  D.deeper(s, 'C5.G19', 'How far to trust it?');

  // animation: C5_part2_pictures_learning.py, part "walker"
  s = D.slide(
    'Text left',
    'Without a search: what did it never see?',
    [
      'Now without any search: the network says the next step, again and again.',
      'It learned on maps with small boxes. Left: a new map of this kind. It arrives.',
      'Right: the **library** of part 1. It walks to and fro behind a wall and never reaches the goal.',
      'It has no memory and no map. And it does not say “I am not sure”.',
    ],
    `OUTSIDE THE EXAMPLES (4 min)
The violet square is everything that the network sees: 13 x 13 squares. The dashed line is the shortest way.

WHY TO AND FRO? At one place it says "right", at the next one "left". It does not remember that it was there before. A search would.

WHY SO BAD AT WALLS? In the examples there were only boxes. A box ends soon, so "go around it" always worked. A long wall is a new situation.

THE TWO RUNS ARE EXAMPLES that we picked to show the two results. The next slide has the counts.

THE NAME for this problem: the test cases come from another distribution than the training cases (out of distribution). It concerns every learned system, not only robots.

QUESTION: "How could the robot notice that it is lost?" The same place for the third time. No progress for some seconds. The next step hits something. These are simple tests, and we use them at the end of this topic.`,
  );
  await H.fig(s, M + 'topic8_walker.gif', 'Animation: on the left the network finds the goal between small boxes, on the right it walks to and fro behind a wall of the library and never arrives', {
    key: 'A network is good where its **examples** were. Outside them it still answers, and gives no warning.',
    src: 'Own network, two example runs.',
  });

  // native chart, numbers: "learned"
  s = D.slide(
    'Text left',
    'The same network on three kinds of maps',
    [
      'Five trainings, 1,000 new tasks on each kind of map. We count how often the network arrives.',
      'On maps like its examples: **84 of 100**.',
      'In the library, from random places to random places: 49.',
      'On maps with long walls: 17.',
      'A test on the wrong maps would have promised far too much.',
    ],
    `COUNTS (3 min)
RANGES OVER THE FIVE TRAININGS: same kind 83.6 to 85.5%, library 46.9 to 52.4%, long walls 16.1 to 17.3%.

WHAT HAPPENS TO THE OTHERS? Most walk in circles. Some hit something: under 1% on the same kind, 7 to 14% in the library, up to 12% on maps with long walls.

EACH OF THE FIVE TRAININGS had its own random maps and its own random start. On the same kind of maps they are nearly equal. In the library the hits differ by a factor of two. So one training alone says little about new situations.

THE WAY FROM A TO B of part 1: four of the five networks find it.

WHAT HELPS: more kinds of maps in the examples (try this first), a larger view, a memory. All of them are used in real systems. The question stays: "And the next kind of map, which is not in the examples?"

FOR YOUR OWN PROJECT: do not take the test cases from the same recording as the examples. Take another building, another day, another robot.`,
  );
  bar(s, ['New maps, same kind', 'Library of part 1', 'Maps with long walls'], [['Arrives', [84, 49, 17], 't']], 5.7, 1.35, 7.03, 3.9, {
    title: 'The network arrives, of 100 tasks', hi: 100, cf: 16, df: 18, gap: 50,
    alt: 'Bar chart: the network arrives in 84 of 100 tasks on new maps of the same kind, in 49 of 100 in the library and in 17 of 100 on maps with long walls',
  });
  D.card(s, 5.7, 5.4, 7.03, 1.0);
  D.txt(s, 'Always ask: **on which cases** was it tested, and were they different from the examples?', { x: 5.95, y: 5.4, w: 6.6, h: 1.0, fontSize: 18, valign: 'middle' });
  src(s, 'Own networks: mean of five trainings.', 5.7, 6.5, 5);

  // source: Fishman and others 2023
  s = D.slide(
    'Text left',
    'Learn from a slow teacher',
    [
      'The same for robot arms, on a large scale (**MπNets**, 2023): a classic planner solved 3.27 million tasks, and a network learned from it.',
      'It needs 0.33 seconds for a movement. Its teacher needs 7, a more thorough planner 16.',
      'It solves 95 of 100 tasks that its teacher can solve.',
      'Harder tasks, which the thorough planner can solve: 76 of 100. The teacher itself solves only 50 of these.',
    ],
    `IMITATION (4 min)
SOURCE: Motion Policy Networks, Fishman and others (2023), University of Washington and NVIDIA. All numbers are measured by the authors, in simulation, on 1,800 tasks for each test: shelves, tables and drawers. 576,532 different scenes for the training.

THE INPUT is a cloud of points from a depth camera (D1) and the joint angles, the output is a small movement of all joints. Then the network looks again.

TWO PLANNERS: a "global" one that needs 16.5 s, and a "hybrid" one that needs 7.4 s. The network in the text learned from the hybrid one.

TWO TESTS: tasks that the hybrid planner can solve (network 95.3%), and tasks that the global planner can solve (network 75.8%, hybrid planner 50.2%). So on the second test the pupil is better than its teacher. The authors give two reasons. They trained only with the smooth ones of the teacher's movements. And if the teacher missed its goal by a little, they took the place where it ended as the goal of this example.

WHY A PROGRAM AS THE TEACHER? No person can show a million movements. A classic planner can work all night, and its movements are free of collisions.

THE GAIN IS NOT ONLY TIME: the network needs no exact model of the scene, and it looks again after every small step.

A LATER TEST by other researchers (2025) used other scenes. There the same network solved 0 to 2.5% of the tasks. This is the last slide again.

D2 calls this method learning by imitation.`,
  );
  [
    ['Teacher', 'A classic planner solves random tasks in advance. It may be slow.', X.T, md.MdSchool],
    ['Network', 'It sees the scene and learns the next small movement.', X.S, md.MdPsychology],
    ['Robot', 'Look, move a little, look again. No search.', X.A, md.MdPrecisionManufacturing],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.18;
    D.card(s, 5.7, y, 7.03, 1.06);
    D.dot(s, 5.92, y + 0.18, 0.7, r[2], '');
    D.txt(s, r[0], { x: 6.85, y, w: 1.4, h: 1.06, fontSize: 19, bold: true, valign: 'middle', color: r[2] });
    D.txt(s, r[1], { x: 8.25, y, w: 4.35, h: 1.06, fontSize: 16, valign: 'middle' });
  });
  await D.icon(s, md.MdSchool, 6.05, 1.66, 0.44, 'FFFFFF', 'Teacher');
  await D.icon(s, md.MdPsychology, 6.05, 2.84, 0.44, 'FFFFFF', 'Network');
  await D.icon(s, md.MdPrecisionManufacturing, 6.05, 4.02, 0.44, 'FFFFFF', 'Robot arm');
  three(s, [['0.33 s', 'its teacher: 7 s', X.S], ['95 of 100', 'tasks its teacher solves', X.OK], ['76 of 100', 'harder ones, teacher: 50', X.A]], 4.95, 1.4);
  src(s, `Measured by the authors in simulation, 1,800 tasks per test: ${D.cite('fishman2023')}.`, 5.7, 6.5, 7.03);

  // native chart, source: Yang and others 2025, table 1
  s = D.slide(
    'Text left',
    'When things move',
    [
      'A newer network (**DRP**, 2025) learned from 10 million movements. It looks at the scene again after every small step.',
      'If nothing moves, it is as good as the optimiser cuRobo.',
      'If things float through the scene, it solves 76 instead of 40 of 100 tasks. A small classic part helps it: **without** this part it is 32.',
      'If something blocks the goal for some time, the optimiser solves none. The network waits or goes around.',
    ],
    `REACTING (3 min)
SOURCE: Deep Reactive Policy, Yang and others (2025). Measured by the authors in simulation, more than 4,000 tasks. Table 1: static 82.97 (cuRobo) and 84.60 (DRP), floating things 39.50 and 75.50, goal blocked 0 and 66.67.

DRP IS TWO PARTS: a learned network, and a small classic module that pushes the goal of the movement away from quick things. So this is a mixture. The network alone: 32.0% with floating things, less than cuRobo. If floating things also block the goal, the network alone solves 0.25%, with the module 65.25%.

THE OTHER SIDE OF THE TABLE: on the tasks of MπNets, where nothing moves, cuRobo solves 99.8% and DRP 83.7%.

cuRobo WAS THE FIRST TEACHER of this network. After that it was trained further in simulation with a second teacher, a quick controller that knows the exact distances. So the pupil can react, and its first teacher cannot.

WHY DOES THE OPTIMISER FAIL AT A BLOCKED GOAL? It looks for a movement that ends at the goal now. If the goal is blocked, there is none. "Wait a moment" is a decision of another level (C6).

QUESTION: "Which one do you take for a machine that packs the same box all day?" The optimiser. "For an arm that works beside a person?" First comes a tested safety function that stops or limits the arm without this network (E3). Only then ask for the planner. A quick reaction is good for the work, and it protects nobody: here it fails in 24 of 100 tasks.`,
  );
  bar(s, ['Nothing moves', 'Things float around', 'The goal is blocked'], [['cuRobo (optimiser)', [83, 40, 0], 'g'], ['DRP (network + reaction)', [85, 76, 67], 't']], 5.7, 1.35, 7.03, 4.15, {
    dir: 'col', title: 'Tasks solved, of 100', hi: 100, cf: 15, df: 16, gap: 60,
    alt: 'Bar chart: with nothing moving cuRobo solves 83 and DRP 85 of 100 tasks, with things floating around 40 and 76, with a blocked goal 0 and 67',
  });
  D.card(s, 5.7, 5.55, 7.03, 0.85);
  D.txt(s, 'The better one still fails in 24 of 100 tasks with moving things. A quick reaction **protects no person** (E3).', { x: 5.95, y: 5.55, w: 6.6, h: 0.85, fontSize: 17, valign: 'middle' });
  src(s, `Measured by the authors, more than 4,000 tasks in simulation: ${D.cite('yang2025drp')}.`, 5.7, 6.5, 7.03);

  // native table, sources: Dauner and others 2023, Zheng and others 2025
  s = D.slide(
    'Text left',
    'Driving in the city: the test decides',
    [
      'A planner made of **rules** follows the middle of the lane, tries 15 variants and takes the best one.',
      'In the first two tests it beats a large learned planner. The mixture of both is best.',
      'In the third test, with delivery vehicles, the learned one beats the rules.',
      'More about self-driving cars: C9.',
    ],
    `CARS (4 min)
SOURCE of all numbers: tables 1 and 2 in Zheng and others, Diffusion Planner (2025), measured by the authors in simulation. The other cars react. The score goes from 0 to 100 and contains collisions, progress, comfort and speed limits.
Rules (PDM-Closed): 92.1, 75.2, 81.0. Learned: 82.8, 69.2, 92.1. Learned and then improved by rules: 92.9, 82.0. Table 2 of the paper has no value for the mixture.

THE TESTS: Val14 has 1,118 scenes of 15 seconds from 14 kinds of situations, from real recordings in four cities (nuPlan). Test14-hard is a collection of difficult scenes from the same recordings. The third one comes from 200 hours of driving with a small delivery vehicle in China that uses the bicycle lane. The rule planner was made for the cars of the first test.

THE RULE PLANNER comes from Dauner and others (2023). It won the nuPlan challenge of 2023 together with a small learned part. The 15 variants are 5 speeds times 3 distances to the side. Compare the fan of movements in C5.3.

WHAT TO TAKE FROM IT: the first two columns say "rules before learning", the third one says the opposite. Whoever shows only one kind of test hides half of the result. Ask which test is like your own road.`,
  );
  D.table(
    s,
    [
      ['Points (100 is the best)', 'Typical scenes', 'Difficult scenes', 'Delivery vehicles'],
      ['**Rules**', '92', '75', '81'],
      ['**Learned**', '83', '69', '[[k|92]]'],
      ['**Learned + rules**', '[[k|93]]', '[[k|82]]', 'not reported'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.2, 1.55, 1.6, 1.68], fs: 18, rowH: [0.85, 0.75, 0.75, 0.75] },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.35);
  D.txt(s, 'One test is **one question**. Another test can turn the order round.', { x: 5.95, y: 4.75, w: 6.6, h: 1.35, fontSize: 20, valign: 'middle' });
  src(s, `Measured by the authors in simulation: ${D.cite('zheng2025')}. Rule planner: ${D.cite('dauner2023')}.`, 5.7, 6.3, 7.03);

  s = D.slide(
    'Text top',
    'The network suggests, a checker decides',
    ['Learned planners are quick and sometimes wrong. A collision test is simple and quick, too. So we put them in a row: **only a tested movement** reaches the motors.'],
    `SUGGEST, CHECK, HELP (4 min)
GO THROUGH THE PICTURE with our small network. On maps of the same kind its way passes the check in 84 of 100 cases, on maps with long walls in 17. In the other cases the checker says no: the next step hits something, or the network comes to the same place for the third time. Then A* takes over from the last good place. A* finds a way whenever there is one, and every test map has one. So no task would stay unsolved. This follows from the design. We did not measure the whole chain.

THE CHECKER HAS TO BE SIMPLE, so that people can read it, test it completely and trust it. A distance field, limits for joints and speeds. Nothing learned in this box.

WHAT IT CANNOT DO: it only knows what is on the map. If the camera does not see the glass door, the checker says "free". The same with a person: the map does not say who walks where in the next second.

THE LAST BOX IS OFTEN FORGOTTEN: if no planner finds a way, the robot needs a movement that is always allowed. For a cleaning robot: stop. A car should not stop in the lane of a motorway, and an aeroplane cannot stop in the air. They need another last answer.

THIS IS NOT A SAFETY FUNCTION in the sense of the standards. Neither the checker nor the stop in the last box protects a person: a program calculates both from a map. A robot near people needs a separate, tested safety function that sees them and stops the motors, whatever these boxes say (E3). Say this aloud, because the picture looks so safe.

THE SAME PICTURE is used for language models that write programs: suggest, run the tests, go back to a person.

C6 uses "try, check, then the second way" for whole tasks.`,
  );
  box(s, 'Network', 'suggests quickly', 0.9, 2.95, 2.3, 1.15, X.T, { fs: 20, fs2: 15 });
  box(s, 'Checker', 'free? limits? progress?', 4.35, 2.95, 2.6, 1.15, X.S, { fs: 20, fs2: 15 });
  box(s, 'Motors', '', 9.9, 2.95, 2.3, 1.15, X.A, { fs: 20 });
  box(s, 'Classic planner', 'slower', 4.35, 5.05, 2.6, 1.15, X.DK, { fs: 19, fs2: 15 });
  box(s, 'Last answer', 'for example: stop', 9.9, 5.05, 2.3, 1.15, X.G, { fs: 18, fs2: 15 });
  D.line(s, 3.25, 3.52, 4.3, 3.52, { arrow: true, w: 2.5, color: X.INK });
  D.line(s, 7.0, 3.52, 9.85, 3.52, { arrow: true, w: 2.5, color: X.OK });
  D.txt(s, 'yes', { x: 7.0, y: 3.1, w: 2.8, h: 0.35, fontSize: 17, bold: true, color: X.OK, align: 'center' });
  D.line(s, 5.45, 4.15, 5.45, 5.0, { arrow: true, w: 2.5, color: X.A });
  D.txt(s, 'no', { x: 4.75, y: 4.38, w: 0.6, h: 0.35, fontSize: 17, bold: true, color: X.A, align: 'right' });
  D.line(s, 5.95, 5.0, 5.95, 4.15, { arrow: true, w: 2.5, color: X.INK });
  D.txt(s, 'its way is tested, too', { x: 6.1, y: 4.38, w: 2.9, h: 0.35, fontSize: 15, color: X.G });
  D.line(s, 7.0, 5.62, 9.85, 5.62, { arrow: true, w: 2.5, color: X.G });
  D.txt(s, 'no way found', { x: 7.0, y: 5.2, w: 2.8, h: 0.35, fontSize: 15, color: X.G, align: 'center' });
  D.card(s, 0.9, 4.5, 2.95, 1.7);
  D.txt(s, '**No box here protects a person.** Near people a separate safety function stops the robot (E3).', { x: 1.02, y: 4.5, w: 2.75, h: 1.7, fontSize: 16, valign: 'middle' });
  D.txt(s, '**Our network on maps with long walls:** alone it arrives in 17 of 100 tasks. With checker and A* no task would stay unsolved.', { x: 0.9, y: 6.36, w: 11.8, h: 0.42, fontSize: 16 });

  // ════════════════ exercise
  D.section('Exercise and wrap-up', 'C5');

  // animation: recording of the exercise world, tools/recordings.json
  s = D.slide(
    'Text left',
    'This week in simulation: clean the room',
    [
      'A round robot with a brush of 30 cm, a room of 5 × 4 m, a cupboard and a chest. The floor is a screen: it shows how often the brush was there.',
      '**Guess before you open the world,** because the first run starts by itself. The robot drives by chance for 300 seconds. How much is clean then? Where is most of the rest: in the middle, or near walls and furniture?',
      '**1.** Unzip **C5_2_clean_the_room.zip**. Open **worlds/clean_the_room.wbt** in Webots and press play.',
      '**2.** A **control panel** opens in your browser. Put it beside the Webots window.',
    ],
    `THE EXERCISE (3 min)
The recording shows the result of experiment 4: lanes, always the nearest one first, and at the end once along all walls. 200 seconds, 95.8% clean. The recording is much faster than reality.

ON THE FLOOR: light green = cleaned once, darker and blue = cleaned again and again, grey = still dirty.

Tested with Webots R2027a. It needs only Python and no downloads. Open the world once on your own computer before the lecture. The fast-forward button of Webots saves time.

THE ROBOT is moved by the program: 0.5 m/s, 120 degrees per second. It has no wheels that slip. The floor is counted in squares of 1 cm: a square is clean when the brush was over its centre.

THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is the run "300 s" of experiment 1. So collect the guesses first, and do not tell the result. Whoever remembers the slides about chance knows the first number. The second question is new. The answer for yourself: 3.9 m2 stay dirty, 1.15 m2 of them in the middle and 2.7 m2 near walls and furniture.

THERE ARE NO PEOPLE AND NO ANIMALS in this room. The program knows only walls and furniture. A real cleaning robot in a house or a hospital needs a separate safety function for them, and at stairs a sensor that looks down (E3).

Nothing is collected and nothing is graded.`,
  );
  await H.fig(s, G + 'C5_part2_simulation_lanes.gif', 'Recording from Webots: a cleaning robot covers a room with lanes, then drives along the walls and around the chest', {
    key: 'Grey: dirty. Light green: cleaned once. Darker and blue: **again and again**.',
    src: 'Exercise in Webots R2027a.',
  });

  // pictures: C5_shared_exercise_pictures.py panel2
  s = D.slide(
    'Text left',
    'The control panel',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the values for you.',
      '**This run** shows the way of the robot and the curve of the clean floor. After the run, dirty places are orange.',
      '**Fast** (at the top) does not wait for real time. The longest experiment takes 20 minutes of simulated time.',
      'Every run becomes a line of a table.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press "300 s" and then "Fast" at the top, wait for the result.

THE PICTURES: on the left experiment 1 before the run. On the right a run with values that are in none of the six experiments (by chance, battery for only 60 seconds, LUCK = 11), so that the picture gives no result away.

THE RESULT in the table: percent clean, seconds, metres, the dirty area in the middle of the room (more than 32 cm from walls and furniture), the time when 90% was clean, and the turns.`,
  );
  await D.fit(s, P + 'exercise_panel_first.png', 5.7, 1.35, 3.6, 4.0, 'Control panel in the browser: experiment 1 is open. It asks how much of the floor is clean after 300 seconds, offers three answers, and has two buttons.');
  await D.fit(s, P + 'exercise_panel_run.png', 9.45, 1.35, 3.28, 5.4, 'Control panel after a short run by chance: a map with the way of the robot and the dirty places in orange, and below it the curve of the clean floor for 60 seconds.');

  s = D.slide(
    'Text left wide',
    'Seven settings and one function',
    [
      'The settings stand under **Your own values** in the panel, and at the top of the program **clean.py**.',
      'For experiment 3 you write the function **next_lane()**. It gets the lanes that are left and the place of the robot, and gives back the next lane.',
      'The same values give the **same result**. Compare your numbers with ours.',
    ],
    `THE SETTINGS (2 min)
THE PROGRAM: controllers/clean/clean.py. The seven values at the top have the same names as in the table. If you prefer the program, change them there, save the file, and reset the simulation. The panel never changes the file.

next_lane() is used with PLAN = "yours". As delivered it returns the first lane of the list. The task: return the lane whose nearest end is nearest to the robot, and begin at this end. The function must not change the list. Three lines of Python are enough. A solution is at the end of the README.

IF YOU DO NOT PROGRAM, press "our solution" in experiment 3. This is PLAN = "nearest". The experiments 4 to 6 use it, too, so they work without an own function.

LUCK is the start of the random numbers. They decide the turns by chance and the errors of the position. Experiment 6 needs it.`,
  );
  D.table(
    s,
    [
      ['In clean.py', 'At the start', 'What it is'],
      ['**PLAN**', '"random"', 'By chance. "lanes": as in the list. "yours": your order. "nearest": our order'],
      ['**DIRECTION**', '90', 'Upwards. 0: from left to right'],
      ['**SPACING**', '0.30', 'Metres from lane to lane'],
      ['**EDGES**', 'False', 'True: at the end along all walls'],
      ['**POSITION_ERROR**', '0.0', 'Metres beside the lane'],
      ['**SECONDS**', '300', 'Then the battery is empty'],
      ['**LUCK**', '4', 'Another number: another run'],
    ],
    { x: 6.95, y: 1.35, w: 5.78, colW: [2.05, 1.18, 2.55], fs: 15, rowH: [0.46, 0.95, 0.66, 0.52, 0.66, 0.52, 0.52, 0.52] },
  );

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers 1 to 6 are the numbers in the panel and in the README. In the program the same experiments are the changes in the second column. All values that a line does not name are as delivered. The panel does this for you.

Write the prediction down before you press Run. A wrong prediction is the interesting one.

If students work alone, tell them to stop here. The results are on the next slides.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'In clean.py', 'Write down before you run it'],
      ['**1  By chance**', 'as delivered, then SECONDS = 1200', 'How many percent after 300 s? When is it 90%?'],
      ['**2  In lanes**', 'PLAN = "lanes", DIRECTION = 90, then 0', 'How many seconds? Where does the robot lose time?'],
      ['**3  The nearest lane first**', 'DIRECTION = 0, PLAN = "yours": write next_lane(). Our solution: PLAN = "nearest"', 'How many seconds does this save?'],
      ['**4  Along the walls**', 'as 3, "nearest", EDGES = True', 'What do the last percent cost?'],
      ['**5  Fewer lanes**', 'as 3, "nearest", SPACING = 0.35', 'What stays dirty?'],
      ['**6  A wrong position**', 'as 3, "nearest", POSITION_ERROR = 0.04, SPACING = 0.30, 0.26 (also LUCK = 3), 0.22', 'Which spacing leaves no strip?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.3, 4.6, 4.23], fs: 16, rowH: [0.48, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );

  s = D.slide(
    'Text left',
    'What we measured: chance and lanes',
    [
      '**1:** After 300 s 77% is clean. 90% takes 869 s.',
      '**2:** The robot starts every lane on the same side. So it drives back over the clean floor each time.',
      '**3:** The same lanes, but the nearest one next, from its nearer end. This saves **117 seconds**.',
      '**4:** The brush cannot reach the strip where the robot turns. 52 seconds more give 5.0 points more.',
    ],
    `RESULTS 1 TO 4 (4 min)
All values measured in Webots R2027a with the exercise world. The same values give the same result.

MORE VALUES: lanes with DIRECTION 90, order of the list: 86.7%, 268 s, 103 m. Nearest first with DIRECTION 90: 89.5%, 154 s, 59 m.

EXPERIMENT 1 with 1,200 s: half of the floor is clean after 104 s. The step from 80 to 90% takes 474 s.

CALCULATE: a perfect robot needs 113 s. With the nearest lane first it is 148 s. The rest are 37 turns and the ways between the lanes. The nearest lane is a good choice, not always the best one.

IS THE DRIVE ALONG THE WALLS WORTH IT? In a hospital yes. In a corridor perhaps once a week.

100% IS IMPOSSIBLE: the robot is round and the corners are not. Real cleaning robots often have small brushes at the side.

ONE RUN OR MANY? The run by chance has a fixed start of the random numbers. With 200 other numbers for LUCK 90% took typically 788 seconds, in the quickest run 523, and one run did not get there in 1,200.`,
  );
  D.table(
    s,
    [
      ['Setting', 'Clean', 'Time', 'Driven'],
      ['**1** By chance, 300 s', '77.2%', '300 s', '119 m'],
      ['**1** By chance, 1,200 s', '92.8%', '[[a|1,200 s]]', '475 m'],
      ['**2** Lanes, DIRECTION 0', '88.8%', '265 s', '107 m'],
      ['**3** Nearest lane first', '90.8%', '[[k|148 s]]', '60 m'],
      ['**4** … and along the walls', '[[k|95.8%]]', '200 s', '82 m'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.13, 1.25, 1.35, 1.3], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  src(s, 'Measured in Webots R2027a with the world of the exercise.', 5.7, 5.6, 7);

  s = D.slide(
    'Text left',
    'What we measured: the spacing',
    [
      '**5:** With 35 cm the lanes do not touch any more. The robot saves 13 seconds and leaves dirty strips.',
      '**6:** With an error of 4 cm, lanes 30 cm and 26 cm apart leave strips, too. With LUCK = 3, 26 cm leave nothing.',
      'The rule says 30 − 2 × 4 = 22 cm. With 200 numbers for LUCK 26 cm leave a strip in **182** runs, 22 cm in none.',
      'The sum “clean” hides the strips: look at the floor.',
    ],
    `RESULTS 5 AND 6 (3 min)
All values with the nearest lane first, DIRECTION 0, EDGES False, measured in Webots R2027a.

"DIRTY IN THE MIDDLE" counts the squares that are more than 32 cm from walls and furniture. The strip at the walls is not in it. A square has 1 cm, so the exercise does not see every strip that is narrower than 1 cm.

26 cm: with LUCK = 4 narrow strips of together 510 cm² stay dirty. Press "26 cm, other luck" in the panel (LUCK = 3): 90.8%, 164 s, and nothing stays dirty. We ran the same setting with 200 starts, without Webots, and calculated the exact area: 18 without a strip, 182 with one. With 22 cm no run had a strip. If you count as the panel does, in squares of 1 cm, 33 runs look clean: the panel does not see a strip that is narrower than 1 cm and lies between two rows of centres. So 0 cm² in the panel is not yet a proof.

SO A TEST WITH ONE RUN can lead you to the wrong setting. This is the most important sentence of the exercise for your own projects.

WITH EDGES: error 0.04, spacing 0.26 and the drive along the walls: 96.0%, 213 s, 86 m.

A REAL ERROR grows slowly and can last over several lanes. The exercise is simpler than reality.`,
  );
  D.table(
    s,
    [
      ['Setting', 'Clean', 'Time', 'Dirty in the middle'],
      ['**3** SPACING 0.30, no error', '90.8%', '148 s', '[[k|0 cm²]]'],
      ['**5** SPACING 0.35, no error', '80.6%', '135 s', '[[a|16,027 cm²]]'],
      ['**6** SPACING 0.30, error 0.04', '87.0%', '148 s', '[[a|6,804 cm²]]'],
      ['**6** SPACING 0.26, error 0.04', '91.3%', '160 s', '[[a|510 cm²]]'],
      ['**6** SPACING 0.22, error 0.04', '89.1%', '184 s', '[[k|0 cm²]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.18, 1.1, 1.1, 1.65], fs: 17, rowH: [0.72, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  src(s, 'Measured in Webots R2027a with the world of the exercise.', 5.7, 5.75, 7);

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask five students to complete the sentences.

THE THREAD OF BOTH PARTS: states, moves, prices. A planner answers exactly the question that you ask.

THE HABIT OF THIS PART: one good run proves little. Ask for many cases and for the spread.

NEXT: lecture C6. Until now the robot got one goal. "Make tea" is many goals in the right order. Who decides what comes next?`,
  );
  takeaway(s, [
    ['C5.4', 'Give the search moves that the machine can really make, and test the **whole** movement for collisions.', X.A],
    ['C5.5', 'A search finds a way, optimisation makes it smooth, and every point gets a speed. The shortest way is not always the quickest.', X.T],
    ['C5.6', 'To cover a floor, count the turns, choose a good order, and let the lanes overlap by twice the error of the position.', X.OK],
    ['C5.7', 'Many questions for the same map: prepare the work once. Shortcuts keep the length and save the search.', X.S],
    ['C5.8', 'A network is good where its examples were. Let it suggest, test every movement, keep a second way. None of this protects people (E3).', AM],
  ]);

  H.quiz(
    [
      {
        name: 'cars, smooth ways, floors',
        ask: [
          'A small car has 2.0 m between its axles. The front wheels turn up to 30°. How large is its smallest circle?',
          'A program tests a piece of driving only at both ends. What can go wrong? Name one repair.',
          'A bend has a radius of 0.5 m. The robot allows 0.5 m/s² to the side. How fast may it drive there?',
          'A field is 100 × 40 m, a lane 2 m wide, a turn takes 15 s. How much time does the better direction save?',
          'A mower cuts 50 cm and knows its place to 5 cm. How far apart may the lanes be?',
        ],
      },
      {
        name: 'routes and networks',
        ask: [
          'A way of 100 m has two doors with 10 s each. Another way has 120 m without doors. The robot drives 1 m/s. Which is quicker?',
          'Shortcuts make routes 20,000 times quicker. Why does a robot in a building with 14 places not need them?',
          'A new network needs 6 times fewer squares than Dijkstra. What do you ask?',
          'A learned planner arrives in 98 of 100 tests. What do you build around it before it moves a robot?',
        ],
      },
    ],
    [
      'R = 2.0 / tan 30° = **3.5 m**.',
      'The body can hit something **in between**. Make it fatter by half the distance that its farthest point moves between two tests.',
      '√(0.5 × 0.5) = **0.5 m/s**.',
      '20 lanes with 19 turns instead of 50 lanes with 49 turns: 30 × 15 s = **7.5 minutes**.',
      '50 − 2 × 5 = **40 cm**.',
      '120 s against 100 + 20 = 120 s: **equally quick**.',
      'The search in 14 places takes no time worth saving. The **preparation** pays off for large maps and many questions.',
      'How good is the **best simple rule**? How many maps, how different from the examples, how long are the ways?',
      'A **checker** for every movement, a classic planner, and a last answer such as a stop. For people: a separate **safety function** (E3).',
    ],
    `ANSWERS (4 min)
1. tan 30 degrees = 0.577, 2.0 / 0.577 = 3.46 m, for the middle of the rear axle.
2. The body can sweep over something between the two tests. Other repairs: test more often, or measure the distance and move on only as far as nothing can be touched (C5.G12).
3. The square root of 0.25 is 0.5 m/s.
4. Lanes along the long side: 40 / 2 = 20 lanes, 19 turns. Along the short side: 100 / 2 = 50 lanes, 49 turns. The driven metres are the same: 2,000 m. 30 turns less: 450 s = 7.5 minutes.
5. 40 cm. With this spacing no strip stays, although both neighbours can be wrong by 5 cm. (The rule is about grass. A mower has a blade: people, children and animals need their own protection, E3.)
6. Both need 120 s. Now ask for other prices: the doors can fail, the longer way needs more energy.
7. A search through 14 places takes a few thousandths of a millisecond. And each time a corridor is closed, the preparation would have to be done again.
8. Also: on which computer, how large is the worst case, and who made the test?
9. 2 of 100 wrong movements are far too many for a machine that can hurt somebody or break something. The checker, the classic planner and the planned stop help the robot to do its work. They are programs that use a map, and they protect no person. For this the robot needs a separate, tested safety function (E3).`,
  );

  D.terms(
    [
      ['Nonholonomic', 'A machine that at every moment cannot move to some sides, but in open space still reaches every place and direction. Example: a car.', 'C5.4'],
      ['Dubins curve', 'The shortest curve for a vehicle that only drives forwards and has a smallest circle.', 'C5.4'],
      ['Reeds-Shepp curve', 'The same with the reverse gear.', 'C5.4'],
      ['Motion primitive', 'A short piece of driving that the machine can really do. The search puts such pieces in a row.', 'C5.4'],
      ['Hybrid A*', 'A search with pieces of driving. Each box of the grid keeps one car with its exact place and direction.', 'C5.4'],
      ['Swept area', 'All places that a body touches during a movement, not only at its start and its end.', 'C5.4'],
      ['Optimisation', 'Improving something step by step until it does not get better. The first guess decides where it ends.', 'C5.5'],
      ['Distance field', 'A map that stores for every place how far the nearest thing is, and in which direction it lies.', 'C5.5'],
      ['Local minimum', 'A result that no small change makes better, although a better one may exist farther away.', 'C5.5'],
      ['Trajectory', 'A path with times or speeds: where the robot is at every moment.', 'C5.5'],
      ['Speed profile', 'The speed for every point of a path, inside the limits of the machine.', 'C5.5'],
      ['Coverage planning', 'Planning a way that visits a whole area, for cleaning, painting or measuring.', 'C5.6'],
      ['Decomposition', 'Cutting an area into pieces in which simple lanes are enough.', 'C5.6'],
      ['Travelling salesman', 'The question for the shortest round trip through many places.', 'C5.6'],
      ['2-opt', 'Replace two lines of a round trip by two others and turn the part between them round, as long as this makes the trip shorter.', 'C5.6'],
      ['Headland', 'A strip along the edge of a field where the machine turns.', 'C5.6'],
      ['Route graph', 'Places and connections, drawn once for a building or a city. Rules belong to the connections.', 'C5.7'],
      ['Shortcut', 'A new connection that replaces the shortest way over a less important crossing. It has the same length.', 'C5.7'],
      ['Neural network', 'A formula with many adjustable numbers. It turns an input into an output.', 'C5.8'],
      ['Training', 'Showing examples to a network and changing its numbers so that the error gets smaller.', 'C5.8'],
      ['Policy', 'An answer for every place or situation: what to do next.', 'C5.8'],
      ['Value iteration', 'All places look at their neighbours again and again until no value changes. The result is a policy.', 'C5.8'],
      ['Imitation learning', 'A network learns from the examples of a teacher, a person or a program.', 'C5.8'],
      ['Baseline', 'A simple, well adjusted method for comparison. Without it a result says little.', 'C5.8'],
    ],
    `WORDS
For repetition at home, or for a quick quiz: read an explanation aloud, the class names the word.

The same words, with their Turkish names, are in the glossary of the book.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['dubins1957', 'reeds1990', 'pivtoraiko2005', 'dolgov2008', 'montemerlo2008', 'ratliff2009', 'kalakrishnan2011', 'schulman2013', 'sundaralingam2026', 'choset1998', 'huang2001', 'croes1958', 'held1962', 'mier2023', 'bast2016', 'geisberger2008', 'bellman1957', 'fishman2023', 'yang2025drp', 'dauner2023', 'zheng2025', 'nav2_docs', 'nav2_route', 'opennav_coverage'],
      },
      {
        head: 'Go deeper and notes',
        ids: ['pivtoraiko2009', 'sundaralingam2023', 'tang2009', 'gilbert1988', 'moveit_bullet', 'bobrow1985', 'pham2018', 'berscheid2021', 'galceran2013', 'ross2011'],
      },
      {
        head: 'To read and watch next',
        ids: [['lavalle2006', 'Free online. Chapters 13 to 15'], ['kelly2013', 'Chapter 10'], ['lynch2017', 'Free PDF from the authors. Chapters 9 and 10'], ['stachniss_teaching', 'Free video lectures']],
      },
      { head: 'Exercise and icons', ids: ['webots_github', 'material_icons'] },
      {
        head: 'Made for this course',
        lines: ['Pictures, animations, charts, exercise, small networks and all programs. Car park, library, hospital, campus and fields are invented'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv, or on the page itself.

NUMBERS OF OTHER AUTHORS: the results of cuRoboV2, MotionPolicyNetworks, Deep Reactive Policy, the route planning survey, the Nav2 route server and the driving planners were measured by their authors. We did not repeat these tests.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════ Go deeper
  // the programs on the slides are read from the file in which they are tested
  const PROG = fs.readFileSync(path.join(__dirname, 'C5_part2_code_on_slides.py'), 'utf8');
  const prog = (name) => {
    const m = PROG.match(new RegExp(`# \\[${name}\\n([\\s\\S]*?)# ${name}\\]`));
    if (!m) throw new Error('no program ' + name);
    return m[1].trimEnd();
  };
  D.deepOpener(
    [
      ['C5.G10', 'The shortest curves for a car', 'All patterns, 20,000 goals, and a length that jumps'],
      ['C5.G11', 'Hybrid A* in detail', 'The program, safe guesses, and what the boxes lose'],
      ['C5.G12', 'Testing the whole movement', 'Swept area, moving on by the distance, a finished trajectory'],
      ['C5.G13', 'When is a speed profile the quickest?', 'Separate limits, shared grip, torques, jerk'],
      ['C5.G14', 'The law of cleaning by chance', 'An exponential curve, and why the robot is worse'],
      ['C5.G15', 'The best direction for lanes', 'The width decides. 300 random fields'],
      ['C5.G16', 'Round trips: near, better, best', 'The exchange as a program, compared with the exact answer'],
      ['C5.G17', 'Why shortcuts are exact', 'When a shortcut is needed, and why climbing is enough'],
      ['C5.G18', 'A plan that expects bad luck', 'Bellman’s equation with chances, as a program'],
      ['C5.G19', 'How far to trust a learned planner', 'Uncertainty of a percentage, five trainings, questions for a paper'],
    ],
    `GO DEEPER
Ten items for readers who want the program, the conditions and the literature.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 1 of this lecture has the items C5.G1 to C5.G9. C7 continues with optimal motion.`,
  );

  // ──────────────── G10. picture: C5_part2_pictures_cars.py, part "words"
  s = D.deep(
    'C5.G10',
    'Text left',
    'Six patterns forwards, 48 with the reverse gear',
    [
      'This item shows how the shortest curves for a car are built, and how their lengths behave.',
      '**Dubins:** only forwards. The shortest curve is one of six patterns of left (L), straight (S) and right (R).',
      '**Reeds and Shepp:** up to five pieces, forwards or backwards (−). 48 patterns are enough.',
      'The program calculates every pattern with formulas and keeps the shortest one. No search is needed.',
    ],
    `PATTERNS
Dubins (1957): CSC or CCC, where C is an arc of the smallest circle: LSL, RSR, LSR, RSL, LRL, RLR.

Reeds and Shepp (1990) found a set of 48 patterns that always contains the shortest curve. Later work showed that two of them can be left out (46).

THE 48 IN NINE FAMILIES (a bar | means: change of the direction of driving; the number of patterns in brackets): C|C|C (4), CC|C (4), C|CC (4), CC|CC (4), C|CC|C (4), C|CSC (8), CSC|C (8), C|CSC|C (4), CSC (8). In C|CSC, CSC|C and C|CSC|C the arc beside the straight line after a change is always a quarter of a circle.

AN ERROR THAT WE MADE OURSELVES: an earlier version of our program had only 24 of the 48 patterns. It gave a valid curve every time, so the mistake was not visible. For 40% of random goals the curve was too long, by up to 2.4 m. As a guess for A* such a length can be too high. A comparison with a second, independent calculation found it.

THE TEST that we use now: the length for going from a to b directly must never be longer than over a third place c. 180,000 random triples, no violation.

BOTH THEOREMS hold for an empty field and for a car that can turn its wheels at once. A real car needs time to turn the steering wheel. Curves with a slowly changing bend (clothoids) take this into account.`,
  );
  await H.fig(s, P + 'G10_words.png', 'Four shortest curves: the Dubins patterns L S R (10.0 m) and R L R (26.0 m), and two Reeds-Shepp patterns with pieces backwards (7.5 m and 10.5 m)', {
    key: 'Blue: start, green: goal. Amber: forwards, red: backwards. L−: left, driven backwards.',
    src: `Own calculation. Patterns: ${cites('dubins1957', 'reeds1990')}.`,
  });

  s = D.deep(
    'C5.G10',
    'Text left',
    'What is the reverse gear worth?',
    [
      '20,000 random goals, up to 15 m away in x and y, any direction. No obstacles.',
      'Typically the way that is only forwards is **1.6 times** as long. In one of ten cases it is 2.9 times as long or more.',
      'For goals nearer than 5 m the factor is typically 3.2.',
      'In 13% of the cases both are equal: then the reverse gear does not help.',
    ],
    `20,000 GOALS
The bar contains the middle 80% of all cases. The colour changes at the median.

ALL GOALS: 1.00, 1.61, 2.90 (10%, median, 90%). Goals nearer than 5 m (1,730 of them): 2.2, 3.2, 5.3.

COMPARED WITH THE STRAIGHT LINE: the Reeds-Shepp curve is typically 3.3 m longer. For far goals this hardly matters. For near goals it is nearly everything. This is why the guess that knows the car helps A* most near the goal.

FOR A PLANNER with walls the curve is a guess and a last piece, not the whole way.`,
  );
  spread(s, ['All goals', 'Nearer than 5 m'], [J.curves.random.ratio_dubins_to_rs, J.curves.random.near_ratio], 5.7, 1.35, 7.03, 3.6, {
    title: 'Way only forwards, divided by the way with the reverse gear', lo: 0, hi: 6, unit: 1, cf: 15, gap: 60,
    alt: 'Range chart: for all goals the factor lies between 1.0 and 2.9 with the median 1.6, for goals nearer than 5 metres between 2.2 and 5.3 with the median 3.2',
  });
  D.card(s, 5.7, 5.1, 7.03, 1.2);
  D.txt(s, 'One bar holds 8 of 10 cases. The colour changes at the **median**: half of the cases are below it.', { x: 5.95, y: 5.1, w: 6.6, h: 1.2, fontSize: 17, valign: 'middle' });
  src(s, 'Own calculation, smallest circle 3.9 m.', 5.7, 6.42, 7);

  s = D.deep(
    'C5.G10',
    'Text left',
    'The length can jump',
    [
      'The goal lies beside the car, a little farther to the left each time, with the same direction.',
      '**Only forwards:** even for 5 cm the car needs 24 m. The length jumps from 0 to 24 m.',
      '**With the reverse gear** the length starts at 0. But it grows quickly at first: 5 cm to the side need 1.2 m.',
      'So “near” on the map is not near for a car.',
    ],
    `SMALL SHIFTS
VALUES (shift, only forwards, with the reverse gear): 5 cm: 24.3 m, 1.24 m. 50 cm: 24.7 m, 3.9 m. 1 m: 25.2 m, 5.4 m. 2 m: 26.2 m, 7.5 m. 4 m: 28.2 m, 10.3 m. 10 m: 34.2 m, 16.1 m. 11.4 m: 35.6 m, 17.4 m. 15 m: 27.9 m, 20.7 m.

WHY THE LINE FOR DUBINS HAS A PEAK: up to 11.4 m (2.96 times the radius) LSL is the shortest pattern, and the way grows to 35.6 m. From there to 15.4 m (4 times the radius) a pattern of three arcs, L R L, is shorter. Farther away it does not exist any more, and L S R takes over, again from 24.2 m.

AT 0 the length is 0. For a shift that is as small as you like it is 24.2 m, a full circle: 2 pi x 3.856 m.

THE SQUARE ROOT: for small shifts the way with the reverse gear grows like the square root of the shift. Four times the shift needs only twice the way. This is typical for machines that cannot go sideways (B1.G2).

FOR A NETWORK that has to learn such a length, jumps are difficult: it tends to draw a smooth line through them.

FOR A CONTROLLER it means: do not wait until the car stands 5 cm beside the space. Correct early, while it is still moving.`,
  );
  lines(s, J.curves.shift.map((q) => q[0]), [['Only forwards', J.curves.shift.map((q) => +q[1].toFixed(2)), 't'], ['With the reverse gear', J.curves.shift.map((q) => +q[2].toFixed(2)), 's']], 5.7, 1.35, 7.03, 4.9, {
    title: 'Shortest way (m) for a goal beside the car', xt: 'Goal so many metres to the left', xu: 3, xf: '0', x0: 0, x1: 18, lo: 0, hi: 40, unit: 10, alt: 'Line chart: only forwards the way is 0 for a goal at 0 metres, jumps to 24 metres for the smallest shift, rises to 36 metres at 11.4 metres to the side, falls back to 24 metres at 15.4 metres and rises again; with the reverse gear it starts at 0 and grows without a jump to 24 metres at 18 metres to the side',
  });
  src(s, 'Own calculation, smallest circle 3.9 m.', 5.7, 6.4, 7);

  // ──────────────── G11
  s = D.deep(
    'C5.G11',
    'Text left',
    'Hybrid A* as a program',
    [
      'This item gives you the search, its guesses, and a measurement of what its boxes lose.',
      'Only two lines differ from the search in C5.G1: **box_of** makes a box from an exact car, and **drive** makes the new car.',
      'A box is closed when its first car is taken out of the queue. A cheaper car can come later: its guess was larger. It is thrown away.',
      'In our car park this program needs no last curve: 29 pieces, 20.3 m.',
    ],
    `THE PROGRAM
It was run on the car park of the main slide with the straight line as the guess. It ends when the car is within 30 cm and 7.5 degrees of the goal.

FUNCTIONS THAT YOU WRITE YOURSELF
box_of(car): whole numbers for x / 0.4, y / 0.4 and the direction / 5 degrees.
drive(car, piece): the exact place after an arc of 70 cm. Use the formulas for the circle from B1.
hits(car, piece): the collision test for the whole piece, with a body that is fatter by half the distance between two tests (C5.G12).
cost(piece): length, with a factor for driving backwards. If a change of the direction has a price, the piece before must be part of the entry in the queue.
near(car, goal): how exactly the goal has to be reached.

WHICH CAR KEEPS THE BOX? The queue is sorted by price plus guess. Two cars in one box have slightly different guesses. Example: price 5.1 with guess 0.0 comes out before price 5.0 with guess 0.3. So the box does not always keep the cheapest car. The price also depends on the piece before (change of direction, steering), and the box does not know this either. The complete planner keeps a table with the best price for each box and replaces a waiting car when a cheaper one comes. AN ERROR THAT WE MADE OURSELVES: the old entry stayed in the queue, came out first and closed the box with the wrong priority. So the price has to stand in the entry: if it is higher than the price in the table, throw the entry away.

A PIECE MUST LEAVE ITS BOX. The diagonal of a square of 40 cm is 57 cm, and our pieces have 70 cm. If a piece ends in its own box, the search has closed this box and throws the new car away.

THE NUMBER OF BOXES grows quickly with their fineness: half the size and half the angle give eight times as many.`,
  );
  D.code(s, prog('hybrid'), 5.7, 1.35, 7.03, 4.95, 14);
  src(s, `Own program after ${D.cite('dolgov2008')}. Tested with C5_part2_code_on_slides.py.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'C5.G11',
    'Text left',
    'Two safe guesses, measured',
    [
      'Both guesses are the exact answer to an easier problem. So neither is higher than the true rest, and the larger one is not either.',
      'The **map** guess comes from one Dijkstra on squares of 40 cm. Two details keep it safe: grid ways are up to 8% too long, and the goal can lie anywhere in its square.',
      'The savings depend on the place. The table shows the middle 80% of all cases.',
    ],
    `THE DETAILS
MAP GUESS: ways on a grid with eight neighbours are up to 1 / cos(22.5 degrees) = 1.0824 times as long as a free line. So we multiply by 0.9238 (rounded down) and take away one diagonal of a square, 57 cm. The body of the car is replaced by the middle of its rear axle. This point is always at least 90 cm away from everything. We let the walls grow by 90 cm minus half a diagonal of a square, 62 cm: then a square is closed only if no point in it is allowed for the car. This is an argument and not a complete proof. So we also tested it: on 460 ways, at 312,963 places, the guess was never longer than the rest of the way.

CAR GUESS: the plain length of the shortest Reeds-Shepp curve. The higher price for driving backwards, the price of a change and the price of steering are left out. So it is never above the price of the search. Dolgov and others store the values in a table for goals near the car, because it is the same for every map.

DO NOT PUT THE PRICES INTO THE GUESS. The 48 patterns are proven for the shortest length, not for the lowest price. With backwards 1.5 and change 2 the best of the 48 patterns can cost more than another curve. An example: 18.3 against 14.8 for a curve that is only forwards.

FACTOR = boxes with the straight line divided by boxes with both guesses. Best single cases: 4.2 in car parks, 13 in yards.

IN 31 OR 32 of the 200 yards the search found no way. The number depends on the guess, because each box keeps only one car. The table has the 292 car parks and 167 yards that were solved with all four guesses.`,
  );
  formula(s, 'C5_part2_eq_guess', null, 5.7, 1.35, 7.03, 0.95, { fs: 22 });
  D.table(
    s,
    [
      ['Boxes looked at: 10%, median, 90%', '292 car parks', '167 yards'],
      ['Straight line', '831 … **2,231** … 7,368', '39k … **181k** … 333k'],
      ['Knows the map', '1,007 … **2,318** … 7,847', '29k … **118k** … 271k'],
      ['Knows the car', '425 … **1,266** … 5,817', '18k … **129k** … 297k'],
      ['Larger of both', '425 … **1,264** … 5,816', '11k … **82k** … 215k'],
      ['Factor (line / both)', '1.2 … **1.7** … 2.3', '1.4 … **2.0** … 4.7'],
    ],
    { x: 5.7, y: 2.5, w: 7.03, colW: [2.13, 2.45, 2.45], fs: 15, rowH: [0.72, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  src(s, 'Own simulation. k = 1,000.', 5.7, 6.25, 7);

  s = D.deep(
    'C5.G11',
    'Text left',
    'What do the boxes lose?',
    [
      'Each box keeps one car. So the search can throw away the car that would have found the best way.',
      'We solved 300 car parks again with boxes of half the size and shorter pieces. The cost of the normal boxes was typically only 1% higher, in one of ten cases 9% or more, at worst 58%.',
      'In 4 car parks **only** the fine boxes found a way.',
      'This costs more than 7 times as many boxes.',
    ],
    `NORMAL AND FINE BOXES
Normal: 40 cm, 5 degrees, pieces of 70 cm. Fine: 20 cm, 2.5 degrees, pieces of 40 cm. Everything else is the same. So the table compares two settings of the planner, not the boxes alone.

THE MEDIANS belong to the 292 car parks that both settings solved: 1,264 and 9,504 boxes.

RESULTS: normal boxes solved 292 of 300, fine boxes 296. No car park was solved only by the normal boxes. In the remaining 4 we do not know whether a way exists.

SO HYBRID A* IS NOT COMPLETE: "no way" means "no way with these boxes and these pieces". And it is not optimal. The paper of 2008 says the same.

WHAT CAN YOU DO? Use normal boxes first. If there is no way, try again with finer ones.

A LATTICE (C5.G5) throws no car away, because its pieces end exactly on the points of the grid. But it also knows only these places and pieces. So its best way is the best one of the lattice.`,
  );
  D.table(
    s,
    [
      ['300 car parks', '40 cm, 5°, pieces 70 cm', '20 cm, 2.5°, pieces 40 cm'],
      ['Solved', '292', '[[k|296]]'],
      ['Boxes looked at (median)', '[[k|1,264]]', '9,504'],
      ['Cost against fine boxes', '+1% (median)', 'reference'],
      ['… one of ten cases', '+9% or more', ''],
      ['… worst case', '[[a|+58%]]', ''],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.63, 2.2, 2.2], fs: 17, rowH: [0.72, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 5.3, 7.03, 0.95);
  D.txt(s, '“No way found” can be an answer about the **boxes**, not about the car park.', { x: 5.95, y: 5.3, w: 6.6, h: 0.95, fontSize: 17, valign: 'middle' });
  src(s, 'Own simulation.', 5.7, 6.4, 7);

  s = D.deep(
    'C5.G11',
    'Text left',
    'The last curve, and the second step',
    [
      'The pieces almost never end exactly at the goal. So the search also tries a **Reeds-Shepp curve** from there to the goal.',
      'It stops when no car in the queue can still be cheaper than the finished way.',
      'The steering still changes suddenly. A **second step** smooths the way (C5.5), with one more wish: no bend tighter than the smallest circle.',
    ],
    `DETAILS OF OUR PROGRAM
THE LAST CURVE is tried from every car that is nearer than 10 m to the goal, and from every tenth car otherwise. The program takes the cheapest one of the 48 patterns and tests it. It uses all prices of the search: metres backwards, changes and steering, also the change and the steering at the place where the curve begins. This has to happen before the choice: another pattern can be the cheapest one. If it hits something, the search goes on.

WHEN TO STOP: the first finished way is not always the cheapest one. The search goes on until the smallest entry of the queue is not cheaper than the best finished way.

THE SECOND STEP in the paper of 2008: optimisation with four wishes: smooth, far from obstacles, a limit for the bend, and a field that keeps the car in the middle between obstacles. Then a new collision test. If a place fails, this point is fixed, and the smoothing runs again.

OUR DECK does not smooth the car's way. It smooths the way of the small robot in the library, which may turn as tightly as it likes. For a car the limit of the bend is essential.`,
  );
  D.table(
    s,
    [
      ['Setting of our planner', 'Value', 'Meaning'],
      ['Box', '0.4 m, 5°', 'one car per box'],
      ['Piece', '0.7 m', 'longer than a box'],
      ['Steering', '5 angles', 'full, half, straight'],
      ['Price backwards', '1.5 per metre', '1 m back = 1.5 m forwards'],
      ['Price of a change', '2', 'like 2 metres'],
      ['Price of steering', '0.15', 'from straight to full'],
      ['Tests', 'every 0.1 m', 'body 8 cm fatter'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.33, 1.75, 2.95], fs: 16, rowH: [0.46, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53] },
  );
  src(s, `Second step: ${D.cite('dolgov2008')}.`, 5.7, 5.8, 7);

  // ──────────────── G12. picture: C5_part2_pictures_cars.py, part "swept"
  s = D.deep(
    'C5.G12',
    'Text left',
    'The area that the body sweeps',
    [
      'This item shows three ways to test a whole movement, and how to test a finished trajectory.',
      'All places that the car touches during a piece are its **swept area**: 18.3 m² for the piece on the main slide. The two end positions cover only 15.1 m².',
      'A quick idea is the convex hull of both ends: 20.1 m². It is larger, and still it **misses 1.2 m²** at the outside of the bend.',
    ],
    `SWEPT AREA
The piece: 2.8 m on the smallest circle. The body of the car: 4.5 x 1.85 m = 8.3 m2.

THE CONVEX HULL is what you get when you put a rubber band around both positions. For a movement without turning it contains the swept area exactly. With turning it does not: the front corner on the outside runs on an arc, and the arc bulges over the straight side of the hull.

REPAIR: make the hull fatter by the height of this arc. For a corner that runs on an arc with the length s and the radius r the height is about s squared / (8 r).

IN SPACE the same thing is called the swept volume. Programs for robot arms use hulls of this kind. In Bullet the test of the whole movement ("continuous") uses the hull of two positions of each part.

SWEPT AREAS CAN BE PREPARED: a lattice planner has only a few dozen pieces. For each one the list of touched cells is calculated once.`,
  );
  await H.fig(s, P + 'G12_swept.png', 'Swept area of a car on a bend: the two end positions, the area in between, and the convex hull that leaves out a strip at the outer front corner', {
    key: 'Ends 15.1 m², swept 18.3 m², hull 20.1 m². The hull is larger, and it still does not contain everything.',
    src: `Own calculation. Hulls in a planning program: ${D.cite('moveit_bullet')}.`,
  });

  // picture: C5_part2_pictures_cars.py, part "steps"
  s = D.deep(
    'C5.G12',
    'Text left',
    'Move on by the distance',
    [
      '**Conservative advancement:** measure the distance d to the nearest thing. No point of the body moves more than μ metres for one metre of way. So the next d / μ metres are free.',
      'Go there, measure again, and so on. The steps become short only near a thing.',
      'For our car on its smallest circle μ = 1.55.',
      'In our test this needed 3.3 measurements per piece on average.',
    ],
    `THE METHOD
THE POST OF THE MAIN SLIDE: after 9 measurements and 0.544 m less than 1 mm is left. The program calls this a contact. The real contact is at 0.545 m. The distances: 45, 22, 10, 4.3, 1.9, 0.8, 0.33, 0.14, 0.06 cm.

28,736 PIECES of 0.7 m: typically 2 measurements, one of ten needs 6 or more, at most 580. The many steps come from pieces that pass a post at less than a millimetre.

WHY IS IT SAFE? Nothing can touch before the end of a step. At the end itself a contact is possible, so there the distance is measured again. If the distance is larger than the rest of the way can use up, the whole rest is free, and no further measurement is needed.

THE 1 mm IS A TOLERANCE AND NO MARGIN: the program calls it a contact if it measures less than 1 mm. So some free pieces are refused. But "free" does not promise a gap of 1 mm. Example: 1.0005 m are free and the rest of the way uses up 1 m. The program says "free", and at the end only 0.5 mm are left. Whoever needs a gap makes the body fatter by this gap first.

THE FASTEST POINT: for a car with the bend k the farthest corner has the speed sqrt((1 + k w / 2)^2 + (k f)^2) per metre of the rear axle, with the width w and the length f from the rear axle to the front.

FOR AN ARM: mu is the sum over all joints of "how far is the farthest point from this joint" times "how much does this joint turn".

THE DISTANCE between two bodies comes from the GJK algorithm (Gilbert, Johnson and Keerthi, 1988). C2A (2009) uses the idea for bodies made of many triangles.`,
  );
  await H.fig(s, P + 'G12_steps.png', 'Diagram: the distance to the post along the way falls from 45 cm to zero at 0.54 m; the steps of the method are large at the beginning and become shorter near the contact', {
    src: `Own calculation. Methods: ${cites('tang2009', 'gilbert1988')}.`,
  });
  D.card(s, 5.7, 5.0, 2.2, 1.35);
  D.eq(s, 'C5_part2_eq_ca', 5.8, 5.0, { fs: 26, w: 2.0, h: 1.35 });
  D.card(s, 8.0, 5.0, 4.73, 1.35);
  D.txt(s, ['Δs: the next step', 'd: distance to the nearest thing', 'μ: way of the fastest point per metre'], { x: 8.2, y: 5.0, w: 4.4, h: 1.35, fontSize: 16, valign: 'middle', paraSpaceAfter: 2 });

  s = D.deep(
    'C5.G12',
    'Text left',
    'How often do single tests miss?',
    [
      '28,736 random pieces of 70 cm past thin posts. 2,670 of them touch a post.',
      'A single test at the end misses 7.9% of the collisions. Seven tests still miss 0.9%.',
      'A body that is fatter by half the largest way between two tests misses **none**. But it also refuses free pieces.',
      'So: few tests and a fat body, or many tests and a thin margin.',
    ],
    `THE MARGIN
THE RULE: let D be the largest way of any point of the body between two tests. A thing that is touched in between is then at most D / 2 away at one of the two tests. So a margin of D / 2 is enough. For a piece of 0.7 m with one test: 0.7 x 1.55 / 2 = 54 cm. With seven tests: 8 cm.

THE START COUNTS, TOO. Our first version tested the fatter body only at the new places and not at the start. Then 1 of 200 collisions was missed. The rule needs both ends of every interval.

"REFUSED FREE PIECES" are pieces that do not touch the post but come closer than the margin. In a narrow car park this decides whether a way is found at all.

BY THE DISTANCE: 20 of the 26,066 free pieces were refused, because they pass a post at less than 1 mm. No collision was missed. As the truth we used a test every 5 mm, and every 0.05 mm where the two methods disagreed.

THE POSTS are 10 cm thick. The thinner a thing is, the more often single tests miss it.`,
  );
  D.table(
    s,
    [
      ['Tests per piece', 'Missed, normal body', 'Missed, fatter body', 'Free pieces refused'],
      ['**1** (at the end)', '[[a|7.9%]]', '[[k|0]]', '[[a|35%]]'],
      ['**2**', '3.7%', '[[k|0]]', '17%'],
      ['**4**', '2.0%', '[[k|0]]', '8%'],
      ['**7** (every 10 cm)', '0.9%', '[[k|0]]', '5%'],
      ['By the distance', '[[k|0]]', '', '[[k|0.1%]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.93, 1.7, 1.7, 1.7], fs: 17, rowH: [0.78, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  src(s, 'Own simulation. Fatter body: the start is tested, too. By the distance: 1 mm counts as a contact.', 5.7, 5.65, 7.03);

  s = D.deep(
    'C5.G12',
    'Text left',
    'Test the finished trajectory',
    [
      'Optimisation asks: in which direction does the distance grow? For an arm this follows from the Jacobian matrix (A2).',
      'This helps to **improve**. It does not prove that the result is free.',
      'So test the finished trajectory, and again after every change.',
      'Even then it **protects no person**. This needs the measures of E3.',
    ],
    `THE GRADIENT
d is the distance between a point p of the arm and the nearest thing, n the unit vector from the thing to this point. If the joints move by dq, the point moves by J_p dq, and the distance changes by n^T J_p dq. The nearest point can jump from one place to another. There the gradient jumps, too.

A signed distance field gives n directly: it is the direction of the arrow in the field.

THE LIST ON THE RIGHT is what we would test before a trajectory goes to a real robot.

WHY WITH TIMES? Two arms, or an arm and a conveyor belt, can share a place at different times.

WHY AGAIN AFTER EVERY CHANGE? Smoothing, rounding of corners, a new speed at a bend with a blend, or the interpolation of the controller change the way between the points. C5.1 had the same rule for the pulled string.

A TESTED TRAJECTORY IS NOT A SAFETY FUNCTION. The test compares the plan with a model of the cell, and a person is not in the model. If a person can be in the area, the robot needs one of the protective measures of E3.`,
  );
  formula(s, 'C5_part2_eq_grad', ['d: distance, q: joint angles', 'n: direction away from the thing', 'J: how point p moves with the joints'], 5.7, 1.35, 7.03, 1.35, { fs: 22, split: 2.7, size: 16 });
  D.table(
    s,
    [
      ['Test', 'Against what?'],
      ['**Body**', 'exact shapes, with tool and load'],
      ['**Between the points**', 'swept area, or a margin of half the step'],
      ['**Limits**', 'speeds, accelerations, torques, jerk'],
      ['**Start**', 'does the robot stand there?'],
      ['**Time**', 'things that move, and other robots'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [2.4, 4.63], fs: 16, rowH: [0.45, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  src(s, `Gradient of the distance in planning: ${cites('ratliff2009', 'schulman2013')}.`, 5.7, 6.35, 7.03);

  // ──────────────── G13
  s = D.deep(
    'C5.G13',
    'Text left',
    'Two passes, and why they are enough',
    [
      'For which limits is the profile of C5.5 the quickest?',
      '**The model:** a fixed path, speed 0 at both ends, a highest speed at every place, constant limits for speeding up and braking.',
      'No allowed profile can be above one of the two passes. The result is the highest allowed speed at **every** point of the list. So nothing is quicker.',
    ],
    `THE ARGUMENT
Use the square of the speed, z = v^2. On a path the acceleration is a = dv/dt = v dv/ds = (dz/ds) / 2. So a limit for a is a limit for the slope of z.

FORWARDS: z may rise by at most 2 a ds per step, and it may never be above the limit of the bend. The first pass calculates the largest z that is possible under these two rules. By induction, no allowed profile can be above it.
BACKWARDS: the same from the end with the brakes.
THE SMALLER ONE OF BOTH is itself allowed, because the slopes stay inside the limits. As no allowed profile is above it at any point, no profile is quicker. The time for one step is 2 ds / (v_i + v_i+1), the distance divided by the mean speed. If both speeds are as large as possible, the time is as short as possible.

BETWEEN THE POINTS the limit of the bend is not tested. We measured it on the smooth curve: with points every centimetre the acceleration to the side reaches 0.502 instead of 0.5 m/s2, 0.4% too much, 13.0 m from the start. So calculate with a limit that is a little lower than the real one, and test the finished profile on finer points.

WHAT THE ARGUMENT NEEDS: the limits of a do not depend on v, and the largest speed at a place does not depend on a. If one of them fails, the two passes must be changed (next slides).

ALSO FIXED: the path. A different path can be quicker, as the comparison of string and smooth way shows.

The program for these two passes is in B1.G9.`,
  );
  formula(s, 'C5_part2_eq_pass', ['v: speed at point i and i + 1', 'a: largest acceleration', 'Δs: distance of the points'], 5.7, 1.35, 7.03, 1.25, { fs: 23, split: 4.0, size: 16 });
  D.table(
    s,
    [
      ['Limit', 'Are two passes enough?'],
      ['Top speed, bends, constant gas and brake', '[[k|yes]]'],
      ['Gas and brake depend on the speed', 'nearly, with small steps'],
      ['Bend and brake share the grip', 'nearly, with small steps'],
      ['Torques of an arm', 'special passes'],
      ['Jerk', '[[a|no]]'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [3.73, 3.3], fs: 16, rowH: [0.46, 0.56, 0.62, 0.62, 0.56, 0.56] },
  );
  src(s, 'Own summary, reasons in the notes.', 5.7, 6.3, 7);

  s = D.deep(
    'C5.G13',
    'Text left',
    'When bend and brake share the grip',
    [
      'A tyre can push to the side or along the way, but not both with full force. The limit is an ellipse.',
      'In our example separate limits ask for up to **1.41 times** the shared grip. On 14% of the way they ask for over 2% too much. Then the wheels can slip.',
      'The function **reach** gives only the part that the bend has left.',
      'The way takes 27.5 s instead of 27.2 s.',
    ],
    `THE ELLIPSE
v^2 / R is the acceleration to the side, v with a dot the one along the way. B1.G9 calls this the friction circle.

THE PROGRAM: "bend" is the list of 1 / R for all points, without a sign, "along" the largest acceleration for gas and brake. In reach(), "used" is the part of the grip that the bend takes at the point a. What is left goes into the step to the point b. 

A NUMERICAL APPROXIMATION: the program takes the rest of the grip at the beginning of the step for the whole step. At the points, 1 cm apart, it asks for at most 0.03% more than the grip. Between the points it is up to 0.34% more. So the limit in the program has to be a little lower than the real one.

IS IT THE QUICKEST? The proof of the last slide does not hold word for word, because the limit now depends on the speed. We tested it with finer steps: 4 cm: 27.53 s, 1 cm: 27.51 s, 1 mm: 27.50 s. So the result comes closer and closer to one value.

FOR A REAL ROBOT the grip changes with the floor, the load and the wear of the wheels. Measure it, and keep a reserve.`,
  );
  D.code(s, prog('speeds'), 5.7, 1.35, 7.03, 3.75, 14);
  formula(s, 'C5_part2_eq_grip', null, 5.7, 5.2, 7.03, 1.15, { fs: 20 });
  src(s, 'Own program, tested with C5_part2_code_on_slides.py.', 5.7, 6.45, 7);

  s = D.deep(
    'C5.G13',
    'Text left',
    'An arm: torques decide',
    [
      'On a fixed path only one number is left: the place s. The torque of every joint i depends on the place, on the speed and on the acceleration along the path.',
      'So the largest acceleration changes with place **and** speed.',
      'The quickest movement always uses one motor fully, or drives at a speed limit (Bobrow and others, 1985).',
      '**TOPP-RA** (2018) solves it on many points of the path, with a backward and a forward pass.',
    ],
    `TORQUES
THE FORMULA: the equation of motion of the arm is tau = M(q) q'' + C(q, q') q' + g(q), with derivatives after the time (A2, B2). On the path the angles are q(s). The chain rule gives the speeds dq/ds times s-dot, and the accelerations dq/ds times s-dot-dot plus d2q/ds2 times s-dot squared. Put this in and sort:
m(s) = M(q) dq/ds
c(s) = M(q) d2q/ds2 + C(q, dq/ds) dq/ds
g(s) = g(q)
The index i takes the row of joint i. m and c are factors and not torques: only m times s-dot-dot and c times s-dot squared are torques. With s in metres m has the unit N m per m/s2. m is not simply a mass, and c does not depend on the speed.

For a fixed place and a fixed speed, each joint gives a lower and an upper limit for the acceleration along the path. If m of a joint is negative, the two limits change places. If m is zero and c is not, this joint limits only the speed at this place. If both are zero, only one question is left: can the motor hold the weight, |g| at most tau_max?

THE BORDER: at a certain speed the lower limit meets the upper one. Above it no acceleration is allowed at all. Bobrow, Dubowsky and Gibson look for the places where the movement switches between "as strong as possible forwards" and "as strong as possible backwards".

TOPP-RA (Pham and Pham): the backward pass calculates for every place the set of speeds from which the end can still be reached. The forward pass then always takes the largest acceleration that stays in these sets. It is quick and does not need the difficult search for the switching points.

MOVEIT has such a step after the planning ("time parameterisation").

A WARNING: a movement at the limit of the torques has no reserve for errors. The controller cannot correct any more. In practice one plans with a part of the torques.`,
  );
  formula(s, 'C5_part2_eq_topp', null, 5.7, 1.35, 7.03, 1.0, { fs: 19 });
  rows(
    s,
    [
      ['τ', 'torque of motor i, and its limit', X.A],
      ['m', 'times the acceleration along the path: a torque', X.S],
      ['c', 'times the square of the speed: a torque', X.T],
      ['g', 'torque against the weight of arm and load', X.INK],
    ],
    5.7, 2.5, 7.03, 0.68, 0.1, 0.9, { f1: 22, f2: 17 },
  );
  D.card(s, 5.7, 5.65, 7.03, 0.75);
  D.txt(s, 'The result belongs to **this arm with this load**.', { x: 5.95, y: 5.65, w: 6.6, h: 0.75, fontSize: 17, valign: 'middle' });
  src(s, cites('bobrow1985', 'pham2018') + '.', 5.7, 6.5, 7);

  s = D.deep(
    'C5.G13',
    'Text left',
    'The price of every further limit',
    [
      'The same smooth way of 24.9 m with five sets of limits.',
      '**Jerk** is the change of the acceleration per second. A low limit is gentle to gears and coffee.',
      'With a limit for the jerk two passes are not enough: the acceleration itself needs time to change.',
      'The quickest one is quick only on paper if the robot cannot follow it.',
    ],
    `FIVE SETS OF LIMITS
Separate limits: 27.20 s. Shared grip: 27.51 s. A motor whose force falls with the speed, gas = 0.6 x (1 - v / 1.25): 27.98 s. Jerk at most 4 m/s3: 27.5 s, 1 m/s3: 28.25 s, 0.5 m/s3: 29.3 s.

THE JERK VALUES are estimates from above: a numerical optimisation with time steps of 0.05 s and separate limits. The movement stops exactly at the end, and its speed was tested at 20 places of every time step. A slightly quicker one may exist. Only the jerk along the path is limited. In a bend the direction of the acceleration changes, too, and this part is not in the numbers.

WHY TWO PASSES FAIL: with a limit for the jerk the state of the point is (place, speed, acceleration). "As late as possible, then brake" does not work, because the brake force has to grow slowly. So the braking must begin earlier, and how much earlier depends on what comes next.

RUCKIG (Berscheid and Kröger, 2021) calculates the quickest movement from one state to another with limits for speed, acceleration and jerk in less than a millisecond. It does not follow a given path between the two states.

MORE IN C7: optimal motion treats path, speed and limits together.`,
  );
  bar(s, ['Separate limits', 'Bend and brake share the grip', 'Motor weaker at high speed', 'Jerk at most 1 m/s³', 'Jerk at most 0.5 m/s³'], [['Seconds', [27.2, 27.5, 28.0, 28.3, 29.3], 'a']], 5.7, 1.35, 7.03, 4.6, {
    title: 'Seconds for the same way', hi: 34, fmt: '0.0', gap: 40, cf: 14,
    alt: 'Bar chart: separate limits 27.2 seconds, shared grip 27.5, weaker motor 28.0, jerk at most 1: 28.3, jerk at most 0.5: 29.3 seconds',
  });
  src(s, `Own calculation, jerk values estimated. Movements with limited jerk: ${D.cite('berscheid2021')}.`, 5.7, 6.1, 7);

  // ──────────────── G14
  s = D.deep(
    'C5.G14',
    'Text left',
    'The law of cleaning by chance',
    [
      'This item explains the flat curve of C5.6 with one formula.',
      'Suppose every small piece of the way falls on a random place. Then every piece cleans the same **share** of what is still dirty.',
      'x says how many times the brush could have covered the floor. After x = 1 there is still 37% dirt, after x = 3 there is 5%.',
      'So no x is large enough for 100%.',
    ],
    `THE LAW
In a short time dt the brush covers the area w v dt. If the place is random, the part "dirty share" of this area is really dirty. So the dirt shrinks by d(dirty) = - dirty x (w v / A) dt. The solution is the exponential function.

NUMBERS OF THE EXERCISE: w = 0.30 m, v = 0.5 m/s, A = 17 m2. One floor needs 113 s. With 300 s: x = 300 / 113 = 2.6. But the robot also has to turn, and it drives only 119 m: x = 0.30 x 119 / 17 = 2.1.

HALF OF THE FLOOR is clean after x = 0.69. From 90 to 95% takes as long as from 0 to 50%.

THE SAME LAW: random hits on a target, the chance that a random tree has not yet found the door (C5.G6), radioactive decay.

HOW MANY VISITS? With the same assumption the number of visits of a place follows the Poisson distribution with the mean x.`,
  );
  formula(s, 'C5_part2_eq_law', null, 5.7, 1.35, 7.03, 1.3, { fs: 25 });
  D.table(
    s,
    [
      ['x: brushed area / floor', 'Clean by the law', 'Lanes without overlap'],
      ['0.5', '39%', '50%'],
      ['1', '63%', '100%'],
      ['2', '86%', ''],
      ['3', '95%', ''],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [2.63, 2.2, 2.2], fs: 17, rowH: [0.52, 0.56, 0.56, 0.56, 0.56] },
  );
  D.txt(s, 'w: width of the brush, v: speed, t: time, A: area of the floor', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 15, color: X.G });

  s = D.deep(
    'C5.G14',
    'Text left',
    'The robot is worse than the law',
    [
      'After 300 seconds the law says 88%. The 200 runs reach typically 77%.',
      'The places are not random. The robot starts each line at a wall, so it often repeats a line, and it leaves corners slowly.',
      'After 900 seconds the law says nearly 100%. The robot has reached 91%.',
      'Some of the rest is out of reach for this robot: walls and corners. Some was only not visited yet.',
    ],
    `COMPARISON
THE LAW is calculated with the metres that each run really drove. So the time for turning is taken into account.

AT 1,200 SECONDS: between 91.3 and 92.8% in the middle 80% of the runs, at best 93.6%. The curve still rises a little. The lanes with the drive along the walls reach 95.8%: also not 100%.

WHAT WOULD MAKE CHANCE BETTER? A drive along the walls now and then, a spiral on open floor, or turning by a small random angle. Many cheap cleaning robots mixed such patterns.

TEST A MODEL BEFORE YOU TRUST IT: the law is a good picture for the shape of the curve. For the time until 90% it is wrong by a factor of more than two: it says 327 seconds, the robot needs 788.`,
  );
  {
    const q = J.chance.curve.filter((c) => c[0] <= 900);
    lines(s, [0, ...q.map((c) => c[0])], [['The law', [0, ...q.map((c) => +c[4].toFixed(1))], 'g'], ['Typical run of 200', [0, ...q.map((c) => c[2])], 't']], 5.7, 1.35, 7.03, 4.8, {
      title: 'Clean floor in percent', xt: 'Seconds', xu: 100, xf: '0', x0: 0, x1: 900, lo: 0, hi: 100, unit: 20, alt: 'Line chart: the law reaches 88 percent after 300 seconds and nearly 100 percent after 900, the typical run reaches 77 and 91 percent',
    });
  }
  src(s, 'Own simulation with the program of the exercise.', 5.7, 6.3, 7);

  // ──────────────── G15. picture: C5_part2_pictures_cover.py, part "width"
  s = D.deep(
    'C5.G15',
    'Text left',
    'The width across the lanes decides',
    [
      'This item shows how to find a good direction without trying all of them.',
      'The driving takes nearly the same time in every direction. The turns do not: their number is the width **B** across the lanes divided by the width w of one lane.',
      'So look for the direction in which the field is narrowest. For a field without inner corners it always runs **along one of the edges**.',
      'A field with six edges needs six tests.',
    ],
    `THE WIDTH
WHY ALONG AN EDGE? Hold the field between two parallel rulers and turn them. While both rulers touch only corners, the width changes like the cosine of an angle. Such a curve has its smallest values at the ends of the piece, never in the middle. The ends are the moments when a ruler lies on an edge.

THE FORMULA: A area, w width of a lane, v speed, theta direction, t_turn time for one turn. It counts B / w turns; exactly it is one less.

THE FIELD in the picture: 54.6 m wide along its best edge (9.5 degrees), 122 m in the widest direction. So 10 lanes or 21.

HUANG (2001) uses the sum of the widths of all pieces as the measure for a good decomposition. This allows a different direction for each piece.

WHAT IS MISSING: wind, slope, the entrance of the field, and lanes that are too short for the machine.`,
  );
  await H.fig(s, P + 'G15_width.png', 'The same field twice between two parallel lines: 55 metres wide along its best edge, 122 metres in the widest direction');
  formula(s, 'C5_part2_eq_time', null, 5.7, 4.5, 7.03, 1.3, { fs: 24 });
  src(s, `Own calculation. The measure: ${D.cite('huang2001')}.`, 5.7, 6.0, 7);

  s = D.deep(
    'C5.G15',
    'Text left',
    'The rule on 300 random fields',
    [
      '300 fields without inner corners, 0.5 to 3 hectares. For each one we tried all directions in steps of 1°.',
      'The edge with the smallest width always gave the fewest lanes. Its time is typically only **1.3%** above the best direction, because the driven metres differ a little.',
      '“Along the longest side” is nearly as good, but at worst 17% slower.',
      'The worst direction takes typically 25% longer.',
    ],
    `300 FIELDS
Extra time against the best of 180 directions (10%, median, 90%, worst)
Smallest width: 0.0, 1.3, 3.4, at worst 6.8%.
Longest side: 0.1, 1.7, 3.9, at worst 17.1%.
Worst direction: 10.0, 25.2, 51.6%.

THE METRES alone typically differ by 3 to 8% between the best and the worst direction.

SO WHY IS THE SMALLEST WIDTH NOT EXACTLY THE BEST? It always gives the fewest lanes: a field that is 54.6 m wide needs 9.1 lanes of 6 m, so 10. A width of 58 m also gives 10 lanes. So several directions can have the same number of turns, and among them the lanes of one direction are a little shorter at the corners. Every strip gets its lane here, also a narrow one at the edge.

A TEST OF ALL DIRECTIONS takes a program a few milliseconds. The rule is useful for people, and as a check of the program.

FIELDS WITH INNER CORNERS: cut them into pieces first. Then the direction can be chosen for every piece.`,
  );
  spread(s, ['Smallest width', 'Longest side', 'Worst direction'], [J.field.random.along_side_with_smallest_width, J.field.random.along_longest_side, J.field.random.worst_over_best_time].map((q) => q.map((v) => 100 * (v - 1))), 5.7, 1.35, 7.03, 3.9, {
    title: 'Extra time against the best direction (%)', lo: 0, hi: 60, unit: 10, cf: 15, gap: 55,
    alt: 'Range chart: smallest width 0 to 3.4 percent with the median 1.3, longest side 0.1 to 3.9 with the median 1.7, worst direction 10 to 52 with the median 25.2',
  });
  D.txt(s, 'Each bar holds 8 of 10 fields. The colour changes at the median.', { x: 5.7, y: 5.35, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, 'Own simulation: lanes of 6 m, 2.5 m/s, 18 s for a turn.', 5.7, 5.9, 7);

  // ──────────────── G16
  s = D.deep(
    'C5.G16',
    'Text left',
    'The exchange as a program',
    [
      'This item gives you 2-opt in 15 lines and compares it with the exact answer.',
      'The lines ab and cd are replaced by ac and bd. For this, the part between them is driven the other way round.',
      'In each round it takes the exchange that saves most. It stops when no exchange helps. Every exchange makes the trip shorter, so it always stops.',
      'An exact program (Held and Karp, 1962) looks at every **set** of places instead of every order.',
    ],
    `2-OPT
MANY VERSIONS exist. A quicker one takes the first exchange that helps. Then the trips are a little different. The numbers on the next slide belong to the program on this slide.

THE NUMBER OF TRIPS: 20 places with a fixed start give 19! orders, and each trip counts twice.

HELD AND KARP: for every subset of the places and every last place, store the shortest way. This needs about n^2 x 2^n steps. For 20 places: 400 x 1 million = 400 million. For 40 places it would be four million times more.

FOR LARGER PROBLEMS there are better exact methods and much better improvements than 2-opt. Trips through tens of thousands of places have been solved exactly.

WHEN THE DISTANCE IS NOT SYMMETRIC (one-way streets), turning a part around changes its length. Then the test must include this part.

LANES INSTEAD OF PLACES: every lane has two ends, and the robot can enter at each of them. The same exchange works if the direction of a lane is turned with it.`,
  );
  D.code(s, prog('improve'), 5.7, 1.35, 7.03, 3.85, 14);
  formula(s, 'C5_part2_eq_orders', ['round trips', 'through 20 places'], 5.7, 5.3, 7.03, 1.05, { fs: 20, split: 4.9, size: 15 });
  src(s, `Own program after ${D.cite('croes1958')}. Exact method: ${D.cite('held1962')}.`, 5.7, 6.47, 7.03);

  s = D.deep(
    'C5.G16',
    'Text left',
    'Near, better, best: 200 sets',
    [
      '200 sets of 20 random places. The exact answer is 100%.',
      '**Nearest first** is typically 22% too long and was the best trip only once.',
      '**With exchanges** it was the best trip in 75 of 200 sets, and at worst 10% too long.',
      'Typically five exchanges were needed.',
      'Good, quick and without a guarantee: such a rule is called a **heuristic**.',
    ],
    `200 SETS (places in an area of 114 x 50 m, at least 9.5 m apart; random order: mean of 200 orders for each set)
Extra length against the exact trip (10%, median, 90%, worst)
Random order: 161, 180, 202%.
Nearest first: 7, 22, 39, at worst 54%.
With exchanges: 0.0, 0.6, 3.6, at worst 9.8%.
Exact length: typically 334 m.

THE WORD HEURISTIC has two meanings in this lecture: the guess in A*, and a rule of thumb that is usually good. The first one is a special case of the second one.

THE START MATTERS: begin with several first trips, improve each of them, keep the best. This is the idea of the 24 tries in C5.5.

IN PRACTICE the places change during the day. A program that gives a good trip in milliseconds is worth more than the best trip in an hour.`,
  );
  spread(s, ['Nearest first', 'With exchanges'], [J.tour.nearest_over_exact, J.tour.improved_over_exact].map((q) => q.map((v) => 100 * (v - 1))), 5.7, 1.35, 7.03, 3.5, {
    title: 'Too long, in percent of the best trip', lo: 0, hi: 50, unit: 10, cf: 15, gap: 60,
    alt: 'Range chart: nearest first 7 to 39 percent with the median 22, with exchanges 0 to 3.6 percent with the median 0.6',
  });
  D.txt(s, 'Each bar holds 8 of 10 sets. The colour changes at the median.', { x: 5.7, y: 4.95, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, 'Own calculation.', 5.7, 5.5, 7);

  // ──────────────── G17
  s = D.deep(
    'C5.G17',
    'Text left',
    'When is a shortcut needed?',
    [
      'This item shows why shortcuts never change the answer.',
      'When v is taken out, look at every pair of its neighbours u and w that are still in the map.',
      'Search the shortest way from u to w **without v**. Is the way over v shorter? Then draw a shortcut with exactly this length.',
      'So after every step all shortest lengths between the remaining crossings are the same as before.',
    ],
    `TAKING OUT A CROSSING
The search from u to w without v is called a witness search. It may stop early: if it finds no witness in time, the program draws the shortcut. One shortcut too many costs time, never correctness.

THE ORDER decides how many shortcuts appear. Our rule: number of new shortcuts minus number of removed streets, plus a number for how deep the chain of crossings below it already is. This keeps the hierarchy flat. The value is calculated again before a crossing is really removed.

A BAD ORDER: if the centre of a star goes first, all its neighbours get shortcuts to each other: n (n - 1) / 2 of them.

IN OUR CITIES 3,920 streets get 2,770 shortcuts. For Western Europe the preparation of the survey took 5 minutes on one core.

ONE-WAY STREETS: take the pairs with their direction, and search forwards from the start and backwards from the goal.`,
  );
  formula(s, 'C5_part2_eq_short', null, 5.7, 1.35, 7.03, 1.05, { fs: 24 });
  rows(
    s,
    [
      ['ℓ(u,v)', 'length of the street or shortcut from u to v', X.S],
      ['ℓ(v,w)', 'length from v to w', X.S],
      ['d', 'shortest way from u to w that does not use v', X.A],
    ],
    5.7, 2.55, 7.03, 0.72, 0.1, 1.4, { f1: 20, f2: 17 },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.05);
  D.txt(s, 'If the condition is false, the map already has a way that is as short.', { x: 5.95, y: 5.2, w: 6.6, h: 1.05, fontSize: 17, valign: 'middle' });
  src(s, `Method: ${D.cite('geisberger2008')}.`, 5.7, 6.4, 7);

  s = D.deep(
    'C5.G17',
    'Text left',
    'Why is climbing enough?',
    [
      'Number the crossings in the order in which they were taken out. A higher number means more important.',
      'Take any shortest way. If it has a **valley**, a crossing that is lower than both neighbours, this crossing was taken out before them.',
      'At that moment this part got a shortcut, or an **equally short** way stayed in the map. Use it: the valley is gone, the length is the same.',
      'Repeat. What remains climbs, reaches one top, and goes down.',
    ],
    `THE PROOF IN WORDS
When the crossing in the valley was taken out, the way over it got a shortcut, or another way that is as short already existed. Every replacement uses only crossings that are higher than the one that disappears. So it ends. A list without a valley is first rising and then falling. So for every pair there is a shortest way of the form "up, then down".

THE SEARCH: from the start only over connections to higher crossings. From the goal the same, backwards. Every crossing that both searches reach gives a way. The shortest sum is the answer.

WHEN TO STOP: not at the first meeting. Each side goes on until the smallest entry in its queue is not smaller than the best sum so far.

A TEST FOR YOUR PROGRAM: compare with Dijkstra on random questions. We did 6,000 questions on 20 cities and 800 more on 4 cities of other sizes. No difference.`,
  );
  {
    // a way with numbers of importance: valley, then shortcut
    const pt = [[0, 2], [1, 5], [2, 3], [3, 7], [4, 4]],
      X0 = 6.2, dx = 1.45;
    const draw = (Y, hide, cut) => {
      const y = (r) => Y + 1.75 - r * 0.22;
      pt.forEach((p, i) => {
        if (i < 4) {
          const a = pt[i], b = pt[i + 1], off = hide.includes(i) || hide.includes(i + 1);
          D.line(s, X0 + a[0] * dx + 0.3, y(a[1]) + 0.3, X0 + b[0] * dx + 0.3, y(b[1]) + 0.3, { w: off ? 1.25 : 2.5, color: off ? 'C3CBD2' : X.G, dash: off ? 'dash' : undefined });
        }
      });
      if (cut) D.line(s, X0 + dx + 0.3, y(5) + 0.3, X0 + 3 * dx + 0.3, y(7) + 0.3, { w: 3.5, color: X.T });
      pt.forEach((p, i) => D.dot(s, X0 + p[0] * dx, y(p[1]), 0.6, hide.includes(i) ? 'C3CBD2' : X.DK, String(p[1]), { fs: 18 }));
    };
    D.card(s, 5.7, 1.35, 7.03, 2.35);
    D.txt(s, 'A shortest way. The 3 is a valley', { x: 5.95, y: 1.42, w: 6.5, h: 0.4, fontSize: 16, bold: true });
    draw(1.35, [], false);
    D.card(s, 5.7, 3.85, 7.03, 2.35);
    D.txt(s, 'With the shortcut: only up, then down', { x: 5.95, y: 3.92, w: 6.5, h: 0.4, fontSize: 16, bold: true, color: X.T });
    draw(3.85, [2], true);
  }
  src(s, 'Numbers: order in which the crossings were taken out.', 5.7, 6.35, 7);

  s = D.deep(
    'C5.G17',
    'Text left',
    'The larger the map, the larger the gain',
    [
      'Five cities of different sizes, made by the same random program. 200 to 300 questions for each city.',
      'Dijkstra looks at about half of all crossings. Twice the crossings mean twice the work.',
      'With shortcuts the work grows much more slowly: 16 times the crossings need 4.3 times the work.',
      'This works because a road network has **important** roads. On an open floor with equal cells the gain is smaller.',
    ],
    `GROWTH (crossings, Dijkstra, shortcuts, seconds for the preparation)
622: 306, 32, 0.02 s. 1,222: 624, 46, 0.05 s. 2,494: 1,188, 65, 0.10 s. 5,020: 2,544, 85, 0.23 s. 9,969: 4,742, 137, 0.52 s.
Plain Python on one core of a notebook, December 2026. 300 questions for the city with 2,494 crossings, 200 for each of the others.

COMPARE WITH EUROPE: 18 million crossings, 280 looked at. From 10,000 to 18 million crossings the map grows by a factor of 1,800, the search by a factor of 2.

OUR CITIES ARE INVENTED: a grid with moved crossings, missing streets, and some fast roads. A real network has more levels: village street, country road, motorway.

EQUAL CELLS: on a free grid no cell is more important than another. Then many shortcuts appear, and the order gives little.`,
  );
  D.table(
    s,
    [
      ['Crossings', 'Dijkstra looks at', 'Shortcuts look at', 'Factor'],
      ['622', '306', '32', '10'],
      ['1,222', '624', '46', '13'],
      ['2,494', '1,188', '65', '18'],
      ['5,020', '2,544', '85', '30'],
      ['9,969', '4,742', '137', '35'],
      ['18 million (Europe)', '9.3 million', '280', '33,000'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.18, 1.85, 1.85, 1.15], fs: 17, rowH: [0.55, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  src(s, `Own cities: mean of 200 or 300 questions. Europe: ${D.cite('bast2016')}.`, 5.7, 5.6, 7);

  // ──────────────── G18
  s = D.deep(
    'C5.G18',
    'Text left',
    'The best step when luck is involved',
    [
      'This item gives you the plan for the wet floor as a formula and as a program.',
      'V(s) is the expected price from place s to the goal. The robot chooses the step a with the smallest sum: price of the step plus the average of what comes after it.',
      'The equation is solved in rounds: put in the old values, get better ones.',
      'After the last round, every place points to its best step.',
    ],
    `BELLMAN'S EQUATION
c(s, a): price of step a in place s. p(s' | s, a): chance to arrive in s'. The sum of the chances is 1.

THE NAME for such a problem: Markov decision process. "Markov" means that the chances depend only on the present place, not on the way to it. If the robot remembers "I slipped here before", this is part of the state.

DOES IT CONVERGE? Yes here, because every step costs something and the goal can be reached from everywhere. Until no value changes by more than 0.0000000001, the dry floor needs 14 rounds and the wet one 150, if all places use the values of the round before. The program on the slide uses new values at once and does 500 rounds. The result is the same.

TIES: if two steps are equally good, min() takes the first one in the list STEPS. Another order can give another plan with the same price.

THE PROGRAM: V.get(q, V[p]) means: if the step leads out of the map, the robot stays where it is. It was run: 14 steps, expected price 19.9.

HOW LARGE? With n places, k steps and m results of a step one round takes n k m operations. For large problems one takes samples and networks (D2).`,
  );
  formula(s, 'C5_part2_eq_bellman', null, 5.7, 1.3, 7.03, 0.86, { fs: 20 });
  D.code(s, prog('plan'), 5.7, 2.24, 7.03, 4.24, 14);
  src(s, `The equation: ${D.cite('bellman1957')}. Own program, tested.`, 5.7, 6.55, 7);

  s = D.deep(
    'C5.G18',
    'Text left',
    'What the better plan is worth',
    [
            'Our **dry plan** wants 10 steps beside the stairs. It falls in 62 of 100 cases.',
      'The **wet plan** wants 14 steps and needs 19.9 on average, because the robot slips and corrects.',
      'The number 100 for a fall is a decision of people. With a price of only 5, the best plan goes straight onto the stairs.',
    ],
    `COMPARISON
CALCULATED with a system of linear equations: for every place the chance to fall and the mean number of steps, if the robot follows the plan.

THE DRY PLAN on the wet floor takes 8.0 steps on average until it arrives or falls. This looks quick, because many runs end early on the stairs.

THE WET PLAN: 19.9 steps, chance to fall 0.0038%: once in 26,000 runs.

OTHER PRICES FOR A FALL (chance to fall, steps on average)
5: 99.998%, 1.5 steps. 20: 13%, 15.0 steps. 100: 0.004%, 19.9 steps. 1,000: 0%, 19.9 steps.
In this model a fall ends the task. A cheap fall is then the quickest way to finish. The program found a gap in our prices, not a good plan.

THE DRY PLAN IS NOT UNIQUE: several plans need 10 steps on the dry floor. Another one of them falls in 48% of the cases on the wet floor.

IS 100 ENOUGH FOR A FALL? If a fall destroys the robot or hurts somebody below, a price in steps is the wrong tool. Then one sets a limit for the chance (chance constraint), or forbids the places beside the stairs. C8 continues here. And both are still only rules in a program: at real stairs a sensor that looks down stops the motors without asking the plan, or there is a gate (E3).

THE MODEL IS SIMPLE: 10% to the left, 10% to the right, the same everywhere. A real floor is wet in one place and dry in another. The method allows a different chance for every place.`,
  );
  D.table(
    s,
    [
      ['On the wet floor', 'Dry plan', 'Wet plan'],
      ['Steps that it wants', '10', '14'],
      ['Steps until the end (mean)', '8.0, often on the stairs', '19.9'],
      ['Falls down the stairs', '[[a|62%]]', '[[k|0.004%]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.83, 2.3, 1.9], fs: 17, rowH: [0.52, 0.7, 0.85, 0.7] },
  );
  D.card(s, 5.7, 4.45, 7.03, 1.5);
  D.txt(s, 'A plan is good **for a model of the world**. If the model leaves out the wet floor, the best plan falls down the stairs.', { x: 5.95, y: 4.45, w: 6.6, h: 1.5, fontSize: 18, valign: 'middle' });
  src(s, 'Own calculation. A step costs 1, a fall 100, 2 of 10 steps slip.', 5.7, 6.1, 7);

  // ──────────────── G19
  s = D.deep(
    'C5.G19',
    'Text left',
    'How sure is “84 of 100”?',
    [
      'This item helps you to read results of learned planners.',
      'A percentage from a test has an uncertainty. With n test cases it is about ± 2 times the square root in the formula.',
      'Our network arrived in 84% of 1,000 cases: ± 2.3. With 50 cases it would be ± 10.',
      'So a difference of 3 points between two methods means little if each was tested on only 100 cases.',
    ],
    `THE UNCERTAINTY OF A PERCENTAGE
The factor 2 (more exactly 1.96) covers about 95% of all tests with other random cases. The formula is an approximation. It is poor when n is small or when p is near 0 or 1. If 0 of n tests failed, a good rule is: the true failure rate is probably below 3 / n.

EXAMPLE FOR SAFETY: 1,000 drives without an accident show only that the accident rate is probably below 0.3% per drive. This is far too much for a car. So "no accident in our test" is no proof.

TWO METHODS ON THE SAME CASES: compare them case by case. This is more exact than comparing two percentages.

TWO METHODS ON DIFFERENT CASES: calculate the uncertainty of the difference. With 84 of 100 and 81 of 100 it is about 2 x root(0.84 x 0.16 / 100 + 0.81 x 0.19 / 100) = 11 points. The difference is 3, so the test does not show which one is better. Do not only look whether the two ranges overlap: they can overlap although the difference is clear (C2.G19 and D2.G23).

THE FORMULA HOLDS for one trained network and for cases that do not depend on each other.

IT DOES NOT COVER the largest uncertainty: whether the test cases are like the cases in your application.

ANOTHER TRAINING gives another network: next slide.`,
  );
  formula(s, 'C5_part2_eq_sure', ['p: share of successes in the test', 'n: number of test cases'], 5.7, 1.35, 7.03, 1.4, { fs: 22, split: 3.5, size: 16 });
  D.table(
    s,
    [
      ['Test cases', '84% means'],
      ['50', '74 to 94%'],
      ['100', '77 to 91%'],
      ['1,000', '82 to 86%'],
      ['10,000', '83 to 85%'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [3.5, 3.53], fs: 18, rowH: [0.52, 0.56, 0.56, 0.56, 0.56] },
  );
  src(s, 'Own calculation.', 5.7, 5.95, 7);

  s = D.deep(
    'C5.G19',
    'Text left',
    'Five trainings of the same network',
    [
      'Same program, same size. Each training has its own random maps, its own examples and its own random start.',
      'On maps like the examples the five networks are nearly equal.',
      'On long walls they arrive equally rarely. But one of them hits something in 12 of 100 cases, another one in 0.1.',
      'Small errors also **add up**: after a wrong step the network stands in a place that its teacher never showed.',
    ],
    `FIVE NETWORKS (percent of 1,000 tasks, trainings 1 to 5)
Same kind, arrives: 85.5, 83.6, 84.3, 84.1, 83.9. Hits: 0.1 to 0.6.
Library, arrives: 52.4, 49.9, 47.0, 46.9, 47.6. Hits: 6.5, 14.0, 11.5, 6.7, 9.3.
Long walls, arrives: 16.4, 17.3, 16.7, 16.1, 16.9. Hits: 0.1, 11.9, 1.5, 0.6, 4.3.

SO REPORT SEVERAL TRAININGS. A single one can be lucky, above all in the numbers that matter for safety.

ERRORS THAT ADD UP: the teacher shows only good ways. After its own small error the network sees a situation outside these ways, and its next answer is worse. Ross, Gordon and Bagnell (2011) describe this and a remedy with the name DAgger: let the network drive, ask the teacher for the right step at the places where the network really comes to, and train again. D2 shows it.

OUR EXAMPLES were taken at random places of the maps, not only on the best ways. This helps a little against this problem.`,
  );
  D.table(
    s,
    [
      ['Five trainings, 1,000 tasks each', 'Arrives', 'Hits something'],
      ['New maps, same kind', '84 to 86%', '0.1 to 0.6%'],
      ['Library', '47 to 52%', '7 to 14%'],
      ['Long walls', '16 to 17%', '[[a|0.1 to 12%]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.03, 1.9, 2.1], fs: 17, rowH: [0.75, 0.72, 0.72, 0.72] },
  );
  D.card(s, 5.7, 4.6, 7.03, 1.4);
  D.txt(s, 'One training is **one sample**. Repeat it before you say that a change of the network helped.', { x: 5.95, y: 4.6, w: 6.6, h: 1.4, fontSize: 18, valign: 'middle' });
  src(s, `Own networks. Errors that add up: ${D.cite('ross2011')}.`, 5.7, 6.15, 7);

  s = D.deep(
    'C5.G19',
    'Text left',
    'Seven questions for a paper',
    [
      'Use these questions for every learned planner, also for your own.',
      'The examples on the right come from this lecture. Each question changed the picture at least once.',
      'A paper that answers all seven is rare. If an answer is missing, write “not reported”, not “good”.',
    ],
    `HOW TO USE THE LIST
Give each group one paper from the sources of this lecture and let them fill in the table (homework, 45 minutes).

THE EXAMPLES
1. MotionPolicyNetworks: 95% on tasks that its teacher can solve, 76% on tasks that the slower planner can solve, 0 to 2.5% on the scenes of a later test.
2. Our guesser: better than octile, worse than octile times 1.2.
3. City driving: the rules beat the learned planner in two tests, and lose in the third.
4. Our walkers: hits between 0.1 and 12% on long walls.
5. cuRobo runs on a large graphics card, the classic planners of the same table on a normal processor.
6. Our guesser: on average 1.4% longer, at worst 53%.
7. "The authors" measured almost all numbers in C5.8. An independent test is worth more.`,
  );
  D.table(
    s,
    [
      ['Question', 'Example'],
      ['**1** On which cases was it tested?', 'MπNets: 95 or 76%'],
      ['**2** Against the best simple rule?', 'octile × 1.2'],
      ['**3** More than one test?', 'city driving'],
      ['**4** More than one training?', 'hits: 0.1 to 12%'],
      ['**5** The same computer?', 'graphics card or processor'],
      ['**6** What is the worst case?', '1.4% on average, 53% at worst'],
      ['**7** Who measured it?', 'mostly the authors'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.73, 3.3], fs: 16, rowH: [0.46, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  src(s, `${cites('fishman2023', 'yang2025drp', 'zheng2025')}.`, 5.7, 6.35, 7.03);

  await D.save(path.join(__dirname, '../decks/C5_2_Ways_for_Real_Machines.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
