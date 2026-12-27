// Lecture A2, part 1: Where is the hand?
// Main part for newcomers, "Go deeper" (A2.G1 to A2.G10) at the end. Every number is computed in A2/A2_part1_numbers.py or in the script of the picture.
const fs = require('fs'),
  path = require('path');
const NAME = 'Where is the hand?';
const H = require('../lib/head.js')('A2', NAME, 1, 'A2_part1_title_picture.jpg');
const { D, pres, X, A, G, S, md, W, src, cap, opener, fig, formula, cites, RX, GY, BZ } = H;
const rd = (f) => fs.readFileSync(path.join(__dirname, f), 'utf8');

(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture A2, part 1', 'Frames, rotations and the geometry of arms', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture shows one UR5e arm at six moments of one movement. The coloured arrows are a small coordinate frame, carried by the hand. Red is x, green is y, blue is z, in the whole lecture and in most robot programs.

Ask: "The arm has six joints, and a sensor in each of them measures its angle. How does anybody find out where the hand is?" Leave the question open. The answer (forward kinematics) comes in A2.2.

HOW A2 IS DIVIDED
Part 1, this deck: geometry. Where is the hand, and which joint angles put it there? Topics A2.1, A2.2, A2.3, A2.7, A2.8, in this order.
Part 2: motion. Mass, gravity, motors and feedback.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (A2.G1 to A2.G10) are for readers who want the formulas, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 210 minutes. The five topics need 55 + 25 + 40 + 30 + 30 = 180 minutes. The first four slides need 8, the exercise, the take-home sentences and the quiz 19, and the words of the lecture 3 minutes. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first A2.1, A2.2 and A2.3 (about 130 minutes with the start; this is everything that the exercise needs), then A2.7, A2.8, exercise and quiz (about 80 minutes).

SHORT VERSION (about 2 hours): the first four slides; A2.1 without chains, tree of frames and the five mistakes; A2.2 without the last two slides; from A2.3 the opener and the five slides after it; from A2.7 the opener, the order of turns, the two gimbal slides and "Which one should I use?"; from A2.8 the opener, the two arrows, the Jacobian, the ellipse and the bag.

WHAT THEY NEED: adding and multiplying. Arrows, sine, cosine and matrices are explained here in one slide each. Lecture A0 has more practice.

If students ask why the numbers jump from A2.3 to A2.7: the topics in between need forces and time, and they are in part 2.`,
  );
  [
    ['A2.1', 'Three numbers are not yet a place. What is missing?', 'Frames, rotations, poses, chains of frames', '55 min', X.INK],
    ['A2.2', 'The joint angles are known. Where is the hand?', 'Forward kinematics, from two joints to six', '25 min', X.S],
    ['A2.3', 'The hand should be there. Which angles does it need?', 'Inverse kinematics, several answers, stuck postures', '40 min', X.A],
    ['A2.7', 'Which way does it point?', 'Roll, pitch, yaw and quaternions, and their weak spots', '30 min', X.T],
    ['A2.8', 'How fast and how strong, in which direction?', 'The Jacobian: speeds, forces, awkward postures', '30 min', X.P],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.07;
    D.card(s, 0.6, y, 8.1, 0.95);
    D.txt(s, r[0], { x: 0.85, y, w: 1.1, h: 0.95, fontSize: 24, bold: true, color: r[4] === X.P ? 'B9770E' : r[4], valign: 'middle' });
    D.txt(s, r[1], { x: 2.0, y: y + 0.13, w: 5.75, h: 0.36, fontSize: 18, bold: true });
    D.txt(s, r[2], { x: 2.0, y: y + 0.5, w: 5.6, h: 0.32, fontSize: 14.5, color: X.G });
    D.txt(s, r[3], { x: 7.7, y, w: 0.8, h: 0.95, fontSize: 14, color: X.G, valign: 'middle', align: 'right' });
  });
  await D.fit(s, A + 'A2_part1_slide02_opening_chain.png', 9.0, 1.35, 3.73, 3.9, 'UR5e arm with a small set of three coloured arrows on every joint');
  D.txt(s, ['After part 1 you can compute where each of these sets of arrows is.', 'Start, exercise and quiz: 30 minutes more.'], {
    x: 9.1,
    y: 5.45,
    w: 3.6,
    h: 1.0,
    fontSize: 15,
    color: X.G,
    align: 'center',
  });

  s = D.slide(
    'Text top',
    'Pick up the cup: from the camera image to the moving hand',
    ['A camera that measures distance sees a cup. A gripper must close around it. Between them lie six questions.'],
    `THE PIPELINE (3 min)
This is the map for both parts of A2. Come back to it when the class gets lost in a formula.

The numbers belong together. The cup returns in A2.1, always at the same place. The joint angles were computed with the UR5e model used in all pictures (hand 10 cm above the cup centre, gripper pointing down). Put back into the model, the rounded angles give a hand position of (0.618, 0.048, 0.160) m; wanted was (0.62, 0.05, 0.16). The 2 mm come from rounding the angles to whole degrees. That is a nice first hint of what one degree means.

BOX 1: a normal camera picture gives only a direction. For three numbers the camera must also measure the distance, or the size of the cup must be known (A3, C3).

BOX 5: 500 Hz is the update rate of the UR5e controller in its manual. The loops inside the motor drives are faster (part 2).

BOX 6: computing the hand again with the same model is no independent check. A wrong link length would stay hidden. A camera or a touch sensor has to look. Experiment 4 of the exercise shows this.

Machine learning is used in box 1, and more and more in one network that goes from box 1 straight to box 6. Such a network still needs frames: its outputs are positions and directions of a hand, in some frame. That is module D3.

Ask: "Which boxes could you skip if the cup always stood in the same place?" (1, 2 and 3. A person shows the arm the points once, and it repeats them. That was in A1.)`,
  );
  [
    ['1', 'See', 'Where is it for the camera?', '(0.05, −0.12, 0.74)', X.S],
    ['2', 'Change frame', 'Where is it for the robot?', '(0.62, 0.05, 0.06)', X.T],
    ['3', 'Find angles', 'Which angles lead there?', '172°, −59°, 102°, −133°, −90°, −98°', X.T],
    ['4', 'Plan', 'How does it get there?', 'Angles as a function of time', X.T],
    ['5', 'Control', 'How hard must each motor push?', '500 times a second', X.A],
    ['6', 'Check', 'Is the hand really there?', 'Look again with a sensor', X.S],
  ].forEach((p, i) => {
    const x = 0.6 + i * 2.045,
      w = 1.9;
    D.card(s, x, 2.3, w, 3.05);
    D.dot(s, x + 0.15, 2.46, 0.5, p[4], p[0], { fs: 18 });
    D.txt(s, p[1], { x: x + 0.74, y: 2.44, w: w - 0.78, h: 0.54, fontSize: 15, bold: true, valign: 'middle' });
    D.txt(s, p[2], { x: x + 0.15, y: 3.15, w: w - 0.28, h: 1.05, fontSize: 16 });
    D.txt(s, p[3], { x: x + 0.15, y: 4.3, w: w - 0.28, h: 0.9, fontSize: 15, bold: true, color: p[4] });
    if (i < 5) D.line(s, x + w + 0.01, 2.71, x + w + 0.14, 2.71, { arrow: true, w: 2, color: X.INK });
  });
  D.txt(s, '**Part 1: boxes 2 and 3.** Part 2: boxes 4 and 5. Sensors: A3, C3.', {
    x: 0.6,
    y: 5.7,
    w: 12.1,
    h: 0.4,
    fontSize: 17,
  });
  D.txt(s, 'Metres. Angles: UR5e, hand 10 cm above the cup.', { x: 0.6, y: 6.2, w: 12.1, h: 0.3, fontSize: 14, color: X.G });
  src(s, `500 per second: ${cites('ur5e_manual')}.`);

  D.courseMap(
    'A2',
    `COURSE MAP (1 min)
A2 is the geometry behind the rest of the course. Frames return in sensors (A3), mobile robots (B1), arms (B2), ROS 2 (C1, where they are called tf), vision (C3), mapping (C4), motion planning (C5), grasping (D1) and robot learning (D3).

Vectors, matrices, sine and cosine are taught slowly in A0. This deck repeats what it needs.

If students keep only one habit from today: never write down a position without saying in which frame.`,
  );

  // ════════════════ A2.1
  D.section('A2.1 Frames and transforms', 'A2.1');

  s = opener(
    'A2.1',
    'Three numbers are not yet a place',
    ['“The cup is at (0.62, 0.05, 0.06).” Seen from where? The numbers become a place only when we know where the measuring started, and in which directions.'],
    'About 55 minutes',
    `Transition slide (1 min).
Small game: ask a student in the front row "Is the door on your left or on your right?", then ask somebody who faces the other way, or turn around and answer yourself. Everybody is right. That is the topic.`,
  );
  await D.fit(s, G + 'A2_part1_slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a cup with its own axes moves around a fixed coordinate frame');

  s = D.slide(
    'Text left',
    'Same cup, two observers, different numbers',
    [
      'The cup does not move. Seen from the robot base, its three numbers stay the same.',
      'The camera moves, and **its** three numbers change all the time, although the cup stands still.',
      'Both are right. Such numbers are called **coordinates**. They always describe two things together: the point, and the place it was measured from.',
      '**A habit for life:** do not write “the cup is at …”. Write “the cup, **seen from the base**, is at …”. Do the same in the names of your variables.',
    ],
    `TWO OBSERVERS (4 min)
Let the animation run once. Ask: "Which numbers can the robot use to grasp?" Both, if it knows where the camera is. That "if" is the rest of this topic.

The camera values are computed from the position of the camera in the picture. Blue is the viewing direction of the camera, so its z is the distance in front of the lens.

VARIABLE NAMES: base_p_cup, or cup_in_base. A few letters in front of a name save hours of searching for a mistake. Show an example from your own code if you have one.

A student may say: "Use the frame of the room for everything." A good idea, but no sensor measures in the frame of the room. Every measurement starts in the frame of the device.`,
  );
  await D.fit(s, G + 'A2_part1_topic1_two_observers.gif', 5.7, 1.35, 7.03, 4.6, 'Animation: the coordinates of a cup, seen from the robot base and from a moving camera');
  cap(s, 'Red x, green y, blue z. All numbers in metres. Only the camera moves.', 5.7, 6.05, 7.03, 0.3);

  s = D.slide(
    'Text left',
    'A frame is a starting point with three arrows',
    [
      'To measure a place we need a starting point and three directions. Together they are called a **frame**.',
      'The starting point is the **origin**. The arrows are the axes **x**, **y** and **z**. They stand at right angles to each other, and each is one unit long.',
      'We draw x in red, y in green and z in blue. Most robot programs do the same.',
      'A frame is attached to a thing: a wheel, a camera, a table. When the thing moves, its frame moves with it.',
    ],
    `WHAT IS A FRAME (2 min)
Point to things in the classroom and ask where their frame could be: the door, a chair, a phone. There is no single right answer. Somebody decides and writes it down.

The arrows in pictures are drawn longer or shorter as needed. In calculations their length is always one.

Remember the colours with "RGB = xyz". Every student who has edited a picture knows red, green, blue in this order.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.95);
  await D.fit(s, A + 'A2_part1_slide07_topic1_body.png', 5.9, 1.5, 6.63, 4.65, 'TurtleBot3 robot with a frame on its body: red arrow forward, green arrow to the left, blue arrow up');
  cap(s, 'x forward, y to the left, z up. Model: TurtleBot3 Burger.', 5.7, 6.4, 7.03, 0.3);

  s = D.slide(
    'Text left',
    'Your right hand shows where the third arrow goes',
    [
      'Choose where x and y point. Then only one direction is correct for z, and your **right hand** shows it.',
      '**Thumb** is x, **index finger** is y, **middle finger** is z. Hold the three fingers at right angles. This is the **right-hand rule**.',
      '**Try it.** Point your thumb to the right and your index finger up. Your middle finger now points towards you.',
      'With the left hand, z comes out the other way. Some 3D programs, such as Unity, use left-handed frames. Their numbers must be converted for a robot.',
    ],
    `RIGHT-HAND RULE (3 min)
Everybody holds up the right hand. Thumb, index and middle finger at right angles. Then: "z up, x to the window. Where is y?" It looks funny and it is remembered.

A few students will use the left hand. Let them compare with a neighbour: the third finger points the other way. There is no way to turn a left hand into a right hand, and no rotation can turn a left-handed frame into a right-handed one.

The hand in the picture is the model of the Shadow Dexterous Hand, bent by a small program until thumb, index and middle finger stood at right angles.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 5.2, { fill: 'F1F4F6' });
  await D.fit(s, A + 'A2_part1_topic1_right_hand.png', 5.9, 1.45, 6.63, 5.0, 'A robot right hand: the red thumb is x, the green index finger is y, the blue middle finger is z');
  src(s, `Left-handed frame of Unity: ${cites('unity_ros')}.`, 5.7, 6.65, 7);

  s = D.slide(
    'Text left',
    'Robot body and camera: same arrows, different habits',
    [
      'Where x points is a free choice. Two habits are common.',
      '**Robot body:** x forward, y left, z up. This is the rule in ROS, a widely used collection of robot software.',
      '**Camera:** z points into the scene, x right and y **down**, because the rows of an image are counted from the top.',
      'A typical mistake is to read the camera’s z as “up”. Then the cup in front of the camera seems to float above the robot.',
    ],
    `TWO CONVENTIONS (3 min)
These are the two conventions they will meet most. Let them find the relation with their hands: camera z = body x, camera x = minus body y, camera y = minus body z.

In ROS the same camera often has two frames, one ending in _link (x forward) and one ending in _optical_frame (z forward), because both are in use at once.

A2.G1 has the conventions of drones, simulators, game engines and CAD files, and the safe way to convert.`,
  );
  D.card(s, 5.7, 1.35, 3.42, 4.9);
  D.card(s, 9.31, 1.35, 3.42, 4.9);
  await D.fit(s, A + 'A2_part1_slide07_topic1_body.png', 5.8, 1.5, 3.22, 3.4, 'TurtleBot3 with its body frame: x forward, y left, z up');
  await D.fit(s, A + 'A2_part1_slide07_topic1_cam.png', 9.41, 1.5, 3.22, 3.4, 'Camera with its frame: z forward, x right, y down');
  D.txt(s, ['**Robot body**', 'x forward, y left, z up'], { x: 5.8, y: 5.15, w: 3.22, h: 0.85, fontSize: 17, align: 'center', paraSpaceAfter: 3 });
  D.txt(s, ['**Camera**', 'x right, y down, z forward'], { x: 9.41, y: 5.15, w: 3.22, h: 0.85, fontSize: 17, align: 'center', paraSpaceAfter: 3 });
  src(s, `Both conventions: ${cites('rep103')}.`, 5.7, 6.4, 7);
  D.deeper(s, 'A2.G1', 'Axis conventions');

  s = D.slide(
    'Text left',
    'An arrow is a walk',
    [
      'Much of this lecture is about **arrows**. Read an arrow as a walk: so many steps to the right, so many steps up.',
      'Written as numbers, walk **a** is (3, 1). A list of numbers like this is called a **vector**.',
      'The same walk twice: multiply both numbers by two. 2 × (3, 1) = (6, 2).',
      'In space there is a third number, for the height.',
    ],
    `VECTORS (3 min)
For most students this is known, for some it is new. Keep it light and use the floor of the classroom: "Three tiles that way, one tile that way."

Ask: "What is the walk back?" (−3, −1). "And half of the walk?" (1.5, 0.5).

Everything that follows uses only these two operations: adding arrows and making them longer or shorter. A matrix, two slides later, is two arrows written side by side.

Lecture A0 has exercises on this.`,
  );
  await fig(s, G + 'A2_part1_topic1_vector.gif', 'Animation: a small robot walks along arrow a and then along arrow b; the sum is one arrow from start to end', {
    cap: 'Dotted: the steps to the right (red) and up (green). Lecture A0 has more practice.',
    key: '**Two walks, one after the other: add the numbers.** (3, 1) and then (1, 3) ends at (4, 4).',
  });

  s = D.slide(
    'Text left',
    'Cosine and sine are the two shadows of an arrow',
    [
      'Take an arrow of length 1. Turn it by an angle **θ** (“theta”).',
      'Light from above: its shadow on the floor is **cos θ**. Light from the side: its shadow on the wall is **sin θ**.',
      'Count the shadows like steps: to the right and up is plus, to the left and down is **minus**.',
      'Flat on the floor the arrow is (1, 0), straight up (0, 1). For other angles, use a calculator.',
      'An arrow of length 5 has shadows five times as long.',
    ],
    `SINE AND COSINE (3 min)
Many students know sine and cosine only as buttons on a calculator or as sides of a triangle. The shadow picture is enough for the whole lecture.

Ask: "At which angle are both shadows equally long?" (45 degrees, both 0.71.)
"What happens beyond 90 degrees?" The arrow leans to the left, so its shadow on the floor lies on the other side: the cosine becomes negative. This explains the minus sign on the next slides.

A length is never negative, so cosine and sine are more than the lengths of the shadows. They are the steps of the walk: how far to the right, how far up, each with a sign.

If you have a lamp and a pencil, do it on the table.`,
  );
  await fig(s, G + 'A2_part1_topic1_sincos.gif', 'Animation: an arrow of length one turns; its shadow on the floor is the cosine, its shadow on the wall is the sine', {
    cap: 'The arrow turns from 0° to 90° and back.',
    key: 'So the arrow is the walk **(cos θ, sin θ)**. At 30° that is (0.87, 0.50).',
  });

  s = D.slide(
    'Text left',
    'Turn the car, and the numbers change',
    [
      'Frame **A** is fixed to the floor. Frame **B** is fixed to a toy car, seen from above. The car turns by the angle θ.',
      'A sticker is glued to the car at (2, 1). Seen from the car it **stays** at (2, 1). Seen from the floor it moves on a circle.',
      'To find it on the floor, walk in the car’s own directions: two steps along the red arrow, one step along the green arrow.',
    ],
    `ROTATION IN THE PLANE (4 min)
Let the class guess the floor numbers at 30 degrees before you discuss them: (1.23, 1.87).

The important sentence: the numbers seen from B do not change. Students who learn that "a rotation matrix moves points" get confused here. In robotics we mostly read it as "the same point, described from another frame". Both readings use the same matrix, and the second one avoids most sign mistakes.

Ask: "What if the angle is 90 degrees?" Two steps up, one step to the left: (−1, 2). No calculation needed, only the arrows. The animation stops there.`,
  );
  await fig(s, G + 'A2_part1_topic1_turning_car.gif', 'Animation: a toy car seen from above turns; the coordinates of a sticker on the car change when seen from the floor', {
    cap: 'Dotted: the walk to the sticker.',
    key: 'One question is left: **where do the red and the green arrow point on the floor?** The next slide has the answer.',
  });

  s = D.slide(
    'Text left',
    'A rotation matrix is two arrows side by side',
    [
      'The **red** arrow has length 1 and stands at the angle θ. Its numbers are (cos θ, sin θ).',
      'The **green** arrow is a quarter turn further. Its numbers are (−sin θ, cos θ). The minus says that it leans to the left.',
      'Write both side by side, as columns. A table of numbers is called a **matrix**. This one is a **rotation matrix**, R.',
      'In any program, **read the columns first**. They tell you which way the thing is turned.',
    ],
    `COLUMNS (5 min)
This is the most useful slide of the topic. Spend time on it.

NOTATION: the A at the upper left and the B at the lower right mean "the arrows of B, seen from A". The matrix takes coordinates in B and gives coordinates in A. In code we write A_R_B, so that A_R_B @ p_B reads naturally: the two Bs touch.

Why is the green arrow (−sin θ, cos θ)? Take the red arrow and turn it by 90 degrees: what was "right" becomes "up", and what was "up" becomes "left". Do it once with a pencil on paper.

IN SPACE there is one more column, for z. EXERCISE (2 min, no calculator): a camera has the matrix with the columns (0, −1, 0), (0, 0, −1), (1, 0, 0). Where does it look? The third column is the camera's z, its viewing direction: (1, 0, 0), so along the robot's x, straight ahead. Its y column is (0, 0, −1): down. A normal camera, mounted upright. They have read a 3 × 3 matrix without calculating.`,
  );
  await D.fit(s, G + 'A2_part1_topic1_turning_car.gif', 5.7, 1.35, 7.03, 3.65, 'Animation: the two columns of the rotation matrix are the red and the green arrow of the turning car');
  formula(
    s,
    'A2_part1_eq_rot',
    [{ t: 'Column 1: the red arrow of B', o: { color: RX, bold: true } }, { t: 'Column 2: the green arrow of B', o: { color: GY, bold: true } }, 'both seen from the floor A'],
    5.7,
    5.15,
    7.03,
    1.5,
    { fs: 24, split: 4.1, size: 15 },
  );
  D.deeper(s, 'A2.G2', 'Tests and repair');

  s = D.slide(
    'Text left',
    'A matrix times a vector is the same walk',
    [
      'The car has turned by 30°. Seen from the car, the sticker is at (2, 1). Where is it on the floor?',
      'Take the first number times the first column. Take the second number times the second column. Add. This is called **matrix times vector**.',
      'It is the walk of the last slides: two steps along red, one step along green.',
      'The sticker is at **(1.23, 1.87)**. Its distance from the origin is still 2.24, because turning does not stretch anything.',
    ],
    `MATRIX TIMES VECTOR (4 min)
Do it on the board, slowly:
2 × (0.866, 0.500) = (1.732, 1.000)
1 × (−0.500, 0.866) = (−0.500, 0.866)
Sum: (1.232, 1.866), rounded (1.23, 1.87).

WHY THREE DIGITS? With the rounded 0.87 you would get 2 × 0.87 = 1.74, and in the end 1.24. Round only the last result.

Some students have learned "row times column". It gives the same numbers: 0.866 × 2 + (−0.500) × 1 = 1.232. The column picture explains why.

CHECK of the length: sqrt(2² + 1²) = 2.24 and sqrt(1.23² + 1.87²) = 2.24.

Ask: "What does the matrix do to the vector (1, 0)?" It returns the first column, the red arrow. "And to (0, 1)?" The second column. This is why the columns are the arrows.`,
  );
  await D.fit(s, A + 'A2_part1_topic1_columns.png', 5.7, 1.35, 4.0, 3.85, 'The walk to the sticker: twice the red arrow, then once the green arrow, ends at 1.23, 1.87');
  D.card(s, 9.85, 1.35, 2.88, 3.85);
  D.txt(s, [{ t: '2 × red', o: { color: RX, bold: true } }, '(1.732, 1.000)', { t: '1 × green', o: { color: GY, bold: true } }, '(−0.500, 0.866)', '**Added**', '**(1.232, 1.866)**'], {
    x: 10.05,
    y: 1.45,
    w: 2.5,
    h: 3.65,
    fontSize: 19,
    valign: 'middle',
    paraSpaceAfter: 8,
  });
  D.card(s, 5.7, 5.35, 7.03, 1.3);
  D.eq(s, 'A2_part1_eq_rotnum', 5.7, 5.35, { fs: 23, w: 7.03, h: 1.3 });

  s = D.slide(
    'Text left',
    'A camera above the table: first turn, then shift',
    [
      'The camera looks straight down. It reports the cup at (0.05, −0.12, 0.74), in its own frame. The robot needs the same place, seen from its base.',
      '**Turn.** The camera’s z points down, its x to the right, its y backwards. In the directions of the robot the report is the walk [[s|(0.12, −0.05, −0.74)]].',
      '**Shift.** The walk starts at the camera, at [[a|(0.50, 0.10, 0.80)]]. Add the two.',
      'The cup is 62 cm in front of the base, 5 cm to the left and 6 cm above the table.',
    ],
    `TURN AND SHIFT (4 min)
Do the turn with the class, one number at a time:
0.05 along the camera's x, which points to the robot's right: −0.05 in y.
−0.12 along the camera's y, which points backwards: 0.12 forward, so +0.12 in x.
0.74 along the camera's z, which points down: −0.74 in z.
Together: (0.12, −0.05, −0.74).

Then the shift: 0.50 + 0.12 = 0.62; 0.10 − 0.05 = 0.05; 0.80 − 0.74 = 0.06.

Ask: "What happens if we shift first and turn afterwards?" A different place. The camera stands at the end of a long walk, and turning the whole walk would move it. The order matters.

It is the cup of slide 3. The numbers are the same.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.0);
  await D.fit(s, A + 'A2_part1_topic1_camera_walk.png', 5.75, 1.38, 6.93, 3.94, 'A camera above a table looks down at a cup; dashed line from the robot base to the camera, dotted line from the camera to the cup');
  formula(s, 'A2_part1_eq_camwalk', ['[[a|Orange]]: where the camera hangs', '[[s|Teal]]: the walk from the camera to the cup'], 5.7, 5.45, 7.03, 1.25, { fs: 17, split: 4.0, size: 14.5 });

  s = D.slide(
    'Text left',
    'A pose says which way and where',
    [
      'Which way a thing is turned is its **orientation**. Where it stands is its **position**. Both together are its **pose**.',
      'The [[t|violet]] table is the orientation of the camera. Its three columns are the three arrows of the camera, seen from the base.',
      'Read the third column: (0, 0, −1). The camera’s z, its viewing direction, points straight down.',
      '**A useful test:** put in (0, 0, 0), the camera’s own origin. The result must be the place where the camera hangs.',
    ],
    `POSE (4 min)
Line by line, for those who want to calculate:
x: 0 × 0.05 + (−1) × (−0.12) + 0 × 0.74 + 0.50 = 0.62
y: (−1) × 0.05 + 0 × (−0.12) + 0 × 0.74 + 0.10 = 0.05
z: 0 × 0.05 + 0 × (−0.12) + (−1) × 0.74 + 0.80 = 0.06

THE TEST with the origin: violet table times (0, 0, 0) is (0, 0, 0). What remains is the orange column, (0.50, 0.10, 0.80). It takes ten seconds. If your program gives something else, look at the numbers. (0.10, 0.50, 0.80) comes from the inverse: the pose was used the wrong way round. (0, 0, 0) means that the shift is missing.

Turning and shifting together is also called a transform. In programs and books both parts are packed into one 4 × 4 table. A2.G3 shows how and why.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.55);
  D.eq(s, 'A2_part1_eq_posenum', 5.95, 1.35, { fs: 23, w: 6.53, h: 2.55 });
  [
    ['Dark', 'the cup, seen from the base', X.INK],
    ['Violet', 'orientation of the camera', X.T],
    ['Teal', 'what the camera has measured', X.S],
    ['Orange', 'position of the camera', X.A],
  ].forEach((r, i) => {
    const y = 4.08 + i * 0.64;
    D.card(s, 5.7, y, 7.03, 0.55);
    D.txt(s, r[0], { x: 5.95, y, w: 1.2, h: 0.55, fontSize: 16, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: 7.2, y, w: 5.4, h: 0.55, fontSize: 16, valign: 'middle' });
  });
  D.deeper(s, 'A2.G3', 'Poses as 4 × 4 matrices');

  s = D.slide(
    'Text top',
    'Chains of frames: neighbouring names cancel',
    [
      'A pose leads from one frame to the next. To go further, write the poses side by side. **Neighbouring names must be equal, and then they disappear.**',
    ],
    `CHAINS (4 min)
Write the formula on the board without the inner names and ask for the missing letters.

Read "base T cup" as "the pose of the cup, seen from the base". The letter on the left is the observer, the letter on the right is the thing.

THE HAND: for grasping, the robot wants to know where the cup is, seen from its own hand. Go backwards from the hand to the base, forward to the camera, then to the cup. Going backwards is the inverse pose: (base T hand) turned round is (hand T base).

HOW DO WE KNOW WHERE THE CAMERA IS? By calibration: the arm shows a printed marker to the camera from many positions, and a program finds the one unknown pose. A2.G3 has the reference. This is one of the first jobs after a camera has been mounted.

For those who like graphs: frames are points, poses are arrows between them, and any path gives the answer.`,
  );
  const node = (x, y, t, col, w = 1.55, h = 0.62, fsz = 17) => H.box(s, t, null, x, y, w, h, col, { fs: fsz });
  D.card(s, 0.6, 2.45, 5.6, 4.2);
  node(0.95, 4.9, 'base', X.INK);
  node(0.95, 2.85, 'hand', X.T);
  node(4.25, 2.85, 'camera', X.S);
  node(4.25, 4.9, 'cup', X.A);
  D.line(s, 1.72, 4.85, 1.72, 3.52, { arrow: true, w: 2.5, color: X.INK });
  D.line(s, 2.55, 4.95, 4.2, 3.45, { arrow: true, w: 2.5, color: X.INK });
  D.line(s, 5.02, 3.52, 5.02, 4.85, { arrow: true, w: 2.5, color: X.INK });
  D.line(s, 2.55, 5.22, 4.2, 5.22, { arrow: true, w: 2.5, color: X.A, dash: 'dash' });
  D.txt(s, 'from the joint angles', { x: 0.7, y: 3.86, w: 0.92, h: 0.72, fontSize: 14, color: X.G, align: 'right' });
  D.txt(s, 'measured once', { x: 2.2, y: 3.62, w: 1.0, h: 0.6, fontSize: 14, color: X.G, align: 'right' });
  D.txt(s, 'from the image', { x: 5.12, y: 3.9, w: 0.95, h: 0.6, fontSize: 14, color: X.G });
  D.txt(s, 'wanted', { x: 2.8, y: 5.28, w: 1.15, h: 0.3, fontSize: 14, bold: true, color: X.A, align: 'center' });
  D.txt(s, 'Solid arrows: poses we know. Dashed: the pose we compute from them.', { x: 0.85, y: 5.85, w: 5.1, h: 0.65, fontSize: 14, color: X.G });
  D.card(s, 6.4, 2.45, 6.33, 2.0);
  D.txt(s, 'Where is the cup for the robot?', { x: 6.65, y: 2.6, w: 5.8, h: 0.35, fontSize: 17, bold: true });
  D.eq(s, 'A2_part1_eq_chain', 6.65, 3.0, { fs: 26, w: 5.83, h: 0.75, align: 'left' });
  D.txt(s, 'T is a pose. Left letter: seen from. Right letter: the thing.', { x: 6.65, y: 3.85, w: 5.8, h: 0.4, fontSize: 15, color: X.G });
  D.card(s, 6.4, 4.65, 6.33, 2.0);
  D.txt(s, 'And where is it for the hand?', { x: 6.65, y: 4.8, w: 5.8, h: 0.35, fontSize: 17, bold: true });
  D.txt(s, 'Go **backwards** from the hand to the base, then forward to the camera and the cup. A pose used backwards is called the **inverse** pose.', {
    x: 6.65,
    y: 5.2,
    w: 5.8,
    h: 1.3,
    fontSize: 16,
  });

  s = D.slide(
    'Text left',
    'A real robot is a tree of frames',
    [
      'Each arrow is one pose. Some **never change**: the laser is screwed on. Others **change all the time**: the wheels turn, the robot drives.',
      'Every frame except the top one hangs on one other frame, its **parent**. So there is one way between any two frames.',
      'In ROS 2, **tf2** keeps this tree for the last ten seconds. A program can ask: “Where was the laser before?”',
    ],
    `TREE OF FRAMES (3 min)
The offsets are from the robot description file of the TurtleBot3 Burger, published by ROBOTIS. The names are the real ones: base_link, wheel_left_link, wheel_right_link, imu_link, base_scan.

EXERCISE (1 min): the laser sees a wall exactly 1.00 m straight ahead. How far is the wall from the body frame? The laser sits 3.2 cm BEHIND the origin (x = −0.032), so 1.00 − 0.032 = 0.968 m. Three centimetres decide whether you scratch the wall.

TIME matters, too: at 0.22 m/s the robot moves 4.4 cm in 0.2 s. Combine an old image with a new position, and the cup is 4.4 cm off. This is why tf2 stores the poses of the last seconds with their times. Ten seconds is the default; a program can ask for more. A question about an older moment gives an error, and so does a question about two frames that are not in the same tree.

Between map and body there are two more frames in a real ROS system (odom and base_footprint). They are explained in C1.2 and C4, where they are needed. Leave them out here unless somebody asks.`,
  );
  {
    const nd = (t, x, y, col, w = 1.6) => H.box(s, t, null, x, y, w, 0.52, col, { fs: 15 });
    D.card(s, 5.7, 1.35, 7.03, 5.2);
    nd('map', 6.95, 1.65, X.T);
    nd('body', 6.95, 3.05, X.INK);
    D.line(s, 7.75, 2.2, 7.75, 3.02, { arrow: true, w: 2.5, color: X.A });
    D.txt(s, 'changes while driving', { x: 7.9, y: 2.4, w: 2.2, h: 0.35, fontSize: 14, color: X.G });
    [
      ['left wheel', X.A, ['8 cm left'], X.A],
      ['right wheel', X.A, ['8 cm right'], X.A],
      ['motion sensor', X.S, ['3.2 cm back', '6.8 cm up'], X.G],
      ['laser', X.S, ['3.2 cm back', '17.2 cm up'], X.G],
    ].forEach((q, i) => {
      const x = 5.85 + i * 1.72;
      D.line(s, 7.75, 3.6, x + 0.8, 4.82, { arrow: true, w: 2.5, color: q[3] });
      nd(q[0], x, 4.85, q[1]);
      D.txt(s, q[2], { x: x - 0.05, y: 5.45, w: 1.7, h: 0.65, fontSize: 14, color: X.G, align: 'center', paraSpaceAfter: 0 });
    });
    await D.fit(s, A + 'A1_slide02_opening_tb3.png', 10.45, 1.5, 2.1, 2.75, 'TurtleBot3 Burger, a small robot with two wheels and a laser scanner on top');
  }
  src(s, `${cites('turtlebot3', 'rep105', 'tf2_buffer')}.`, 5.7, 6.65, 7.03);

  s = D.slide(
    'Title only',
    'Five ways to get a frame wrong',
    null,
    `FINDING FRAME MISTAKES (3 min)
This table is worth printing.

Row 1: robot programs such as RViz, Foxglove, Webots and MuJoCo can draw the red, green and blue arrows. Switch them on before you start to think.

The second column names a POSSIBLE cause. The same sign can have another one, so do the quick test before you change the program.

Row 2: a pose can be used in two directions, and it is easy to take the wrong one. Test it: the origin of the camera must land where the camera is. For the camera above the table the inverse gives (0.10, 0.50, 0.80). The result (0, 0, 0) has another cause: the shift is missing.

Row 4 is the hardest, because the mistake disappears when you stop the robot to look at it.

Row 5 cannot be found in the program. It is a question of measuring and needs a calibration.

Ask: "The robot always grips 3 cm too far to the left, whatever the object is. Which row?" (5. A constant error means a wrong shift. If the error grew with the distance of the object, an angle would be wrong.)`,
  );
  D.table(
    s,
    [
      ['What you see', 'Possible cause', 'Quick test'],
      ['**The cup appears above the robot**', 'Camera z was read as “up”', 'Draw the arrows. Which one meets the cup?'],
      ['**The arm reaches below the floor**', 'The pose was used backwards', 'Put in (0, 0, 0): the place of the camera?'],
      ['**Everything is 1,000 times too far**', 'Millimetres and metres', 'Print the largest number'],
      ['**Wrong only while moving**', 'Image and position are from different moments', 'Compare the two times'],
      ['**Always a few centimetres off**', 'The camera is not where the program thinks', 'Look at one marker from two sides'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 3.73, 4.0], fs: 17, rowH: [0.45, 0.84, 0.84, 0.84, 0.84, 0.84] },
  );
  D.txt(s, '**For all five:** draw the frames before you read the code.', { x: 0.6, y: 6.25, w: 12.1, h: 0.4, fontSize: 18 });

  const map = (s, sol) => {
    const gx = 6.35,
      gy = 6.2,
      u = 0.92;
    D.card(s, 5.7, 1.35, 7.03, 5.3);
    for (let i = 0; i <= 6; i++) D.line(s, gx + i * u, gy, gx + i * u, gy - 5 * u, { color: 'D3DAE0', w: 1 });
    for (let i = 0; i <= 5; i++) D.line(s, gx, gy - i * u, gx + 6.4 * u, gy - i * u, { color: 'D3DAE0', w: 1 });
    D.line(s, gx, gy, gx + 1.25 * u, gy, { arrow: true, w: 4, color: RX });
    D.line(s, gx, gy, gx, gy - 1.25 * u, { arrow: true, w: 4, color: GY });
    D.txt(s, 'map', { x: gx - 0.52, y: gy + 0.08, w: 0.6, h: 0.3, fontSize: 14, bold: true, color: X.G });
    const rx = gx + 2 * u,
      ry = gy - u;
    D.line(s, rx, ry, rx, ry - 1.0 * u, { arrow: true, w: 4, color: RX });
    D.line(s, rx, ry, rx - 1.0 * u, ry, { arrow: true, w: 4, color: GY });
    D.dot(s, rx - 0.2, ry - 0.2, 0.4, X.INK, '', { name: 'Robot' });
    D.txt(s, 'robot at (2, 1)', { x: rx + 0.32, y: ry - 0.17, w: 1.8, h: 0.34, fontSize: 15, bold: true, valign: 'middle' });
    [1, 2, 3, 4, 5, 6].forEach((i) => D.txt(s, String(i), { x: gx + i * u - 0.15, y: gy + 0.08, w: 0.3, h: 0.26, fontSize: 14, color: X.G, align: 'center' }));
    [1, 2, 3, 4, 5].forEach((i) => D.txt(s, String(i), { x: gx - 0.36, y: gy - i * u - 0.13, w: 0.26, h: 0.26, fontSize: 14, color: X.G, align: 'right' }));
    if (sol) {
      D.line(s, rx, ry - 1.05 * u, rx, ry - 3 * u + 0.02, { w: 3, color: RX, dash: 'dash' });
      D.line(s, rx, ry - 3 * u, rx - u + 0.2, ry - 3 * u, { w: 3, color: GY, dash: 'dash' });
      D.dot(s, rx - u - 0.17, ry - 3 * u - 0.17, 0.34, X.P, '', { name: 'Cup' });
      D.txt(s, 'cup (1, 4)', { x: rx - u - 0.55, y: ry - 3 * u - 0.55, w: 1.4, h: 0.32, fontSize: 15, bold: true });
      D.txt(s, '3 squares ahead', { x: rx + 0.12, y: ry - 2.4 * u, w: 1.7, h: 0.32, fontSize: 15, color: RX, bold: true });
      D.txt(s, '1 to the left', { x: rx + 0.12, y: ry - 3 * u - 0.36, w: 1.5, h: 0.32, fontSize: 15, color: GY, bold: true });
    }
  };
  s = D.slide(
    'Text left',
    'Two minutes with paper and pencil',
    [
      'A small robot stands on the floor at **(2, 1)**, seen from the map. It has turned by **90°**, so its nose points along the y axis of the map.',
      'Its camera reports a cup **3 m ahead and 1 m to the left**.',
      '**1.** Where is the cup on the map? Draw it first.',
      '**2.** Write down the rotation matrix of the robot. Where does its x arrow point on the map? And its y arrow?',
      '**3.** A second robot stands at (0, 0) and has not turned. What does **it** measure for the same cup?',
      'Compare with your neighbour. The answer is on the next slide.',
    ],
    `IN-CLASS EXERCISE (3 min)
Give two minutes of silence, then one minute with the neighbour. Walk around and look at the drawings.

If somebody writes (5, 2), ask them to stand up, turn like the robot and point to the cup.`,
  );
  map(s, false);

  s = D.slide(
    'Text left',
    'The answer: turn first, then add',
    [
      '**1.** The nose points up on the map. “3 m ahead” is three squares up. “1 m to the left” is one square to the left. Start at (2, 1) and you reach **(1, 4)**.',
      '**2.** The robot’s x arrow is (0, 1), its y arrow is (−1, 0). These are the two columns of the matrix.',
      '**3.** The second robot has the same frame as the map. It measures (1, 4): one metre ahead, four metres to the left.',
      'A common wrong answer is (5, 2): adding 3 and 1 without turning first.',
    ],
    `ANSWER (2 min)
1. (2, 1) + 3 × (0, 1) + 1 × (−1, 0) = (1, 4).
2. R has the columns (0, 1) and (−1, 0). Check: 3 × (0, 1) + 1 × (−1, 0) = (−1, 3); plus (2, 1) gives (1, 4).
3. The frame of the second robot is the same as the map, so it measures the map coordinates.

This is the end of A2.1. Students who can do this exercise have understood the topic.`,
  );
  map(s, true);

  // ════════════════ A2.2
  D.section('A2.2 Forward kinematics', 'A2.2');

  s = opener(
    'A2.2',
    'The angles are known. Where is the hand?',
    ['A sensor in each joint measures one angle. With some geometry, this list of angles becomes a place in the room.'],
    'About 25 minutes',
    `Transition slide (1 min). Back to the question from the title slide: usually no sensor measures where the hand is. It is computed from the joint angles, many times per second.`,
  );
  await D.fit(s, G + 'A2_part1_slide26_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a UR5e arm moves its joints and the hand draws a path');

  s = D.slide(
    'Text left',
    'Put the links tip to tail',
    [
      'A robot arm is a chain. The stiff pieces are called **links**. The places where it bends are the **joints**.',
      'This arm has two of each. The first link points at the angle [[t|q₁]]. The second link sits on the first, so it points at [[t|q₁]] + [[a|q₂]]. **Angles add up along the arm.**',
      'Walk along link 1, then along link 2, and you are at the hand. Two arrows, one after the other.',
    ],
    `FORWARD KINEMATICS, TWO LINKS (4 min)
Robotics uses the letter q for joint angles. q₁ is the shoulder, q₂ is the elbow. The elbow angle is measured from the straight line of the first link, so q₂ = 0 means a straight arm.

BODY EXERCISE: close your eyes, stretch out your arm, touch your nose. Your brain has just done this calculation, with sensors in the muscles and joints. Then hold a pencil and touch the nose with the pencil: the model in your head has grown by one link in a second. In a robot, somebody has to enter the length of the pencil.

This two-link arm stays with us for the rest of the lecture, always with the same lengths and colours.`,
  );
  await fig(s, G + 'A2_part1_topic2_two_links.gif', 'Animation: a two-link arm bends its two joints; the angles add up along the arm and the hand follows', {
    cap: 'Dark: link 1. Teal: link 2. Yellow: the hand.',
    key: 'Computing the place of the hand from the joint angles is called **forward kinematics**. It always has exactly one answer.',
  });

  s = D.slide(
    'Text left',
    'The same walk in numbers',
    [
      'Shoulder [[t|q₁ = 30°]], elbow [[a|q₂ = 45°]]. The second link therefore points at 30° + 45° = **75°**.',
      'Each link is an arrow. Its steps are length times cosine to the right and length times sine up.',
      '**Link 1:** 0.346 right, 0.200 up.',
      '**Link 2:** 0.078 right, 0.290 up.',
      '**Hand:** (0.424, 0.490), in metres from the shoulder.',
      '**A quick test** for your own program: **turn the shoulder**, q₁ = 30°, and set q₂ = 0. The arm is straight, and the hand must be at (0.606, 0.350).',
    ],
    `NUMBERS (4 min)
On the board:
x = 0.40 cos 30° + 0.30 cos 75° = 0.346 + 0.078 = 0.424
y = 0.40 sin 30° + 0.30 sin 75° = 0.200 + 0.290 = 0.490

THE CLASSIC MISTAKE is to write cos(q₂) instead of cos(q₁ + q₂). Here it would give x = 0.559 instead of 0.424, 13 cm too much. With the same mistake in the sine y is 0.412 instead of 0.490, and the hand is 16 cm off. The test with q₁ = 30° and q₂ = 0 finds it: with the wrong formula the second link would always point to the right, and the hand would be at (0.646, 0.200). Turn the shoulder for the test! With q₁ = 0 the wrong formula gives the right numbers.

Rounded to centimetres the steps are 0.35 and 0.08, and their sum would be 0.43. That is why we keep three digits until the end.

In a program, angles are in radians: 180 degrees are π, about 3.14. One radian is 57.3 degrees. Forgetting the conversion is the second classic mistake.`,
  );
  await fig(s, A + 'A2_part1_topic2_worked_example.png', 'The two links as arrows with their steps to the right and up; the hand is at 0.424, 0.490');
  formula(s, 'A2_part1_eq_fk2', 'l₁, l₂: lengths of the two links', 5.7, 5.85, 7.03, 1.0, { fs: 18, split: 4.9, size: 14.5 });

  s = D.slide(
    'Text left',
    'Where can the hand go at all?',
    [
      'Try very many pairs of angles and mark the hand each time. The cloud of dots is the **workspace**: all places the hand can reach.',
      'Arm straight: the hand is **0.70 m** away (0.40 + 0.30). Arm folded back: **0.10 m** (0.40 − 0.30). It cannot come closer. The workspace is a ring.',
      'Real joints have stops, so the real workspace is smaller. The right picture shows an example.',
    ],
    `WORKSPACE (3 min)
Ask before the animation has filled in: "Which shape will come out?" Many expect a full disc.

If both links had the same length, the hole would vanish and the hand could reach its own shoulder. Let them compare with their own arm: the upper arm and the forearm with the hand are not far apart in length.

DATA SHEETS give one number, the reach: 850 mm for the UR5e (December 2026). It means the best case, with the arm stretched out. In A2.3 we see that a stretched arm has lost a direction of motion. When you plan a workplace, stay well inside.

FOR SAFETY this number is too small. By our own calculation with the table of the maker the flange, the end of the last joint, gets up to 0.97 m away from the first axis, and a gripper with its load reaches even further. Never plan the distance between people and an arm with the reach of the data sheet.

This way of drawing a workspace (random angles, one dot each) works for every robot arm.`,
  );
  await fig(s, G + 'A2_part1_topic2_workspace.gif', 'Animation: random joint angles fill a ring-shaped workspace, one dot per posture; joint limits leave only a part of it', {
    cap: 'Every dot is one random pair of joint angles.',
    key: 'Near the edge the hand arrives only with a nearly straight arm, pointing outwards. **Put the work in the middle of the ring.**',
  });

  s = D.slide(
    'Text left',
    'Turn, walk, turn, walk: the arm as a chain of frames',
    [
      'The same arm again, now in the language of frames. A small frame starts at the shoulder and travels to the hand.',
      '[[t|Turn 30°]]. **Walk 0.40 m** along the red arrow. [[a|Turn 45°]]. [[s|Walk 0.30 m]] along the red arrow, which now points in a new direction.',
      'One turn and one walk together are one **pose**: T₁(q₁) for joint 1 with its link, T₂(q₂) for joint 2 with its link.',
      'The place is (0.424, 0.490), as before. The chain also tells which way the hand points: 75°.',
    ],
    `TURN AND WALK (3 min)
Let a student play the frame: arms out to the front (red) and to the left (green). "Turn left by 30 degrees. Walk four steps. Turn left by 45 degrees. Walk three steps." The student always walks forward, in his or her own direction.

This is the same calculation as on the last slide but one. The difference: we no longer need a formula for the whole arm. We need one small move per joint.

WRITTEN AS POSES: T₁(30°) has the rotation by 30° and the position (0.346, 0.200). T₂(45°) has the rotation by 45° and the position (0.212, 0.212), seen from the turned frame at the elbow. The chain rule of A2.1 gives the position: turn the second position by 30° and add the first one. (0.078, 0.290) + (0.346, 0.200) = (0.424, 0.490).

Ask: "What changes for an arm with three links?" One more turn and one more walk.`,
  );
  await fig(s, G + 'A2_part1_topic2_turn_and_walk.gif', 'Animation: a small frame starts at the shoulder, turns 30 degrees, walks 0.40 m, turns 45 degrees, walks 0.30 m and arrives at the hand', { cap: 'Red: the direction in which the frame walks. Pale: the stops on the way.' });
  D.card(s, 5.7, 5.5, 7.03, 1.15);
  D.eq(s, 'A2_part1_eq_chain2', 5.7, 5.5, { fs: 17, w: 7.03, h: 1.15 });

  s = D.slide(
    'Text left',
    'Six joints: a chain of six poses',
    [
      'In space, the formula with all sines and cosines fills a page. The idea stays the same: **a frame on every joint**, one pose per joint.',
      '**T₁(q₁)** says: turn about joint 1 by q₁, then move to joint 2. T₂ to T₆ work in the same way. The chain leads from the base to the hand.',
      'The [[t|violet angles]] change when the robot moves. The lengths of the links never change. They are written once, in a file that describes the robot.',
      'In ROS this file is called **URDF**: a list of links, joints and poses that a program reads.',
    ],
    `SIX JOINTS (3 min)
T₁(q₁) is "the pose of frame 1 seen from the base, when joint 1 stands at q₁". T₂(q₂) is the pose of frame 2 seen from frame 1, and so on. Six such poses in a row, and the last frame is the hand. Compared with the small arm, the axes now point in different directions, so each pose also has a fixed tilt.

URDF stands for Unified Robot Description Format. It is a text file. If you can, open the one of the UR5e and scroll through it: names, lengths, and also masses and shapes, which part 2 needs.

There is an older and shorter way to describe an arm, a table with four numbers per joint. It is in the data sheets of many robot makers. A2.G4 shows the table of the UR5e, a program of fifteen lines that reads it, and a newer method that needs no frames on the links.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.15);
  await D.fit(s, A + 'A2_part1_slide02_opening_chain.png', 5.85, 1.45, 6.73, 3.95, 'UR5e arm with a frame of three coloured arrows on every joint');
  D.card(s, 5.7, 5.65, 7.03, 1.0);
  D.eq(s, 'A2_part1_eq_chain6', 5.7, 5.65, { fs: 20, w: 7.03, h: 1.0 });
  D.deeper(s, 'A2.G4', 'Tables, code, screw axes');

  s = D.slide(
    'Text left',
    'Repeatable is not the same as accurate',
    [
      '**Repeatability:** the same command many times. How far apart are the results? For the UR5e: **±0.03 mm** (December 2026), less than a hair.',
      '**Accuracy:** how close does the hand come to a place given in numbers? If a link is 0.5 mm longer than the file says, the hand is 0.5 mm off, and the program does not notice.',
      'If a person **shows** the arm its points, repeatability is enough. For numbers from a **camera**, accuracy matters.',
    ],
    `REPEATABILITY AND ACCURACY (4 min)
Ask: "A clock that is always exactly five minutes late: accurate or repeatable?"

A human hair is roughly 0.05 to 0.1 mm thick.

Repeatability is measured with a standard test (ISO 9283): one load, one speed, a warm robot, the same poses again and again. The ±0.03 mm in the data sheet is the "pose repeatability" of this test. With another load or another tool it can be different.

SHOWING THE POINTS works as long as the tool, the table and the parts stay where they were. Points that are computed between two shown points need accuracy again.

The data sheet gives the repeatability. The accuracy is often missing in the data sheet. Ask for it if you use a camera.

CALIBRATION is the answer to a wrong model: measure the hand from outside in many positions and adjust the lengths and angles in the file until they agree with the measurement. A2.G4 has the method and a simulated example.

Experiment 4 of this week's exercise shows a robot that is wrong everywhere and reports "error 1 mm".`,
  );
  {
    const target = (x, t, pts, sub) => {
      const y = 1.35,
        w = 3.42,
        cx = x + w / 2,
        cy = y + 1.6;
      D.card(s, x, y, w, 4.75);
      [2.6, 1.75, 0.9].forEach((d, i) =>
        s.addShape(S.ellipse, { x: cx - d / 2, y: cy - d / 2, w: d, h: d, fill: { color: i % 2 ? X.LT : X.W }, line: { color: X.G, width: 1 }, objectName: 'Target ring' }),
      );
      pts.forEach((p) => D.dot(s, cx + p[0] * 1.6 - 0.08, cy + p[1] * 1.6 - 0.08, 0.16, X.A, ''));
      D.txt(s, t, { x: x + 0.2, y: y + 3.15, w: w - 0.4, h: 0.45, fontSize: 18, bold: true, align: 'center', valign: 'middle' });
      D.txt(s, sub, { x: x + 0.25, y: y + 3.62, w: w - 0.5, h: 0.9, fontSize: 16, color: X.G, align: 'center' });
    };
    target(5.7, 'Repeatable, not accurate', [[0.42, -0.36], [0.5, -0.42], [0.45, -0.28], [0.54, -0.33], [0.38, -0.44], [0.47, -0.36]], 'A good arm with a wrong model');
    target(9.31, 'Accurate on average', [[0.32, 0.1], [-0.3, 0.22], [0.05, -0.36], [-0.18, -0.2], [0.2, 0.34], [-0.05, 0.02]], 'An arm with a loose gear');
  }
  src(s, `±0.03 mm: ${cites('ur5e_data')}. Test: ISO 9283. The targets are drawings.`, 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'A long arm makes small errors big',
    [
      'One motor stands at a slightly wrong angle. The rest of the arm turns with it, and the hand is off by',
      '**distance from the joint axis × angle in radians**.',
      'A **radian** is another unit for angles, the one that programs use. One radian is about 57°, and 1° is about 0.0175 radians.',
      '**Example.** The arm is stretched out level, the hand is 0.85 m from the shoulder axis. The shoulder is wrong by a tenth of a degree: 0.85 m × 0.00175 = **1.5 mm** at the hand.',
      'At this distance, 0.03 mm corresponds to an angle of only 0.002°.',
    ],
    `SMALL ANGLES (3 min)
Show it with a long stick: turn the wrist by one degree and watch the tip.

WHICH DISTANCE? The one measured at a right angle to the axis of the joint. For the shoulder of a stretched arm it is the whole arm. For the last wrist joint it is only the distance of the tool tip from its axis. If the tip lies on this axis, an error of this joint does not move it at all.

The rule "error = distance times angle" is exact enough for small angles. It returns in many places: a camera that is mounted 1° wrong and looks at a cup 1 m away sees it 17 mm beside its real place.

Look at it from the other side: 0.03 mm / 850 mm = 0.000035 radians = 0.002 degrees. This is a conversion for comparison. It says how small the angle is that belongs to 0.03 mm, and nothing about the sensor that is built in. The larger errors come from the model: link lengths, zero positions of the joints, bending, temperature.

The same rule, read as "speed = length times turning speed", is the start of A2.8.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'Error at the hand in mm', labels: ['0.01°', '0.05°', '0.1°', '0.5°', '1°'], values: [0.148, 0.742, 1.484, 7.418, 14.835] }], {
    x: 5.7,
    y: 1.35,
    w: 7.03,
    h: 4.9,
    barDir: 'col',
    chartColors: ['E4572E'],
    ...D.chartFonts,
    valAxisHidden: true,
    valGridLine: { style: 'none' },
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: '0.0',
    valAxisMinVal: 0,
    valAxisMaxVal: 17,
    dataLabelFontSize: 16,
    catAxisLabelFontSize: 15,
    showCatAxisTitle: true,
    catAxisTitle: 'Error of one joint angle',
    catAxisTitleFontSize: 14,
    catAxisTitleColor: X.G,
    barGapWidthPct: 60,
    showTitle: true,
    title: 'Error at the hand in millimetres, arm stretched to 0.85 m',
    titleFontSize: 15,
    titleColor: X.INK,
    showLegend: false,
    altText: 'Bar chart: a joint error of 0.01, 0.05, 0.1, 0.5 and 1 degree moves the hand by 0.15, 0.74, 1.5, 7.4 and 14.8 mm',
    objectName: 'Error at the hand',
  });
  src(s, `Computed for this course. Reach and repeatability: ${cites('ur5e_data')}.`, 5.7, 6.4, 7.03);

  // ════════════════ A2.3
  D.section('A2.3 Inverse kinematics', 'A2.3');

  s = opener(
    'A2.3',
    'The hand should be there. Which angles does it need?',
    ['The useful question runs backwards. It can have no answer, one answer, several answers or infinitely many.'],
    'About 40 minutes',
    `Transition slide (1 min). Ask everybody to touch the desk with one finger. Then: "Move only your elbow, the finger stays." With your own arm you have just shown that there are infinitely many answers.`,
  );
  await D.fit(s, G + 'A2_part1_slide32_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: the hand of a UR5e arm follows a figure of eight');

  s = D.slide(
    'Text left',
    'Backwards there are two answers, or one, or none',
    [
      'We know where the hand should be and look for the joint angles. This is called **inverse kinematics**. Almost every robot task needs it.',
      'Inside the ring there are **two** answers: elbow up and elbow down. Both put the hand on exactly the same point.',
      'At the outer edge the two become **one**: the straight arm.',
      'One millimetre further out there is **none**.',
    ],
    `TWO ANSWERS (4 min)
Let the class watch the moment when the target reaches the edge, 700.0 mm from the shoulder: the two arms become one straight arm. Half a millimetre before it there are still two answers, only 4 degrees apart at the shoulder. A little further out, the target turns red and the arm cannot follow.

COUNTING: in general, inverse kinematics has zero, one, several or infinitely many answers. "One" happens at the edge of the workspace. "Infinitely many" comes with a seventh joint, and in some special postures of a six-joint arm.

Which elbow is better? It depends. The table may be in the way, a joint may be near its stop, or one posture is closer to the present one. The last one is the most common choice in software.

Compare with forward kinematics: always one answer. Students of computer science know the pattern. It is easy to draw a picture of a scene, and hard to find the scene from the picture.`,
  );
  await fig(s, G + 'A2_part1_topic3_two_answers.gif', 'Animation: elbow-up and elbow-down postures reach the same moving target; at the edge, 0.70 m away, they become one straight arm; further out there is no answer', {
    cap: 'Dashed line: the edge of the workspace.',
    key: 'A program for inverse kinematics must tell you **which** answer it chose. It must also say when there is none.',
  });

  s = D.slide(
    'Text left',
    'Changing the answer in the middle is dangerous',
    [
      'The hand should stay where it is. The program first finds one elbow, and a moment later the other. Both are correct answers.',
      'To get from one to the other, the arm swings through the room. In the middle our hand is **18 cm** away from its target.',
      'Real robots do this when their program allows it. It can hurt people.',
    ],
    `THE FLIP (2 min)
The animation moves both joints evenly from one solution to the other. Target: (0.43, 0.30). The largest distance between hand and target on the way is 18 cm.

This happens when a program computes every point of a path separately and takes the first solution it finds. It looks fine in a list of numbers.

BEFORE A REAL ARM MOVES. Never send computed angles to a real arm without a check. The program compares each new set of angles with the present posture. If a joint would have to jump, or if one is outside its limits, it does not send the command. It also checks the whole way: speed, and no people and no things in the path. Try it in a simulation first. All this protects no hand inside the arm: before anybody touches it, arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).

Ask: "Your program may only answer with the closest solution. Can the arm still get into trouble?" Yes, near the edge, where the two solutions meet. That is the subject of the slides on singularities.`,
  );
  await fig(s, G + 'A2_part1_topic3_flip.gif', 'Animation: the arm changes from one elbow solution to the other and the hand leaves its target on the way', {
    cap: 'At the start and at the end the hand is on the target. In between it is not.',
    key: '**The usual rule:** take the answer closest to where the joints are now, and check the way there. If there is none nearby, stop with a message.',
  });

  s = D.slide(
    'Text left',
    'For two joints, a triangle is enough',
    [
      'Shoulder, elbow and hand form a triangle. We know the lengths of all three sides, so we can compute its angles.',
      '**Target (0.424, 0.490).** It is 0.648 m away from the shoulder.',
      '**Elbow.** For the sides 0.40, 0.30 and 0.648 m the elbow bends by [[a|45°]], to one side or to the other.',
      '**Shoulder.** The target lies in the direction 49.1°. The bent elbow takes away 19.1° or adds 19.1°. So the shoulder stands at [[t|30°]] or at [[t|68.2°]].',
      '**Check:** put 30° and 45° into the forward kinematics. You are back at the target. The next slide computes the 45° and the 19.1°.',
    ],
    `THE TRIANGLE (5 min)
First only the plan, without the calculation: distance, elbow, shoulder, check. The numbers come on the next slide.

Two sides are the links, 0.40 and 0.30 m. The third side is the distance of the target, sqrt(0.424² + 0.490²) = 0.648 m (0.64798 with more digits).
q₁ = 49.1 − 19.1 = 30.0° with q₂ = +45°, or 49.1 + 19.1 = 68.2° with q₂ = −45°.

Earlier we put 30° and 45° into the forward kinematics and got this point. The circle is closed. Teach the check as a habit: finding the angles is hard work, checking them takes one line.

The result is the function "ik" in this week's exercise.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.55);
  await D.fit(s, A + 'A2_part1_topic3_triangle.png', 5.85, 1.45, 6.73, 3.35, 'Triangle of shoulder, elbow and hand with the sides 0.40, 0.30 and 0.648 m and the angles');
  D.table(
    s,
    [
      ['', 'Shoulder q₁', 'Elbow q₂', 'Hand'],
      ['**First answer**', '49.1° − 19.1° = **30.0°**', '**+45°**', '(0.424, 0.490)'],
      ['**Second answer**', '49.1° + 19.1° = **68.2°**', '**−45°**', '(0.424, 0.490)'],
    ],
    { x: 5.7, y: 5.1, w: 7.03, colW: [1.75, 2.45, 1.13, 1.7], fs: 15.5, rowH: [0.42, 0.5, 0.5] },
  );

  s = D.slide(
    'Text left',
    'The elbow angle in four small steps',
    [
      '**1.** Square the distance to the target: d² = 0.424² + 0.490² = 0.41988. Keep all digits until the end.',
      '**2.** Put the three sides into the **law of cosines** (below). It is the theorem of Pythagoras for triangles without a right angle.',
      '**3.** Ask the calculator which angle has the cosine 0.708 (key cos⁻¹): **45°**.',
      '**4.** The same law gives the angle at the shoulder. Its cosine is (0.160 + 0.41988 − 0.090) / (2 × 0.40 × 0.64798) = 0.945: [[s|19.1°]].',
      '**Why 45° and not 135°?** Inside the triangle the angle is [[t|135°]]. A joint angle counts from the straight arm: 180° − 135° = [[a|45°]].',
    ],
    `LAW OF COSINES (5 min)
Do it on the board, one line at a time, with a calculator.
d² = 0.424² + 0.490² = 0.179776 + 0.240100 = 0.419876, so d = 0.647978 m.
The squares of the links: 0.40² = 0.160 and 0.30² = 0.090.
Above the line: 0.419876 − 0.160 − 0.090 = 0.169876. Below the line: 2 × 0.40 × 0.30 = 0.240.
0.169876 / 0.240 = 0.708, and the calculator shows 44.9°. The missing 0.1° comes from the target, which we rounded to millimetres. So 45°.

AT THE SHOULDER: (0.160 + 0.419876 − 0.090) / (2 × 0.40 × 0.647978) = 0.489876 / 0.518382 = 0.9450, and cos⁻¹ 0.9450 = 19.1°. KEEP THE DIGITS: with the rounded 0.490 / 0.518 the calculator shows 18.9°, because a small error in a cosine near 1 is a large error in the angle.
DIRECTION OF THE TARGET: tan⁻¹(0.490 / 0.424) = 49.1°.
SHOULDER: 49.1° − 19.1° = 30.0°.

THE SIGN. In school the law reads c² = a² + b² − 2ab cos γ, with the angle γ inside the triangle. The joint angle is q₂ = 180° − γ, and cos γ = −cos q₂. So the minus becomes a plus, and solving for cos q₂ gives the formula on the slide.

SPECIAL CASES as a test: straight arm, d = 0.70: (0.49 − 0.25) / 0.24 = 1, so 0°. Folded arm, d = 0.10: (0.01 − 0.25) / 0.24 = −1, so 180°. Further out, the result is larger than 1, and no angle has such a cosine: out of reach.

In a program the direction comes from atan2, which also works to the left of the shoulder. A2.G5 has the general formulas.`,
  );
  await fig(s, A + 'A2_part1_topic3_elbow_angle.png', 'Triangle of shoulder, elbow and hand: 135 degrees inside at the elbow, 45 degrees from the straight line, 19.1 degrees at the shoulder, target in the direction 49.1 degrees');
  D.card(s, 5.7, 5.75, 7.03, 0.95);
  D.eq(s, 'A2_part1_eq_cosrule', 5.7, 5.75, { fs: 17, w: 7.03, h: 0.95 });
  D.deeper(s, 'A2.G5', 'Formulas and solvers');

  s = D.slide(
    'Text right',
    'A UR5e can reach one pose in eight ways',
    [
      'Same place, same direction, up to **eight** separate postures: **two** shoulders (facing the target or reaching over the back), times **two** elbows, times **two** wrists.',
      'For an arm like this one, formulas give all eight at once. Then the program has to **choose**.',
      'Here postures 1, 2, 7 and 8 run into the table. From the others, take the one closest to the present one, if the way there is free.',
      'A joint can also make a full extra turn. For the arm this is the same posture. For the **cable** it is not.',
    ],
    `EIGHT ANSWERS (4 min)
All eight were found by a search from 400 random starting postures and checked with the UR5e model: the hand is at (0.38, 0.24, 0.30) m and points straight down in all of them. In postures 1, 2, 7 and 8 at least one link lies below the table top or cuts into it.

Ask: "Which one would you choose?" Then: "And which one if the arm is in posture 4 now?"

WHY FORMULAS EXIST: joints 2, 3 and 4 of this arm have parallel axes. This splits the problem into smaller ones that can be solved one after the other. Many industrial arms are built so that such formulas exist. Other six-joint arms can have fewer answers, and for one of any shape there can be up to 16 separate ones. A2.G5 has the literature.

SEPARATE is an important word. In some singular poses the answers run together, and there are infinitely many. An example: with the wrist singularity, joint 5 at zero, joint 6 can turn, joints 2, 3 and 4 follow, and the hand stands still. The numbers are in the notes of A2.G5.

CABLE: after several full turns in the same direction the gripper cable is wrapped around the arm. Experienced programmers unwind it at the end of each cycle.`,
  );
  D.img(s, A + 'A2_part1_slide35_topic3_ur8.png', 0.6, 1.45, 7.1, (7.1 * 860) / 1500, 'Eight postures of a UR5e arm, all with the hand in the same place and pointing down');
  cap(s, 'The hand is in the same place and points down in every picture. Computed with the UR5e model.', 0.6, 5.65, 7.1);

  s = D.slide(
    'Text left',
    'No formula? Walk towards the target',
    [
      'For many arms there is no ready formula. Then a program does what you do in the dark: **take a step, feel how far it still is, take the next step**.',
      'It computes how each joint would move the hand, and turns the joints so that the hand gets closer.',
      'We ask for at most 15 cm per step, because the calculation is only right nearby.',
      'After **six steps** the hand is less than 1 mm from the target.',
      '**A real arm** gets such angles only after a check: joint limits, the change of every joint, a free way.',
    ],
    `STEP BY STEP (4 min)
Distances in mm: 705, 543, 406, 264, 116, 15, 0.4. In the first steps the 15 cm limit rules. The limit is on the motion that we ask for. The arm moves on curves, so the hand really moves 183, 140, 146 and 155 mm in the first four steps. Near the target the steps become very exact: from 15 mm to 0.4 mm in one step.

Without the limit, the same start and the same target need 13 steps instead of six. First the distance jumps between 375 and 1,193 mm, and the elbow makes four full turns too many. The steps are computed from a straight-line approximation, which is only good nearby. A2.G5 shows both curves.

START FROM THE PRESENT POSTURE of the robot. Then the answer is often the nearest one, and when the target moves a little at a time, one or two steps are enough. But nothing GUARANTEES it. Near a singularity a small step of the hand can turn a joint by 310 degrees, although the target is only 10 mm away; the numbers are in the notes of A2.G5. So the program checks every answer before a real arm gets it: does forward kinematics give the target? Is every joint inside its limits? Is the change of every joint small enough? Is the way free? If one answer is no, the arm stays where it is and the program gives a message.

Students who have trained a neural network will recognise it: start somewhere, look at the error, improve, repeat.

"How each joint would move the hand" is the Jacobian, the topic of A2.8.`,
  );
  await fig(s, G + 'A2_part1_topic3_steps.gif', 'Animation: the arm walks towards the target in six steps while the distance falls from 705 mm to below 1 mm', {
    cap: 'Distance to the target: 705, 543, 406, 264, 116, 15 and 0.4 mm.',
    key: '**Weak spots:** it can get stuck. And it finds only one answer, often the nearest one, but without a guarantee.',
  });
  D.deeper(s, 'A2.G5', 'Formulas and solvers');

  s = D.slide(
    'Text left',
    'Seven joints: the hand stays, the elbow moves',
    [
      'A hand in space can move in **six** independent ways: three for the place, three for the orientation. This arm has **seven** joints. One is left over.',
      'So a pose well inside the reach has infinitely many answers. The arm slides from one to the next **while the hand stands still**, until a joint reaches its stop.',
      'This is useful: the elbow can go around an obstacle or make room for a person.',
      '**Your arm can do it, too.** Put your palm flat on the desk and move your elbow.',
    ],
    `SEVEN JOINTS (4 min)
Everybody does the experiment with the palm on the desk. Count together: shoulder 3, elbow 1, forearm rotation 1, wrist 2, together 7.

An independent way of moving is called a degree of freedom. Six are needed to place a hand freely in space. A robot with more joints than its task needs is called redundant.

The arm is a Franka Panda. A seventh joint does not extend the reach, and stops of the joints or the table can end the sliding early.

In the calculation the first joint swings through 131 degrees while the hand moves by less than a hundredth of a millimetre. Ranges of joints 1 to 7: 131, 34, 147, 5, 121, 23, 74 degrees. The fourth joint, the elbow, hardly turns: its angle is fixed by the distance between shoulder and wrist.

Humanoids have many spare joints: hold the cup still, keep your balance and look at the door, all at once. A2.G6 has the formula.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 5.1, { fill: X.W });
  await D.fit(s, G + 'A2_part1_slide37_topic3_null.gif', 5.8, 1.35, 6.83, 5.1, 'Animation: a seven-joint Panda arm swings its elbow while the hand stands still');
  cap(s, 'Joint 1 turns through 131°. The hand moves less than 0.01 mm.', 5.7, 6.45, 7.03, 0.3);
  D.deeper(s, 'A2.G6', 'Null space: the free elbow');

  s = D.slide(
    'Text left',
    'Near some postures, a slow hand needs fast joints',
    [
      'The hand travels at a steady, gentle speed, close past the shoulder.',
      'Far away, the joints turn slowly. Near the shoulder they hurry: the shoulder joint needs [[t|205° per second]]. A UR5e joint can do **180°** (December 2026).',
      'Moving **straight towards** the shoulder is worse: 864° per second one millimetre before the red disc. At its edge the arm is folded back completely, and no joint speed is enough.',
    ],
    `SINGULARITY (4 min)
Watch the violet curve. The hand never changes its speed of 0.25 m/s. Largest values: shoulder 205 degrees per second, elbow 63.

PASSING OR HITTING: a line that only touches the red disc needs at most 267 degrees per second. That is much, but it is a finite number. A hand that moves straight in needs 145 degrees per second at 20 mm before the disc, 363 at 5 mm, 864 at 1 mm, 2,769 at 0.1 mm, and so on without end.

TRY IT: stretch your arm completely forward and try to move the hand further forward. Impossible, whatever you do with the joints. Now pull it back slowly from the fully stretched position. The hand moves slowly, but the elbow starts fast.

IN PRACTICE the robot slows down, or it stops with an error message, in the middle of a line that looks harmless on the drawing.

The red disc is the hole in the ring-shaped workspace of A2.2.`,
  );
  await fig(s, G + 'A2_part1_topic3_near_shoulder.gif', 'Animation: the hand moves on a straight line close to the shoulder and the speed of the shoulder joint shoots up', {
    cap: 'Left: the path. Right: the speeds of the joints.',
    key: 'A posture in which the hand has lost one way of moving is called a **singularity**.',
    src: `Speed limit of the joints: ${cites('ur5e_data')}.`,
  });

  s = D.slide(
    'Text top',
    'Three postures in which a six-joint arm gets stuck',
    ['Six-joint arms of this type have three kinds of singular postures. In each of them the hand has lost one way of moving.'],
    `THE THREE SINGULARITIES OF A UR ARM (4 min)
ELBOW: the arm is straight. The hand cannot move further out. This is close to the edge of the workspace, and easy to foresee.
WRIST: joint 5 is at zero, and the axes of joints 4 and 6 are parallel, 10 cm apart. This is the unpleasant one: it can happen in the middle of the workspace, and nothing looks unusual.
SHOULDER: the point where the axes of joints 5 and 6 cross is as close to the axis of joint 1 as this arm allows, 13.3 cm in the table of the maker (13.4 cm in the model that made the pictures). Because the arm is built with a sideways offset, it can never stand exactly above the base. All such points form a cylinder around the first axis.

WHAT EXACTLY IS LOST? One mixture of moving and turning. In the wrist and shoulder cases the hand cannot go sideways while it keeps its orientation. It can go sideways if it may turn at the same time. The six joints are still there, but their effects are no longer independent: in the wrist case a certain motion of joints 3, 4 and 6 together leaves the hand completely still.

The names in the UR manual are different: outer workspace limit (elbow), inner workspace limit (shoulder) and wrist alignment (wrist).

How do we know? For each posture the computer looks for the mixture of motions that is hardest for the joints. The speed that is left there at one radian per second is 0.23 in the ordinary posture and zero in the three others. A2.G10 explains it.

LINK TO A2.7: gimbal lock is a relative. There two axes of turning lie on one line. Here axes 4 and 6 are only parallel.`,
  );
  for (const [i, r] of [
    ['good', 'Ordinary posture', 'Every small move and turn is possible.', X.OK],
    ['elbow', 'Elbow', 'The arm is straight. Without turning, the hand cannot go further out.', X.A],
    ['wrist', 'Wrist', 'The axes of joints 4 and 6 are parallel. Without turning, the hand cannot go sideways.', X.A],
    ['shoulder', 'Shoulder', 'The wrist is as close to the axis of joint 1 as it can get. Without turning, the hand cannot go sideways.', X.A],
  ].entries()) {
    const x = 0.6 + i * 3.075,
      w = 2.905;
    D.card(s, x, 2.3, w, 4.25);
    await D.fit(s, A + `A2_part1_slide45_topic8_sing_${r[0]}.png`, x + 0.12, 2.42, w - 0.24, 2.4, `UR5e arm: ${r[1]}. ${r[2]}`);
    D.txt(s, r[1], { x: x + 0.2, y: 4.92, w: w - 0.4, h: 0.38, fontSize: 18, bold: true, color: r[3] });
    D.txt(s, r[2], { x: x + 0.2, y: 5.32, w: w - 0.35, h: 1.1, fontSize: 15.5 });
  }
  src(s, `Names and videos of the three cases: ${cites('ur_singularity')}. Postures computed with the UR5e model.`, 0.6, 6.66);

  s = D.slide(
    'Title only',
    'What to do about a singularity',
    null,
    `WHAT PEOPLE DO ABOUT IT (3 min)
In order of cost.

1. PLACE THE WORK WELL. The cheapest answer, made with a screwdriver, before any program is written. A gripper mounted at an angle, for example 45 degrees, moves the wrist singularity away from vertical grasps. BEFORE ANYBODY WORKS AT THE HAND OF AN ARM: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).
2. MOVE THE JOINTS. If the path between two points does not matter, let each joint go from its first angle to its last. No inverse kinematics on the way, so no singularity problem. The hand then travels on a curve, and elbow and gripper move through places that nobody thinks of. The program must check this whole curve for people, table and walls before the start.
3. SLOW DOWN OR LEAVE THE LINE A LITTLE. The program follows the line as well as it can without turning the joints too fast. This is called damping, and A2.G10 explains it.
4. ONE MORE JOINT. A seventh joint can lead the arm around many singular postures. It costs money and makes the choice of the answer harder.

Ask: "Which one would you use for welding a long straight seam?" (1. The line is given, so 2 is out, and leaving the line spoils the seam.)`,
  );
  H.rows(
    s,
    [
      ['1  Place the work well', 'Stay away from the edge and from the shoulder. Mount the gripper at an angle, so that the wrist joints do not line up. (First: arm down on a support, power disconnected, checked.)', X.S],
      ['2  Move the joints, not the hand', 'If the path does not matter, let every joint go directly from its first angle to its last. The hand then travels on a curve. Check that it is free.', X.T],
      ['3  Allow a small deviation', 'The hand leaves the line a little or slows down, and the joints stay calm: **damping**.', X.A],
      ['4  Use an arm with seven joints', 'The spare joint can often lead the arm around the bad posture. Such an arm costs more.', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    1.15,
    0.15,
    3.9,
    { f1: 18, f2: 16.5 },
  );
  D.deeper(s, 'A2.G10', 'Damping, singular values');

  // ════════════════ A2.7
  D.section('A2.7 Euler angles and quaternions', 'A2.7');

  s = opener(
    'A2.7',
    'Which way does it point?',
    ['A place needs three numbers, and everybody agrees how to use them. An orientation is harder. There are several ways to write it down, and each has a weak spot.'],
    'About 30 minutes',
    `Transition slide (1 min).
Hold up a pen and point it at the door. Ask: "Is the orientation known now?" Not completely. The pen can still be turned about its own line. A pointing direction leaves this one turn open.

In A2.1 we wrote the orientation as a table with nine numbers, the rotation matrix. That is good for calculating. For talking, for storing and for smooth movements people use other forms.

If time is short: the order of turns, roll-pitch-yaw, gimbal lock and the last table. That takes about 15 minutes.`,
  );
  await D.fit(s, G + 'A2_part1_slide19_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a toy aircraft with its own axes turns through different orientations');

  s = D.slide(
    'Text left',
    'The order of turns matters',
    [
      'Two toy aircraft make the same two quarter turns, about the red x axis and the blue z axis. Only the **order** is different.',
      'One ends with its nose to the **left**, the other with its nose **up**.',
      'With walks this never happens: two steps right and one up is the same as one up and two right.',
      '**Try it with a book.** Tip it towards you, then turn it to the left. Start again and do it the other way round.',
    ],
    `ORDER (3 min)
Everybody takes a book or a phone. This is worth the noise.

Both turns are about axes that stand still in the room: red x to the front, blue z up. First x, then z: the nose ends on the left. First z, then x: the nose ends up.

In matrices: R_z times R_x is different from R_x times R_z. Unlike numbers, matrices cannot change places. One rotation separates the two final positions, and its angle is 120 degrees.

Ask: "Is there a case where the order does not matter?" Two turns about the same axis. That is why a robot on a flat floor has an easy life: it only turns about the vertical axis.`,
  );
  await fig(s, G + 'A2_part1_topic7_order.gif', 'Animation: two toy aircraft make the same two quarter turns in different order and end differently', {
    cap: 'The three arrows stand still in the room.',
    key: 'Turns in space cannot change places. **An orientation in angles needs an order.**',
  });

  s = D.slide(
    'Text top',
    'Roll, pitch and yaw are easy to read',
    [
      'Every orientation can be reached with three turns about the axes. Sailors and pilots named them **roll**, **pitch** and **yaw**. This is how people talk about orientation. For a robot on wheels, the yaw alone is enough.',
    ],
    `ROLL, PITCH, YAW (3 min)
Stand up and do it: yaw is "no", pitch is "yes", roll is tilting the head to the shoulder. Everybody remembers this.

THE SIGN: with x forward, y left, z up, a positive pitch brings the nose down. Check it with the right hand: the thumb along the axis y (left), the fingers show the direction of the turn. In aviation y points to the right, and a positive pitch brings the nose up. Same word, opposite sign.

For a robot on wheels, roll and pitch are nearly zero, so its pose is x, y and yaw. ROS still stores four numbers for the orientation, a quaternion. Every beginner who looks for the heading is surprised. It comes in a few slides.

"Euler angles" is the common name for all descriptions with three angles.`,
  );
  await D.fit(s, G + 'A2_part1_slide20_topic7_rpy.gif', 0.6, 2.35, 9.4, 3.6, 'Animation: three toy aircraft show roll, pitch and yaw');
  D.card(s, 10.2, 2.4, 2.53, 3.5);
  D.txt(s, ['**With your head**', { t: 'Roll: ear to the shoulder', o: { color: RX, bold: true } }, { t: 'Pitch: nod “yes”', o: { color: GY, bold: true } }, { t: 'Yaw: shake “no”', o: { color: BZ, bold: true } }], { x: 10.4, y: 2.5, w: 2.2, h: 3.3, fontSize: 18, paraSpaceAfter: 10, valign: 'middle' });
  D.txt(s, '**Mind the sign.** With y to the left (ROS), a positive pitch lowers the nose. With y to the right (aircraft), it raises the nose.', { x: 0.6, y: 6.15, w: 12.13, h: 0.6, fontSize: 16.5 });

  s = D.slide(
    'Text left',
    'Same three numbers, 75 degrees apart',
    [
      'A colleague sends you an orientation: **(40°, 50°, 70°)**. The pictures show two correct ways to read it.',
      'Which axis comes first? Do the axes stand still, or do they turn with the aircraft? The three numbers do not say it.',
      'The two results are **75°** apart.',
      'Small angles hide the mistake: at 5° each, the readings differ by less than 1°. The first tests go well, and the arm crashes later.',
      '**Rule:** never send three angles without the name of the convention.',
    ],
    `CONVENTION (3 min)
Both readings were computed with SciPy:
left: Rotation.from_euler('ZYX', [70, 50, 40], degrees=True)
right: Rotation.from_euler('XYZ', [40, 50, 70], degrees=True)
The angle between them is 75.4 degrees. For 5, 10, 20 and 40 degrees each it is 0.75, 3.0, 11.9 and 44.9 degrees.

In SciPy, CAPITAL letters mean axes that turn along, small letters mean axes that stand still. One letter in the wrong size, a different robot.

A good sentence for a report: "roll, pitch, yaw about fixed x, y, z axes, in degrees". The left picture is this reading, the one of ROS.

There are 24 conventions with this name. A2.G7 explains where the number comes from.`,
  );
  D.card(s, 5.7, 1.35, 3.42, 4.6);
  D.card(s, 9.31, 1.35, 3.42, 4.6);
  await D.fit(s, A + 'A2_part1_slide21_topic7_conv_zyx.png', 5.8, 1.45, 3.22, 3.2, 'Toy aircraft with the angles read as roll, pitch and yaw about fixed axes');
  await D.fit(s, A + 'A2_part1_slide21_topic7_conv_xyz.png', 9.41, 1.45, 3.22, 3.2, 'Toy aircraft with the same angles read as turns about its own axes x, y, z');
  D.txt(s, ['**Roll, pitch, yaw**', 'axes stand still, as in ROS'], { x: 5.85, y: 4.75, w: 3.12, h: 1.1, fontSize: 15, align: 'center', paraSpaceAfter: 2 });
  D.txt(s, ['**x, then y, then z**', 'axes turn with the aircraft'], { x: 9.46, y: 4.75, w: 3.12, h: 1.1, fontSize: 15, align: 'center', paraSpaceAfter: 2 });
  cap(s, 'Both pictures: 40°, 50°, 70°.', 5.7, 6.1, 7.03, 0.3);
  src(s, `Fixed axes in ROS: ${cites('rep103')}.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'A2.G7', 'Euler angles in detail');

  s = D.slide(
    'Text left',
    'Watch the rings: two of them line up',
    [
      'Think of three rings, one inside the other. Each ring turns the aircraft about one axis: **blue** for yaw, **green** for pitch, **red** for roll.',
      'At the start the nose is level. Turn any ring, and the aircraft does something different.',
      'Then the nose goes straight up. With our sign rule this is a pitch of −90°. The red ring tilts with it. Its axis now lies **on the same line** as the axis of the blue ring.',
      'From here on, turning red and turning blue do **the same thing**.',
    ],
    `GIMBAL LOCK, FIRST LOOK (3 min)
Let the animation run twice. First ask: "What does the red ring do before, and what does it do after?" Then: "How many different motions are left?" (Two.)

If you have a phone holder or a globe with rings, bring it.

Such a set of rings is called a gimbal. It was used in navigation instruments for a long time, and it is still used to keep cameras level. The next slide has the name of the problem and the places where you meet it.`,
  );
  await D.fit(s, G + 'A2_part1_slide22_topic7_gimbal.gif', 5.7, 1.35, 7.03, 4.95, 'Animation: three rings around a toy aircraft; when the nose points up, the axes of two rings are on one line');
  cap(s, 'Blue: yaw. Green: pitch. Red: roll.', 5.7, 6.4, 7.03, 0.3);

  s = D.slide(
    'Text left',
    'Gimbal lock: three angles, but only two motions',
    [
      'This is **gimbal lock**. Three angles are still there, but two of them do the same job.',
      'For a small turn about the missing axis, two of the angles must jump.',
      '**You meet it** with roll, pitch and yaw when the nose, the x axis of the moving thing, points straight up or down: a pitch of −90° or +90°.',
      '**Every** set of three angles has such a place. Matrices and quaternions do not.',
    ],
    `GIMBAL LOCK (3 min)
SIGN OF THE PROBLEM in practice: the yaw value jumps wildly although the object hardly moves.

It is a property of the three numbers, and it has nothing to do with worn mechanics. A2.G7 shows with a formula how fast the angles must change near ±90 degrees.

HISTORY: the spacecraft of the Apollo programme carried a measuring platform inside three rings. A warning light came on at 70 degrees. In the lunar module the platform was held fixed at 85 degrees and had to be aligned again. An MIT report from 1963 describes the platform with a fourth ring, which would have removed the problem. On Apollo 11, Michael Collins asked Mission Control: "How about sending me a fourth gimbal for Christmas?" The story with the documents is on the NASA page in the sources.

DOES A CAMERA THAT LOOKS DOWN ALWAYS HAVE THIS PROBLEM? No. It depends on the frame and on the order of the turns. The camera above the table in A2.1 looks along its z axis. Its roll, pitch and yaw are 180°, 0° and −90°: the pitch is zero, and there is no gimbal lock. If the frame of the same camera had its x axis along the view, the pitch would be 90°, and there would be one.

The picture shows −90°, nose up. At +90°, nose down, the two axes also lie on one line, but they point in opposite directions.`,
  );
  await D.fit(s, G + 'A2_part1_topic7_gimbal_locked.gif', 5.7, 1.35, 7.03, 4.95, 'Animation: the nose points up, a pitch of minus 90 degrees; the red and the blue ring turn the aircraft about the same line');
  cap(s, 'The nose points up. Red and blue turn the aircraft about the same line.', 5.7, 6.4, 7.03, 0.3);
  src(s, `Gimbal lock in the Apollo spacecraft: ${cites('jones2000')}.`, 5.7, 6.72, 7.03);

  s = D.slide(
    'Text left',
    'One axis and one angle are enough',
    [
      'Leonhard Euler showed in the 18th century: whatever orientation you want, **one single turn** gets you there. You only need the right axis.',
      'The violet arrow **n** is the axis of the turn, and **θ** is the angle. This form is called **axis and angle**.',
      'It has no gimbal lock. The display of a UR arm uses a version of it: n and θ as one arrow with three numbers, a **rotation vector**.',
    ],
    `AXIS AND ANGLE (3 min)
Let students try with a book: put it on the desk in one orientation, choose another one, and look for the single axis. It exists every time. It is often a slanted one, and hard to guess.

Euler's paper on the motion of rigid bodies was presented in 1775 and printed in 1776.

ROTATION VECTOR: the direction of the arrow is the axis, the length of the arrow is the angle in radians. (0, 0, 1.57) is a quarter turn about z. If you copy such numbers from a UR display into a program that expects roll, pitch and yaw, you get the wrong orientation. For small angles the two are nearly equal, so the mistake hides here, too.

WEBOTS files store the axis and the angle as four numbers. They look like a quaternion and are none.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.9);
  await D.fit(s, A + 'A2_part1_slide23_topic7_axis.png', 5.85, 1.45, 6.73, 4.7, 'Toy aircraft in two orientations; a violet arrow n is the axis and an arc shows the angle theta');
  src(s, `One turn is enough: ${cites('euler1776')}. Rotation vector: ${cites('ur_orientation')}.`, 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'A quaternion packs axis and angle into four numbers',
    [
      'The first number, w, is the cosine of **half** the angle. The other three are the axis, times the sine of half the angle. Together: a **unit quaternion**.',
      '**Example:** a quarter turn about z. Half of 90° is 45°, so the numbers are 0.71, 0, 0, 0.71.',
      'Computers like quaternions: small, without gimbal lock, easy to chain. For people, w is a hint: 1 is not turned, 0.71 a quarter turn, 0 a half turn.',
      '**Mind the order.** Some programs write w first, others last. The four numbers do not tell you which.',
    ],
    `QUATERNIONS (5 min)
Students need four things:
1. What it stores: axis and half the angle.
2. Its length is one. After many calculations, divide by its length.
3. All four numbers with the opposite sign are the same orientation.
4. The order of the numbers depends on the program.

THE PICTURES show the same four numbers, read in both ways. The numbers themselves do not show the mistake, because both are perfectly good quaternions. A test finds it: give each program once a turn that you know, 90° about z, and look at what it does (A2.G1).
w first: MuJoCo, and the constructor in Eigen, a C++ library. w last: ROS, Unity, SciPy unless you ask for the other order (December 2026).

READING HELP: w tells how far it is turned, the other three numbers show the axis. (1, 0, 0, 0) is not turned at all. (0, 1, 0, 0) is a half turn about x. If the largest number of a hardly turned thing stands at the end, the program writes w last.

QUICK QUESTION: what is (0.5, 0.5, 0.5, 0.5)? The cosine of half the angle is 0.5, so half the angle is 60° and the angle is 120°, about the diagonal axis (1, 1, 1).

William Rowan Hamilton found them in 1843. The interactive lessons by Grant Sanderson and Ben Eater are the best place to see why half the angle appears.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, 'A2_part1_eq_quat', 5.7, 1.35, { fs: 20, w: 7.03, h: 1.0 });
  D.card(s, 5.7, 2.5, 3.42, 3.8);
  D.card(s, 9.31, 2.5, 3.42, 3.8);
  D.txt(s, 'One list of numbers: 0.71, 0, 0, 0.71', { x: 5.7, y: 6.38, w: 7.03, h: 0.3, fontSize: 15, bold: true, align: 'center' });
  await D.fit(s, A + 'A2_part1_topic7_order_wxyz.png', 5.85, 2.6, 3.12, 2.65, 'Toy aircraft after a quarter turn about the vertical axis: the four numbers read with w first');
  await D.fit(s, A + 'A2_part1_topic7_order_xyzw.png', 9.46, 2.6, 3.12, 2.65, 'Toy aircraft after a quarter turn about the forward axis: the same four numbers read with w last');
  D.txt(s, ['**Read with w first**', '90° about z'], { x: 5.85, y: 5.35, w: 3.12, h: 0.85, fontSize: 16, align: 'center', paraSpaceAfter: 2 });
  D.txt(s, ['**Read with w last**', '90° about x'], { x: 9.46, y: 5.35, w: 3.12, h: 0.85, fontSize: 16, align: 'center', paraSpaceAfter: 2 });
  D.deeper(s, 'A2.G8', 'Quaternions in detail');

  s = D.slide(
    'Text left',
    'Halfway between two orientations',
    [
      'A camera should turn smoothly from one view to another. What lies in the middle? Our example starts level and ends at roll 150°, pitch 80°, yaw 100°.',
      '**Average the three angles?** The way is a detour. Added up, the aircraft turns by **142°**, sometimes faster, sometimes slower.',
      '**Turn about one axis.** Find the single axis between start and end and turn about it at a steady speed: only **106°**, the shortest way.',
    ],
    `SLERP (3 min)
Start: level. End: roll 150, pitch 80, yaw 100 degrees, about fixed axes. The totals are the sums of all small turns of the whole aircraft along the two ways: 142.1 and 105.8 degrees. The coloured line in the picture shows only the tip of the nose. Its path is shorter, 108.5 and 95.2 degrees, because a roll about the nose does not move the nose.

This matters wherever an orientation changes over time: camera moves, robot hands, characters in games, averaging several measurements of the same thing.

FOR STUDENTS WHO TRAIN NETWORKS: 359° and 1° are two degrees apart, but their difference as numbers is 358. The same trap as here. A2.G8 has the solution.

A sign must be checked before slerp, because a quaternion and its opposite mean the same orientation. Good libraries do it. A2.G8 has the details.`,
  );
  await fig(s, G + 'A2_part1_topic7_halfway.gif', 'Animation: two aircraft go from the same start to the same end; averaging three angles makes a detour, slerp turns about one axis and takes the shortest way', {
    cap: 'Same start, same end, same duration. Coloured line: the path of the nose.',
    key: 'The second method is called **slerp** (spherical linear interpolation). With quaternions it is one line in most libraries.',
    src: `Slerp: ${cites('shoemake1985')}.`,
  });

  s = D.slide(
    'Text top',
    'Which one should I use?',
    ['All of them describe the same thing, and every library converts between them. Choose by the job, and always write down the convention.'],
    `COMPARISON (3 min)
THE SHORT ANSWER: store and send quaternions, calculate with matrices, show angles to people.

Go through the last column. New are:
MATRIX: after very many multiplications the arrows are no longer exactly at right angles. A2.G2 measures how fast this happens and shows the repair.
JUMP: 179° and −179° are only two degrees apart, but the numbers are far from each other. Never take a plain difference or average of two yaw values.
HALF TURN: 180° about an axis is the same as 180° about the opposite axis.
SIGN: all four numbers of a quaternion with the opposite sign are the same orientation. Two equal orientations can look different in a list.

Three programs may use three conventions in one project. A good habit: convert at the border, as soon as a number enters your program, and use one convention inside.

For the output of a neural network there is a fifth choice, two columns of the matrix. A2.G8 explains why.`,
  );
  D.table(
    s,
    [
      ['Form', 'Numbers', 'Good for', 'Weak spot'],
      ['**Rotation matrix**', '9', 'Calculating: turning points, chains of frames', 'Many numbers. Rounding errors add up'],
      ['**Roll, pitch, yaw**', '3', 'Talking to people. Settings and displays', 'Many conventions. Gimbal lock. Jump from 180° to −180°'],
      ['**Axis and angle**', '3 or 4', 'Small turns. Displays of some robots', 'No axis at 0°, two possible ones at 180°'],
      ['**Quaternion**', '4', 'Storing, sending, smooth turning', 'Two orders in use. q and −q mean the same'],
    ],
    { x: 0.6, y: 2.2, w: 12.13, colW: [2.5, 1.3, 4.35, 3.98], fs: 17, rowH: [0.48, 0.74, 0.74, 0.74, 0.74] },
  );
  D.card(s, 0.6, 5.8, 12.13, 0.85);
  D.txt(s, '**In short:** store quaternions, calculate with matrices, show angles to people.', { x: 0.85, y: 5.8, w: 11.6, h: 0.85, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'A2.G8', 'Quaternions in detail');

  // ════════════════ A2.8
  D.section('A2.8 The Jacobian', 'A2.8');

  s = opener(
    'A2.8',
    'How fast and how strong, in which direction?',
    ['One small matrix links the speed of the joints to the speed of the hand, and the force of the hand to the effort of the motors. It also shows in which postures an arm is clumsy.'],
    'About 30 minutes',
    `Transition slide (1 min).
The yellow body on the hand is computed. It shows how fast the hand can move in each direction in this posture. Its size and shape change with the posture. In this animation it never becomes flat, because the arm is never straight and the wrist joints help. In A2.8 our arm with two joints shows how it becomes flat.

If you are short of time: the two arrows, the ellipse and the bag, 15 minutes.`,
  );
  await D.fit(s, G + 'A2_part1_slide40_topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a UR5e arm with a yellow body on the hand that shows how fast it can move in each direction');

  s = D.slide(
    'Text left',
    'Each joint pushes the hand in its own direction',
    [
      'Turn **only the shoulder**, slowly. The hand moves along the [[t|violet arrow]]. Turn **only the elbow**, and it moves along the [[a|orange arrow]].',
      'If both turn, the motions add up. Every motion of the hand is a mixture of these two arrows.',
      'The violet arrow is longer: the shoulder is further away from the hand.',
    ],
    `EACH JOINT AS AN ARROW (4 min)
How to see the direction without a formula: draw the line from the joint to the hand. The hand moves at a right angle to it. Its speed is the length of this line times the turning speed. It is the rule "length times angle" from A2.2, now per second.

For the elbow the line is always the forearm, 0.30 m. So the orange arrow always has the same length. The violet one changes with the distance between shoulder and hand.

The animation stops for a moment at the straight arm. Ask there: "Which mixture of the two arrows moves the hand outwards?" There is none.

The yellow area between the arrows shows how freely the hand can move. When both arrows lie on one line, the area is zero, and no mixture can move the hand along the arm any more. That is the singularity from A2.3, seen from the inside.`,
  );
  await fig(s, G + 'A2_part1_slide41_topic8_jac.gif', 'Animation: two arrows at the hand of a two-link arm, one for each joint; when the arm is exactly straight they lie on one line and the area between them is zero', {
    cap: 'Yellow area: the larger it is, the more freely the hand can move.',
    key: '**When the arm is fully straight, both arrows lie on one line.** Then no mixture moves the hand further out. Shortly before, it works, but only with very fast joints.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'The Jacobian: two arrows side by side',
    [
      'Take our posture, 30° and 45°. Let one joint at a time turn at 1 radian per second.',
      '[[t|Only the shoulder:]] the hand moves 0.49 m/s to the left and 0.42 m/s up.',
      '[[a|Only the elbow:]] 0.29 m/s to the left and 0.08 m/s up.',
      'Write the two arrows as columns, left as a minus. This matrix is the **Jacobian**, J. It turns joint speeds into the speed of the hand.',
      'It is only valid for this posture. When the arm moves, the program computes a new one.',
    ],
    `THE JACOBIAN (4 min)
Read the columns, exactly as with the rotation matrix. Column 1: what does the shoulder do to the hand? Column 2: what does the elbow do?

EXAMPLE on the board: shoulder at 1, elbow at 1 radian per second. Add the columns: 0.78 m/s to the left, 0.50 m/s up.

Where do the numbers come from? The hand is at (0.424, 0.490). A quarter turn of this arrow is (−0.490, 0.424). That is the first column. The second column is the same with the forearm, (0.078, 0.290), which gives (−0.290, 0.078).

NAME: after the mathematician Carl Gustav Jacob Jacobi. In calculus it is the matrix of all partial derivatives. For a real arm it has six rows (three for the speed, three for the turning of the hand) and one column per joint. A2.G9 shows how a program computes it.`,
  );
  await fig(s, A + 'A2_part1_topic8_two_arrows.png', 'Two-link arm with two arrows at the hand: the shoulder moves it 0.49 left and 0.42 up, the elbow 0.29 left and 0.08 up');
  formula(s, 'A2_part1_eq_jspeed', ['Left: speed of the hand', 'Middle: the **Jacobian**', 'Right: speeds of the joints'], 5.7, 5.85, 7.03, 1.0, { fs: 16, split: 4.2, size: 14.5 });
  D.deeper(s, 'A2.G9', 'Any arm, twists, wrenches');

  s = D.slide(
    'Text left',
    'Used backwards, it steers the hand',
    [
      'The more useful question: the hand should move **straight down at 10 cm/s**. How fast must each joint turn?',
      'Look for a mixture of the two arrows that points straight down. The violet arrow, backwards, moves down but also to the right. Some of the orange arrow brings it back to the left.',
      'The answer: shoulder [[t|−20° per second]], elbow [[a|+33° per second]].',
      'Repeat this many times per second, with a fresh Jacobian each time, and the hand follows a joystick.',
    ],
    `BACKWARDS (4 min)
In numbers: −0.342 rad/s times the violet arrow (−0.490, 0.424) is (0.167, −0.145). +0.577 rad/s times the orange arrow (−0.290, 0.078) is (−0.167, 0.045). Added: (0, −0.10). Straight down with 10 cm/s.
−0.342 rad/s = −19.6°/s, +0.577 rad/s = +33.1°/s.

In mathematics this is the inverse of the matrix J. The inverse exists as long as the two arrows do not lie on one line. In a singularity it does not exist, and close to it the joint speeds become very large, as we saw in A2.3.

The steps in "Walk towards the target" use the same calculation: the wanted hand motion is the arrow to the target.

Steering a robot from a distance is called teleoperation. Module D2 uses it to collect examples for robot learning.`,
  );
  await D.fit(s, A + 'A2_part1_topic8_mix.png', 5.7, 1.35, 7.03, 4.42, 'The violet arrow backwards plus a part of the orange arrow gives a motion straight down');
  cap(s, 'Right: the two motions, one after the other, end straight below the start.', 5.7, 5.9, 7.03, 0.3);

  s = D.slide(
    'Text left',
    'Easy directions and hard directions',
    [
      'Give both joints together a fixed budget of speed and let them use it in all combinations. The possible speeds of the hand fill an **ellipse**.',
      'Its long axis is the direction in which the hand moves easily. Its short axis is the hard direction.',
      'Round means: equally fast in every direction. Thin means: fast along one line, slow across it. In a singularity the ellipse is flat.',
    ],
    `EASY AND HARD DIRECTIONS (4 min)
BODY EXERCISE: write your name in the air with your arm half bent. Now with your arm stretched out completely. The second one is ugly, for exactly this reason. People who write on a board step closer until the elbow is bent. They look for a rounder ellipse with their feet.

The size of the ellipse is called manipulability. For our arm it is largest when the elbow stands at 90 degrees. The roundest ellipse comes later, near 135 degrees, but there it is smaller. So "best posture" depends on what you want: large or round.

THE BUDGET, exactly: the squares of the two joint speeds may add up to 1. So one joint alone may turn at 1 radian per second, or both at 0.71. If each joint had its own limit of 1 instead, the possible speeds would fill a parallelogram that is a little larger. The ellipse is easier to calculate and tells the same story.

MOBILE MANIPULATORS do the same: the base drives to a place where the arm has a good ellipse.`,
  );
  await fig(s, G + 'A2_part1_slide44_topic8_ellipse.gif', 'Animation: the ellipse of possible hand speeds of a two-link arm changes with the posture', {
    cap: 'Manipulability: the size of the ellipse in one number.',
    key: '**Use it like a comfort rating.** A robot that can choose where to stand should choose a large and round ellipse.',
    fs: 17,
    src: `Manipulability: ${cites('yoshikawa1985')}.`,
  });
  D.deeper(s, 'A2.G10', 'Damping, singular values');

  s = D.slide(
    'Text left',
    'The same bag feels heavier on a stretched arm',
    [
      'Hold a bag of 2 kg close to your body, then with a stretched arm. That is harder.',
      'The turning effect of a force about a joint is called **torque**: force times the distance from the joint, measured across the force. Its unit is the newton metre, Nm.',
      'The bag pulls down with 19.6 N. It hangs 0.16 m beside the shoulder: **3.1 Nm**. Stretched to 0.69 m: **13.5 Nm**, more than four times as much.',
    ],
    `THE BAG (3 min)
Everybody holds a book or a bag, first at the chest, then with a stretched arm. Ten seconds are enough.

Weight: 2 kg × 9.81 m/s² = 19.6 N. Torque at the shoulder = 19.6 N × horizontal distance. Far: 19.6 × 0.69 = 13.5 Nm. Near: 19.6 × 0.16 = 3.1 Nm.

THE ELBOW, WITH ITS SIGN. Plus means that the motor pushes anticlockwise, as always in this lecture. Far: the bag hangs 0.294 m to the right of the elbow, and the motor pushes with +5.8 Nm. Near: the bag hangs 0.139 m to the LEFT of the elbow, on the side of the shoulder. Now the motor must push the other way, −2.7 Nm. In between, with the bag 0.265 m beside the shoulder, it hangs exactly below the elbow, and the elbow needs no torque. Let the class find this moment in the animation: the teal bar changes its side.

The weight of the arm itself is left out here. In a real arm it often needs more torque than the load. We add it in part 2.

Ask: "An arm holds 5 kg, 0.85 m beside its shoulder. How much torque does the shoulder need for the load?" 5 × 9.81 × 0.85 = 41.7 Nm.`,
  );
  await fig(s, G + 'A2_part1_slide47_topic8_torque.gif', 'Animation: a two-link arm holds a 2 kg bag near and far from the shoulder, with the torque in both joints; the torque of the elbow changes its sign', {
    cap: 'Plus: the motor pushes anticlockwise. The weight of the arm is left out.',
    key: 'How much a robot arm can lift depends on how far it reaches. Data sheets often show this as a curve.',
  });

  s = D.slide(
    'Text left',
    'A robot can feel a push with its motors',
    [
      'Swap rows and columns of the Jacobian. The result, **J transposed**, turns the force of the hand into joint torques.',
      'Our hand lifts the bag with 19.6 N. This gives 3.1 Nm at the shoulder when the bag is near, 13.5 Nm when it is far.',
      '**The other way round:** the robot compares measured torques with its model. A lasting difference can mean a touch.',
      'It can also be friction or an unknown load. So the program reacts only above a **threshold**. For work beside people an arm needs a **tested safety function**.',
    ],
    `FORCES (3 min)
THE SIGN: in this course F is the force that the hand exerts on its surroundings. Our hand pushes the bag up, so F = (0, +19.6) N, and τ = JᵀF is what the motors must do. If the force ON the hand is given, here (0, −19.6) N from the bag, the holding torques have the opposite sign: τ = −JᵀF. The arm's own weight is not included.

CHECK with the bag in the far posture: 19.6 times the second row of J. The second row contains the horizontal distances from each joint to the hand, 0.69 m and 0.294 m. That gives 13.5 and 5.8 Nm. In the near posture they are 0.16 m and −0.139 m, so 3.1 and −2.7 Nm.

WHY THE TRANSPOSE? Imagine a tiny motion. The work of these torques at the joints equals the work of the force at the hand. A2.G10 has the derivation in one line.

No inverse is needed, so this calculation works in every posture, also in a singular one.

TOUCH: many arms that work beside people use this idea and stop after a touch. The model must be good, otherwise the robot stops for nothing. Friction in the gears, a wrong load in the settings and fast movements also make a difference. A low threshold gives false alarms, a high one misses gentle touches. A push along a straight arm causes no torque at all and stays unnoticed (A2.G10). A protective stop that people rely on needs a tested safety function. This calculation alone is none. Weighing an object works in the same way. Safety rules for robots beside people are the topic of B2 and of the module on safety.`,
  );
  await fig(s, G + 'A2_part1_slide47_topic8_torque.gif', 'Animation: the torque in shoulder and elbow follows from the weight of the bag and the posture');
  formula(s, 'A2_part1_eq_tau', ['τ (say “tau”): torques of the motors for this force', 'J with a small T: Jacobian transposed', 'F: force of the hand on its surroundings'], 5.7, 5.05, 7.03, 1.5, { fs: 28, split: 2.6, size: 16 });
  D.deeper(s, 'A2.G9', 'Any arm, twists, wrenches');

  s = D.slide(
    'Text left',
    'Where the hand is fast, it is weak',
    [
      '**Yellow:** how fast the hand can move in each direction. [[t|Violet:]] how hard it can push. The two ellipses stand at right angles.',
      'It is like the gears of a bicycle: the fast gear makes every push weak.',
      '**Nearly straight arm:** almost along the arm the hand is slow, but it pushes with **131 N**.',
      'So people push a car with nearly straight arms.',
    ],
    `SPEED AND FORCE (4 min)
Values for our two-link arm. The budgets are shared: the squares of the joint speeds add up to 1 (rad/s)², the squares of the torques to 100 (Nm)². The rows are the main axes of the ellipses.
bent (elbow 90 degrees): speeds 0.54 and 0.22 m/s, forces 19 and 45 N.
nearly straight (elbow 28 degrees): speeds 0.74 and 0.076 m/s, forces 14 and 131 N.
Speed times force is the same in these four rows: 0.54 × 19 = 0.22 × 45 = 0.74 × 14 = 0.076 × 131 = 10 W (rounded). It is the product of the two budgets, 10 Nm times 1 rad/s. ONLY ON THE MAIN AXES: halfway between them, with the elbow at 28 degrees, the largest speed is 0.107 m/s and the largest force 19.0 N, and the product is only 2.0 W.
ALMOST ALONG THE ARM: the main axis for 131 N is 2.5 degrees away from the line from shoulder to hand. Exactly on this line it is 121 N. With an exactly straight arm the speed along it would be zero, and only the strength of the material would limit the force.

BODY EXERCISE: carry a heavy bag with the arm hanging down: easy. With the elbow bent at 90 degrees: tiring. Hanging straight down is a singular posture.

HUMANOIDS: many walk with bent knees, because their controllers stay away from the straight leg. Walking with straighter legs needs less torque in the knees and has been shown on a real robot (Griffin and others, 2018).

Design question: "You want to open a very tight screw with this arm. In which posture?" The needed force should point along the long axis of the violet ellipse.`,
  );
  await fig(s, A + 'A2_part1_topic8_speed_and_force.png', 'Speed and force ellipses of a two-link arm, bent and nearly straight; the long axes are at right angles');
  D.table(
    s,
    [
      ['Posture and direction', 'Speed', 'Force'],
      ['Elbow 90°, fast direction', '0.54 m/s', '19 N'],
      ['Elbow 90°, slow direction', '0.22 m/s', '45 N'],
      ['Elbow 28°, almost across', '0.74 m/s', '14 N'],
      ['Elbow 28°, almost along', '0.08 m/s', '**131 N**'],
    ],
    { x: 5.7, y: 4.2, w: 7.03, colW: [3.93, 1.55, 1.55], fs: 15.5, rowH: 0.42, align: ['left', 'right', 'right'] },
  );
  cap(s, 'Both joints share 1 radian per second. Both motors share 10 Nm.', 5.7, 6.4, 7.03, 0.3);
  D.deeper(s, 'A2.G10', 'Damping, singular values');

  s = D.slide(
    'Title only',
    'Six jobs for a Jacobian',
    null,
    `USES (3 min)
A closing overview. Ask which of the six they have already seen in a video.

STEER: teleoperation. A person moves a handle, the software sends hand speeds, the Jacobian turns them into joint speeds. Module D2.

FOLLOW WITH THE EYES: called visual servoing. It uses another Jacobian: how do the PIXELS move when the camera moves? Same idea, other output.

PUSH: polishing, inserting a plug, opening a door. Position control alone would break something.

CALIBRATE: how does the hand move when a LINK LENGTH changes a little? Then the lengths are adjusted until the measurements fit. A2.G4.

The common pattern: a complicated relation, a small step, a matrix that is only valid here, and then again.`,
  );
  const us = [
    [md.MdOutlineGamepad, 'Steer the hand', 'A joystick gives a hand speed. The Jacobian, used backwards, gives the joint speeds.', X.T],
    [md.MdOutlineTouchApp, 'Push with a known force', 'Polish, open a door. J transposed gives the torques for the wanted force.', X.A],
    [md.MdOutlineBackHand, 'Feel a touch', 'Unexpected torques can mean that something touches the arm.', X.S],
    [md.MdOutlineRemoveRedEye, 'Follow with the eyes', 'A second Jacobian says how the image moves when the camera moves.', X.S],
    [md.MdOutlineTune, 'Calibrate', 'How does the hand move if a link is longer? Use it to correct the model.', X.T],
    [md.MdOutlinePlace, 'Choose where to stand', 'Compare the ellipses. Put the work where the arm is good.', X.INK],
  ];
  for (let i = 0; i < 6; i++) {
    const u = us[i],
      x = 0.6 + (i % 3) * 4.11,
      y = 1.4 + Math.floor(i / 3) * 2.68,
      w = 3.91;
    D.card(s, x, y, w, 2.5);
    D.dot(s, x + 0.22, y + 0.22, 0.72, u[3], '');
    await D.icon(s, u[0], x + 0.38, y + 0.38, 0.4, W, u[1]);
    D.txt(s, u[1], { x: x + 1.1, y: y + 0.22, w: w - 1.25, h: 0.72, fontSize: 18.5, bold: true, valign: 'middle' });
    D.txt(s, u[2], { x: x + 0.25, y: y + 1.1, w: w - 0.45, h: 1.3, fontSize: 16.5 });
  }
  src(s, `Icons: ${cites('material_icons')}.`, 0.6, 6.72);

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'A2');

  s = D.slide(
    'Text left',
    'This week in simulation: teach an arm to draw',
    [
      'An arm with two joints, a pen and paper. The program uses only what you saw today: **fk** is forward kinematics, **ik** is the triangle.',
      '**1. Guess first,** because the first run starts by itself. The arm draws a heart, 16 cm wide, and the motors always arrive a little late. How far is the pen from its plan at most: 0.1 mm, 1 mm or 1 cm?',
      '**2.** Unzip **A2_1_drawing_arm.zip**, open **worlds/drawing_arm.wbt** in Webots and press play.',
      '**3.** A **control panel** opens in your browser. Put it beside the Webots window.',
    ],
    `THE EXERCISE (2 min)
THE GUESS comes before the first run, because the heart is drawn as soon as the world is open. Everybody writes down one of the three answers. The solution is on the slide "What we measured", first picture. Do not say it here.

The animation is a recording of the exercise world, about three times faster than real time.

Open the files once on your own computer before the lecture. Nothing has to be downloaded from inside Webots. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

The arm draws for 20 seconds. Its links are 0.20 m and 0.15 m, half as long as the arm on the slides of A2.2 and A2.3. Small squares on the paper are 1 cm, large ones 5 cm. The arm is seen from above: x points forwards, away from the shoulder, and y to the left.

WHAT THE CONSOLE PRINTS: two distances. For the first, the program reads the joint sensors in every time step, computes the pen position with fk and its own link lengths, and compares it with the plan. For the second, the place where the pen really is, is compared with the plan, as a camera above the table would do it. Both are the largest distance of the run, taken only over points for which ik finds an answer with the lengths in the PROGRAM. The other points are only counted. If the lengths are wrong, ik can refuse points that the real arm reaches, or accept points that it does not reach. The panel also shows the speed of the fastest joint.

The program is short. Two functions matter: ik(x, y) is the triangle from A2.3, and fk(q1, q2) is the calculation from A2.2.

MOTIVATION: a shared gallery works better than grades. Ask for screenshots in the class chat and show the best ones at the start of part 2.

An assistant program will write a new curve in seconds. Good. Then the interesting question is why the drawing is cut off at the top, and the assistant cannot see the paper.`,
  );
  await fig(s, G + 'A2_part1_slide50_simulation_draw.gif', 'Recording: an arm with two joints draws a heart on paper in the Webots simulator', {
    cap: 'The exercise in Webots R2027a, about three times faster than real time.',
    key: '**Then draw something of your own:** a letter, a star, a flower. Nothing is collected or graded.',
  });

  // pictures: A2_part1_panel_picture.py
  s = D.slide(
    'Text left wide',
    'The control panel: five numbers',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'The map shows the plan and the pen, and every finished run becomes a line in the table.',
      'Under **Your own values** you can change the five numbers yourself. They also stand at the top of the program **draw.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press "Run: as delivered", and watch the map. The thick grey line is the plan. The violet line is the pen as somebody sees it from outside, in the colour of the ink. The teal dashed line is the pen as the program computes it from the joint sensors. In the first three experiments the two lines lie on each other. In experiment 4 they do not.

"Fast" at the top runs the simulation faster than real time. "Real time" is better for watching the arm.

THE PROGRAM: controllers/draw/draw.py. The five values at the top have the same names as in the table on this slide. Whoever prefers the program changes them there, saves the file, and loads the world again (File > Reload World). The panel never changes the file.

L1 and L2 are the lengths in the PROGRAM. The real links keep their 0.20 m and 0.15 m, whatever you write.`,
  );
  D.table(
    s,
    [
      ['In draw.py', 'Start value', 'What it is'],
      ['**ELBOW**', '1', 'Which of the two answers, 1 or −1'],
      ['**CENTRE**', '(0.22, 0.0)', 'Middle of the drawing, in metres'],
      ['**SECONDS**', '20', 'Time for the whole drawing'],
      ['**L1**', '0.20 m', 'Length of link 1 in the program'],
      ['**L2**', '0.15 m', 'Length of link 2 in the program'],
    ],
    { x: 0.6, y: 3.95, w: 6.1, colW: [1.35, 1.35, 3.4], fs: 14, rowH: 0.43 },
  );
  await D.fit(s, A + 'A2_part1_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1, the other elbow, is open. It asks what changes if the program takes the other answer, offers three predictions, and has two buttons: as delivered, and the other answer.');

  s = D.slide(
    'Title only',
    'Five experiments: predict first, then run',
    null,
    `EXPERIMENTS (1 min)
The numbers 1 to 5 are the numbers in the panel. In the program the same experiments are the changes in the first column; everything else stays as delivered.

Choose or write the prediction before pressing Run. It takes ten seconds. A wrong prediction is the interesting one: it shows where your picture of the arm is not right yet.

The results are on the next slide. If students work alone, tell them to stop here first.

Experiment 4 is the best one. It is the accuracy problem from A2.2, live.

5. Free. This one needs the program: the picture is the function drawing(s). It gets a number s from 0 to 1 and gives back a point (x, y) in metres. The README has a version for letters made of straight lines. The reach of this arm is 0.20 + 0.15 = 0.35 m, and the hole in the middle has a radius of 0.05 m.

For fast students: replace ik by the step-by-step method from A2.3. The README has hints.`,
  );
  D.table(
    s,
    [
      ['Change in draw.py', 'What it means', 'Write down before you run it'],
      ['**1  ELBOW = −1**', 'Use the other answer of the inverse kinematics', 'Does the drawing change?'],
      ['**2  CENTRE = (0.30, 0.0)**', 'Move the drawing away from the arm. The paper stays', 'Which part of the heart gets lost?'],
      ['**3  SECONDS = 5, then 2, then 1**', 'Draw the same heart faster', 'When does the heart lose its shape?'],
      ['**4  L1 = 0.21**', 'The program has a wrong length for link 1', 'What distance does the program compute? What do you see?'],
      ['**5  Your own drawing**', 'Any curve in one line, in the function drawing(s)', 'Will it fit into the reach of the arm?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 4.2, 4.33], fs: 17, rowH: [0.48, 0.86, 0.86, 0.86, 0.86, 0.86] },
  );
  D.txt(s, 'Choose your predictions in the panel, or write them on paper. The next slide has our results.', { x: 0.6, y: 6.35, w: 12.1, h: 0.4, fontSize: 18, bold: true });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
Recorded in Webots R2027a. The pictures are drawn from the recordings: grey dots show the plan, the violet line shows the pen with the real lengths of the links. Small differences on other computers are normal.

WHAT THE ERROR MEANS: the largest distance between plan and pen in one run. The program computes the pen from the joint sensors with ITS lengths. It compares only at points for which ik finds an answer with these lengths, and it counts the others. The panel shows a second number, seen from outside. In experiments 1 to 3 both are equal to within half a millimetre.

0. THE GUESS before the first run: the right answer is 1 mm.
1. Both elbows give the same drawing (1.0 mm in both runs). The arm looks completely different.
2. The arm reaches 0.35 m. The upper part of the heart lies outside: 292 of 1,250 points (23.36%) have no solution. The missing part is at most 12 mm outside the reach. The reported 60 mm come from another moment: the pen waits at the edge, and when the plan comes back into reach, it is already 60 mm further on. The motors then turn to the new point at full speed.
3. 20 s: 1.0 mm. 5 s: 3.8 mm. 2 s: 9.5 mm. 1 s: 53.9 mm and a deformed heart. The fastest joint turns at 0.3, 1.0, 2.5 and 3.0 radians per second. 3 is the limit of the motors, so only the last run reaches it. MOST OF THIS IS DELAY: the pen is on the right line, but late. At 2 s it is never more than 0.3 mm beside the line of the heart, so the drawing looks good. At 1 s it is up to 18 mm beside the line.
4. The program reports 1.0 mm, as before. Seen from outside the largest distance is 10.7 mm. On the paper the heart is about 10 mm out of place, everywhere in another direction: the error points along link 1. The program's own check uses the same wrong length as the plan, so this check misses the mistake. The measurement from outside, which does not use the length, shows it: 10.7 mm. For a real arm this can be a camera above the table.
5. Free.`,
  );
  for (const [i, p] of [
    ['elbow', '1  Other elbow', 'Same heart, 1.0 mm in both runs. Only the arm looks different.', 'the arm draws the same heart with the elbow on the left or on the right'],
    ['far', '2  Too far away', '23% of the points are out of reach. The pen waits at the edge.', 'the upper part of the planned heart lies beyond the reach of 0.35 m and is cut off'],
    ['fast', '3  Drawn in 1 s', '5 s: 3.8 mm. 2 s: 9.5 mm. 1 s: 54 mm. Only then is the shape lost: the joints reach their speed limit.', 'the line of the pen is a deformed heart beside the plan'],
    ['long', '4  Wrong link length', 'The program’s own check says 1.0 mm. Seen from outside it is **10.7 mm**.', 'the heart of the pen is shifted against the plan'],
  ].entries()) {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.35 + Math.floor(i / 2) * 2.68;
    D.card(s, x, y, 5.95, 2.5);
    await D.fit(s, A + `A2_part1_experiment_${p[0]}.png`, x + 0.12, y + 0.15, 3.3, 2.2, `Recorded in the exercise: ${p[3]}`);
    D.txt(s, p[1], { x: x + 3.58, y: y + 0.2, w: 2.25, h: 0.65, fontSize: 17, bold: true });
    D.txt(s, p[2], { x: x + 3.58, y: y + 0.7, w: 2.25, h: 1.7, fontSize: 15 });
  }
  cap(s, 'Distances: the largest one between plan and pen, as the program computes it, at the points for which ik finds an answer. “Outside”: the real pen.', 0.6, 6.72, 12.13, 0.3);

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the topic numbers and ask five students to complete the sentences.

NEXT: part 2 lets the arm move for real. It gets mass, gravity, motors and feedback.`,
  );
  H.takeaway(s, [
    ['A2.1', 'Three numbers need a frame. The columns of a rotation matrix are the arrows of the turned frame.', X.INK],
    ['A2.2', 'Forward kinematics is a chain of poses. It has exactly one answer, as good as the lengths in the model.', X.S],
    ['A2.3', 'Inverse kinematics can have no answer, one, several or infinitely many. The program has to choose.', X.A],
    ['A2.7', 'Every way of writing an orientation has a weak spot. Store quaternions, show angles, and write down the convention.', X.T],
    ['A2.8', 'The Jacobian turns joint speeds into the speed of the hand. Transposed, it turns the force of the hand into torques.', 'B9770E'],
  ]);

  // two sets of four questions, then the answers for readers without a teacher
  const questions = [
    'The rotation matrix of a camera has the third column (0, 0, −1). Where is the camera looking?',
    'You put (0, 0, 0) into the pose of a camera and do not get its place. Name a possible mistake. How do you find out?',
    'Our two-link arm (0.40 m and 0.30 m): q₁ = 90°, q₂ = −90°. Where is the hand?',
    'Can the same arm reach the point (0.6, 0.5)?',
    'A drone reports the quaternion (w, x, y, z) = (0, 1, 0, 0). How is it flying?',
    'You receive an orientation as three angles. What else do you have to ask?',
    'The two arrows of the Jacobian lie on one line. What does the arm look like?',
    'A UR5e holds 5 kg, 0.85 m beside its shoulder, with the arm level. How much torque does the shoulder need for the load?',
  ];
  for (const [k, about, minutes] of [
    [0, 'places and angles', 3],
    [4, 'orientations, speed and force', 3],
  ]) {
    s = D.slide(
      'Title only',
      `Check yourself: ${about}`,
      null,
      `CHECK YOURSELF (${minutes} min)
Two minutes alone with pencil and paper, then compare with the neighbour. The answers are on the ${k ? 'next slide' : 'slide after the next one'}, so that readers without a teacher can check themselves, too.`,
    );
    H.rows(s, questions.slice(k, k + 4).map((q, i) => [`Question ${k + i + 1}`, q, X.T]), 0.6, 1.4, 12.13, 1.15, 0.17, 2.3, { f1: 20, f2: 19 });
  }
  s = D.slide(
    'Title only',
    'Check yourself: the answers',
    null,
    `ANSWERS (3 min)
1. Third column = z of the camera = its viewing direction = (0, 0, −1): straight down.
2. The origin of the camera must land where the camera is. Two possible mistakes: you used the pose backwards (the inverse), or the shift is missing. In the second case the result is (0, 0, 0). Print the shift: it must be the place of the camera.
3. x = 0.4 cos 90° + 0.3 cos 0° = 0.3; y = 0.4 sin 90° + 0.3 sin 0° = 0.4.
4. The distance is sqrt(0.6² + 0.5²) = 0.78 m, more than 0.70 m.
5. The cosine of half the angle is 0, so half the angle is 90° and the angle is 180°, about the x axis.
6. In the words of the lecture: the convention.
7. If it is folded back, the hand is at the inner edge of the ring.
8. 5 × 9.81 = 49 N, times 0.85 m = 41.7 Nm, without the weight of the arm.`,
  );
  H.rows(
    s,
    [
      ['1', 'Straight down. The third column is the camera’s z, its viewing direction.', X.T],
      ['2', 'Perhaps the pose is used backwards, or the shift is missing. Print the shift: is it the place of the camera?', X.T],
      ['3', '(0.3, 0.4). The first link points straight up, the second one to the right.', X.T],
      ['4', 'No. The point is 0.78 m away, and the arm reaches 0.70 m.', X.T],
      ['5', 'Upside down: a half turn about its x axis.', X.T],
      ['6', 'The order of the turns, fixed or moving axes, degrees or radians.', X.T],
      ['7', 'Straight, or folded back completely. It is in a singularity.', X.T],
      ['8', '5 × 9.81 × 0.85 = **41.7 Nm**. The weight of the arm comes on top.', X.T],
    ],
    0.6,
    1.35,
    12.13,
    0.58,
    0.09,
    0.8,
    { f1: 18, f2: 17.5 },
  );

  D.terms(
    [
      ['Coordinates', 'The numbers that describe a place, measured from a certain origin in certain directions.', 'A2.1'],
      ['Frame', 'An origin and three arrows at right angles, fixed to a thing. Every position is measured in a frame.', 'A2.1'],
      ['Origin', 'The point of a frame from which everything is measured. Its coordinates are zero.', 'A2.1'],
      ['Right-hand rule', 'Thumb x, index finger y, middle finger z. It tells where the third arrow of a frame points.', 'A2.1'],
      ['Position', 'Where a thing is: three numbers, seen from a frame.', 'A2.1'],
      ['Vector', 'An arrow, written as a list of numbers: so many steps in each direction.', 'A2.1'],
      ['Cosine and sine', 'The two steps of an arrow of length 1: to the right and up. Steps to the left or down are negative.', 'A2.1'],
      ['Matrix', 'A table of numbers. Its columns can be read as arrows.', 'A2.1'],
      ['Rotation matrix', 'A matrix whose columns are the arrows of one frame, seen from another.', 'A2.1'],
      ['Orientation', 'Which way a thing is turned, without its place.', 'A2.1'],
      ['Pose', 'Place and orientation of a thing together.', 'A2.1'],
      ['Inverse pose', 'The same pose, used backwards: from the second frame to the first.', 'A2.1'],
      ['tf2', 'The part of ROS 2 that keeps the tree of frames, with the poses of the last seconds.', 'A2.1'],
      ['Link', 'A stiff part of a robot. Joints connect the links.', 'A2.2'],
      ['Joint', 'A place where a robot moves, usually by turning.', 'A2.2'],
      ['Forward kinematics', 'From the joint angles to the place of the hand. Always exactly one answer.', 'A2.2'],
      ['Workspace', 'All places that the hand can reach.', 'A2.2'],
      ['URDF', 'A text file that describes the links and joints of a robot, with their lengths, shapes and masses.', 'A2.2'],
      ['Repeatability', 'How close together the results are when a robot gets the same command many times.', 'A2.2'],
      ['Accuracy', 'How close a robot comes to a place that is given in numbers.', 'A2.2'],
      ['Radian', 'The unit for angles in programs. One radian is about 57 degrees, a half turn is 3.14 radians.', 'A2.2'],
      ['Inverse kinematics', 'From the wanted place of the hand to the joint angles. No, one, several or infinitely many answers.', 'A2.3'],
      ['Degree of freedom', 'One independent way to move. A hand in space has six: three for the place, three for the orientation.', 'A2.3'],
      ['Redundancy', 'An arm has more joints than its task needs. Then the hand can stand still while the elbow moves.', 'A2.3'],
      ['Singularity', 'A posture in which the hand has lost one way of moving, whatever the joints do.', 'A2.3'],
      ['Damping', 'Following the command a little less exactly, so that the joints do not turn too fast.', 'A2.3'],
      ['Roll, pitch, yaw', 'Three angles for an orientation: tilt to the side, nose up or down, turn left or right.', 'A2.7'],
      ['Euler angles', 'Every description of an orientation by three turns, one after the other. Roll, pitch, yaw is one of them.', 'A2.7'],
      ['Gimbal lock', 'The loss of one direction of turning when three angles describe an orientation.', 'A2.7'],
      ['Axis and angle', 'An orientation written as one single turn: about which line, and how far.', 'A2.7'],
      ['Rotation vector', 'Axis and angle in one arrow: its direction is the axis, its length is the angle in radians.', 'A2.7'],
      ['Quaternion', 'Four numbers of total length one that store one axis and half of one angle.', 'A2.7'],
      ['Slerp', 'The smooth way between two orientations: one axis, steady speed, shortest path.', 'A2.7'],
      ['Jacobian', 'The matrix that turns joint speeds into the speed of the hand. Transposed, it turns the force of the hand into torques.', 'A2.8'],
      ['Manipulability', 'The size of the ellipse of hand speeds, in one number. Zero in a singularity.', 'A2.8'],
      ['Torque', 'The turning effect of a force about an axis: force times lever arm, in newton metres.', 'A2.8'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['rep103', 'rep105', 'unity_ros', 'turtlebot3', 'tf2_buffer', 'ur5e_data', 'ur5e_manual', 'iso9283-1998', 'ur_singularity', 'ur_orientation', 'euler1776', 'shoemake1985', 'jones2000', 'yoshikawa1985', 'griffin2018'],
      },
      {
        head: 'Go deeper',
        ids: [
          'px4_notation', 'px4_ros2', 'webots_worldinfo', 'mujoco_doc', 'scipy_rotation', 'eigen_quaternion', 'higham1986', 'lawrence2019', 'sola2018', 'tsai1989', 'opencv_handeye', 'denavit1955', 'ur_dh', 'ur_description', 'brockett1984', 'hollerbach1996', 'elias2025',
          'beeson2015', 'moveit_kinematics', 'mink', 'zhou2019', 'levinson2020', 'chi2023', 'diffusion_policy_code', 'whitney1969', 'nakamura1986', 'wampler1986', 'buss2009',
        ],
      },
      {
        head: 'To read next',
        ids: [['lynch2017', 'Free PDF from the authors. Chapters 3 to 6'], 'corke2023', ['sanderson_eater', 'Interactive']],
      },
      { head: 'Robot models, programs, icons', ids: [['menagerie', 'UR5e, Panda, Shadow Hand'], 'material_icons'], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      {
        head: 'Made for this course',
        lines: ['All pictures, animations and charts except the icons, computed with these models or with the two-link arm'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A2.G1', 'Axis conventions, and how to convert', 'ROS, cameras, drones, Unity; the order of quaternion numbers'],
      ['A2.G2', 'Rotations as a group, and the exponential map', 'Tests, repair, Rodrigues’ formula, the logarithm'],
      ['A2.G3', 'Poses as 4 × 4 matrices', 'The fourth row, the inverse, hand-eye calibration, code'],
      ['A2.G4', 'Forward kinematics of a real arm', 'Denavit-Hartenberg table, code, screw axes, calibration'],
      ['A2.G5', 'Inverse kinematics: formulas and solvers', 'Two links, closed forms, Newton steps, which solver to take'],
      ['A2.G6', 'The free elbow: null space', 'A second wish that the hand does not notice'],
      ['A2.G7', 'Euler angles in detail', '24 conventions, and why the rates explode'],
      ['A2.G8', 'Quaternions, and rotations for neural networks', 'Product, slerp, jumps, six numbers'],
      ['A2.G9', 'The Jacobian of any arm, twists and wrenches', 'Derivation, axis and lever, changes of frame, backpropagation'],
      ['A2.G10', 'Singular values, ellipses and damping', 'Manipulability, force ellipse, damped least squares'],
    ],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need vectors, matrices and derivatives (A0).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.`,
  );

  // ──────────────── G1
  s = D.deep(
    'A2.G1',
    'Text top',
    'Axis conventions of common programs',
    ['Connect two programs without a mirrored or tilted world.'],
    `CONVENTIONS
Ask: "You train a robot in Unity and run it with ROS. What do you have to do to a position?" Change the handedness as well as the order: Unity z becomes ROS x, Unity x becomes minus ROS y, Unity y becomes ROS z.

UNITS: ROS uses SI units and radians. Many CAD files are in millimetres. A model that is a thousand times too big usually surrounds the camera completely, so the screen is grey.

PX4: the body frame is forward, right, down (FRD), the world frame is north, east, down (NED). Keep the two apart: "climbing makes z smaller" is about the world frame. For a tilted drone the body z does not point down.
WHO CONVERTS? You. The PX4 guide for ROS 2 says (December 2026) that ROS 2 nodes must take care of the frames. The bridge hands the numbers over as they are. The package px4_ros_com contains a small library for the conversion.

IMAGES: arrays are indexed [row, column], so the y coordinate comes first.

ENU means east, north, up.`,
  );
  D.table(
    s,
    [
      ['Where', 'x, y, z', 'Hand', 'Watch out'],
      ['**Robot body**, ROS', 'forward, left, up', 'right', 'Metres and radians'],
      ['**Camera**, ROS optical frame', 'right, down, forward', 'right', 'z is the depth. −y is the height only for a level camera'],
      ['**World**, ROS and Webots', 'east, north, up', 'right', 'Webots can be set to other axes'],
      ['**World**, PX4 (drones)', 'north, east, down', 'right', 'Climbing makes z smaller'],
      ['**Drone body**, PX4', 'forward, right, down', 'right', 'z and y opposite to the robot body of ROS'],
      ['**Unity**', 'right, up, forward', '[[a|left]]', 'One axis must be mirrored'],
    ],
    { x: 0.6, y: 1.95, w: 12.13, colW: [3.3, 2.6, 1.0, 5.23], fs: 16, rowH: [0.46, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(s, '**CAD files** use different axes, and often millimetres.', { x: 0.6, y: 6.1, w: 12.13, h: 0.4, fontSize: 16 });
  src(s, `${cites('rep103', 'px4_notation', 'unity_ros', 'webots_worldinfo')}.`, 0.6, 6.66);

  s = D.deep(
    'A2.G1',
    'Text left',
    'How to convert, and the order of quaternions',
    [
      'A change of axes is a matrix **C**. Its rows say where each new axis comes from. From camera to body it is a rotation. From Unity it has determinant −1, a mirror.',
      'A **point** is multiplied once. A **rotation matrix** needs C on both sides.',
      'A quaternion (x, y, z, w) from Unity becomes (z, −x, y, −w) in ROS.',
      'Test each program once with a turn you know: 90° about z.',
    ],
    `CONVERTING
Camera to body: x_body = z_camera, y_body = −x_camera, z_body = −y_camera. Determinant +1.

Unity to ROS: x = z_U, y = −x_U, z = y_U. Determinant −1. We checked the quaternion rule against R' = C R Cᵀ with a random rotation.

In SciPy, from_quat takes x, y, z, w; with scalar_first=True it takes w first. This setting came with SciPy 1.14, which needs Python 3.10 or newer (release notes of SciPy 1.14.0). An older SciPy, for example the last one for Python 3.8, does not know it. Eigen has w first in the constructor, but stores x, y, z, w in memory: a second trap when raw memory is copied.

A robust project converts once, in one place, with a test, and uses one convention everywhere else.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A2_part1_eq_swapcam', 5.7, 1.35, { fs: 17, w: 3.4, h: 1.35 });
  D.eq(s, 'A2_part1_eq_swaprot', 9.3, 1.35, { fs: 20, w: 3.3, h: 1.35 });
  D.card(s, 5.7, 2.85, 7.03, 1.35);
  D.eq(s, 'A2_part1_eq_swapunity', 5.7, 2.85, { fs: 17, w: 7.03, h: 1.35 });
  D.table(
    s,
    [
      ['Program', 'Order of the quaternion'],
      ['ROS messages, Unity', 'x, y, z, **w**'],
      ['SciPy', 'x, y, z, **w** (w first on request)'],
      ['MuJoCo', '**w**, x, y, z'],
      ['Eigen, constructor', '**w**, x, y, z (stored as x, y, z, w)'],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [2.9, 4.13], fs: 15.5, rowH: 0.42 },
  );
  src(s, `${cites('unity_ros', 'scipy_rotation', 'mujoco_doc', 'eigen_quaternion')}.`, 5.7, 6.6, 7.03);

  // ──────────────── G2
  s = D.deep(
    'A2.G2',
    'Text top',
    'Three tests for a rotation matrix',
    [
      'This item shows how to recognise, repair and compare rotations. A rotation stretches nothing and mirrors nothing. All such matrices together are the group **SO(3)**.',
    ],
    `SO(3)
GROUP means: the product of two rotations is a rotation, every rotation has an inverse, and the order of a chain of three can be grouped freely. The order of the factors matters, so the group is not commutative.

THE INVERSE is the transpose, because the columns are arrows of length one at right angles: column times column is 1 or 0. For readers who train networks: such orthogonal matrices keep the length of a signal.

IN THE CODE norm is np.linalg.norm, and v is any arrow, for example np.array([1, 2, 3]).

DETERMINANT −1: somebody mixed a left-handed frame into the data. This happens with data from game engines and with careless swaps of axes.

DIMENSION: nine numbers minus six conditions leaves three. That is why three angles are enough in principle, although no set of three works everywhere (A2.G8).`,
  );
  [
    ['A2_part1_eq_inv', 'The inverse is the transpose', 'Swap rows and columns, and the rotation goes back. Fails when rounding errors have bent the arrows.', 'np.allclose(R.T @ R, np.eye(3))'],
    ['A2_part1_eq_len', 'Lengths never change', 'Distances are the same in every frame. Fails if a scale is hidden in the matrix, for example millimetres.', 'np.isclose(norm(R @ v), norm(v))'],
    ['A2_part1_eq_det', 'No mirror', 'Plus one: a right hand stays a right hand. Minus one: an axis was swapped or flipped.', 'np.isclose(np.linalg.det(R), 1)'],
  ].forEach((f, i) => {
    const x = 0.6 + i * 4.11,
      w = 3.91;
    D.card(s, x, 2.45, w, 4.1);
    D.eq(s, f[0], x, 2.6, { fs: 26, w, h: 0.75 });
    D.txt(s, f[1], { x: x + 0.25, y: 3.5, w: w - 0.5, h: 0.4, fontSize: 18, bold: true });
    D.txt(s, f[2], { x: x + 0.25, y: 3.95, w: w - 0.5, h: 1.6, fontSize: 15.5 });
    D.card(s, x + 0.2, 5.8, w - 0.4, 0.52, { fill: X.DK, r: 0.05 });
    D.txt(s, [{ t: f[3], o: { fontFace: 'Courier New' } }], { x: x + 0.28, y: 5.8, w: w - 0.5, h: 0.52, fontSize: 11.5, color: X.W, valign: 'middle' });
  });

  s = D.deep(
    'A2.G2',
    'Text left',
    'Rounding errors bend a rotation slowly',
    [
      'We multiplied many small rotations with 32-bit numbers. The table shows the largest entry of RᵀR − I. For a true rotation it is zero.',
      'Ten thousand products do little harm. After a million (17 minutes at 1,000 Hz) the fourth digit is wrong.',
      '**Repair:** the singular value decomposition R = UΣVᵀ, with the largest value in Σ first. Replace the values by 1, 1 and det(UVᵀ). The result is the rotation closest to R.',
      'With three ones the result could be a mirror. For a quaternion: divide by the length.',
    ],
    `DRIFT AND REPAIR
Computed in A2_part1_numbers.py with NumPy, float32, random small rotations. The drift happens in 32-bit numbers. For the repair the matrix is first converted to 64-bit numbers, and the result stays in 64 bits; its error is about 1e-15. Stored again in 32 bits, it would be about 1e-7.

"Closest" is meant in the sense of the smallest sum of squared differences of the nine numbers (the Frobenius distance).

Older texts say that such a chain is spoiled after some thousand steps. In our test this was not the case. In 64-bit numbers it is of no practical importance for a robot.

The polar decomposition of Higham gives the closest orthogonal matrix, and the same result as long as the determinant is positive. Lawrence, Bernal and Witzgall prove the version with the sign, which always gives a rotation. It is known as the Kabsch-Umeyama algorithm. The same formula finds the best rotation between two clouds of points (C3, C4).`,
  );
  D.table(
    s,
    [
      ['Number of products', 'Error, 32-bit', 'After repair, 64-bit'],
      ['100', '7 × 10⁻⁷', 'below 10⁻¹⁴'],
      ['1,000', '2 × 10⁻⁶', 'below 10⁻¹⁴'],
      ['10,000', '5 × 10⁻⁶', 'below 10⁻¹⁴'],
      ['100,000', '3 × 10⁻⁵', 'below 10⁻¹⁴'],
      ['1,000,000', '2 × 10⁻⁴', 'below 10⁻¹⁴'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.3, 2.6, 2.13], fs: 16, rowH: 0.52, align: ['right', 'right', 'right'] },
  );
  D.card(s, 5.7, 4.75, 7.03, 1.35);
  D.eq(s, 'A2_part1_eq_repair', 5.7, 4.75, { fs: 18, w: 7.03, h: 1.35 });
  src(s, `Closest rotation: ${cites('higham1986', 'lawrence2019')}. Table computed for this course.`, 5.7, 6.25, 7.03);

  s = D.deep(
    'A2.G2',
    'Text left',
    'The exponential map: from axis and angle to a matrix',
    [
      'A body turns steadily about the axis **n**. Its arrows follow a linear differential equation. The solution is a **matrix exponential** with a short closed form, **Rodrigues’ formula**.',
      'The matrix [n]ₓ does the cross product: [n]ₓ v = n × v.',
      '**Test:** for θ = 0 only I is left. For n = z you get the matrix of A2.1.',
      'The arrow θn lives in a flat space, the **tangent space**. Filters and optimisers make their small steps there.',
    ],
    `EXPONENTIAL MAP
We compared three ways with a random axis and angle: this formula, the matrix exponential of SciPy and Rotation.from_rotvec. They agree to 1e-16.

NAMES: the matrices [n]ₓ (skew-symmetric) form the Lie algebra so(3), small letters. The exponential map leads from so(3) to the group SO(3).

WHY IT MATTERS: a rotation matrix plus a small matrix is no rotation any more. So "R + step" is not allowed in an optimiser. "R times exp(step)" is. State estimation (C2), mapping (C4) and calibration all work in this way. Solà, Deray and Atchuthan is the standard introduction for roboticists.

Angular VELOCITY is a proper vector, although angles in space do not add. The reason is that very small rotations commute, up to terms of second order.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_rodrigues', 5.7, 1.35, { fs: 18, w: 7.03, h: 1.25 });
  D.card(s, 5.7, 2.75, 3.42, 1.7);
  D.eq(s, 'A2_part1_eq_hat', 5.7, 2.75, { fs: 17, w: 3.42, h: 1.7 });
  D.card(s, 9.31, 2.75, 3.42, 1.7);
  D.txt(s, ['[[t|n]]: axis, length 1', '[[a|θ]]: angle in radians', '**I**: ones on the diagonal'], { x: 9.5, y: 2.75, w: 3.1, h: 1.7, fontSize: 15.5, valign: 'middle', paraSpaceAfter: 5 });
  D.card(s, 5.7, 4.6, 7.03, 1.95);
  await D.fit(s, A + 'A2_part1_slide23_topic7_axis.png', 5.8, 4.65, 2.4, 1.85, 'Toy aircraft turned about the violet axis n by the angle theta');
  D.txt(s, '**exp:** from the arrow θn to the matrix. **log** (next slide): from the matrix back to the arrow.', { x: 8.4, y: 4.6, w: 4.15, h: 1.95, fontSize: 16, valign: 'middle' });
  src(s, `${cites('sola2018', 'lynch2017')}, chapter 3.`, 5.7, 6.66, 7.03);

  s = D.deep(
    'A2.G2',
    'Text left',
    'The logarithm: how far apart are two rotations?',
    [
      'R₁ᵀR₂ is the rotation that leads from the first to the second. Its angle is the natural **distance** between two orientations, and its trace (the sum of the diagonal) gives this angle.',
      'The differences of the off-diagonal entries give the axis. Together they are the **logarithm**, the reverse of the exponential map.',
      '**Example:** the two readings of (40°, 50°, 70°) in A2.7 are 75.4° apart.',
      '**Uses:** the orientation error in a controller, slerp, averages.',
      '**Weak spots:** at 0° and at 180° the axis formula divides by zero, and rounding can push the cosine beyond ±1. Use a library.',
    ],
    `LOGARITHM
Slerp in this language: R(s) = R₁ exp(s · log(R₁ᵀR₂)). It is the same motion as with quaternions.

NUMERICS: rounding can push the argument of the arccosine slightly above 1 or below −1. Clamp it at both ends. For small angles arccos is inexact. Better: call the bracket with the three differences a. Its length is 2 sin θ, and the trace minus 1 is 2 cos θ. So θ = atan2(|a|, trace − 1). For the example this gives 75.4° as well. Near 180° the bracket is almost zero, and the axis must be read from the symmetric part R + Rᵀ. Good libraries do both.

AVERAGES: the mean of several rotations minimises the sum of the squared angles to all of them. A program searches it in steps: average the logarithms, step with the exponential, repeat. This search is LOCAL. It finds the right mean when the rotations lie close together and the start is good, for example one of the rotations themselves. An example of a bad start: 170° and −170° about z. From 0° the two logarithms cancel, and the search stays at 0°, although the mean is 180°: the sum of the squared angles is 57,800 there and only 200 at 180°. So start at one of the rotations, and look at the angles that are left.

THE PROGRAM on the slide runs as printed (Python 3.8 and newer, with SciPy). It prints [0.235 −0.767 1.043] and 1.316 radians, which is 75.4°.

IN A CONTROLLER the vector θn is the orientation error. Never subtract Euler angles for this purpose.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'A2_part1_eq_logangle', 5.7, 1.35, { fs: 22, w: 7.03, h: 1.45 });
  D.card(s, 5.7, 2.95, 7.03, 1.75);
  D.eq(s, 'A2_part1_eq_logaxis', 5.7, 2.95, { fs: 19, w: 7.03, h: 1.75 });
  D.code(
    s,
    `from scipy.spatial.transform import Rotation as Rot
a = Rot.from_euler('xyz', [40, 50, 70], degrees=True)
b = Rot.from_euler('XYZ', [40, 50, 70], degrees=True)
error = a.inv() * b
print(error.as_rotvec(), error.magnitude())`,
    5.7,
    4.85,
    7.03,
    1.62,
    13,
  );
  src(s, `${cites('sola2018')}.`, 5.7, 6.62, 7.03);

  // ──────────────── G3
  s = D.deep(
    'A2.G3',
    'Text left',
    'The fourth row: one matrix for turn and shift',
    [
      'This item shows the form in which programs store a pose: a 4 × 4 matrix, called a **homogeneous transform**.',
      'The point gets a fourth number, 1. The matrix gets a fourth row, 0 0 0 1. Now one multiplication turns **and** shifts, and a chain of poses is a product of matrices.',
      '**Points and directions.** A direction, such as a velocity, gets the fourth number 0. Then the shift does not touch it.',
      'All such matrices form the group **SE(3)**, the rigid motions in space.',
    ],
    `HOMOGENEOUS TRANSFORM
Line by line for the camera above the table:
x: 0 × 0.05 + (−1) × (−0.12) + 0 × 0.74 + 0.50 × 1 = 0.62
y: (−1) × 0.05 + 0 + 0 + 0.10 = 0.05
z: 0 + 0 + (−1) × 0.74 + 0.80 = 0.06
fourth: 1

SE(3) stands for special Euclidean group. It has six dimensions: three for the turn, three for the shift. It is the space in which the pose of a gripper lives.

Computer graphics uses the same matrices, with a fourth row that is different from 0 0 0 1 for perspective.

STORAGE: seven numbers (position and quaternion) are enough. The matrix is for calculating.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.0);
  D.eq(s, 'A2_part1_eq_hom', 5.7, 1.35, { fs: 23, w: 7.03, h: 2.0 });
  D.card(s, 5.7, 3.5, 7.03, 2.35);
  D.eq(s, 'A2_part1_eq_homnum', 5.7, 3.5, { fs: 22, w: 7.03, h: 2.35 });
  D.txt(s, '[[t|Violet]]: orientation of the camera. [[a|Orange]]: position of the camera. [[s|Teal]]: what the camera measured.', { x: 5.7, y: 6.0, w: 7.03, h: 0.55, fontSize: 15 });

  s = D.deep(
    'A2.G3',
    'Text left',
    'Going backwards, and finding an unknown pose',
    [
      '**Inverse of a pose.** The shift changes its sign and must be turned into the other frame: −Rᵀt.',
      '**Hand-eye calibration.** Where is the camera fixed on the hand? Move the hand and look at a printed marker that stands still.',
      '**Hᵢ** is the pose of the hand, seen from the base. **Cᵢ** is the pose of the marker, seen from the camera. The marker does not move, so HᵢXCᵢ is always the same. Two moments give AX = XB.',
      'At least two motions are needed, about axes that are **not parallel**.',
    ],
    `INVERSE AND CALIBRATION
CHECK of the inverse: R(−Rᵀt) + t = −t + t = 0. The origin comes back to the origin.

THE FRAMES: H_i = base T hand and C_i = camera T marker at moment i, X = hand T camera. The place of the marker in the base frame is H_i X C_i, the same at every moment. From H_i X C_i = H_j X C_j follows (H_j⁻¹ H_i) X = X (C_j C_i⁻¹). So A = H_j⁻¹ H_i and B = C_j C_i⁻¹. Mind the order in B: with C_i⁻¹ C_j the equation is wrong. Checked with random poses. For a camera fixed beside the robot and a marker on the hand, the same equation holds with other frames.

BEFORE THE ARM MOVES from pose to pose: nobody within its reach, a slow speed, and a checked way.

HOW MANY POSES? Two motions about axes that are not parallel, so three poses, are the minimum. Turning twice about two parallel lines is not enough. OpenCV, which has a function for it (calibrateHandEye), recommends many more than three. A common habit is fifteen to thirty poses with large rotations in different directions; this range is experience and comes from no theorem. The method of Tsai and Lenz is one of the options in OpenCV.

A good final test: look at one marker from ten poses and compute its place in the base frame. The scatter shows how well everything fits together. An error that is the same in all poses stays hidden. For the real accuracy, compare with a place that was measured in another way.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'A2_part1_eq_chaininv', 5.7, 1.35, { fs: 22, w: 7.03, h: 1.35 });
  D.card(s, 5.7, 2.85, 7.03, 1.5);
  D.eq(s, 'A2_part1_eq_Tinv', 5.7, 2.85, { fs: 20, w: 7.03, h: 1.5 });
  D.card(s, 5.7, 4.5, 7.03, 1.95);
  D.eq(s, 'A2_part1_eq_axxb', 5.7, 4.55, { fs: 20, w: 7.03, h: 0.8 });
  D.txt(s, ['**A**: motion of the hand. **B**: motion seen in the images.', '[[a|X]]: pose of the camera on the hand, unknown.'], { x: 5.95, y: 5.4, w: 6.55, h: 0.95, fontSize: 15.5, valign: 'middle', paraSpaceAfter: 4 });
  src(s, `${cites('tsai1989')}. Two motions: ${cites('opencv_handeye')}.`, 5.7, 6.6, 7.03);

  s = D.deep(
    'A2.G3',
    'Text right',
    'The camera example in Python',
    [
      '**pose** packs a rotation matrix and a position into one 4 × 4 matrix.',
      'The names follow the rule of A2.1: **base_T_cam** is the camera, seen from the base. In a product, the inner names must be equal.',
      'The first line of the output is the cup, seen from the base: 62 cm ahead, 5 cm to the left, 6 cm up.',
      'The second line goes there and back again. It tests the calculation. Whether the camera really hangs there must be measured.',
      'The last two lines test R: arrows of length one at right angles, and no mirror.',
    ],
    `CODE
The program runs as shown and needs only NumPy.

EXERCISES
1. Print base_T_cam @ np.array([0, 0, 0, 1]). It must be the place of the camera.
2. Swap two columns of R. The last assert stops the program. Why? (The determinant is −1, a mirror.)
   Now use R = diag(2, 0.5, 1). Its determinant is 1, but it stretches x and squeezes y. The first assert finds it. Both tests are needed.
3. Compute the cup as seen from a hand at (0.62, 0.05, 0.16) that points down.

In a real project use a library that knows poses (tf2 in ROS, spatialmath, pytransform3d) instead of writing these functions again.`,
  );
  D.code(s, rd('A2_part1_code_frames.py'), 0.6, 1.35, 7.1, 4.55, 13);
  D.card(s, 0.6, 6.0, 7.1, 0.72);
  D.txt(
    s,
    [
      { t: '[0.62 0.05 0.06 1.  ]', o: { fontFace: 'Courier New' } },
      { t: '[ 0.05 -0.12  0.74  1.  ]', o: { fontFace: 'Courier New' } },
    ],
    { x: 0.82, y: 6.0, w: 6.5, h: 0.72, fontSize: 14, valign: 'middle', paraSpaceAfter: 1 },
  );

  // ──────────────── G4
  s = D.deep(
    'A2.G4',
    'Text left',
    'The Denavit-Hartenberg table of a UR5e',
    [
      'This item computes the hand of a real arm from its data sheet, in two ways, and shows how to correct a wrong data sheet.',
      'Denavit and Hartenberg (1955) place the frames so that **four** numbers per joint are enough: turn by [[t|q]], move by **d** along the axis, move by **a** across it, twist by **α** to the next axis.',
      'Joints 2, 3 and 4 have parallel axes, so the arm folds like a ruler.',
      'Two versions are in use, “standard” and “modified”. Their tables look alike. This one is standard.',
    ],
    `DH TABLE
Nobody has to learn to derive such tables by heart. You should recognise one in a data sheet and know that there are two versions, which must not be mixed.

d and a are lengths along and across the joint axis. α is the angle between one joint axis and the next.

TEST: for 200 random postures, the hand position from these numbers and from the UR5e model of our simulator agree within 1.5 mm. The difference comes from rounded lengths in the simulator model.

Today many programs use a URDF file (ROS) or an MJCF file (MuJoCo) instead. There each joint has a full pose with six numbers, so nobody has to find the special frames.`,
  );
  D.table(
    s,
    [
      ['UR5e joint', 'd (m)', 'a (m)', 'α'],
      ['1  base', '0.1625', '0', '90°'],
      ['2  shoulder', '0', '−0.425', '0°'],
      ['3  elbow', '0', '−0.3922', '0°'],
      ['4  wrist 1', '0.1333', '0', '90°'],
      ['5  wrist 2', '0.0997', '0', '−90°'],
      ['6  wrist 3', '0.0996', '0', '0°'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.53, 1.5, 1.5, 1.5], fs: 16, rowH: 0.5, align: ['left', 'right', 'right', 'right'] },
  );
  D.card(s, 5.7, 5.05, 7.03, 1.3);
  D.eq(s, 'A2_part1_eq_dhrow', 5.7, 5.05, { fs: 21, w: 7.03, h: 1.3 });
  src(s, `Method: ${cites('denavit1955')}. Numbers: ${cites('ur_dh')}.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A2.G4',
    'Text right',
    'A complete UR5e in fifteen lines',
    [
      '**The table** is copied from the last slide. **link** builds one pose from one row. The loop multiplies six of them.',
      'The hand is at x = −0.52 m, y = −0.46 m, z = 0.30 m.',
      'Why negative? In the maker’s own frame x points **backwards**. The ROS driver turns it by 180°, so that x points forward.',
      'Change the table and you have a different robot. Nothing else in the program knows that this is a UR5e.',
    ],
    `CODE
The program runs as shown. Output: [-0.523 -0.456 0.297].

EXERCISE: replace the six angles by zeros. Result: x = −0.817, y = −0.233, z = 0.063. The arm lies stretched out horizontally. Check it with the table: 0.425 + 0.3922 = 0.817.

FOR READERS WHO TRAIN NETWORKS: this loop is a small network with six layers and one parameter per layer. Write it in PyTorch or JAX, and automatic differentiation gives you the derivative of the hand position with respect to the angles. This is the Jacobian (A2.G9).

The frame: in the ROS description of the arm, "base_link" follows the ROS rule (x forward), and "base" is the frame of the maker, turned by 180 degrees about z.`,
  );
  D.code(s, rd('A2_part1_code_forward_kinematics_ur5e.py'), 0.6, 1.35, 7.1, 4.75, 13.5);
  D.card(s, 0.6, 6.2, 7.1, 0.46);
  D.txt(s, [{ t: '[-0.523 -0.456  0.297]', o: { fontFace: 'Courier New' } }], { x: 0.82, y: 6.2, w: 6, h: 0.46, fontSize: 14, valign: 'middle' });
  src(s, `Two base frames: ${cites('ur_description')}.`, 7.95, 6.4, 4.78);

  s = D.deep(
    'A2.G4',
    'Text left',
    'Screw axes: no frames on the links needed',
    [
      'Put the arm in its zero posture. Write down the hand pose **M** and, for each joint, the line about which it turns: a direction [[t|a]] and any point o on the line.',
      'These numbers give the **screw axis** of the joint. Every rigid motion is a turn about a line with a shift along it, like a screw.',
      'The hand pose is the **product of exponentials**, one factor per joint. Only two frames are needed, base and hand.',
      '**Example, joint 2:** a = (0, −1, 0), 0.1625 m above the base. So S₂ = (0, −1, 0, 0.1625, 0, 0).',
    ],
    `PRODUCT OF EXPONENTIALS
All screw axes of the UR5e in the frame of the maker (a; −a × o):
1: (0, 0, 1; 0, 0, 0)
2: (0, −1, 0; 0.1625, 0, 0)
3: (0, −1, 0; 0.1625, 0, 0.425)
4: (0, −1, 0; 0.1625, 0, 0.8172)
5: (0, 0, −1; 0.1333, −0.8172, 0)
6: (0, −1, 0; 0.0628, 0, 0.8172)
M: position (−0.8172, −0.2329, 0.0628), rotation with the rows (1, 0, 0), (0, 0, −1), (0, 1, 0).

TEST: 200 random postures. The largest difference from the DH table is below 1e-14.

[S] is a 4 × 4 matrix: the cross-product matrix of a at the upper left, −a × o as the fourth column, zeros in the last row. Its exponential is a pose. A sliding joint has a = 0 and the direction of motion in the lower part.

WHY LIKE IT: no special placement of frames, no two versions, and the Jacobian follows directly. Modern Robotics builds on this formula from chapter 4 on.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.45);
  await D.fit(s, A + 'A2_part1_G4_joint_axes.png', 5.85, 1.42, 6.73, 3.3, 'UR5e in its zero posture with the six joint axes drawn as numbered lines');
  D.card(s, 5.7, 4.95, 7.03, 0.8);
  D.eq(s, 'A2_part1_eq_poe', 5.7, 4.95, { fs: 20, w: 7.03, h: 0.8 });
  D.card(s, 5.7, 5.87, 7.03, 0.78);
  D.eq(s, 'A2_part1_eq_screw', 5.7, 5.87, { fs: 14, w: 2.6, h: 0.78 });
  D.txt(s, 'a: direction of the axis. o: any point on it, in the base frame.', { x: 8.3, y: 5.87, w: 4.3, h: 0.78, fontSize: 14.5, valign: 'middle' });
  src(s, `${cites('brockett1984')}; ${cites('lynch2017')}, chapter 4.`, 0.6, 6.72, 6);

  s = D.deep(
    'A2.G4',
    'Text left',
    'Calibration: let measurements correct the model',
    [
      'Keep people out of reach. Drive the arm to many postures and measure the hand from outside, with a laser tracker or a camera.',
      'A second Jacobian says how the hand moves when a **parameter** p changes: a length, a twist, the zero position of a joint. Solve for the correction [[a|Δp]] by least squares, and repeat.',
      '**Simulated example.** We gave a UR5e hidden errors of up to 0.5 mm and 0.1° in all 24 numbers. After a fit to 40 noisy measurements the mean error at new places fell from 1.3 mm to 0.03 mm.',
      'Real arms also bend and warm up. The gain is smaller there.',
    ],
    `CALIBRATION
The simulation: true arm = table + random errors (lengths up to ±0.5 mm, angles up to ±0.1°). 40 random postures, position noise 0.05 mm. Eight Gauss-Newton steps with a pseudo-inverse. Test on 500 new postures: mean 1.34 to 0.03 mm, largest 2.39 to 0.07 mm. The code is in A2_part1_numbers.py.

NOT ALL PARAMETERS CAN BE SEEN. For two parallel axes, a shift along one can be replaced by a shift along the other. The pseudo-inverse leaves such combinations alone. Choosing good postures and a good set of parameters is the art of it, and Hollerbach and Wampler give the overview.

UR arms leave the factory with their own calibration file. The ROS driver can read it from the robot.

Ask: "Why do we measure 40 postures and not 8?" Eight would give 24 numbers for 24 unknowns, and the noise would go straight into the parameters.`,
  );
  s.addChart(
    pres.charts.BAR,
    [
      { name: 'Before', labels: ['Mean error', 'Largest error'], values: [1.34, 2.39] },
      { name: 'After the calibration', labels: ['Mean error', 'Largest error'], values: [0.03, 0.07] },
    ],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 3.6, barDir: 'col', chartColors: ['E4572E', '0B8A8F'], ...D.chartFonts, valAxisHidden: true, valGridLine: { style: 'none' }, showValue: true,
      dataLabelPosition: 'outEnd', dataLabelFormatCode: '0.00', dataLabelFontSize: 15, catAxisLabelFontSize: 15, valAxisMinVal: 0, valAxisMaxVal: 2.8, showLegend: true, legendPos: 'b', legendFontSize: 14,
      legendColor: X.INK, showTitle: true, title: 'Error at the hand in mm, 500 new postures (simulation)', titleFontSize: 15, titleColor: X.INK, barGapWidthPct: 70,
      altText: 'Bar chart: calibration reduces the mean error from 1.34 to 0.03 mm and the largest error from 2.39 to 0.07 mm', objectName: 'Error before and after calibration',
    },
  );
  D.card(s, 5.7, 5.1, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_calib', 5.7, 5.1, { fs: 21, w: 7.03, h: 1.25 });
  src(s, `Overview: ${cites('hollerbach1996')}. Simulation made for this course.`, 5.7, 6.5, 7.03);

  // ──────────────── G5
  s = D.deep(
    'A2.G5',
    'Text left',
    'The two-link arm in three formulas',
    [
      'This item gives you the formulas of the exercise, and shows how solvers for real arms work.',
      '**1** is the theorem of Pythagoras, **2** the law of cosines, **3** the direction of the target minus the angle inside the triangle.',
      '**Use atan2(y, x).** It looks at both signs and covers the full circle. The arctangent of y/x cannot tell front from back.',
      '**Check the cosine.** Above 1 the target is too far, below −1 too close. Exactly at the edge, rounding can give a value a tiny bit outside. Accept a difference of 10⁻¹² and set it to ±1. Otherwise math.acos stops with an error.',
      'q₂ with a plus and with a minus are the two elbows.',
    ],
    `FORMULAS
With the target (0.424, 0.490):
d² = 0.179776 + 0.240100 = 0.419876
cos q₂ = (0.419876 − 0.16 − 0.09) / (2 × 0.4 × 0.3) = 0.708, q₂ = ±45° (44.9° with the rounded target)
atan2(0.490, 0.424) = 49.1°
atan2(0.3 sin 45°, 0.4 + 0.3 cos 45°) = atan2(0.212, 0.612) = 19.1°
q₁ = 49.1 − 19.1 = 30.0° for q₂ = +45°, and 49.1 + 19.1 = 68.2° for q₂ = −45°.

For d smaller than |l₁ − l₂| the cosine falls below −1: too close to the shoulder.

ROUNDING AT THE EDGE: with the lengths of the exercise, 0.20 and 0.15 m, the point (0.05, 0) lies exactly on the inner edge. The computer gets −1.0000000000000002. Python's math.acos then raises a ValueError; NumPy returns "not a number". In code:
if abs(c2) > 1 + 1e-12: return None
q2 = ELBOW * acos(max(-1.0, min(1.0, c2)))

These are the lines in the function ik of the exercise.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.75);
  await D.fit(s, A + 'A2_part1_topic3_triangle.png', 5.8, 1.42, 6.83, 2.6, 'Triangle of shoulder, elbow and hand with the angles of the two joints');
  [['1', 'A2_part1_eq_ik1', 0.7], ['2', 'A2_part1_eq_ik2', 0.95], ['3', 'A2_part1_eq_ik3', 0.8]].reduce((y, r) => {
    D.card(s, 5.7, y, 7.03, r[2]);
    D.txt(s, r[0], { x: 5.88, y, w: 0.4, h: r[2], fontSize: 18, bold: true, color: X.T, valign: 'middle' });
    D.eq(s, r[1], 6.25, y, { fs: 18, w: 6.4, h: r[2] });
    return y + r[2] + 0.1;
  }, 4.22);

  s = D.deep(
    'A2.G5',
    'Title only',
    'Which arms have formulas?',
    null,
    `CLOSED FORMS
For a general six-joint arm the equations lead to a polynomial of degree 16, so there are at most 16 separate real solutions. Lynch and Park, section 6, name the original papers.

SEPARATE: in some singular poses the answers are not separate, and there are infinitely many. An example that we computed for the UR5e, wrist singularity, angles in degrees: (20, −95, 95, −90, 0, 0) and (20, −94.742, 97.296, −102.554, 0, 10) and every posture in between, and (20, −93.979, 99.054, −115.075, 0, 20). The hand is in the same place with the same direction in all of them; the difference is below 1e-15. Joint 6 turns, and joints 2, 3 and 4 follow.

PIEPER'S CONDITION (from the thesis of Donald Pieper, 1968): if three neighbouring joint axes meet in one point, the position of this point does not depend on the last three joints. Then position and orientation can be solved separately. The same works with three parallel axes, as in the UR arms.

IK-GEO writes the problem as a few small geometric subproblems, for example "turn a point about an axis until it reaches a circle". Arms with three neighbouring axes that intersect or are parallel are solved without any search. Other six-joint arms need a search over one angle, and the most general ones over two. When no exact answer exists, the method sometimes returns the one with the smallest error, but not for every arm.

SPHERICAL WRIST is the name only when the LAST three axes meet. Three other neighbouring axes that meet, for example the first three, also give formulas, but then no wrist turns about a point.

DESIGNING YOUR OWN ARM? Keep one of these properties. Otherwise you only have numerical solutions.

SEVEN JOINTS OR MORE: at an ordinary pose n joints leave n − 6 free numbers, so seven joints leave one. A common choice is the angle of the elbow around the line from shoulder to wrist. Fix the free numbers, and a problem with six joints is left. It has a formula only if the axes of the arm allow it.`,
  );
  H.rows(
    s,
    [
      ['Three neighbouring axes meet', 'This gives formulas. If they are the last three, it is a “spherical wrist”: solve for the point first, then for the direction.', X.T],
      ['Three neighbouring axes are parallel', 'As in the UR arms. Seen along these axes, it is our two-link arm. Both kinds have up to 8 separate answers.', X.S],
      ['Any other six-joint arm', 'No short formula in general. At most 16 separate answers. Programs search over one or two angles, or walk.', X.A],
      ['Seven joints or more', 'Usually infinitely many answers: with n joints, n − 6 numbers are free. Fix them, and six joints are left.', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    1.12,
    0.12,
    3.8,
    { f1: 18, f2: 16 },
  );
  D.txt(s, 'Extra full turns are not counted. Limits and collisions can remove answers. Some singular poses have infinitely many.', { x: 0.6, y: 6.2, w: 12.13, h: 0.35, fontSize: 15, color: X.G });
  src(s, `16 answers: ${cites('lynch2017')}, chapter 6. First three rows: ${cites('elias2025')}.`, 0.6, 6.6);

  s = D.deep(
    'A2.G5',
    'Text left',
    'Newton steps need a limit',
    [
      'Walking towards the target is the **Gauss-Newton** method: replace the arm by its straight-line approximation, solve, repeat.',
      'J⁺ is the **pseudo-inverse** of the Jacobian. It gives the smallest joint motion with the wanted effect.',
      'The approximation holds only nearby. In our example the [[a|full steps]] jump around and need 13 steps, with four needless turns of the elbow. If we ask for at most [[s|15 cm per step]], six are enough.',
      'Near the target the error shrinks very fast: 15 mm, then 0.4 mm, then below a micrometre.',
      '**A near start is no guarantee.** Near a singularity one step can turn a joint by 310°. Check limits and the change of every joint.',
    ],
    `NEWTON STEPS
Distances in mm.
Full steps: 705, 1,101, 375, 1,193, 465, 1,155, 541, 474, 582, 444, 285, 79, 6, 0.05, 0.0. At the end the joints stand at 393° and −1,364°. That is the posture 33° and 76° plus one extra turn of the shoulder and four of the elbow. On a real arm the cables and the stops do not allow this.
Asked for at most 15 cm per step: 705, 543, 406, 264, 116, 15, 0.4, 0.0.

The limit is applied to the wanted hand motion: if the arrow to the target is longer than 15 cm, it is shortened to 15 cm. The real motion of the hand is a little different, because the arm moves on curves: 183, 140, 146 and 155 mm in the first four steps. If the real motion must stay below a limit, compute the forward kinematics of the new angles and shorten the step until it fits. Readers who train networks know the two relatives: a learning rate and a trust region.

STARTING POINT: the present posture of the robot. This makes a nearby answer likely, but it is no guarantee. AN EXAMPLE with our arm, almost straight: the hand is 0.69999 m from the shoulder, angles −0.27° and 0.62°. The target is 10 mm closer, at 0.68999 m. The nearest answer is −8.39° and 19.61°. The first full step goes to −132.88° and 310.05°, and the hand is 1.29 m away from the target. The limit of 15 cm does not help, because we ask for only 10 mm. After 14 steps the calculation arrives with −1,071.6° and −19.6°: the other elbow, and three extra turns of the shoulder.

If the walk gets stuck, programs start again from a random posture, several times within a few milliseconds. Such an answer can lie anywhere.

SO CHECK EVERY ANSWER before a real arm gets it: forward kinematics, joint limits, the change of every joint against the present posture, and the whole way. If a check fails, the arm does not move.

FOR POSITION AND ORIENTATION the error has six numbers: three for the place and the rotation vector of A2.G2 for the direction. How to weigh millimetres against degrees is your choice.`,
  );
  H.lines(
    s,
    Array.from({ length: 15 }, (_, i) => String(i)),
    [
      ['Full steps', [705, 1101, 375, 1193, 465, 1155, 541, 474, 582, 444, 285, 79, 6, 0.05, 0], 'a'],
      ['At most 15 cm asked per step', [705, 543, 406, 264, 116, 15, 0.4, 0, 0, 0, 0, 0, 0, 0, 0], 's'],
    ],
    5.7,
    1.3,
    7.03,
    3.95,
    { xu: 2, xf: '0', x1: 14, lo: 0, hi: 1200, unit: 200, fmt: '#,##0', xt: 'Number of steps', title: 'Distance between hand and target (mm)', alt: 'Line chart: full Newton steps first jump between 375 and 1,193 mm and arrive after 13 steps, limited steps reach the target in six steps' },
  );
  D.card(s, 5.7, 5.4, 7.03, 1.15);
  D.eq(s, 'A2_part1_eq_iknum', 5.7, 5.4, { fs: 22, w: 7.03, h: 1.15 });

  s = D.deep(
    'A2.G5',
    'Title only',
    'Four ways to solve it, and when to use which',
    null,
    `SOLVERS
In a real project you will rarely write a solver yourself, but you have to choose one and understand its messages.

FORMULA: most robot controllers have their own formulas built in. Programs such as IKFast produce source code for a given arm.
STEPS: KDL is the default in the example configurations of MoveIt (December 2026). TRAC-IK adds a second method in parallel and handles joint limits better.
OPTIMISATION: several wishes with weights: "hand there, elbow away from the wall, stay balanced". Mink, for MuJoCo, is small and readable.
LEARNED: a network predicts joint angles, or it predicts the motion directly from images (D3). It is quick and gives no guarantee, so one or two steps of the second method often follow.

Always, whatever the method: put the answer into the forward kinematics and compare. This tests the last posture. Before a real arm moves, also check the joint limits, the change of every joint and the whole way.`,
  );
  D.table(
    s,
    [
      ['Method', 'Strong', 'Weak', 'Examples'],
      ['**Formula** for one type of arm', 'All answers, in microseconds', 'Only for arms with suitable axes', 'Robot controllers, IK-Geo'],
      ['**Steps** with the Jacobian', 'Any arm. Easy to program', 'One answer. May get stuck', 'KDL and TRAC-IK in MoveIt'],
      ['**Optimisation** of several wishes', 'Joint limits, obstacles, balance, two arms', 'Weights must be tuned. More computing', 'Mink, humanoid robots'],
      ['**Learned** by a network', 'Fast. Works directly from images', 'No guarantee. Check the result', 'Robot learning, module D3'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 3.2, 3.1, 2.63], fs: 16.5, rowH: [0.48, 0.92, 0.92, 0.92, 0.92] },
  );
  D.txt(s, '**Always:** put the angles back into the forward kinematics and compare. Then check limits and the way.', { x: 0.6, y: 5.75, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, `${cites('elias2025', 'moveit_kinematics', 'beeson2015', 'mink')}.`, 0.6, 6.5);

  // ──────────────── G6
  s = D.deep(
    'A2.G6',
    'Text left',
    'Null space: motions that the hand does not notice',
    [
      'How to use a spare joint: the Jacobian of a seven-joint arm has 7 columns and 6 rows. So there is always a joint motion that the hand does not feel, J q̇ = 0. These motions form the **null space** of J. Its size is 7 minus the rank of J.',
      'The formula has two parts. The first moves the hand. The second takes any wish [[t|z]], for example “elbow up”, and removes everything that would move the hand, because J(I − J⁺J) = 0.',
      'This is exact only for an instant. After each step the hand is a tiny bit off, so programs correct it in every cycle.',
    ],
    `NULL SPACE
WHAT THE FORMULA DOES NOT PROMISE. The first part gives the wanted hand speed v only if the arm can produce it, so away from singularities. The second part knows nothing about joint limits, obstacles or the reach: a wish may lead into a stop. A pose outside the reach stays outside. With the damped inverse of A2.G10 instead of J⁺, the second part moves the hand a little.

DRIFT: the animation is made of small steps, each followed by a correction of the hand. So the hand stays within 0.0014 mm. Without the correction the errors of the steps would add up.

I − J⁺J is a projection: applied twice, it gives the same as applied once. For six joints and an ordinary posture it is zero, and there is no freedom.

A USEFUL WISH: z = −k (q − q_middle) pulls every joint towards the middle of its range. Another one: the gradient of the distance to an obstacle, or of the manipulability (A2.G10).

RANGES in the animation, joints 1 to 7: 131, 34, 147, 5, 121, 23, 74 degrees.

THE SAME IDEA FOR TORQUES needs the masses of the arm (part 2): otherwise a null-space torque accelerates the hand although it does no work in the steady state.

Humanoids stack many such wishes, the most important one first. Control of the whole body of a humanoid ("hand still, keep the balance, look at the door") is a stack of such projections, or one optimisation with priorities.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.2, { fill: X.W });
  await D.fit(s, G + 'A2_part1_slide37_topic3_null.gif', 5.8, 1.35, 6.83, 4.2, 'Animation: a seven-joint Panda arm swings its elbow while the hand stands still');
  formula(s, 'A2_part1_eq_null', 'Left: move the hand. [[t|Violet]]: the second wish', 5.7, 5.65, 7.03, 0.95, { fs: 20, split: 3.8, size: 15.5 });
  src(s, `${cites('lynch2017')}, chapter 6. Franka Panda: ${cites('menagerie')}.`, 5.7, 6.7, 7.03);

  // ──────────────── G7
  s = D.deep(
    'A2.G7',
    'Text left',
    'Twenty-four conventions with one name',
    [
      'This item helps you to read Euler angles from another program, and shows what goes wrong near gimbal lock.',
      '**Which axes?** Three turns, no axis twice in a row: 3 × 2 × 2 = **12** sequences, such as x, y, z or z, y, z.',
      '**Fixed or moving?** The axes stand still or turn along: **24** conventions.',
      '**A bridge:** x, y, z about fixed axes is the same as z, y, x about moving axes. Only the reading order changes.',
    ],
    `CONVENTIONS
The left formula is the ROS reading: fixed axes, first roll about x, then pitch about y, then yaw about z. The first turn stands on the right, next to the vector. Read from left to right, the same product means: first yaw about z, then pitch about the new y, then roll about the newest x.

The right formula is the other picture in A2.7: moving axes x, y, z.

SciPy: 'xyz' (small letters) = fixed, 'XYZ' (capitals) = moving. 'xyz' with (a, b, c) equals 'ZYX' with (c, b, a).

Some robot makers use z, y, z, others z, y, x. The manual says which. A test with one simple turn (90 degrees in the first angle only) tells you a lot; a test with two angles tells you nearly everything.

FROM MATRIX TO ANGLES the solution is not unique: (roll, pitch, yaw) and (roll + 180°, 180° − pitch, yaw + 180°) are the same orientation.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.95);
  D.eq(s, 'A2_part1_eq_rpy', 5.7, 1.35, { fs: 19, w: 7.03, h: 0.95 });
  D.txt(s, 'About **fixed** axes, the first turn stands on the right.', { x: 5.7, y: 2.36, w: 7.03, h: 0.32, fontSize: 14.5, color: X.G });
  D.card(s, 5.7, 2.85, 7.03, 0.95);
  D.eq(s, 'A2_part1_eq_rpy2', 5.7, 2.85, { fs: 19, w: 7.03, h: 0.95 });
  D.txt(s, 'About **moving** axes, the first turn stands on the left.', { x: 5.7, y: 3.86, w: 7.03, h: 0.32, fontSize: 14.5, color: X.G });
  D.table(
    s,
    [
      ['All three angles equal to', '5°', '10°', '40°'],
      ['The two readings differ by', '0.8°', '3.0°', '44.9°'],
    ],
    { x: 5.7, y: 4.45, w: 7.03, colW: [3.43, 1.2, 1.2, 1.2], fs: 16, rowH: 0.55, align: ['left', 'right', 'right', 'right'] },
  );
  D.txt(s, 'Small angles hide the mistake. Test with large ones.', { x: 5.7, y: 5.7, w: 7.03, h: 0.35, fontSize: 16 });
  src(s, `Fixed axes in ROS: ${cites('rep103')}. Table computed for this course.`, 5.7, 6.3, 7.03);

  s = D.deep(
    'A2.G7',
    'Text left',
    'Near gimbal lock the angles must race',
    [
      'The matrix turns the rates of roll, pitch and yaw into the turning speed ω of the body, written in the fixed frame. Its determinant is [[a|cos θ]], with the pitch θ.',
      'At ±90° pitch the determinant is zero, and the matrix has no inverse. It is a singularity, as in a stretched arm.',
      '**In numbers:** the body turns gently at 10° per second about the missing axis. At 80° pitch, roll must change at 58° and yaw at 57° per second. At 89° both race at 573°.',
      'So: add up the measurements of a gyroscope with quaternions or matrices. Convert to angles only for the display.',
    ],
    `RATES
φ is roll, θ pitch, ψ yaw; ω is given in the fixed frame. The columns are the three axes of turning: the roll axis (already turned by yaw and pitch), the pitch axis (turned by yaw) and the fixed z axis. At θ = 90° the first and the third column are parallel, exactly as in the animation with the rings.

"About the missing axis" means: about the horizontal axis across the pitch axis. The chart ends at 85 degrees; at 89 degrees it would have to be five times as high. In the chart the yaw is 0 and the body turns about the fixed x axis. Solving the three equations gives: roll rate = 10°/s divided by cos θ, yaw rate = 10°/s times tan θ, pitch rate = 0.
Pitch 0, 45, 60, 80, 85, 89 degrees:
roll rate 10.0, 14.1, 20.0, 57.6, 114.7, 573.0 °/s
yaw rate 0.0, 10.0, 17.3, 56.7, 114.3, 572.9 °/s

A GYROSCOPE on the body reports ω in its own axes. For it the matrix looks different, but the determinant is cos θ as well, up to the sign. Do not put the three numbers of a gyroscope into the matrix of this slide without turning them into the fixed frame first.

THE GENERAL REASON: the space of rotations is closed in itself, like a sphere, and cannot be covered with three numbers without a singular place. The sphere has the same problem with longitude at the poles.`,
  );
  H.lines(
    s,
    Array.from({ length: 86 }, (_, i) => String(i)),
    [
      ['Roll rate', Array.from({ length: 86 }, (_, i) => +(10 / Math.cos((i * Math.PI) / 180)).toFixed(2)), RX],
      ['Yaw rate', Array.from({ length: 86 }, (_, i) => +(10 * Math.tan((i * Math.PI) / 180)).toFixed(2)), BZ],
    ],
    5.7,
    1.3,
    7.03,
    3.7,
    { xu: 15, xf: '0', x1: 90, lo: 0, hi: 120, unit: 20, xt: 'Pitch (degrees)', title: 'Rates (° per second) needed for a body turn of 10° per second', alt: 'Line chart: the needed roll rate grows from 10 and the needed yaw rate from 0 to about 115 degrees per second at 85 degrees of pitch' },
  );
  D.card(s, 5.7, 5.15, 7.03, 1.5);
  D.eq(s, 'A2_part1_eq_erate', 5.7, 5.15, { fs: 16, w: 7.03, h: 1.5 });

  // ──────────────── G8
  s = D.deep(
    'A2.G8',
    'Text left',
    'Calculating with quaternions',
    [
      'This item has the few formulas for quaternions, and shows what a neural network should output instead.',
      'A quaternion has a number [[a|w]] and a vector [[t|v]]. The **product** chains two rotations, like a matrix product.',
      'To turn a point, write it as (0, p) and multiply from both sides. The part of p along the axis stays. For the part across, the half angles combine to the whole angle (last line). That is why **half** the angle is stored.',
      '**q and −q are the same rotation:** both minus signs cancel. Every rotation has two quaternions.',
    ],
    `QUATERNION ALGEBRA
q* is the conjugate: the vector part with the opposite sign. For a unit quaternion it is the inverse, the turn back.

DOUBLE COVER: the unit quaternions form a sphere in four dimensions. Opposite points on it are the same rotation. Walk from q to −q on the sphere and the body has turned once completely (360 degrees).

LENGTH: after many products divide by the length. It is the cheap version of the repair in A2.G2.

COMPARE two quaternions with |q₁ · q₂|, never with q₁ − q₂. The angle between the two rotations is 2 arccos |q₁ · q₂|.

WHY HALF THE ANGLE: a single product q (0, p) usually has a number part, so it is no point of space yet. Only the second factor q* brings it back. With c = cos(θ/2) and s = sin(θ/2), the part of p along n is multiplied by c² + s² = 1 and stays. The part across n is multiplied by c² − s² = cos θ, and 2 c s = sin θ times (n × p) is added. This is Rodrigues' formula of A2.G2.

Turning many points with one rotation is cheaper with the matrix. Convert once and use it.

Best explanation for the eye: the interactive lessons of Sanderson and Eater.`,
  );
  [
    ['Axis and angle', 'A2_part1_eq_quat', 19],
    ['Product', 'A2_part1_eq_qprod', 16],
    ['Turning the point p to p′', 'A2_part1_eq_qrot', 19],
    ['For p across the axis', 'A2_part1_eq_qhalf', 13],
  ].forEach((q, i) => {
    const y = 1.35 + i * 1.2;
    D.card(s, 5.7, y, 7.03, 1.1);
    D.txt(s, q[0], { x: 5.9, y: y + 0.06, w: 6.6, h: 0.28, fontSize: 14, color: X.G });
    D.eq(s, q[1], 5.7, y + 0.33, { fs: q[2], w: 7.03, h: 0.74 });
  });
  src(s, `Interactive lessons: ${cites('sanderson_eater')}.`, 5.7, 6.2, 7.03);

  s = D.deep(
    'A2.G8',
    'Text left',
    'Slerp, and the sign that must be checked',
    [
      'Unit quaternions lie on a sphere. **Slerp** walks along the great circle from q₀ to q₁ at constant speed. s runs from 0 to 1, and Ω is the angle between the two on the sphere, half of the turning angle.',
      '**The sign.** q₁ and −q₁ are the same orientation, but two different points on the sphere. If q₀ · q₁ is negative, change the sign of one of them first.',
      'In our example the short way is [[s|106°]]. With the wrong sign the body turns [[a|254°]] the other way round.',
      'For Ω close to zero, sin Ω is almost zero, too. Then take (1 − s) q₀ + s q₁ and divide the result by its length.',
    ],
    `SLERP
Start: level. End: roll 150, pitch 80, yaw 100 degrees. Short way 105.8 degrees, long way 254.2 degrees. Together 360.

PATHS THROUGH SEVERAL ORIENTATIONS: slerp from point to point makes corners in the turning speed. Shoemake's paper from 1985 also describes smooth curves. In SciPy: Slerp for the simple case, RotationSpline for a smooth one.

POSITION AND ORIENTATION TOGETHER: move the position on a straight line and the orientation with slerp. Or use the screw motion of A2.G4, which couples both. Both are correct, and the hand travels on different paths.`,
  );
  await D.fit(s, G + 'A2_part1_topic7_halfway.gif', 5.7, 1.35, 7.03, 3.65, 'Animation: averaging angles makes a detour, slerp takes the shortest way at a steady speed');
  D.card(s, 5.7, 5.15, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_slerp', 5.7, 5.15, { fs: 18, w: 7.03, h: 1.25 });
  src(s, `${cites('shoemake1985')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A2.G8',
    'Text left',
    'Why networks dislike angles and quaternions',
    [
      'A thing turns once about z, evenly. The chart shows what a network would have to output.',
      'The [[a|yaw]] jumps from 180° to −180°. The [[t|quaternion]] jumps, too, when we keep w positive to make it unique. Two nearly equal orientations get very different numbers. The output of a network changes continuously, so near the jump it must be wrong.',
      'The first [[s|matrix column]] has no jump.',
      'Zhou and others showed that this is a law: with **four or fewer** numbers, every description of 3D rotations has a jump somewhere. With **five or six** it can be avoided.',
    ],
    `JUMPS
The curves: yaw divided by 180 degrees; the z component of the quaternion with w ≥ 0, sin(θ/2) and after 180 degrees −|sin(θ/2)|; the first number of the matrix, cos θ.

THE RULE w ≥ 0 is not complete. For w > 0 one of the two quaternions is left. For w = 0, a half turn, both have w = 0: (0, 1, 0, 0) and (0, −1, 0, 0) are the same half turn about x. So a second rule is needed there, for example: the first number that is not zero is positive.

"Unique" is needed, because a training example must say one thing. Without the rule w ≥ 0 the same orientation could appear with two opposite labels, which is worse.

THE MATHEMATICS: the space of rotations cannot be placed into four-dimensional space without a cut. In five dimensions it can.

HOW BAD IS IT? A network can come close to a jump with a very steep piece, but it can never be right on both sides at once.

THE SIZE OF THE EFFECT depends on the task. If all orientations in the data lie within a small region, away from the jump, quaternions and rotation vectors work well.

LOSS FUNCTIONS have the same problem: compare rotations by their angle (A2.G2) or by the difference of the matrices, and never by the difference of Euler angles.`,
  );
  {
    const N = 73,
      deg = Array.from({ length: N }, (_, i) => i * 5),
      r = (v) => +v.toFixed(4),
      rad = (d) => (d * Math.PI) / 180;
    // two points at 180 degrees, so that the jump is drawn as a vertical line
    const xs = [...deg.slice(0, 37), 180.01, ...deg.slice(37)];
    H.lines(
      s,
      xs.map(String),
      [
        ['Yaw divided by 180°', xs.map((d) => r(d <= 180 ? d / 180 : (d - 360) / 180)), 'a'],
        ['Quaternion, number z', xs.map((d) => r(d <= 180 ? Math.sin(rad(d / 2)) : -Math.sin(rad(d / 2)))), 't'],
        ['Matrix, first number', xs.map((d) => r(Math.cos(rad(d)))), 's'],
      ],
      5.7,
      1.3,
      7.03,
      4.9,
      { xu: 90, xf: '0', x1: 360, lo: -1, hi: 1, unit: 0.5, fmt: '0.0', xt: 'How far the thing has turned about z (degrees)', title: 'One full turn, written in three ways', alt: 'Line chart: yaw and quaternion jump at 180 degrees, the first number of the matrix changes smoothly' },
    );
  }
  src(s, `${cites('zhou2019')}. Curves computed for this course.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'A2.G8',
    'Text left',
    'Six numbers, repaired into a rotation',
    [
      'The network outputs two arrows **a** and **b**, six free numbers. Nothing forces them to have length 1 or to stand at right angles.',
      'The program repairs them. Make a one unit long. Take away from b everything that points along a, and make the rest one unit long. The cross product gives the third arrow.',
      'This is the **Gram-Schmidt** method. It has no jump, as long as a and b do not lie on one line.',
      '**Alternative:** output all nine numbers and take the closest rotation (A2.G2). It treats the three columns alike.',
    ],
    `SIX NUMBERS
Zhou and others use the first two columns of the matrix. Many robot policies follow them: the published code of Diffusion Policy (December 2026) has the setting "rotation_6d" for its data sets. It is used when the actions are absolute poses (abs_action = True). For relative actions the code ignores it and keeps axis and angle.

Watch out for a convention again: some programs flatten the two columns, others the two first rows. Compare a known rotation before you load data of others.

Levinson and others compare the nine-number version with the closest rotation (they call it SVD orthogonalisation) and find it a good choice for many tasks.

IN TRAINING: put the repair into the network, before the loss. Then the gradient flows through it.

Back to the use in this course: D2 (data collection) and D3 (policies).`,
  );
  await fig(s, A + 'A2_part1_G8_six_numbers.png', 'Three steps: two free arrows a and b; both repaired to length one at right angles; the third arrow from the cross product');
  D.card(s, 5.7, 4.85, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_sixd', 5.7, 4.85, { fs: 16, w: 7.03, h: 1.25 });
  src(s, `${cites('zhou2019', 'levinson2020', 'chi2023', 'diffusion_policy_code')}.`, 5.7, 6.25, 7.03);

  // ──────────────── G9
  s = D.deep(
    'A2.G9',
    'Text left',
    'Two joints: derive the Jacobian yourself',
    [
      'This item takes the Jacobian from two joints to any arm, and explains how speeds and forces change between frames.',
      'Take the formula of the forward kinematics and differentiate it with respect to each angle. The first column belongs to [[t|q₁]], the second to [[a|q₂]].',
      'The **determinant** is l₁ l₂ sin q₂. The shoulder angle does not appear: turning the whole picture cannot change how well the arm moves. It is zero for q₂ = 0° (straight) and 180° (folded).',
      'The inverse answers our question from A2.8: straight down at 0.10 m/s. In degrees per second: −20 and +33.',
    ],
    `DERIVATION
x = l₁ cos q₁ + l₂ cos(q₁ + q₂), y = l₁ sin q₁ + l₂ sin(q₁ + q₂).
∂x/∂q₁ = −l₁ sin q₁ − l₂ sin(q₁ + q₂) = −y = −0.490. ∂y/∂q₁ = x = 0.424.
∂x/∂q₂ = −l₂ sin(q₁ + q₂) = −0.290. ∂y/∂q₂ = l₂ cos(q₁ + q₂) = 0.078.

det J = 0.4 × 0.3 × sin 45° = 0.0849.
J⁻¹ (0, −0.10) = 1/0.0849 × ((0.078, 0.290), (−0.424, −0.490)) (0, −0.10) = (−0.342, 0.577) rad/s.

Controlling the hand in this way was proposed by Whitney in 1969, under the name "resolved motion rate control".

THREE WAYS TO GET J IN PRACTICE: by hand (two joints), by axis and lever (next slide), by automatic differentiation: jax.jacobian(fk)(q).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.6);
  D.eq(s, 'A2_part1_eq_jform', 5.7, 1.35, { fs: 19, w: 7.03, h: 1.6 });
  D.card(s, 5.7, 3.1, 7.03, 1.5);
  D.eq(s, 'A2_part1_eq_jnum', 5.7, 3.1, { fs: 20, w: 7.03, h: 1.5 });
  D.card(s, 5.7, 4.75, 7.03, 1.5);
  D.eq(s, 'A2_part1_eq_jsolve', 5.7, 4.75, { fs: 20, w: 7.03, h: 1.5 });
  src(s, `Steering the hand with J: ${cites('whitney1969')}.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'A2.G9',
    'Text left',
    'Any arm: axis times lever',
    [
      'For six joints there is an easier way than derivatives. Each column follows from the geometry.',
      'Joint i turns about the axis [[t|a]] through the point o. The hand is at p. The **lever** is r = p − o.',
      'The hand turns with [[t|a]], and it moves with [[a|a × r]]: at right angles to the axis and to the lever, faster with a longer lever.',
      'Axes and points come from the forward kinematics, so J costs almost nothing extra. A sliding joint has the column (0, a).',
    ],
    `GEOMETRIC JACOBIAN
The upper three rows are the turning speed, the lower three the speed of the hand point, both in the base frame. Many programs put the speed on top. Another convention: look it up.

For a 6-joint arm J is 6 × 6. For the Panda it is 6 × 7.

GEOMETRIC AND ANALYTIC: this is the geometric Jacobian, with the turning speed ω. If you differentiate roll, pitch and yaw instead, you get the analytic Jacobian, which contains the matrix of A2.G7 and fails in gimbal lock. Prefer the geometric one.

CHECK in code: move one joint by a millionth of a radian, compute the hand again, divide the difference by this angle. This test finds nearly every mistake.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.0);
  await D.fit(s, A + 'A2_part1_G9_axis_and_lever.png', 5.85, 1.42, 6.73, 3.85, 'UR5e arm with the axis of one joint, the lever from the joint to the hand and the resulting speed of the hand');
  formula(s, 'A2_part1_eq_jcol', ['Top: how the hand turns', 'Bottom: how the hand moves'], 5.7, 5.5, 7.03, 1.1, { fs: 18, split: 3.9, size: 15.5 });
  src(s, `${cites('lynch2017')}, chapter 5. Test with the UR5e model.`, 5.7, 6.68, 7.03);

  s = D.deep(
    'A2.G9',
    'Text left',
    'Twists and wrenches change frames together',
    [
      'A **twist** is turning speed ω and speed v together. A **wrench** is moment m and force f.',
      '**Which point has the speed v?** The last slide used the hand: (ω, ṗ). The **space twist** (index s) uses the point of the body that is at the base origin. The **body twist** (index b) uses the hand and its axes. So one arm has three Jacobians. Never mix them.',
      'The 6 × 6 **adjoint** matrix of the pose (R, t) leads from b to s. A wrench goes the other way with its transpose. The power stays the same.',
    ],
    `TWISTS AND WRENCHES
T = (R, t) is the pose of frame B, seen from A. For the hand of an arm: A is the base (s, space), B is the hand (b, body), and t = p is the place of the hand.

FROM THE LAST SLIDE TO THIS ONE: the geometric Jacobian gives (ω, ṗ), the speed of the hand point in base axes. The space twist is (ω, ṗ − ω × p), the body twist (Rᵀω, Rᵀṗ). If you put the numbers of the geometric Jacobian directly into the adjoint, the result is wrong. Checked with random numbers.

POWER: V_Aᵀ F_A = V_Bᵀ F_B. Insert V_A = Ad_T V_B and you get F_B = Ad_Tᵀ F_A. Checked with random numbers.

WHAT IS v? In a space twist, v is the speed of the point of the (extended) body that is just at the origin of the base. This surprises everybody once. The column of A2.G9 with a × (p − o) becomes the space version for p = 0: −a × o, the screw axis of A2.G4.

EXAMPLE FROM PRACTICE: a force sensor sits 10 cm behind the tip of a tool. A push of 10 N across the tip shows as 10 N and a moment of 1 Nm at the sensor. The adjoint does this for all six numbers at once.

ORDER: Modern Robotics writes (ω, v). Many programs write (v, ω). Pinocchio and MuJoCo functions differ here, too. Look it up.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_twists', 5.7, 1.35, { fs: 16, w: 7.03, h: 1.25 });
  D.card(s, 5.7, 2.72, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_twist', 5.7, 2.72, { fs: 16, w: 7.03, h: 1.25 });
  D.card(s, 5.7, 4.09, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_wrench', 5.7, 4.09, { fs: 15, w: 7.03, h: 1.25 });
  D.card(s, 5.7, 5.46, 7.03, 1.0);
  D.txt(s, '**Example.** A force sensor sits 10 cm behind the tip of a tool. 10 N across the tip give 10 N and 1 Nm at the sensor.', { x: 5.95, y: 5.46, w: 6.55, h: 1.0, fontSize: 15.5, valign: 'middle' });
  src(s, `${cites('lynch2017')}, chapters 3 and 5.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A2.G9',
    'Text top',
    'If you know neural networks, you know this matrix',
    ['An arm is like a very small network: one parameter per layer, and the output is a place in the room. Forces travel back through it like errors.'],
    `LINK TO NEURAL NETWORKS
ROW 3: e is the arrow from the hand to the target. Half the squared distance has the gradient −Jᵀe, and gradient descent walks against it: Δq = α Jᵀ e. It is a known method for inverse kinematics ("Jacobian transpose"). It is slow and robust, because it needs no inverse. The walk of A2.G5 uses another step, Δq = J⁺ e. That is the Gauss-Newton method. The two steps usually point in different directions.

ROW 2: the force of the hand travels back to the motors in the same way as an error travels back to the weights: multiply by the transposed matrices, last layer first.

ROW 4: in a singular posture there is a direction of error with Jᵀe = 0. Example: the arm lies straight along x. If the target is 10 cm further out, or 10 cm closer, the gradient is zero and the method stands still, although bending the arm would reach the closer target. If the target is 10 cm to the side, the gradient is (−0.07, −0.03). The step goes the other way, along Jᵀe = (0.07, 0.03), so both joints turn towards the target. So a singular posture stops only some errors.

EXERCISE: write the two-link arm in PyTorch, use Adam on the two angles, reach a target. About fifteen lines.`,
  );
  D.card(s, 0.6, 2.35, 12.13, 1.35);
  [['q₁', X.T], ['link 1', X.INK], ['q₂', X.A], ['link 2', X.S], ['hand', X.P]].forEach((b, i) => {
    const x = 0.95 + i * 2.1;
    H.box(s, b[0], null, x, 2.67, 1.3, 0.7, b[1], { fs: 18 });
    if (i < 4) {
      D.line(s, x + 1.35, 2.87, x + 2.05, 2.87, { arrow: true, w: 2.5, color: X.INK });
      D.line(s, x + 2.05, 3.19, x + 1.35, 3.19, { arrow: true, w: 2.5, color: X.A, dash: 'dash' });
    }
  });
  D.txt(s, 'positions →', { x: 10.8, y: 2.7, w: 1.85, h: 0.32, fontSize: 14.5, bold: true, color: X.INK, valign: 'middle' });
  D.txt(s, '← forces, errors', { x: 10.8, y: 3.03, w: 1.85, h: 0.32, fontSize: 14.5, bold: true, color: X.A, valign: 'middle' });
  D.table(
    s,
    [
      ['In the arm', 'In a neural network'],
      ['Jacobian: how one joint moves the hand', 'Derivative of the output with respect to a parameter'],
      ['J transposed: from hand force to torques', 'Backpropagation: from the output back'],
      ['Inverse kinematics with small steps Δq = α Jᵀe', 'Training by gradient descent'],
      ['Singularity: an error in the lost direction moves no joint', 'Zero gradient: an error that changes no weight'],
    ],
    { x: 0.6, y: 3.95, w: 12.13, colW: [6.2, 5.93], fs: 16.5, rowH: [0.46, 0.55, 0.55, 0.55, 0.55] },
  );

  // ──────────────── G10
  s = D.deep(
    'A2.G10',
    'Text left',
    'Singular values measure the ellipse',
    [
      'This item puts numbers on “easy”, “hard” and “stuck”, and shows how a controller stays calm near a singularity.',
      'The **singular value decomposition** of J gives the ellipse directly: the columns of U are its axes, the singular values σ their half lengths, for q̇₁² + q̇₂² ≤ 1.',
      '**Manipulability** w is the product of all σ, the size of the ellipse. For our arm w = l₁ l₂ |sin q₂|: largest at 90°. The roundest ellipse is at 135°.',
      'The **smallest σ** warns of a singularity. In the table it is 0.23 in an ordinary posture and zero in the three stuck ones.',
    ],
    `SINGULAR VALUES
Two-link arm, half axes in m/s at 1 rad/s: elbow 28°: 0.74 and 0.08; 90°: 0.54 and 0.22; 135°: 0.30 and 0.28. Products: 0.056, 0.120, 0.085.

UR5e, all six singular values in the ordinary posture: 1.84, 1.46, 1.00, 0.40, 0.31, 0.23.

CAUTION WITH UNITS: the six numbers mix metres and radians. In millimetres the values would be different, and so would the "worst" direction. Compare only postures of the same robot, with the same units and the same hand point. Or look at the three speed rows alone: 0.69, 0.49, 0.30 m/s for the ordinary posture.

A look at the speed rows alone can also miss a singularity. In the wrist singularity their values are 0.76, 0.51, 0.25, so the hand point can move everywhere. The three turning rows alone have full rank, too. Only all six rows together show the loss: the hand cannot go sideways without turning, and some mixtures of moving and turning are impossible.`,
  );
  await fig(s, G + 'A2_part1_slide44_topic8_ellipse.gif', 'Animation: the ellipse of hand speeds changes with the posture of a two-link arm');
  D.card(s, 5.7, 5.07, 7.03, 0.75);
  D.eq(s, 'A2_part1_eq_svd', 5.7, 5.07, { fs: 17, w: 7.03, h: 0.75 });
  D.table(
    s,
    [
      ['UR5e posture', 'Smallest σ'],
      ['Ordinary', '**0.23**'],
      ['Elbow, wrist or shoulder singularity', '**0**'],
    ],
    { x: 5.7, y: 5.88, w: 7.03, colW: [5.03, 2.0], fs: 14, rowH: 0.3, align: ['left', 'right'] },
  );
  src(s, `${cites('yoshikawa1985')}. The UR5e values mix metres and radians.`, 0.6, 6.55, 4.75);

  s = D.deep(
    'A2.G10',
    'Text left',
    'Why forces use the transpose',
    [
      'Imagine a tiny joint motion δq. The torques do the work τᵀδq, the hand the work Fᵀδx. For the part of the torques that belongs to F, both are equal for **every** δq. So τ = JᵀF.',
      'Weight, acceleration and friction of the arm need extra torques (part 2).',
      'If the torques share a budget T, the half axes of the **force ellipse** are T/σ, in the same directions. The long axis of one is the short axis of the other.',
      'In a singularity σ = 0: along this direction the structure carries the force, and the motors feel nothing.',
    ],
    `DERIVATION (principle of virtual work)
τᵀ δq = Fᵀ δx = Fᵀ J δq for every δq, so τᵀ = Fᵀ J, and τ = Jᵀ F.

WHY ONLY A PART OF THE TORQUE? Motors that lift or accelerate the arm itself also do work, and it is stored in the height and the speed of the links. An arm that swings through empty air needs torque although F = 0. The full equation, with mass, weight and friction, is in part 2.

F is the force that the hand exerts on its surroundings. If the force ON the hand is given, the holding torque is τ = −JᵀF.

THE ELLIPSE: a shared budget, τ₁² + τ₂² ≤ T², means Fᵀ J Jᵀ F ≤ T². The matrix J Jᵀ has the eigenvectors U and the eigenvalues σ². So the half axes are T/σ. Only for T = 1 Nm the numbers are 1/σ.

NUMBERS for the picture, T = 10 Nm, elbow 28°: σ = 0.739 and 0.0762, so 10/0.739 = 13.5 N and 10/0.0762 = 131 N. The direction of the 131 N is 2.5 degrees away from the line shoulder-hand; exactly on the line it is 121 N.

FEELING A PUSH: F = (Jᵀ)⁻¹ τ. Near a singularity the inverse is large, so a small torque error becomes a big force error. A push along an exactly straight arm is invisible in the torques.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'A2_part1_eq_work', 5.7, 1.35, { fs: 18, w: 7.03, h: 1.25 });
  await D.fit(s, A + 'A2_part1_topic8_speed_and_force.png', 5.7, 2.75, 7.03, 2.7, 'Speed and force ellipses of a two-link arm, bent and nearly straight; the long axes are at right angles');
  D.txt(s, 'Yellow: speeds, both joints share 1 radian per second. [[t|Violet]]: forces, both motors share 10 Nm.', { x: 5.7, y: 5.55, w: 7.03, h: 0.6, fontSize: 15 });
  src(s, `${cites('lynch2017')}, chapter 5.`, 5.7, 6.3, 7.03);

  s = D.deep(
    'A2.G10',
    'Text left',
    'Damping keeps the joints calm',
    [
      'Near a singularity the exact answer divides by a tiny σ. **Damped least squares** follows the command as well as possible **and** keeps the joint speeds small. The number [[a|λ²]] says how much small speeds count.',
      'Each 1/σ becomes σ/(σ² + λ²). Far away this changes little. Near the edge it goes to zero instead of infinity.',
      '**Example:** our arm (0.40 and 0.30 m) with [[a|λ = 0.05]]. The hand moves outwards at 10 cm/s. Exact, 0.5 mm before the edge: 438° per second. Damped: never more than 53°.',
      'What you give up is speed: 8 mm before the edge the hand reaches only half of the wanted speed.',
    ],
    `DAMPED LEAST SQUARES
Two-link arm, hand commanded outwards at 0.10 m/s, λ = 0.05.
distance to the edge (mm): 128, 64, 32, 16, 8, 4, 2, 1, 0.5
exact elbow speed (°/s): 29, 40, 55, 78, 110, 155, 219, 310, 438
damped elbow speed (°/s): 27, 35, 43, 50, 53, 49, 41, 32, 24
speed of the hand with damping: 93, 88, 78, 65, 48, 32, 19, 10, 5 percent
In the chart every step to the right halves the distance (a logarithmic axis). At the edge itself the exact solution does not exist.

Even 128 mm before the edge the hand is 7% too slow, and with the elbow at 90° the slow direction still loses about 5%. The hand is exact only when the damping is switched off. Good programs switch the damping on only near singularities: λ depends on the smallest singular value.

It minimises |J q̇ − v|² + λ² |q̇|². Readers who know statistics will recognise ridge regression: the same formula, for the same reason.

Nakamura and Hanafusa, and independently Wampler, published it in 1986. Buss gives a free and readable introduction.`,
  );
  {
    const L = ['128', '64', '32', '16', '8', '4', '2', '1', '0.5'];
    s.addChart(
      pres.charts.LINE,
      [
        { name: 'Exact', labels: L, values: [29, 40, 55, 78, 110, 155, 219, 310, 438] },
        { name: 'With damping', labels: L, values: [27, 35, 43, 50, 53, 49, 41, 32, 24] },
        { name: 'Limit of a UR5e joint', labels: L, values: L.map(() => 180) },
      ],
      {
        x: 5.7, y: 1.3, w: 7.03, h: 4.0, chartColors: ['E4572E', '0B8A8F', '5F6E7B'], lineSize: 3, lineDataSymbolSize: 7, ...D.chartFonts, catAxisLabelFontSize: 13, valAxisLabelFontSize: 13, valAxisMinVal: 0,
        valAxisMaxVal: 500, valAxisMajorUnit: 100, showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK, showCatAxisTitle: true, catAxisTitle: 'Distance to the fully stretched arm (mm), halved at every step', catAxisTitleFontSize: 13,
        catAxisTitleColor: X.G, showTitle: true, title: 'Speed of the elbow (degrees per second)', titleFontSize: 15, titleColor: X.INK, objectName: 'Speed of the elbow',
        altText: 'Line chart: the exact elbow speed grows to 438 degrees per second half a millimetre before the edge, the damped speed stays below 53',
      },
    );
  }
  D.card(s, 5.7, 5.45, 7.03, 1.05);
  D.eq(s, 'A2_part1_eq_dls', 5.7, 5.45, { fs: 21, w: 4.3, h: 1.05 });
  D.eq(s, 'A2_part1_eq_dlsgain', 10.05, 5.45, { fs: 16, w: 2.6, h: 1.05 });
  src(s, `${cites('nakamura1986', 'wampler1986', 'buss2009')}. Limit: ${cites('ur5e_data')}.`, 5.7, 6.6, 7.03);

  await D.save(path.join(__dirname, '../decks/A2_1_Where_Is_the_Hand.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
