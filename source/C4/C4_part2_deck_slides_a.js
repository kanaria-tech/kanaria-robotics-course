// first part of deck C4_2: opening, C4.5, C4.6
// Running example: the museum of part 1 (16 x 10 m, one round 31 m). All own numbers: C4/C4_part2_numbers.py, stored in C4_part2_measured.json
module.exports = async (H, M) => {
  const { D, X, A, G, S, src, opener, big, box, rows, roadmap, fig, formula, cites, bars, last, HX, T } = H;
  let s;
  const E = 'C4_part2_eq_',
    P = A + 'C4_part2_',
    V = G + 'C4_part2_';
  D.section('Opening', '');

  D.slide(
    'Opening',
    'Eyes, lasers and words',
    ['Introduction to Robotics, lecture C4, part 2', 'Moving without wheels, maps with colours, places by words', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
The dinosaur of our museum grows out of single dots. From left to right you see four kinds of memory: a few points, a cloud, a surface with colours, and at last words such as "dinosaur" and "painting". This is also the order of today.

Ask: "Which of the four could you draw by hand after one visit?" Most people remember names and rough places, almost no exact distances. A robot starts from the other end.

HOW C4 IS DIVIDED
Part 1 (C4.1 to C4.4): kinds of maps, drawing a map while being lost, finding the place, the map of costs.
Part 2, this deck: moving with cameras and 3D lasers, dense maps, words, and how to measure all of it (C4.5 to C4.9).

TWO LAYERS
The main slides need school maths only. The slides "Go deeper" at the end (C4.G11 to C4.G25) hold the formulas, the algorithms and the literature. A violet button at the bottom of a main slide jumps to them, and a button there jumps back.

The full lecture takes about ${T.total} minutes with the questions at the end, that is a little more than five lessons of 45 minutes. The five topics can be taught on different days.

SHORT VERSION (90 minutes): the opening; in C4.5 the corners, the two pictures, the museum or the model, the push, the four pictures and eyes with inner ear; in C4.6 pair and move, the corridor and "the laser can notice it"; in C4.7 the row of cubes and the blobs; in C4.8 the arrows, the threshold and the veto; in C4.9 the best fit and "one drive, four numbers"; the exercise.

If you leave out C4.7 or C4.8, nothing else is missing. The exercise needs C4.6 and C4.9.`,
  );

  s = D.slide(
    'Title only',
    'Questions of today',
    null,
    `QUESTIONS (2 min)
Read the five questions with the class. Take a vote on the first one: "Can a robot measure in metres with one camera?" Do not say who is right.

The thread of the lecture: every method works until its assumption is broken, and most of them do not say so. So for each method ask three things. What does it measure? When is it blind? How can it notice that?

WHAT WE USE FROM BEFORE: pose, scan, drift, loop closure and springs from part 1, camera and laser from A3.2, the inertial sensor from A3.1. Each of them is repeated in one sentence.`,
  );
  roadmap(
    s,
    [
      ['C4.5', 'How does a camera know how far it moved?', 'Corners, two pictures, the missing metre, recognising a place', T['C4.5'] + ' min', X.S],
      ['C4.6', 'How does a laser know it?', 'Scans on scans, a corridor without length, a scan that is bent', T['C4.6'] + ' min', X.T],
      ['C4.7', 'What if the map should look like the world?', 'Cubes that know their distance, soft coloured blobs', T['C4.7'] + ' min', X.A],
      ['C4.8', 'Can you send a robot somewhere with words?', 'Meaning as an arrow, searching in an unknown home, who decides', T['C4.8'] + ' min', X.G],
      ['C4.9', 'How good is it?', 'Four ways to count one error, public recordings', T['C4.9'] + ' min', X.INK],
    ],
    12.13,
    0.82,
    0.92,
    1.3,
  );
  D.txt(s, '**This week in simulation:** a cart loses ten metres of a corridor, and its laser does not notice.', { x: 0.6, y: 6.0, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Text left',
    'No wheels, no map',
    [
      'The robot of part 1 counted the turns of its wheels. A flying robot has nothing to count.',
      'Satellites do not help either: their signal does not come through the roof.',
      'What is left? Pictures from a camera, distances from a laser, and a small sensor that feels pushes and turns.',
      'So this is the question of today: **how can a robot know from pictures or laser points alone how far it has moved? And when must it not trust the answer?**',
    ],
    `NO WHEELS (2 min)
The picture is computed in our virtual museum. The small robot with four propellers is our second character today. The round robot of part 1 stays in the story, too: we take its wheels away.

Walking robots, drones, headsets and hand-held scanners all have this problem. Some robots on wheels as well, when their wheels slip on sand or on a wet floor.

DEMONSTRATION: let a student close one eye, walk a few steps and say how far the door is. How does he know? He knows how large doors are. We come back to this.

Satellite navigation is explained in A3.2. In a building its signal is too weak or comes from reflections.`,
  );
  await fig(s, P + 'opening_flyer.jpg', 'A small flying robot with four propellers hovers in front of the green dinosaur in the dark museum', {
    key: 'It has a camera, a laser and an inertial sensor. It has **no wheels to count**.',
  });

  s = D.slide(
    'Title only',
    'Three ways to feel a movement',
    null,
    `THREE SENSORS (3 min)
Let the students fill in the last column before you show it.

CAMERA (A3.2, C3.1): one picture is a list of directions. The distance is missing.
LASER (A3.2): real distances in metres, but only of what stands around it.
INERTIAL SENSOR (A3.1): an accelerometer and a gyroscope in one small chip. The accelerometer feels pushes, the gyroscope feels turning. To get a way out of it you must add up twice, and every small error is added up as well.

WHEELS are in the last row for comparison. Our robot has none today.

Ask: "Which two would you combine?" The answer of most products: camera or laser, together with the inertial sensor. Their weak points are different.

The word odometry comes from Greek: hodos, the way, and metron, the measure. Today people also say visual odometry and laser odometry: adding up small movements, with any sensor. The result drifts. SLAM estimates the pose and the unknown map together. Its programs also recognise old places, and this makes the drift small again.`,
  );
  D.table(
    s,
    [
      ['Sensor', 'What it measures', 'Strong', 'Blind when'],
      ['**Camera**', 'Directions to things, no distances', 'Cheap and light, sees many details', 'It is dark, or the wall is white'],
      ['**Laser**', 'Distances to walls and things', 'Exact, works in the dark', 'The place looks the same everywhere'],
      ['**Inertial sensor**', 'Pushes (start, brake, curve), and turning', 'Fast, needs nothing around it', 'It adds up its own small errors for seconds'],
      ['Wheels (part 1)', 'Turns of the wheels', 'Exact over a few metres', 'They slip, or there are none'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 3.4, 3.3, 3.23], fs: 18, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  last(s, 'Every sensor is blind somewhere. The blind spots are **different**, so sensors help each other.', 5.7);

  s = D.slide(
    'Text left',
    'Four steps that you know from part 1',
    [
      'The steps of part 1 come back today, with other sensors.',
      '**Guess:** where should I be now?',
      '**Compare:** do the new measurements fit to the old ones?',
      '**Correct:** move the guess until they fit.',
      'These three run for every picture or scan. Their small errors add up: the way **drifts**.',
      '**Recognise:** have I been here before? Then share the error over the whole way. Only some programs do this.',
    ],
    `REMINDER OF PART 1 (2 min)
In part 1 the guess came from the wheels, the comparison was scan matching, and the recognition was loop closure with springs.

The museum of part 1: 16 x 10 m, a ring of halls around a closed office, one round is 31 m. At the last place of the round the wheels alone were wrong by 2.95 m, the cheap laser by 1.26 m. (Wrong means: distance between the believed and the true place. The robot stopped half a metre before its start.) After the recognition 2 cm were left.

NOT EVERY PROGRAM HAS STEP 4. Guess, compare and correct make the odometry. A program that also recognises places can repair the drift. KISS-ICP (C4.6) has only the first three.

These numbers come back in C4.9, and there you will see that they describe an unlucky drive.

Ask: "Which of the four steps is missing in a pedometer?" Compare, correct and recognise. It only guesses.`,
  );
  [
    ['Guess', 'I move as before, or: the inertial sensor says so', X.G],
    ['Compare', 'corners in pictures, points of scans', X.S],
    ['Correct', 'the pose, and the map with it', X.T],
    ['Recognise', 'this hall looks like the one ten minutes ago', X.A],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.32;
    D.dot(s, 5.8, y + 0.2, 0.72, r[2], String(i + 1), { fs: 24 });
    D.card(s, 6.75, y, 5.98, 1.12);
    D.txt(s, r[0], { x: 7.0, y: y + 0.1, w: 5.5, h: 0.45, fontSize: 22, bold: true, color: r[2] });
    D.txt(s, r[1], { x: 7.0, y: y + 0.58, w: 5.5, h: 0.42, fontSize: 17 });
  });

  s = D.slide(
    'Title only',
    'What do you want from a map?',
    null,
    `THREE MAPS (3 min)
Three memories of the same view, computed from the same rendered picture.

SPARSE: 892 corner points. For us it is hard to recognise anything (the bow in the middle is the back of the dinosaur). For a robot it is enough to find its place. But it cannot drive with it: no point does not mean free space.
DENSE: every surface, without colour. Now the robot knows where it can drive and where an arm fits.
LIKE A PHOTO: colours and light. A person can walk through it on a screen.

The sizes are rough classes for one room. C4.7 calculates them for our museum.

Ask: "Which one does a vacuum cleaner with a camera use?" The first one for its place, and a flat grid for driving. "Which one would you use to show a flat to a friend?" The last one.`,
  );
  await D.fit(s, P + 'opening_three_maps.png', 0.6, 1.3, 12.13, 3.65, 'The same view of the dinosaur as single points, as a grey surface and as a coloured picture');
  D.table(
    s,
    [
      ['', 'Some points (C4.5, C4.6)', 'Surfaces (C4.7)', 'Like a photo (C4.7)'],
      ['**The question**', 'Where am I?', 'Can I go there? Does my arm fit?', 'What does it look like from there?'],
      ['**Size of a room**', 'less than a megabyte', 'some megabytes', 'some hundred megabytes'],
    ],
    { x: 0.6, y: 5.1, w: 12.13, colW: [2.3, 3.1, 3.4, 3.33], fs: 17, rowH: [0.42, 0.5, 0.5] },
  );

  D.courseMap(
    'C4',
    `WHERE WE ARE (1 min)
C4 uses the sensors of A3 and the cameras and filters of C3. If your class has not done C3 yet, nothing is missing: the main slides explain every word.

C5 plans on the maps of today. C8 comes back to our museum and asks what a robot should do when it is not sure where it stands. D1 and D3 explain the networks that appear here for the first time.`,
  );

  // ════════════════ C4.5
  D.section('C4.5 Visual and visual-inertial SLAM', 'C4.5');
  s = opener(
    'C4.5',
    'A robot that navigates with its eyes',
    ['A camera costs little and weighs a few grams. It sees thousands of details, but no distances.'],
    `About ${T['C4.5']} minutes`,
    `TRANSITION (1 min)
The animation shows what a program for visual SLAM stores: no walls, only small points on things that catch the eye. The white pyramid is the camera. The yellow points are the ones that it sees at this moment.

Why cameras? Drones, phones, headsets and many home robots have no room for a laser. A camera also sees text, colours and faces.

Ask: "What do you look at when you want to find the way back?" Doors, signs, a strange lamp. Nobody remembers white walls. The program does the same.`,
  );
  await D.fit(s, V + 'topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a camera travels through a museum of points and sees those in front of it');

  s = D.slide(
    'Text left',
    'Follow the corners',
    [
      'A white wall looks the same everywhere. A **corner** does not: move a small window over it, and the picture in the window changes in every direction.',
      'So a corner can be found again in the next picture.',
      'The program follows some dozens of corners. The tails show where they came from.',
      'Near points move fast through the picture, far points move slowly.',
      'This pattern tells how the camera has moved.',
    ],
    `CORNERS (3 min)
This is a real calculation. The pictures are rendered in our museum, the corners are found and followed with functions of the free library OpenCV. Orange circles are new corners, green ones have been followed for more than eight pictures. Watch the counter: in front of a white wall the number falls, because there is nothing to hold on to.

DEMONSTRATION: hold a finger in front of your face and move your head to the left and right. The finger jumps, the wall behind it hardly moves. This difference contains the distance. The word for it is parallax.

HOW IT WORKS is a topic of C3.1: C3.G2 (how a corner is found) and C3.G3 (how it gets a description, so that it can be found again after a long time).

Ask: "Which places in this room are corners for a camera?" The edges of posters, letters, the corners of windows. Not the middle of the board.`,
  );
  await fig(s, V + 'topic5_corners.gif', 'Animation: circles with tails follow corners of paintings and exhibits while the camera drives through the museum', {
    key: 'Follow points that can be **found again**.',
    src: `Following corners: ${cites('lucas1981', 'shi1994')}. Pictures rendered in our museum.`,
  });

  s = D.slide(
    'Text left',
    'Two pictures, one point',
    [
      'One picture gives the **direction** to a point. The distance is missing.',
      'The robot flies one step to the side and takes a second picture. Now there are two directions, and they cross at the point.',
      'In the picture the point has moved. The farther away it is, the smaller this **shift**.',
      'Turning on the spot does not help: then the shift does not depend on the distance.',
    ],
    `TWO DIRECTIONS (3 min)
The formula gives the DEPTH: the distance measured straight ahead, along the direction of view. A point that is 5 m ahead and 3 m to the side has the depth 5 m, but it is 5.8 m away from the camera.

f is the focal length of the camera, measured in pixels. It says how strongly the lens enlarges (C3.1, C3.G1). Here f = 600. The step and the depth are in metres, the shift is in pixels.

Calculate on the board: the robot moves 1 m to the side, a corner of the painting shifts by 120 pixels. 600 x 1 / 120 = 5 m.
Second example: the same step, a shift of 60 pixels: 10 m. Half the shift, twice the depth.

The formula is exact when the camera moves to the side and does not turn. In general the computer lets two rays cross (triangulation, C3.G4).

A STEP FORWARDS also works, but not for the point exactly ahead. Example: a point 1 m to the side and 5 m ahead is seen 600 x 1 / 5 = 120 pixels beside the middle. After 1 m straight ahead it is seen at 600 x 1 / 4 = 150 pixels. From the two numbers and the step: 1 m x 150 / (150 - 120) = 5 m.

EVERYDAY LIFE: this is why a phone asks you to move it to the side when a program for virtual furniture starts.

Ask: "Which points get the worst depth when the robot moves straight ahead?" The ones in front of it. Their direction hardly changes.`,
  );
  await D.fit(s, P + 'topic5_two_views.png', 5.7, 1.35, 7.03, 3.1, 'Two cameras close together leave a long area of doubt around a point, two cameras far apart a small one');
  formula(s, E + 'dist', null, 5.7, 4.65, 7.03, 1.2, { fs: 22 });
  D.txt(s, 'f: focal length of the camera in pixels, here 600. Depth: the distance straight ahead.', { x: 5.7, y: 5.92, w: 7.03, h: 0.62, fontSize: 16, color: X.G });

  s = D.slide(
    'Text left',
    'A small step leaves a large doubt',
    [
      'No pixel is exact. Let the shift be wrong by **1 pixel**. What happens to a point that is 5 m away?',
      'After a step of 10 cm the shift is only 12 pixels. One pixel more or less changes the distance by about 42 cm.',
      'After a step of 1 m the shift is 120 pixels. Now the same pixel changes it by 4 cm.',
      'Ten times the step, a tenth of the doubt.',
      'So at the start, when the robot has hardly moved, its map is vague.',
    ],
    `DOUBT (3 min)
The rule for a step to the side: doubt = depth x depth / (f x step), for one pixel (C3.G5 derives it). With 5 m, f = 600 and a step of 0.1 m: 25 / 60 = 0.42 m.

Calculate it directly: shift 12 pixels gives 5 m. Shift 11 pixels gives 600 x 0.1 / 11 = 5.45 m. Shift 13 gives 4.6 m. About 42 cm on both sides.

THE DISTANCE COUNTS TWICE: a point at 10 m has four times the doubt of a point at 5 m. So visual maps are good near the robot and vague far away.

Ask: "Then why not wait for a very large step?" Because then the camera sees other things, or the same corner from a side on which it looks different. A program needs a middle way. This is one reason for the keyframes in a few slides.

Two cameras side by side have a fixed step, for example 12 cm. That is good for near things and poor for far ones.

DOES IT HAVE TO BE A STEP TO THE SIDE? No. A step forwards also shifts the points beside the way (example in the notes of the last slide). But a step to the side shifts all near points, also those in front of the robot. A turn alone gives nothing.`,
  );
  bars(s, ['step of 5 cm', 'step of 10 cm', 'step of 50 cm', 'step of 1 m'], [83, 42, 8.3, 4.2], 5.7, 1.3, 7.03, 4.2, {
    title: 'Doubt about a point at 5 m, for one wrong pixel (cm)',
    cols: [HX.a],
    hi: 95,
    fmt: '0.#" cm"',
    alt: 'Bar chart: 83, 42, 8.3 and 4.2 centimetres of doubt for steps of 5, 10, 50 and 100 centimetres',
  });
  D.card(s, 5.7, 5.65, 7.03, 0.95);
  D.txt(s, 'To see distances, a camera has to **move**. A step to the side helps most.', { x: 5.95, y: 5.65, w: 6.55, h: 0.95, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Text left',
    'A real museum or a model?',
    [
      'Film studios have used this for a hundred years: a small model near the camera looks like a large building far away.',
      'The formula shows why. If the step and the distance are both 20 times smaller, the shift in the picture is **the same**.',
      'So a robot with one camera gets a map with the right shape, but **without a size**. One unit on its map could be a metre or 5 centimetres.',
      'And the unknown size can slowly change during the drive.',
    ],
    `THE MISSING SIZE (3 min)
Put numbers in: 600 x 1 m / 5 m = 120 pixels. In a model that is 20 times smaller: 600 x 0.05 m / 0.25 m = 120 pixels. The same film.

No clever program can solve this from the pictures alone. The information is not in the film.

DRIFT OF THE SIZE: the program compares each picture with the ones before. A small error of the size is handed on from picture to picture. After a long loop the end of the map can be drawn larger or smaller than its beginning. The recognition of a place repairs this too, if the springs may also stretch.

AND A NETWORK? Networks that guess distances from one picture have seen millions of photos. They know how large doors usually are. That is knowledge, not measurement. In front of a model they are wrong, like you.

Ask: "How could a visitor help the robot?" He could tell it the width of one door.`,
  );
  await fig(s, P + 'topic5_toy.png', 'A camera in front of a large dinosaur and a camera in front of a small model of it take the same picture', {
    key: 'One camera sees **shapes**. It cannot see **metres**.',
  });

  s = D.slide(
    'Title only',
    'What can tell the robot the true size?',
    null,
    `HELP FOR THE SIZE (2 min)
Cover the last column and let the class find the weak points.

TWO CAMERAS: their distance is measured once in the factory. If the frame bends or the robot falls, the calibration is wrong (A3.2, A3.G17).
DEPTH CAMERA: it sends out light and measures. Sunlight is stronger than its light, black velvet gives nothing back, glass lets it through (A3.2).
WHEELS: good on a hard floor.
INERTIAL SENSOR: the cheapest addition, a few grams. How it works and when it does not is the topic of the next three slides.

A KNOWN THING, for example a printed marker of 10 cm (C3.1), is a fifth way.

Ask: "Which one would you put on a drone of 30 grams?" The inertial sensor. It is on board anyway, to keep the drone upright.`,
  );
  D.table(
    s,
    [
      ['One camera and', 'The size comes from', 'Weak point'],
      ['nothing else', 'nowhere', 'Size unknown, and it can change during the drive'],
      ['**a second camera**', 'the known distance between the two', 'Only good for near things'],
      ['**a depth sensor**', 'a direct measurement', 'Sunlight, black cloth, glass'],
      ['**wheels**', 'the counted way', 'Slipping'],
      ['**an inertial sensor**', 'pushes that change: start, brake, curve', 'Fails when the robot moves too smoothly'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 4.3, 4.63], fs: 19, rowH: [0.55, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  last(s, 'The inertial sensor is small and cheap. Phones, headsets and drones use this way.', 5.75);

  s = D.slide(
    'Text left',
    'The accelerometer needs a push that changes',
    [
      'An **accelerometer** feels a push: when the robot starts, brakes or drives a curve. Its unit is metres per second, per second: m/s².',
      'Two robots make the same film, one in the museum and one in the small model.',
      '**Straight on, constant speed:** in the direction of driving both sensors say zero. The size stays unknown.',
      '**Braking and starting:** in the museum the sensor shows a strength of 0.5, in the model only 0.025. Now the size is known.',
      'Gravity alone does not help. It shows where down is, and this is the same in both worlds.',
    ],
    `A PUSH THAT CHANGES (4 min)
Let the animation run once without a word. Then ask: "At which moments could the robot know in which world it is?" Only while it brakes and while it starts again.

THE NUMBERS: the model is 20 times smaller, so the robot in it is 20 times slower and brakes with a 20th: 0.5 / 20 = 0.025 m/s². The film is the same. The animation shows the direction of driving only, with gravity taken out. While braking the sign is minus: -0.5 and -0.025.

ABOUT GRAVITY. You may read that the inertial sensor gives the size "because gravity is 9.81 everywhere". This is not enough. A robot that stands still or drives straight on with constant speed feels exactly 9.81 in every world. Gravity tells two angles, forwards and sideways. The size needs another push, one that changes. A paper of 2026 shows it with the formulas: the information about the size disappears when the acceleration disappears.

"CHANGE OF SPEED" IS NOT THE RIGHT RULE. 1. Drive into a curve of 4 m radius with constant 2 m/s: the push to the side grows from 0 to 2 x 2 / 4 = 1 m/s². The speed is the same, and the size becomes known. 2. Speed up all the time with the same strength: the speed changes all the time, and the size stays unknown, because the sensor also has an unknown constant error. The slide after the next one measures this.

The accelerometer was a topic of A3.1. It feels pushes. That is why it also feels the push of the floor against gravity.

Ask: "Why do drones have this problem less often than robots on wheels?" They shake and tilt all the time.`,
  );
  await fig(s, V + 'topic5_push.gif', 'Animation: a robot in a museum and a robot in a model 20 times smaller make the same film. Only while they brake or start do the two accelerometers show different values', {
    key: 'Straight on with constant speed tells **nothing** about the size. A push that **changes** does.',
    src: cites('hailu2026', 'martinelli2012'),
  });
  D.deeper(s, 'C4.G15', 'What cannot be observed');

  s = D.slide(
    'Text left',
    'One push gives the metre',
    [
      'The robot stands still. Then it speeds up with **0.5 m/s²** for **2 seconds**.',
      'From school: the way is one half, times the acceleration, times the time squared. That is **1 metre**.',
      'In its own map, the camera has moved **4 units** in these two seconds.',
      'So 1 unit is 25 cm. The door that is 3.6 units wide on the map is 90 cm wide.',
      'Now the whole map has metres.',
    ],
    `A WORKED EXAMPLE (3 min)
Do it on the board: 1/2 x 0.5 x 2 x 2 = 1 m. 1 m / 4 units = 0.25 m per unit. 3.6 x 0.25 = 0.90 m.

Then let the class try: 1 m/s² for 1 second, 2 units in the map. Answer: the way is 0.5 m, 1 unit is 25 cm.

WHY "STANDS STILL" IS IMPORTANT. A real accelerometer is always a little wrong, for example by 0.05 m/s². While the robot stands, the sensor shows only this error, and the program can write it down. If the robot is always pushed with the same strength, the program cannot tell which part is the push and which part is the error. The next slide tests this.

The calculation adds up twice: acceleration to speed, speed to way. So the error grows with the square of the time: 0.05 m/s² are 10 cm after 2 seconds, but 2.5 m after 10 seconds. That is why the inertial sensor is used for short pieces only.`,
  );
  D.table(
    s,
    [
      ['', 'Inertial sensor', 'Camera'],
      ['Measures', 'push of 0.5 m/s² for 2 s', 'shape of the way'],
      ['Result', '**1 metre**', '**4 units**'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.4, 3.0, 2.63], fs: 18, rowH: [0.55, 0.75, 0.75] },
  );
  formula(s, E + 'unit', null, 5.7, 3.75, 7.03, 1.45, { fs: 21 });
  D.card(s, 5.7, 5.4, 7.03, 1.1);
  D.txt(s, 'The same way, once in metres and once in units: this gives the **size of the map**.', { x: 5.95, y: 5.4, w: 6.55, h: 1.1, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Measured: 1,000 starts for each way of driving',
    [
      'We simulated a drive of 10 seconds, 1,000 times for each way of driving. The accelerometer has an unknown constant error.',
      '**Straight on, constant speed:** the answer is a lottery. Only 3 of 100 robots are right within 10%.',
      '**Always the same push:** just as bad. Push and error of the sensor look the same.',
      '**Stop and go:** all 1,000 are right, and 977 of them to better than 1%.',
      'A robot can use this: before it starts to work, it moves a little on purpose.',
    ],
    `1,000 STARTS (3 min)
Every point is one simulated drive. The horizontal place says how large the robot takes the world to be. The green strip means: right within 10 percent. Points at the left edge got a size of a tenth or less, even negative.

THE SETTING: 10 seconds. The accelerometer gives 200 values per second with a noise of 0.02 m/s², and a constant error that is drawn anew for each drive (0.05 m/s², one standard deviation). The camera gives 10 poses per second, exact to 5 mm in its own units. The program looks for four numbers: the size, the constant error, the start and the speed. Script: C4_part2_numbers.py, "scale".

WHY ARE THE UPPER TWO ROWS EQUALLY BAD? With constant speed the camera sees no acceleration at all. With a constant push it sees one, but the sensor could have the same constant error. Both leave exactly the same freedom.

STOP AND GO: the largest error of the size in 1,000 drives is 1.4 percent.

If the constant error is known (the robot measured it while standing), the constant push is enough: then 100 of 100 are right. If the program ignores the error, only 18 of 100 are right.

ORB-SLAM3, a program that comes soon, reports for its start: size wrong by 5 percent after 2 seconds, by 1 percent after 15 seconds of movement.`,
  );
  await fig(s, P + 'topic5_size.png', 'Results of 1,000 simulated drives for each way of driving. With constant speed and with a constant push the estimated size lies anywhere, with stop and go it is always right', {
    key: 'Start, brake, drive a curve: the **push has to change**, or the map has no metres.',
    src: 'Own simulation. Shown: 200 of the 1,000 drives in each row.',
  });
  D.deeper(s, 'C4.G14', 'A filter that finds them');

  s = D.slide(
    'Text left',
    'Keep only the important pictures',
    [
      'A camera gives 30 pictures per second. Most of them show nothing new.',
      'The program keeps a picture only when the view has changed enough. Such a picture is a **keyframe**.',
      'Our rule: fewer than 60% of the corners of the last keyframe are still in view.',
      '317 pictures become 39. On straight ways a few are enough. In the curves the robot needs many, because the whole view changes.',
    ],
    `KEYFRAMES (3 min)
Computed with the corners of the animation before. Each triangle is a keyframe with its direction of view. Grey dots are all 317 pictures, one every 10 cm.

THE RULE IS A CHOICE. We repeated the drive 20 times with new noise. Limit 60 percent: 37 to 40 keyframes. Limit 40 percent: 21 to 24. Limit 80 percent: 61 to 65.

What happens to the other pictures? They are used once, to find the pose of this moment, and then forgotten.

WHAT DOES IT MEAN FOR DRIVING? Turn slowly, and turn while driving instead of on the spot.

COMPUTER ENGINEERS know the word from video files: there, too, only some pictures are stored completely.

Ask: "The robot looks at the same painting for an hour. How many keyframes?" One. Without the rule the memory would be full after some minutes.`,
  );
  await fig(s, P + 'topic5_keyframes.png', 'Plan of the museum with 317 places of the camera; 39 keyframes are marked, most of them in the curves', {
    key: 'Grey: all pictures. Orange with a triangle: kept.',
  });

  s = D.slide(
    'Text left',
    'Move cameras and points together',
    [
      'Now there are some keyframes and some points, all a little wrong. Which one should be corrected?',
      '**All of them together.** For every point the program calculates where it should appear in each picture, and compares with where it was seen.',
      'Square all gaps and add them up (Σ). Then move cameras and points until this sum is as small as possible (min).',
      'These are the springs of part 1. This time each spring is a ray of light.',
      'The method is called **bundle adjustment**: it adjusts bundles of rays.',
    ],
    `BUNDLE ADJUSTMENT (4 min)
The animation is a real calculation in the plane: 6 cameras and 12 points, seen 46 times. The first two cameras are known, because pictures alone give no size and no zero point. So 36 numbers are free. The typical gap (root mean square over all rays, C4.9) falls from 134 pixels to 0.5 pixels in about ten steps. Single rays can have a larger gap.

Ask: "Why does it not reach zero?" Each direction was measured with an error of about one pixel. Half of it disappears, because 36 free numbers can also follow a part of the noise. A gap of zero would mean that the program believes all of the noise.

THE FORMULA in words: choose cameras and points so that the sum of all squared gaps between "seen" and "calculated" is as small as possible. A small example for the board: gaps of 3 and 4 pixels give 9 + 16 = 25. Gaps of 1 and 2 pixels give 1 + 4 = 5. The second choice is better.

SIZE IN PRACTICE: during the drive only the newest 10 to 30 keyframes and their points are adjusted. All of them together only after a loop.

HISTORY: the method comes from map making with photos taken from aeroplanes. It was developed there in the 1950s.

LINK TO MACHINE LEARNING: also here a computer changes many numbers so that a sum of errors becomes small. The numbers are places, not weights.`,
  );
  await D.fit(s, V + 'topic5_adjust.gif', 5.7, 1.35, 7.03, 3.65, 'Animation: cameras and points move together until all rays meet the points; the typical gap falls from 134 pixels to half a pixel');
  formula(s, E + 'ba', null, 5.7, 5.15, 7.03, 1.25, { fs: 18 });
  src(s, cites('triggs2000'), 5.7, 6.55, 7.03);
  D.deeper(s, 'C4.G11', 'The matrix behind it');

  s = D.slide(
    'Text left',
    'Does it always work? 1,000 random starts',
    [
      'We repeated it with 1,000 random scenes and bad first guesses.',
      'It never failed. The typical gap was always below **one pixel**.',
      'But the points are still wrong by 7 cm, the cameras by 12 cm. In some runs it is 30 cm and more.',
      'So a small error in pixels does not promise a small error in metres. More pictures and larger steps help.',
    ],
    `1,000 STARTS (2 min)
Each number is the middle of 1,000 runs. In 90 of 100 runs the value lies between the two numbers of the last column. Every run has 12 new points and new noise. Only points that at least two cameras can see are used. "Failed" would mean: the typical gap stays above 5 pixels. Script: C4_part2_numbers.py, "ba".

THE TYPICAL GAP is the root mean square over all rays of one run. It was at most 0.88 pixels in the 1,000 runs. Single rays can be worse: in 786 of the 1,000 runs at least one ray had a gap of more than one pixel, the largest was 3.1 pixels. This is normal, because the error of each direction is a random number with a standard deviation of one pixel.

Before the calculation four of the six cameras are shifted by about 30 cm and turned, and every point is shifted by about 58 cm. The first two cameras stay exactly at their true places: they fix the zero point and the size. The program does not know the other true places. It knows the directions: 47 in the middle, 41 to 54 in 90 of 100 runs (37 to 60 in all).

WHY ARE THE CAMERAS WORSE THAN THE POINTS? The first two cameras are known, and the errors add up towards the last one. It is the drift again. With one more loop, that is, with a camera at the end that sees the points of the beginning, the error would be shared.

Ask: "What would you measure in the real museum to check the map?" One long distance, for example with a tape. The gap in pixels cannot tell you.`,
  );
  D.table(
    s,
    [
      ['Middle of 1,000 runs', 'Before', 'After', '90 of 100 runs'],
      ['Typical gap in the picture', '124 pixels', '**0.5 pixels**', '0.3 to 0.7'],
      ['Error of the points', '58 cm', '**7 cm**', '2 to 28 cm'],
      ['Error of the cameras', '30 cm', '**12 cm**', '4 to 38 cm'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.4, 1.45, 1.5, 1.68], fs: 18, rowH: [0.75, 0.8, 0.8, 0.8] },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.2);
  D.txt(s, 'Fitting well and being right are **two different things**.', { x: 5.95, y: 5.0, w: 6.55, h: 1.2, fontSize: 21, valign: 'middle' });
  src(s, 'Own calculation: 6 cameras, 12 points, about 47 directions, each with an error of 1 pixel (one standard deviation).', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'A picture becomes a list of words',
    [
      'After a long drive the robot wants to know: **was I here before?** It cannot compare thousands of pictures pixel by pixel.',
      'The idea comes from searching in texts. Small patterns around corners are sorted into 220 kinds, and each kind is called a **word**.',
      'Then a picture is a list: 13 times word 1, 9 times word 129, and so on.',
      'Two lists can be compared in a moment. Pictures of the same place have similar lists.',
    ],
    `WORDS FOR PICTURES (3 min)
All values in the picture are calculated: 336 corners of one picture of the tour, 220 words learned from the pictures of the first round. "Word 1" is the corner of a dark frame on a white wall. The museum has many of these.

HOW ARE THE WORDS FOUND? The computer takes thousands of small patterns and forms 220 groups of similar ones (clustering, D1.1). The middle of each group is a word.

RARE WORDS COUNT MORE. The corner of a frame is everywhere, so it says little. The eye of the dinosaur is only in one place. Search engines for texts do the same (C4.G12).

THE ORDER IS LOST. The list does not say where in the picture a word was. "Bag of words" is the technical name: all words are thrown into one bag. So a second test with the places of the corners has to follow.

Real programs use a dictionary of up to a million words.`,
  );
  await fig(s, P + 'topic5_words.png', 'Left: one picture of the museum with small squares around corners, in five colours. Right: the five patterns and how often they occur, 13, 9, 7, 6 and 4 times', {
    key: 'Compare **lists of words**, not pictures.',
    src: cites('sivic2003', 'galvezlopez2012'),
  });
  D.deeper(s, 'C4.G12', 'Weights and networks');

  s = D.slide(
    'Text left',
    '“I have been here before”',
    [
      'The robot drives two rounds and takes 80 pictures in each. Every square in the plot compares two pictures: the darker, the more alike.',
      'Look at the line in the lower left part. Picture 26 of the second round looks like picture 26 of the first round. **The robot is at the same place again.**',
      'In this easy test it found the right place for all 80 pictures.',
      'Before it closes the loop, it checks: do the corners also lie at the right places? One wrong loop bends the whole map (part 1).',
    ],
    `TWO ROUNDS (3 min)
Computed with 220 words; the second round has small random shifts (6 cm, 2 degrees) and new camera noise. We repeated it with ten different dictionaries: always 80 of 80.

HOW TO READ THE PLOT: the main diagonal is every picture compared with itself. The second line, parallel to it, is the loop closure. Dark blocks near the diagonal: neighbouring pictures of the same hall.

The similarity is 0.90 for the same place and 0.22 for other places (middle values).

THE SECOND TEST: from the corners that both pictures share, the program calculates the movement between them. If not enough corners fit to one common movement, the loop is refused (C4.G5 for lasers, C3.G4 for pictures).

LINK TO MACHINE LEARNING: the list of words is a description of a picture as a row of numbers. Today a network can make this row. We need the idea again in C4.8.`,
  );
  await fig(s, P + 'topic5_two_rounds.png', 'Left: a square plot of similarities between the pictures of two rounds with a clear second diagonal. Right: a picture of round two and its best partner of round one', {
    key: 'Same place: similarity **0.90**. Other places: **0.22**.',
  });

  s = D.slide(
    'Text left',
    'When does the recognition fail?',
    [
      'The second round was easy: same way, same light. We changed one thing at a time.',
      '30 cm to the side: hardly a problem. 60 cm to the side: every third picture finds a wrong place. With a quarter of the light it is every fifth.',
      '**Driving the other way round:** 3 of 100. The robot is in the same hall, but it sees the other wall.',
      'A person would turn round and look. A robot with a second camera at the back does not even have to.',
    ],
    `FAILURES OF THE RECOGNITION (2 min)
Each value is the middle of ten different dictionaries with 80 pictures each. "Right" means: the best partner is a picture that was taken less than 1 m away from the new one. Script: C4_part2_numbers.py, "words".

THE DANGER: when no picture fits, the program still finds a best one. For one picture in twenty even the best wrong partner has a similarity above 0.80. So a limit alone is not enough, and the second test with the places of the corners is necessary.

WHAT CHANGES IN REAL BUILDINGS: chairs are moved, posters change, the sun wanders. And many corridors look the same.

NEWER WAYS: descriptions made by networks that were trained with photos of the same place in summer and winter, by day and by night (C4.G12).

Ask: "Which driving style helps the recognition?" Drive the same way in the same direction. This is the advice of part 1, now with a reason.`,
  );
  bars(s, ['same way', '30 cm to the side', '60 cm to the side', 'looking 20° to the side', 'a quarter of the light', 'driving the other way'], [100, 96, 69, 81, 81, 3], 5.7, 1.3, 7.03, 4.6, {
    title: 'Pictures that found the right place (of 100)',
    cols: [HX.s],
    hi: 115,
    alt: 'Bar chart: 100, 96, 69, 81, 81 and 3 of 100 pictures find the right place',
  });
  D.txt(s, 'Own test with 80 pictures and ten different dictionaries.', { x: 5.7, y: 6.05, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  D.deeper(s, 'C4.G12', 'Weights and networks');

  s = D.slide(
    'Title only',
    'ORB-SLAM3: three workers at three speeds',
    null,
    `ONE COMPLETE PROGRAM (3 min)
ORB-SLAM3 (University of Zaragoza, paper of 2021) puts together everything that we have seen. Many newer papers compare themselves with it.

Read the picture as a small company:
TRACKING has a deadline. It finds the pose for each picture before the next one comes.
MAPPING starts when a new keyframe arrives. It makes new points and adjusts the neighbourhood.
LOOPS looks for old places, now and then. If it finds one, it shares the error over the whole map.

WHY THREE WORKERS? If the pose came only after the big calculation, the drone would already be in the wall. Computer engineers recognise the pattern: a fast task with a deadline, slow tasks in the background, and shared data.

THE SHARED MEMORY: when the robot is lost, for example because somebody covered the camera, the program starts a new small map. When it recognises an old place, it joins both maps.

It works with one camera, two cameras or a depth camera, each with or without an inertial sensor. The code is open under the licence GPL-3.0 (state of December 2026). Who wants to sell a product with it without opening the own code has to ask the authors (C4.G25).`,
  );
  [
    ['Tracking', 'for every picture', ['Finds the known points again', 'Calculates the pose', 'Decides: keep this picture?'], X.S],
    ['Mapping', 'for every keyframe', ['Makes new points', 'Adjusts the newest cameras and points', 'Throws bad points away'], X.T],
    ['Loops', 'now and then', ['Looks for old places by their words', 'Checks the places of the corners', 'Shares the error over the map'], X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.35, 3.89, 3.35);
    s.addShape(S.roundRect, { x, y: 1.35, w: 3.89, h: 0.95, rectRadius: 0.08, fill: { color: r[3] }, line: { type: 'none' }, objectName: r[0] });
    D.txt(s, r[0], { x: x + 0.2, y: 1.4, w: 3.5, h: 0.48, fontSize: 22, bold: true, color: X.W, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.2, y: 1.85, w: 3.5, h: 0.38, fontSize: 16, color: X.W, valign: 'middle' });
    D.txt(s, r[2].map((q) => '- ' + q), { x: x + 0.22, y: 2.5, w: 3.5, h: 2.1, fontSize: 18, paraSpaceAfter: 6 });
    D.line(s, x + 1.95, 4.73, x + 1.95, 5.12, { w: 3, color: r[3], both: true, arrow: true });
  });
  box(s, 'Shared memory: keyframes, points, words', 'Lost? Then a new small map begins, and it is joined to the old one later.', 0.6, 5.15, 12.13, 1.0, X.DK, { fs: 20, fs2: 17 });
  src(s, cites('campos2021'));

  s = D.slide(
    'Text left',
    'Four pictures: where does it fail?',
    [
      'The same corner finder looked at four pictures of the museum. Green circles are corners.',
      '**Lamp off:** no corners. **Turning fast:** the picture is smeared, 6 are left. **A white wall:** none.',
      'The camera works in all three cases. The program is lost all the same.',
      'Two more problems are not in the picture. Visitors who walk by have good corners too. And a mirror shows corners of a room that does not exist.',
    ],
    `FAILURES (3 min)
Counted with the same settings (at most 1,000 corners): 657, 0, 6 and 0. The dark picture has 9 percent of the brightness. The smeared picture simulates a fast turn while the picture is taken.

How many corners are needed? In theory a handful. In practice some dozens of good ones, well spread over the picture, because many are wrong.

Let the class find remedies before you say them:
- dark: a lamp on the robot, or an infrared camera
- turning: a shorter exposure, a wide lens, the inertial sensor for the time without a picture
- white wall: a second camera that looks in another direction
- visitors: use only corners that fit to one common movement, or let a network mark people and ignore their corners
- mirrors: no good general solution. A laser has the same problem

Ask: "Which hall of our museum is the worst for a camera?" The closed office has long white walls. In front of them the counter in the first animation fell.`,
  );
  await D.fit(s, P + 'topic5_four_pictures.png', 5.7, 1.3, 7.03, 5.35, 'Four pictures with counted corners: good light 657, lamp off 0, turning fast 6, white wall 0');

  s = D.slide(
    'Text left',
    'Eyes and inner ear',
    [
      'When you run, your head shakes, but the world seems to stand still. The balance organ in your **inner ear** tells the brain how the head moves.',
      'Robots do the same with an **inertial sensor**: an accelerometer and a gyroscope, which feels turning.',
      'The camera is exact but slow, and sometimes blind. The inertial sensor is fast and never blind, but its errors add up within seconds.',
      'Between two pictures the inertial sensor leads. Then the picture corrects it.',
    ],
    `CAMERA WITH INERTIAL SENSOR (4 min)
In the drawing two pictures are missing, because the robot drove through a dark door. The inertial sensor bridges the gap.

HOW LONG CAN IT BRIDGE? With a constant error of 0.2 m/s²: after half a second 2.5 cm, after one second 10 cm, after ten seconds 10 m. (Half x 0.2 x time squared.)

DEMONSTRATION: hold your phone in front of you and shake it while you read. Then hold the phone still and shake your head. The second is easy. Your inner ear helps your eyes.

TWO CONDITIONS. The two sensors need the same clock, to about a millisecond (A3.G18). And the program must know how they are mounted to each other (A3.G17).

TWO WAYS TO MIX: either every sensor calculates its own pose and the results are mixed (loose), or all corners and all inertial values go into one calculation (tight). Tight is better and more work. C4.G13 shows it as one graph, C4.G14 as a filter.

Every phone with virtual furniture, every headset and most camera drones work in this way.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 2.55);
    const y1 = 2.1,
      y2 = 3.2;
    D.txt(s, 'Camera: 30 pictures per second', { x: 5.95, y: 1.43, w: 6.5, h: 0.35, fontSize: 16, bold: true, color: X.S });
    D.txt(s, 'Inertial sensor: 200 values per second and more', { x: 5.95, y: 2.6, w: 6.5, h: 0.35, fontSize: 16, bold: true, color: X.A });
    for (let i = 0; i < 7; i++) {
      const off = i === 3 || i === 4;
      s.addShape(S.roundRect, { x: 6.05 + i * 0.98, y: y1 - 0.2, w: 0.5, h: 0.4, rectRadius: 0.04, fill: { color: off ? X.LT : X.S }, line: off ? { color: X.G, width: 1.5, dashType: 'dash' } : { type: 'none' }, objectName: off ? 'No picture' : 'Picture' });
    }
    for (let i = 0; i < 45; i++) s.addShape(S.rect, { x: 6.05 + i * 0.145, y: y2 - 0.16, w: 0.05, h: 0.32, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Inertial value' });
    D.txt(s, 'dark: only the inertial sensor', { x: 8.0, y: 3.45, w: 3.7, h: 0.35, fontSize: 15, color: X.G, align: 'center' });
  }
  D.table(
    s,
    [
      ['Situation', 'Camera', 'Inertial sensor'],
      ['Fast turn', 'smeared', '**good**'],
      ['Standing for an hour', '**good**', 'drifts away'],
      ['Dark for 10 seconds', 'blind', 'wrong by metres'],
      ['Which way is down?', 'unknown', '**feels it**'],
    ],
    { x: 5.7, y: 4.1, w: 7.03, colW: [2.75, 1.9, 2.38], fs: 17, rowH: [0.45, 0.47, 0.47, 0.47, 0.47] },
  );
  D.deeper(s, 'C4.G13', 'One graph for both');

  s = D.slide(
    'Text left',
    'Two programs, the same recordings',
    [
      '**cuVSLAM** by NVIDIA does the same work as ORB-SLAM3 on a graphics processor: 1.8 ms for one pair of pictures.',
      'The table shows the typical error of the whole way, on public recordings. The car drives up to 5 km, so 2 m are little.',
      'Each program wins somewhere.',
      'Who measured? The makers of cuVSLAM. C4.9 shows why this question is important.',
    ],
    `COMPARISON (3 min)
Source: the paper about cuVSLAM (arXiv 2506.04359, version 3, July 2025), table 2, both programs run by its authors. The measure is called ATE: lay the two paths on each other as well as possible, measure the gap at every moment, and take a kind of average that punishes large gaps (root mean square). Here the size may be corrected, too. C4.9 explains it step by step. Both programs with recognition of places.

THE RECORDINGS: KITTI is a car in Karlsruhe, EuRoC a small drone in two halls, TUM a depth camera in the hand (10 selected recordings).

The time of 1.8 ms is for two cameras on a Jetson AGX Orin with pictures of 768 x 480. With inertial sensor it is 3.8 ms, with one camera 2.7 ms.

THE SELECTION: ten recordings of TUM were chosen by the authors. On EuRoC the difficult recording V203 counts only in the row with inertial sensor.

cuVSLAM accepts 1 to 32 cameras. That helps at the white wall: one of them always sees something.

Its licence allows the use only on systems with processors or graphics cards of NVIDIA (state of December 2026, C4.G25).

THE SAME PROGRAM WITH AND WITHOUT RECOGNISING PLACES (table 2, cuVSLAM, KITTI): 1.98 m with it, 3.00 m without it.

Ask: "Is the better program on KITTI also better in your corridor?" You know it only after a test in your corridor.`,
  );
  D.table(
    s,
    [
      ['Recording', 'ORB-SLAM3', 'cuVSLAM'],
      ['**Car**, two cameras (KITTI)', '2.98 m', '**1.98 m**'],
      ['**Drone**, two cameras (EuRoC)', '6.8 cm', '**5.4 cm**'],
      ['**Drone**, with inertial sensor (EuRoC)', '**6.6 cm**', '13 cm'],
      ['**Hand**, depth camera (TUM)', '6.7 cm', '**6.5 cm**'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.9, 1.6, 1.53], fs: 18, rowH: [0.55, 0.75, 0.75, 0.75, 0.75], align: ['left', 'center', 'center'] },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.15);
  D.txt(s, '**Test with your own recordings.**', { x: 5.95, y: 5.2, w: 6.55, h: 1.15, fontSize: 20, valign: 'middle' });
  src(s, `${cites('korovko2025')}, table 2, 2025. Root mean square error after the best fit, size corrected.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C4.G25', 'Programs and licences');

  s = D.slide(
    'Text left',
    'Networks learn to match',
    [
      'Corners and words were invented by people. A **neural network** can learn this part.',
      'A network is a long calculation with many adjustable numbers. In the training a computer finds these numbers from examples, here from millions of pictures.',
      'The newest networks look at a group of photos and give back the shape of the room **and** the places of the cameras.',
      'They even work with a video from an unknown phone.',
    ],
    `WHAT IS A NETWORK? (3 min)
Lecture D0 explains how a network learns, and C3.5 used one to find things. Here one sentence is enough: a long calculation with many adjustable numbers, which a computer finds from examples.

WHAT IS NEW: the network has seen so many rooms that it can complete what the pictures do not show. This helps with few pictures. It is also the danger: it may draw a wall behind a pillar because there usually is one. A robot must know which parts were measured and which were completed.

WHAT STAYS: these programs cut the video into groups of pictures. The groups are joined with springs, as in part 1, and places are recognised as before.

SPEED, from the paper of VGGT-SLAM 2.0: about 8 pictures per second on a large graphics card (RTX 3090), 3.5 per second on the robot computer Jetson Thor. cuVSLAM needs a few milliseconds.

NAMES for a search: DROID-SLAM (2021), MASt3R-SLAM and VGGT-SLAM (2025), VGGT-SLAM 2.0 (2026).`,
  );
  D.table(
    s,
    [
      ['', 'Corners and words', 'Networks'],
      ['**Good**', 'exact, fast, easy to check', 'work with few pictures and unknown cameras'],
      ['**Weak**', 'need light, corners and a known lens', 'slow, and they may add what was never seen'],
      ['**For example**', 'ORB-SLAM3, cuVSLAM', 'DROID-SLAM, VGGT-SLAM'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.5, 2.6, 2.93], fs: 18, rowH: [0.55, 1.1, 1.1, 0.95] },
  );
  D.card(s, 5.7, 5.9, 7.03, 0.7);
  D.txt(s, 'Networks find the matches. **Springs** still correct the path.', { x: 5.95, y: 5.9, w: 6.55, h: 0.7, fontSize: 17, valign: 'middle' });

  s = D.slide(
    'Text left',
    'How good are the learned programs?',
    [
      'Nine recordings of a camera in the hand, only the coloured pictures were used.',
      'With a **known lens** the best network has an error of 3 cm.',
      'With an **unknown lens** the newest one has 4 cm. Five years ago it was 16 cm.',
      'In the same test ORB-SLAM3 lost its way in 5 of the 9 recordings, so it has no average.',
      'All values come from the paper of the newest program. Its authors chose the test.',
    ],
    `THE CHART (3 min)
Source: table I of the paper about VGGT-SLAM 2.0 (arXiv 2601.19887, version 2, 2026). Average of nine recordings of the TUM collection. Root mean square error of the path after the best fit. We drew the chart from the table.

"Known lens": the focal length and the bending of the lens are given (calibration, C3.G1).
"Unknown lens": the program gets only the film.

DROID-SLAM is of 2021. With an unknown lens it was run with a guessed focal length.

THE ROW THAT IS NOT IN THE CHART: ORB-SLAM3 with one camera. It got lost in 5 of 9. An average over the four good ones would look fine and would be unfair. Such a gap must be written down. We come back to it in C4.9.

Ask: "What would you want to know before you buy a robot with this program?" For example: how often does it get lost, and does it say so?`,
  );
  bars(
    s,
    ['DROID-SLAM (2021)', 'MASt3R-SLAM (2025)', 'DROID-SLAM (2021) ', 'MASt3R-SLAM (2025) ', 'VGGT-SLAM (2025) ', 'VGGT-SLAM 2.0 (2026) '],
    [3.8, 3.0, 15.8, 6.0, 5.3, 4.1],
    5.7,
    1.3,
    7.03,
    4.45,
    { title: 'Error of the path in centimetres', cols: [HX.s, HX.s, HX.t, HX.t, HX.t, HX.t], hi: 18, fmt: '0.0', alt: 'Bar chart: with known lens 3.8 and 3.0 cm; with unknown lens 15.8, 6.0, 5.3 and 4.1 cm' },
  );
  D.txt(s, '[[s|Upper two: known lens.]]  [[t|Lower four: unknown lens.]]', { x: 5.7, y: 5.85, w: 7.03, h: 0.45, fontSize: 18 });
  src(s, `${cites('maggio2026')}, table I. Nine TUM recordings, colour pictures only.`, 5.7, 6.55, 7.03);

  // ════════════════ C4.6
  D.section('C4.6 LiDAR and LiDAR-inertial odometry', 'C4.6');
  s = opener(
    'C4.6',
    'Feeling the way with light',
    ['A 3D laser measures a million distances per second, in metres, also in the dark.'],
    `About ${T['C4.6']} minutes`,
    `TRANSITION (1 min)
The animation is one turn of a simulated 3D laser with 40 lines in our museum. Red is near, blue is far. The rings on the floor come from the lines that look down. The dark triangles are the shadows of the exhibits.

How a laser scanner works was a topic of A3.2. Here we ask: how does the movement come out of the scans?

The camera had directions without distances. The laser has the distances. So the problem of the size is gone. Ask: "Which new problem do you expect?" Collect answers. The corridor in some minutes is ours.

LiDAR is the usual word for such a sensor: light detection and ranging.`,
  );
  await D.fit(s, V + 'topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a laser beam turns once and leaves glowing distance points of the museum');

  s = D.slide(
    'Text left',
    'Scan on scan, the building appears',
    [
      'One scan of a 3D laser is a thin picture with rings and holes. But every point has a real distance, exact to a few centimetres.',
      'If the robot knows how it moved between two scans, it can draw both into the same map. After one round the building stands there.',
      'The same program works on a car, on a drone, in a backpack.',
      'So one question is left: **how did I move between two scans?**',
    ],
    `A CLOUD OF POINTS (3 min)
Computed: scans of a virtual laser with 40 lines and 600 directions per turn, with 8 mm noise. The poses are the true ones here. The colour is the height. Orange is the newest scan.

HOW MANY POINTS? A scanner with 128 lines, 1,024 directions per turn and 10 turns per second: 128 x 1,024 x 10 = 1,310,720 points per second. With 12 bytes per point that is 16 megabytes per second, and 9.4 gigabytes in ten minutes. So every program first throws away most of the points.

WHO USES IT: surveyors in buildings, mines and tunnels, self-driving cars, inspection robots.

Ask: "Where do you see something that is wrong in the cloud?" Look for shadows and holes. They are not walls and not free space. Nothing was measured there.`,
  );
  await fig(s, V + 'topic6_scans.gif', 'Animation: laser scans are added one after another and form a 3D map of the museum', {
    key: 'A scanner with 128 lines gives **1.3 million points per second**.',
  });

  s = D.slide(
    'Text left',
    'Pair, move, repeat',
    [
      'You know this method from part 1. It is called **ICP**.',
      '**Pair:** every point of the new scan takes the nearest point of the old one. Many pairs are wrong at first.',
      '**Move:** turn and slide the new scan so that the pairs come closer.',
      '**Repeat**, until nothing changes. With every round the pairs get better.',
      'The movement of the scan is the movement of the robot.',
    ],
    `ICP (3 min)
A repetition of C4.2, with more points. ICP means iterative closest point. The method is from 1992 and still at work in the newest programs.

Watch the grey lines: at the beginning many pairs are wrong, but most of them pull roughly in the right direction. That is enough.

THE STEP "MOVE" has an exact solution: put the middle of one scan on the middle of the other, then turn. In the exercise of this week the function is called best_move.

BAD PAIRS are thrown away: points that are too far apart, for example on a visitor who was not there before.

THE SLOW PART is the search for the nearest point. 100,000 points against 100,000 points would be 10 billion comparisons. So programs sort the points into boxes or trees first. C4.G16 shows better pairs: distance to the wall instead of distance to the point.

Ask: "What happens if both scans show different walls?" Then there is nothing to pair. The scans must overlap.`,
  );
  await fig(s, V + 'topic6_icp.gif', 'Animation: the orange scan is paired with the teal scan, moves closer and is paired again until both lie on each other', {
    key: 'Pair, move, repeat, until nothing changes.',
    src: cites('besl1992', 'chen1992'),
  });
  D.deeper(s, 'C4.G16', 'Better pairs for ICP');

  s = D.slide(
    'Text left',
    'The first guess: “I move as before”',
    [
      'ICP needs a good first guess, or it stops at a wrong place. In part 1 the wheels gave it.',
      'A robot without wheels assumes: **I move as in the tenth of a second before.**',
      'A car at 30 m/s moves 3 m between two scans, too much for ICP. But even when it brakes, this guess is only 3 cm wrong.',
      'It fails when the movement changes suddenly.',
    ],
    `THE GUESS (3 min)
CALCULATE: at 30 m/s and 10 scans per second the way is 3 m per scan. Braking with 3 m/s² changes the way within a tenth of a second by 3 x 0.1 x 0.1 = 3 cm.

THE RIGHT COLUMN uses the measurement of part 1 (200 random pairs of scans in our museum): up to 75 cm of wrong shift ICP finds the right place in at least 99 of 100 cases, with 1.5 m in 22 of 100. With a wrong turn of 10 degrees it always works, with 40 degrees in 16 of 100. In other buildings the numbers are different.

"I move as before" is called the constant velocity model.

Ask: "And when the robot starts from standing?" Then the guess is "I stand still", and the first movement is small. Good.

EXERCISE: the constant GUESS has exactly these choices: "none" (I did not move), "same as before", "wheels".`,
  );
  D.table(
    s,
    [
      ['Between two scans', 'Way', 'Guess wrong by', 'ICP'],
      ['Museum robot, 0.5 m/s', '5 cm', 'less than 1 cm', '[[k|fine]]'],
      ['Car at 30 m/s, braking', '3 m', '3 cm', '[[k|fine]]'],
      ['The same car, no guess', '3 m', '3 m', '[[a|fails]]'],
      ['Walking robot, kicked', 'turns by 40°', '40°', '[[a|mostly fails]]'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.75, 1.4, 1.6, 1.28], fs: 17, rowH: [0.55, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 5.7, 5.1, 7.03, 1.2);
  D.txt(s, 'A constant speed is no problem. A **sudden change** is one.', { x: 5.95, y: 5.1, w: 6.55, h: 1.2, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Title only',
    'KISS-ICP: a complete program in four steps',
    null,
    `KISS-ICP (3 min)
From the University of Bonn, 2023. "KISS" stands for "keep it small and simple". The authors asked: how good is ICP if we do the simple things carefully?

1 GUESS: the constant velocity of the last slide. The same assumption also repairs the bending of the scan (some slides later).
2 THIN OUT: one point per small cube. 100,000 points become a few thousand.
3 PAIR AND MOVE against a map of the surroundings, not only against the last scan. The allowed distance of a pair adapts itself: if the guesses were good lately, it becomes small.
4 REMEMBER: add the scan to the map, forget what is far away.

The program has seven settings, and the authors use the same values for a car, a drone and a laser in the hand. Many older programs needed new settings for every recording.

Ask: "Which of the four steps of part 1 is missing?" The recognition. So the program drifts. The same group added it later (KISS-SLAM, 2025).

You can try it at home: pip install kiss-icp, then one command on a folder with scans.`,
  );
  [
    ['1', 'Guess', 'I move as before. The guess also straightens the scan.', X.G],
    ['2', 'Thin out', 'One point per small cube is enough.', X.S],
    ['3', 'Pair and move', 'ICP against a map of the surroundings, not only the last scan.', X.T],
    ['4', 'Remember', 'Add the scan to the map. Forget what is far away.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.08;
    D.card(s, x, 1.5, 2.89, 3.3);
    D.dot(s, x + 0.2, 1.72, 0.65, r[3], r[0], { fs: 22 });
    D.txt(s, r[1], { x: x + 0.2, y: 2.5, w: 2.55, h: 0.5, fontSize: 21, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.2, y: 3.05, w: 2.55, h: 1.65, fontSize: 18 });
  });
  last(s, 'No wheels, no inertial sensor, no network. **ICP and a careful order of simple steps.**', 5.2, 0.95);
  src(s, `${cites('vizzo2023', 'guadagnino2025')}. Program: ${cites('kissicp_code')}`);

  s = D.slide(
    'Text left',
    'How good is a simple program?',
    [
      'The authors tested KISS-ICP with 11 recorded drives of a car in the city of Karlsruhe.',
      'For pieces of 100 to 800 m the error is **0.5% of the way** on average, 5 m for each kilometre. Some much more complicated programs were not better.',
      'But 5 m are as wide as a street. For long drives the robot still has to recognise places.',
    ],
    `THE NUMBERS (2 min)
From the paper: average error of the position 0.50 percent on the drives 00 to 10 of the KITTI collection, 0.61 percent on the drives 11 to 21, whose true way is secret and which are judged on a server. The best program in the paper's table for the secret drives, CT-ICP, has 0.59 percent and is more complicated. Speed: 38 scans per second on a normal computer (another test in the same paper), that is more than three times as fast as the laser turns.

HOW THE PER CENT ARE MADE: all pieces of 100, 200, up to 800 m are compared with the true path, and the error is divided by the length (C4.9, C4.G23).

Calculate: 0.5 percent of 1,000 m = 5 m. This is a rate, measured on pieces of up to 800 m. It is no promise that a drive of 10 km ends 50 m beside: small errors of the angle make long drives worse.

FOR PROJECTS: build the simple version first and measure it. Everything complicated must be better than that.

Ask: "Why does the secret part of the test exist?" So that the settings cannot be chosen with the answers in the hand.`,
  );
  big(s, 5.7, 1.4, 3.4, '0.5%', 'of the way is the average error', X.OK, 1.75);
  big(s, 9.33, 1.4, 3.4, '38 per second', 'scans. The laser gives 10', X.S, 1.75);
  big(s, 5.7, 3.35, 3.4, '7', 'settings, the same for car, drone and hand', X.T, 1.75);
  big(s, 9.33, 3.35, 3.4, '0', 'recognised places: the error grows with the way', X.A, 1.75);
  D.card(s, 5.7, 5.3, 7.03, 1.05);
  D.txt(s, 'Build the **simple version first**, and measure it.', { x: 5.95, y: 5.3, w: 6.55, h: 1.05, fontSize: 21, valign: 'middle' });
  src(s, `${cites('vizzo2023', 'geiger2012')}. Measured by the authors of KISS-ICP.`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The corridor that has no length',
    [
      'A long smooth corridor. The laser sees two walls. The robot drives 80 cm, and the laser sees **the same two walls**.',
      'Push the new scan **across** the corridor: the points leave the walls at once.',
      'Push it **along** the corridor: they stay on the walls. Every place fits equally well.',
      'ICP gives an answer all the same. Mostly it says “I did not move”, and it reports a very small gap.',
      'Tunnels, bridges and empty fields have the same problem.',
    ],
    `THE CORRIDOR (3 min)
The curves are calculated from two simulated scans in a corridor of 2.4 m width. They show the average distance of the new points to the two true walls. Along the corridor it is 1.1 cm, wherever you push. That is the noise of the laser.

WHY DOES ICP SAY "I DID NOT MOVE"? ICP does not know the walls, so it does not calculate the curves of the picture. It knows only the points of the old scan. The laser always hits the wall at the same angles, so without a movement the new points lie almost on the old ones. In our test (300 pairs) the average gap to the nearest old point is 2.1 cm for "not moved" and 4.4 cm for the true 80 cm. The wrong answer fits better than the right one.

DEMONSTRATION: take two rulers with a smooth edge and slide one along the other. You cannot feel how far it went. Now two combs.

The same thing happens in the exercise: a corridor of 12 m becomes 2.2 m long on the map.

WHERE ELSE? Tunnel, bridge: forwards and backwards. Empty field: in all directions, and turning. Inside a round tank: turning.

LINK TO THE CAMERA: a white wall was the same problem. There the program had no corners and knew that it was lost. Here the program has hundreds of points and a small gap, and does not know it. This is more dangerous.

Ask: "What would help?" Wheels, an inertial sensor for a short time, a camera that sees the doors, or something that sticks out of the wall.`,
  );
  await fig(s, V + 'topic6_corridor.gif', 'Animation: a scan slides along a smooth corridor and the gap does not change; across the corridor the gap has a clear valley', {
    key: 'A small gap means “it fits”. It does not mean “it is **the only place** that fits”.',
  });

  s = D.slide(
    'Text left',
    'Measured: 300 pairs of scans in each place',
    [
      'The robot drives 30 cm. Its first guess is wrong by up to 30 cm. Where does ICP end?',
      'In a **hall** it finds the place to 2 millimetres.',
      'In the **smooth corridor** the error along the corridor is 14 cm. The wrong guess stays almost as it was.',
      'With **pillars** on the walls it is 1 cm. Something sticks out, and the scan can hold on to it.',
      '**Across** the corridor the error is only 1 to 2 mm.',
    ],
    `300 PAIRS (2 min)
Each number is the middle of 300 random pairs. In 90 of 100 cases: hall 0 to 0.6 cm, corridor 1.7 to 30 cm, corridor with pillars 0.1 to 3 cm. The laser has 240 beams, 5 m range and 2 cm noise. The direction is known up to about 1 degree. Here ICP measures the distance to the line of the wall (point to line, C4.G16). The exercise measures from point to point. Script: C4_part2_numbers.py, "corridor".

THE MIDDLE OF THE WRONG GUESSES IS 15 cm. (They are spread evenly between 0 and 30 cm. Only the guess along the corridor was wrong.) The error in the corridor is 14 cm. So ICP has done almost nothing along the corridor.

THE PILLARS have the same size as in the exercise: 25 cm wide, 18 cm deep. Three of them stand on 4 m of the corridor. The exercise measures from point to point, and this matters: with the same scans and the same guesses the error is then 4 cm in the middle instead of 1 cm. In 5 of 100 cases it is more than 21 cm instead of more than 3 cm, and the largest one is 30 cm. The many points of the smooth wall hold the scan back.

ACROSS THE CORRIDOR the middle of the error is 1 to 2 millimetres, in the worst of 300 pairs 6 mm.

Ask: "Would a better laser help, with 1 mm noise and 10,000 beams?" In a perfectly smooth corridor not at all. The information is missing in the place, not in the sensor.`,
  );
  bars(s, ['hall', 'smooth corridor', 'corridor with pillars'], [0.2, 14.3, 1.0], 5.7, 1.35, 7.03, 3.6, {
    title: 'Error along the corridor after ICP (cm)',
    cols: [HX.s, HX.a, HX.s],
    hi: 17,
    fmt: '0.0" cm"',
    alt: 'Bar chart: 0.2 cm in a hall, 14.3 cm in a smooth corridor, 1.0 cm in a corridor with pillars',
  });
  D.card(s, 5.7, 5.15, 7.03, 1.2);
  D.txt(s, 'A better laser does not help here. The **place** has no information.', { x: 5.95, y: 5.15, w: 6.55, h: 1.2, fontSize: 20, valign: 'middle' });
  src(s, 'Own simulation: 240 beams, 5 m, noise 2 cm. Middle of 300 pairs each.', 5.7, 6.55, 7.03);
  D.deeper(s, 'C4.G17', 'Where the laser is blind');

  s = D.slide(
    'Text left',
    'The laser can notice that it is blind',
    [
      'A beam that ends on a wall says something about one direction only: the direction **towards** the wall.',
      'So count the beams for each direction. In the hall there are enough for both.',
      'In the corridor 200 beams stop a slide towards the walls. For the direction along the corridor there are 3, and these 3 come from noise.',
      'Now the program can say: **in this direction do not ask me**. There it takes the wheels or the inertial sensor.',
    ],
    `COUNTING DIRECTIONS (3 min)
The short lines show the direction in which each beam can stop a movement. Red: left and right. Teal: up and down in the picture. In the hall 91 and 139 beams, in the corridor 3 and 200, with pillars 12 and 191.

A wall that stands at an angle counts for both directions, a part for each.

HOW THE PROGRAM DOES IT: ICP adds up a small table of numbers anyway (a matrix). This table contains the count. C4.G17 shows the calculation, and a measurement: ICP starts at the value of the wheels. If it may correct this value in all directions, the error along the corridor is 2.6 cm. If it may correct it only in the direction that it sees, the error is 0.8 cm.

This is the most useful habit of the whole lecture: a sensor should not only give a value. It should also say how much it knows, and in which direction.

Ask: "Which direction is blind inside a round tower?" Turning. All walls stop a slide, no wall stops a turn.`,
  );
  await fig(s, P + 'topic6_blind.png', 'Left: in a hall the beams hit walls in both directions, 91 and 139 beams. Right: in a smooth corridor almost all beams hit the two long walls, 3 against 200 beams', {
    key: 'Good programs **count**, and stay silent where they are blind.',
    src: cites('zhang2016'),
  });
  D.deeper(s, 'C4.G17', 'Where the laser is blind');

  s = D.slide(
    'Text left',
    'A scan is not a photo',
    [
      'The laser needs a tenth of a second for one turn. In this time the robot moves on. So the first and the last beam are measured from **different places**.',
      'If all beams are drawn as if the robot stood still, the room is bent.',
      'The repair: every point has its own time. The program asks where the robot was at this moment, and draws the point from there.',
      'The inertial sensor knows it, or the guess “I move as before”.',
    ],
    `A BENT SCAN (3 min)
Part 1 had this for the flat laser. Now with the repair.

Simulated: a room of 7 x 5 m. The robot turns with 180 degrees per second and drives with 1 m/s at the same time. (The test on the next slide only turns.) Left the room without repair, right with a time for every beam.

THE CALCULATION: 180 degrees per second for 0.1 s are 18 degrees, or 0.314 rad. A wall at a distance of 4 m is drawn up to 4 x 0.314 = 1.26 m beside its true place.

The repair is called deskewing.

IN PRACTICE this needs the time of every point. Many scanners deliver it. If the driver program throws the times away, look at the order of the points: if they still come in the order of measuring, the time can be calculated from the number of the point and the time of one turn (our simulation does this). If the order is lost too, for example because the points were sorted or thinned out, no SLAM program can repair the scan exactly. This is a common error, and hard to find.

THE SAME WITH CAMERAS: many cameras read the picture line by line. Propellers look bent in phone pictures for this reason.

Ask: "And a car on a motorway?" It hardly turns, but it moves 3 m during one scan.`,
  );
  await D.fit(s, V + 'topic6_bent.gif', 5.7, 1.35, 7.03, 3.4, 'Animation: a turning robot scans a room; without repair the walls are bent, with a time for every beam they are straight');
  formula(s, E + 'bend', null, 5.7, 5.0, 7.03, 1.0, { fs: 18 });
  D.txt(s, 'Turning with 180° per second: a wall 4 m away is drawn up to 1.26 m beside its place.', { x: 5.7, y: 6.05, w: 7.03, h: 0.55, fontSize: 14, color: X.G });

  s = D.slide(
    'Text left',
    'The faster the turn, the more it bends',
    [
      'We put the robot at 200 random places of a room and turned it with different speeds.',
      'Standing still, the points of the wall are wrong by less than a centimetre. That is the noise of the laser.',
      'At 30° per second it is five times as much. At 180° per second the average is 17 cm, and the worst point of a scan is typically wrong by 72 cm.',
      'With the repair it is always the value of a standing robot, if the movement is known.',
    ],
    `MEASURED (2 min)
Each number is the middle of 200 random places in a room of 7 x 5 m, average distance of the points from the wall. In 90 of 100 cases: 30 degrees per second 2.8 to 4.1 cm, 90 degrees 7.9 to 11.2 cm, 180 degrees 14.2 to 20.5 cm. The worst point of each scan at 180 degrees: 72 cm in the middle, more than 114 cm in 5 of 100 scans. Script: C4_part2_numbers.py, "deskew".

Driving with 1 m/s without turning gives 3.4 cm, as much as a turn with 30 degrees per second.

THE REPAIR IS PERFECT HERE because the simulated movement is exactly known. In reality it is as good as the inertial sensor or the guess.

HOW FAST IS 30 DEGREES PER SECOND? A quarter turn in three seconds. A robot vacuum cleaner turns faster.

ADVICE FOR MAPPING without this repair: turn slowly. This is the same advice as for the camera, with another reason.

Ask: "Which robot turns with 180 degrees per second?" Drones and walking robots do it easily.`,
  );
  bars(s, ['standing', '30° per second', '90° per second', '180° per second', 'any speed, repaired'], [0.7, 3.4, 9.5, 17.0, 0.7], 5.7, 1.35, 7.03, 4.0, {
    title: 'Average error of the wall points (cm)',
    cols: [HX.g, HX.a, HX.a, HX.a, HX.k],
    hi: 20,
    fmt: '0.0" cm"',
    alt: 'Bar chart: 0.7 cm standing, 3.4, 9.5 and 17 cm for 30, 90 and 180 degrees per second, 0.7 cm with the repair',
  });
  D.card(s, 5.7, 5.5, 7.03, 0.95);
  D.txt(s, 'Turn slowly, or give **every point its time**.', { x: 5.95, y: 5.5, w: 6.55, h: 0.95, fontSize: 21, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Laser and inertial sensor together',
    [
      'For everything that flies, jumps or shakes, the two work together.',
      '**During the turn** the inertial sensor leads. It says where the robot was at each moment, so every laser point can be drawn from the right place.',
      '**At the end of the turn** the points are compared with the map. This corrects the place and also the errors of the inertial sensor.',
      'A well-known program is **FAST-LIO2**. Its authors tested it with turns of up to 1,000° per second.',
    ],
    `FAST-LIO2 (3 min)
From the University of Hong Kong, 2022. The numbers are from the authors: up to 100 poses per second, turns up to 1,000 degrees per second, tests on 19 public recordings and with own drones.

THE PICTURE from top to bottom: the inertial sensor ticks 200 times per second and more. The laser points come all the time. The black line is the way of the robot. Every point is taken back to the place where it was measured.

It is the same teamwork as eyes and inner ear: one sensor is fast and drifts, the other one is slow and exact.

IT USES THE RAW POINTS. Older programs looked for edges and flat pieces first. Without this step the program also works in a forest.

THE MAP IS A SEARCH TREE that grows during the flight. Computer engineers may enjoy this: a data structure made the robot faster, not a better formula (C4.G18).

Ask: "Where does it still fail?" In a long smooth tunnel with constant speed. The inertial sensor feels no change, and the laser is blind along the tunnel.`,
  );
  await fig(s, P + 'topic6_together.png', 'Time line of one turn of the laser: ticks of the inertial sensor, a band of laser points, and the way of the robot below. Each point belongs to its own place of the robot', {
    key: 'The inertial sensor **leads**, the laser **corrects**.',
    src: cites('xu2022'),
  });
  D.deeper(s, 'C4.G18', 'Inside FAST-LIO2');

  s = D.slide(
    'Title only',
    'Camera, flat laser or 3D laser?',
    null,
    `CHOOSING (3 min)
Let the class fill in one row together before you show the table.

DARK: the laser brings its own light. For a mine or a night guard this decides.
SMOOTH TUNNEL: the camera sees stains and lamps on the wall, if there is light. The laser sees nothing along the tunnel.
WHITE ROOM WITH FURNITURE: the opposite. Many shapes, no patterns.
GLASS: both have trouble. The laser looks through it, the camera sees reflections. A bumper or an ultrasonic sensor is the last line (A3.2).
MEANING: the camera reads signs and sees colours, clothes and faces. A laser can find people too: there are programs that look for them in the points of a flat laser. But it cannot read what is written on a sign. This is the way to C4.8.

WHAT DO PRODUCTS USE? Robot vacuum cleaners: flat laser or camera. Warehouse robots: flat safety lasers, often with cameras. Drones: cameras. Cars: many makers use all three.

Prices change every year, so the table has only classes.

Ask: "Which one for a robot that looks for people in a collapsed building?" A 3D laser with inertial sensor for the way, and a heat camera for the people.`,
  );
  D.table(
    s,
    [
      ['', 'Camera with inertial sensor', 'Flat laser', '3D laser with inertial sensor'],
      ['**Needs**', 'light and corners', 'walls at its own height', 'shapes in all directions'],
      ['**In the dark**', '[[a|blind]]', '[[k|works]]', '[[k|works]]'],
      ['**In a smooth tunnel**', 'works if there are marks and light', '[[a|lost along the tunnel]]', '[[a|lost along the tunnel]]'],
      ['**Can read signs**', '[[k|yes]]', '[[a|no]]', '[[a|hardly]]'],
      ['**Price and weight**', 'low, some grams', 'medium', 'high, some hundred grams'],
      ['**Typical robot**', 'drone, headset, home robot', 'vacuum cleaner, warehouse', 'car, survey, inspection'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 3.35, 2.85, 3.23], fs: 17.5, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  last(s, 'Many robots carry two of them, and decide in every moment **which one to believe**.', 5.75);
  src(s, `People in the points of a flat laser: ${cites('jia2020')}`);
};
