// first part of deck C4_1: opening, C4.1, C4.2
// Running example: a museum of 16 x 10 m, a round robot (radius 22 cm, 0.5 m/s), a laser with 90 beams (3.5 m, error 5 cm),
// wheels that turn 1 degree too much on every metre. All numbers: C4/C4_part1_numbers.py
module.exports = async (H, J) => {
  const { D, X, A, G, S, src, opener, big, box, rows, roadmap, fig, formula, cites, lines } = H;
  let s;
  D.section('Opening', '');

  D.slide(
    'Opening',
    'A map from nothing',
    ['Introduction to Robotics, lecture C4, part 1', 'Maps, SLAM, finding the place, keeping a distance', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
The picture is a museum, seen by the laser scanner of a small robot. The robot had no floor plan. It drove one round and wrote down every point that a beam hit. The orange fan is the scan of this moment. On the left everything is dark, because the robot has not been there yet.

Ask: "Which things in the museum do you recognise?" The violet statue on its block, the rocket on the right, the pyramid in front.

HOW C4 IS DIVIDED
Part 1, this deck: kinds of maps, drawing a map while being lost, finding the place on a finished map, and the map of costs that keeps the robot away from walls (C4.1 to C4.4).
Part 2: cameras and 3D lasers, dense maps, maps that understand words, how good is a map (C4.5 to C4.9).

TWO LAYERS
The main slides need school maths only. The slides "Go deeper" at the end (C4.G1 to C4.G10) hold the formulas, the algorithms and the literature. A violet button at the bottom of a main slide jumps to them, and a button there jumps back.

The full lecture takes about 190 minutes with the questions at the end, that is a little more than four lessons of 45 minutes. SHORT VERSION (90 minutes): the opening; in C4.1 the five maps, the square that is watched, the points and the last table; in C4.2 the wheels alone, the two scans, loop closure, the springs and the wrong loop; in C4.3 the four steps, move, weigh and draw, "sure and wrong" and the two arrows; in C4.4 the sheets, the fading danger and the three robots at one door; the exercise.

If you leave out C4.4, nothing before it is missing. C5 (planning) needs C4.4.`,
  );

  s = D.slide(
    'Title only',
    'Questions of today',
    null,
    `QUESTIONS (2 min)
Read the four questions with the class. Collect answers to the second one: "You wake up in a dark, unknown building. How do you draw a plan of it?" Do not correct them yet.

The thread of the lecture: a map is a memory, not the world. So for every map ask three things. Which question can it answer? How wrong is it? How old is it?

WHAT WE USE FROM BEFORE: poses and frames (A2), the laser scanner (A3), odometry (B1.2), and from C3 the words drift and pose. Each of them is repeated in one sentence.`,
  );
  roadmap(s, [
    ['C4.1', 'What should a map remember?', 'Five kinds of maps, and how a square decides between wall and free', '40 min', X.S],
    ['C4.2', 'How do you draw a map while you are lost?', 'Two scans that fit together, a place that is recognised, springs that share the error', '40 min', X.INK],
    ['C4.3', 'How does the robot find its place, and drive?', 'A thousand guesses on the finished map, and a first look at the programs that drive', '50 min', X.T],
    ['C4.4', 'How close may it come?', 'A map of costs: walls, visitors, safety distance, painted rules', '35 min', X.A],
  ]);
  D.txt(s, '**This week in simulation:** a guard robot draws a museum at night. You switch its abilities off, one by one.', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Three questions of a robot in a museum',
    null,
    `THREE QUESTIONS (2 min)
Let the students find the questions themselves: "You wake up in an unknown building and want to get out. What do you need to know?" Usually they say: where am I, where is the exit, how do I get there.

The questions depend on each other. Without a place there is no path. Without a map there is no place (outdoors satellites can help, A3.8). And without a place there is no map. This circle is the topic of C4.2.

LINK TO MACHINE LEARNING: this is the classical division into modules. End-to-end learning tries to go from the camera to the wheels with one network. Part 2 (C4.8) shows how far that works today. The advantage of modules: each one can be tested and repaired alone.`,
  );
  D.txt(s, 'You say to the robot: **“Bring me to the dinosaur.”** It needs three answers before it can start.', { x: 0.6, y: 1.3, w: 12.1, h: 0.6, fontSize: 22, valign: 'middle' });
  [
    ['Where am I?', 'Place and direction, in metres and degrees. Together they are called the **pose**.', 'C3, and C4.3 today', X.S],
    ['What does the building look like?', 'Walls, doors, exhibits. This is the **map**.', 'C4.1 and C4.2 today', X.INK],
    ['How do I get there?', 'A way that does not touch anything, and that people find pleasant.', 'C4.4 today, then C5', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 2.2, 3.89, 3.5);
    D.txt(s, r[0], { x: x + 0.25, y: 2.35, w: 3.4, h: 1.0, fontSize: 24, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 3.4, w: 3.4, h: 1.45, fontSize: 19 });
    D.txt(s, r[2], { x: x + 0.25, y: 5.05, w: 3.4, h: 0.5, fontSize: 16, color: X.G, valign: 'middle' });
  });
  D.txt(s, 'There is a circle in this: without a map no place, without a place no map.', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 19 });

  s = D.slide(
    'Text left',
    'The example of today',
    [
      'A museum of 16 × 10 m: a ring of halls around a closed office, with seven exhibits.',
      'The robot is round, 44 cm wide, and drives at 0.5 m/s, half as fast as you walk.',
      'Its **laser** measures distances in 90 directions, up to 3.5 m, with an error of about 5 cm.',
      'Its **wheels** count the way, but they turn 1° too much on every metre.',
      'Laser and wheels are bad on purpose. So we can see the mistakes.',
    ],
    `THE EXAMPLE (2 min)
All pictures of this lecture use this museum. It is small enough to calculate, and it has two properties that make life hard for a robot. It is a ring, so the robot comes back to its start. And its north hall and its south hall look almost the same.

THE NUMBERS: error of the laser 5 cm means a standard deviation of 5 cm for every single beam. The wheels also count 1.5 percent too much way.

Even the cheap laser scanners of real robots usually see farther than this one (A3.2). And a well calibrated robot on a hard floor turns less than 1 degree per metre wrongly.

Ask: "Which exhibit does the robot see from its place in the picture?" Only the vase. The beams end at 3.5 m.

Everything in this lecture was calculated with small programs written for it. Where a number comes from a product or a paper, the slide says so.`,
  );
  await fig(s, A + 'C4_part1_opening_example.png', 'Plan of the museum: a ring of halls around a closed office, 16 by 10 metres, with dinosaur, globe, vase, pyramid, bench, rocket and statue. A round robot stands in the south hall', {
    key: 'One round through all halls is **31 m** long.',
  });

  s = D.slide(
    'Text left',
    'One turn of the laser is one scan',
    [
      'The laser turns and measures: how far is the next thing in this direction?',
      'One measurement is a **beam**. One full turn is a **scan**: here 90 numbers, one every 4°.',
      'If nothing is nearer than 3.5 m, the beam brings no answer.',
      'A scan knows nothing about walls or doors. It is a list of distances, seen from the robot.',
    ],
    `SCAN (2 min)
Let the animation run twice. On the left the beam turns, on the right the list of numbers grows. This laser starts its turn at the back of the robot, and the angle on the picture says how far it has turned since then. "No answer" is information too: up to 3.5 m the way is free.

Ask: "What does the robot see behind the vase?" Nothing. Every thing throws a shadow, and in the shadow the robot knows nothing. We will meet these grey shadows in every map.

A real scanner turns 5 to 15 times per second.

Why the laser sees no glass, and what the sun does to it, is in A3.2.`,
  );
  await fig(s, G + 'C4_part1_opening_scan.gif', 'Animation: a laser beam turns around the robot. Every direction adds one distance to a list of 90 numbers', {
    key: 'A **scan** is a list of distances in all directions, seen from the robot.',
  });

  s = D.slide(
    'Title only',
    'What is known? Three problems',
    null,
    `KNOWN AND UNKNOWN (2 min)
All three pictures are calculated with the same robot in the same museum.

LEFT, the place is known: somebody tells the robot at every moment where it is. Then a map is easy. Put every scan at its place.
MIDDLE, the map is known: the robot compares its scan with the map. This is localisation. We do it in C4.3.
RIGHT, nothing is known: a new robot in a new building. Both have to be found at the same time. The word for it is SLAM: simultaneous localisation and mapping.

Ask: "Why can the robot not do the left one and then the middle one?" Because the left one already needs the place.

DEMONSTRATION: close your eyes, walk ten steps through the room and point to the door. You have a map in your head and you know roughly how far you walked. Both get worse with every step.`,
  );
  await D.fit(s, A + 'C4_part1_opening_known.png', 0.6, 1.3, 12.13, 3.4, 'Three pictures of the museum: place known and map missing, map known and place missing, both missing');
  [
    ['Easy', 'The robot puts every scan at its place on the paper.', X.OK],
    ['Harder', 'It compares the scan with the map, until it fits: **localisation**.', X.P],
    ['Hardest', 'It must find both at the same time: **SLAM**, simultaneous localisation and mapping.', X.A],
  ].forEach((r, i) => D.txt(s, ['**' + r[0] + '**', r[1]], { x: 0.75 + i * 4.13, y: 4.9, w: 3.7, h: 1.6, fontSize: 19, paraSpaceAfter: 3 }));

  D.courseMap(
    'C4',
    `WHERE WE ARE (1 min)
C4 uses frames (A2), sensors (A3), the odometry of the wheels (B1) and the estimation of C3.

C5 searches paths on the map that we make today. C6 lets a behaviour tree decide what to do when the path is blocked. C8 comes back to our museum and asks what a robot should do when it is not sure in which hall it stands.`,
  );

  // ════════════════ C4.1
  D.section('C4.1 Map types', 'C4.1');
  s = opener(
    'C4.1',
    'One building, five maps',
    ['A map leaves out almost everything. What it keeps depends on the question that you ask.'],
    'About 40 minutes',
    `TRANSITION (1 min)
The animation shows the same measured points twice: as a building with heights, and pressed flat like a floor plan. When it is flat, you see at once where a robot can drive. But you no longer see that the dinosaur has a long neck.

Ask: "Which map did you use today?" A bus plan, a navigation app, a floor plan at the door. All of them show the same world, and all leave out different things.`,
  );
  await D.fit(s, G + 'C4_part1_slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a cloud of laser points of a building is pressed flat and becomes a floor plan');

  s = D.slide(
    'Title only',
    'Five maps of the same museum',
    null,
    `OVERVIEW (4 min)
All five pictures show the same virtual museum. The first three are calculated from laser scans.

1 GRID: black is wall, white is free, grey is unknown: no beam came there, or too few. Look at the grey triangles behind the exhibits.
2 POINT CLOUD: every dot was hit once by a 3D laser. No dot does not mean "free". It means "nothing was measured here".
3 VOXELS: a grid in three dimensions. Here each cube has 20 cm.
4 TOPOLOGICAL: only places and connections, like a metro plan. Distances in the drawing mean nothing.
5 SEMANTIC: things with names. The robot can look up "dinosaur".

Ask: "Which one answers: Will I bump into the wall? Does my raised arm fit under the lamp? How do I get from the entrance to the rocket? Where is the rocket?" Grid, voxels, topological, semantic.

Real robots carry several of them and connect them: the semantic map knows where the dinosaur is, the topological map through which halls to go, the grid where exactly to drive.`,
  );
  await D.fit(s, A + 'C4_part1_topic1_five.png', 0.6, 1.35, 12.13, 2.3, 'Five maps of one museum: grid, point cloud, voxels, topological map, semantic map');
  D.table(
    s,
    [
      ['Map', 'What it keeps', 'Good for'],
      ['**Grid**', 'Small squares: wall, free or unknown', 'Driving on a flat floor'],
      ['**Point cloud**', 'Every point that a beam hit', 'Measuring, looking'],
      ['**Voxels**', 'Small cubes: full, empty or unknown', 'Flying, moving an arm'],
      ['**Topological map**', 'Places and the ways between them', 'Long trips, many floors'],
      ['**Semantic map**', 'Things with names', 'Orders in words'],
    ],
    { x: 0.6, y: 3.85, w: 12.13, colW: [2.6, 5.43, 4.1], fs: 17, rowH: [0.42, 0.44, 0.44, 0.44, 0.44, 0.44] },
  );

  s = D.slide(
    'Text left',
    'What one beam says about the squares',
    [
      'The most common map of driving robots is the **occupancy grid**: the floor, divided into squares.',
      'A beam comes back after 3 m. What do we learn?',
      '[[s|On the way:]] the beam passed. These squares are free.',
      '[[a|At the end:]] something stopped it. This square is probably a wall.',
      '[[g|Behind it:]] no beam came here. We learn nothing.',
      'With squares of 5 cm, one beam of 3 m says “free” 60 times and “wall” once.',
    ],
    `ONE BEAM (3 min)
3 m / 0.05 m = 60 squares.

The idea is from Moravec and Elfes (Carnegie Mellon, 1985). They used ultrasound. It is still the usual map for robots that drive on flat floors.

Ask: "What is the difference between white and grey?" White: a beam passed, I know that it is free. Grey: not enough evidence yet, for example because nobody has looked. A careful robot treats them differently. An explorer robot drives to the border between the two (part 2).

Ask: "And if the beam brings no answer?" It could mean that all squares up to the end of the range are free. But black velvet and glass also bring no answer. So many programs are careful and ignore such a beam. The program of our exercise ignores it, too.

One beam can be wrong. A person walks past, dust flies by. So the robot does not believe a single beam. Next slide.`,
  );
  await fig(s, A + 'C4_part1_topic1_beam.png', 'One laser beam crosses a row of squares: teal squares on its way are free, the orange square at its end is a wall, the grey squares behind it stay unknown', {
    key: 'Free on the way, **wall at the end**, nothing behind it.',
    src: `Occupancy grid: ${cites('moravec1985', 'elfes1989')}`,
  });

  s = D.slide(
    'Text left',
    'Watch one square',
    [
      'The orange frame marks one square of the floor. The curve shows what the map says about it.',
      '**50%** means: no idea.',
      'Beams pass through it. The curve falls: free.',
      'A visitor stops in this square. Beams end on him, and the curve climbs: wall!',
      'He walks on, beams pass again, and the curve falls back.',
      'So the map can change, but **one wrong beam is not enough**.',
    ],
    `ONE SQUARE (3 min)
Let the animation run twice. The first time look at the map on the left, the second time only at the curve.

Everything here is calculated: the robot drives through a room, and every scan changes the squares that its beams touch. If several beams of one scan touch the same square, this counts once, and an end counts more than a pass. The visitor stands in the marked square for some scans.

DEMONSTRATION without equipment: ten students vote about a statement ("There is a chair behind this door"). One wrong vote among ten changes little.

Ask: "How high does the curve climb?" To 94 percent. It never reaches 100: a few beams are no proof.

LINK TO MACHINE LEARNING: this is Bayesian updating of a yes/no variable, one for each square. C4.G1 derives it.`,
  );
  await fig(s, G + 'C4_part1_topic1_grid.gif', 'Animation: a robot draws a map of a room. The probability of a wall in one marked square falls, rises when a visitor stands there, and falls again', {
    key: 'The map stores for every square: **how probable is a wall here?**',
  });

  s = D.slide(
    'Text left',
    'Every square collects points',
    [
      'Behind the curve there is a simple rule. Every square starts with **0 points**.',
      'A beam ends in the square: [[a|+0.85]].',
      'A beam passes through it: [[k|−0.40]].',
      'Many points mean wall, a negative number means free, and 0 means “no idea”.',
      'Why does a hit count more than a pass? A beam that ends was stopped by something. A beam that passes can miss a thin table leg inside the square.',
    ],
    `POINTS (3 min)
Do it on the board first, then show the table. Three hits: 3 x 0.85 = 2.55. Then four beams that pass: 2.55 - 4 x 0.40 = 0.95.

The two numbers describe the quality of the sensor. 0.85 and 0.40 are the values that the program OctoMap uses, and our exercise uses them too. They are a choice, not a law of nature.

The points are the "log-odds" of the probability. The next slide shows how they become per cent.

Ask: "Six more beams pass. What now?" 0.95 - 6 x 0.40 = -1.45: free.

LINK TO MACHINE LEARNING: one neuron with the weights +0.85 for a hit and -0.40 for a pass.`,
  );
  D.table(
    s,
    [
      ['What happens', 'Points', 'Wall?'],
      ['Nothing seen yet', '0', '50%'],
      ['A chair: **3 beams end** here', '3 × 0.85 = **2.55**', '93%'],
      ['The chair is moved: **4 beams pass**', '2.55 − 4 × 0.40 = **0.95**', '72%'],
      ['**3 more** beams pass', '0.95 − 1.20 = **−0.25**', '44%'],
      ['**3 more** beams pass', '−0.25 − 1.20 = **−1.45**', '19%'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.25, 2.75, 1.03], fs: 16.5, rowH: [0.5, 0.68, 0.68, 0.72, 0.68, 0.68] },
  );
  D.card(s, 5.7, 5.5, 7.03, 0.9);
  D.txt(s, 'The map only **adds and subtracts**. So it can handle thousands of beams per second.', { x: 5.95, y: 5.5, w: 6.55, h: 0.9, fontSize: 18, valign: 'middle' });
  src(s, `Values of the points: ${cites('hornung2013')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C4.G1', 'The grid map as a filter');

  s = D.slide(
    'Text left',
    'From points to per cent',
    [
      'Points are practical for the computer. People prefer per cent. The left formula turns the points L into the probability p.',
      '0 points are 50%. With 2.55 points it is 93%, with −1.45 points 19%.',
      'Look at the three hits. The first lifts the curve from 50% to 70%, the third only from 85% to 93%. **When the map is unsure, one beam changes a lot. When it is sure, one beam changes little.**',
      'You may know the left formula: it is the last step of many neural networks, the **sigmoid**.',
    ],
    `POINTS AND PER CENT (2 min)
L are the points, p is the probability of a wall. e is 2.718. The left formula turns points into a probability, the right one goes the other way (C4.G1 needs it). The chart is the history of our chair, not the sigmoid itself: the sigmoid over L looks like a long S.

Check one value with a calculator: 1 / (1 + e^-0.95) = 1 / (1 + 0.387) = 0.72.

In the chart: three hits (scans 1 to 3), then ten scans in which the beam passes.

Ask: "How many hits does the map need to be 99 percent sure?" L = ln(0.99 / 0.01) = 4.6, that is 6 hits. With the limit of the next slide it never gets there.

LINK TO MACHINE LEARNING: L is what is called a logit, the number before the sigmoid.`,
  );
  lines(s, J.cell.n, [['Probability of a wall in this square (%)', J.cell.p, 'a']], 5.7, 1.3, 7.03, 3.75, { lo: 0, hi: 100, unit: 25, xu: 1, xf: '0', x1: 13, xt: 'Scans', title: 'Probability of a wall in one square (%)', leg: false, alt: 'The probability starts at 50 per cent, climbs to 93 per cent after three hits and falls to 19 per cent after ten beams that pass' });
  formula(s, 'C4_part1_eq_percent', null, 5.7, 5.2, 7.03, 1.3, { fs: 26 });

  s = D.slide(
    'Text left',
    'Why the points have a limit',
    [
      'A door was closed while the robot stood in front of it for 10 minutes. With 5 scans per second the door has collected **2,550 points**.',
      'Now somebody opens it. How many beams must pass before the map believes it?',
      'Without a limit: 6,376 beams, that is 21 minutes.',
      'So programs stop counting at a limit, here at **+4 and −4**. Then 11 beams are enough, about 2 seconds.',
      'A map that is too sure learns very slowly.',
    ],
    `THE LIMIT (2 min)
10 min x 60 s x 5 scans = 3,000 hits. 3,000 x 0.85 = 2,550 points. 2,550 / 0.40 = 6,375 passes bring it to exactly 0, one more makes it negative. 6,376 / 5 / 60 = 21 minutes.

With the limit: 4 / 0.40 = 10 passes bring the square to exactly 0 ("no idea"), the 11th makes it negative. 11 / 5 = 2.2 seconds.

+4 points are 98.2 percent, -4 points are 1.8 percent. The limit of our exercise is also 4.

Ask: "What is the disadvantage of a low limit?" The map forgets quickly. A few wrong beams, and a wall is gone. The exercise shows it (experiment 6).

LINK TO MACHINE LEARNING: the same idea as keeping the weights of a network small, so that it can still learn. Computer engineers know the saturating counter of a branch predictor.`,
  );
  big(s, 5.7, 1.35, 3.4, '21 minutes', 'without a limit: 6,376 beams must pass', X.A, 1.75);
  big(s, 9.33, 1.35, 3.4, '2 seconds', 'with the limit 4: 11 beams must pass', X.OK, 1.75);
  D.table(
    s,
    [
      ['Limit', 'The surest wall', 'Beams until it says “free”'],
      ['none', 'nearly 100%', '6,376'],
      ['**4 points**', '98%', '**11**'],
      ['2 points', '88%', '6'],
    ],
    { x: 5.7, y: 3.4, w: 7.03, colW: [1.7, 2.2, 3.13], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6] },
  );
  D.txt(s, 'Calculated for a door that the robot saw closed for 10 minutes, with 5 scans per second.', { x: 5.7, y: 5.85, w: 7.03, h: 0.6, fontSize: 15, color: X.G });

  s = D.slide(
    'Title only',
    'How large should a square be?',
    null,
    `CELL SIZE (3 min)
The same corner of the museum with the pyramid. All three maps were calculated from the same perfect scans. Only the size of the squares is different.

40 cm: the pyramid is a staircase, and the door posts are as thick as castle walls. 10 cm: everything can be recognised. 5 cm: a common choice in buildings.

Ask: "A door is 80 cm wide. How wide can it be in a map with squares of 40 cm?" In the worst case both door frames cut into the next square, and nothing is left. The robot then says "no path", although the door is wide open. With 5 cm squares it loses at most 10 cm.

Ask: "And why not 1 cm?" Next slide.`,
  );
  await D.fit(s, A + 'C4_part1_topic1_cells.png', 0.6, 1.3, 12.13, 4.4, 'The corner with the pyramid as a grid with squares of 40, 10 and 5 centimetres');
  D.txt(s, '**Large squares swallow doors.** Every wall can become up to one square thicker on each side of a door.', { x: 0.6, y: 5.9, w: 12.13, h: 0.7, fontSize: 20, align: 'center', valign: 'middle' });

  s = D.slide(
    'Text left',
    'What small squares cost',
    [
      'Half the side means **four times** as many squares.',
      'Every square needs memory, and every beam has to visit the squares on its way.',
      'A square of 1 cm looks exact, but our laser has an error of 5 cm. Squares much smaller than the error of the sensor store noise.',
      'A common choice in buildings is **5 cm**. The example files of Nav2, the navigation program of ROS 2, use it too.',
    ],
    `COST OF SMALL SQUARES (3 min)
Calculate one line together: hall of 50 x 50 m, squares of 5 cm. 50 / 0.05 = 1,000 squares on each side, 1,000 x 1,000 = 1 million. With one byte per square: 1 MB.

With 1 cm: 5,000 x 5,000 = 25 million squares, and every beam touches five times as many squares.

Ask: "How many squares has a map of our campus, 500 x 500 m, with 5 cm?" 10,000 x 10,000 = 100 million. This is why large outdoor maps are stored in blocks that are loaded when they are needed.

"Up to one square thicker": a wall that touches a square only at its edge fills the whole square.`,
  );
  D.table(
    s,
    [
      ['Side of a square', 'Museum, 16 × 10 m', 'Hall, 50 × 50 m', 'A door can lose'],
      ['40 cm', '1,000', '15,625', '80 cm'],
      ['10 cm', '16,000', '250,000', '20 cm'],
      ['**5 cm**', '**64,000**', '**1 million**', '**10 cm**'],
      ['1 cm', '1.6 million', '25 million', '2 cm'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.55, 1.98, 1.9, 1.6], fs: 16.5, rowH: [0.78, 0.68, 0.68, 0.68, 0.68] },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.1);
  D.txt(s, 'Choose the largest square that still shows your **narrowest door**.', { x: 5.95, y: 5.2, w: 6.55, h: 1.1, fontSize: 19, valign: 'middle' });
  src(s, `5 cm in the example file: ${cites('nav2_params')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The third dimension: points or cubes',
    [
      'A table: the laser at ankle height sees four thin legs. The robot has a camera on a mast. It hits the table top.',
      'For such a robot, and for every drone, a flat map is not enough.',
      'A **point cloud** keeps every point that a beam hit. It is exact, but it does not know where nothing is.',
      '**Voxels** are small cubes: full, empty or unknown. They work like the squares, with points up and down.',
    ],
    `POINTS AND VOXELS (3 min)
The cloud comes from a simulated 3D laser with 40 lines, 29 scans. In this corner it has 114,024 points. The cubes are calculated from exactly these points.

Look at the hole in the wall behind the dinosaur: the animal throws a shadow. Nothing was measured there. In a voxel map these cubes are "unknown", not "empty".

Ask: "When do you need the third dimension?" A drone, an arm on wheels, a forklift, a robot with a tall mast. "And when not?" A vacuum robot that is 10 cm high.

LINK TO MACHINE LEARNING: voxels are pictures with three dimensions. Convolution works on them, but most cubes are empty. Networks for sparse data exist for this reason.`,
  );
  await fig(s, G + 'C4_part1_topic1_voxels.gif', 'Animation: a corner of the museum with the dinosaur, first as a cloud of points, then as cubes of 40, 20, 10 and 5 centimetres', {
    key: 'Points for **measuring**. Cubes for **moving**: they know where nothing is.',
  });

  s = D.slide(
    'Text left',
    'Most of the space is empty',
    [
      'Cubes of 5 cm in the whole museum, up to a height of 2.6 m: 3.3 million.',
      'The laser touched 142,001 of them. That is **4%**.',
      'Walls and things have surfaces, and a surface fills only a thin layer of the space.',
      'So 3D maps do not store the empty block. They keep a list of the cubes near a surface, or a tree that divides only where something is.',
    ],
    `MOST OF THE SPACE IS EMPTY (2 min)
16 x 10 x 2.6 m with cubes of 5 cm: 320 x 200 x 52 = 3,328,000. The simulated laser (29 scans) touched 142,001 of them.

Look at the table from the bottom to the top. When the side is halved, the block has eight times as many cubes, but the surface only about four times. So the share falls.

Ask: "What is lost if we store only the full cubes?" The difference between empty and unknown. So most programs also store the empty cubes that a beam has passed.

C4.G2 shows the three ways to store such a map: block, hash table, tree.`,
  );
  D.table(
    s,
    [
      ['Side of a cube', 'All cubes', 'Touched by the laser', 'Share'],
      ['20 cm', '52,000', '9,309', '18%'],
      ['10 cm', '416,000', '38,005', '9%'],
      ['**5 cm**', '**3,328,000**', '**142,001**', '**4%**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.6, 1.9, 2.33, 1.2], fs: 17, rowH: [0.7, 0.72, 0.72, 0.72] },
  );
  big(s, 5.7, 4.6, 3.4, '× 8', 'all cubes, when the side is halved', X.G, 1.6);
  big(s, 9.33, 4.6, 3.4, '× 4', 'about: the cubes on a surface', X.S, 1.6);
  src(s, 'Own simulation: 29 scans of a 3D laser with 40 lines', 5.7, 6.55, 7.03);
  D.deeper(s, 'C4.G2', 'Storing space');

  s = D.slide(
    'Text left',
    'A map like a metro plan',
    [
      'A metro plan shows stations and lines. The real distances are wrong, and passengers still find their way.',
      'A **topological map** does the same: places are the stations, and every line carries the time.',
      'Entrance to bench: past the pyramid 11 + 10 + 6 = **27 s**, past the dinosaur 10 + 11 + 9 + 6 = **36 s**.',
      'A line can carry rules, too: “lift”, “one way”, “only at night”.',
    ],
    `TOPOLOGICAL MAP (3 min)
The times are the distances between the places divided by 0.5 m/s. Entrance to vase hall: 5.4 m, 11 seconds.

The dotted line is the shorter way. The search for the shortest way in such a graph is the topic of C5.

Robots in warehouses and hospitals often drive on such graphs: many robots can share the lanes, and people can predict where they go. Nav2 has a route server for it.

Ask: "How could a robot draw this map by itself?" One idea: put a new station every few metres while it drives. Remember this idea. In C4.2 it becomes the pose graph.

Ask: "What can this map not answer?" Whether a chair stands in the way. For that the robot needs the grid.`,
  );
  await fig(s, A + 'C4_part1_topic1_metro.png', 'Seven places of the museum as stations in a ring, with the driving time on every line. A dotted line runs from the entrance past the vase hall and the pyramid to the bench', {
    key: 'Small, fast to search, easy to read. But it does not know **where the walls are**.',
  });

  s = D.slide(
    'Text left',
    'A map that knows words',
    [
      '“Bring me to the dinosaur.” On the metro plan this is only the name of a stop. A person wrote it there.',
      'Now the robot finds the thing itself: a camera sees it and gives it a name (C3.5). The robot writes name, place and size into the map: a **semantic map**.',
      'Things belong to halls, halls to the museum. The tree is a **scene graph**.',
      'Difficult part: is this the same dinosaur as five minutes ago, or a second one?',
    ],
    `SEMANTIC MAP (3 min)
Left: a rendered picture of the robot's camera. Right: the tree and one entry. The boxes, the percentages and the 214 observations are an example. No detector was run for this picture.

STEP 1: a detector gives the name (C3.5). STEP 2: the distance and the pose of the robot give the place (C3.1, A2). STEP 3: is it a new thing or a known one? This is called data association. If it goes wrong, the museum gets a second dinosaur 40 cm beside the first.

Ask: "What else would you store?" When it was last seen, a small picture, how sure the name is. Many systems of today also store a list of numbers from a vision-language model. Then the robot can search for words that nobody thought of before (part 2, C4.8).

DEMONSTRATION: ask a student to describe the way to the cafeteria. People use things and names, not metres.`,
  );
  await fig(s, A + 'C4_part1_topic1_words.png', 'Left the view of the robot with boxes around the dinosaur and a painting, right a tree museum, halls, things, and the stored entry of the dinosaur', {
    key: 'The names and numbers in the picture are an example.',
  });

  s = D.slide(
    'Title only',
    'Which map for which job?',
    null,
    `DECISION TABLE (4 min)
Cover the column in the middle and let the class guess row by row.

VACUUM ROBOT: a flat body in a flat world. The app shows the grid, and the owner types in the names of the rooms. That is a small semantic layer, made by hand.
DRONE: it must know whether the space ahead is empty, in three dimensions. Points alone do not say that.
SURVEY: here the map is the product.
HOSPITAL: long ways over several floors, with lifts and doors that open by radio. The graph for the way, the grid for driving.
HOUSEHOLD ROBOT: orders come in words, and things move every day. So this map must also forget.

Ask at the end: "Which map does a robot need that guides a blind visitor?" There is no single right answer. Topological for the announcements, a grid with a wide safety distance for two people side by side.`,
  );
  D.table(
    s,
    [
      ['Robot', 'Map', 'Reason'],
      ['**Vacuum robot**', 'Grid, with names of rooms', 'Flat robot, flat floor. The owner says “kitchen”'],
      ['**Drone in a warehouse**', 'Voxels', 'It must know where nothing is, at every height'],
      ['**Survey of a building site**', 'Point cloud', 'The map itself is the product. Exactness counts'],
      ['**Delivery in a hospital**', 'Topological map and grid', 'Long ways with lifts, then exact driving'],
      ['**Helper in a home**', 'Grid, voxels and semantic map', 'Orders in words, and an arm that needs space'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 3.7, 4.93], fs: 18.5, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'A map is good when it answers **the question of this robot**. Many robots carry two or three of them.', { x: 0.6, y: 5.7, w: 12.1, h: 0.7, fontSize: 20, valign: 'middle' });

  // ════════════════ C4.2
  D.section('C4.2 The SLAM problem', 'C4.2');
  s = opener(
    'C4.2',
    'Lost, and drawing a map',
    ['To draw a map you must know where you are. To know where you are you need a map. How does a robot get out of this circle?'],
    'About 40 minutes',
    `TRANSITION (1 min)
The animation shows the whole topic. The robot drives one round and puts every scan where it believes to be. At the end the drawing does not close. Then it recognises the start, and the whole round is pulled into shape.

A story to begin with: sailors had this problem for centuries. They drew coasts while they knew their own position only from speed, direction and time. When they came back to a known harbour, they saw how wrong the drawing was, and corrected it.`,
  );
  await D.fit(s, G + 'C4_part1_slide15_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot drives a round, the map does not close, then the start is recognised and the map is pulled into shape');

  s = D.slide(
    'Text left',
    'The wheels alone draw a wrong museum',
    [
      'First try: the wheels say where the robot is (**odometry**, B1.2). The robot draws every scan at this place.',
      'Each step has a small error, and every step is built on the one before. This is **drift** (C3.7).',
      'After one round the wheels are wrong by **2.95 m** and 30°.',
      'You can see it in the map without knowing the truth: walls appear twice, and right angles are not right.',
    ],
    `ODOMETRY ALONE (3 min)
Left and right: the same drive, the same scans. Only the calculation of the place is different. How the right one works is the topic of the next slides.

THE NUMBERS: at the end of the round the wheels are wrong by 2.95 m and 30 degrees, the laser by 1.26 m and 5 degrees. Typical error (root mean square) over the whole round: 1.60 m and 0.60 m. For the laser this drive is an unlucky one. We repeated it 200 times with other noise: the middle value at the end was 0.44 m (for the wheels 2.97 m), and our drive is worse than 99 of 100. The usual way of measuring says the same: 36 cm for our drive, 15 cm in the middle (C4.9 in part 2). One drive is not a result.

Ask: "How do you see in a map that something is wrong, if nobody knows the truth?" Double walls. A square building that is not square. A ring that does not close. In practice this is all you have.

Ask: "Would a better robot help?" Yes, it drifts more slowly. But the way in which the error grows stays the same.`,
  );
  await fig(s, G + 'C4_part1_topic2_wheels.gif', 'Animation: two maps grow during the same drive. With the wheels alone the museum is bent, with wheels and laser it is almost straight', {
    key: 'Wheels only: **2.95 m** wrong at the end. With the laser: **1.26 m**.',
    src: 'Own simulation, one round of 31 m. An unlucky one for the laser: the middle value of 200 such rounds is 0.44 m',
  });

  s = D.slide(
    'Text left',
    'A wrong angle is worse than a wrong length',
    [
      'The wheels make two kinds of mistakes. Which one bends the map?',
      'Left: only the **length** is wrong, by 1.5%. The round closes almost perfectly. What is too long on the way out is also too long on the way back.',
      'Right: only the **angle** is wrong, by 1° on every metre. At the end the robot is wrong by about 3 m.',
      'A small wrong angle turns the whole way that follows.',
    ],
    `LENGTH AND ANGLE (3 min)
Two calculated drives. Left: the wheels count 1.5 percent too much way and turn exactly. The error at the end is 1 cm, the largest error on the way 17 cm. Right: the length is exact, and the robot believes to turn 1 degree more on every metre. The error at the end is about 3 m.

Calculate a small example: the direction is wrong by 1 degree, then 10 m straight on. 10 m x sin(1 degree) = 17 cm to the side. A length that is wrong by 1 percent gives 10 cm on the same way, and it does not grow through later turns.

C3.7 said the same about the camera: small angles are the worst.

Ask: "What follows for building robots?" Measure the turning well: with the difference of the wheels, with an inertial sensor (A3.1), with the laser.`,
  );
  await fig(s, A + 'C4_part1_topic2_turn.png', 'Two paths of the same round. With a wrong length the path is a little too large but closed. With a wrong angle it spirals away and ends about three metres from the start', {
    key: 'The robot must correct its **direction** first of all.',
    src: 'Own calculation',
  });

  s = D.slide(
    'Text left',
    'Two scans tell how the robot moved',
    [
      'The robot takes a scan, drives 80 cm and takes another one. Both show the same walls from two places.',
      'The robot moves the new scan until the walls lie on each other. The movement that this needs is the **movement of the robot**.',
      'This is called **scan matching**.',
      'Here the first guess was wrong by 55 cm and 17°. After matching only about 4 cm and 1.5° are left.',
    ],
    `SCAN MATCHING (3 min)
Teal is the scan before, orange the new one. The thin lines connect every orange point with its nearest teal neighbour. In each step the program moves the orange scan so that the lines become shorter.

The numbers on the right: "median distance" is the length of the line in the middle, if they are sorted. It does not become zero, because each of the two scans has an error of about 5 cm.

DEMONSTRATION with two transparent sheets, or two sheets of paper against a window: draw an L-shaped wall and a chair on both. A student slides one onto the other. Then draw only one straight line on both. Now the student can slide along the line without noticing. This is a long smooth corridor. Part 2 (C4.6) shows what can be done.

LINK TO MACHINE LEARNING: the same task is called image registration in medicine, and it makes panorama photos.`,
  );
  await fig(s, G + 'C4_part1_topic2_match.gif', 'Animation: an orange scan slides and turns until it lies on the teal scan before it. The median distance between the points falls from 62 to 7 centimetres', {
    key: 'The movement that makes two scans fit is the movement of the robot.',
    src: `Method: ${cites('besl1992', 'censi2008')}. Own simulation`,
  });

  s = D.slide(
    'Title only',
    'Four steps, again and again',
    null,
    `FOUR STEPS (3 min)
Go back to the animation of the last slide and name the steps while it runs. The method is called ICP, iterative closest point.

1. The first guess comes from the wheels. It must be good enough that most points find a neighbour on the right wall.
2. The nearest neighbour is usually a wrong partner, but it lies on the right wall. That is enough.
3. The best movement for given pairs can be calculated directly.
4. After the movement the neighbours are different, so search again. After 10 to 30 repetitions nothing changes any more.

HOW GOOD MUST THE GUESS BE? We measured it in our museum with a good laser (360 beams): a guess that is wrong by up to 75 cm, or by up to 10 degrees, worked in 99 of 100 cases or more. With 1.5 m only 22 of 100. With 40 degrees 16 of 100. C4.G3 shows the curve.

Ask: "Why does the robot still need its wheels, if the laser is so good?" For the first guess.`,
  );
  [
    ['1', 'Guess', 'Start with the movement that the wheels report.', X.P],
    ['2', 'Pair', 'Connect each new point with the nearest old point.', X.S],
    ['3', 'Move', 'Shift and turn the scan, so that the pairs come closer.', X.T],
    ['4', 'Repeat', 'New pairs, new movement, until nothing changes.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 1.4, 2.86, 2.75);
    D.dot(s, x + 0.2, 1.6, 0.6, r[3], r[0], { fs: 20 });
    D.txt(s, r[1], { x: x + 0.95, y: 1.6, w: 1.8, h: 0.6, fontSize: 24, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.2, y: 2.4, w: 2.5, h: 1.6, fontSize: 19 });
  });
  D.txt(
    s,
    [
      'The method is called **ICP**, iterative closest point.',
      'It needs a good first guess. If the guess is too far away, the points find neighbours on a wrong wall, and the scan snaps into a wrong place. In our museum, with a better laser of 360 beams, a guess that was wrong by 75 cm still worked in 99 of 100 cases, a guess that was wrong by 1.5 m only in 22.',
    ],
    { x: 0.6, y: 4.5, w: 12.13, h: 1.7, fontSize: 20, paraSpaceAfter: 8 },
  );
  src(s, `Method: ${cites('besl1992', 'chen1992')}. Numbers: own simulation, 200 pairs of scans, 360 beams, 6 m, error 2 cm`);
  D.deeper(s, 'C4.G3', 'Scan matching');

  s = D.slide(
    'Text left',
    'The error still grows, only more slowly',
    [
      'The laser corrects every step. Is the problem solved?',
      'No. Every matched step is still wrong by about 4 cm and 0.7°. And every step is built on the one before.',
      'So the curve of the laser climbs too, only later.',
      'A better laser makes it climb more slowly. To bring the error **back down**, the robot needs something else: a place that it knows.',
    ],
    `DRIFT WITH A LASER (3 min)
Both curves come from the same drive: distance between the calculated and the true place.

Why does the orange curve go down for a while? On the way back the robot drives in the opposite direction, and a part of the old error cancels. The direction stays wrong, so the error comes back.

HOW DRIFT IS REPORTED: in per cent of the way. Here 1.26 m after 31 m, about 4 percent. That is a bad laser. Part 2 shows values of good systems, measured on public data.

Ask: "0.5 percent sounds good. How large is the error after 1 km?" 5 m. On the wrong side of the street.

DEMONSTRATION: whisper a sentence from student to student through one row. Each one hears only the one before.`,
  );
  lines(
    s,
    J.drift.s,
    [
      ['Wheels only', J.drift.wheels.map((v) => v / 100), 'a'],
      ['Every scan matched with the one before', J.drift.scan.map((v) => v / 100), 's'],
    ],
    5.7, 1.3, 7.03, 4.35,
    { lo: 0, hi: 3, unit: 1, xu: 5, xf: '0', x1: 31, xt: 'Way (m)', title: 'Error of the place (m)', alt: 'The error of the wheels grows to 2.9 m after 31 m. The error of the matched scans stays below 20 cm for 16 m, then it grows to 1.2 m' },
  );
  D.card(s, 5.7, 5.75, 7.03, 0.72);
  D.txt(s, 'Matching neighbours **slows drift down**. It does not remove it.', { x: 5.95, y: 5.75, w: 6.55, h: 0.72, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation, one round', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    '“I know this place”: loop closure',
    [
      'The robot comes back to the start. Its scan looks like the very first one.',
      'The new scan says: the start is only **0.5 m** away. But on the map it is **1.7 m** away.',
      'Now the robot knows its error, and it can correct the whole way: every place moves a little.',
      'Recognising a place and correcting the way is called **loop closure**.',
    ],
    `LOOP CLOSURE (3 min)
THE NUMBERS: the robot stops half a metre before its first place and has turned by a quarter. The new scan, laid on the first two scans, says 0.51 m. The path says 1.74 m. The place that the robot believes is 1.26 m away from the true one.

Watch what moves: the whole round, not only the last place. The scans hang on the places. When the places move, the map is drawn again. This is why SLAM programs keep the scans in memory.

HOW DOES THE ROBOT RECOGNISE A PLACE? Two ways.
By position: "I should be near the start, so I compare the scans." This is simple, but it fails if the drift is larger than the area that is searched.
By appearance: compare a short description of the scene with all earlier ones. This also works after a kilometre. Part 2 shows it for cameras.

Ask: "What should an explorer robot do when it becomes unsure?" Drive back to a place that it knows. People do the same.

DEMONSTRATION: walk in a circle with closed eyes and stop when you believe to be back. Open your eyes: loop closure.`,
  );
  await fig(s, G + 'C4_part1_topic2_loop.gif', 'Animation in four steps: the robot comes back with an error, recognises the start, corrects the whole path, and the double walls disappear', {
    key: 'One recognised place tells the robot **how wrong it has become**.',
    src: `Correcting all laser scans together: ${cites('lu1997')}. Own simulation`,
  });

  s = D.slide(
    'Text left',
    'One recognised place repairs the map',
    [
      'Before: the globe and the walls at the start stand there twice.',
      'After: one globe, one wall. At the end of the round only 2 cm are left of the 1.26 m.',
      'On the way the error is still there: typically 16 cm, before it was 60 cm. The robot got help only at the end, not in the north hall.',
      'So drive **several small loops** when you make a map. One large round is worse.',
    ],
    `BEFORE AND AFTER (2 min)
The orange circle marks the globe near the start.

THE NUMBERS: error of the last place 1.26 m before, 2 cm after. Typical error (root mean square over all places) 0.60 m before, 0.16 m after.

Ask: "Where is the map still wrong?" In the part that is far from the loop: the north hall. Between two known places the program can only share the error. It cannot know where it was made.

This is why the instructions for driving in C4.3 say: close loops early and often.`,
  );
  await fig(s, A + 'C4_part1_topic2_before_after.png', 'Map before and after the loop closure. Before, the globe and the walls at the start are drawn twice. After, everything is there once', {
    src: 'Own simulation',
  });
  big(s, 5.7, 4.6, 3.4, '1.26 m → 2 cm', 'error at the end of the round', X.OK, 1.6);
  big(s, 9.33, 4.6, 3.4, '60 cm → 16 cm', 'typical error on the whole way', X.S, 1.6);

  s = D.slide(
    'Text left',
    'Places and springs',
    [
      'How does the program share the error? Imagine it like this.',
      'Every place of the way is a small ring on a table. Every measurement is a **spring** between two rings. The spring has the measured length.',
      'The loop adds one more spring, between the end and the start.',
      'All springs pull until they are as relaxed as possible. A sure measurement is a stiff spring and gives way less.',
      'This picture is called a **pose graph**.',
    ],
    `POSE GRAPH (4 min)
This is the central picture of the topic. C3.9 uses the same springs.

THE NUMBERS: 40 places, 40 springs: 39 between neighbours and one for the loop. Each spring has three parts: forward, sideways and angle. "Tension" is the sum of the squares of all parts, each divided by its expected error. It falls from 2,478 to 1.3.

The slow movement in the animation is only for the eye. The real calculation needs three to five steps (C4.G4).

The first ring is nailed to the table. Without a nail the whole map could slide away, because all springs know only differences.

DEMONSTRATION: a chain of paper clips or rubber bands between two hands. Pull the last one to the first: all of them move.

LINK TO MACHINE LEARNING: minimise a sum of squared errors. That is a training loop. The unknowns are places instead of weights.

PROGRAMS: g2o, GTSAM and Ceres are free libraries for this.`,
  );
  await fig(s, G + 'C4_part1_topic2_springs.gif', 'Animation: forty places connected by springs. The spring of the loop pulls the end to the start, and all places move a little. The tension falls from 2,478 to about 1', {
    key: 'The error is shared by **all** springs, not only by the last one.',
    src: `Tutorial: ${cites('grisetti2010')}. Own simulation`,
  });
  D.deeper(s, 'C4.G4', 'Pose graph, least squares');

  s = D.slide(
    'Text left',
    'The smallest SLAM: calculate it',
    [
      'A robot drives twice along a straight line. Each time the wheels say **1.1 m**.',
      'At the end it sees a sign that stands exactly 2.0 m from the start. This measurement is very sure.',
      'The wheels say 1.1 + 1.1 = **2.2 m**, the sign says **2.0 m**.',
      'Where was the robot after the first step?',
      'The sign wins at the end. The 0.2 m that are too much are shared by the two equal steps: 0.1 m each.',
    ],
    `WORKED EXAMPLE (4 min)
Do it on the board before you show the last line. Unknown: the place after step 1 (x1) and after step 2 (x2).

With springs: two soft springs with the length 1.1 in a row, and one very stiff spring with the length 2.0 from the start to the end. The stiff one decides: x2 = 2.0. The two soft ones are pressed together by 0.2 in total, each by 0.1. So x1 = 1.0.

Exact solution, if the sign is ten times surer than a step: x1 = 1.0005 m, x2 = 2.001 m.

Ask: "What if the sign were as unsure as the wheels?" Then three equal springs share the 0.2 m, 0.067 each: x1 = 1.03, x2 = 2.07.

THE IMPORTANT POINT: the robot corrects the past. x1 was calculated long ago, and it still changes. The map hangs on the past, so it changes too.

Ask: "What if a cleaner has moved the sign to 2.4 m?" Then the robot pulls itself to a wrong place, and it is very sure of it. That is the next slide.`,
  );
  {
    const y0 = 2.35,
      sc = 2.55,
      x0 = 6.25,
      ln = (x1, y1, x2, y2, c, w, o = {}) => s.addShape(S.line, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), line: { color: c, width: w, ...o } });
    D.card(s, 5.7, 1.35, 7.03, 4.0);
    // measured
    D.txt(s, 'Measured', { x: 5.95, y: 1.45, w: 3, h: 0.4, fontSize: 17, bold: true });
    ln(x0, y0, x0 + 1.1 * sc, y0, X.A, 5);
    ln(x0 + 1.1 * sc, y0, x0 + 2.2 * sc, y0, X.A, 5);
    [0, 1.1, 2.2].forEach((v, i) => D.dot(s, x0 + v * sc - 0.2, y0 - 0.2, 0.4, X.DK, String(i), { fs: 15 }));
    D.txt(s, 'wheels: 1.1 m', { x: x0 + 0.4, y: y0 - 0.55, w: 2.1, h: 0.35, fontSize: 15.5, color: X.A, align: 'center' });
    D.txt(s, 'wheels: 1.1 m', { x: x0 + 0.4 + 1.1 * sc, y: y0 - 0.55, w: 2.1, h: 0.35, fontSize: 15.5, color: X.A, align: 'center' });
    ln(x0, y0 + 0.62, x0 + 2.0 * sc, y0 + 0.62, X.S, 5);
    D.txt(s, 'sign: 2.0 m, very sure', { x: x0 + 0.9, y: y0 + 0.68, w: 3.4, h: 0.35, fontSize: 15.5, color: X.S, align: 'center' });
    // result
    const y1 = 4.45;
    D.txt(s, 'Best answer', { x: 5.95, y: y1 - 0.95, w: 3, h: 0.4, fontSize: 17, bold: true });
    ln(x0, y1, x0 + 2.0 * sc, y1, X.OK, 5);
    [0, 1.0, 2.0].forEach((v, i) => D.dot(s, x0 + v * sc - 0.2, y1 - 0.2, 0.4, X.DK, String(i), { fs: 15 }));
    ['0', '1.0 m', '2.0 m'].forEach((t, i) => D.txt(s, t, { x: x0 + i * sc - 0.6, y: y1 + 0.27, w: 1.2, h: 0.4, fontSize: 18, bold: true, align: 'center', color: X.OK }));
  }
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.txt(s, 'Place 1 moved, although the robot had left it long ago. **SLAM corrects the past.**', { x: 5.95, y: 5.5, w: 6.55, h: 1.0, fontSize: 18.5, valign: 'middle' });

  s = D.slide(
    'Text left',
    'One wrong loop ruins the map',
    [
      'The south hall and the north hall look almost the same. What if the robot takes one for the other?',
      'It adds a spring between two places that are 6.4 m apart. The program believes it completely, and the whole map folds.',
      'The typical error grows from 0.16 m to **2.55 m**. Without any loop it was 0.60 m.',
      'So a **missed** loop leaves the map as it was. A **wrong** loop destroys it.',
    ],
    `WRONG LOOP (3 min)
Both maps come from the same data. On the right one single wrong spring was added.

This happens in real buildings with equal floors: hotels, hospitals, car parks. A robot leaves the lift on the wrong floor and sees almost the same corridor.

IN THE WORDS OF C3.5: a loop finder needs very high precision, and recall is less important. 95 right loops of 100 are far too few.

Ask: "Which sensor could tell two equal floors apart?" Air pressure, the names of the Wi-Fi networks, the number on a door.`,
  );
  await fig(s, A + 'C4_part1_topic2_wrong_loop.png', 'Left the map with the right loop. Right the same map with one wrong loop: the museum is folded together', {
    key: 'Missed loop: the drift stays. **Wrong loop: the map is lost.**',
    src: 'Own simulation',
  });

  s = D.slide(
    'Title only',
    'Test a loop before you believe it',
    null,
    `TESTING LOOPS (3 min)
THE NUMBERS on the left compare the new spring with what the graph expects. The graph knows how sure it is: after 31 m of driving, an error of about a metre is normal. The right loop says "you are 1.3 m wrong". That is 1.1 times the expected error, so it is possible. The wrong loop would need an error that is 60 times as large as expected. (These are the square roots of 1.3 and 3,638, the numbers of the test in C4.G5.)

THREE SAFETY NETS, used together:
1. Compare exactly. The scans must fit almost perfectly, not only roughly. slam_toolbox tests every candidate first with a coarse and then with a fine comparison.
2. Compare with the graph. A spring that asks for 60 times the expected error is wrong.
3. Use springs that tear. The mathematical name is robust loss: when the stretch gets large, the pull no longer grows, or it even falls.

LINK TO MACHINE LEARNING: wrong labels in training data. The squared error lets one wrong label pull very strongly. The Huber loss pulls less.

Ask: "Can test 2 fail?" Yes, if the drift is so large that the graph itself does not know where it is. Then a wrong loop can look possible.`,
  );
  big(s, 0.6, 1.4, 3.9, '1.1 times', 'the expected error: the right loop', X.OK, 1.65);
  big(s, 0.6, 3.2, 3.9, '60 times', 'the expected error: the wrong loop', X.A, 1.65);
  [
    ['Compare exactly', 'The two scans must fit in detail. “Roughly similar” is not enough.', X.S],
    ['Ask the other springs', 'How large can the drift be by now? If a new spring asks for much more, refuse it.', X.T],
    ['Use springs that can tear', 'Above a certain stretch such a spring pulls less and less. A wrong loop then does little harm.', X.A],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.15;
    D.card(s, 4.8, y, 7.93, 1.0);
    D.dot(s, 5.0, y + 0.22, 0.56, r[2], String(i + 1), { fs: 19 });
    D.txt(s, ['**' + r[0] + '**', r[1]], { x: 5.8, y, w: 6.8, h: 1.0, fontSize: 17, valign: 'middle', paraSpaceAfter: 1 });
  });
  D.txt(s, 'If the robot is not sure, it waits. It drives on, looks again and closes the loop later.', { x: 0.6, y: 5.2, w: 12.1, h: 0.7, fontSize: 20, valign: 'middle' });
  src(s, `Springs that tear: ${cites('sunderhauf2012', 'agarwal2013')}. Numbers: own simulation`);
  D.deeper(s, 'C4.G5', 'Finding and refusing loops');

  s = D.slide(
    'Title only',
    'Front end and back end',
    null,
    `FRONT END AND BACK END (3 min)
Many SLAM programs have this structure, with a laser or with a camera.

THE FRONT END looks at sensor data. It is different for each sensor, and it must be fast, because the next scan comes soon. It makes the springs: short ones between neighbours and long ones for loops. Its mistakes are wrong pairs.

THE BACK END never sees a scan. It sees numbers: places, differences, trust. So the same back end works for lasers, cameras and wheels together.

THE MAP is drawn from the places. When they change, it is drawn again.

For computer engineers this is an example of a good interface. You can replace the front end by a neural network and keep the rest.

Ask: "Where does loop closure belong?" Recognising the place is front end, sharing the error is back end.

The exercise has the same two parts: match() is the front end, share_the_error() a very small back end.

C4.G9 shows other families of SLAM programs: filters and particles.`,
  );
  box(s, 'Sensors', 'laser, wheels, camera', 0.6, 2.0, 2.3, 1.5, X.G, { fs: 20, fs2: 15 });
  box(s, 'Front end', 'compares scans, recognises places', 3.75, 1.6, 3.0, 2.3, X.S, { fs: 23, fs2: 16 });
  box(s, 'Back end', 'relaxes all springs', 7.6, 1.6, 2.5, 2.3, X.T, { fs: 23, fs2: 16 });
  box(s, 'Map', 'drawn again from the places', 10.95, 2.0, 1.78, 1.5, X.DK, { fs: 20, fs2: 14 });
  [
    [2.95, 0.75],
    [6.8, 0.75],
    [10.15, 0.75],
  ].forEach(([x, w]) => s.addShape(S.line, { x, y: 2.75, w, h: 0, line: { color: X.G, width: 3, endArrowType: 'triangle' } }));
  D.txt(s, 'springs', { x: 6.6, y: 2.2, w: 1.15, h: 0.4, fontSize: 15, color: X.G, align: 'center' });
  D.table(
    s,
    [
      ['', 'Front end', 'Back end'],
      ['**Sees**', 'Scans and pictures', 'Only places, differences and how sure they are'],
      ['**Speed**', 'Every scan', 'When a loop is found, or now and then'],
      ['**Typical mistake**', 'A wrong pair, a wrong loop', 'It believes a wrong spring'],
    ],
    { x: 0.6, y: 4.25, w: 12.13, colW: [2.4, 4.2, 5.53], fs: 17.5, rowH: [0.45, 0.52, 0.52, 0.52] },
  );
  D.deeper(s, 'C4.G9', 'Families of SLAM programs');
};
