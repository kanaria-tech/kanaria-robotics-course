// C1 part 1: topics C1.2 and C1.3, exercise, summary, words, sources
module.exports = async (H, U) => {
  const { D, pres, X, A, G, S, md, src, opener, fig, cap, cites, HX } = H;
  const { shell, pieces, key, cases, node, pill, arr } = U;
  let s;
  // ════════════════ C1.2
  D.section('C1.2 Frames, robot description, RViz', 'C1.2');

  s = opener(
    'C1.2',
    'Where is what, and when?',
    ['“The box is one metre in front.” In front of whom? A place needs the point from which it is measured. On a moving robot it also needs a time.'],
    `About ${U.MIN.T2} minutes`,
    `Transition slide (1 min).
The small robot drives in a circle. Two frames travel with it: base_link in the middle of the robot, and laser_link where the laser sits. The third frame, map, stays where it is.

Students know frames from A2: a point has different numbers in different frames, and a transform changes one into the other. We do not calculate them again by hand. ROS 2 does it for us. New are two questions: who tells ROS 2 where the frames are, and WHEN were they there?

Ask: "The laser sees a box at 1 metre. The robot turns. Does the box get new numbers?" In laser_link yes, in map no.`,
  );
  await D.fit(s, G + 'C1_part1_slide22_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a small robot drives in a circle; its frames base_link and laser_link move with it, the frame map stays');

  s = D.slide(
    'Text left',
    'One box, three answers',
    [
      'The laser measures from itself. In its frame **laser_link** the box is at x 2.08, y 0.43 (metres).',
      'The laser sits 10 cm in front of the middle of the robot, **base_link**. From there it is x 2.18.',
      'The robot stands at x 0.70, y 0.55 and is turned by 20°. Turn the numbers by 20°, then add this place: in the frame **map** the box is at x 2.60, y 1.70.',
      'Only the last answer stays the same while the robot drives. So every measurement needs the name of its frame.',
    ],
    `THREE FRAMES (4 min)
The numbers in the text belong to the first picture of the animation. Let it run: the first two answers change all the time, the third does not. A map must be drawn in the third frame.

The formula is the chain from A2.1: two transforms in a row. Read it from right to left: from the laser to the robot, then from the robot to the map. Neighbouring names must match: laser with laser, base with base.

Ask: "Which of the two transforms is measured once with a ruler, and which one 50 times per second?" The mounting is fixed. The place of the robot changes.

DEMONSTRATION: put a bag in the middle of the room. Ask three students: "Where is the bag, seen from you?" Three answers, one bag. Then: "Where is it for the people who built this room?" For that you need a corner of the room as the origin. This is the frame map.

CHECK BY HAND, for those who like it: robot at (0.70, 0.55), turned by 20 degrees, box at (2.18, 0.43) from its middle. Turned by 20 degrees: x = 2.18 · 0.940 − 0.43 · 0.342 = 1.90 and y = 2.18 · 0.342 + 0.43 · 0.940 = 1.15. Plus the place of the robot: (2.60, 1.70).`,
  );
  await fig(s, G + 'C1_part1_topic2_three_answers.gif', 'Animation: a robot moves and turns near a box; the coordinates of the box in the frames laser_link, base_link and map are shown; only the last ones stay the same');
  D.card(s, 5.7, 5.1, 7.03, 1.5);
  D.eq(s, 'C1_part1_eq_chain', 5.95, 5.15, { fs: 21, w: 6.5, h: 0.8 });
  D.txt(s, 'p: the numbers of the box. T, a transform: turn and shift. Read from right to left: **from the laser to the robot, then to the map.**', { x: 5.95, y: 5.95, w: 6.55, h: 0.55, fontSize: 16, align: 'center', valign: 'middle' });
  D.deeper(s, 'C1.G6', 'tf2 in detail');

  s = D.slide(
    'Title only',
    'The frames of a robot form a tree',
    null,
    `THE TREE (2 min)
Every arrow says: where is the child, seen from the parent? The frame at the top, here map, has no parent. Every other frame has exactly one, and there are no circles. So there is exactly one way between any two frames of the tree.

Follow the way from map to laser_link with a finger: map, odom, base_link, laser_link. Three transforms, multiplied, give the answer. The part of ROS 2 that keeps the tree and does this calculation is called tf2 ("transform, second version").

WHAT IS odom? The place where the robot started, as the wheels remember it. Why it stands between map and base_link is the subject of the slide after next.

Ask: "The arrow from odom to base_link is missing. Which questions can still be answered?" Laser to camera: yes. Laser to map: no. The tree is in two pieces, and tf2 reports that the two frames are not part of the same tree.

SEE THE TREE OF A RUNNING ROBOT: ros2 run tf2_tools view_frames makes a PDF file. It is the first thing to do with an unknown robot.`,
  );
  {
    const B = (t, x, y, col, w = 2.0) => node(s, t, '', x, y, w, 0.62, col, { fs: 17 });
    D.card(s, 0.6, 1.35, 7.9, 5.2);
    B('map', 3.55, 1.5, X.T);
    B('odom', 3.55, 2.75, X.A);
    B('base_link', 3.55, 4.0, X.INK);
    B('laser_link', 0.85, 5.6, X.S);
    B('camera_link', 3.55, 5.6, X.S);
    B('arm_link_1', 6.25, 5.6, X.G);
    arr(s, 4.55, 2.12, 4.55, 2.73, X.T);
    arr(s, 4.55, 3.37, 4.55, 3.98, X.A);
    arr(s, 4.1, 4.62, 1.85, 5.58, X.S);
    arr(s, 4.55, 4.62, 4.55, 5.58, X.S);
    arr(s, 5.0, 4.62, 7.25, 5.58, X.G);
    [
      ['changes slowly, may jump', 4.8, 2.27, 3.5],
      ['changes smoothly, 50 per second', 4.8, 3.52, 3.6],
      ['fixed', 1.75, 4.75, 1.0],
      ['moves with the joint', 6.4, 4.75, 2.0],
    ].forEach((r) => D.txt(s, r[0], { x: r[1], y: r[2], w: r[3], h: 0.32, fontSize: 15, color: X.G }));
  }
  key(s, ['**map**: the building', '**odom**: the place of the start, as the wheels remember it', '**base_link**: the middle of the robot', '**laser_link**, **camera_link**: the sensors'], 8.75, 1.35, 3.98, 2.75, 16.5);
  D.txt(
    s,
    ['The frame at the top has no parent, every other frame has **one**. So there is one way between any two frames.', 'From the laser to the map: three arrows. **tf2**, a part of ROS 2, multiplies them.'],
    { x: 8.75, y: 4.35, w: 3.98, h: 2.2, fontSize: 18, paraSpaceAfter: 8 },
  );
  src(s, `Names and order of the frames: ${cites('rep105')}.`, 8.75, 6.6, 4.0);

  s = D.slide(
    'Title only',
    'Each arrow of the tree has one owner',
    null,
    `WHO TELLS IT? (3 min)
This is the practical question. Four programs share the work.

- map to odom: the localisation. It compares the laser with the map (C4).
- odom to base_link: the base driver. It counts wheel turns. In our recorded robot 50 times per second.
- base_link to the sensors: robot_state_publisher. It reads the description of the robot. These arrows never change, so they are sent once, on the topic /tf_static.
- base_link to the arm: the same program, but it needs the measured joint angles from the topic /joint_states.

THE TWO CLASSIC MISTAKES are below the table. The second one happens when a camera odometry is added and the wheel odometry still publishes the same arrow. Then the robot jumps back and forth between two places.

OUR SMALL ROBOT has no localisation: its arrow from map to odom is fixed and zero. The table shows a complete robot.

HOW DO YOU FIND THE SECOND OWNER? ros2 topic info /tf -v lists everybody who publishes on /tf (for fixed arrows: /tf_static).

Ask: "You screw the laser 5 cm further back. What do you change?" One number in the description of the robot. No program. (Our simulated laser reads the same file, because it must calculate what the laser would see from there. A real laser needs no number for this.)`,
  );
  D.table(
    s,
    [
      ['Arrow', 'Owner', 'How it knows', 'How often'],
      ['**map → odom**', 'localisation', 'compares scans with the map', 'now and then'],
      ['**odom → base_link**', 'base driver', 'counts the turns of the wheels', '50 per second'],
      ['**base_link → laser_link**', 'robot_state_publisher', 'reads the description of the robot', 'once'],
      ['**base_link → arm**', 'robot_state_publisher', 'description and measured joint angles', 'like the angles'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 2.9, 4.23, 2.0], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, ['[[a|An arrow is missing]]', 'The tree falls into two pieces. No question across the gap has an answer.'], 0.6, 4.65, 5.95, 1.65);
  key(s, ['[[a|An arrow has two owners]]', 'In the picture the robot jumps back and forth between two places.'], 6.78, 4.65, 5.95, 1.65);
  src(s, 'Table: a complete mobile robot. 50 per second: our recorded robot (ROS 2 Lyrical).');

  s = D.slide(
    'Text left',
    'Why a robot keeps two positions',
    [
      'The wheels tell 50 times per second where the robot is. The answer changes **smoothly**, but small errors add up. Topic B1 showed this drift.',
      'The laser and the map **correct** the place, but only now and then. Each correction is a **jump**.',
      'Controllers for the motors need smooth numbers. A map needs corrected ones. So ROS 2 keeps both.',
      'The arrow from map to odom is the correction: by how much are the wheels wrong until now?',
    ],
    `TWO POSITIONS (3 min)
The animation is a simulation: the heading of the wheel odometry drifts, and a localisation corrects the pose at five places. The lower curves show the error of both.

EVERYDAY PICTURE: you walk through a town and count your steps. From time to time you see a street sign. Between the signs you trust your steps. At a sign you correct your opinion about where you are. Your body does not jump. Only the number does.

WHAT A JUMP DOES: a controller that follows a path sees an error of 20 cm from one moment to the next and steers hard. The passengers feel it.

Ask: "The arrow map to odom is zero. What does it mean?" The wheels have been right until now, or the localisation has not started.

The corrected position can be wrong too: in a long corridor, or when somebody has carried the robot away. "Corrected" means that the error does not have to grow for ever.

How a robot finds its place on a map is lecture C4. How to mix both sources well is the Kalman filter.`,
  );
  await fig(s, G + 'C1_part1_slide25_topic2_odom.gif', 'Animation: the wheel odometry drifts smoothly away from the true path; the position on the map is corrected in jumps', {
    key: '**odom** is smooth, and its error grows. **map** is corrected, and sometimes it jumps.',
    src: `Rule for the two frames: ${cites('rep105')}. Simulation of this course.`,
  });

  s = D.slide(
    'Title only',
    'Use odom for the next metres, map for the building',
    null,
    `WHICH FRAME FOR WHAT (2 min)
Cover the last column and ask row by row.

"Your robot must avoid a box that it sees one metre ahead." odom. For the next seconds it is precise, and it does not jump.
"Your robot must drive to room 12." map. The room has a place in the building.
"You want to measure how far the robot turned in the last second." odom.
"You mark a broken lamp for the caretaker." map.

The agreement is written down in REP 105, a document of the ROS community: the pose in map may jump, the pose in odom must be continuous. Over a long time odom drifts without limit.

A TYPICAL MISTAKE: a program stores the place of an obstacle in odom and uses it ten minutes later. The obstacle has wandered with the drift.`,
  );
  D.table(
    s,
    [
      ['', 'odom', 'map'],
      ['**Does the position jump?**', '[[k|no]]', '[[a|yes, at a correction]]'],
      ['**Is the error corrected?**', '[[a|no, it grows]]', '[[k|yes, if the robot finds its place on the map]]'],
      ['**Good for**', 'braking, avoiding, following a short path', 'goals, rooms, the map itself'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.0, 4.23], fs: 19, rowH: [0.55, 0.72, 0.72, 0.72] },
  );
  [
    ['Avoid the box one metre ahead', 'odom', X.A],
    ['Drive to room 12', 'map', X.T],
    ['Mark a broken lamp', 'map', X.T],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 4.4, 3.89, 1.55);
    D.txt(s, r[0], { x: x + 0.25, y: 4.5, w: 3.4, h: 0.6, fontSize: 17.5, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 5.15, w: 3.4, h: 0.6, fontSize: 24, bold: true, color: r[2], valign: 'middle' });
  });
  src(s, `${cites('rep105')}.`);

  s = D.slide(
    'Text left',
    'Ask for the moment, not only for the place',
    [
      'Measuring and sending take time. When your program gets a scan, it is perhaps 0.1 s old. In between, the robot has moved.',
      'The right question is: where was the laser **when it measured**? The stamp in the message tells you when.',
      'With the newest position, all looks well while the robot stands. When it turns, the program draws the walls beside their place.',
      'Turn left, turn right, stand: three rooms on one map. It **smears**.',
    ],
    `TIME AND FRAMES (3 min)
This is a frequent mistake in maps made by students. It does not show when you test with a standing robot. It shows at the first corner.

Left in the animation: the position at the time of the scan. Right: the newest position, 0.1 s younger. Both are computed with the same scans. The robot stands, turns left with 90 degrees per second, stands, and turns right.

WHY THREE ROOMS? With an even turn, every wall is wrong by the same angle, 9 degrees. A room that is only turned looks sharp. The mistake shows when the turning speed changes: left, right, or standing.

EVERYDAY PICTURE: you take a photo from a train and write the place under it one minute later. The place is right for you, and wrong for the photo.

This is the reason why A3 paid so much attention to time stamps. A stamp from a wrong clock is as bad as no stamp.

EXERCISE: the constant USE_STAMP = False does this mistake on purpose. The average error of the map grows from 0.3 cm to 5.9 cm.

LINK TO MACHINE LEARNING: in a data set for robot learning, picture and joint angles must belong to the same moment. If the pictures are 100 ms late, the network learns to react to the past.`,
  );
  await fig(s, G + 'C1_part1_topic2_late_pose.gif', 'Animation: a robot stands, turns left, stands and turns right in a room; with the position at the time of the scan the walls are thin; with the newest position the room is drawn three times, turned by 9 degrees to each side', {
    key: 'Same scans, same room. **Only the moment is different** for which the program asks the position of the laser.',
    src: 'Simulation of this course: 90° per second, scans 0.1 s old.',
  });
  D.deeper(s, 'C1.G6', 'tf2 in detail');

  s = D.slide(
    'Text left',
    'How wrong is a wall after 0.1 seconds?',
    [
      'The robot turns 90° in one second. In 0.1 s it turns 9°.',
      'The program draws the wall in a direction that is wrong by 9°. The further away the wall, the larger the error.',
      'For small angles: error = distance × angle in **radians**. 9° are 0.157 rad.',
      'A wrong place shifts near and far walls by the same amount. With a wrong angle, the error grows with the distance.',
    ],
    `WORKED NUMBERS (3 min)
Write it on the board step by step.
90 degrees per second times 0.1 s = 9 degrees.
9 times π / 180 = 0.157 rad.
0.157 times 3 m = 0.47 m.

Compare with straight driving at 1 m/s: 0.1 s are 10 cm, for near and far walls alike.

Ask: "And a wall at 6 m?" 0.94 m, twice as much.
Ask: "Your robot turns at 30 degrees per second and the data are 0.05 s old. A wall at 4 m?" 1.5 degrees = 0.026 rad, times 4 m = 10 cm.

WHERE DOES THE AGE COME FROM? The laser needs time for one round, the driver needs time, the network needs time, and your callback waits for the worker of C1.1.

In the exercise: 1.5 rad per second and 0.16 s give 0.24 rad, almost 14 degrees.`,
  );
  await fig(s, A + 'C1_part1_topic2_late_angle.png', 'Drawing: a robot turns; the true wall is 3 metres away; the program draws it 9 degrees further, 47 centimetres beside its place');
  D.card(s, 5.7, 4.95, 7.03, 1.6);
  D.eq(s, 'C1_part1_eq_smear', 5.9, 5.0, { fs: 20, w: 6.6, h: 0.85 });
  D.txt(s, 'turning speed × age = angle.   Angle × distance = error at the wall', { x: 5.95, y: 5.88, w: 6.55, h: 0.5, fontSize: 16, align: 'center', valign: 'middle' });

  s = D.slide(
    'Text left',
    'tf2 answers for known moments and refuses the others',
    [
      'tf2 keeps the tree of the last **ten seconds**. You give it three things: from which frame, to which frame, and **for which moment**.',
      'For a moment in this time you get an answer, if tf2 was already listening. Otherwise you get an error. This is better than a wrong number.',
      'Often the scan arrives before the matching frame. Then wait at most 0.1 s. Still no answer? Leave this scan out.',
    ],
    `LOOKUP (3 min)
The command in the program is buffer.lookup_transform(to, from, time, timeout). "time" is the stamp of the scan. The timeout says how long to wait.

REAL ERROR MESSAGES
Future: "Lookup would require extrapolation into the future."
Too old: "Lookup would require extrapolation into the past."
Unknown name: "camera_optical" ... does not exist.
"Extrapolation" means: to guess a value outside the known range. tf2 does not guess.

Students meet the first message on their first day, usually for a harmless reason: the frame arrives some milliseconds after the scan.

AN ERROR WITH A LARGE NUMBER, for example 3.2 seconds in the future: the cause is usually two computers with different clocks. Waiting does not help. Set the clocks right (A3).

THE TRAP: waiting inside a callback keeps the only worker busy, and then the missing frame cannot come in. We measured 0 answers for 69 scans. C1.G6 shows the way out.`,
  );
  await fig(s, A + 'C1_part1_topic2_moment.png', 'Drawing: a time line with the memory of tf2, the last ten seconds; a question 30 seconds back is forgotten, 5 seconds back gets an answer, 0.1 seconds ahead is not known yet', {
    key: 'Ask for the **stamp of the scan**. With “the newest, please” the walls smear again.',
    src: `Memory of ten seconds: ${cites('geometry2')}. Error messages in the notes: own test with ROS 2 Lyrical.`,
  });
  D.deeper(s, 'C1.G6', 'tf2 in detail');

  s = D.slide(
    'Text left',
    'One file describes the robot',
    [
      'Where is the laser? How big is the robot? One text file says it, the **URDF**.',
      'A robot is a set of **links**, its stiff parts, and **joints**, which connect them. A joint is fixed, or it turns, or it slides.',
      'Several programs read this file: tf2 takes the mounting of the sensors, the simulator the masses, the planner the shapes.',
      'Move the laser, and you change one number in one place.',
    ],
    `URDF (3 min)
URDF means Unified Robot Description Format. Links and joints are known from the arm in A2. New is that the description is a file that all programs share.

The drawing shows our mail robot from the side: the laser sits 10 cm in front of the middle and 17 cm above the ground.

MEASURE THE MOUNTING WITH CARE. If the laser is turned by 2 degrees and the file says 0: 2 degrees = 0.0349 rad, times 5 m = 17 cm. A wall at 5 m stands 17 cm beside its place, in every scan. This is the calibration of the mounting from A3.

FOR LARGER ROBOTS people write xacro, a small language with macros, so that four equal legs are written once.

OTHER FORMATS: SDF for Gazebo, MJCF for MuJoCo, USD for Isaac Sim, PROTO for Webots. There are converters. Check masses and joint limits after converting. More in C2.`,
  );
  await fig(s, A + 'C1_part1_slide28_topic2_urdf.png', 'Drawing of the mail robot from the side with the position of its laser: 10 centimetres in front of the middle, 17 centimetres above the ground', {
    key: ['**Measure the mounting with care.** The laser is turned by 2°, and the file says 0°?', 'Then a wall at 5 m stands 17 cm beside its place, in every scan.'].join(' '),
  });

  s = D.slide(
    'Title only',
    'The mounting of the laser, line by line',
    null,
    `READ THE FILE (3 min)
This is the important piece of the real file of our mail robot (post.urdf in the exercise, folder ros2_version). The shapes and colours are left out.

XML looks strange at first. The rule: every thing begins with <name ...> and ends with </name>, or with /> if nothing is inside.

xyz are the three steps from the parent to the child, in metres, in the directions of the parent: x forward, y left, z up. 0.10 forward, 0 to the side, 0.17 up. If the laser were turned, there would also be rpy: roll, pitch, yaw in radians.

WHO READS IT: robot_state_publisher reads the joint and publishes the arrow base_link to laser_link. RViz reads the shapes and draws the robot. Our simulator robot.py reads the same line, so the place of the laser stands only once.

EXERCISE FOR THE CLASS: "Write the line for a camera 5 cm behind the middle, 8 cm to the right, 30 cm up." Answer: xyz="-0.05 -0.08 0.30".

Compare with the first slide of this topic: 2.18 − 2.08 = 0.10. The number of the file is in the animation.`,
  );
  D.code(
    s,
    `<joint name="laser_joint" type="fixed">
  <parent link="base_link"/>
  <child  link="laser_link"/>
  <origin xyz="0.10 0 0.17"/>
</joint>`,
    0.6, 1.35, 12.13, 1.95, 18,
  );
  pieces(
    s,
    [
      ['type="fixed"', 'this joint does not move. The other types turn or slide', X.INK],
      ['parent, child', 'the arrow of the tree: from **base_link** to **laser_link**', X.S],
      ['xyz="0.10 0 0.17"', '10 cm forward, 0 to the side, 17 cm up, in metres', X.A],
    ],
    0.6, 3.5, 12.13, 0.68, 0.12, 3.4, { f1: 18, f2: 19 },
  );
  key(s, '**Try it:** a camera sits 5 cm behind the middle, 8 cm to the right and 30 cm up. What do you write after xyz? Remember: y points to the left.', 0.6, 5.95, 12.13, 0.85);

  s = D.slide(
    'Text left',
    'RViz draws what the programs compute',
    [
      '**RViz** is a program of ROS 2 that draws scans, maps, frames and planned paths in one 3D picture.',
      'This is a real recording. The red points are the scan. The robot is drawn from its URDF.',
      'It drives towards a box and stops 0.8 m before it. The box is not drawn. You see only what the laser measures.',
      '[[a|RViz is no simulator.]] If the robot computes a wrong position, RViz draws the wrong position.',
    ],
    `RVIZ (3 min)
The recording was made with RViz 2 and ROS 2 Lyrical. The robot itself is simulated by a small Python program (robot.py in the exercise, folder ros2_version).

What can you see? The corridor, the side corridor, the front of the box. Behind the box there is nothing, because the laser cannot look through it. Ask: "Where is the wall behind the box?" Unknown.

THE FIRST SETTING IN RVIZ is the "fixed frame": the frame that stands still in the picture. With map, the robot moves through a fixed world. With base_link, the robot stands still and the world moves around it. If this frame does not exist, the picture stays empty and RViz shows an error.

A GOOD HABIT: before you change a line in your program, look at the data in RViz. A laser mounted upside down, a map turned by 90 degrees, a scan that lags behind: all of this is visible at once.

ALTERNATIVE without an installation on Linux: Foxglove shows the same data in a web browser.`,
  );
  await fig(s, G + 'C1_part1_slide29_topic2_rviz.gif', 'Real recording of RViz: a small robot drives through a corridor drawn by its laser scan and stops before an obstacle');

  s = D.slide(
    'Title only',
    'What a wrong picture tells you',
    null,
    `WRONG PICTURES (3 min)
Cover the two right columns and let the class guess row by row.

Row 1: the fixed frame has a wrong name, or an arrow of the tree is missing.
Row 2: the laser is mounted upside down, or its zero direction looks backwards, and the file says something else. Correct the URDF, not your program.
Row 3: the slide about the moment. New position, old scan.
Row 4: two owners of the same arrow.
Row 5: the radius of the wheels or the distance between them is wrong in the parameters. After one real metre the robot computes 1.05 m.

A sixth case, for the discussion: robot and scan fit together, but both are in the wrong room. Then the localisation is lost, or the robot was never told where it started. The arrow map to odom is wrong.

Row 5 was simulated by us, the other rows come from experience in labs.`,
  );
  D.table(
    s,
    [
      ['What you see', 'What it means', 'Where to look'],
      ['Nothing, only an error', 'a frame is missing, or the tree has a gap', 'the tree: **view_frames**'],
      ['The wall behind the robot appears in front', 'the laser is mounted differently from the file', 'its joint in the **URDF**'],
      ['Side walls are sharp on a straight line, smeared in curves', 'new position with an old scan', 'the **stamp** in your question'],
      ['The robot jumps between two places', 'one arrow has two owners', '**ros2 topic info /tf -v**'],
      ['The robot slowly leaves the corridor', 'the wheels are smaller or larger than the program assumes', 'wheel **parameters**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 4.4, 3.33], fs: 17.5, rowH: [0.5, 0.86, 0.86, 0.86, 0.86, 0.86] },
  );

  s = D.slide(
    'Text left',
    'The two-minute test for a new robot',
    [
      'Before you write a program for a new robot, turn it once on the spot and look at its scans.',
      '**1.** In RViz, choose **odom** as the fixed frame and show the scan.',
      '**2.** Keep the points of the last 20 seconds (setting “Decay Time”).',
      '**3.** Nobody near the robot: turn it slowly by 360°, then stop.',
      'Thin lines: times and wheels fit together. If not, the picture tells you what to repair.',
    ],
    `THE SPIN TEST (2 min)
The pictures are simulated by us: a robot stands, turns once with 45 degrees per second, and stands again. The room has 4.6 m by 3.0 m. A box in front of the upper right corner hides a part of the walls.

WHY THE FRAME odom? Because no localisation helps in this frame. You see the plain result of the wheels and the stamps.

READ THE RESULT
- The room appears twice: the scans are late, or the stamp is not used. In the turn, all walls are 45°/s × 0.1 s = 4.5 degrees beside their place, 24 cm at 3 m. Turn faster, and the angle grows. Turn the other way, and it goes to the other side.
- Every wall is a fan, and start and end do not fit: the wheels report 4 percent too much turning, 14 degrees after one round. The distance between the wheels is wrong in the parameters. The speed does not matter.

WHAT THIS TEST DOES NOT SHOW: a laser that is mounted turned by some degrees. On the spot, all scans are turned by the same angle, and the lines stay thin. Drive two metres straight ahead towards a corner and look again.

"Decay Time" is the name of the setting in the LaserScan display of RViz.

BEFORE THE TURN: free space around the robot, nobody within its reach, and somebody at the emergency stop. This stop is an additional measure and protects nobody by itself. If somebody must touch the robot: robot down on a support, power disconnected, checked.

This is advice from practice. Do it before you make a map (C4).`,
  );
  await fig(s, A + 'C1_part1_topic2_spin_test.png', 'Three simulated pictures of a room, drawn by a robot that stands, turns once and stands again: thin walls; the room twice, 4.5 degrees apart; walls like fans', {
    key: '**The room twice:** late scans. **A fan:** the wheels report a wrong angle. A turned laser does not show here: drive straight ahead and look again.',
    src: 'Simulation of this course: one turn with 45° per second.',
  });

  // ════════════════ C1.3
  D.section('C1.3 Recording, quality of service, debugging', 'C1.3');

  s = opener(
    'C1.3',
    'Record, replay, repair',
    ['A robot does something strange once a day, and never while you are watching. How do you find the reason?'],
    `About ${U.MIN.T3} minutes`,
    `Transition slide (1 min).
The picture shows a tape with four tracks. Every line on a track is one message. A ROS 2 recording is like this: all messages of the chosen topics with the time of their arrival.

Ask: "Your robot stopped in the corridor yesterday at 15:12. What would you like to know?" Collect: what did the laser see, what was the speed command, which node had a problem. All this can be recorded, if somebody started the recording BEFORE. Aircraft carry a flight recorder for the same reason.`,
  );
  await D.fit(s, G + 'C1_part1_slide31_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a tape recorder with four tracks of messages');

  s = D.slide(
    'Text left',
    'A bag records the messages of a drive',
    [
      'A **bag** is a recording of all messages of the topics you choose, with the time of each message.',
      'Later you **play it back**. The same messages appear on the same topics in the same rhythm.',
      'So you can test a **new program with an old drive**, at home and as often as you like.',
      'We asked our recording: when would the robot have stopped with a larger limit?',
    ],
    `ROSBAG (3 min)
A bag is a reader like any other. It subscribes to the topics and writes the notes into a file. This is why no other program has to be changed.

The animation shows our own recording: 21.6 seconds, 2,253 messages, 1.2 megabytes. The bag was then played at double speed, and a small new node checked at which moment the wall in front was closer than 1.5 m and closer than 1.0 m: after 15.3 and 17.0 seconds, counted from the first scan by the time stamps.

The robot did not have to drive again for this.

The file format is called MCAP. It can be opened without ROS, for example in the browser with Foxglove. What is inside is shown in C1.G7.

LINK TO AI: training data for robots can be collected like this. A person drives the robot by hand, a bag records pictures and commands, and a network learns the connection between them.`,
  );
  await fig(s, G + 'C1_part1_slide32_topic3_bag.gif', 'Animation: messages on four topics are recorded for 21.6 seconds and then played back to a new program', {
    key: 'Stop at 1.5 m: after 15.3 s. Stop at 1.0 m: after 17.0 s. **The robot did not drive again.**',
    src: 'Own recording with ROS 2 Lyrical, simulated robot.',
  });
  D.deeper(s, 'C1.G7', 'Bags in detail');

  s = D.slide(
    'Title only',
    'Record and replay with two commands',
    null,
    `TWO COMMANDS (3 min)
FIRST LINE: record these topics into a folder with the name "drive". Stop with Ctrl-C.
SECOND LINE: play the folder "drive", publish the recorded time too, and rename the old speed commands.

THE DANGER: a replay publishes real messages. If a robot is switched on in the same network and listens to /cmd_vel, it drives with the commands of yesterday. Three rules. Replay on a computer that is in no network with a robot. Play only the topics that you need: "ros2 bag play drive --topics /scan" sends no speeds at all. If you need the old commands, rename them, as here. In a test of a new navigator this also keeps the old and the new commands apart. A new name can be forgotten, so it is no protection. If a robot must be connected: robot down on a support, power of the motors disconnected, checked. An emergency stop is not enough.

--topics is followed by a list. record and play both know it. /tf_static holds the mounting of the sensors. It is easy to forget, and without it the scans have no place.

--clock publishes the recorded time on the topic /clock. A node that is started with the parameter use_sim_time = true takes its time from there. Without it, your node lives today and the messages come from yesterday. tf2 then reports a time difference of hours.

ros2 bag info drive prints what is in a bag: length, number of messages, topics.

A PRACTICAL RULE: start the recording before the test, not after the first strange thing. Lyrical can also record into a ring that keeps only the last minutes. The ring needs one option more, or the fixed frames are lost after some minutes (C1.G7).

Ask: "Which topic could you leave out to save space, and compute again later?" /cmd_vel, if you replay the navigator. But then you do not know what the robot was told on that day.`,
  );
  shell(s, `$ ros2 bag record -o drive --topics /scan /odom /tf /tf_static /cmd_vel\n$ ros2 bag play drive --clock --remap /cmd_vel:=/cmd_vel_old`, 0.6, 1.35, 12.13, 1.1, 18);
  pieces(
    s,
    [
      ['record -o drive', 'write into the folder **drive**, until you press Ctrl-C', X.A],
      ['--topics', 'the list of topics to record', X.S],
      ['/tf_static', 'the mounting of the sensors. Without it the scans have no place', X.S],
      ['play', 'send the recorded messages again, in the same rhythm', X.T],
      ['--clock', 'also send the recorded time. The nodes can use it as their clock', X.T],
      ['--remap a:=b', 'new name for the old speed commands. **Never replay in a network with a robot!**', X.A],
    ],
    0.6, 2.65, 12.13, 0.55, 0.09, 2.8, { f1: 17, f2: 18 },
  );
  D.deeper(s, 'C1.G7', 'Bags in detail');

  s = D.slide(
    'Text left',
    'What do you record? Look at the size first',
    [
      'One hour of laser scans is 0.05 gigabytes. One hour of raw camera pictures is **299 gigabytes**.',
      'A 256 GB card is full after 51 minutes of raw pictures. If the card is too slow, messages are missing in the recording.',
      'Always record commands, odometry, frames, scans and error messages. They are small.',
      'Record pictures compressed, or only when something happens.',
    ],
    `DATA VOLUME (3 min)
WORKED NUMBERS
Laser: 1,504 bytes × 10 per second × 3,600 s = 54 MB per hour.
Raw camera: 1280 × 720 × 3 bytes = 2.76 MB per picture, × 30 = 83 MB per second, × 3,600 = 299 GB per hour.
Depth camera with 2 bytes per pixel: 199 GB per hour.
Compressed camera: we assume 100 kB per picture: 11 GB per hour.
3D laser: we assume 200,000 points per second with 16 bytes each: 11.5 GB per hour.
256 GB / 299 GB per hour = 0.86 hours = 51 minutes.

1 GB is here 1,000 million bytes.

Ask: "Which topic would you leave out first?" Usually raw pictures.

WHAT IS SMALL AND PRECIOUS: /cmd_vel (what was the robot told), /odom, /tf, /scan, and /rosout, the topic with the log messages of all nodes.`,
  );
  s.addChart(
    pres.charts.BAR,
    [{ name: 'Gigabytes per hour', labels: ['Laser scan', '3D laser', 'Camera, compressed', 'Depth camera, raw', 'Camera, raw'], values: [0.054, 11.5, 10.8, 199, 299] }],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 3.8, barDir: 'bar', chartColors: [HX.a], barGapWidthPct: 45, ...D.chartFonts, catAxisOrientation: 'maxMin',
      catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, valAxisHidden: true, valGridLine: { style: 'none' }, showValue: true,
      dataLabelFormatCode: '[<1]0.00;0', dataLabelFontSize: 16, dataLabelFontBold: true, showTitle: true, title: 'Gigabytes per hour of recording',
      titleFontSize: 16, titleColor: X.INK, altText: 'Bar chart: gigabytes per hour of recording: laser scan 0.05, 3D laser 11.5, compressed camera 10.8, raw depth camera 199, raw camera 299', objectName: 'Data per hour',
    },
  );
  D.card(s, 5.7, 5.3, 7.03, 1.25);
  D.eq(s, 'C1_part1_eq_cam', 5.95, 5.3, { fs: 18, w: 6.55, h: 0.8 });
  D.txt(s, 'pixels × bytes for each pixel × pictures per second', { x: 5.95, y: 6.05, w: 6.55, h: 0.38, fontSize: 15, color: X.G, align: 'center' });
  src(s, 'Own calculation. Assumed: 100 kB for a compressed picture, 200,000 points per second for the 3D laser.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Title only',
    'People appear in recordings: plan it before you record',
    null,
    `PEOPLE IN RECORDINGS (2 min)
A robot in a building with people records faces, voices and habits. Such recordings are personal data. In Türkiye the law no. 6698 (KVKK) applies, in the European Union the GDPR.

FOUR PRACTICAL QUESTIONS before the first recording. They are a start, no legal advice. Your university has an office for data protection. Ask it before you record people.

1. May I, and do I need it? Both laws ask for a legal basis (consent is one of several) and allow only the data that you need. For testing a navigator the scan is enough. A laser scan at the height of the ankles shows legs, no faces.
2. Do people know it? Both laws say what you must tell them: who records, for which purpose, who gets the data, which rights they have (KVKK article 10, GDPR article 13). A sign on the robot and at the door is a beginning, with a link to the full text.
3. Who can open the file? Not a public folder.
4. When is it deleted? Write the date into the name of the folder.

Ask: "You want to publish your recording as a data set. What must happen first?" Remove or blur faces, licence plates and voices, or have the consent of the people, and check it with the data protection office.

E6 comes back to robots that see and hear.`,
  );
  [
    ['May I, and do I need it?', 'The law asks for a reason. To test the navigator the laser is enough: no camera.', md.MdHelpOutline, X.S],
    ['Do people know it?', 'Tell them before: what you record, why, how long, and who is responsible.', md.MdVisibility, X.T],
    ['Who can open it?', 'A recording with faces does not belong in a public folder.', md.MdLock, X.A],
    ['When is it deleted?', 'Fix a date before you start, and write it into the name of the folder.', md.MdDeleteOutline, X.G],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.35 + Math.floor(i / 2) * 1.95;
    D.card(s, x, y, 5.95, 1.78);
    D.dot(s, x + 0.25, y + 0.45, 0.85, r[3], '');
    D.txt(s, r[0], { x: x + 1.4, y: y + 0.12, w: 4.4, h: 0.45, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 1.4, y: y + 0.6, w: 4.4, h: 1.1, fontSize: 17.5 });
  });
  await D.icon(s, md.MdHelpOutline, 1.0, 1.95, 0.55, 'FFFFFF', 'Question mark');
  await D.icon(s, md.MdVisibility, 7.18, 1.95, 0.55, 'FFFFFF', 'Eye');
  await D.icon(s, md.MdLock, 1.0, 3.9, 0.55, 'FFFFFF', 'Lock');
  await D.icon(s, md.MdDeleteOutline, 7.18, 3.9, 0.55, 'FFFFFF', 'Bin');
  key(s, 'Faces and voices are **personal data**, protected by law. Ask the data protection office of your university first.', 0.6, 5.35, 12.13, 1.05);
  src(s, `Türkiye: ${cites('kvkk6698')}. European Union: ${cites('eu2016-679')}.`);

  s = D.slide(
    'Text left',
    'Replay: the recorded robot does not obey',
    [
      'A replay gives a new program the old scans. You see what it **would have decided**.',
      'Our new program says “stop” after 15.3 s. But the recorded robot drives on, because on that day it did.',
      'From this moment the scans come from places where the new robot would not have been.',
      'So the recording answers the question “when would it stop?”. It cannot answer “does it reach the goal?”.',
    ],
    `LIMITS OF REPLAY (3 min)
Take time for this slide. The idea is not easy, and it returns in C2 and in robot learning.

A bag contains the INPUT of the programs. The output of the new program goes nowhere: no wheels are listening.

The first different decision is the end of the usable part. Before it, old and new robot have done the same, so the scans fit. After it, they do not.

FROM OUR EXERCISE: with STOP_AT = 1.2 the replay says "first stop command after 4.3 s at x = 4.00 m", in the corner, long before the box. In the simulator the robot stops at the same place. The first decision was predicted well.

LINK TO MACHINE LEARNING: the same difference has names there. Open loop: the program sees recorded data. Closed loop: its decisions change what it sees next. A network that imitates a driver can look good in open loop and leave the road in closed loop, because its own small mistakes lead it to places that are not in the recording.

Words for the picture: green is the part where the data fit, orange the part where they do not.`,
  );
  await fig(s, G + 'C1_part1_topic3_replay.gif', 'Animation: a recorded robot drives towards a box; a new program says stop at 15.3 seconds, but the recorded robot drives on until 0.8 metres before the box', {
    key: '**Until the first different decision the recording fits.** After it, you need a simulator or the robot.',
    src: 'Times from our own recording (limits 1.5 m and 0.8 m).',
  });

  s = D.slide(
    'Title only',
    'Recording, simulator or real robot?',
    null,
    `THREE WAYS TO TEST (2 min)
Read the table by columns. Each column has a weak row. This is why you need all three.

RECORDING: real sensor data, but no reaction. (Our own recording comes from a simulated robot, so its data are not real.)
SIMULATOR: the world reacts, but it is computed. Friction, light and noise are simplified. This is lecture C2.
REAL ROBOT: everything is real. It takes time and people, something can break, and no run is like the other.

A USUAL ORDER: first the recording (minutes), then the simulator (an hour), then the real robot (a day). Each step finds other mistakes.

"Nearly" in the row about repeating. Recording: the data are always the same, but the player sends them with real pauses, and a slow reader can miss some (C1.G7). Simulator: many give the same result only with the same settings on the same computer.

ASK for each question on the right: recording or not?
- When would the new program brake? Recording.
- Does it find the person in the picture? Recording.
- Does the robot reach the goal? Simulator or robot.
- Does the wheel slip on the wet floor? Robot.`,
  );
  D.table(
    s,
    [
      ['', 'Recording', 'Simulator', 'Real robot'],
      ['**Are the sensor data real?**', '[[k|yes, of a real robot]]', '[[a|no]]', '[[k|yes]]'],
      ['**Does the world react to the new program?**', '[[a|no]]', '[[k|yes]]', '[[k|yes]]'],
      ['**Is every run the same?**', 'nearly', 'nearly', '[[a|no]]'],
      ['**What does a run need?**', 'a laptop', 'a laptop', 'the robot, time, people'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.6, 2.7, 1.9, 2.93], fs: 18, rowH: [0.52, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, ['**Good questions for a recording**', 'When would the new program brake?', 'Does it find the person in the picture?', 'Is it fast enough?'], 0.6, 4.65, 5.95, 1.9);
  key(s, ['[[a|Questions it cannot answer]]', 'Does the robot reach its goal?', 'Does it come out of the corner?', 'Do the wheels slip on a wet floor?'], 6.78, 4.65, 5.95, 1.9);

  s = D.slide(
    'Text left',
    'Lost or late? You choose for each topic',
    [
      'Networks lose messages, wireless ones above all. What shall happen then?',
      '**Best effort:** what is lost stays lost. The next message is already on its way.',
      '**Reliable:** what is lost is sent again, and the later messages wait. The holes are filled, but the data may come late.',
      'This choice belongs to the **quality of service** of a topic: the agreement on how carefully its messages are carried.',
    ],
    `RELIABILITY (4 min)
Computer engineers know the pair UDP and TCP. Best effort is like UDP, reliable is similar to TCP. Here you choose for each topic, not for the whole program.

TWO EVERYDAY PICTURES: a live football match on the radio. If the reception fails for three seconds, you want to hear the match now, not the three lost seconds. A voice message with an address: it must be complete, even if it arrives a minute later.

The animation is a simplified simulation. Both sides lose the same messages.

RELIABLE IS NO GUARANTEE for the program: if the queue of the reader is full, the oldest message is thrown away here too. This is the slide after next. Whoever must know that an order has been carried out needs an answer: a service or an action. "Newest" shows the number of the newest message that has arrived.

"Quality of service" is shortened to QoS in all manuals. It has more settings than this one: how many messages may wait, what a late reader gets, who raises an alarm. The next slides take the ones that matter most. The full list is in C1.G8.

Ask: "Which one for the button 'open the gripper'?" Reliable. It is pressed once.`,
  );
  await fig(s, G + 'C1_part1_slide35_topic3_qos.gif', 'Animation: with best effort some messages are lost and the newest is always fresh; with reliable all messages arrive, some of them late', {
    key: 'The radio loses the same messages on both sides. **One has holes, the other has delays.** You cannot avoid both.',
  });
  D.deeper(s, 'C1.G8', 'Quality of service');

  s = D.slide(
    'Title only',
    'Which choice for which message?',
    null,
    `CHOOSE (3 min)
Cover the two right columns. Raise a hand for "reliable".

The question behind every row: will there be a new value soon, and is the old one then useless? If yes: best effort.

SPEED COMMANDS are a real discussion. The order is not the question: from one writer, a reader never gets an older message after a newer one, with both settings (design.ros2.org/articles/qos.html). The question is what happens to a "stop" on bad Wi-Fi. Reliable: the stop waits until the lost messages before it have been sent again, so it can come late. Best effort: the stop itself can be lost. If the sender repeats its command all the time, the next one comes 0.1 s later. Both need a watchdog in the base driver, because the connection can break. A watchdog notices silence. It does not notice a command that comes late: for that the command needs a time stamp, as in TwistStamped (part 2). None of this protects people. The exercise of part 2 lets you try it.

READY SETS: "sensor data" means best effort, at most 5 messages wait. If you choose nothing, you get reliable, at most 10 wait. In Python the first one is called qos_profile_sensor_data. The safety stop of C1.1 uses it.

Ask: "The laser driver and the navigator run on the same computer. Is anything lost there?" On one computer losses are rare, but a slow reader can still miss messages, because its queue is full.`,
  );
  D.table(
    s,
    [
      ['Message', 'Choice', 'Reason'],
      ['Laser scans, pictures for a screen', '[[s|best effort]]', 'the next one comes soon'],
      ['Joint angles, 500 per second', '[[s|best effort]]', 'the next one comes after 2 ms'],
      ['The map', '[[t|reliable]]', 'sent once, every part is needed'],
      ['Goal, alarm, “open the gripper”', '[[t|reliable]]', 'sent once, a loss is noticed too late'],
      ['Speed commands', 'both are used', 'a stop can come late (reliable) or get lost (best effort): add a watchdog'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 2.2, 5.53], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, ['**The question to ask:** does a new value come soon, and is the old one then useless? Yes: best effort. No: reliable.', 'If you choose nothing, ROS 2 takes reliable.'], 0.6, 5.2, 12.13, 1.35, 17.5);
  src(s, `First setting of ROS 2: ${cites('ros2_docs_qos')}.`);

  s = D.slide(
    'Text left',
    'A long queue makes the robot act on old data',
    [
      'A reader may be slower than the writer. Then messages wait in a **queue**. Its length is called the **depth**.',
      'We measured: a scan comes every 0.10 s, the reader needs 0.15 s for each one. When the queue is full, the oldest scan is thrown away.',
      'With a depth of 10 the reader works on scans that are **0.96 s** old. With a depth of 1 they are **0.05 s** old.',
      'Both readers handle the same number of scans.',
    ],
    `THE QUEUE (3 min)
A longer queue sounds safer. For sensor data it is worse: everything works, but late.

EVERYDAY PICTURE: a pile of newspapers. You read one per day, and two arrive. If you always take the oldest from the pile, you read old news for ever. If you throw the pile away and take today's paper, you miss some issues and know what is going on.

THE NUMBERS are measured with ROS 2 Lyrical and a Python node: average age 956 ms with depth 10, 450 ms with depth 5, 50 ms with depth 1. At 1 m/s this is 96 cm, 45 cm and 5 cm of driving.

The queue of 10 is full after about 3 seconds. In a test that lasts two seconds you do not see the problem.

RULE OF THUMB: the age is about depth times period. 10 × 0.1 s = 1 s. C1.G8 derives it.

If the reader is faster than the writer, the queue is empty and its depth does not matter.

For a recording or a list of errors a long queue is right: nothing must be missing.`,
  );
  await fig(s, A + 'C1_part1_topic3_queue.png', 'Drawing with measured numbers: a queue of ten gives scans that are 0.96 seconds old, a queue of one gives scans that are 0.05 seconds old', {
    key: 'For sensor data: **a short queue and the newest value**. For a list of errors: a long one.',
    src: 'Own measurement: Python node, ROS 2 Lyrical, December 2026.',
  });
  D.deeper(s, 'C1.G8', 'Quality of service');

  s = D.slide(
    'Text left',
    'Keep the map for those who come later',
    [
      'The map server publishes the map **once**. The navigator starts one second later. What does it get?',
      'If you change nothing: nothing. The message was sent before there was a reader. This setting is called **volatile**.',
      'With **transient local** the writer keeps its last message and gives it to readers that come later.',
      'Maps and the fixed frames on /tf_static use it. Both sides must choose it, and the writer must still be running.',
    ],
    `LATE READERS (3 min)
The name of this setting is durability. Measured with ROS 2 Lyrical: a node publishes one message, one second later a second node subscribes. Volatile: it received nothing. Transient local: it received "the map".

EVERYDAY PICTURE: volatile is an announcement in a station. Who comes a minute later has heard nothing. Transient local is a poster on the wall.

Our notice board of C1.1 has reached its limit here: a real notice board always keeps the last note. A topic does so only with transient local.

Ask: "Why not use it for everything?" For a stream it brings little: a late reader gets the next scan after 0.1 s anyway.

THE TRAP: both sides must choose it. If only the reader wants transient local and the writer offers volatile, they do not match, and nothing arrives at all. This is the next slide.`,
  );
  [
    ['volatile', 'an announcement in the station', X.A, 'received: nothing', X.A],
    ['transient local', 'a poster on the wall', X.OK, 'received: the map', X.OK],
  ].forEach((r, i) => {
    const y = 1.35 + i * 2.65;
    D.card(s, 5.7, y, 7.03, 2.5);
    D.txt(s, `**${r[0]}**`, { x: 5.95, y: y + 0.1, w: 3.0, h: 0.4, fontSize: 19 });
    D.txt(s, r[1], { x: 8.9, y: y + 0.1, w: 3.6, h: 0.4, fontSize: 15.5, color: X.G, align: 'right', valign: 'middle' });
    const X1 = 8.1, X2 = 12.3;
    D.txt(s, 'map_server', { x: 5.95, y: y + 0.72, w: 1.6, h: 0.4, fontSize: 16, bold: true, color: X.S, valign: 'middle' });
    D.txt(s, 'navigator', { x: 5.95, y: y + 1.55, w: 1.6, h: 0.4, fontSize: 16, bold: true, color: X.T, valign: 'middle' });
    D.line(s, 7.5, y + 0.92, X2, y + 0.92, { w: 4, color: X.S });
    D.line(s, 9.8, y + 1.75, X2, y + 1.75, { w: 4, color: X.T });
    D.dot(s, X1 - 0.14, y + 0.78, 0.28, X.P, '');
    D.txt(s, 'map', { x: X1 - 0.4, y: y + 0.47, w: 0.8, h: 0.28, fontSize: 14, align: 'center' });
    if (i) {
      D.line(s, X1, y + 0.92, 9.8, y + 0.92, { w: 7, color: X.P });
      arr(s, 9.8, y + 0.97, 9.8, y + 1.62, X.P, { w: 3 });
      D.dot(s, 9.66, y + 1.61, 0.28, X.P, '');
    } else arr(s, X1, y + 1.05, X1, y + 1.55, X.P, { dash: 'dash' });
    D.txt(s, 'starts 1 s later', { x: 7.5, y: y + 1.9, w: 2.2, h: 0.3, fontSize: 14, color: X.G, align: 'right' });
    D.txt(s, `**${r[3]}**`, { x: 9.95, y: y + 1.95, w: 2.6, h: 0.4, fontSize: 17, color: r[4], align: 'right' });
  });

  s = D.slide(
    'Title only',
    'Both sides must agree on the settings',
    null,
    `THE RULE (3 min)
The writer offers a quality. The reader asks for a quality. They are connected only if the offer is at least as good as the demand. The manuals call it "request versus offered".

Read the table row by row and ask each time: is the offer at least as good?

The fourth row is the classic: the laser driver uses the ready set for sensors, best effort. A student writes a reader and changes nothing, so it asks for reliable. Both nodes run. The topic exists. The name and the type are right. And nothing arrives.

WHICH SIDE GIVES IN? For a sensor topic the reader: it asks for best effort. For the map the writer: it offers transient local.

A reader that asks for "best effort, volatile" accepts every writer in this table. A writer that offers "reliable, transient local" suits every reader in it.

We tested all rows with a writer and a reader that ran for 1.5 seconds. Deadline and liveliness follow the same rule (C1.G8). The depth of the queue never matters for the connection.`,
  );
  D.table(
    s,
    [
      ['The writer offers', 'The reader asks for', 'Connected?'],
      ['reliable', 'reliable', '[[k|yes]]'],
      ['reliable', 'best effort', '[[k|yes]]'],
      ['best effort', 'best effort', '[[k|yes]]'],
      ['**best effort**', '**reliable**', '[[a|no]]'],
      ['transient local', 'volatile', '[[k|yes]]'],
      ['**volatile**', '**transient local**', '[[a|no]]'],
    ],
    { x: 0.6, y: 1.35, w: 7.4, colW: [2.75, 2.85, 1.8], fs: 19, rowH: [0.55, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, ['**The rule**', 'Writer and reader are connected only if the writer offers **at least** what the reader asks for.'], 8.25, 1.35, 4.48, 1.95);
  key(s, ['[[a|The classic case]]', 'The laser offers best effort. Your reader uses the first setting of ROS 2 and asks for reliable.', 'Both nodes run, name and type are right, **and nothing arrives.**'], 8.25, 3.5, 4.48, 2.65, 17.5);
  src(s, `Rule: ${cites('ros2_docs_qos')}. All rows tested with ROS 2 Lyrical.`);
  D.deeper(s, 'C1.G8', 'Quality of service');

  s = D.slide(
    'Title only',
    'How to see that the settings do not match',
    null,
    `SEE IT (3 min)
The output is real. We put the scan (best effort) together with a safety stop that asks for reliable. Some lines are left out.

LEFT, TOP: topic info -v shows both sides. Compare the lines "Reliability". The offer is lower than the demand.

LEFT, BOTTOM: the log has one warning. It is easy to miss, above all when a launch file starts many nodes at once. Search the log for the word "incompatible".

WHY DOES ros2 topic hz SHOW DATA? The tool looks what the writer offers and asks for the same. Your node insists on reliable. This is why the search is so confusing: the tool sees the data, your node does not.

THE REPAIR for a sensor topic: qos_profile_sensor_data in the reader, one word in one line. The safety stop of C1.1 has it.

Ask: "Could you also change the writer?" Yes, if it is yours. Then the scan is sent again after a loss, and it may come late.`,
  );
  shell(s, `$ ros2 topic info /scan -v\nPublisher count: 1\n  Node name: laser_driver\n!   Reliability: BEST_EFFORT\nSubscription count: 1\n  Node name: safety_stop\n!   Reliability: RELIABLE`, 0.6, 1.35, 6.3, 2.6, 17);
  shell(s, `! [WARN] [safety_stop]: New publisher discovered\n! on topic 'scan', offering incompatible QoS.\n! No messages will be received from it.\n! Last incompatible policy: RELIABILITY`, 0.6, 4.15, 6.3, 1.7, 14.5);
  key(s, ['**Ask for both sides**', '**ros2 topic info -v** prints the settings of every writer and every reader. Compare the marked lines.'], 7.15, 1.35, 5.58, 1.75);
  key(s, ['**Search the log**', 'One warning tells it. Look for the word “incompatible”.'], 7.15, 3.25, 5.58, 1.3);
  key(s, ['**Do not trust “hz” alone**', '**ros2 topic hz** takes what is offered and shows data. Your node still gets nothing.'], 7.15, 4.7, 5.58, 1.55);
  D.txt(s, '**Repair:** let the reader ask for best effort.', { x: 0.6, y: 6.05, w: 6.3, h: 0.4, fontSize: 18 });

  s = D.slide(
    'Title only',
    '“My node gets nothing”: search in this order',
    null,
    `THE LADDER (4 min)
Beginners search in their own code first. Often the reason is on one of the first steps, and most steps take some seconds.

Always from the top of the list:
1. Is the node alive? It may have crashed at the start.
2. Same name, same type? /scan and /Scan are two topics. So are /scan and /robot1/scan.
1 to 3 need the right network: a node in another domain or behind a closed network does not appear at all.
3. Does data flow at all? If hz shows nothing, look at the writer first.
4. Do the settings match? topic info -v shows both sides.
5. Is the content sensible, and is the stamp from now?
6. Is there a way between the frames? tf2_echo prints it, or an error.
7. Only now your own code. Is the callback called? Write one line with get_logger().info().

CHANGE ONE THING, look, and write it down. Whoever changes five things at once may repair the robot and does not know why.

get_logger().info is better than print: the message gets a time, a node name and a level, and it can be recorded (topic /rosout).

ros2 doctor checks the installation and the network.

IF YOU ASK AN AI ASSISTANT for help, give it the output of steps 1 to 5. It cannot see your robot.`,
  );
  [
    ['1', 'Is the node alive?', 'ros2 node list', X.S],
    ['2', 'Same name, same type?', 'ros2 topic list -t', X.S],
    ['3', 'Does data flow?', 'ros2 topic hz /scan', X.S],
    ['4', 'Do the settings match?', 'ros2 topic info /scan -v', X.A],
    ['5', 'Does the content make sense?', 'ros2 topic echo --once /scan', X.T],
    ['6', 'Is there a way between the frames?', 'ros2 run tf2_ros tf2_echo map laser_link', X.T],
    ['7', 'Only now: your own code', 'self.get_logger().info(...)', X.G],
  ].forEach((r, i) => {
    const y = 1.35 + i * 0.66,
      ind = i * 0.25;
    D.card(s, 0.6 + ind, y, 12.13 - ind, 0.57);
    D.dot(s, 0.72 + ind, y + 0.07, 0.43, r[3], r[0], { fs: 16 });
    D.txt(s, r[1], { x: 1.35 + ind, y, w: 4.6, h: 0.57, fontSize: 18, bold: true, valign: 'middle' });
    s.addText(r[2], { x: 7.3, y, w: 5.35, h: 0.57, fontFace: 'Courier New', fontSize: 15, color: X.INK, valign: 'middle', margin: 0, isTextBox: true, objectName: 'Code' });
  });
  D.txt(s, 'Most steps take some seconds. **Change one thing, look, write it down.** Then the next step.', { x: 0.6, y: 6.12, w: 12.1, h: 0.45, fontSize: 18.5 });

  s = D.slide(
    'Title only',
    'Six cases for a robot detective',
    null,
    `DETECTIVE CASES (5 min)
Groups of two, one minute for each case. Every case uses something from this lecture. Sensors and motors are healthy in all six.

Ask for two things: a likely reason, and what they would look at first. A symptom can have several reasons. The answers name the one that we built in. The answers are on the next slide.

If there is little time, take cases 1, 2 and 6.

HINTS, if a group is stuck
1: read the two names aloud.
2: how many workers?
3: when is the number read?
4: whose clock?
5: who came first, the map or the screen?
6: how many programs write on the board /cmd_vel?`,
  );
  cases(
    s,
    [
      ['The navigator never moves', 'The list of topics shows **/scan** and **/Scan**.', X.S],
      ['The robot hesitates', 'It drives well, but it jerks as soon as a **person** is in the camera picture.', X.T],
      ['“Set parameter successful”', 'The command line reports success. The robot still stops at the **old distance**.', X.A],
      ['Only on the real robot', 'With two computers tf2 reports: **3.2 seconds** in the future.', X.S],
      ['No map on the second screen', 'The first screen shows the map. The second one, **started later**, stays empty.', X.T],
      ['The wheels stutter', 'Joystick and navigator run at the same time: **go, stop, go, stop.**', X.A],
    ],
    1.35, 2.22, 2.38, { fs: 17 },
  );
  D.txt(s, '**What is a likely reason, and what do you look at first?**', { x: 0.6, y: 6.15, w: 12.1, h: 0.42, fontSize: 19 });

  s = D.slide(
    'Title only',
    'Six cases: the answers',
    null,
    `ANSWERS (3 min)
1. Two boards. Capital letters count. Step 2 of the ladder.
2. The person detector and the driving share one worker. The detector needs longer as soon as there is a person to work on. A worker or a program of its own. How to be sure: print the run time of the detector, and compare it with the pauses that hz shows.
3. The program copied the value at the start. The parameter changes, the copy does not. (Another possible reason: the parameter was set in the wrong node. Check it with param get.)
4. Two computers, two clocks. Waiting does not help. Synchronise the clocks with chrony or PTP (A3).
5. The map was sent once, volatile. Transient local on both sides.
6. Two writers on /cmd_vel: the joystick node sends zeros all the time, the navigator sends a speed. topic info -v shows two writers, echo shows the zeros between the speeds. The wheels get both in turn. A small node in between decides who may drive. twist_mux is a ready package for this.

Ask at the end: "In which of the six cases did a program report an error?" Only in case 4.`,
  );
  D.table(
    s,
    [
      ['Case', 'Likely reason', 'Look at', 'Repair'],
      ['**1** Never moves', 'two boards: a capital letter', 'topic list', 'correct the name'],
      ['**2** Hesitates', 'one worker, one slow callback', 'topic hz: long pauses', 'a worker of its own'],
      ['**3** Old distance', 'the value was copied at the start', 'read the code', 'read it each time'],
      ['**4** 3.2 s in the future', 'two clocks', 'date, on both computers', 'synchronise the clocks'],
      ['**5** No map', 'sent once, volatile', 'topic info -v', 'transient local, both sides'],
      ['**6** Stutters', 'two writers on /cmd_vel', 'topic info -v', 'one node decides who drives'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.8, 3.45, 2.8, 3.08], fs: 17.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'Only in case 4 did a program report an error. In the other five there was no error message.', { x: 0.6, y: 5.85, w: 12.1, h: 0.45, fontSize: 19 });

  // ════════════════ exercise and end
  D.section('Exercise, summary, questions', '');

  s = D.slide(
    'Text left',
    'This week in simulation: the mail robot',
    [
      'Five nodes drive a robot along a corridor and up to a box. You do not need ROS 2: **tinyros.py** plays its role, with the same names.',
      '**1. Guess first,** because the first run starts by itself. The rule says: stop if the free way is less than 0.6 m. How far before the box does the robot stop?',
      '**2.** Unzip **C1_1_mail_robot.zip** and open **worlds/mail_robot.wbt**. A **control panel** opens in your browser. For each experiment: predict, then run.',
      '**3.** Start **replay.py** in a terminal: when would the recorded robot have stopped with another limit?',
    ],
    `THE EXERCISE (3 min)
THE GUESS comes before the first run, because the robot drives as soon as the world is open. Everybody writes down a number of centimetres. The solution is on the slide "What we measured". Do not say it here. The animation shows that the robot stops, but not how far before the box.

The animation is a recording of the exercise as delivered. The board shows the five nodes (teal while they work) and the map that the mapper draws: orange the walls, violet the way of the robot.

The control panel is on the next slide. Its numbers also stand at the top of the program controllers/mail/mail.py, with the names of the slide after that.

tinyros.py contains Node, publisher, subscription, timer, executor, transform buffer and bag, with the same names as in ROS 2. After reading it, the real ROS 2 is easier to understand.

The robot is moved by the program and not by wheels with friction, and time is simulated time. So your numbers should be very near to ours. The laser has a little noise (about 1 mm), but Webots uses the same random numbers in every run.

REPLAY: the recording of experiment 1 comes with the exercise (recordings/as_delivered.jsonl). For a limit of 0.4 m replay.py gives no answer: the navigator would still drive when the recorded robot stopped, and what comes later belongs to another drive. This is the limit of a replay from C1.3. The program compares each command with the recorded one and says up to which second the recording fits. Every run in Webots writes its messages to recordings/last_run.jsonl, and replay.py can play this file, too.

The folder ros2_version holds the same idea for a real ROS 2 (Python nodes, launch file, RViz). It needs an installation or a container and is optional.

Nothing is collected and nothing is graded.`,
  );
  await fig(s, G + 'C1_part1_slide41_simulation_ex1.gif', 'Recording: the mail robot drives through a corridor in Webots while a board shows its nodes and the map', {
    key: 'The board shows the five nodes and the map that they draw. **Watch which box goes dark, and what the robot does then.**',
  });

  // picture: C1_panel_pictures.py
  s = D.slide(
    'Text left wide',
    'The control panel sets the numbers for you',
    [
      'Open an experiment, choose what you expect, and press **Run**. Every finished run becomes a line in a table.',
      'Under **Your own values** you can change the numbers yourself. They also stand at the top of the program **mail.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. Put the browser beside the Webots window. "Fast" at the top runs the simulation faster than real time. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

THE CURVE below the map shows the time since the last command. It falls to 0 with every new command, ten times per second. A pause in the commands is a tooth that grows. When the run is finished, the map of the mapper appears as teal dots.

A SEVENTH NUMBER, SPEED, is 1 m/s. Experiment 8 is a task: how fast may the robot drive without touching the box? Calculate first: the robot needs 0.17 m for itself, a scan is 0.16 s old, and the next one comes up to 0.1 s later. The answer is in the notes of the slide "What we measured".

THE PROGRAM: whoever prefers it changes the numbers in controllers/mail/mail.py, saves the file and reloads the world. The panel never changes the file.`,
  );
  D.table(
    s,
    [
      ['In mail.py', 'Start value', 'What it is'],
      ['**STOP_AT**', '0.6 m', 'Less free way ahead: stop'],
      ['**VISION_TIME**', '0.0 s', 'Time for one picture'],
      ['**VISION_ALONE**', 'False', 'Own worker for the vision?'],
      ['**LASER_DIES_AT**', 'None', 'When the laser stops'],
      ['**WATCHDOG**', 'None', 'Silence until the wheels stop'],
      ['**USE_STAMP**', 'True', 'Mapper uses the time stamp'],
    ],
    { x: 0.6, y: 3.3, w: 6.1, colW: [1.95, 1.2, 2.95], fs: 14, rowH: 0.42 },
  );
  await D.fit(s, A + 'C1_part1_exercise_panel.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 2 is open. It says that the vision node now needs 0.6 seconds for one picture, asks whether this matters, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `PREDICT (3 min)
Do not show the next slide yet. Let every group write down one prediction for each row: where does the robot stop, or does it crash?

The numbers 1 to 6 are the numbers in the panel. The names in the second column are the constants at the top of mail.py. Number 7 in the panel belongs to the replay (STOP_AT = 1.2), number 8 is the task with the speed.

EXPLAIN THE NUMBERS: STOP_AT is the limit of the navigator: if the shortest of the 20 beams around straight ahead is below 0.6 m, it orders a stop. It measures from the laser, looks only ahead, and does not check while it turns at the corner. The robot drives 1 m/s. A scan is about 0.16 s old when it arrives, and a new one comes every 0.1 s.
VISION_TIME is the time that the vision node needs for one picture, once per second.
VISION_ALONE gives the vision node a worker of its own.
LASER_DIES_AT is the moment when the laser program stops.
WATCHDOG is the time after which the base driver stops the wheels when no command comes.
USE_STAMP decides whether the mapper asks for the position at the time of the scan.

The question for experiment 1 has a surprise in it: many say "at 0.6 m". This run started by itself, so its guess is on paper already.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Change', 'Think first'],
      ['**1**', 'nothing', 'STOP_AT is 0.6 m. Where does the robot stop?'],
      ['**2**', 'VISION_TIME = 0.6', 'Reading signs has nothing to do with driving. Or has it?'],
      ['**3**', 'as 2, and VISION_ALONE = True', 'What does a second worker change?'],
      ['**4**', 'LASER_DIES_AT = 6.0', 'What does the robot do without a laser?'],
      ['**5**', 'as 4, and WATCHDOG = 0.3', 'Where does it stop now?'],
      ['**6**', 'USE_STAMP = False', 'Does it drive differently? What happens to the map?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [1.7, 4.4, 6.03], fs: 18.5, rowH: [0.52, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, '**Write down your prediction before each run.** Then look at two things: where the robot stops, and what the console says.', 0.6, 5.85, 12.13, 0.9);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (4 min)
All values were measured in Webots R2027a with the exercise as delivered. Distances are from the laser in the middle of the robot. The robot has a radius of 17 cm.

1. The limit is 0.6 m and the robot stops at 0.40 m. Read it in the recording: one scan says 0.66 m, and this is not less than 0.6, so the robot drives on. The next one, 0.1 s later, says 0.56 m: stop. This scan is 0.16 s old, and the robot has driven 16 cm since then. 56 − 16 = 40 cm. (The program moves the robot directly. There is no braking distance in this simulation. A real robot needs even more space.) This is the delay of A1.
2. The vision node has no topic in common with the navigator. Still the robot crashes, because one worker runs both: two nodes, one worker. The navigator waits up to 600 ms for the worker. In this time it reads no scan and sends no command. The scans that came in between are gone: only the newest one waits.
3. A second worker, and the robot stops as in experiment 1.
4. and 5. Silence is no error message. With the watchdog the robot stops about 30 cm after the laser program died.
6. The robot drives as before, because the navigator does not use the map. Only the map is bad. This makes the mistake hard to find.

Ask: "In which experiment did a NODE report what was wrong?" In none. The console says "laser_driver has died" and "CRASH", but these lines come from the simulator, which sees everything. In a real corridor there is no such observer.

THE REPLAY: with STOP_AT = 1.2 it says that the robot stops at x = 4.00 m. Experiment 7 of the panel checks it in the simulator: the same place. Why there, so far from the box? In the corner the opposite wall is closer than 1.2 m.

HOW FAST? (experiment 8) In the worst case the robot drives 0.16 s + 0.1 s after the last scan that said "free": (0.6 − 0.17) m / (0.16 + 0.1) s = 1.65 m/s. In our runs 1.6 and 1.9 m/s stop, 2.2 and 2.5 m/s touch the box. Above 1.65 m/s it depends on where the robot is when the next scan is taken. A designer takes the worst case.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Result', 'Reason'],
      ['**1** as delivered', 'stops 40 cm before the box', 'old scan, 0.1 s until the next one'],
      ['**2** slow vision', '[[a|crash after 9.6 s]]', 'one worker: the navigator waits up to 0.6 s'],
      ['**3** a second worker', '[[k|stops 40 cm before the box]]', 'the navigator never waits'],
      ['**4** the laser dies', '[[a|crash after 9.6 s]]', 'the last command stays valid'],
      ['**5** with watchdog', '[[k|stops 0.3 s after the laser died]]', 'no scan, no command: stop'],
      ['**6** newest position', 'same drive, map error 0.3 → 5.9 cm', 'old scan, new position'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 4.6, 4.63], fs: 18, rowH: [0.52, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Every node did its own job. **The robot crashed because of the connection between them.** No node reported an error: the word CRASH comes from the simulator.', 0.6, 5.72, 12.13, 0.85);
  src(s, 'Measured with the exercise in Webots R2027a, December 2026.');

  s = D.slide(
    'Title only',
    'Same drive, same laser, two maps',
    null,
    `TWO MAPS (3 min)
Both pictures come from the exercise. The robot drove the same way. Only the constant USE_STAMP is different.

Left: every scan is drawn from the place where the robot was when it measured. Right: from the place where it was when the scan arrived, 0.16 seconds later.

Ask: "Where are the walls bad, and why there?" At the corner, because the robot turns there. 1.5 rad per second × 0.16 s = 0.24 rad, almost 14 degrees. In the 13 scans of the turn the average error is 19 cm, in the 93 others 4 cm.

THE QUESTION ON THE SLIDE: along the straight parts there is an error too, 16 cm in the direction of driving. You see it only at the walls at the ends of the corridor. They hold three of four wrong points, because the robot drives straight on most of the time. A side wall that is shifted along itself looks the same.

This observation returns in C4: a robot in a long corridor cannot tell from its laser how far it has come.

Average errors: 0.3 cm and 5.9 cm. More than 10 cm wrong: none and 26 percent of the points.`,
  );
  D.card(s, 0.6, 1.35, 5.95, 4.1);
  D.card(s, 6.78, 1.35, 5.95, 4.1);
  await D.fit(s, A + 'C1_part1_slide43_simulation_map_ok.png', 0.8, 1.5, 5.55, 3.8, 'Map of the corridor drawn with the position at the time of the scan: sharp walls');
  await D.fit(s, A + 'C1_part1_slide43_simulation_map_bad.png', 6.98, 1.5, 5.55, 3.8, 'Map of the corridor drawn with the newest position: smeared walls at the corner');
  D.txt(s, '[[k|USE_STAMP = True]]: average error 0.3 cm', { x: 0.85, y: 5.55, w: 5.5, h: 0.4, fontSize: 18 });
  D.txt(s, '[[a|USE_STAMP = False]]: average error 5.9 cm', { x: 7.03, y: 5.55, w: 5.6, h: 0.4, fontSize: 18 });
  D.txt(s, 'On the right, every fourth point is more than 10 cm wrong. In the turn the average error is 19 cm, in the other scans 4 cm. **Why are the long side walls sharp in both maps?** Think about the direction of the error.', { x: 0.6, y: 6.05, w: 12.1, h: 0.72, fontSize: 17.5 });

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask four students to say the sentence in their own words.

The thread: many programs become one robot when they agree about names, forms, places, times and settings. When one agreement is broken, there is often no error message.

NEXT, part 2: how does a speed command become a motor current? How do two computers find each other, and what happens on a bad radio? How does a small microcontroller take part? How do you test a robot program? And when is ROS the wrong choice?`,
  );
  H.takeaway(
    s,
    [
      ['C1.1', 'Many small programs talk through named topics. A stream is a topic, a short question is a service, a long job that can be cancelled is an action.', X.A],
      ['C1.1', 'A slow callback delays all others, and a dead node is silent. Give slow work its own worker, and give the motors a watchdog.', X.A],
      ['C1.2', 'A place needs a frame and a time. Ask where the sensor was when it measured.', X.S],
      ['C1.3', 'Record before you need it. If nothing arrives, check node, name, flow and settings before you read your own code.', X.T],
    ],
    1.1, 1.25,
  );

  H.quiz(
    [
      {
        name: 'talking',
        ask: [
          'Battery voltage, once per second: topic, service or action? Why?',
          'Why would you order “drive to the kitchen” as an action, and not as a service?',
          'A slow callback blocks the safety check for 0.4 s. The robot drives 0.5 m/s. How far does it drive without a check?',
          '“ros2 topic hz” shows 10 messages per second, your node gets nothing. What do you look at first?',
        ],
      },
      {
        name: 'places, times, recordings',
        ask: [
          'A robot turns 60° per second, and the program uses a position that is 0.2 s too new. How wrong is a wall at 4 m?',
          'A raw camera: 640 × 480 pixels, 3 bytes for each pixel, 15 pictures per second. How much data per minute?',
          'Why can a recording not say whether a new program reaches the goal?',
          'You want to avoid a box one metre ahead. In which frame do you store its place, odom or map?',
        ],
      },
    ],
    [
      '**Topic.** It is a stream, several nodes may read it, and no answer is needed.',
      'It takes long, you want to hear how it is going, and you want to be able to cancel it.',
      '0.5 m/s × 0.4 s = **0.20 m**.',
      'The settings: your reader asks for reliable, the writer offers best effort. **ros2 topic info -v** shows both sides.',
      '60° per second × 0.2 s = 12° = 0.209 rad. Times 4 m: **0.84 m**.',
      '640 × 480 × 3 = 921,600 bytes, × 15 = 13.8 MB per second, × 60 = **829 MB** per minute.',
      'The recorded robot does not react. After the first different decision the data no longer fit the new program.',
      '**odom.** It is smooth and precise for the next seconds. map can jump.',
    ],
    `ANSWERS (3 min)
1. An alarm and a screen can read the same topic. If the alarm is the only reader and must not miss a value: topic with the setting reliable.
2. A service gives no report in between and cannot be cancelled. The asking program would wait for minutes and not know why.
3. Speed times time. Add the braking distance for the real way.
4. The command line tool takes what is offered. Your node insists on reliable. If the settings match, go on with the ladder: is the callback called at all?
5. The angle in radians times the distance: this is the length of the arc, 0.838 m. The straight distance between the two places is 0.836 m.
6. 1 MB is here one million bytes. One hour: 49.8 GB.
7. The recording can say when the new program would have made its first different decision.
8. For a lamp that you mark for the caretaker the answer is map.`,
  );

  D.terms(
    [
      ['ROS 2', 'Robot Operating System, second version: libraries, message forms and tools that connect the programs of a robot.', 'C1.1'],
      ['Node', 'A program of a robot that does one job and talks to the others. (Several nodes can also share one program.)', 'C1.1'],
      ['Topic', 'A notice board with a name, for example /scan. Nodes write on it and read from it.', 'C1.1'],
      ['Message, type', 'One note on a topic, and the form that it fills in: fixed fields in a fixed order.', 'C1.1'],
      ['Publish, subscribe', 'To write messages on a topic, and to ask for all messages of a topic.', 'C1.1'],
      ['Service', 'A short question to one node with exactly one answer.', 'C1.1'],
      ['Action', 'A long job with a goal, regular reports and a result. It can be cancelled.', 'C1.1'],
      ['Client, server', 'The node that asks or orders, and the node that answers or does the work.', 'C1.1'],
      ['Driver', 'A program that speaks the language of one device and turns it into standard messages.', 'C1.1'],
      ['Callback', 'A function that ROS 2 calls when something happens: a message arrives, or a time is over.', 'C1.1'],
      ['Executor', 'The part of ROS 2 that calls the callbacks. Normally it has one worker, which does one job after the other.', 'C1.1'],
      ['Watchdog', 'A clock that stops the robot when no command has come for some time.', 'C1.1'],
      ['Parameter', 'A number or word with a name that can be changed from outside, without a change in the code.', 'C1.1'],
      ['Launch file', 'A list of nodes, names and parameters that starts a whole robot with one command.', 'C1.1'],
      ['Namespace', 'A first name for all topics of one robot, for example /robot1/scan.', 'C1.1'],
      ['Frame', 'An origin with three directions. Every place is measured from a frame.', 'C1.2'],
      ['Transform', 'Turn and shift: changes the numbers of a point from one frame into another.', 'C1.2'],
      ['tf2', 'The part of ROS 2 that keeps the tree of frames of the last ten seconds and answers questions about it.', 'C1.2'],
      ['base_link', 'The frame in the middle of the robot. It moves with the robot.', 'C1.2'],
      ['odom', 'The frame of the start, as the wheels remember it. The position in it is smooth, but it drifts.', 'C1.2'],
      ['map', 'The frame of the building. The position in it is corrected with the map, and then it may jump.', 'C1.2'],
      ['Stamp', 'The time in a message at which its data were measured.', 'C1.2'],
      ['URDF', 'A text file that describes the links and joints of a robot, with their lengths, shapes and masses.', 'C1.2'],
      ['RViz', 'A program that draws scans, maps, frames and paths in 3D, as the nodes compute them.', 'C1.2'],
      ['Bag', 'A recording: all messages of the chosen topics with their times. It can be played back.', 'C1.3'],
      ['Quality of service', 'The settings of a topic: may messages get lost, how many may wait, does a late reader get the last one?', 'C1.3'],
      ['Best effort, reliable', 'A lost message stays lost, or it is sent again and the later ones wait.', 'C1.3'],
      ['Queue, depth', 'The messages that wait for a slow reader, and how many of them may wait.', 'C1.3'],
      ['Volatile, transient local', 'A late reader gets nothing old, or it gets the last messages of the writer.', 'C1.3'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: [
          'rep103', 'nasa_mco', 'macenski2022', ['rosdistro', 'lyrical/distribution.yaml, commit 2470d29'], 'lyrical_release', 'endoflife_ros2', 'endoflife_ros1', ['nav2_docs', 'Feedback of NavigateToPose'], 'geometry2',
          'ros2_diff_drive', 'demarinis2019', 'ros2_docs_security', 'rep105', 'kvkk6698', 'eu2016-679', 'ros2_docs_qos',
        ],
      },
      {
        head: 'Go deeper',
        ids: ['ros2_lifecycle_design', 'ros2_actions_design', 'ros2_docs_sync', 'ros2_docs_executors', 'casini2019', 'ros2_docs_domain', 'lyrical_notes', 'mcap_spec', 'rosbag2_readme', 'foote2013'],
      },
      { head: 'To read and try next', ids: [['ros_docs', 'The tutorials for beginners first'], ['foxglove', 'Shows recordings in the browser'], ['docker_ros', 'Try ROS 2 without an installation: docker run -it ros:lyrical']] },
      {
        head: 'Models and icons (own measurements: see the notes)',
        ids: [['menagerie', 'The title picture'], ['turtlebot3', 'The small robot at the start of C1.2'], 'material_icons'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at DataCite or on the page itself.

All terminal output comes from ROS 2 Lyrical Luth, installed from the RoboStack packages, with a small simulated robot in Python (robot.py). After these recordings we corrected robot.py: last angle, time stamp and place of the laser. The new version has not run with ROS 2 yet, and the recordings were not made again. Some lines were left out. On your computer the times will be a little different, the effects will be the same. The programs are in C1/C1_ros2_programs, the results in C1/C1_part1_measurements.json. The mail robot was measured in Webots R2027a, the other simulations are small Python programs.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );
};
