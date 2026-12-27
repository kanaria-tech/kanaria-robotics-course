// second part of deck C3_1: C3.7, C3.5, exercise, closing
module.exports = async (H, J, P2) => {
  const { D, pres, X, A, G, S, md, src, opener, big, rows, fig, formula, cites, takeaway, HX } = H;
  let s;

  // ════════════════ C3.7
  D.section('C3.7 Features, optical flow, visual odometry', 'C3.7');
  s = opener(
    'C3.7',
    'What moved, and how far?',
    ['One picture shows a place. Two pictures show a movement, of the world or of the camera.'],
    'About 35 minutes',
    `TRANSITION (1 min)
Ask: "Where are you flying?" Most people feel it at once: straight ahead, to the small circle. The picture gives no distance of a single point. The pattern of the movement alone is enough. This pattern is called optical flow.

Keep a second question in mind: some points run fast, others run slowly. Why? We answer it in a few minutes.`,
  );
  await D.fit(s, G + 'C3_part1_slide21_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: points stream out of the centre of the picture, as in a flight through a cloud of dust');

  s = D.slide(
    'Text left',
    'Which points are worth following?',
    [
      'The robot wants to find the same point again in the next picture. It compares a small window.',
      '[[g|Flat wall:]] move the window, and it still shows the same white.',
      '[[t|Edge:]] a movement across the edge changes the window. A movement along the edge changes nothing.',
      '[[a|Corner:]] every movement changes the window. Here the place is clear.',
      'So robots follow **corners** and spots: places where the numbers change in all directions.',
    ],
    `CORNERS (3 min)
The three patches are cut from our room. The small map under each one shows how much the patch changes when it is moved a little: dark means "looks the same". Flat: dark everywhere. Edge: a dark line, one direction is unknown. Corner: one dark point.

DEMONSTRATION: cut a hole of 2 cm into a sheet of paper and put it on a poster with stripes. Move the poster behind it. The class must say in which direction it moves. It always looks as if it moves across the stripes. This is called the aperture problem. The barber pole is the famous example.

It is the same problem as the white wall in stereo. There the search was along one line, here it is in two directions.

THE CLASSICAL DETECTORS: Harris and Stephens (1988) and Shi and Tomasi (1994) both measure how strongly a small window changes in its two main directions. Harris combines the two values in one formula. Shi and Tomasi take the smaller value. C3.G2 shows both.

Ask: "Which places on this slide are good corners?" The corners of letters. "And bad?" The middle of the white area.`,
  );
  await fig(s, A + 'C3_part1_slide22_topic7_patch.png', 'Three small picture patches: a flat wall, an edge and a corner, each with a map of how much it changes when it is moved', {
    key: 'Dark line: **one direction is unknown**. Single dark point: the place is clear.',
    src: `Corner detectors: ${cites('harris1988', 'shi1994')}`,
  });
  D.deeper(s, 'C3.G2', 'How corners are measured');

  s = D.slide(
    'Title only',
    'Finding the same points in another picture',
    null,
    `FEATURES AND MATCHING (3 min)
The robot has moved by about one metre to the side and turned. Which point is which?

1. DETECT: find corners and spots in both pictures. Here: 536 in the left, 504 in the right picture.
2. DESCRIBE: write down the neighbourhood of each point as a list of numbers. The method SIFT uses 128 numbers. They are chosen so that they change little when the picture gets brighter, larger or turned.
3. MATCH: for each list on the left, find the most similar list on the right, and the other way round.

198 pairs remain. The picture shows 90 of them, chosen at random, because 198 lines would cover everything. THE COLOURS show the result of the vote that comes on the next slides: green pairs are accepted, orange pairs are refused. They do not show the truth. We compared all pairs with the simulator: 68 of the 198 are right (to within 4 pixels), 130 are wrong. The floor of our room has many similar stones. How do we find the good ones? Next slide.

LINK TO MACHINE LEARNING: the list of 128 numbers is an embedding, designed by hand. "Find the nearest neighbour among the embeddings" is also how search engines for pictures and texts work. Learned descriptors and learned matchers have replaced the handmade ones where a graphics card is available (C3.G3).

Ask: "What is this good for besides robots?" Panorama photos on a phone, 3D models from holiday pictures.`,
  );
  await D.fit(s, A + 'C3_part1_slide23_topic7_m_all.jpg', 0.6, 1.25, 12.13, 3.5, 'Two pictures of the same room from different places, 90 lines connect points that the computer takes for the same. Green lines are accepted by the vote, orange lines are refused');
  D.txt(s, '90 of the 198 pairs. [[k|Green:]] accepted by the vote that follows.  [[a|Orange:]] refused.', { x: 0.6, y: 4.78, w: 12.13, h: 0.36, fontSize: 16, align: 'center' });
  [
    ['1  Find', 'corners and spots: 536 in the left picture, 504 in the right one', X.S],
    ['2  Describe', 'the neighbourhood of each point with 128 numbers', X.T],
    ['3  Compare', 'the lists. 198 pairs look alike, but **two of three are wrong**', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 5.2, 3.89, 1.4);
    D.txt(s, r[0], { x: x + 0.2, y: 5.28, w: 3.5, h: 0.42, fontSize: 20, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.2, y: 5.72, w: 3.5, h: 0.85, fontSize: 16.5 });
  });
  src(s, `Description with 128 numbers: ${cites('lowe2004')}. Own calculation on simulated pictures`);
  D.deeper(s, 'C3.G3', 'Descriptors and matching');

  s = D.slide(
    'Text left',
    'Let the points vote',
    [
      'More than half of the points are wrong. How do you find the right ones? An example with a line:',
      '**1** Take two points at random and draw the line through them.',
      '**2** Count how many points lie near this line. These are its votes.',
      '**3** Repeat, and keep the line with the most votes.',
      '**4** Fit the line once more, through all points that voted for it.',
      'Right points agree with each other. Wrong points are scattered, so they rarely agree. The method is called **RANSAC**.',
    ],
    `RANSAC (3 min)
The numbers of the animation: 56 points, 26 of them really lie on a line, 30 are random. 12 tries. "Near" means at most 17 pixels from the line (the orange band); the two chosen points count too. The best line has 28 votes: the 26 right ones and two that are near it by accident.

STEP 4 matters: a line through only two noisy points is wrong by 0.3 to 0.7 degrees in our two best tries. The line through all 28 voters is wrong by 0.2 degrees.

The name: random sample consensus. Fischler and Bolles, 1981.

DEMONSTRATION: ask the class to estimate the number of beans in a glass. Agree secretly with three students that they shout absurd numbers. Show what the average does. Then ask: "Is there a group that agrees?"

HOW MANY TRIES? The chance that two random points are both good is 26/56 x 25/55 = 21 percent. The chance that 12 tries all fail is 0.79^12 = 6 percent. With 30 tries: 0.1 percent. C3.G6 has the formula.`,
  );
  await fig(s, G + 'C3_part1_slide24_topic7_ransac.gif', 'Animation: lines through two random points collect votes, the best line stays', {
    key: '56 points, 12 tries. The best line gets **28 votes**.',
    src: `Method: ${cites('fischler1981')}`,
  });

  s = D.slide(
    'Text left',
    'Why fitting all points fails',
    [
      'The dashed line is the best line through **all** points. Its direction is wrong by 9 degrees. The line through the 28 points with the most votes is wrong by 0.2 degrees.',
      'The line through all points uses the wrong points too. One point far outside pulls it a lot.',
      'With pairs of points it works the same way: take a few pairs, calculate how the camera must have moved, and count how many other pairs agree with this movement.',
    ],
    `WHY VOTING WORKS (2 min)
Let the students compare the two lines in the picture first.

LINK TO MACHINE LEARNING: robust losses solve the same problem in a softer way. The squared error lets one wrong label pull very strongly. The absolute error or the Huber loss pulls less.

Ask: "When does the vote give a wrong result?" When a wrong group is larger than the right one. If the picture is full of people who walk to the left, the walking people win.`,
  );
  await fig(s, G + 'C3_part1_slide24_topic7_ransac.gif', 'The same animation: the line with the most votes, and the dashed line through all points', {});
  big(s, 5.7, 5.45, 3.4, '9° wrong', 'the best line through all points', X.T, 1.2);
  big(s, 9.33, 5.45, 3.4, '0.2° wrong', 'the line through the voters', X.OK, 1.2);

  s = D.slide(
    'Title only',
    'After the vote: 76 pairs that agree',
    null,
    `RESULT (2 min)
The same two pictures. RANSAC looked for the camera movement that most pairs agree on. 76 of 198 pairs remain. The simulator says that 63 of these 76 are right. 13 wrong ones agree by accident, and 5 right ones were refused. With the focal length, the movement follows from these pairs: the turn is wrong by 1.0 degrees, the direction of the movement by about 6 degrees. C3.G4 does it again with a method that uses the focal length already in the vote. It starts with all 198 pairs and gets 0.6 and 2.6 degrees.

Look closely: the survivors are on the paintings and on the floor. There is almost nothing on the white walls and on the smooth furniture.

Ask: "What if a person had walked through the room?" The points on the person agree with each other, but not with the room. As long as the room has the majority, the person is outvoted.

From the pairs the computer gets the movement of the camera. With one camera it knows the direction of the movement, but not its length: the scale is missing again. A depth picture, a second camera or the wheels give the scale. C3.G4 shows the mathematics.`,
  );
  await D.fit(s, A + 'C3_part1_slide25_topic7_m_in.jpg', 0.6, 1.3, 12.13, 3.75, 'The same two pictures with only the 76 pairs that agree, most green lines run in parallel');
  D.txt(
    s,
    [
      'From these pairs the robot calculates how its camera moved and turned between the two pictures.',
      'The good points sit on the paintings and on the floor. The white walls give nothing. **A room with many different things is easier for the camera than an empty one.**',
    ],
    { x: 0.6, y: 5.25, w: 12.13, h: 1.4, fontSize: 19, paraSpaceAfter: 8 },
  );
  D.deeper(s, 'C3.G4', 'Geometry of two pictures');

  s = D.slide(
    'Text left',
    'Optical flow: where do the pixels go?',
    [
      'If the pictures come fast, a point moves only a few pixels from one to the next. Then the computer searches only in the **near neighbourhood**.',
      'The arrows show how far each point has moved. This movement in the picture is called **optical flow**.',
      'An optical computer mouse does the same with a tiny camera that looks at the table. Many small drones look at the ground in this way to hold their position.',
    ],
    `OPTICAL FLOW (3 min)
The animation is computed with the method of Lucas and Kanade (1981) on rendered pictures of our room. The camera moves forward. The arrows are drawn four times longer than the movement.

THE ASSUMPTIONS: the brightness of a point does not change, and it moves only a little. In a fast turn the second one is wrong, and the program loses its points. Help: first use a small version of the picture, then a larger one (C3.G2).

SPARSE OR DENSE: following a few hundred corners is cheap. Networks calculate the flow for every pixel; they are trained mostly on computer animations, because nobody can label the movement of every pixel by hand.

Ask: "What does the camera of the mouse see?" The texture of the table. This is why a simple mouse fails on glass.`,
  );
  await fig(s, G + 'C3_part1_slide26_topic7_flow.gif', 'Animation: a drive through the room, arrows show how the points of the picture move', {
    key: 'Long red arrows: fast. Short blue arrows: slow.',
    src: `Method: ${cites('lucas1981')}`,
  });

  s = D.slide(
    'Text left',
    'Near points run fast, far points slowly',
    [
      'Look out of a train: the fence races past, the mountains stand still. A camera sees the same.',
      'The lens formula says why: pixels = f × size / distance. Move the camera 1 cm to the side. A point at 1 m moves by 5.5 pixels, a point at 10 m by about half a pixel.',
      'So the flow contains the distances. If the robot knows how it moved, it can calculate how far away each point is. This is stereo with **one** camera. It works for things that stand still.',
    ],
    `FLOW AND DISTANCE (3 min)
554 x 0.01 / 1 = 5.5 pixels, 554 x 0.01 / 10 = 0.55 pixels.

DEMONSTRATION: move your head left and right and look at a finger and at the wall behind it.

This is line four of the table "Five ways to find the distance": movement. The distance between the two places of the camera takes the role of the distance between the two lenses.

THE ANIMATION shows a drive forward, the example a movement to the side. Forward the rule is the same, with one exception: near the point to which the camera drives, all arrows are short, also those of near things.

Ask: "And if the camera only turns, without moving?" Then the arrow of a point depends on its place in the picture, but not on its distance. A pure turn says nothing about distances.

Ask: "What if a chair moves while the camera moves?" Then its distance comes out wrong. The method needs a world that stands still.`,
  );
  await fig(s, G + 'C3_part1_slide26_topic7_flow.gif', 'The same drive: long arrows on the floor near the camera, short arrows on the far wall', {});
  D.card(s, 5.7, 5.85, 7.03, 0.8);
  D.txt(s, 'Camera 1 cm to the side:  at 1 m [[a|5.5 pixels]],  at 10 m [[s|0.55 pixels]]', { x: 5.95, y: 5.85, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'C3.G7', 'The motion field');

  s = D.slide(
    'Text top',
    'The pattern tells the robot how it moves',
    ['Every movement of the camera makes its own pattern in the flow. The robot can read its own movement from it, without knowing what it sees.'],
    `FLOW PATTERNS (3 min)
The three patterns are calculated with the camera formula for a room with a floor and a wall.

FORWARD: all arrows point away from one point. This point is where the camera is going. It is called the focus of expansion. If it lies on the chair, the robot will hit the chair.
TURNING LEFT: everything runs to the right. In one place of the picture, near and far things have the same speed. (Towards the edges of the picture the arrows are a little longer.)
SLIDING RIGHT: everything runs to the left, the near floor faster than the far wall.

Ask: "Which of these does a car have when it drives through a curve?" A mixture of forward and turning.

BEES: experiments show that bees fly in the middle of a corridor by keeping the flow on the left and on the right equal (Srinivasan and others, 1991). When one wall had a pattern that moved with the bee, it flew closer to this wall. A robot can do this with two cameras: turn away from the side where the flow is faster.`,
  );
  await D.fit(s, A + 'C3_part1_slide27_topic7_pat.png', 0.6, 2.25, 12.13, 2.95, 'Three patterns of arrows: away from one point, all to the right, all to the left with longer arrows on the floor');
  [
    ['Forward', 'Everything flows away from one point. The camera moves towards it'],
    ['Turning left', 'Everything flows to the right. The distance makes no difference'],
    ['Sliding right', 'Everything flows to the left, the near floor faster than the wall'],
  ].forEach((r, i) => D.txt(s, ['**' + r[0] + '**', r[1]], { x: 0.75 + i * 4.13, y: 5.3, w: 3.7, h: 1.2, fontSize: 17, paraSpaceAfter: 3 }));
  src(s, `Bees keep the flow on both sides equal: ${cites('srinivasan1991')}`);

  s = D.slide(
    'Text left',
    'Time left before the crash',
    [
      'A box gets larger in the picture. How long until the robot hits it?',
      'The robot does not need the distance, the size or its own speed. It divides the size **in the picture** by its growth per second.',
      'Example: the box is 100 pixels wide and grows by 20 pixels every second. 5 seconds are left.',
      'A drone can use this to brake in time. Diving seabirds seem to use a similar quantity to fold their wings.',
    ],
    `TIME TO CONTACT (3 min)
Why do the metres cancel out? The width in the picture is f x width / distance. If the distance becomes 10 percent smaller in one second, the width in the picture becomes about 10 percent larger. The percentage is all we need. C3.G7 has the derivation.

The simulation: box of 60 cm, start at 3.2 m, speed 0.5 m/s, a little noise on the width. The average error of the time is 0.03 s.

DEMONSTRATION: walk towards a student with a book in front of you, and let the class shout "stop" when they think it touches.

LIMIT: at the beginning the box grows by less than a pixel per picture. The estimate is then noisy. A longer measurement helps, but the answer comes later. This trade between noise and delay is known from the filters in A3 and comes back in part 2.

The formula assumes a constant speed, straight towards the box.

Birds: gannets, studied by Lee and Reddish in 1981. "Seem to" on purpose: it is an interpretation of films.`,
  );
  await fig(s, G + 'C3_part1_slide28_topic7_ttc.gif', 'Animation: a box grows in the picture while a curve shows the time that is left until contact', {});
  formula(s, 'C3_part1_eq_tau', 'size and growth in pixels, straight drive at constant speed', 5.7, 4.75, 7.03, 1.65, { fs: 20, split: 4.7, size: 15 });
  src(s, `Seabirds: ${cites('lee1981')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C3.G7', 'Derivation');

  s = D.slide(
    'Text left',
    'Visual odometry: count steps with a camera',
    [
      'Put the last slides together:',
      '**1** Follow a few hundred corners from one picture to the next.',
      '**2** Let them vote for the movement of the camera.',
      '**3** Turn this movement into the frame of the start (A2) and add it to the ones before.',
      'The result is the way of the robot. This is **visual odometry**. Wheel odometry (A3) adds turns of the wheels, visual odometry adds movements in pictures. It also works for drones and for legs.',
    ],
    `VISUAL ODOMETRY (3 min)
The animation is computed: 100 rendered pictures, corner tracking, a depth picture with 1 percent noise, PnP with RANSAC. On average 72 percent of the tracked points agree with the movement.

Wheels that slip do not disturb this method.

STEP 3 in detail: the vote gives the movement in the frame of the camera. Before it is added, it has to be turned by the direction that the camera has reached so far.

Ask: "Why does the robot need the depth here?" Because of the scale. With one camera alone, a doll's house and a real house give the same pictures.

ON MARS: the rovers Spirit, Opportunity and Curiosity use visual odometry, because the wheels slip in the sand and there are no satellites for positioning.

WITH AN INERTIAL SENSOR: the camera drifts slowly but fails in fast turns. The inertial sensor is good in fast turns but drifts quickly. Phones and headsets for virtual reality use this pair. How to combine two such sensors is the main topic of part 2.`,
  );
  await fig(s, G + 'C3_part1_slide29_topic7_vo.gif', 'Animation: a camera drives a loop through a room, the calculated path follows the true path', {
    key: 'Here a simulated **depth camera** gives the metres. NASA uses the method for its **Mars rovers**.',
    src: cites('scaramuzza2011', 'maimone2007', 'maimone2022'),
  });

  s = D.slide(
    'Text left',
    'Small errors add up',
    [
      'In our simulated room the camera drove a loop of 4.8 m. At the end the calculated place was **2.3 cm** wrong. On the way the error was up to 4.8 cm.',
      'Each step has a small error, and every step is built on the one before. So the error usually grows with the way. This is called **drift**.',
      'To correct it, the robot must recognise a place where it has been before. That is **SLAM**, the topic of lecture C4.',
    ],
    `DRIFT (2 min)
Path length 4.8 m, error at the end 2.3 cm, that is 0.5 percent of the way. Largest error on the way 4.8 cm.

These are good conditions: no motion blur, no people, constant light, a floor with a pattern. The tutorial of Scaramuzza and Fraundorfer (2011) gives 0.1 to 2 percent of the way as typical for visual odometry.

Ask: "The error at the end is smaller than on the way. Why?" By chance and because the loop closes: errors in the direction can cancel each other. Do not count on it.

A marker with a known place (C3.6) also corrects the drift, every time the robot sees it. A small error remains: the error of the marker.`,
  );
  await fig(s, G + 'C3_part1_slide29_topic7_vo.gif', 'The same drive: true path and calculated path from above', {});
  big(s, 5.7, 4.75, 2.25, '4.8 m', 'driven in a loop', X.S, 1.4);
  big(s, 8.09, 4.75, 2.25, '4.8 cm', 'largest error on the way', X.A, 1.4);
  big(s, 10.48, 4.75, 2.25, '2.3 cm', 'error at the end', X.OK, 1.4);
  D.deeper(s, 'C3.G7', 'Drift in detail');

  s = D.slide(
    'Title only',
    'Three ways to count your own steps',
    null,
    `COMPARISON (3 min)
Hide the table and ask for each situation: which one works?

Wet floor: camera. The wheels slip, and their sensors do not notice it.
Dark corridor: wheels. A camera without light sees nothing.
Fast turn: inertial sensor. The picture of the camera smears, and wheels may slip.
Standing still for ten minutes: wheels and camera say "nothing happened". The inertial sensor slowly drifts away.
Crowded station: wheels and inertial sensor. The camera may take the movement of the crowd for its own.

No column has only good entries. That leads to part 2: how do you combine sources that are wrong in different ways? You need to know how sure each of them is.

A PRACTICAL POINT: compare them. If the wheels say 1 m and the camera says 0, then the robot is stuck and the wheels are spinning.`,
  );
  D.table(
    s,
    [
      ['Situation', 'Wheels', 'Camera', 'Inertial sensor'],
      ['**Wet or sandy ground**', 'Slip', '[[k|Good]]', 'Good for turning'],
      ['**Dark, or a white corridor**', '[[k|Good]]', 'Nothing to follow', 'Good for turning'],
      ['**Fast turn**', 'May slip', 'The picture smears', '[[k|Good]]'],
      ['**Standing still for ten minutes**', '[[k|Good]]', '[[k|Good]]', 'Drifts away'],
      ['**A crowd of people**', '[[k|Good]]', 'May follow the crowd', 'Good for turning'],
      ['**After a kilometre**', 'Error keeps growing', 'Error keeps growing', 'Not usable alone'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.8, 2.7, 2.95, 2.68], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '**No column is good in every situation.** Part 2 shows how to combine them.', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 19 });

  // ════════════════ C3.5
  D.section('C3.5 Detection and segmentation on a robot', 'C3.5');
  s = opener(
    'C3.5',
    'What is it, and where?',
    ['A neural network names the things in a picture. The robot has to act on the answer, also when it is wrong.'],
    'About 95 minutes',
    `TRANSITION (1 min)
This topic has two halves: detectors (60 minutes) and masks for a robot (35 minutes, it begins with the slide "Where can I drive? Ask for the floor"). The second half can be a lesson of its own, or it can be left out without a gap.

This topic is about what changes when the answer of a network moves a machine: thresholds, delay, distance, and pictures that look different from the training pictures.

The animation is real: a small detector (YOLOX-tiny, 5 million parameters) runs on the pictures of our simulated room. Let it run for a while and collect with the class: Which box flickers? Which name changes? What is missing?

The boxes are not steady, although the camera moves smoothly. The network looks at every picture alone. It has no memory. Memory comes in part 2 (tracking).`,
  );
  await D.fit(s, G + 'C3_part1_slide31_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a camera moves through a room, a neural network draws boxes with names around chairs, table and plant');

  s = D.slide(
    'Title only',
    'Four kinds of answers to one picture',
    null,
    `FOUR TASKS (3 min)
The pictures show the correct answers, taken from the simulator, for chairs, table and plant. The cup and the paintings were left out.

CLASSIFICATION: one name for the whole picture.
DETECTION: a name, a box and a score for each object. Fast, and common on robots.
SEMANTIC SEGMENTATION: a name for every pixel. Both chairs have the same colour: the answer says "chair", but not how many. Good for areas: floor, road, grass.
INSTANCE SEGMENTATION: one mask for each object. The two chairs are now two things. Useful for grasping.

Ask for each job: which answer does the robot need?
Vacuum cleaner: semantic, "where is floor?".
Robot that sorts bottles: instance, it must take one of them.
Counting cars in a car park: boxes are enough.
"Is there fire in the picture?": classification is enough.

Take the cheapest answer that is good enough for the action.`,
  );
  for (const [i, q] of [
    ['C3_part1_slide32_topic5_q1.jpg', 'Classification', 'One name for the picture', 'What is this?', 'Picture of a room with one label'],
    ['C3_part1_slide32_topic5_q2.jpg', 'Detection', 'Name and **box** for each thing', 'How many, and where?', 'The same room with boxes around chairs, table and plant'],
    ['C3_part1_slide32_topic5_q3.jpg', 'Semantic segmentation', 'A name for each pixel', 'Where can I drive?', 'The same room, floor orange, both chairs teal, table violet, plant green'],
    ['C3_part1_slide32_topic5_q4.jpg', 'Instance segmentation', 'One **mask** (all its pixels) per thing', 'Which one do I grasp?', 'The same room, every chair has its own colour'],
  ].entries()) {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.3 + Math.floor(i / 2) * 2.75;
    await D.fit(s, A + q[0], x, y, 3.95, 2.47, q[4]);
    D.txt(s, ['**' + q[1] + '**', q[2], `//${q[3]}//`], { x: x + 4.1, y: y + 0.1, w: 1.85, h: 2.3, fontSize: 16, paraSpaceAfter: 6 });
  }
  D.deeper(s, 'C3.G10', 'Networks for masks');

  s = D.slide(
    'Text left',
    'How a network turns numbers into names',
    [
      'A **neural network** is a long calculation with millions of adjustable numbers. The table of pixels goes in, a list of names and boxes comes out.',
      'It works in layers. The first layers answer to lines and colours, similar to our jumps in the brightness. Later layers combine these answers into larger and larger patterns.',
      'The adjustable numbers come from training: people marked the things in more than 100,000 photos, and the network was changed until its answers fitted.',
    ],
    `INSIDE THE NETWORK (3 min)
The small pictures are real: maps from inside the detector YOLOX-s while it looks at our cup. Bright yellow means a strong answer. Six maps are shown for each of three places in the network, those with the largest differences.

Point out: the first maps still look like our picture. The last ones have only 20 x 15 points, but 512 maps. A person cannot read them any more.

DETAIL: this network wants square pictures of 640 x 640 pixels. Our picture has 480 rows, so the rest is filled with grey. The maps on the slide are cut to the part with the picture: 20 x 15 of 20 x 20 points.

TRAINING is the topic of D0. Here we need only one fact from it: the network knows what was in its training pictures. For our detector this is the public collection COCO, photos from everyday life with 80 kinds of things (the training part has about 118,000 photos).

The network has never seen our simulated room.

Ask: "Is the word cup stored somewhere in the network?" Not in one place. It is spread over many of the adjustable numbers.`,
  );
  await fig(s, A + 'C3_part1_topic5_net.png', 'The picture of the cup and small maps from the first, middle and last layers of the detector: first outlines and areas, at the end coarse patterns', {
    key: 'Our detector **YOLOX-s** has 9 million adjustable numbers.',
    src: `Network: ${cites('ge2021')}. Photos for the training: ${cites('lin2014')}`,
  });
  D.deeper(s, 'C3.G8', 'How detectors are trained');

  s = D.slide(
    'Text left',
    'What a detector gives you',
    [
      'For each thing that it finds, the detector reports a **name**, a **score** between 0 and 1, and a **box** in pixels.',
      'For our picture: “cup, score 0.94, from column 318 to 421, from row 102 to 202”. It also finds the table, with a score of 0.55.',
      'So the question “what is it?” has an answer.',
      'The distance is not in the list. The robot still has to add it.',
    ],
    `OUTPUT OF A DETECTOR (2 min)
The code and the output are real. The network is YOLOX-s (Apache 2.0 licence), trained on COCO, run with ONNX Runtime on one processor core.

The name comes from a fixed list of 80 things, among them giraffe and toaster.

The four numbers of the box are rounded. Before rounding the box is 103.2 pixels wide and 100.7 high.

Ask: "The box is 101 pixels high. We said that a cup of 12 cm at 0.74 m has 90 pixels. What is wrong?" Nothing is wrong. The camera looks down a little, so it also sees the opening of the cup, and the front of the cup is nearer than its middle. We come back to this.

ROS 2 has standard messages for this kind of list: vision_msgs/Detection2DArray.`,
  );
  await D.fit(s, A + 'C3_part1_topic5_cup_box.jpg', 5.7, 1.3, 7.03, 3.55, 'The cup on the table with an orange box and the label cup 94 percent');
  D.code(
    s,
    `for name, score, box in find(picture, 0.3):
    print(name, score, box)
#             score  left top right bottom
cup           0.94   318  102  421  202
dining table  0.55     3  134  496  450`,
    5.7, 5.0, 7.03, 1.6, 14,
  );
  src(s, `Detector YOLOX, run with ONNX Runtime: ${cites('yolox_github', 'onnxruntime')}`, 5.7, 6.68, 7.03);

  s = D.slide(
    'Text left',
    'Not found does not mean not there',
    [
      'The detector says nothing about the plant behind the cup, about the chair at the bottom, or about the paintings.',
      '**Half hidden:** the plant and the chair are only partly visible.',
      '**Not on the list:** paintings were not marked in the training photos. Doors, stairs and cables are missing too.',
      'If the robot drives forward because “no object” was reported, it hits the chair. For a free way it also needs a **distance sensor** (A3), and near people one that is made and checked for safety (E3).',
    ],
    `WHAT IS MISSING (2 min)
Ask before you show the text: "What does the robot do if the list is empty?" An empty list means "nothing found". A detector can be used to look for something. It must not be the only thing that says "the way is free".

The dashed frames were added by us. The two solid boxes are the complete answer of the network with a threshold of 0.3.

THE LIST OF 80: COCO was made for photos from everyday life. It contains person, chair, bottle, dog, but no door, no stairs and no cable, which are important for robots. This is why teams train with their own pictures.`,
  );
  await fig(s, A + 'C3_part1_topic5_missed.jpg', 'The picture with the two boxes of the detector, cup and dining table, and dashed frames around a plant, a chair and a painting that it did not report', {});
  src(s, `List of 80 things: ${cites('lin2014')}`, 5.7, 6.68, 7.03);

  s = D.slide(
    'Text left',
    '8,400 guesses in one look',
    [
      'Our detector first puts the picture into a square of 640 × 640 pixels. Then it lays three grids over it: 80 × 80 fields for small things, 40 × 40 for medium ones, 20 × 20 for large ones.',
      '**Each field makes one guess:** a box, a score and a name. That is 8,400 guesses for every picture, even for an empty wall.',
      'Almost all of them have a score near zero. In this picture of the room, 33 guesses have a score above 0.3.',
      'Neighbouring fields have found the same chair.',
    ],
    `ONE LOOK (2 min)
6,400 + 1,600 + 400 = 8,400. This is YOLOX with a square input of 640 x 640 pixels: one field for every 8, 16 and 32 pixels. The part below the picture is filled with grey. With an input of 416 x 416 pixels (nano, tiny) there are 3,549 guesses. The first YOLO of 2016 had another layout and only 98 boxes.

The name YOLO stands for "you only look once" (2016). Older methods cut many small pieces out of the picture and asked "is this a chair?" for each one. A YOLO network asks all questions at the same time, so it is fast.

Ask: "How many things are really marked by these 33 boxes?" Four. The next slide cleans up.

A small thing like the cup far away belongs to the finest grid: one field there is 8 x 8 pixels large.`,
  );
  await D.fit(s, A + 'C3_part1_slide34_topic5_nms1.jpg', 5.7, 1.35, 7.03, 4.0, 'The room with 33 overlapping boxes');
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.eq(s, 'C3_part1_eq_boxes', 5.9, 5.5, { fs: 24, w: 6.6, h: 1.0 });
  src(s, `One look: ${cites('redmon2016')}. This detector: ${cites('ge2021')}`, 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Clean up: one box per thing',
    [
      '**1** Keep the box with the highest score.',
      '**2** Delete all boxes with the same name that overlap with it strongly.',
      '**3** Repeat with the next one.',
      'Of the 33 boxes four remain. The method is called **non-maximum suppression**, NMS.',
      'It can fail: if one chair stands right behind another, two real boxes overlap, and one is deleted.',
      'Look at the “tv”. It is a painting: a colourful rectangle on a wall.',
    ],
    `NMS (2 min)
Ask: "When does this go wrong?" In a crowd, people behind other people disappear.

Newer networks are trained to give only one box for each thing. YOLO26 (January 2026) works without this step in its standard form. For robots this is attractive, because the time for the clean-up depends on the number of boxes.

THE TV: the painting got a score of 0.49, more than the plant. In living rooms, a flat rectangle on a wall is often a tv. The network has learned what is usual.

The cup is missing here. It is on the table behind the teal chair, only 28 pixels high. Its score is 0.09.`,
  );
  await fig(s, A + 'C3_part1_slide34_topic5_nms2.jpg', 'The room with four boxes: two chairs, a plant and a painting that is called tv', { key: '33 boxes in, **4 boxes** out. Three are right, one is made up.' });
  src(s, `Without this step: ${cites('jocher2026', 'yolo26_launch')}`, 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'When is a box good enough?',
    [
      'The box of the network never fits perfectly. So we need a rule for “right”.',
      'Divide the area that both boxes have in common by the area that they cover together. This is the **IoU**, intersection over union. 1 is perfect, 0 means no contact.',
      'A usual rule is: right from 0.5 on. In the middle example the box is shifted by a third of its width.',
      'For grasping this can be too much. A hand that is a third of a cup too far to the side knocks it over.',
    ],
    `IOU (3 min)
Calculate the middle example: two squares with side 1, one shifted by 1/3. Common area 2/3. Together 1 + 1 - 2/3 = 4/3. IoU = (2/3) / (4/3) = 0.5.
First example: shift 1/10: 0.9 / 1.1 = 0.82. Third: shift 0.6: 0.4 / 1.6 = 0.25.

Ask: "Which shift feels right to you?" Many people accept the first and reject the third.

FOR A ROBOT choose the measure that fits the action: for grasping the error in centimetres, for braking the lower edge of the box, for counting only whether the thing was found.

Competitions use an average over several limits, the "mAP". C3.G9 explains it.`,
  );
  [0.1, 1 / 3, 0.6].forEach((q, i) => {
    const w = 1.25,
      x = 5.7 + i * 2.39 + (2.25 - (1 + q) * w) / 2;
    D.card(s, 5.7 + i * 2.39, 1.35, 2.25, 3.35);
    s.addShape(S.rect, { x, y: 1.75, w, h: w, fill: { type: 'none' }, line: { color: X.OK, width: 4 }, objectName: 'True box' });
    s.addShape(S.rect, { x: x + q * w, y: 1.75, w, h: w, fill: { color: X.A, transparency: 82 }, line: { color: X.A, width: 4, dashType: 'dash' }, objectName: 'Box of the network' });
    D.txt(s, ['0.82', '0.50', '0.25'][i], { x: 5.7 + i * 2.39, y: 3.4, w: 2.25, h: 0.6, fontSize: 32, bold: true, align: 'center', color: [X.OK, X.INK, X.A][i] });
    D.txt(s, ['good', 'the usual limit', 'wrong'][i], { x: 5.7 + i * 2.39, y: 4.05, w: 2.25, h: 0.4, fontSize: 16, align: 'center', color: X.G });
  });
  D.txt(s, '[[k|Green:]] the true box.  [[a|Orange, dashed:]] the box of the network.', { x: 5.7, y: 4.85, w: 7.03, h: 0.35, fontSize: 16 });
  D.card(s, 5.7, 5.35, 7.03, 1.25);
  D.eq(s, 'C3_part1_eq_iou', 5.95, 5.35, { fs: 22, w: 6.5, h: 1.25 });

  s = D.slide(
    'Text left',
    'You choose the threshold',
    [
      'Every box has a score. Which boxes should the robot take seriously? You set a limit, the **threshold**.',
      'High: every box is right, but most things are missing.',
      'Low: the robot finds more, and it also reports a tv and a laptop that do not exist.',
      'The cup on the table behind the chair gets only 9%, less than the wrong tv with 49%. So in this picture **no threshold is perfect**.',
    ],
    `THRESHOLD (3 min)
Let the slider run twice. Ask the class to raise a hand when the picture is "best". The hands go up at different places. There is no best value without a purpose.

The scores in this picture: chair 84, chair 52, "tv" 49 (a painting), plant 46, table 14, cup 9, "laptop" 8 (the violet box), and at 7 percent a second "cup" (the flower pot) and a second table.

At the lowest threshold of 5 percent all five things are found, with four wrong boxes. The box of a thing counts only once: the second table is wrong, although it lies on the real table.

From near, the same cup got 94 percent. A robot that gets a low score can drive closer and look again. That is often better than a clever threshold.

Ask: "Would you use the same threshold for all names?" No. Missing a person is bad, missing a bottle is cheap.

LINK TO MACHINE LEARNING: during training the threshold does not exist. It belongs to the decision.`,
  );
  await fig(s, G + 'C3_part1_slide36_topic5_thr.gif', 'Animation: a threshold moves between 5 and 90 percent, boxes appear and disappear, the number of found and wrong objects changes', {});
  D.deeper(s, 'C3.G9', 'Is the score a probability?');

  s = D.slide(
    'Text left',
    'Found, missed, made up',
    [
      'We tested the detector on 40 pictures of our room. They show 150 chairs, tables and plants.',
      'With a threshold of 0.3 it found 107 and missed 43. Eight boxes were wrong.',
      '**Recall:** which share of the real things did it find?',
      '**Precision:** which share of its boxes is right?',
      'With a lower threshold the recall never falls, but the precision usually does. To improve both, you need a better network or better pictures.',
    ],
    `PRECISION AND RECALL (4 min)
Own measurement: 40 rendered pictures of our room from random places. A box counts as right with the right name and an IoU of at least 0.5, and each thing can be found only once.

Recall 107 / 150 = 71 percent, precision 107 / 115 = 93 percent.

THE RULES OF A TEST CHANGE ITS RESULT. We counted only things with at least 700 visible pixels, and only boxes with these three names. The detector also called 14 paintings "tv" and gave one box each the names bench and vase. These 16 wrong boxes are not in the 93 percent. The cups were not counted either.

MEMORY AID: precision is the question of the person who gets the alarms: "is it true this time?". Recall is the question of the person who was not warned.

DEMONSTRATION, one guess and two thresholds. Do not tell your month of birth yet. "Were you born in the same month as I? Show with 0 to 5 fingers how sure you are, and remember your number." Round 1: who showed 4 or 5 stands up. Round 2: who showed 2 or more. Only now tell your month. For each round count the found, the wrong and the missed ones, and calculate both numbers. The answers are the same in both rounds, only the threshold is lower. So the recall cannot fall. The precision usually falls, but in a small group it can also rise.

Why does the network not reach 100 percent recall? Half hidden chairs, a table seen from the side, things at the edge of the picture.

Ask: "Can a detector with 99 percent precision be useless?" Yes, if it finds only one thing in a hundred.`,
  );
  await fig(s, A + 'C3_part1_topic5_waffle.png', '150 dots: 107 green for found objects, 43 empty for missed ones, and eight orange dots for boxes that were made up', {});
  big(s, 5.7, 4.0, 3.4, '71%', 'recall: 107 of 150 things', X.OK, 1.45);
  big(s, 9.33, 4.0, 3.4, '93%', 'precision: 107 of 115 boxes', X.A, 1.45);
  D.txt(s, 'Always ask for **both** numbers. Here a box is right from IoU 0.5 on, and only the names chair, table and plant count.', { x: 5.7, y: 5.6, w: 7.03, h: 0.75, fontSize: 17 });
  D.deeper(s, 'C3.G9', 'Curves, AP and mAP');

  s = D.slide(
    'Title only',
    'Which mistake is worse?',
    null,
    `DISCUSSION (4 min)
Cover the last column. Pairs of students decide for each robot: which mistake is worse, and does the threshold go up or down?

LAWN MOWER: a missed hedgehog is terrible, a false alarm costs ten seconds. Low threshold. For people the detector is no protection at all, with any threshold. Hands and feet are protected by the housing around the blades and by devices that stop the blades by themselves and are made and checked for this.
WASTE SORTING: a battery in the paper can start a fire. Low threshold for "battery".
HARVEST: a green tomato that is cut off is lost. A ripe one that is missed can be cut tomorrow. High threshold.
DELIVERY ROBOT: stopping for a shadow at every corner makes it useless, not stopping for a child is unacceptable. Two thresholds make the ride smoother: slow down first, then decide. They do not protect the child. That is the job of a device that is made and checked for safety, for example a safety laser scanner that switches the drive off by itself (E3). It works also when the detector sees nothing.

THE SAME DETECTOR: "low" and "high" compare two jobs for one detector. The scores of two different networks cannot be compared: 0.5 from one can mean more than 0.5 from the other.

A SCORE IS NOT A PROBABILITY. In our test 27 boxes had a score between 0.3 and 0.5, on average 0.42. 20 of these 27 were right, that is 74 percent. If the score were a real probability, there would be a formula for the best threshold: C3.G9.

This connects to the ethics lecture (E3): who decides on these costs, and who knows about the decision?`,
  );
  D.table(
    s,
    [
      ['Robot', 'It misses something', 'It reports something wrong', 'Threshold'],
      ['**Lawn mower**, looks for animals', 'Terrible', 'Stops for ten seconds', '[[a|Low]], plus a safety sensor'],
      ['**Waste sorting**, looks for batteries', 'Fire in the paper', 'One can is checked twice', '[[a|Low]]'],
      ['**Tomato harvest**, looks for ripe fruit', 'Comes back tomorrow', 'A green tomato is lost', '[[s|High]]'],
      ['**Delivery robot**, looks for people', 'Unacceptable', 'Stops at every shadow', '[[t|Two:]] slow down, stop. Plus a safety sensor'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 2.55, 2.95, 2.63], fs: 17, rowH: [0.5, 0.82, 0.82, 0.82, 0.82] },
  );
  D.txt(s, ['**The network gives scores. The job of the robot sets the threshold.** No threshold protects people: a safety sensor stops the drive by itself (E3).', 'A score is not a probability: in our test, boxes with a score around 0.42 were right in 74% of the cases.'], { x: 0.6, y: 5.45, w: 12.1, h: 1.15, fontSize: 18, paraSpaceAfter: 5 });
  D.deeper(s, 'C3.G9', 'Scores and probabilities');

  s = D.slide(
    'Title only',
    'A better network needs more time',
    null,
    `SPEED (3 min)
Own measurement on one processor core of a laptop (Apple M5 Pro, December 2026). It is the time of the network alone, the median of 40 pictures. Preparing the picture and the clean-up need 1 to 2 ms more here. Read the times as a comparison of the three networks. The large one also gets a larger picture (640 x 640 instead of 416 x 416), as its authors intend. On another computer all three change. On a graphics card they are much shorter, on a small robot computer without one they are longer.

THE WAY: time x 1 m/s. During this time the robot acts on old information. The time of the camera and of the brakes is added to it (A3: delay).

Found and wrong: threshold 0.3, IoU from 0.5, our 40 pictures, 150 objects.

Ask: "Which one do you take for a robot that drives at 1 m/s through an office?" There are several good answers: the small one for every picture and the large one now and then; the large one, but the robot drives more slowly; a graphics card, which costs money, weight and battery (A5).

The authors of YOLOX report the same order on the COCO photos: 25.8, 32.8 and 40.5 points for nano, tiny and s. What these points mean is in C3.G9.

Networks are often run with 8-bit numbers and with the software of the chip maker. This can make them several times faster. Measure speed and quality again afterwards (D4).`,
  );
  D.table(
    s,
    [
      ['Detector', 'Adjustable numbers', 'Found of 150, wrong boxes', 'Time per picture'],
      ...[
        ['nano', 'Small** (nano), 416 × 416 pixels', '0.9 million'],
        ['tiny', 'Medium** (tiny), 416 × 416 pixels', '5.1 million'],
        ['s', 'Large** (s), 640 × 640 pixels', '9.0 million'],
      ].map((q) => [`**${q[1]}`, q[2], `**${J.size[q[0]].at['0.3'][0]}** found, ${J.size[q[0]].at['0.3'][1]} wrong`, `${Math.round(J.size[q[0]].ms)} ms`]),
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.3, 2.4, 3.2, 2.23], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'At 1 m/s the robot drives this far while the network calculates:', { x: 0.6, y: 4.0, w: 8, h: 0.35, fontSize: 17, bold: true });
  ['nano', 'tiny', 's'].forEach((n, i) => {
    const y = 4.5 + i * 0.52,
      ms = J.size[n].ms,
      w = (ms / J.size.s.ms) * 5.8;
    D.txt(s, ['Small', 'Medium', 'Large'][i], { x: 0.6, y, w: 1.2, h: 0.36, fontSize: 16, valign: 'middle' });
    s.addShape(S.rect, { x: 1.8, y: y + 0.03, w, h: 0.3, fill: { color: [X.P, X.T, X.A][i] }, line: { type: 'none' }, objectName: 'Way ' + n });
    D.txt(s, (ms / 10).toFixed(1) + ' cm', { x: 1.9 + w, y, w: 1, h: 0.36, fontSize: 16, bold: true, valign: 'middle' });
  });
  D.txt(s, ['Use the small one for every picture and the large one now and then.', 'Or drive more slowly.'], { x: 9.1, y: 4.45, w: 3.63, h: 1.6, fontSize: 18, paraSpaceAfter: 6 });
  src(s, `Networks: ${cites('ge2021', 'yolox_github')}. Times: one core of a laptop, only good for comparing. Results: our 40 pictures`);

  s = D.slide(
    'Text left',
    'From a box to a place',
    [
      'The box says where the cup is **in the picture**. A depth camera gives a distance for each pixel. Which of the 10,300 pixels in the box does the robot take?',
      'The average of all is 1.02 m. That is wrong: the box also contains a piece of the table, the plant and the wall far behind.',
      'Take only the middle of the box (black frame) and sort its distances. The value in the middle of this list is the **median**: 0.70 m. This is the front of the cup.',
    ],
    `DEPTH IN A BOX (3 min)
The box covers 103 x 100 = 10,300 whole pixels, 72 percent of them show the cup. The black frame is the middle half in both directions, 53 x 50 = 2,650 pixels. This number is even, so there are two values in the middle. The median is then their average: 0.70 m. The depth comes from a simulated depth camera with a little noise.

The bars: yellow for pixels of the cup, grey for all others.

Median and average: the average of 1, 1, 1, 1 and 6 is 2, the median is 1. A few values that are far away hardly change the median. If more than half of the values are wrong, the median is wrong too.

The front of the cup is at 0.70 m. Its middle is about 4 cm behind: 0.74 m. This number belongs to our cup: half way up its radius is 4.7 cm, and the median lies a little behind the nearest point of the round front. For another thing it is another number.

Ask: "The box is 101 pixels high. Could we calculate the distance from the known height of 12 cm?" 554 x 0.12 / 101 = 0.66 m. That is 8 cm too near. The box contains more than the height of the cup: the camera looks down a little and sees the opening.`,
  );
  await fig(s, A + 'C3_part1_topic5_cup_depth.png', 'Left the box around the cup with a smaller black frame in the middle, right the distances of all pixels: most at 0.7 metres, some at 2.4 and 3 metres, average 1.02', {
    key: 'Middle of the box, **median**: 0.70 m. From there to the middle of the cup: + 0.04 m.',
  });

  s = D.slide(
    'Text left',
    'When something stands in front',
    [
      'The rule with the middle of the box fails for the red chair. The teal chair stands in front of it and covers the middle.',
      '**Middle pixel:** 2.1 m, the wrong chair. **Average:** 3.0 m, there is nothing at this distance. **Truth:** 3.5 m.',
      'The red chair covers only 18% of its own box.',
      'With a **mask** the robot asks only the pixels of the red chair. Their median is right.',
    ],
    `THE TRAP (3 min)
Computed with the exact depth of the simulator. Real depth cameras add noise and holes.

The bars show the distances of all pixels in the box. Grey: other things. Orange: the red chair.

This is a common mistake in student projects. In a test with one bottle on an empty table the middle pixel works. In a furnished room it fails.

Without a mask there are cheaper ways: take only the middle part of the box, or take the nearest group of pixels that is large enough. For the plant, which fills 60 percent of its box, all methods agree to within 25 cm.

Ask: "The robot wants to push the chair to the table. Is the distance enough?" No, it also needs to know how the chair is turned. For known things there are networks that estimate the full pose (D1).`,
  );
  await fig(s, A + 'C3_part1_slide41_topic5_trap.png', 'Left a box around a half hidden red chair, right the distances of all pixels in the box: the centre pixel says 2.1 m, the average 3.0 m, the chair is at 3.5 m', {
    key: 'A box contains **everything** that lies between its edges. A mask contains one thing.',
  });
  D.deeper(s, 'C3.G10', 'Networks for masks');

  s = D.slide(
    'Text left',
    'There is a cup, 74 cm away',
    [
      'Now the whole way from numbers to a place:',
      '**1** 921,600 numbers come from the camera.',
      '**2** The detector says: “cup”, middle of the box at column 369, row 152.',
      '**3** The depth camera gives 0.70 m, plus 4 cm: **0.74 m**.',
      '**4** The way back (C3.1) gives the side and the height: 0.07 m to the right, 0.12 m up.',
      '**5** The frames of A2 turn this into a goal for the hand.',
    ],
    `THE WHOLE CHAIN (4 min)
This is the answer to the first question of the lecture. Go through the five steps and ask for each one: "Which topic was this?"

CALCULATE: (369 - 320) x 0.74 / 554 = 0.065 m. (152 - 240) x 0.74 / 554 = -0.118 m, so 0.12 m up.

COMPARE with the truth of the simulator for the middle of the cup: 0.05 m right, 0.12 m up, 0.74 m ahead. That the distance fits so well is partly luck: the 4 cm are rounded, and a real depth camera has an error of its own. Expect about a centimetre. The side is wrong by 1.6 cm. Why? The box also contains the handle, so its middle lies to the right of the middle of the cup. A mask of the cup without the handle, or a gripper that opens wide enough, solves this.

THE TABLE compares each method with the point that it measures. The known height and the depth camera aim at the middle of the cup. The two cameras measured one point at its left side, and this point is at 0.72 m.

TIME: the place is true for the moment when the picture was taken. If the robot or the cup has moved since then, use the time stamp of the picture (A3).

Ask: "Which of the five steps can fail without a warning?" All of them. That is why part 2 asks "How sure are you?".`,
  );
  await D.fit(s, A + 'C3_part1_topic5_cup_box.jpg', 5.7, 1.3, 4.75, 3.56, 'The cup on the table with the box of the detector');
  big(s, 10.6, 1.3, 2.13, '0.74 m', 'ahead', X.BZ || '2E70DB', 1.1);
  big(s, 10.6, 2.53, 2.13, '0.07 m', 'to the right', 'D93B2B', 1.1);
  big(s, 10.6, 3.76, 2.13, '0.12 m', 'up', '2E9E5B', 1.1);
  D.table(
    s,
    [
      ['Distance of the cup from ...', 'Result', 'Truth'],
      ['its known height (C3.6)', '0.66 m', 'middle: 0.74 m'],
      ['two cameras, left side (C3.1)', '0.73 m', 'left side: 0.72 m'],
      ['depth camera and box (C3.5)', '0.74 m', 'middle: 0.74 m'],
    ],
    { x: 5.7, y: 5.02, w: 7.03, colW: [3.33, 1.3, 2.4], fs: 15.5, rowH: [0.38, 0.38, 0.38, 0.38] },
  );

  s = D.slide(
    'Title only',
    'Guess first: which picture is hard?',
    null,
    `A QUESTION BEFORE THE RESULT (2 min)
The same 40 pictures of our room, spoiled by the computer in five ways. Large network, threshold 0.3. In good light it finds 107 of the 150 things.

Everybody writes down an order: in which kind of picture does the detector find the most things, in which the fewest? Collect two or three orders on the board, with a reason for each. The result is on the next slide.

Motion blur: the picture is smeared over about 34 pixels, as from a robot that shakes in dim light.`,
  );
  for (const [i, q] of [
    ['good', 'Good light: 107 of 150 found'],
    ['dark', 'Dark and noisy'],
    ['glare', 'Glare from a window'],
    ['low', 'Low contrast, as in fog'],
    ['blur', 'Motion blur'],
    ['up', 'Upside down'],
  ].entries()) {
    const x = 0.6 + (i % 3) * 4.12,
      y = 1.25 + Math.floor(i / 3) * 2.4;
    await D.fit(s, A + `C3_part1_topic5_plain_${q[0]}.jpg`, x + 0.4, y, 3.09, 1.93, 'The room, ' + q[1]);
    D.txt(s, q[1], { x, y: y + 1.96, w: 3.89, h: 0.34, fontSize: 16, align: 'center' });
  }
  D.txt(s, 'We spoiled the same 40 pictures in five ways. **Write down an order:** where does the detector still find many things, and where only a few?', { x: 0.6, y: 6.05, w: 12.13, h: 0.7, fontSize: 18 });

  s = D.slide(
    'Title only',
    'The robot’s day differs from the photo album',
    null,
    `ROBUSTNESS (3 min)
Own measurement: the same 40 pictures, spoiled by the computer in five ways. Large network, threshold 0.3, IoU from 0.5, 150 objects. The green boxes are the answers of the detector for chairs, tables and plants.

Good light: 107 found, 8 wrong.
Dark and noisy: 100 found, but 17 wrong.
Glare from a window: 102 found, 10 wrong.
Low contrast, as in fog: 112 found, 8 wrong. No loss at all.
Motion blur over about 34 pixels: 35 found. Two thirds are gone.
Upside down: none of the 150. The detector still answers: it reports three "tv".

Compare with the guesses of the class. Then ask: "Which robot sees the world upside down?" A drone in a loop, an arm with the camera at the gripper, a robot that has fallen over.

A person would not guess this order. It has to be measured, with pictures from your own robot on a bad day. In machine learning this is called distribution shift: the pictures of the robot differ from the pictures of the training.

WHAT HELPS: more light and a shorter exposure against blur (A3). Drive more slowly while looking. Turn the picture before the network sees it, if you know how the camera is held. Train with spoiled pictures too (C3.G8).`,
  );
  for (const [i, q] of [
    ['good', 'Good light'],
    ['dark', 'Dark, noisy'],
    ['glare', 'Glare'],
    ['low', 'Low contrast'],
    ['blur', 'Motion blur'],
    ['up', 'Upside down'],
  ].entries()) {
    const x = 0.6 + (i % 3) * 2.05,
      y = 1.35 + Math.floor(i / 3) * 1.85;
    await D.fit(s, A + D.fullName(`c3_sp_${q[0]}.jpg`), x, y, 1.95, 1.22, 'The room, ' + q[1]);
    D.txt(s, q[1], { x, y: y + 1.26, w: 1.95, h: 0.3, fontSize: 15, align: 'center' });
  }
  {
    const k = ['good light', 'low contrast', 'dark', 'glare', 'blur', 'upside down'];
    s.addChart(pres.charts.BAR, [{ name: 'Found', labels: ['Good light', 'Low contrast', 'Dark, noisy', 'Glare', 'Motion blur', 'Upside down'], values: k.map((q) => J.spoil[q][0]) }], {
      x: 6.9, y: 1.3, w: 5.83, h: 3.85, barDir: 'bar', chartColors: [HX.k], barGapWidthPct: 45, ...D.chartFonts, catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, catAxisOrientation: 'maxMin',
      valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 130, valGridLine: { style: 'none' }, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0', dataLabelFontSize: 16, dataLabelFontBold: true,
      showLegend: false, showTitle: true, title: 'Objects found (of 150)', titleFontSize: 15, titleColor: X.INK,
      altText: 'Bar chart: good light 107, low contrast 112, dark 100, glare 102, motion blur 35, upside down 0', objectName: 'Robustness',
    });
  }
  D.txt(
    s,
    [
      'Fog and darkness change little here, although darkness raises the wrong boxes from 8 to 17. A camera that shakes loses two thirds. Upside down the detector finds none of the 150 things.',
      '**Test with pictures of your own robot, on a bad day.**',
    ],
    { x: 0.6, y: 5.35, w: 12.13, h: 1.25, fontSize: 18.5, paraSpaceAfter: 7 },
  );

  s = D.slide(
    'Title only',
    'Small and fast, or large and flexible?',
    null,
    `MODELS TODAY (3 min)
Names of models get old quickly. The questions in the first column stay. The names here are from December 2026: YOLO26 (January 2026) and SAM 3 (November 2025).

THE YOLO FAMILY: since 2016 many groups have used the name.

SEGMENT BY WORDS: SAM 3 (Meta) takes a short phrase such as "yellow cup" or an example picture, and returns masks for all matching things, also in a video. There is no fixed list of 80 names. Finding things by words is the topic of D1.

HOW TEAMS COMBINE THEM: the large model labels thousands of own pictures overnight. A small detector learns from these labels and runs on the robot. This is called auto-labelling.

LICENCES: read them before you build a product. YOLOX: Apache 2.0. The software of Ultralytics: AGPL-3.0 or a paid licence. SAM 3 has its own licence. C3.G10 says more.

Ask: "Your robot has to find one special screw. Which one do you take?" Try the large one with words first. If it is too slow or misses screws, train the small one with your own pictures: next slide.`,
  );
  D.table(
    s,
    [
      ['Question', 'Small detector (YOLO family)', 'Segment by words (SAM 3)'],
      ['**What do I get?**', 'Names from a fixed list, score, box', 'Masks for everything that fits your words'],
      ['**Which things?**', '80 everyday things, or your own after training', 'What you can describe: “yellow cup”'],
      ['**Where does it run?**', 'On the robot, for every picture', 'On a strong graphics card, now and then'],
      ['**What for?**', 'Reactions, tracking, counting', 'New things, and labels for the small one'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 4.8, 4.73], fs: 17.5, rowH: [0.5, 0.78, 0.78, 0.78, 0.78] },
  );
  D.txt(s, 'Together: the large one labels your pictures at night, the small one learns from them and runs on the robot.', { x: 0.6, y: 5.35, w: 12.1, h: 0.8, fontSize: 19 });
  src(s, `${cites('jocher2026', 'yolo26_launch', 'carion2025', 'sapkota2025')}. State of December 2026`);
  D.deeper(s, 'C3.G10', 'Models and their licences');

  s = D.slide(
    'Title only',
    'Teach it your own object',
    null,
    `OWN DATA (3 min)
Few teams train a detector from nothing. One takes a network that already knows lines, surfaces and things, and shows it a few hundred own pictures. This is called fine-tuning.

1. PICTURES: from the camera of the robot, from its height. Typical mistake: nice phone photos from eye level.
2. LABELS: draw boxes, or let a large model draw them and correct them. Mistake: two people with two opinions on where the box ends.
3. TRAIN: show it also pictures without the object, otherwise it finds the object everywhere.
4. TEST ON THE ROBOT and collect the pictures where it was wrong. Then start again with them.

HOW MANY PICTURES? It depends on the variety. For one object in one hall a few hundred can be enough. "All doors of the world" need far more.

PICTURES FROM THE SIMULATOR (C2.5): the labels are free and exact. Mix them with real ones.

Ask: "The robot has to find open drawers. Which pictures do you need?" Open, half open, closed, empty, full, from below, at night, and furniture without drawers.`,
  );
  {
    const L = [
      ['Pictures', 'From the camera of your robot, at its height, at all times of the day', X.S, md.MdPhotoCamera],
      ['Labels', 'Draw boxes, or let a large model draw them and correct its mistakes', X.T, md.MdDraw],
      ['Train', 'Start from a trained network. Show it empty scenes too', X.A, md.MdModelTraining],
      ['Drive', 'Collect every picture where it was wrong', X.OK, md.MdSmartToy],
    ];
    for (const [i, r] of L.entries()) {
      const x = 0.6 + i * 3.11,
        w = 2.8;
      D.card(s, x, 1.45, w, 3.0);
      D.dot(s, x + w / 2 - 0.4, 1.65, 0.8, r[2], '');
      await D.icon(s, r[3], x + w / 2 - 0.25, 1.8, 0.5, 'FFFFFF', r[0]);
      D.txt(s, `${i + 1}  ${r[0]}`, { x: x + 0.05, y: 2.55, w: w - 0.1, h: 0.42, fontSize: 20, bold: true, align: 'center' });
      D.txt(s, r[1], { x: x + 0.15, y: 3.05, w: w - 0.3, h: 1.35, fontSize: 17, align: 'center' });
      if (i < 3) D.line(s, x + w + 0.02, 2.05, x + 3.09, 2.05, { w: 3, arrow: true });
    }
    const x4 = 0.6 + 3 * 3.11 + 1.4;
    D.line(s, x4, 4.45, x4, 4.85, { w: 2.5, color: X.OK });
    D.line(s, 2.0, 4.85, x4, 4.85, { w: 2.5, color: X.OK });
    D.line(s, 2.0, 4.85, 2.0, 4.5, { w: 2.5, color: X.OK, arrow: true });
  }
  D.txt(s, ['Most of the work is in this circle, not in the training itself. The most useful pictures are the ones where your robot was wrong yesterday.'], { x: 0.6, y: 5.25, w: 12.13, h: 0.95, fontSize: 19 });

  s = D.slide(
    'Text left',
    'Keep the test pictures apart',
    [
      'You want to know how good your detector is. So you keep some pictures for the test and train with the others.',
      'Two pictures from the same drive are almost the same picture. If one is in the training and one in the test, the detector has already seen the answer. The result looks good, until the robot enters another room.',
      'So split by **day** or by **room**, never at random.',
    ],
    `SPLIT (2 min)
In the drawing every small square is one picture. Each row is one drive. Filled: training. Empty: test.

This mistake is common in student reports: 99 percent in the test, and the detector fails on the robot.

Ask: "Your data comes from three offices. How do you split?" Train with two offices and test in the third. Even better: do it three times, with each office once as the test.

The same rule holds for people: the voice, the face or the walk of one person must not be in both parts.`,
  );
  {
    const col = [X.S, X.T, X.P, X.A];
    [
      ['At random: the test repeats the training', (r, c) => [2, 7, 5, 9][r] === c || [6, 1, 10, 4][r] === c, X.A, 'too good to be true'],
      ['By room: the test is new', (r) => r === 3, X.OK, 'tells you the truth'],
    ].forEach((q, j) => {
      const y0 = 1.35 + j * 2.65;
      D.card(s, 5.7, y0, 7.03, 2.5);
      D.txt(s, q[0], { x: 5.95, y: y0 + 0.1, w: 6.5, h: 0.4, fontSize: 18, bold: true, color: q[2], valign: 'middle' });
      for (let r = 0; r < 4; r++) {
        D.txt(s, `Room ${r + 1}`, { x: 5.95, y: y0 + 0.6 + r * 0.45, w: 0.95, h: 0.36, fontSize: 15, valign: 'middle' });
        for (let c = 0; c < 12; c++) {
          const t = q[1](r, c);
          s.addShape(S.rect, { x: 6.95 + c * 0.47, y: y0 + 0.62 + r * 0.45, w: 0.36, h: 0.32, fill: t ? { color: 'FFFFFF' } : { color: col[r] }, line: { color: col[r], width: t ? 2.5 : 1 }, objectName: t ? 'Test picture' : 'Training picture' });
        }
      }
    });
    D.txt(s, 'Filled: training.  Empty: test.', { x: 5.7, y: 6.62, w: 7.03, h: 0.3, fontSize: 14, color: X.G });
  }

  // ──────────────── C3.5, second half: masks for a robot
  await require('./C3_part1_deck_slides_masks.js')(H);

  // ════════════════ exercise
  D.section('This week in simulation', '');
  s = D.slide(
    'Text left',
    'This week: find the charging station',
    [
      'A robot with one simple camera stands in a room. It has to park **30 cm in front of marker 7**, straight. Next to it a shelf carries marker 3.',
      'The marker detector is written for you, in about 70 lines of Python.',
      'The program that you get does not park well: one number in it is only a guess, and one function is switched off.',
      '**First a guess, on paper:** does the robot stop too early or too late? The first run starts by itself. Then open //find_the_dock.wbt// in Webots. A **control panel** opens in your browser.',
    ],
    `THE EXERCISE (2 min)
Show the recording. On the left, top: the picture of the robot, then the outline that the program found, then the way of the robot seen from above. The recording shows experiment 3, the version that docks.

"Docked" means: 28 to 32 cm, less than 3 cm beside the middle line, turned by less than 5 degrees, and marker 7.

THE GUESS COMES FIRST: the simulation starts as soon as the world is open. So the class writes down the first answer (experiment 1) before anybody opens it.

Nothing is graded. The README explains each step. You can also change the program dock.py.`,
  );
  await fig(s, G + 'C3_part1_slide46_simulation_ex1.gif', 'Recording: a small robot drives to a green charging station with a marker while the picture of its camera and its path are shown', {
    key: 'Goal: **30 cm** in front of the marker, in the middle, looking straight at it. At the end the console says how well it parked.',
  });

  s = D.slide(
    'Text left',
    'From pixels to metres in the program',
    [
      'You know all lines of this function:',
      '**forward** is “f × size / pixels” (C3.6).',
      '**left** is the way back for the side (C3.1). Pixel 160 is the middle of this camera.',
      '**angle** compares the left and the right edge (C3.6). max and min keep the value between −1 and 1. Noise can push it outside, and asin would then stop the program.',
      'The camera has 320 × 240 pixels and an opening angle of 60°. **Calculate the right F before you start.**',
    ],
    `THE CODE (3 min)
Read the function with the class, line by line. The names are the names in the file dock.py. There the last two calculations stand in one line.

WHY max AND min: far away the edges are only about 15 pixels high. If one is measured as 15 and the other as 16 pixels, the difference over TAG is 277 x (1/15 - 1/16) = 1.15. No angle has this sine. Such a value means that the measurement is too coarse for an angle.

THE RIGHT F (let the class calculate first): half of the picture is 160 pixels wide and belongs to half of the angle, 30 degrees. F = 160 / tan 30 degrees = 277. The picture has half as many columns as the one of our cup camera, so F is half of 554.

AFTER THE PREDICTIONS of the next slide: with F = 200 the program calculates distances that are too small. It stops when it calculates less than 0.305 m. The real distance is then 277 / 200 x 0.305 = 0.42 m. So it stops too early.

"left" is positive to the left, because in the body frame of a robot y points to the left (A2). That is why the formula has 160 - tag.u.

IF SOMEBODY READS ON in dock.py: a small marker gives angles that jump (slide "Far away the angle flips"). So the program uses the angle only below 1.5 m, and it takes the middle one of the last nine angles, the median. It does not take the average. And it never steers more than 20 degrees away from the marker, because the marker has to stay in the picture.`,
  );
  D.code(
    s,
    `from math import asin

F = 200        # focal length in pixels: a guess
TAG = 0.16     # black square of the marker, metres

def where_is(tag):
    forward = F * TAG / tag.height
    left = (160 - tag.u) / F * forward
    left_edge  = F * TAG / tag.height_left
    right_edge = F * TAG / tag.height_right
    sine = (left_edge - right_edge) / TAG
    angle = asin(max(-1.0, min(1.0, sine)))
    return forward, left, angle`,
    5.7, 1.3, 7.03, 3.75, 15,
  );
  formula(s, 'C3_part1_eq_dockf', 'Half of the picture (160 pixels) belongs to half of the angle (30°)', 5.7, 5.2, 7.03, 1.4, { fs: 24, split: 3.4, size: 17 });

  // pictures: C3_shared_panel_pictures.py C3_1
  s = D.slide(
    'Text left wide',
    'The control panel: six numbers',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'The robot appears on a map. Below it you see the distance that the robot calculates, and the real one.',
      'Under **Your own values** you can change the six numbers yourself. They also stand at the top of **dock.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. Every finished run becomes a line in the table at the bottom of the page.

THE MAP: orange is the way of the robot. The violet point is the place where the calculated marker stands in the room. If F and TAG are right, it stays near the marker that the robot looks for: at the green station with DOCK = 7, at the shelf with DOCK = 3. The small green circle is the place where the robot should stand at the end.

"Fast" at the top runs the simulation faster than real time. "Real time" is better for watching.

THE PROGRAM: controllers/dock/dock.py. The six values at the top have the same names as in the table on this slide. Whoever prefers the program changes them there, saves the file, and resets the simulation. The panel never changes the file.

If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.`,
  );
  D.table(
    s,
    [
      ['In dock.py', 'Start value', 'What it is'],
      ['**F**', '200 pixels', 'Focal length: a guess'],
      ['**TAG**', '0.16 m', 'Edge of the black square'],
      ['**USE_ANGLE**', 'False', 'True: come in along the middle line'],
      ['**DOCK**', '7', 'Number of the marker'],
      ['**STOP_AT**', '0.30 m', 'Distance in front of the marker'],
      ['**LIGHT**', '1.0', '1 is day, 0 is night'],
    ],
    { x: 0.6, y: 3.75, w: 6.1, colW: [1.7, 1.3, 3.1], fs: 14, rowH: 0.41 },
  );
  await D.fit(s, A + 'C3_part1_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks where the robot stops with F = 200 pixels, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `PREDICT (3 min)
Let the students write down one prediction for each experiment before they run anything. The right F from the last slide is 160 / tan 30 degrees = 277.1.

In the control panel: choose the number of the experiment. It sets everything that it needs. In the program: change the line, save the file, reset the simulation.

Experiments 4 to 6 start from the program of experiment 3. The panel does this by itself.

HINTS, only if somebody asks:
2: F appears in the formula of the distance. Does it change the direction from which the robot comes?
4: 0.24 m is the edge of the white paper. The black square has 0.16 m.
6: read find_tags() in tools.py and look for the limit between black and white.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Line in dock.py', 'Think first'],
      ['**1**  As delivered', 'F = 200', 'Does it stop too early or too late?'],
      ['**2**  The right focal length', 'F = 277.1', 'What gets better, and what does not?'],
      ['**3**  Use the two edges', 'USE_ANGLE = True', 'The robot comes from the right. Which edge **looks** longer?'],
      ['**4**  The wrong size', 'TAG = 0.24', 'Where does the robot want to stop now?'],
      ['**5**  The wrong marker', 'DOCK = 3', 'How well will it park?'],
      ['**6**  Less light', 'LIGHT = 0.4', 'Does a black and white marker need light?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 3.0, 5.23], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'Write down your six answers. Then run the experiments. Experiments 4 to 6 keep the changes of 2 and 3.', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Six experiments: what we measured',
    null,
    `RESULTS (3 min). Show this slide only after the experiments.
All values measured in Webots R2027a with the exercise world.

WHAT THE NUMBERS MEAN. Distance: from the camera to the marker in a straight line. Beside the middle: how far the middle of the robot is from the middle line of the marker. Turned: the angle between the viewing direction of the robot and the straight line to the wall. The program itself stops when its calculated distance ahead is below 30.5 cm.

1. The calculation says 277 / 200 x 30.5 = 42 cm, the robot stopped at 43.
2. The distance is right. Direction and position are not, because the robot still comes from the side.
3. Docked, after 11 seconds. We also started it from 13 other places, up to 1.1 m beside the middle line: it docked from 12 of them.
4. The robot calculates distances that are 1.5 times too large. It wants to go to 20 cm. The camera is 20 cm above the floor, the upper edge of the marker 32 cm. From about 28 cm on, this edge is above the picture. For the next 3 cm the program still reads the number, but the black square is cut off, so its height comes out too small: at 25 cm the robot calculates 40 cm, 1.6 times too much. At 24 cm it can no longer read the marker. The robot stops, waits for 13 seconds, then turns to search. After 40 seconds the run ends: not docked. The table shows the place before the search.
5. It parks well, at the shelf. One wrong digit, and the robot does the wrong thing with high accuracy.
6. The program uses one single limit between black and white for the whole picture. The bright sky above the wall pulls the limit up to 175 (from 0 = black to 255 = white). The white paper in the dim light has only 174, so it counts as black. The robot waits, turns and searches until the time is over. A person still sees the marker. Step 2 of "Five steps" compares with the neighbourhood for this reason. The README shows a repair in one line.

Ask at the start of the next lecture: "Which result differed from your prediction?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Distance', 'Beside the middle, turned', 'What happened'],
      ['**1**  F = 200', '43 cm', '15 cm, 16°', 'Stops too early'],
      ['**2**  F = 277.1', '**31 cm**', '12 cm, 16°', 'Right distance, but comes from the side'],
      ['**3**  USE_ANGLE = True', '31 cm', '2 cm, 2°', '**Docked** after 11 s'],
      ['**4**  TAG = 0.24', '24 cm', '2 cm, 4°', 'The upper edge of the marker leaves the picture'],
      ['**5**  DOCK = 3', '31 cm', '2 cm, 3°', 'Parks well, but **at the shelf**'],
      ['**6**  LIGHT = 0.4', '–', '–', 'The program never finds the marker'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 1.5, 2.9, 4.53], fs: 17.5, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**F and the size turn pixels into metres.** If one of them is wrong, the robot stops in the wrong place. In the simulation the console tells you. A real robot gets no such message.', { x: 0.6, y: 5.75, w: 12.1, h: 0.85, fontSize: 19 });

  // ════════════════ closing
  D.section('Closing', '');
  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Cover the text, show only the numbers of the topics, and ask five students for one sentence each.

If they remember only one sentence: a camera measures directions, the distance needs extra knowledge.

NEXT, part 2: every number of today had an error. Next time we calculate with it. How sure is the robot? How does it combine wheels, markers and an inertial sensor, if all of them are a little wrong?`,
  );
  takeaway(
    s,
    [
      ['C3.1', 'A pixel is a direction. A second camera, the floor, a known size or a trained network adds the distance.', X.S],
      ['C3.6', 'Four corners of a printed square give the place and the angle. Near it is exact, far away the angle flips.', X.INK],
      ['C3.7', 'Follow corners, let them vote, add up the movements. That is odometry with a camera. It drifts.', X.T],
      ['C3.5', 'A detector gives names, scores and boxes. You choose the threshold, add the distance, and test it on a bad day.', X.A],
      ['C3.5', 'Semantic segmentation gives every pixel a name. Count mistakes for each name, and test in rooms that were left out of training.', X.A],
    ],
    0.95,
    1.06,
  );

  H.quiz(
    [
      {
        name: 'from pixels to metres',
        ask: [
          'A picture is 640 pixels wide, f = 554, the middle is at column 320. A cup is at column 500, 3 m ahead. How far to the right is it?',
          'The camera is 40 cm above the floor and looks straight ahead (horizon at row 240, f = 554). A shoe stands on the floor, its foot is in row 340. How far away is it?',
          'A marker of 20 cm is 50 pixels high (f = 554). How far away is it? And if somebody printed it at 10 cm without telling you?',
          'Why does stereo find the painting but not the white wall next to it?',
        ],
      },
      {
        name: 'markers, movement, detectors, masks',
        ask: [
          'A marker 5 m away gives a different angle in every picture. Why? What can you do?',
          'A door is 80 pixels wide and grows by 16 pixels per second. How long until the robot arrives?',
          'A detector finds 45 of 60 bottles and also marks 5 cups as bottles. How large are precision and recall?',
          'The same detector works on two robots. One mows a lawn and stops for hedgehogs, one picks tomatoes. On which one do you set the lower threshold?',
          'A network for masks gives the right name to 99 of 100 pixels. A cable covers 1 of 100. Which number do you ask for, and where do you test?',
        ],
      },
    ],
    [
      '(500 − 320) × 3 m / 554 = **0.97 m** to the right.',
      '340 − 240 = 100 pixels under the horizon. 0.40 m × 554 / 100 = **2.2 m**.',
      '554 × 0.20 m / 50 = **2.2 m**. With 10 cm it is half as far away: **1.1 m**.',
      'On the wall every small window looks the same, so every shift fits. The painting has **edges**.',
      'Two directions give almost the same corners. Use the angle only **near** the marker, or use two markers.',
      '80 / 16 = **5 seconds**.',
      'Precision 45 / (45 + 5) = **90%**. Recall 45 / 60 = **75%**.',
      '**On the mower.** It misses fewer hedgehogs and stops more often for nothing. **No threshold protects people**.',
      'Ask for the **IoU of the cable**: the network may have missed all of it. Test in **rooms that were not in the training**.',
    ],
    `ANSWERS (4 min)
1. The cup is 500 - 320 = 180 pixels right of the middle. 180 x 3 / 554 = 0.97 m to the right.
2. The foot of the shoe is 340 - 240 = 100 pixels under the horizon. Distance = 0.40 x 554 / 100 = 2.2 m.
3. distance = f x size / pixels = 554 x 0.20 / 50 = 2.2 m. If the marker really is 10 cm wide: 1.1 m, half of it.
4. On the wall every small window looks the same, so every shift fits. The painting has edges.
5. The marker is small in the picture. Two directions (turned to the left or to the right) give almost the same corners, and the noise decides. Use the angle only near the marker, refuse an angle that jumps, or use two markers. The average of both answers is wrong for both.
6. 80 / 16 = 5 seconds.
7. Precision = 45 / (45 + 5) = 90 percent. Recall = 45 / 60 = 75 percent.
8. On the mower. With a lower threshold it misses fewer hedgehogs, and it stops more often for nothing. For the tomatoes a wrong cut is worse than a missed fruit. But no threshold protects people: a detector can always miss somebody. Protection comes from the housing around the blades and from devices that are made and checked for safety (E3), and nobody lets a mower run where children play.
9. If the network says "floor" for every pixel of the cable, 99 of 100 pixels are still right. So ask for the IoU of the cable alone. And ask for rooms that the network has never seen: in our own test the floor fell from 0.97 to 0.55 (the middle values of eight trainings) when a network from one room had to work in other rooms.`,
  );

  D.terms(
    [
      ['Pixel', 'One small square of a camera picture. It holds one number for the brightness, or three for red, green and blue.', 'C3.1'],
      ['Edge', 'A place where the numbers of neighbouring pixels jump. Often the border of a thing.', 'C3.1'],
      ['Ray', 'The straight line along which one pixel looks. Everything on it lands on the same pixel.', 'C3.1'],
      ['Focal length f', 'How strongly the lens enlarges, in pixels: the width in the picture of a thing 1 m wide, 1 m away.', 'C3.1'],
      ['Horizon', 'The row of the picture at the height of the camera. For a camera that looks level it is the middle row.', 'C3.1'],
      ['Stereo', 'Two cameras side by side. The shift of a point between the two pictures gives its distance.', 'C3.1'],
      ['Point cloud', 'All pixels of a depth picture as points in space.', 'C3.1'],
      ['Relative depth', 'What is nearer and what is farther, without metres.', 'C3.1'],
      ['Marker', 'A printed square with a number inside. Its known size gives the distance.', 'C3.6'],
      ['Pose', 'Place and direction together: six numbers.', 'C3.6'],
      ['Reprojection error', 'The distance, in pixels, between where a point is seen and where it should appear for the calculated pose.', 'C3.6'],
      ['Corner', 'A small part of the picture that changes when it is moved in any direction. Easy to find again.', 'C3.7'],
      ['RANSAC', 'Try a few random points, count how many others agree, keep the answer with the most votes.', 'C3.7'],
      ['Optical flow', 'How far each point moves from one picture to the next.', 'C3.7'],
      ['Visual odometry', 'The way of a robot, added up from the movements between its camera pictures.', 'C3.7'],
      ['Drift', 'An error that grows with the way, because every step is built on the one before.', 'C3.7'],
      ['Detector', 'A neural network that gives a name, a score and a box for each thing it finds.', 'C3.5'],
      ['Threshold', 'The lowest score that the robot accepts. You choose it.', 'C3.5'],
      ['Recall, precision', 'Recall: share of the real things that were found. Precision: share of the boxes that are right.', 'C3.5'],
      ['Non-maximum suppression', 'The clean-up after a detector: keep the box with the highest score, delete the others on the same thing.', 'C3.5'],
      ['IoU', 'Common area of two boxes or two masks, divided by the area that they cover together. 1 is a perfect fit.', 'C3.5'],
      ['Mask', 'All pixels that belong to one thing. More exact than a box.', 'C3.5'],
      ['Segmentation', 'Giving a name to every pixel (semantic) or a mask to every thing (instance).', 'C3.5'],
      ['Label', 'The right answer that a person or a simulator gives for a training picture.', 'C3.5'],
      ['Void label', '“I do not know”: a pixel without a sure name. It does not count in the training.', 'C3.5'],
      ['Weight of a name', 'How strongly the training punishes a mistake at this name. Useful for names with few pixels.', 'C3.5'],
      ['Free distance', 'How far the robot can go in one direction until the floor ends.', 'C3.5'],
      ['Median', 'The value in the middle when all values stand in order. A few wrong values hardly change it.', 'C3.5'],
    ],
    `WORDS OF THIS LECTURE
For reading at home, or as a quiz: one student reads the explanation, the others say the word.

The same words with the same explanations are in the glossary of the book.`,
  );

  D.sources(
    [
      {
        head: 'Books, courses and tutorials',
        ids: [
          ['szeliski2022', 'Free PDF from the author'],
          ['corke2023', 'With Python code'],
          'hartley2004',
          'scaramuzza2011',
          ['stachniss_teaching', 'Free videos'],
        ],
      },
      { head: 'Camera and stereo', ids: ['zhang2000', 'opencv_calib', 'hirschmuller2008', 'scharstein2002', 'matthies1987', 'kendall2017', 'lipson2021', 'wen2025', 'qi2017'] },
      { head: 'Depth from one picture', ids: ['eigen2014', 'ranftl2022', 'lin2025', 'da3_github', 'bochkovskii2025', 'depthpro_license'] },
      { head: 'Markers and pose', ids: ['garridojurado2014', 'olson2011', 'wang2016', 'krogius2019', 'opencv_aruco', 'apriltag_github', 'lepetit2009', 'collins2014', 'gao2003', 'schweighofer2006', 'amazon_robots'] },
      {
        head: 'Points, movement, two pictures',
        ids: ['harris1988', 'shi1994', 'lucas1981', 'lowe2004', 'rublee2011', 'detone2018', 'sarlin2020', 'lindenberger2023', 'fischler1981', 'longuet1981', 'hartley1997', 'nister2004', 'longuet1980', 'teed2020', 'lee1981', 'srinivasan1991', 'maimone2007', 'maimone2022'],
      },
      {
        head: 'Detectors and masks',
        ids: ['redmon2016', 'ge2021', 'yolox_github', 'jocher2026', 'yolo26_launch', 'ultralytics_license', 'sapkota2025', 'ren2017', 'carion2020', 'lin2020', 'rezatofighi2019', 'lin2014', 'cocoapi_eval', 'everingham2010', 'guo2017', 'hinton2015', 'long2015', 'ronneberger2015', 'he2017', 'kirillov2023', 'carion2025', 'sam3_github'],
      },
      {
        head: 'Masks for a robot',
        ids: ['wang2019drivable', 'zeng2018suction', 'yun2022', 'caporali2022', 'bescos2018', 'cordts2016', 'hse_cables', 'milletari2016', 'eigen2015', 'sudre2017', 'xu2023pidnet', 'pidnet_code', 'cheng2022', 'kerssies2025', 'eomt_code', 'simeoni2025', 'norouzi2026'],
      },
      { head: 'Software and icons', ids: ['opencv', 'onnxruntime', 'material_icons'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures and animations were drawn, simulated or rendered by us. The room, the cup and the furniture are our own models',
          'The boxes come from YOLOX (Megvii, Apache License 2.0), unchanged, run by us with ONNX Runtime. No photo of its training data is shown',
          'Markers: ArUco dictionary 4 × 4, 50 numbers, generated with OpenCV',
          'The networks for masks were trained by us on simulated rooms, from zero',
          'All numbers for accuracy were measured by us on simulated pictures. Real cameras are usually a little worse',
        ],
      },
    ],
    `SOURCES
Figures and animations not listed here were drawn, simulated or rendered for this course.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).

The calculations can be repeated: C3_part1_numbers.py prints the numbers of the slides.

THE NETWORKS FOR MASKS have their own programs.
To verify the results that come with the course: C3_part1_masks_table.py calculates every median, range and test again from the results of the single trainings. It takes a few seconds.
To repeat the experiment: C3_part1_masks_rooms.py into=FOLDER makes the pictures, then C3_part1_masks_training.py all into=FOLDER trains and tests everything from the beginning, with its own file of results. This takes about an hour and a half on a laptop with a graphics unit, and the last digits can differ.`,
  );
};
