// D1, part 1: opening, D1.1 (from depth picture to object), D1.4 (hand-eye calibration). Loaded by D1_part1_deck.js
module.exports = async (H, J, M) => {
  const { D, pres, X, A, G, S, md, src, opener, cap, lines, big, box, rows, fig, formula, HX, cites } = H;
  const f1 = (x) => +x.toFixed(1);
  let s;
  // ════════════════════════════════════════════════ OPENING
  D.section('Opening', '');
  D.slide(
    'Opening',
    'Which points are the cup?',
    ['Introduction to Robotics, lecture D1, part 1', 'Point clouds, hand-eye calibration, ICP, finding things by words', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture is a breakfast table, seen by a depth camera in our simulation. It is a list of about 180,000 points. A short program without any neural network has sorted them: the table is dark, and each thing has its own box.

Ask: "What does the robot still not know?" It does not know that the red thing is called a cup, where its handle is, or that it is hollow. It knows: here is something, it is this big, and it stands at this place. For many jobs this is enough.

HOW D1 IS DIVIDED
Part 1, this deck: finding the thing. From a depth picture to the points of one object (D1.1), the place of the camera (D1.4), fitting a known shape (D1.5), and asking for things with words (D1.6).
Part 2: holding the thing. Friction, good and bad grasps, learned grasping, and the hard cases: heaps, glass, cloth.

TWO LAYERS: the main slides need only school mathematics. The slides "Go deeper" at the end have the formulas, the limits and the literature. Links lead there and back.

SHORT VERSION (about 75 minutes): D1.1 without voxels and the program; from D1.4 the chain, "One degree is nine millimetres", the two slides about turning the wrist and the four tests; from D1.5 the two pictures of the spanner and the hidden handle; from D1.6 the map of words, the two slides with our own table and "From a word to a place". Every topic is its own PowerPoint section. D1.4, D1.5 and D1.6 do not depend on each other.

ALL NUMBERS come from our own simulation if nothing else is written on the slide.`,
  );

  s = D.slide(
    'Title only',
    'Four questions about one cup',
    null,
    `QUESTIONS OF TODAY (2 min)
About 170 minutes in all: 140 for the four topics and about 30 for the opening, the exercise and the questions at the end. Good places for a break are after D1.1 and after D1.5.

SHORT VERSION (about 110 minutes): leave out D1.5, the slides on fewer points, on the program and on the limits of the simple method, the errors that more pictures do not repair, the Turkish words, the printed cup, the last two slides of D1.6, the results of the exercise, and the questions at the end.

ONE EXAMPLE goes through the whole lecture: a breakfast table with seven things. The red cup is found by its shape, by a model, and by its name.

FROM EARLIER LECTURES we use frames and transformations (A2.1) and the depth camera (A3.2, C3.1). Each word is explained again in one sentence when it appears.`,
  );
  H.roadmap(s, [
    ['D1.1', 'Which points belong together?', 'From a depth picture to groups of points, one group for each thing', '50 min', X.S],
    ['D1.4', 'Where is the camera?', 'Hand-eye calibration: the robot measures how its camera is mounted', '30 min', X.A],
    ['D1.5', 'How is the thing turned?', 'ICP lays a model onto the measured points', '25 min', X.T],
    ['D1.6', 'What is it called?', 'Finding things with words that you type', '35 min', X.G],
  ]);
  D.txt(s, '**This week in simulation:** a camera sees seven things on a table. Your program finds them, and a suction arm clears the table.', { x: 0.6, y: 5.8, w: 12.1, h: 0.7, fontSize: 18 });

  D.courseMap(
    'D1',
    `COURSE MAP (1 min)
Block D is about robots that learn. This first lecture stands between the blocks: it takes the camera from C3 and the arm from B2, and it uses trained networks without explaining how they learn.

Before: A2 (frames), A3 (depth cameras and calibration), B2 (the arm that picks a block), C3 (pictures and detectors).
After: D0 (how machines learn) opens the box that we only use today, D1 part 2 (where to hold the thing), D2 (learning a movement from examples).`,
  );

  s = D.slide(
    'Text left',
    'You see a cup. The robot gets distances',
    [
      'You look at the table and see a cup at once.',
      'A **depth camera** measures one distance for every pixel. The robot gets a table of numbers.',
      'On the right you can read a small part of it. Somewhere in these numbers there is a cup. **Which numbers belong to it?**',
      'You cannot answer by the size of the number alone: near the bottom, cup and table are equally far away.',
    ],
    `THE NUMBERS (3 min)
Give the class one minute with the table of numbers. Who can draw a line around the cup? The upper part is easy: 88 next to 103. At the bottom it is hard: the cup stands on the table, so the distances meet (89 and 89).

This is the first question of today: how does a robot see that a cup is one thing?

The picture is our own simulation, a camera with 640 x 480 pixels, about one metre away. Only every ninth pixel is written down.

Ask: "Why do the numbers of the table become smaller from top to bottom?" The lower rows look at the near side of the table.`,
  );
  await fig(s, A + 'D1_part1_topic0_numbers.jpg', 'Left: a red cup on a table, with a frame around it. Right: the distances in this frame in centimetres, 83 to 91 on the cup and 89 to 105 on the table', {
    key: 'Where the number jumps, one thing ends and another begins. But not everywhere.',
    src: 'Own simulation (MuJoCo): camera with 640 × 480 pixels',
  });

  s = D.slide(
    'Text top',
    'From a picture to a place for the hand',
    ['A camera answers in **pixels**. An arm asks for a **place** in metres, seen from its own base. These steps lie between the two.'],
    `THE CHAIN OF THIS LECTURE (3 min)
Read the chain from left to right with the cup as the example.

PICTURE: 640 by 480 distances.
POINTS: each pixel with a distance becomes a point in space, in metres, seen from the camera.
THE CUP: some thousands of these points belong to the cup, all others do not.
THE PLACE: the camera knows where the cup is, seen from the camera. The arm needs it seen from its base.
THE GRASP: part 2 of this lecture.

HOW THE ERRORS ADD: in B2.4 we saw that independent errors add like the sides of a right triangle. If typical errors are 5 mm for the camera, 5 mm for the calibration and 1 mm for the arm, the sum is typically about 7 mm (the root of 51). If these numbers are limits that are never passed, the worst case is 11 mm. A gripper that opens 85 mm has 9 mm of room on each side of a can (67 mm), but only 2.5 mm on each side of a cup (80 mm). So the can works with 7 mm, and the cup needs a better place or another grasp, for example at its thin rim (part 2).

Ask: "Which arrow would you give to a neural network?" The usual answer today is the second one: which points are the cup. The others are geometry. In D2 and D3 we meet systems that learn everything in one step, from the pixel to the finger.`,
  );
  {
    const L = [
      ['Picture', '640 × 480 distances', X.G, md.MdGridOn, 'A3.2, C3.1'],
      ['Points', 'the same numbers as places in space', X.S, md.MdScatterPlot, 'D1.1'],
      ['The cup', 'only the points that belong to it', X.T, md.MdLocalCafe, 'D1.1, D1.6'],
      ['Its place', 'position and turn, seen from the base', X.A, md.MdPlace, 'D1.4, D1.5'],
      ['The grasp', 'where the fingers go', X.OK, md.MdBackHand, 'Part 2'],
    ];
    for (const [i, r] of L.entries()) {
      const x = 0.6 + i * 2.49;
      D.card(s, x, 2.6, 2.17, 2.95);
      D.dot(s, x + 0.635, 2.8, 0.9, r[2], '');
      await D.icon(s, r[3], x + 0.8, 2.965, 0.57, 'FFFFFF', r[0]);
      D.txt(s, r[0], { x: x + 0.1, y: 3.8, w: 1.97, h: 0.4, fontSize: 19, bold: true, align: 'center' });
      D.txt(s, r[1], { x: x + 0.12, y: 4.2, w: 1.93, h: 0.8, fontSize: 15, align: 'center', color: X.G });
      D.txt(s, r[4], { x: x + 0.1, y: 5.12, w: 1.97, h: 0.3, fontSize: 14, bold: true, color: r[2], align: 'center' });
      if (i < 4) D.line(s, x + 2.19, 4.05, x + 2.47, 4.05, { color: X.INK, w: 2.25, arrow: true });
    }
  }
  D.txt(s, 'Every step adds a small error. A gripper that opens 85 mm forgives 9 mm at a can (67 mm wide), but only 2.5 mm at a cup (80 mm).', { x: 0.6, y: 5.8, w: 12.1, h: 0.7, fontSize: 18 });
  src(s, 'Opening of the gripper: ' + cites('robotiq_manual'));

  // ════════════════════════════════════════════════ D1.1
  D.section('D1.1 From depth picture to object', 'D1.1');
  s = opener(
    'D1.1',
    'Every pixel is a place',
    ['A depth picture is already a small world made of points. We throw away the points of the table, and we sort the rest.'],
    'About 50 minutes',
    `TOPIC OPENER (1 min)
The animation shows one single depth picture from many sides. While the view moves, one sees what the camera could not see: behind every object there is a hole.

Ask: "What is the largest object in this picture?" The table. About 79% of all points lie on it, and it is exactly what we do not want to grasp. So we look for the table first and take it away. A big flat thing is much easier to find than a cup.`,
  );
  await D.fit(s, G + 'D1_part1_slide04_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: the point cloud of a breakfast table swings slowly from side to side');

  s = D.slide(
    'Text left',
    'From pixel to point',
    [
      'Each pixel looks in its own **direction**. The camera adds a **distance**. Direction and distance together are a point in space.',
      'In the animation the orange line reads the picture row by row. Each pixel becomes one point.',
      'All the points together are called a **point cloud**. A picture with 640 × 480 pixels gives up to 307,200 points.',
      'The cloud can be turned and looked at from any side. The picture could not.',
    ],
    `FROM PIXEL TO POINT (2 min)
At the end there are 179,873 points. The other pixels saw the floor and the wall, and we left them out.

C3.1 has shown this step with a yellow cup. Here it is the beginning of a longer chain, so a short reminder is enough if the class knows C3.

Demonstration: close one eye and hold up your thumb. The thumb covers a person in the last row. The direction alone tells neither the size nor the place. As soon as you know the distance, both are clear.`,
  );
  await fig(s, G + 'D1_part1_slide05_topic1_lift.gif', 'Animation: a depth picture is read line by line and turns into points in space', { key: 'Direction + distance = a place in space', src: 'Own simulation (MuJoCo)' });

  s = D.slide(
    'Text left',
    'One pixel, calculated',
    [
      'Pixel column [[g|u]] = 480 reports [[s|Z]] = 0.90 m. Z is measured **straight ahead**, not along the slanted line.',
      'The middle of the picture is column [[g|u₀]] = 320. So the pixel is 160 columns to the right.',
      'The **focal length** [[g|f]] = 594 pixels belongs to the lens. It says: at a distance of 1 m, 594 pixels side by side cover 1 m.',
      'So 160 pixels cover 160/594 = 0.27 m at a distance of 1 m. At 0.90 m this is **24 cm**.',
      'Up and down works in the same way with the rows.',
    ],
    `THE CALCULATION (3 min)
Let the students do it with pencil and paper before you show the result.

ATTENTION, a classic mistake: Z is measured along the axis of the camera, it is not the length of the ray. Most depth cameras deliver Z. A LiDAR delivers the length of the ray. If you mix them up, a flat wall becomes a bowl.

WHERE THE NUMBER f COMES FROM: the maker measures it, and we can measure it again with a checkerboard (A3.5).

The program for all pixels at once is in C3.G1.`,
  );
  {
    // drawing: camera from above, axis, ray
    const x0 = 6.95, yA = 4.35, L = 4.35, up = (L * 160) / 594;
    D.card(s, 5.7, 1.35, 7.03, 4.15);
    D.txt(s, 'The camera from above, drawn to scale', { x: 5.95, y: 1.45, w: 5, h: 0.35, fontSize: 15, bold: true, color: X.G });
    D.line(s, x0, yA, x0 + 5.1, yA, { color: X.G, w: 1.5, dash: 'dash', arrow: true });
    D.line(s, x0, yA, x0 + L, yA - up, { color: X.A, w: 2.5 });
    box(s, 'camera', '', x0 - 1.05, yA - 0.35, 1.05, 0.7, X.S, { fs: 14 });
    D.line(s, x0 + L, yA, x0 + L, yA - up + 0.05, { color: X.INK, w: 1.75, arrow: true });
    D.dot(s, x0 + L - 0.1, yA - up - 0.1, 0.2, X.A, '');
    D.txt(s, 'X = 0.24 m', { x: x0 + L + 0.07, y: yA - up / 2 - 0.2, w: 1.3, h: 0.4, fontSize: 15, bold: true, color: X.A });
    D.txt(s, 'Z = 0.90 m', { x: x0 + 1.7, y: yA + 0.08, w: 1.8, h: 0.35, fontSize: 15, bold: true, color: X.S });
    D.txt(s, 'the pixel in column 480 looks along this line', { x: 7.2, y: 2.75, w: 3.0, h: 0.6, fontSize: 14, color: X.A });
    D.txt(s, 'straight ahead (column 320)', { x: x0 + 2.1, y: yA + 0.42, w: 3.2, h: 0.35, fontSize: 14, color: X.G, align: 'right' });
  }
  D.card(s, 5.7, 5.65, 7.03, 0.95);
  D.eq(s, 'D1_part1_new_point', 5.85, 5.65, { fs: 20, w: 6.75, h: 0.95 });

  s = D.slide(
    'Text left',
    'A camera sees only the front',
    [
      'From the place of the camera the cloud looks complete. From the side, the back of the cup is missing.',
      'The white patches on the table are **shadows of the view**. There is probably table, but it was not measured.',
      'The robot can look **again** from another place. It can **guess** the back from the front, because most cups are round. Or it **knows** the object and lays a model on the points (D1.5).',
    ],
    `ONLY THE FRONT (3 min)
Left: the cloud from the place of the camera. Right: exactly the same points, seen from up to 143 degrees to the side.

We see the inside of the cup and the outer front. The outer back is missing. A gripper that puts one finger behind the cup reaches into the unknown.

Ask: "Is the white patch behind the cup free?" We do not know. A careful planner treats unknown space as occupied (C4.1 does this with maps).

Demonstration: hold a book upright in front of you. Ask a student in the first row what is behind it.

A CAMERA ON THE HAND is practical here: the arm looks from a second place, and both clouds together show the back as well. For this the robot must know how the camera moved. That is D1.4.`,
  );
  await fig(s, G + 'D1_part1_slide06_topic1_half.gif', 'Animation: the point cloud of a cup from the camera and from the side, the back is missing', {
    key: 'Unknown is not the same as empty.',
    src: 'Own simulation (MuJoCo)',
  });

  s = D.slide(
    'Text left',
    'Fewer points, the same cup',
    [
      '180,000 points make the next steps slow, and neighbours tell nearly the same.',
      'So we cut space into small cubes, called **voxels**. All points in one cube are replaced by their mean.',
      'With cubes of 10 mm, 7% of the points are left. The cup is still a cup, but its handle becomes thin.',
      '**Rule of thumb:** the cube should be clearly smaller than the smallest detail that matters. For a handle of 10 mm, take 3 to 5 mm.',
    ],
    `THIN OUT (3 min)
Left the full cloud, right the same cloud with voxels of 10 mm. The numbers belong to the cloud in the file D1_part1_breakfast.pcd of the course, so everybody can count again: 179,873 points before, 49,500 with cubes of 5 mm, 13,412 with 10 mm, 3,498 with 20 mm. (A library that puts its first cube at another place gets slightly different numbers.)

TWO MORE ADVANTAGES. Near things have many points, far things few. The voxels thin out the dense places, so the density becomes more even. They cannot fill places where nothing was measured. And the mean of several noisy points of one smooth surface is less noisy than each of them (A3.3). If a cube contains an edge, the mean lies beside both surfaces.

Ask: "Voxel sounds like pixel. Why?" Volume element, picture element.

HOW IS IT PROGRAMMED? Divide each coordinate by the size of the cube and round down. These three whole numbers are the key of a dictionary. All points with the same key share a cube. The exercise of this week uses the same dictionary to find neighbours.`,
  );
  await D.fit(s, A + 'D1_part1_slide07_topic1_vox.jpg', 5.7, 1.35, 7.03, 3.1, 'The full point cloud next to the thinned cloud with cubes of 10 millimetres');
  [
    ['179,873', 'points in one picture', X.INK],
    ['49,500', 'with cubes of 5 mm', X.S],
    ['13,412', 'with cubes of 10 mm', X.T],
  ].forEach((r, i) => big(s, 5.7 + i * 2.4, 4.75, 2.23, r[0], r[1], r[2], 1.45));
  src(s, 'Own simulation (MuJoCo)', 5.7, 6.45, 7.03);

  s = D.slide(
    'Text left',
    'Guess the table, then vote',
    [
      'The table is a flat plane. How do we find it in a cloud that is full of other things?',
      'Take **three random points** that do not lie on one line. They define one plane. Count how many of all points are closer to it than 6 mm.',
      'Do this again with three other points, many times. Keep the plane with the most votes.',
      'The method is called **RANSAC**, short for random sample consensus.',
    ],
    `RANSAC (4 min)
Each round of the animation: three orange points, the violet plane through them, and in green the points that agree. Below, the best result so far. The numbers are calculated from our own cloud.

THE IDEA IN ONE SENTENCE: guess from as few points as possible, then let all the others vote.

THREE POINTS ON ONE LINE give no plane, because infinitely many planes contain a line. A program must throw such a guess away, otherwise it divides by zero.

The same recipe finds lines (two points), circles (three), or the movement of a camera (C3.7). It was published by Fischler and Bolles in 1981.

Ask: "What if there are two tables?" The first search finds the bigger one. Remove its points and search again.

Ask: "What if the biggest plane is not the table?" On a full table it can be the front of the cereal box. In our test with only 30% table points, that front had 29% of the votes. A program should therefore check that the plane is horizontal.`,
  );
  await fig(s, G + 'D1_part1_slide08_topic1_ransac.gif', 'Animation: three random points define a plane, the points that agree are counted, the best plane is kept', {
    key: 'A bad guess gets few votes. A good guess gets **79%** of the cloud.',
    src: cites('fischler1981') + '. Own simulation',
  });
  D.deeper(s, 'D1.G1', 'From guess to plane');

  s = D.slide(
    'Text left',
    'Why a vote is better than a mean',
    [
      'We could also lay one plane as close as possible to **all** points. This is a kind of mean, called least squares.',
      'But the cereal box has 15,000 points. They pull the plane up, and it ends up to 78 mm too high or too low.',
      'In a vote, a point far away from the plane counts nothing, however far away it is. The box can hardly change the winner.',
      'After the vote, the fit is useful again, now only through the points that agreed. It averages the noise of the three guessed points away.',
    ],
    `VOTE OR MEAN (3 min)
The picture shows the real cloud from the side. The grey block on the right is the front edge of the table.

Demonstration: ask for the mean income of the people in this room. Now a billionaire enters. The mean changes a lot, although nothing changed for the others. A vote about "how much do most people here earn" does not change.

THE NUMBERS: 300 searches with 50 guesses each. We compare the height of the found plane with the true table at its four corners. Mean over all points: tilted by 5.5 degrees, 78 mm wrong at the worst corner. Best guess of the vote: typically 3.7 mm. After the second fit, through the points that agreed: typically 0.24 mm, 9 of 10 below 0.33 mm.

HARDLY, NOT NEVER: the lowest points of the box are closer than 6 mm to the table and vote for it. Here this does not matter.

Points that do not fit are called outliers.`,
  );
  await fig(s, A + 'D1_part1_topic1_vote.png', 'The cloud from the side: the least squares plane is tilted by 5.5 degrees, the plane found by voting lies on the table', {
    key: 'First **vote**, then fit a plane to the points that **agreed**.',
    src: 'Own simulation: 300 searches with 50 guesses each',
  });

  s = D.slide(
    'Text left',
    'How often do we have to guess?',
    [
      'On our table 79% of all points are table. The chance that three random points **all** come from the table is 0.79 × 0.79 × 0.79, about **one half**.',
      'Even then a guess can be bad: if the three points lie close together, the noise tilts the plane.',
      'So we counted. After 10 guesses, 2 of 100 searches fail. After 20 guesses, 2 of 5,000.',
      'On a full table with 30% table points, 100 guesses still fail in 16 of 100 searches.',
    ],
    `THE NUMBER OF GUESSES (4 min)
The chart shows 5,000 searches for every point of the curves. A search fails if fewer than 90% of the true table points lie on its best plane.

THE FORMULA from school: call the share of table points w. Chance that all three points are table: w to the power of 3. Chance that n guesses are all bad: (1 - w³) to the power of n. For w = 0.79 it promises that 10 guesses fail in 1 of 1,000 cases. We counted 2 of 100. The formula is too optimistic, because only about two thirds of the guesses with three table points are really good. (Now and then a guess with a point just beside the table is good as well: 66 of 20,000.) So three table points are the usual way to a good guess, but they do not guarantee it. D1.G1 has the comparison. A simple rule: take twice as many guesses as the formula says.

COST: a guess is one plane and one count. 300 guesses are done in a fraction of a second.

THE EXERCISE shows it too: with 1 guess 36% of 1,000 runs clear the whole table, with 3 guesses 69%, with 10 guesses 92%. With 50 it is only 74%, because a very thin thing lies on that table. Its slide explains this.

A SHORTCUT: if the camera hangs still and the table is horizontal, the direction of the plane is known. Then one single point is enough for a guess.`,
  );
  {
    const n = [1, 3, 5, 10, 15, 20, 30, 50, 100];
    lines(
      s, n,
      [['79% table', n.map((k) => f1(M.ransac['0.79']['fail_' + k])), 's'], ['50% table', n.map((k) => f1(M.ransac['0.5']['fail_' + k])), 't'], ['30% table', n.map((k) => f1(M.ransac['0.3']['fail_' + k])), 'a']],
      5.7, 1.35, 7.03, 4.1,
      { title: 'Searches that fail, in percent', xt: 'Number of guesses', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 100, unit: 25, alt: 'Line chart: share of failed searches against the number of guesses for a table that fills 79, 50 and 30 percent of the cloud' },
    );
  }
  D.card(s, 5.7, 5.55, 7.03, 0.9);
  D.eq(s, 'D1_part1_new_chance', 5.9, 5.55, { fs: 22, w: 6.6, h: 0.9 });
  src(s, 'Own simulation: 5,000 searches for each number of guesses', 5.7, 6.52, 7.03);
  D.deeper(s, 'D1.G1', 'From guess to plane');

  s = D.slide(
    'Text left',
    'Take the table away, islands remain',
    [
      'Without the table, the things stand like islands in the sea. Now we walk around on each island.',
      'Start at any point. Collect all neighbours closer than 9 mm, then their neighbours, and so on. When no new point comes, the island is complete.',
      'Then start again at a point that is left over.',
      'With 9 mm we get seven large groups for seven things, and one small piece of a handle. With 70 mm the cereal box and the white cup become one.',
    ],
    `ISLANDS (3 min)
View from above. Left with 9 mm, right with 70 mm. Each colour is one group. The small grey spot on the left is a group of its own, too: a piece of the handle of the white cup, seen past the cereal box. It has 66 points, the white cup has 2,093. A program can throw such small pieces away or ask what they belong to.

The method is called Euclidean clustering. In a painting program it is the paint bucket.

Demonstration with the class: "All students who can touch a neighbour's shoulder belong to the same island." Count the islands. Then allow a stretched arm. The islands grow together, although all students stayed where they are.

WHY 70 MM? The smallest distance between two things on this table is 67 mm. Below that nothing can merge.`,
  );
  await fig(s, G + 'D1_part1_topic1_groups.gif', 'Animation from above: groups grow from neighbour to neighbour, with 9 millimetres seven large groups and one small piece, with 70 millimetres six groups', {
    key: 'One thing = all points that you can reach in **small steps**.',
    src: 'Own simulation (MuJoCo)',
  });
  D.deeper(s, 'D1.G2', 'Normals, groups, boxes');

  s = D.slide(
    'Text left',
    'How big should the step be?',
    [
      'We tried 80 other tables, with the same seven things at random places, all of them visible.',
      'Steps that are **too small** break things apart. The camera sees the inside and the outside of a cup, but not what connects them.',
      'Steps that are **too big** join neighbours.',
      'On these tables 25 mm was best: on 78 of 80 each thing is exactly one group. With 9 mm it was 54 of 80.',
      'If two things **touch**, no step is right.',
    ],
    `THE STEP (3 min)
Each point of the curve is the share of 80 random tables on which all seven things are found, each as exactly one group. A second group counts if it has more than 3% of the points of a thing. Of 100 random tables we used the 80 on which all seven things can be seen. The other 20 were left out, because a hidden thing cannot be found.

On our breakfast table 9 mm looks good. But the grey piece of the handle has a little more than 3% of the points of the white cup, so by the strict rule of this chart even this table does not count as right. On other tables a third of the searches break a thing into pieces. This is why one good-looking run proves little.

Ask: "What decides which step is best?" The gaps between the things, and the gaps inside a thing. On these tables the nearest two things are typically 57 mm apart.

IN THE EXERCISE two cubes stand 12 mm apart. There a step of 25 mm would be wrong.`,
  );
  {
    const g = [2, 3, 4, 5, 7, 9, 12, 15, 20, 25, 30, 40, 50];
    lines(s, g, [['tables with seven correct groups', g.map((k) => Math.round(M.groups.shares[k].right)), 's']], 5.7, 1.35, 7.03, 4.2, {
      title: 'Tables on which each thing is exactly one group, in percent', xt: 'Step in millimetres', xu: 10, xf: '0', x0: 0, x1: 50, lo: 0, hi: 100, unit: 25,
      alt: 'Line chart: with steps of 2 to 9 millimetres things break apart, 25 millimetres is best with 98 percent, larger steps join neighbours',
    });
  }
  D.txt(s, '[[a|too small: things break]]', { x: 6.75, y: 5.6, w: 2.6, h: 0.35, fontSize: 15, bold: true });
  D.txt(s, '[[a|too big: neighbours join]]', { x: 10.0, y: 5.6, w: 2.7, h: 0.35, fontSize: 15, bold: true, align: 'right' });
  src(s, 'Own simulation: 80 of 100 random tables. Pieces with up to 3% of a thing are ignored', 5.7, 6.3, 7.03);
  D.deeper(s, 'D1.G2', 'Normals, groups, boxes');

  s = D.slide(
    'Text left',
    'A box around each group',
    [
      'For each group we keep a few numbers: the middle, the length, the width, the height, and how the box is turned.',
      '15,188 points of the cereal box become one small line in a table. On this picture the box is right within 2 mm.',
      'But look at the orange. It is 72 mm wide, and the box says 53. The camera has seen only its front half.',
      'The cup is 80 mm wide, and 121 mm long with its handle. A gripper that opens 85 mm must take it **across** the handle.',
    ],
    `BOXES (3 min)
The boxes are calculated from our own noisy cloud and drawn into the picture. To measure the box and nothing else, we gave each box exactly the points of its thing, as the simulator knows them. With the groups of the slides before, small pieces can be missing.

HOW IS THE DIRECTION FOUND? Look at the group from above and ask: in which direction is it longest? This is principal component analysis. D1.G2 shows it.

HOW GOOD IS IT ON OTHER TABLES? On 100 random tables the length of the cereal box was typically 3 mm too long, its width 8 mm too large, in the worst case 15 mm. The direction is then a little wrong.

A ROUND CAN has no longest direction. The method still reports one, and it is noise. For the fingers it does not matter, all directions are equally good.

Ask: "How can the robot find out that the orange is 72 mm wide?" The height is right: 72 mm. If we assume "as deep as it is high", we are done. Or we look a second time from behind.`,
  );
  await D.fit(s, A + 'D1_part1_slide11_topic1_boxes.jpg', 5.7, 1.35, 7.03, 2.95, 'Breakfast table with a coloured box around each of the seven things');
  D.table(
    s,
    [
      ['In millimetres', 'Measured box', 'Truth'],
      ['Cereal box', '159 × 56 × 251', '160 × 56 × 250'],
      ['Can', '65 × 64 × 121', '67 × 67 × 120'],
      ['Orange', '68 × **53** × 72', '72 × 72 × 72'],
      ['Red cup with handle', '112 × 76 × 91', '121 × 80 × 90'],
    ],
    { x: 5.7, y: 4.45, w: 7.03, colW: [2.6, 2.3, 2.13], fs: 14.5, rowH: [0.38, 0.4, 0.4, 0.4, 0.4] },
  );
  src(s, 'Own simulation (MuJoCo). The points of each thing are taken from the simulator', 5.7, 6.55, 7.03);
  D.deeper(s, 'D1.G2', 'Normals, groups, boxes');

  s = D.slide(
    'Text left',
    'The middle of the points is not the middle',
    [
      'Where should a suction cup touch the can? In the middle, one would say.',
      'If we take the mean of all points, we land **21 mm** beside it. Most points lie on the front, because the camera looks from the front.',
      'The middle of the **box** is better: 3 mm for the can, 10 mm for the orange.',
      'Even better for a grasp from above: use only the **highest** points. The camera sees the top well.',
    ],
    `THE MIDDLE (3 min)
Two things from above, with the real points of our cloud. The camera stands below the picture.

THE SAME MISTAKE IS BUILT INTO THE EXERCISE of this week. As delivered, the arm touches the mean of all points. The ball is touched 19 mm beside its middle, and the suction cup loses it. Experiment 3 has a better way: use only the points near the top.

ON 100 RANDOM TABLES: the mean lies typically 20 mm beside the middle of the can, 19 mm for the orange, 29 mm for the cereal box. The middle of the box: 3, 11 and 5 mm. For the cup the box is worse than for the others (14 mm), because the handle makes it longer on one side.

Ask: "What would you take for the cup?" The rim is a circle. Its middle is the middle of the cup. We use this at the end of D1.6.`,
  );
  await fig(s, A + 'D1_part1_topic1_middle.png', 'The can and the orange from above: the mean of the points lies 21 and 18 millimetres in front of the true middle, the middle of the box 3 and 10 millimetres', {
    key: 'A mean over what you **see** is not a mean over what **is there**.',
    src: 'Own simulation (MuJoCo)',
  });

  s = D.slide(
    'Text right',
    'The whole method as a program',
    [
      'The free library **Open3D** has each step as one call. You choose the numbers:',
      '- how small is the smallest detail (3 mm)',
      '- how flat and how noisy is the table (6 mm)',
      '- how big are the gaps between things (9 mm)',
      '- how many points does a real thing have (300)',
      'No training is needed, and you can explain each mistake.',
      'The result: seven boxes for seven things.',
    ],
    `CODE (3 min)
Read the code line by line. The students know every step now.

segment_plane is RANSAC: distance, number of points per guess (3), number of guesses. It returns the plane and the list of the points that agree with it (the inliers). select_by_index with invert=True means "everybody except these".

cluster_dbscan returns one number per point: the number of its group, or -1 for "belongs to no group".

TESTED on 26 December 2026 with our breakfast cloud and Open3D 0.20: without the two tests in the loop the program finds nine or ten groups. The seven things are there. The others are the front edge of the table and one or two small pieces, for example a piece of the handle of the white cup. The two conditions in the loop remove them: too few points (tested first, because a box needs at least four points that do not lie in one plane), and below the table.

THE FILE D1_part1_breakfast.pcd is our own cloud. It is in the folder source/D1 of the course. Its zero point lies on the table, z points up, and lengths are in metres. With your own cloud, first measure where the table is: plane gives it.

THE BOXES OF OPEN3D may tilt in all directions. The cereal box comes out as about 26 × 18 × 6 cm, while our upright box of the slide before says 25 × 16 × 6 cm. For things that stand on a table, keep the box upright.

The exercise contains the same steps in plain Python, without any library.

THE STUDENTS WILL ASK: "Why should I learn this, if a network does it?" On a clean table it needs no training pictures. One needs it to check a network. And most systems mix both: the network finds the thing in the colour picture, geometry finds its size and its place. This comes in a moment.`,
  );
  D.code(
    s,
    `import numpy as np, open3d as o3d
file = "D1_part1_breakfast.pcd"
cloud = o3d.io.read_point_cloud(file)
cloud = cloud.voxel_down_sample(0.003)

# RANSAC: 6 mm, 3 points per guess, 50 guesses
plane, table = cloud.segment_plane(0.006, 3, 50)
things = cloud.select_by_index(table, invert=True)

# groups: step of 9 mm
label = np.array(things.cluster_dbscan(0.009, 10))

for k in range(label.max() + 1):
    mine = np.where(label == k)[0]
    if len(mine) < 300: continue         # a small piece
    thing = things.select_by_index(mine)
    box = thing.get_oriented_bounding_box()
    if box.center[2] < 0: continue       # below table
    print(box.center, box.extent)`,
    0.6, 1.35, 7.0, 5.15, 14,
  );
  src(s, cites('open3d', 'ester1996'));

  s = D.slide(
    'Text top',
    'Where the simple method ends',
    ['The method knows only distances. It has no idea what a cup is. So it fails where distances do not tell the story.'],
    `LIMITS (3 min)
Let the students guess the middle column first.

TWO THINGS TOUCH: the most important case. In a full drawer everything touches everything. Part 2 has a topic about it (D1.7).

FLYING POINTS: at the edge of an object, one pixel sees half the cup and half the wall. Many cameras report a mean: a point in the air between them. A curtain of such points can connect two groups.

GLASS: the infrared light of the camera goes through it or is mirrored away (A3.2). D1.7 comes back to it.

FLAT: a sheet of paper, a bank card. In the exercise the bank card is 4 mm thick and disappears at first.

A method without learning fails in a way that you can predict. A learned method fails in ways that you have to test for. The next slides use both.`,
  );
  D.table(
    s,
    [
      ['Situation', 'What happens', 'What helps'],
      ['**Two things touch each other**', 'They are one group', 'The colour picture, or push them apart'],
      ['**Flying points at edges**', 'A thin bridge connects two groups', 'Remove points that have few neighbours'],
      ['**Glass, mirrors, black plastic**', 'Holes, or points at a wrong place', 'Another sensor, or a trained network (D1.7)'],
      ['**Very flat things**', 'They vanish with the table', 'Look for them in the colour picture'],
      ['**No flat ground**', 'RANSAC finds some plane, but no table', 'A map of heights (C4.1)'],
    ],
    { x: 0.6, y: 2.35, w: 12.13, colW: [3.5, 4.1, 4.53], fs: 17, rowH: [0.45, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );

  s = D.slide(
    'Text top',
    'A network learns from examples',
    ['Some steps are hard to write as rules: which pixels look like a cup? For them we use a **neural network**. Its rule is found by a computer from many examples. D0 shows how. Today we only use the result.'],
    `WHAT A NETWORK IS (3 min)
The reader has not seen D0 yet. These sentences are enough for today.

A network is a long calculation with millions of adjustable numbers. At the beginning the numbers are random, and so are the answers. TRAINING means: show a picture, compare the answer with the right one, change all the numbers a little so that the answer becomes better, and repeat this millions of times. After that the numbers stay as they are.

THE SCORE: with each answer the network gives a number between 0 and 1. A higher score means a better match with what it has seen. It is not a probability that the answer is right (C3.5 has measured this).

A MASK is the answer that we need today: the list of all pixels that belong to one thing.

Ask: "What will the network do with a thing that was in no example?" It still gives an answer. We come back to this in D1.6.

C3.5 has explained detectors in more detail.`,
  );
  {
    const y = 2.75;
    D.txt(s, 'Training, done once by the maker', { x: 0.6, y: y - 0.05, w: 6, h: 0.35, fontSize: 16, bold: true, color: X.T });
    box(s, 'pictures', 'with the right answers', 0.6, y + 0.4, 2.6, 1.0, X.G, { fs: 17, fs2: 14 });
    D.line(s, 3.25, y + 0.9, 3.95, y + 0.9, { color: X.INK, w: 2.25, arrow: true });
    box(s, 'network', 'millions of numbers', 4.0, y + 0.4, 2.7, 1.0, X.T, { fs: 17, fs2: 14 });
    D.line(s, 6.75, y + 0.9, 7.45, y + 0.9, { color: X.INK, w: 2.25, arrow: true });
    box(s, 'answer', 'right or wrong?', 7.5, y + 0.4, 2.6, 1.0, X.G, { fs: 17, fs2: 14 });
    D.txt(s, 'If wrong: change the numbers a little, and try the next picture.', { x: 10.3, y: y + 0.4, w: 2.43, h: 1.0, fontSize: 15, valign: 'middle', color: X.T });
    const z = 4.75;
    D.txt(s, 'Use, on your robot', { x: 0.6, y: z - 0.05, w: 6, h: 0.35, fontSize: 16, bold: true, color: X.S });
    box(s, 'your picture', '', 0.6, z + 0.4, 2.6, 1.0, X.G, { fs: 17 });
    D.line(s, 3.25, z + 0.9, 3.95, z + 0.9, { color: X.INK, w: 2.25, arrow: true });
    box(s, 'network', 'the numbers stay fixed', 4.0, z + 0.4, 2.7, 1.0, X.T, { fs: 17, fs2: 14 });
    D.line(s, 6.75, z + 0.9, 7.45, z + 0.9, { color: X.INK, w: 2.25, arrow: true });
    box(s, 'mask + score', '“these pixels, 0.57”', 7.5, z + 0.4, 2.6, 1.0, X.S, { fs: 17, fs2: 14 });
    D.txt(s, '**Mask:** all pixels of one thing. **Score:** how well it matches, 0 to 1.', { x: 10.3, y: z + 0.4, w: 2.43, h: 1.05, fontSize: 15, valign: 'middle' });
  }

  s = D.slide(
    'Text left',
    'A network cuts, geometry measures',
    [
      'The network looks at the **colour picture** and marks all pixels of the cup: the mask.',
      'The rest we know already. Each pixel of the mask has a distance, so about 3,700 pixels become 3,700 points.',
      'Now two things may touch each other, if they look different.',
      'The network says **which** pixels. The depth camera says **where** they are.',
    ],
    `MASK TO POINTS (3 min)
Left: the picture with the mask of the red cup. Right: the points of exactly these pixels, seen from another side.

THIS MASK comes from the simulator, which knows the truth. In D1.6 a real network makes the mask from the words "a red cup", and we compare: on this table 98% of the pixels are the same.

WHY IN THE COLOUR PICTURE? Large networks for pictures are trained on colour photographs: SAM 3, for example, on millions of them. Point clouds with labels are much rarer.

There are also networks that read the points directly. D1.G3 shows the first famous one, PointNet.`,
  );
  await D.fit(s, A + 'D1_part1_slide14_topic1_mask.jpg', 5.7, 1.35, 7.03, 3.0, 'The mask of the red cup in the picture, and the points that belong to it');
  [
    ['1', 'Network: mark the pixels', X.T],
    ['2', 'Camera: add the distances', X.S],
    ['3', 'Geometry: middle, size, turn', X.OK],
  ].forEach((r, i) => {
    const x = 5.7 + i * 2.4;
    D.card(s, x, 4.75, 2.23, 1.6);
    D.dot(s, x + 0.815, 4.88, 0.6, r[2], r[0], { fs: 19 });
    D.txt(s, r[1], { x: x + 0.12, y: 5.55, w: 1.99, h: 0.7, fontSize: 15, align: 'center' });
  });
  src(s, 'Own simulation. The mask comes from the simulator', 5.7, 6.45, 7.03);
  D.deeper(s, 'D1.G3', 'Networks that read points');

  s = D.slide(
    'Text left',
    'Two pixels too many',
    [
      'A mask is never perfect. Suppose that it is two pixels too large all around.',
      'This looks harmless. But the extra pixels see the **table behind** the cup. Now 13% of the points are wrong.',
      'The “cup” grows from 106 to 233 mm, and its middle moves by 11 mm.',
      'The answer: make the mask a little **smaller** before you use it. If the true mask loses 2 pixels all around, the middle moves by only 2 mm.',
    ],
    `THE EDGE OF THE MASK (3 min)
Measured with our cup: 3,665 pixels in the true mask, 4,218 in the mask that is 2 pixels larger.

The middle here is the mean of the points. The median moves less, 7 mm instead of 11, because a few crazy values cannot move it much. With both, the smaller mask is better.

In image processing, making a mask smaller is called erosion.

TESTED WITH THE MASKS OF A REAL NETWORK (SAM 2.1, D1.6) on 38 tables, 1280 × 960 pixels: typically only 0.4% of the pixels are wrong, at most 1.4%. Used as they are, they move the mean by 0.5 mm in the typical case, but by 10 mm on the worst table. Two pixels smaller: typically 1.8 mm, never more than 3.7 mm. So the smaller mask makes the typical case a little worse, and the worst case much better. (On 6 of the 38 tables, among them the worst one, the smaller mask gave the better middle.) Some wrong pixels can stay: on 7 tables a few pixels were still not the cup, at most 0.7%.

Ask: "And if a wall stands two metres behind the cup?" Then the wrong points are two metres away, and the "cup" is two metres long. The effect grows with the distance to the background.

The next question: we know the place of the cup, seen from the camera. The arm needs it seen from its base.`,
  );
  await fig(s, A + 'D1_part1_topic1_mask2.jpg', 'Left: the mask of the cup with a border that is two pixels wide. Right: from the side, the border pixels lie on the table far behind the cup', {
    key: 'Shrink the mask by 2 pixels. Then hardly any table is left in it.',
    src: 'Own simulation: 640 × 480 pixels, cup about 85 cm away. Mask from the simulator, then made larger',
  });

  // ════════════════════════════════════════════════ D1.4
  D.section('D1.4 Hand-eye calibration', 'D1.4');
  s = opener(
    'D1.4',
    'Where is my own eye?',
    ['The camera sees the cup well. The arm moves well. And still the hand arrives beside the cup, because the place of the camera on the hand was not measured.'],
    'About 30 minutes',
    `TOPIC OPENER (1 min)
The arm moves its camera in a circle around a checkerboard and always looks at it. In this way a robot measures how its own camera is mounted.

Demonstration: close one eye, stretch out both arms, and bring the tips of two pencils together. You can do it because you have learned, since you were a baby, where your eyes are relative to your hands.

Calibration means: measure once what stays the same, and use it from then on (A3.5).`,
  );
  await D.fit(s, G + 'D1_part1_slide16_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot arm moves its camera in a circle around a checkerboard');

  s = D.slide(
    'Text top',
    'On the hand or beside the robot?',
    ['There are two usual places for a camera. In both cases one thing is unknown: how the camera sits on the **hand**, or how it stands beside the **base**.'],
    `TWO PLACES (3 min)
Technical terms for reading papers: camera on the hand = eye-in-hand, camera beside the robot = eye-to-hand.

ON THE HAND: the robot can come closer and walk around the object to see its back. When the fingers are very close to the thing, the camera is too close as well: depth cameras have a smallest distance (A3.2), and the last centimetres are done without seeing.

BESIDE THE ROBOT: always the same view, and the picture can be taken while the arm still works on the previous part. But the arm often covers the view.

Ask: "Your robot packs parcels, one every four seconds. Where do you put the camera?" Fixed, above the box: the picture is taken while the arm is away.
Ask: "Your robot screws lamps into ceilings." On the hand. A fixed camera would have to hang in every room.

The mathematics is the same for both. We continue with the camera on the hand.`,
  );
  await D.fit(s, A + 'D1_part1_slide17_topic4_two.jpg', 0.6, 2.35, 6.6, 3.0, 'Left: camera on the hand of the arm. Right: camera on a stand beside the arm');
  D.txt(s, 'on the hand', { x: 0.6, y: 5.35, w: 3.2, h: 0.4, fontSize: 17, bold: true, align: 'center', color: X.S });
  D.txt(s, 'beside the robot', { x: 4.0, y: 5.35, w: 3.2, h: 0.4, fontSize: 17, bold: true, align: 'center', color: X.T });
  D.table(
    s,
    [
      ['', 'On the hand', 'Beside the robot'],
      ['**View**', 'goes close, from all sides', 'always the same'],
      ['**Speed**', 'the arm must stop and look', 'looks while the arm works'],
      ['**Problem**', 'too close at the end', 'the arm hides the thing'],
    ],
    { x: 7.45, y: 2.45, w: 5.28, colW: [1.28, 2.0, 2.0], fs: 15.5, rowH: [0.45, 0.8, 0.8, 0.8] },
  );
  D.txt(s, 'In both cases one bump or one screw that is turned later makes the old result worthless.', { x: 0.6, y: 5.98, w: 12.1, h: 0.5, fontSize: 18, bold: true });
  src(s, 'Arm: UR5e model, ' + cites('menagerie'));

  s = D.slide(
    'Text left',
    'One unknown in the chain',
    [
      'Where is the cup, seen from the base? The answer is a chain of three links (A2.1).',
      '[[k|Base to hand]] is known. The arm measures its joint angles.',
      '[[s|Camera to cup]] is known. Picture and depth tell the place (D1.1). A model can add the turn (D1.5).',
      '[[a|Hand to camera]] is unknown. We call it [[a|X]]. It has six numbers: three for the shift, three for the turn.',
      'A ruler is not enough. The point where the camera “sees from” is inside its housing, and half a degree cannot be seen by eye.',
    ],
    `THE CHAIN (4 min)
Read the equation from left to right, always together with the picture: from the base to the hand (green, dashed), from the hand to the camera (orange, short), from the camera to the cup (teal, dashed). Multiplying transformations is walking along the arrows. T with "base" above and "cup" below is read as in A2.1: the cup, seen from the base.

X IS SMALL BUT IMPORTANT. In our picture the camera sits 8 cm beside the middle of the hand, and it is tilted by 14 degrees.

A DRAWING of the camera holder gives a good first guess. Whether it is enough depends on the job: for a suction cup on a parcel often yes, for a plug that goes into a socket no.

Ask: "Which link changes when the arm moves?" Green changes, teal changes, orange never does. The method uses this: many different positions, and one thing that always stays the same.

A useful test against wrong directions: put in "no shift, no turn" for X, and see whether the error is about as large as the holder.`,
  );
  await D.fit(s, A + 'D1_part1_slide18_topic4_chain.jpg', 5.7, 1.35, 7.03, 4.2, 'Robot arm with a camera on its hand and a cup: the arm knows the hand, the picture tells the cup, the link X is unknown');
  D.card(s, 5.7, 5.68, 7.03, 0.92);
  D.eq(s, 'D1_part1_new_chain', 5.9, 5.68, { fs: 25, w: 6.6, h: 0.92 });

  s = D.slide(
    'Text left',
    'One degree is nine millimetres',
    [
      'A camera that sits 2 mm too far left makes every grasp 2 mm wrong. That is easy to live with.',
      'A camera that is **turned to the side** by one degree is worse. The error grows with the distance: 9 mm at half a metre, 17 mm at one metre.',
      'It does not show in the picture. The cloud looks right, the groups are right. Only the hand arrives beside the cup.',
      'In the exercise you can give the program a wrong camera angle and watch the arm miss.',
    ],
    `WHY THE TURN MATTERS (2 min)
500 mm times the tangent of 1 degree = 8.7 mm. At 1 metre 17.5 mm. This holds for a thing near the middle of the picture and a camera that is turned to the side, up or down. A camera that is turned about its own viewing axis moves things near the middle of the picture only a little, but things at the edge more.

Demonstration: point with your stretched arm at a small thing on a wall 10 m away. Turn your wrist by 3 degrees, which you hardly see. At the wall this is half a metre.

RULE OF THUMB: at 60 cm, one degree is 1 cm. (Exactly 10.5 mm.)

Ask: "How could the robot notice by itself that its calibration is wrong?" It touches a known point once per shift. It compares the place where it closed the gripper with the place where the cup really was. It watches its own hand in the picture.

LINK TO LEARNING: a system that learns from the pixel to the finger learns the mounting of the camera as well. If the camera is bumped, the learned skill suffers too (D2).`,
  );
  {
    const d = [0, 0.2, 0.4, 0.6, 0.8, 1.0],
      f = (a) => d.map((q) => f1(1000 * q * Math.tan((a * Math.PI) / 180)));
    lines(s, d, [['0.5 degrees', f(0.5), 'k'], ['1 degree', f(1), 'p'], ['2 degrees', f(2), 'a']], 5.7, 1.35, 7.03, 4.0, {
      title: 'How far the hand misses, in millimetres', xt: 'Distance from the camera to the cup (m)', xu: 0.2, xf: '0.0', x0: 0, x1: 1, lo: 0, hi: 40, unit: 10,
      alt: 'Line chart: the miss grows with the distance; at one metre 9 millimetres for half a degree, 17 for one degree, 35 for two degrees',
    });
  }
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.eq(s, 'D1_part1_new_deg', 5.9, 5.5, { fs: 24, w: 6.6, h: 1.0 });

  s = D.slide(
    'Text left',
    'Look at one thing from many sides',
    [
      'Put a **checkerboard** on the table and do not touch it again. The arm moves the camera to different places and takes a picture at each of them.',
      'The size of the squares is known. So the computer can calculate from each picture where the board is, seen from the camera.',
      'In this run the mounting is known to 5 mm after 3 pictures, and to 0.6 mm after 12.',
    ],
    `THE METHOD (3 min)
Left: the arm in twelve different poses. Right: what the camera sees. Below: how well the mounting is known after so many pictures. Each number is the middle value of 25 repetitions with random noise for these twelve places. We chose the noise: 0.3 pixels for the corners, 0.2 mm and 0.02 degrees for the arm.

WHY A CHECKERBOARD? Its corners can be found to a fraction of a pixel, and its size is known (A3.5). In practice people often use a board with small codes in it, so that a part of the board is enough.

Ask: "What if the board is printed on paper and bends?" Then it is not flat, and the results are wrong in a way that the program does not report. Glue it on glass or on an aluminium plate.

For a camera beside the robot, exchange the roles: the arm holds the board, and the camera stands still.`,
  );
  await fig(s, G + 'D1_part1_slide20_topic4_he.gif', 'Animation: the arm looks at a checkerboard from twelve places, the error of the calibration shrinks', {
    key: 'The arm moves. The board and the mounting stay the same.',
    src: 'Own simulation with random noise. Method: ' + cites('park1994'),
  });

  s = D.slide(
    'Text top',
    'The board did not move',
    ['We do not know where the board lies. But we know that it lies still. So the chain base – hand – camera – board must end at the **same place** for every picture.'],
    `THE IDEA BEHIND THE CALCULATION (3 min)
Go through the drawing. H is where the hand was, known from the joint angles. C is where the board was, seen from the camera, known from the picture. Both change from picture to picture. X is the mounting. It is the same in all rows.

If we guess X wrongly, the three chains end at three different places. The computer looks for the X for which all chains end at the same place, as well as the noise allows.

This is the same idea as in A3.5: change something, look at what should have stayed the same, and correct the numbers until it does.

Let two students play it: one is the arm, one is the camera and says "the board is two steps in front of me". A third one writes down where the board should be.

The equation is solved in D1.G4.`,
  );
  {
    [1, 2, 3].forEach((n, i) => {
      const y = 2.45 + i * 0.98;
      D.txt(s, 'Picture ' + n, { x: 0.6, y, w: 1.4, h: 0.78, fontSize: 17, bold: true, valign: 'middle' });
      box(s, 'base', '', 2.05, y, 1.25, 0.78, X.INK, { fs: 16 });
      D.line(s, 3.35, y + 0.39, 5.05, y + 0.39, { color: X.OK, w: 3, arrow: true });
      D.txt(s, `[[k|H${'₁₂₃'[i]}: known]]`, { x: 3.3, y: y - 0.02, w: 1.75, h: 0.36, fontSize: 14, bold: true, align: 'center' });
      box(s, 'hand', '', 5.1, y, 1.25, 0.78, X.OK, { fs: 16 });
      D.line(s, 6.4, y + 0.39, 7.6, y + 0.39, { color: X.A, w: 4, arrow: true });
      D.txt(s, '[[a|X = ?]]', { x: 6.35, y: y - 0.02, w: 1.25, h: 0.36, fontSize: 15, bold: true, align: 'center' });
      box(s, 'camera', '', 7.65, y, 1.3, 0.78, X.S, { fs: 16 });
      D.line(s, 9.0, y + 0.39, 10.7, y + 0.39, { color: X.S, w: 3, arrow: true });
      D.txt(s, `[[s|C${'₁₂₃'[i]}: known]]`, { x: 8.95, y: y - 0.02, w: 1.75, h: 0.36, fontSize: 14, bold: true, align: 'center' });
    });
    box(s, 'board', 'one place', 10.75, 2.45, 1.98, 2.74, X.T, { fs: 20, fs2: 15 });
  }
  D.card(s, 0.6, 5.45, 12.13, 1.05);
  D.eq(s, 'D1_part1_new_stay', 0.8, 5.45, { fs: 28, w: 11.7, h: 1.05 });
  D.deeper(s, 'D1.G4', 'The equation AX = XB');

  s = D.slide(
    'Text top',
    'Which movements help? Predict first',
    ['You take twelve pictures of the board. Between the pictures the arm moves in one of these three ways. **Which one tells you how the camera is turned and where it sits?**'],
    `PREDICT (2 min)
Let the class vote before you go on.

Demonstration with a phone: switch on the camera, hold the phone in front of you and move it to the left without turning it. The picture moves to the right. Now imagine that the camera of the phone were mounted 5 cm higher. It would make exactly the same movement: 20 cm to the left with the phone are 20 cm to the left for every camera on it.

Second demonstration: put a finger on your nose and turn your head. An eye that sits far from the axis moves a lot. An eye on the axis only turns.

ATTENTION: shifts do show how the camera is TURNED. The question on the slide is about the whole mounting: turn and place.

The answer is on the next slide.`,
  );
  {
    const L = [
      ['Only shifts', 'The hand moves up, down, left and right. It never turns.', X.S, md.MdOpenWith],
      ['Turns about one axis', 'The wrist spins above the board, like a lid on a jar.', X.T, md.MdRotateRight],
      ['Turns about many axes', 'The hand tilts to all sides and looks from different directions.', X.A, md.Md3DRotation || md.Md3dRotation],
    ];
    for (const [i, r] of L.entries()) {
      const x = 0.6 + i * 4.12;
      D.card(s, x, 2.6, 3.89, 3.7);
      D.dot(s, x + 1.445, 2.9, 1.0, r[2], '');
      await D.icon(s, r[3], x + 1.62, 3.075, 0.65, 'FFFFFF', r[0]);
      D.txt(s, String.fromCharCode(65 + i) + '  ' + r[0], { x: x + 0.2, y: 4.1, w: 3.5, h: 0.5, fontSize: 20, bold: true, align: 'center' });
      D.txt(s, r[1], { x: x + 0.3, y: 4.7, w: 3.3, h: 1.3, fontSize: 17, align: 'center', color: X.G });
    }
  }

  s = D.slide(
    'Text top',
    'Turn the wrist about different axes',
    ['We simulated each case 200 times with 12 pictures. If the hand only shifts, the camera makes the **same** shift, wherever it sits on the hand. Only turning shows where it sits.'],
    `RESULT (3 min)
ONLY SHIFTS: 0 of 200 results were within 5 mm. The calculated place was typically 52 METRES away. The program divides noise by almost nothing. The reason: without a turn, each place on the hand makes the same movement in space. ATTENTION: the PICTURE can change differently. A camera that is nearer to the board sees a larger movement. But a board that lies a little higher would explain this just as well, and we do not know where the board lies.

WHAT SHIFTS DO SHOW: how the camera is turned. If the hand moves to the left and the board moves down in the picture, the camera is turned by 90 degrees. This needs shifts in different directions and a calculation of its own, which compares the arrows of the shifts. In our simulation it found the turn within 0.4 degrees in the typical case. The program of D1.G4 does not do this: it takes the turn only from turns, and with shifts only its turn was typically 126 degrees wrong. Where the camera sits stays unknown in both.

ONE AXIS: 0 of 200. Along the axis itself nothing changes: whether the camera sits high or low on the hand, it draws the same circle. Our method also loses the turn about this axis. Better methods find it, but the height stays unknown for all of them.

MANY AXES: 200 of 200 within 5 mm, typically 0.6 mm.

THE PROGRAM DOES NOT WARN YOU. It returns six numbers in all three cases. D1.G4 shows a number that a good program should check, the smallest singular value.

The rule for practice: tilt the hand by 20 to 35 degrees in different directions, and also turn it about the viewing axis.

LINK TO LEARNING: a thousand similar pictures can be worth less than ten different ones. This is also true for the training data of a network.`,
  );
  {
    const L = [
      ['A  Only shifts', '0 of 200', 'Where the camera sits stays unknown. The calculated place was typically 52 m away.', X.A],
      ['B  One axis', '0 of 200', 'The height of the camera along the axis stays unknown.', X.A],
      ['C  Many axes', '200 of 200', 'Typical error 0.6 mm.', X.OK],
    ];
    L.forEach((r, i) => {
      const x = 0.6 + i * 4.12;
      D.card(s, x, 2.55, 3.89, 3.0);
      D.txt(s, r[0], { x: x + 0.25, y: 2.7, w: 3.4, h: 0.45, fontSize: 20, bold: true });
      D.txt(s, r[1], { x: x + 0.25, y: 3.2, w: 3.4, h: 0.75, fontSize: 36, bold: true, color: r[3], valign: 'middle' });
      D.txt(s, 'results within 5 mm', { x: x + 0.25, y: 3.95, w: 3.4, h: 0.32, fontSize: 14, color: X.G });
      D.txt(s, r[2], { x: x + 0.25, y: 4.4, w: 3.45, h: 1.05, fontSize: 16 });
    });
  }
  D.txt(s, 'The program returned six numbers in **all** cases, without a warning.', { x: 0.6, y: 5.8, w: 12.1, h: 0.5, fontSize: 19 });
  src(s, 'Own simulation. At least two turns about axes that are not parallel: ' + cites('tsai1989', 'opencv_handeye'));
  D.deeper(s, 'D1.G4', 'The equation AX = XB');

  s = D.slide(
    'Text left',
    'How many pictures are enough?',
    [
      'Three pictures are the minimum. The result can be good by luck: half of the results are better than 1.9 mm, but 1 in 10 is worse than 5.8 mm.',
      'With 10 pictures from different directions, 9 of 10 results are better than 1.1 mm.',
      'From 20 to 30 pictures, little changes.',
      'The curves contain only random noise. Real errors are larger. The next slide shows why.',
    ],
    `HOW MANY (3 min)
The chart: 500 repetitions for every number of pictures, with random views. The lower curve is the typical result, the upper curve is the result that 9 of 10 repetitions reach.

3 pictures: typical 1.9 mm, 9 of 10 below 5.8 mm, the worst of 500 was 81 mm.
10 pictures: 0.6 mm and 1.1 mm.
20 pictures: 0.4 mm and 0.7 mm.

Why two curves? A typical value alone hides the bad days. Ask the students which curve a customer would like to see. The upper one.

In OpenCV the function is called calibrateHandEye. We used it in version 5.1. If your copy does not have it, the program in D1.G4 does the same.`,
  );
  {
    const k = [3, 4, 5, 6, 8, 10, 12, 15, 20, 30];
    lines(s, k, [['9 of 10 results are better than this', k.map((q) => +M.he.pictures[q].shift_mm[1].toFixed(2)), 'a'], ['typical result', k.map((q) => +M.he.pictures[q].shift_mm[0].toFixed(2)), 's']], 5.7, 1.35, 7.03, 4.05, {
      title: 'Error of the mounting in millimetres (simulation)', xt: 'Number of pictures', xu: 5, xf: '0', x0: 0, x1: 30, lo: 0, hi: 6, unit: 2,
      alt: 'Line chart: the error of the calibration falls from 5.8 millimetres with 3 pictures to 0.5 millimetres with 30 pictures',
    });
  }
  [['5.8 mm', 'with 3 pictures', X.A], ['1.1 mm', 'with 10 pictures', X.S], ['0.7 mm', 'with 20 pictures', X.OK]].forEach((r, i) => big(s, 5.7 + i * 2.4, 5.45, 2.23, r[0], r[1], r[2], 1.1));
  src(s, 'Own simulation: 500 repetitions each. Large numbers: reached by 9 of 10', 5.7, 6.6, 7.03);

  s = D.slide(
    'Text left',
    'What more pictures do not repair',
    [
      '**Noise** changes from picture to picture. More pictures average it away.',
      'Other errors are the same in each picture. A mean over them is still wrong.',
      'In one simulation the board was printed 1% too large: 22.2 mm squares instead of 22 mm. The error stays at 3.5 mm, with 5 pictures and with 40.',
      'If one joint of the arm reads 0.2° wrong, 0.7 mm remain.',
      'So measure the printed board with a ruler, and use a stiff plate.',
    ],
    `ERRORS THAT STAY (3 min)
The students know this from A3.3: noise can be averaged away, a constant error cannot.

THE CHART: the same calculation as before, with one thing wrong in each curve. The numbers are typical values of 60 repetitions.

A printer that scales the page to 99% or 101% is a common reason. So take a ruler and measure over ten squares.

Ask: "How would you find such an error?" Not with more pictures of the same kind. One needs an independent test. That is the next slide.

WHY 3.5 MM? The program uses the wrong size of the squares, so it calculates a distance that is 1% wrong. At 30 to 42 cm this is 3 to 4 mm, in every picture in the same direction of the camera. A focal length that is 1% wrong does the same: 4.2 mm.`,
  );
  {
    const k = [5, 10, 20, 40],
      r = (n) => k.map((q) => +M.hesys[n][q][0].toFixed(2));
    lines(s, k, [['board 1% too large', r('board printed 1% too large'), 'a'], ['one joint 0.2° wrong', r('one joint reads 0.2 degrees wrong'), 't'], ['only noise', r('noise only'), 's']], 5.7, 1.35, 7.03, 4.3, {
      title: 'Typical error of the mounting in millimetres (simulation)', xt: 'Number of pictures', xu: 10, xf: '0', x0: 0, x1: 40, lo: 0, hi: 6, unit: 2,
      alt: 'Line chart: with noise alone the error falls with more pictures, with a wrong board or a wrong joint it stays',
    });
  }
  D.card(s, 5.7, 5.75, 7.03, 0.7);
  D.txt(s, 'More pictures help against noise, not against a wrong ruler.', { x: 5.95, y: 5.75, w: 6.55, h: 0.7, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation: 60 repetitions each', 5.7, 6.52, 7.03);
  D.deeper(s, 'D1.G5', 'How exact can it be?');

  s = D.slide(
    'Text top',
    'Trust it only after a test',
    ['A calibration always returns numbers, also when they are wrong. These four tests take a few minutes and need no special equipment.'],
    `TESTS (3 min)
1 TOUCH: place a small cross on the table, let the program calculate its place, and send a pointed tool there. SAFETY: read the line at the bottom of the slide first. Stop 5 cm above the table and look. Only if the tool stands above the cross, go down slowly. Do it at five places. A good result in the middle and a bad one in the corners points to the focal length or the lens, not to the mounting.

2 SAME POINT, OTHER VIEW: the camera looks at the same cross from three very different directions. Calculate its place in the base frame three times. All three must agree. This test needs no touching, and it can run automatically every night.

3 PREDICT A PICTURE: calibrate with 14 pictures, and predict where the board is in the 15th. It is a test set (A3.5, D0): data that was not used for the calculation.

4 THE DATE: one day the camera will be cleaned, or a cable will hang over it. BEFORE A PERSON TOUCHES the camera, its screws or its cable: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).

Ask: "Which test would have found one degree of error?" All of the first three.`,
  );
  [
    ['1', 'Touch a cross', 'The arm goes slowly to a cross that the camera has found. Try the middle and the corners of the table.', X.A],
    ['2', 'Same point, other view', 'Look at the cross from three directions. All three must give the same place.', X.S],
    ['3', 'Predict a picture', 'Calibrate with 14 pictures and predict the 15th. It was not used, so it is a fair test.', X.T],
    ['4', 'Write the date on it', 'After a bump, a new screw or a cleaning day: calibrate again.', X.INK],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 2.3, 2.86, 3.5);
    D.dot(s, x + 0.22, 2.48, 0.7, r[3], r[0], { fs: 22 });
    D.txt(s, r[1], { x: x + 0.22, y: 3.3, w: 2.45, h: 0.7, fontSize: 19, bold: true, valign: 'top' });
    D.txt(s, r[2], { x: x + 0.22, y: 4.05, w: 2.45, h: 1.6, fontSize: 17 });
  });
  D.card(s, 0.6, 6.0, 12.13, 0.68, { fill: 'FCE9E3' });
  D.txt(s, '**Safety:** first without contact, 5 cm above the table. Slow, no person in reach of the arm, one hand at the emergency stop.', { x: 0.85, y: 6.0, w: 11.7, h: 0.68, fontSize: 17, valign: 'middle' });
};
