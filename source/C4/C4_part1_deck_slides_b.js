// second part of deck C4_1: C4.3, C4.4, exercise, closing
module.exports = async (H, J, M) => {
  const { D, X, A, G, src, opener, big, rows, fig, formula, cites, lines, takeaway } = H;
  let s;
  const pct = (k) => Math.round(M[k].right / 2) + '%'; // 200 drives each

  // ════════════════ C4.3
  D.section('C4.3 Map, localise, navigate', 'C4.3');
  s = opener(
    'C4.3',
    'From the first scan to “go to the dinosaur”',
    ['A building gets its robot. First somebody drives it around, then the robot finds its place every morning, then it drives alone.'],
    'About 50 minutes',
    `TRANSITION (1 min)
The animation: the robot drives through the finished map. The orange area is what the laser sees now. The violet dots are guesses of a particle filter: places where the robot could be. At the beginning they are spread, after a few metres they agree.

The names in this topic (slam_toolbox, AMCL, Nav2) stand in many job offers and tutorials. We use ROS 2 as the example, because it is open and free. The steps are similar in commercial systems.

If the class has not seen C1: ROS 2 is a set of programs that send messages to each other.`,
  );
  await D.fit(s, G + 'C4_part1_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot drives through a finished map, a cloud of violet guesses around it becomes small');

  s = D.slide(
    'Title only',
    'A new building in four steps',
    null,
    `FOUR STEPS (2 min)
1 DRIVE AND DRAW. A person drives the robot with a joystick through all rooms. A SLAM program (C4.2) draws the map.
2 SAVE AND REPAIR. Two small files. Usually a person cleans the map in a paint program: ghosts of visitors out, a line in front of the glass wall.
3 FIND THE PLACE. Another day the robot is switched on. It loads the map and has to find out where it stands.
4 DRIVE. The robot plans a way and follows it. Somebody has to say the goal: a click, an app, a program, a language model.

Ask: "Can the robot skip step 1 and do everything at the same time?" Yes, Nav2 can run together with SLAM. For daily service a fixed, checked map is usual: a map that changes by itself is hard to test.`,
  );
  rows(
    s,
    [
      ['1  Drive and draw', 'A person drives the robot through all rooms. The SLAM program draws the map.', X.S],
      ['2  Save and repair', 'The map becomes two files. A person removes ghosts and draws what the laser cannot see.', X.INK],
      ['3  Find the place', 'Every morning the robot loads the map, compares its scan with it and finds its place.', X.T],
      ['4  Drive to a goal', 'Plan a way, follow it, avoid people. The goal is a point on the map.', X.A],
    ],
    0.6, 1.4, 12.13, 0.98, 0.14, 3.6, { f1: 21, f2: 18.5 },
  );
  D.txt(s, 'Steps 1 and 2 happen once. Steps 3 and 4 happen **every day**.', { x: 0.6, y: 5.95, w: 12.1, h: 0.6, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Title only',
    'The same four steps as commands',
    null,
    `COMMANDS (3 min)
Names and arguments were checked in the source code of slam_toolbox 2.10 and Nav2 1.5.4 for ROS 2 Lyrical in December 2026. Versions change, so look into the documentation before you start.

SAFETY: from step 3 on the motors can move. A click on the map is enough. Before that: wheels off the floor for the first test, and nobody within reach of the robot, also later on the floor. A hand at the emergency stop is an additional measure. It replaces no other protection.

use_sim_time:=false. This launch file of slam_toolbox expects the clock of a simulator (its default is true). On a real robot without this argument the program waits for a clock that never comes, and no map appears. The start file of Nav2 is the other way round: its default is the real clock. RViz (step 4) has a clock setting of its own, and its default is the real clock, too. So in a simulation leave the argument out in step 1 and write use_sim_time:=true in step 3 and in step 4. All programs must use the same clock.

Between step 2 and step 3 stop the program of step 1. Otherwise two programs send the arrow from map to odom.

STEP 4: rviz_launch.py opens the program RViz with the buttons of Nav2. First click "2D Pose Estimate" and show where the robot stands and where it looks. Check that the scan lies on the walls. Only then use "Nav2 Goal".

$HOME and not ~: after ":=" the shell does not replace the ~, and the program needs the full path.

The laser and the motors need their own start file before that. bringup_launch.py starts the localisation (AMCL), the planner, the controller and the program that switches them on.

If the saver answers "Failed to spin map subscription", the map came too late. Add at the end: --ros-args -p save_map_timeout:=15.0`,
  );
  D.code(
    s,
    `# 1  drive and draw. A person drives with a joystick or the keyboard
ros2 launch slam_toolbox online_async_launch.py use_sim_time:=false

# 2  save. This writes museum.pgm and museum.yaml. Then stop program 1
ros2 run nav2_map_server map_saver_cli -f $HOME/museum

# 3  the next day: load the map, find the place, get ready to drive
ros2 launch nav2_bringup bringup_launch.py map:=$HOME/museum.yaml

# 4  first "2D Pose Estimate": where am I? Then "Nav2 Goal"
ros2 launch nav2_bringup rviz_launch.py`,
    0.6, 1.35, 12.13, 3.6, 16.5,
  );
  D.card(s, 0.6, 5.1, 12.13, 1.4);
  D.txt(
    s,
    ['[[a|From step 3 on the robot can move by itself.]] First test: wheels off the floor, nobody within reach. In addition: a hand at the emergency stop.', 'In a simulation: leave out use_sim_time in step 1, and add **use_sim_time:=true** in steps 3 and 4.'],
    { x: 0.85, y: 5.1, w: 11.6, h: 1.4, fontSize: 18, valign: 'middle', paraSpaceAfter: 5 },
  );
  src(s, `For ROS 2 Lyrical, December 2026: ${cites('slam_toolbox_repo', 'nav2_docs')}`);

  s = D.slide(
    'Title only',
    'How to drive when you make a map',
    null,
    `GOOD MAPPING (3 min)
Many bad maps come from the drive, not from the program.

SLOWLY IN CURVES: one turn of the laser takes 0.1 s if it turns 10 times per second. If the robot turns at 60 degrees per second, the scan is bent by 6 degrees. At 5 m distance this is half a metre (0.52 m). Good programs calculate the bend out, but only as well as they know the movement.

SMALL LOOPS: first a small round, then the next one. Every closed loop takes the drift away.

GLASS: the laser does not see it (A3.2). Draw it into the map afterwards. For STAIRS a drawn line is no protection: a robot that is lost does not know where the line is. It needs a sensor that looks down and stops the motors.

PEOPLE: come in the evening. This is why the exercise is called "the museum at night".

Ask: "How do you check a map?" Measure one long distance in the building with a tape and compare. Look for double walls and for corners that are not right.`,
  );
  rows(
    s,
    [
      ['Turn slowly', 'At 60° per second a scan of 0.1 s is bent by 6°. At a distance of 5 m that is **half a metre**.', X.S],
      ['Close small loops', 'Come back to a known place early and often. Then the drift stays small.', X.T],
      ['Give the laser corners', 'In a long smooth corridor put some boxes on the floor while you map.', X.INK],
      ['Come when it is empty', 'People who stand still become walls.', X.P],
      ['Draw glass and stairs', 'The laser does not see them. Stairs also need a sensor that looks down.', X.A],
    ],
    0.6, 1.35, 12.13, 0.92, 0.12, 3.6, { f1: 20, f2: 18.5 },
  );

  s = D.slide(
    'Text left',
    'The map is a picture and a text file',
    [
      'The saved map is a grey picture. You can open it in a paint program and repair it.',
      'Black is wall, white is free. Grey means: **not enough evidence yet**. No beam came there, or too few.',
      'A small text file says how large a pixel is and where the picture lies:',
    ],
    `MAP FILES (3 min)
The picture was written by this week's exercise: 180 x 140 pixels. The orange square is the pixel of the next slide.

PGM is a very simple picture format: one byte for each pixel. 0 is black, 254 white, 205 the grey for "unknown".

WHAT GREY MEANS: no beam came there, or too few. In this picture 423 of the 8,909 grey pixels are squares that some beam has touched. The exercise writes a white pixel only below -0.6 points and a black one only above 0.6. One passing beam gives -0.40: still grey. Two give -0.80: white. (The board in the Webots window is less careful. It uses 0.3, so that you see changes early.)

THE TEXT FILE: resolution is the side of a pixel in metres. origin is the place of the lower left corner of the picture on the map. occupied_thresh and free_thresh are limits for the darkness of a pixel, from 0 (white) to 1 (black). Nav2 sees only the picture. It knows nothing about points or beams.

WHY 0.196? The grey 205 has the darkness (255 - 205) / 255 = 0.1961. Only what is lighter counts as free, so grey stays "unknown". Many old examples have free_thresh: 0.25. Then the program reads all grey pixels as free floor, and the robot may plan a way through rooms that nobody has seen. Nav2 writes 0.196 today.

Ask: "What is missing in these files?" The date, the floor, who made it, and how sure each pixel is. Put at least date and floor into the file name.`,
  );
  D.code(
    s,
    `image: museum.pgm
mode: trinary
resolution: 0.05
origin: [-0.5, -0.5, 0]
negate: 0
occupied_thresh: 0.65
free_thresh: 0.196`,
    0.6, 3.75, 4.75, 2.6, 16,
  );
  await fig(s, A + 'C4_part1_topic3_mapfile.png', 'The map of the exercise as a pixel picture: black walls, white floor, grey where there is not enough evidence. One pixel is marked in orange');
  src(s, `File format and limits: ${cites('nav2_mapserver')}`, 0.6, 6.55, 4.9);

  s = D.slide(
    'Text left',
    'From a pixel to a place',
    [
      'A pixel lies in column 100 and in row 40, counted **from below**. Where is that in the building?',
      'Pixels are counted from 0, and we want the middle of the pixel: so 100.5 and 40.5.',
      'One pixel is 0.05 m wide. The corner of the picture lies at (−0.5, −0.5).',
      'Careful: picture programs count rows **from the top**. Whoever forgets it gets a museum that stands on its head.',
    ],
    `PIXEL TO PLACE (2 min)
Let the class calculate before you show the numbers. It is the orange pixel of the last slide, in the south hall.

x = -0.5 + 100.5 x 0.05 = 4.525 m. y = -0.5 + 40.5 x 0.05 = 1.525 m.

The picture has 140 rows. Row 40 from below is row 139 - 40 = 99 from the top.

Ask: "Which pixel belongs to the point (2.0, 1.0)?" Column (2.0 + 0.5) / 0.05 = 50, row (1.0 + 0.5) / 0.05 = 30 from below. Round down if the result has decimals.

If the third number of origin is not 0, the picture is turned, and you need a rotation as well (A2).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.3);
  D.txt(s, ['place = corner + (number + 0.5) × size of a pixel', '**x** = −0.5 + 100.5 × 0.05 = [[s|4.53 m]]', '**y** = −0.5 + 40.5 × 0.05 = [[s|1.53 m]]'], { x: 6.0, y: 1.45, w: 6.45, h: 3.1, fontSize: 23, valign: 'middle', paraSpaceAfter: 14 });
  D.table(
    s,
    [
      ['Counted', 'Row of the pixel'],
      ['from below, as in the map', '40'],
      ['from the top, as in a picture of 140 rows', '139 − 40 = **99**'],
    ],
    { x: 5.7, y: 4.95, w: 7.03, colW: [4.6, 2.43], fs: 17, rowH: [0.45, 0.5, 0.5] },
  );

  s = D.slide(
    'Text left',
    'Next morning: where am I on this map?',
    [
      'The robot is switched on. It has the map, but it does not know where it stands.',
      'It makes **1,200 guesses**, spread over the whole building. Each guess is a place and a direction.',
      'You know the three steps from C3.4:',
      '**Move** every guess as the wheels say.',
      '**Weigh** it: does the scan fit here?',
      '**Draw again**: good guesses are copied, bad ones disappear.',
    ],
    `PARTICLE FILTER ON A MAP (3 min)
C3.4 explains the filter. Here we watch it in a building.

Let the animation run twice. Black: the true robot. Orange: the guesses. On the right the program counts how many guesses are around the robot (within 1 m), how many are at the "twin place", and how many elsewhere. In this drive the twin place even has more guesses for a while. After 6 m it has lost.

First question: "Why are there two clouds?" Turn the plan of the museum by half a turn: it looks almost the same. In the twin place the laser sees almost the same walls. Second question: "What did the robot have to do to find out?" Move.

THE MAP is a second one, made for this test: drawn from the true places, with 720 beams that have no error. So the errors of a SLAM map are not part of our numbers. The robot itself has its normal laser: 90 beams, 3.5 m, 5 cm.

The program of Nav2 is called AMCL, adaptive Monte Carlo localisation. "Adaptive" means: many guesses while the robot is unsure, few when it is sure (500 to 2,000 by default).

LINK TO MACHINE LEARNING: many candidates, a score, selection, small random changes. This is how an evolutionary algorithm works.`,
  );
  await fig(s, G + 'C4_part1_topic3_run.gif', 'Animation: 1,200 guesses cover the whole map. After one metre two clouds are left, one around the robot and one at the opposite side. After about six metres only the right one remains', {
    key: 'For some metres there are two clouds: the scan fits at **two places**.',
    src: `Particle filter on a map: ${cites('dellaert1999')}. Own simulation on an exact map`,
  });

  s = D.slide(
    'Title only',
    'Weigh: does the scan fit here?',
    null,
    `WEIGH (3 min)
The same scan, laid on the map at three guesses.

HOW THE WEIGHT IS CALCULATED: for each beam look how far its end is from the next wall. A distance above 80 cm counts as 80 cm. Small distances give a large weight. In this scan 65 of the 90 beams brought an answer.

Guess A lies 1 cm beside the true place. The distance is not zero, because the laser itself has an error of 5 cm.
Guess B is the twin place. Only the vase and the statue are different, so its scan fits almost as well.
Guess C lies in the wrong hall. Many beams end in the middle of the floor.

The weights of the three are scaled so that they add up to 1.

Ask: "Which guess would you delete?" C. "And B?" Not yet. One scan is not enough to decide.

Why does a difference of 0.7 cm make 0.58 and 0.42? C4.G6 has the formula.`,
  );
  await D.fit(s, A + 'C4_part1_topic3_weigh.png', 0.6, 1.3, 12.13, 4.4, 'The same scan drawn on the map at three guesses. At A and B the points lie on the walls, at C they do not. Weights 0.58, 0.42 and 0');
  D.txt(s, 'A is right. B is the **twin place** on the other side of the museum. One scan cannot tell them apart.', { x: 0.6, y: 5.85, w: 12.13, h: 0.7, fontSize: 20, align: 'center', valign: 'middle' });
  D.deeper(s, 'C4.G6', 'The filter on a map');

  s = D.slide(
    'Text left',
    'Draw again: good guesses get copies',
    [
      'Ten guesses with ten weights. Now the robot draws ten new ones.',
      'A guess with a large weight is drawn several times. A guess with a small weight is usually not drawn at all.',
      'After that all ten count the same. The knowledge is no longer in the weights but in the **crowd**.',
      'Then every copy moves a little differently, and they spread again.',
    ],
    `DRAW AGAIN (2 min)
The weights add up to 1. The number of copies was calculated with one random number, as robots do it (C4.G6 shows the code).

Expected copies = weight x 10. C with 0.28 should get 2.8 copies and got 3. B with 0.05 should get half a copy. It was lucky.

DEMONSTRATION: ten students stand in the room and each says a number between 1 and 5 for "how well do I see the board". Those with 1 sit down, those with 5 get a neighbour.

THE DANGER: A, F, G and J are gone. If one of them was right, no other guess can become it. The next slides show what follows from that.

Ask: "Why not keep only the best one?" Because one scan can deceive. The crowd keeps several possibilities alive.`,
  );
  await fig(s, A + 'C4_part1_topic3_draw.png', 'Ten bars with the weights of ten guesses. Below, the copies after drawing: guesses C and H get three copies, four guesses get none', {
    key: 'What is not drawn is gone. **The filter forgets for ever.**',
  });

  s = D.slide(
    'Text left',
    'Sure and wrong',
    [
      'How often does this work? We let the robot start **200 times** at a random place and drive 18 m.',
      '1,200 guesses find the right place in 110 of 200 drives. That is **55%**.',
      'In almost all other drives the guesses are close together, **at a wrong place**. The robot is sure, and it is wrong.',
      'If the robot knows roughly where it starts, 300 guesses are enough: 200 of 200.',
    ],
    `SURE AND WRONG (3 min)
We look at the last five steps of each drive. The robot is "sure" if half of all guesses lie within 50 cm of their middle. "Right": sure, and this middle is less than 50 cm from the true place. (In all these drives the direction was right too, within 10 degrees.) "Sure and wrong": the middle is elsewhere. "Not decided": the guesses are still spread.

With 1,200 guesses: 110 right, 88 sure and wrong, 2 not decided. 50 of the 88 wrong ones stand at the twin place.

START KNOWN: a person enters the start with a typical error of 50 cm in each direction and 15 degrees, and the guesses are spread by the same amount around this entry.

This is a result of our small program with an exact map of a museum that is almost symmetric. It says nothing about the quality of AMCL.

THE IMPORTANT SENTENCE for engineers: the size of the cloud says how much the guesses agree. It does not say that they are right. The same is true for the scores of a neural network (C3.5).

WHAT ROBOTS DO: they start at the charging station, so they know the place. Or a person clicks on the map (button "2D Pose Estimate" in RViz).

Ask: "Which buildings look the same in several places?" Hotels, hospitals, car parks, ships. Many of the places where service robots work.`,
  );
  D.table(
    s,
    [
      ['Guesses', 'Right place', 'Sure and wrong', 'Not decided'],
      ['300', '63', '129', '8'],
      ['1,200', '**110**', '**88**', '2'],
      ['5,000', '174', '26', '0'],
      ['20,000', '198', '2', '0'],
      ['**300, start known**', '**200**', '0', '0'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.35, 1.5, 1.68, 1.5], fs: 17, rowH: [0.75, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 5.4, 7.03, 1.0);
  D.txt(s, 'Tell the robot where it starts. That is worth more than thousands of guesses.', { x: 5.95, y: 5.4, w: 6.55, h: 1.0, fontSize: 19, valign: 'middle' });
  src(s, 'Own simulation on an exact map, 200 drives in each line. Start known: typical error 0.5 m in each direction, 15°', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Two places that look alike',
    [
      'A is in the north hall, B in the south hall. Turned by half a turn, the walls are the same. Only the statue and the vase differ.',
      'Of 65 beams with an answer, only 10 differ by more than 5 cm. What helps?',
      '**Knowing the start.**',
      '**A thing that exists only once**: the camera sees the dinosaur.',
      '**Fresh guesses**: if no guess is left at the right place, seeing the dinosaur does not help either.',
    ],
    `TWINS (3 min)
The two scans on the right are drawn as the robot sees them: the robot in the middle, looking to the right. The largest difference of a beam is 1.18 m, at the statue. If the robot waits and takes more scans, this small hint grows. But the map has errors too, and the right guesses may be lost before enough hints have come. So waiting is a weak help.

MEASURED with 1,200 guesses, unknown start, 33 m of driving, 200 drives for each line: nothing extra 110 right. The camera recognises the dinosaur when it is closer than 4 m, at most 45 degrees to the side, and not hidden: 115. (Wheels and scans are the same as without the camera.) Every step 5 percent of the guesses are thrown at random places: 183. Both together: 191.

So the dinosaur alone brings almost nothing! Why? We looked at the moment when the robot sees it for the first time. In 85 of the 200 drives no guess was left within 1 m of the robot. In exactly so many drives the robot ends at a wrong place. With fresh guesses it was 9 of 200. This is the danger of drawing again.

Ask: "Should the robot drive to the dinosaur first, to be sure, or straight to its goal?" Being sure costs time. Being wrong costs more. Lecture C8 (Deciding under uncertainty) takes up exactly this question with this museum.`,
  );
  await fig(s, A + 'C4_part1_topic3_twins.png', 'Left the map with two places A and B on opposite sides. Right the two scans, which look almost the same', {});
  D.table(
    s,
    [
      ['Help for 1,200 guesses, start unknown', 'Right, of 200'],
      ['none', '110'],
      ['camera sees the dinosaur', '115'],
      ['5% fresh random guesses in every step', '183'],
      ['**both**', '**191**'],
    ],
    { x: 5.7, y: 4.62, w: 7.03, colW: [5.2, 1.83], fs: 15.5, rowH: [0.37, 0.37, 0.37, 0.37, 0.37] },
  );
  src(s, 'Own simulation, 200 drives per line, 33 m each', 5.7, 6.58, 7.03);

  s = D.slide(
    'Text left',
    'Somebody carries the robot away',
    [
      'The robot knows its place. Then a cleaner lifts it and puts it down on the other side. The wheels notice nothing.',
      'This is the **kidnapped robot** (C3.4).',
      'Left: all guesses stay together. The robot does not find its place again.',
      'Right: in every step 5% of the guesses are thrown at random places. After a few metres one of them fits, and the crowd moves over.',
    ],
    `KIDNAPPED (3 min)
Both drives are the same, with the same laser and the same wheels. The robot starts in the south hall and is carried to the north hall. We show a drive in which the fresh guesses helped after 4.5 m, as in the middle case below.

MEASURED in 200 drives each: without fresh guesses the robot found its place again in 0 cases, with 5 percent in 162 (81 percent). Half of these needed at most 4.5 m of driving. In 32 of the other 38 it settled at the twin place.

The price: some guesses are always elsewhere. In a quiet building they waste a little computing time, and sometimes they win by accident.

FOR USERS OF NAV2: AMCL can throw fresh guesses, but this is switched off by default (recovery_alpha_slow and recovery_alpha_fast are 0.0). So a robot that was carried away usually needs a person who sets the place again.

Ask: "When does this happen to a real robot?" Somebody pushes it aside, a lift brings it to another floor, a wheel slips on a wet floor.`,
  );
  await fig(s, G + 'C4_part1_topic3_carried.gif', 'Animation: the robot is carried to the opposite hall. Without fresh guesses the cloud stays wrong. With 5 per cent fresh guesses it jumps to the robot after 4.5 metres', {
    key: 'Found again: **0 of 200** without fresh guesses, **162 of 200** with 5%.',
    src: `Fresh guesses: ${cites('thrun2001')}. Default values of AMCL: ${cites('nav2_amcl')}`,
  });
  D.deeper(s, 'C4.G10', 'Enough and fresh guesses');

  s = D.slide(
    'Text left',
    'Smooth or right? Keep both answers',
    [
      'The robot has two answers to “where am I?”',
      '[[a|The wheels:]] smooth, without jumps. But after 26 m they are wrong by 2.8 m.',
      '[[s|The map:]] never wrong by more than 4 cm in this drive. But at every correction the answer **jumps** a few centimetres.',
      'Jumps are bad for the steering: the wheels would jerk each time.',
      'So the robot keeps both. It steers with the smooth one and plans with the right one.',
    ],
    `TWO ANSWERS (3 min)
The teal curve is not zero, but on this scale it looks like it: largest error 3.7 cm, mean 1.3 cm. The largest jump from one moment to the next was 7.7 cm, while the robot itself moves 5 cm in this time.

A PICTURE FOR THE CLASS: a passenger walks on a ship. His steps on the deck are smooth and exact. The ship drifts slowly. When the captain gets a new position from the satellite, the ship jumps on the sea chart. The passenger feels nothing.

Ask: "Which of the two do you use to drive around a chair that you see now?" The smooth one. The chair and the robot are close together, so a slow drift does not matter. "And to find the way to the dinosaur?" The one on the map.`,
  );
  await fig(s, G + 'C4_part1_topic3_tf.gif', 'Animation: the path from the wheels leaves the true path more and more, the corrected path stays on it. The error of the wheels grows to 280 centimetres, the corrected one stays near zero', {
    key: 'Near things: use the **smooth** answer. Far goals: use the **right** one.',
    src: 'Own simulation',
  });

  s = D.slide(
    'Text left',
    'Two arrows lead to the robot',
    [
      'ROS 2 stores both answers as a chain of two arrows (frames, A2).',
      '[[s|map → odom]] is the correction. The localisation changes it from time to time. It may jump.',
      '[[a|odom → robot]] comes from the wheels. It is smooth.',
      'Together: (−0.8, 0.6) + (6.0, 2.0) = **(5.2, 2.6)** on the map.',
      'Only one program may own each arrow. If SLAM and localisation run together, the robot flickers between two places.',
    ],
    `MAP, ODOM, ROBOT (3 min)
"odom" is the place where the wheels started to count. If they made no mistake, map to odom would never change.

The addition works only because the two frames have the same direction in this example. If they are turned against each other, the second arrow has to be turned first. C4.G7 calculates such a case.

The names are fixed in REP 105, a document of the ROS community. The frame of the robot is called base_link. (The example file of AMCL uses base_footprint, the same place on the floor.)

Ask: "The localisation corrects the robot by 10 cm to the left. Which arrow changes?" Only map to odom. The controller works in odom and feels nothing.

A FREQUENT MISTAKE: AMCL and slam_toolbox run at the same time. Both publish map to odom.`,
  );
  await fig(s, A + 'C4_part1_topic3_arrows.png', 'Two arrows on a grid: from the corner of the map to the point odom, and from odom to the robot', {
    key: 'place = correction from the map + way counted by the wheels',
    src: `Names of the frames: ${cites('rep105')}`,
  });
  D.deeper(s, 'C4.G7', 'Frames and parameters');

  s = D.slide(
    'Title only',
    'Preview: the programs that drive',
    null,
    `PREVIEW OF NAV2 (3 min)
This is a first look. The students do not have to understand the methods yet. They should know the names and one sentence for each. C5 explains the search for a path, B1 and C5 the controller, C6 the behaviour tree.

THE FLOW: goal, conductor, planner, controller, wheels. Planner, controller and helpers read the map of costs. AMCL does not: it compares the scan with the saved map.

THE NAMES in Nav2: the conductor is the BT navigator (BT: behaviour tree, C6.2), the helpers are behaviors. There are more programs, for example a smoother that rounds the path.

The conductor reads a small text file. In the usual one it decides once per second: a new path, or keep the old one? It keeps the old one only if the goal is the same, is near, and the rest of the path is still free. If something fails, it clears the map of costs, turns on the spot, waits 5 seconds, or drives back 30 cm. After several failures it gives up and reports.

Planner, controller and helpers can load different methods as plug-ins. The pattern is worth copying: a fixed interface, exchangeable methods.

Ask: "Why are planner and controller two programs?" One thinks about the building, the other about the next two seconds. C4.4 comes back to it.`,
  );
  D.txt(s, 'Nav2 is the navigation package of ROS 2. **Today one sentence for each of its programs is enough.**', { x: 0.6, y: 1.25, w: 12.13, h: 0.6, fontSize: 19, valign: 'middle' });
  D.table(
    s,
    [
      ['Program', 'Its job in one line', 'Explained in'],
      ['[[t|Conductor (BT navigator)]]', 'Decides who works next, and what to do when something fails', 'C6.2'],
      ['[[s|Planner]]', 'Searches a way from here to the goal, through the whole building', 'C5.1, C5.2'],
      ['[[a|Controller]]', 'Calculates speed and turning, 20 times per second', 'B1.7, C5.3'],
      ['**Helpers (behaviors)**', 'Free a robot that is stuck: wait, turn, drive back a little', 'C6.2'],
      ['**Costmap**', 'A number for every square: how unpleasant is this place?', 'C4.4, today'],
      ['**Localisation (AMCL)**', 'The guesses of the last slides: where am I on the map?', 'C4.3, today'],
    ],
    { x: 0.6, y: 1.95, w: 12.13, colW: [3.35, 6.58, 2.2], fs: 18, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  src(s, `Nav2: ${cites('macenski2020', 'nav2_docs')}`);

  s = D.slide(
    'Text left',
    'A goal in a few lines of Python',
    [
      'A small list knows where the exhibits are: x, y and the direction in which the robot should look.',
      'The robot gets a first guess of its place, then a goal. **make_pose** and **stop_pressed** are your own functions (book, C4.3).',
      'While it drives, the loop can do other things: watch the battery, say “excuse me”, stop.',
      'A language model could choose a name from the list. It should not send wheel speeds.',
      '[[a|This program moves a real robot.]] Nobody is within reach of it. The emergency stop is only an additional measure.',
    ],
    `CODE (3 min)
The library nav2_simple_commander is a part of Nav2. make_pose() and stop_pressed() are your own functions. make_pose fills a PoseStamped message with the frame "map", x, y and the direction as a quaternion (A2.7). The book has the listing. It was tested with the messages of ROS 2 Lyrical.

Go through the lines:
setInitialPose: the first guess for the localisation. Without it the robot may be sure and wrong.
waitUntilNav2Active: all programs are started.
goToPose: sends the goal, waits until Nav2 has accepted or refused it, and returns while the robot drives. It is an action (C1). If Nav2 is not running, it waits, and the loop with stop_pressed has not started yet. If the goal is refused, it returns None. Check this in a real program.
isTaskComplete: waits 0.1 s at most, so the loop runs about ten times per second.
cancelTask: every program that moves a robot needs a way to stop. A software stop does not replace the emergency stop button, and the button replaces no other protection: during a test nobody is within reach of the robot.

The goal of the dinosaur is 85 cm in front of its block. A goal inside the block would never be reached.

STATUS: the method names were checked in the source code for ROS 2 Lyrical in December 2026. Such a program was run in the small simulator of Nav2 1.5.2 with another map. It was not run on a real robot.`,
  );
  D.code(
    s,
    `import rclpy
from nav2_simple_commander.robot_navigator import (
    BasicNavigator)

PLACES = {"dinosaur": (2.4, 6.6, 3.14),
          "rocket":   (13.4, 7.9, 0.53)}

rclpy.init()
nav = BasicNavigator()
nav.setInitialPose(make_pose(2.6, 1.9, 0.0))
nav.waitUntilNav2Active()
nav.goToPose(make_pose(*PLACES["dinosaur"]))

while not nav.isTaskComplete():
    if stop_pressed():
        nav.cancelTask()
print(nav.getResult())`,
    5.7, 1.35, 7.03, 4.9, 14,
  );
  src(s, `Library: ${cites('nav2_docs')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'The robot does not drive: five clues',
    null,
    `CLUES (4 min)
Play it as a game: read the clue, let groups of two guess the reason, then show the row.

1 Test: turn on the spot. The walls on the screen must stand still. If they turn with the robot, nobody tells the map that the robot turns: the frame "odom" does not get the turning of the wheels, gets it with the wrong sign, or RViz uses the robot as its fixed frame. A laser that is mounted at a slightly wrong angle looks different: the walls stand still, but they are turned against the map by a constant angle.
2 Double walls: the loop was not closed, or somebody carried the robot while it was mapping.
3 Sure and wrong. A person sets the place again.
4 "No valid path": the entered radius of the robot is larger than half of the door, or a ghost stands in the door (C4.4). The soft distance alone does not close a door, it only makes it expensive.
5 "Extrapolation into the future": the clock of one computer is ahead (A3.6).

GENERAL METHOD: look at the picture before you change a number. Map, scan and costmap on top of each other show many problems at one glance. The program for it is RViz.

Ask: "The robot does not find its place in a hall that was rebuilt last week. Which clue would you see?" Number 3: the scan does not lie on the walls of the map.`,
  );
  D.table(
    s,
    [
      ['What you see on the screen', 'Usual reason', 'What to do'],
      ['The walls turn together with the robot', 'The turning is missing in “odom”, or RViz follows the robot', 'Check the fixed frame and the wheels'],
      ['Walls appear twice', 'No loop was closed', 'Map again, with small loops'],
      ['The scan does not lie on the walls', 'Sure and wrong', 'Tell the robot where it is'],
      ['“No valid path” through an open door', 'Robot entered too large, or a ghost in the door', 'Check the radius, delete the ghost'],
      ['“Extrapolation into the future”', 'Two clocks do not agree', 'Synchronise the clocks (A3.6)'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 4.1, 3.63], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'First look at map, scan and costmap **on one picture**. Then change numbers.', { x: 0.6, y: 5.75, w: 12.1, h: 0.7, fontSize: 20, valign: 'middle' });

  s = D.slide(
    'Title only',
    'A map gets old',
    null,
    `MAPS GET OLD (3 min)
Sort things by how long they stay. That tells you in which memory they belong.

A TRAP: the robot is slightly lost and changes its map at the same time. Then it writes its own error into the map. The next day it finds its place on the wrong map, and the error grows for weeks. A simple rule that helps: the map is changed only in a special drive, and a person checks it.

slam_toolbox can load an old map and continue it. Its "lifelong" mode, which also removes old scans, is marked as highly experimental by its authors (December 2026).

LINK TO MACHINE LEARNING: this is continual learning. Forget too little, and the model gets old. Forget too much, and it loses what it knew.

Ask: "The map says corridor, the laser says wall. Whom should the robot believe?" The laser for driving, now. The map for planning, until somebody has looked. And it should report the difference.`,
  );
  D.table(
    s,
    [
      ['How long does it stay?', 'Example', 'Where it belongs'],
      ['**Seconds**', 'A visitor', 'Only in the map of costs around the robot (C4.4)'],
      ['**Hours**', 'A chair, a cleaning trolley', 'In a layer that forgets by itself'],
      ['**Months**', 'An exhibit, a shelf', 'In the saved map. Make a new one when it moves'],
      ['**Years**', 'Walls, doors, stairs', 'In the saved map'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 3.8, 5.13], fs: 19, rowH: [0.55, 0.75, 0.75, 0.75, 0.75] },
  );
  D.card(s, 0.6, 5.2, 12.13, 1.2);
  D.txt(s, 'A robot that is a little lost must not change its map. It would **write its own error into the map**.', { x: 0.9, y: 5.2, w: 11.5, h: 1.2, fontSize: 21, valign: 'middle' });

  // ════════════════ C4.4
  D.section('C4.4 Costmaps and obstacle avoidance', 'C4.4');
  s = opener(
    'C4.4',
    'A landscape of danger',
    ['Free or wall is not enough. A robot must also know which places are uncomfortable, and what has just walked into its way.'],
    'About 35 minutes',
    `TRANSITION (1 min)
The animation shows one hall as a landscape. High orange walls: something solid. Teal slopes: close to something. Dark valleys: comfortable. The ball looks for a way through the valleys around two visitors.

This is almost what the program does. The planner looks for the way with the smallest sum of heights. It does not know the words wall, visitor or dinosaur any more.

The word costmap: a map of costs. Cost has nothing to do with money. It is a number that says how much we dislike a place.`,
  );
  await D.fit(s, G + 'C4_part1_slide36_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a map of costs as a landscape with hills at walls and visitors, a ball rolls through the valleys');

  s = D.slide(
    'Text left',
    'Four sheets become one number',
    [
      'The robot collects what it knows on transparent sheets, called **layers**:',
      '**The saved map**: walls and exhibits.',
      '[[a|What the laser sees now:]] visitors, a trolley.',
      '[[p|The safety distance]] around all of that.',
      '[[t|Painted rules:]] “keep out”.',
      'Then every square gets one number. Usually the larger one wins. This is the **costmap**. The planner reads nothing else.',
    ],
    `LAYERS (3 min)
Let the animation run twice. The orange spots in the second sheet are a visitor and a trolley. They are not in the saved map.

"The larger one wins": if the map says free and the laser says obstacle, the square is an obstacle. This is the usual setting, others are possible (C4.G8). A painted speed limit is not a cost. It goes directly to the controller.

THE ORDER MATTERS. The safety distance is not a source of its own. It looks at the sheets before it and draws a soft border around everything there. If the laser sheet came after it, visitors would have no soft border, and the robot would pass them closely. In Nav2 the order is the order in the list of the parameter file.

SOFTWARE: the same pattern as layers in a picture editor. Small parts with one common data type.

Ask: "Which other layer could a museum robot need?" Wet floor after cleaning. Crowded at 11 o'clock. The ramp for wheelchairs.`,
  );
  await fig(s, G + 'C4_part1_topic4_layers.gif', 'Animation: four sheets, the saved map, the laser, the safety distance and a painted rule, fall onto each other and become one coloured map', {
    key: 'Many sources, **one number per square**.',
    src: `Layers: ${cites('lu2014')}`,
  });

  s = D.slide(
    'Title only',
    'What the number says',
    null,
    `NUMBERS (2 min)
The numbers are bytes, 0 to 255. This is why the scale looks strange.

253 needs a word. Imagine the middle of a round robot on this square. The wall is nearer than its radius. So the body already touches the wall. The square itself is empty floor, but the middle of the robot must not be there.

Because of this idea the program can treat the robot as a point: all walls became thicker by the radius of the robot. The point must stay out of the thick walls. The idea is called configuration space. It returns in C5 and for arms.

Ask: "Is a square with 200 forbidden?" No. It is only expensive. If there is no other way, the robot goes there.

255: whether the planner may drive through unknown squares is a setting.`,
  );
  D.table(
    s,
    [
      ['Number', 'Name', 'What it means'],
      ['**0**', 'free', 'Nothing is near'],
      ['**1 to 252**', 'uncomfortable', 'Allowed, but the planner avoids it if another way is not much longer'],
      ['**253**', 'touching', 'If the **middle** of the robot is here, its body touches a wall'],
      ['**254**', 'occupied', 'Here is the wall itself, or a visitor'],
      ['**255**', 'unknown', 'Not enough evidence: grey on the map'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.0, 2.6, 7.53], fs: 20, rowH: [0.55, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.card(s, 0.6, 5.55, 12.13, 1.0);
  D.txt(s, 'The body is already in the numbers. So the planner can treat the robot as **one point**.', { x: 0.9, y: 5.55, w: 11.5, h: 1.0, fontSize: 21, valign: 'middle' });
  src(s, `Values of Nav2: ${cites('nav2_docs')}`);

  s = D.slide(
    'Text left',
    'The danger fades with the distance',
    [
      'Up to 22 cm from a wall the middle of our robot is forbidden: its body would touch.',
      'Beyond that the cost falls, first fast, then slowly.',
      'At **70 cm** it stops: farther away every place is equally good.',
      'So the robot prefers the middle of a corridor, but it still goes through a narrow door if there is no other way.',
      'A hard rule “stay 50 cm away” would close a door of 80 cm for ever.',
    ],
    `COST OVER DISTANCE (3 min)
Read three points from the teal curve with the class: 30 cm gives 198, 50 cm 108, 70 cm 59. (Nav2 stores whole numbers and cuts off the decimals.)

The curve does not reach zero at 70 cm. It jumps from 59 to 0. This is how Nav2 does it. A larger limit makes the jump smaller. The tuning guide of Nav2 recommends a slope that fills the whole corridor, so that the robot finds the middle.

The orange curve belongs to another setting. It is explained on the next slide.

Ask: "Why does the robot need a slope at all, if 22 cm are enough?" The wheels do not follow the path exactly. The laser has an error. And people do not like it when a machine passes closely.

LINK TO MACHINE LEARNING: a soft cost instead of a hard limit. The same step as from a threshold to a sigmoid. It tells the search in which direction things get better.`,
  );
  {
    const d = [0, ...J.cost.d],
      f = (a) => [253, ...a];
    lines(
      s, d,
      [
        ['Scaling factor 3', f(J.cost.k3), 's'],
        ['Scaling factor 10', f(J.cost.k10), 'a'],
      ],
      5.7, 1.3, 7.03, 4.3,
      { lo: 0, hi: 260, unit: 50, xu: 0.2, x1: 1.0, xt: 'Distance from the wall (m)', title: 'Cost of a square', alt: 'The cost is 253 up to 22 centimetres from the wall. With the scaling factor 3 it falls to 59 at 70 centimetres, then it is 0. With the factor 10 it falls to 2' },
    );
  }
  D.card(s, 5.7, 5.7, 7.03, 0.78);
  D.txt(s, '**Forbidden** near the wall, **uncomfortable** beside it, free beyond.', { x: 5.95, y: 5.7, w: 6.55, h: 0.78, fontSize: 18, valign: 'middle' });
  src(s, `Formula and values of Nav2: ${cites('nav2_inflation')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Two settings make the slope',
    [
      '[[a|Inflation radius]]: how far the slope reaches. Here 0.70 m.',
      '[[t|Scaling factor k]]: how fast it falls. Here 3.',
      'Careful with the second one: a **larger** factor makes the slope steeper, and the robot drives **closer** to the wall.',
      'Example: a square 50 cm from the wall, robot radius 22 cm, k = 3:',
      '252 × e^(−3 × 0.28) = 108.8. Nav2 cuts off the decimals: **108**.',
    ],
    `TWO SETTINGS (3 min)
d is the distance from the wall, r the radius of the robot, k the scaling factor. (Nav2 calculates its r from the outline and adds 1 cm by default, see C4.G8. We take exactly 22 cm.)

Calculate the example together: 0.50 - 0.22 = 0.28. 3 x 0.28 = 0.84. e^-0.84 = 0.4317. 252 x 0.4317 = 108.8. Nav2 stores a whole number from 0 to 255 and cuts off the decimals: 108.

The unit of k is 1 per metre, because k x (d - r) must be a number without a unit.

With k = 10: e^-2.8 = 0.061, cost 15.

0.70 m and 3 are the values of the example file of Nav2. If you write nothing, the program takes 0.55 m and 10. This is a good question for the class: "Which robot drives closer to the wall?" The one with the default values.

Common misunderstanding: "scaling factor larger" sounds like "more distance". It is the opposite.

The names in the file: inflation_radius and cost_scaling_factor.`,
  );
  formula(s, 'C4_part1_eq_cost', '**d** distance from the wall\n**r** radius of the robot\n**k** scaling factor, per metre'.split('\n'), 5.7, 1.35, 7.03, 1.5, { fs: 24, split: 3.9, size: 16 });
  D.table(
    s,
    [
      ['Distance from the wall', 'k = 3', 'k = 10'],
      ['30 cm', '198', '113'],
      ['50 cm', '**108**', '15'],
      ['70 cm', '59', '2'],
      ['80 cm, beyond the radius', '0', '0'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [3.63, 1.7, 1.7], fs: 18, rowH: [0.5, 0.52, 0.52, 0.52, 0.52] },
  );
  D.txt(s, 'Example file of Nav2: 0.70 m and 3. Without an entry: 0.55 m and 10.', { x: 5.7, y: 5.85, w: 7.03, h: 0.5, fontSize: 16.5, color: X.G });
  src(s, `Values: ${cites('nav2_inflation', 'nav2_params')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C4.G8', 'Costmaps in detail');

  s = D.slide(
    'Title only',
    'The same robot, described in three ways',
    null,
    `THREE DESCRIPTIONS (3 min)
The same rooms, the same start (black) and goal (orange), the same planner. Only the entered numbers differ. The real body has a radius of 22 cm. The circle shows it at the narrowest point of the way.

LEFT: somebody entered 5 cm and no soft distance. The middle of the robot passes the door post at 7 cm. The body needs 22. This robot hits the door post.
MIDDLE: 22 cm, with a slope up to 70 cm. The path goes through the middle of the door, about 40 cm from both sides, and is 6.50 m long. The left path has 6.18 m. 32 cm more way for a quiet drive.
RIGHT: 45 cm. The door is 80 cm wide, so there are 40 cm to each side of its middle. The program finds no way.

Ask: "The robot does not go through the door. What do you check first?" Take a ruler and measure the robot. Then compare with the number in the file.

The size of the robot is a fact. The width of the slope is a decision about comfort: wide in a hospital, narrow in a store room. Ask the people who work there.

The paths were calculated with a simple search (C5.1) on squares of 5 cm.`,
  );
  await D.fit(s, A + 'C4_part1_topic4_doors.png', 0.6, 1.3, 12.13, 4.6, 'Three costmaps of two rooms with a door. Entered radius 0.05 m without a soft distance: the path touches the door post. 0.22 m with a slope: the path goes through the middle. 0.45 m: no path');
  D.txt(s, 'The radius of the robot is a **fact**: measure it. The soft distance is a **decision**: ask the people.', { x: 0.6, y: 6.0, w: 12.13, h: 0.6, fontSize: 20, align: 'center', valign: 'middle' });

  s = D.slide(
    'Text left',
    'A long robot in a narrow door',
    [
      'A delivery robot is 90 cm long and 60 cm wide. The door is 80 cm wide.',
      'Described by a circle, it needs 108 cm. The program says: impossible.',
      'Described by its real outline, the **footprint**, it fits. But only if it drives straight: up to 14° it does not touch.',
      'So for a long robot the program must check the place **and the direction**. This costs more time.',
      'Vacuum robots are often round. A round robot can turn in every corner.',
    ],
    `FOOTPRINT (3 min)
The circle: half of the diagonal is the root of 0.45² + 0.30² = 0.54 m, so the circle is 1.08 m wide.

At an angle a the robot needs the width 0.60 x cos(a) + 0.90 x sin(a). At 10 degrees: 0.591 + 0.156 = 0.747 m. At 14 degrees: 0.582 + 0.218 = 0.80 m.

In Nav2 you enter either robot_radius or footprint, a list of corner points in metres.

WHAT IS OFTEN FORGOTTEN: a raised arm, a bag that hangs on the robot, a trailer, a basket. The shape can change while the robot works. Then the program must change the footprint too.

DEMONSTRATION: two students carry a long table through the door.`,
  );
  await fig(s, A + 'C4_part1_topic4_foot.png', 'A long robot in a door. The circle around it is wider than the door, its own outline fits', {
    key: 'Round: check the **place**. Long: check place **and direction**.',
  });

  s = D.slide(
    'Text left',
    'A visitor leaves a wall of ghosts',
    [
      'A visitor walks through the hall. The laser marks every square where it sees him.',
      'Left: the program only **marks**. After ten seconds a wall stands in the hall, and nothing is there.',
      'Right: the program also **clears**. A beam that passes through a marked square deletes the mark.',
      'Only a beam that passes can delete. Behind the visitor the marks stay until the robot looks again.',
    ],
    `MARKING AND CLEARING (3 min)
Both maps come from the same simulated laser. It sees 270 degrees, one scan in 0.12 s. The visitor comes through the door on the right, walks past the vase and leaves through the same door. After 9 seconds he is gone.

It is the same idea as the points of C4.1. Here the memory is short: one passing beam is enough.

In Nav2 the obstacle layer has two distances: obstacle_max_range (how far away it marks, 2.5 m in the example file) and raytrace_max_range (how far it clears, 3.0 m). The second one must be the larger one. Otherwise the robot marks things that it can never delete.

Ask: "What happens when the visitor leaves through a door beside the robot, where the laser does not look?" His last mark stays. The robot sees a ghost.`,
  );
  await fig(s, G + 'C4_part1_topic4_person.gif', 'Animation: a visitor walks into a hall, past a vase, and leaves again. With marking only, his trace blocks the hall. With marking and clearing, the hall is free again after he has left', {
    key: 'Marking builds walls. **Clearing** takes them away again.',
    src: `Values of the obstacle layer: ${cites('nav2_params')}. Own simulation`,
  });

  s = D.slide(
    'Title only',
    'Two mistakes: the ghost and the hole',
    null,
    `GHOST AND HOLE (2 min)
GHOST: the map says obstacle, but there is nothing. The robot stops in front of empty air or takes another way. It costs time.
HOLE: the map says free, but there is something. Glass, a table top above the laser, a dog leash, a low cable drum. It can cost a leg.

Why does the table top make a hole? The laser at ankle height passes between the legs and clears the squares.

IN THE WORDS OF C3.5: here recall is the important value. With loop closure (C4.2) it was precision. Which mistake is expensive decides where you set the limit.

SAFETY: a costmap is a normal program that can fail. The bumper and the safety laser that stop the motors directly must not depend on it (E3).

Ask: "Your robot sometimes stops in front of nothing. Now you know why. Is that good or bad?" It is annoying, and it is the better of the two mistakes.`,
  );
  [
    ['Ghost', 'The map says “something”, but nothing is there.', ['A visitor left where the laser did not look', 'Sun or dust gave a wrong distance'], 'Costs **time**: the robot stops or goes around.', X.T],
    ['Hole', 'The map says “free”, but something is there.', ['A glass door gives no answer', 'A table top above the plane of the laser'], 'Costs **a glass door or a leg**.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 6.19;
    D.card(s, x, 1.35, 5.94, 3.95);
    D.txt(s, r[0], { x: x + 0.3, y: 1.45, w: 5.3, h: 0.6, fontSize: 28, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, [r[1], '•  ' + r[2][0], '•  ' + r[2][1], r[3]], { x: x + 0.3, y: 2.1, w: 5.4, h: 3.05, fontSize: 19.5, paraSpaceAfter: 8 });
  });
  D.txt(s, 'So the program keeps a doubtful mark. That is why robots sometimes stop **in front of nothing**.', { x: 0.6, y: 5.5, w: 12.1, h: 0.8, fontSize: 21, valign: 'middle' });
  src(s, 'Glass and lasers: lecture A3.2');

  s = D.slide(
    'Title only',
    'Two maps, two rhythms',
    null,
    `GLOBAL AND LOCAL (3 min)
People do the same. In a car the navigation app thinks about the route, and you think about the next car.

GLOBAL: the whole building. It lies in the frame "map", so it may jump a little when the place is corrected. This does little harm, because the path is checked or planned again once per second.

LOCAL: a small window that moves with the robot. It lies in the frame "odom", because the controller needs smooth movements (two arrows, C4.3).

NUMBERS: 3 x 3 m with squares of 5 cm are 60 x 60 = 3,600 squares, 5 times per second. A hall of 50 x 50 m has a million squares, once per second. This is why the global map is slower. (Calculated 5 times per second, but sent to the screen only twice per second.)

Ask: "A door is open in the saved map and closed today. What does the robot do?" The local map sees the closed door, and the robot stops. If the global map also has a laser sheet, the next plan takes another way. If not, the planner sends the robot to the closed door again. After several failures the program gives up and reports. This is a classic in student projects.`,
  );
  D.table(
    s,
    [
      ['', 'Global costmap', 'Local costmap'],
      ['**Shows**', 'The whole building', '3 × 3 m around the robot'],
      ['**Question**', 'Through which halls?', 'What do I do in the next two seconds?'],
      ['**Reader**', 'Planner', 'Controller'],
      ['**Calculated again**', 'Once per second', '5 times per second'],
      ['**Frame**', 'map: right, may jump', 'odom: smooth, drifts'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.5, 4.6, 5.03], fs: 20, rowH: [0.55, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  D.card(s, 0.6, 5.4, 12.13, 1.1);
  D.txt(s, 'Both maps need the sheet of the laser. Otherwise the planner sends the robot to a closed door again and again.', { x: 0.9, y: 5.4, w: 11.5, h: 1.1, fontSize: 20, valign: 'middle' });
  src(s, `Sizes and rates from the example file: ${cites('nav2_params')}`);

  s = D.slide(
    'Text left',
    'Preview: try many short motions',
    [
      'The path is planned, but a visitor stands on it. What does the controller do?',
      'Ten times per second it tries **65 motions**: a little faster or slower, a little more left or right.',
      'For each one it calculates where the robot would be in the next 2.5 s.',
      'Motions that hit something are thrown away. The best of the others is driven, for 0.1 s. Then everything starts again.',
      '“Best” means here: forward, near the path, away from obstacles (C5.3).',
    ],
    `SHORT MOTIONS (2 min)
A preview of C5.3. The method is called the dynamic window approach: only speeds are tried that the motors can reach until the next step.

OUR PROGRAM is a simple form of it. BEST means the smallest sum of four things: the distance that is left to the goal, the distance from the planned path, a wrong direction, and the costs of the squares on the way. The original method also asks for every motion: can the robot still stop before the obstacle? Our program only refuses motions that come too close.

In the animation: 5 speeds x 13 turning rates = 65 motions. The robot needs 12 seconds. The smallest gap between its body and a visitor is 12 cm. For a museum this is much too close. The next slide but one tells you which numbers to change.

The method looks only 2.5 seconds ahead. It can drive into a dead end, for example a U of three people. This is why there are two levels: the planner for the building, the controller for the next moment.

DEMONSTRATION: how do you cross a full station hall? You do not plan the whole way. You look a few steps ahead.

LINK TO MACHINE LEARNING: imagine actions with a model, evaluate them, do the first step of the best one, repeat. This is the basic pattern of model predictive control and of planning with learned world models.`,
  );
  await fig(s, G + 'C4_part1_topic4_motions.gif', 'Animation: a robot drives between two visitors. A fan of thin lines shows the motions that it tries, the chosen one is green', {
    src: `Dynamic window: ${cites('fox1997')}. Own simulation`,
  });

  s = D.slide(
    'Text left',
    'Rules that are painted on the map',
    [
      'Some rules are not walls: keep away from the dinosaur, drive slowly in the crowded hall.',
      'Somebody paints them on a second picture that lies over the map. The robot reads it like a layer.',
      'So a person who knows the building can change the rules, without a line of code.',
      '[[a|Painted lines are no protection.]] A robot that is lost does not know where the line is. Stairs need a sensor that stops the motors, or a real barrier.',
    ],
    `PAINTED RULES (2 min)
In Nav2 these are costmap filters. A keep-out filter changes the costs. A speed filter sends its limit directly to the controller. A third filter switches something on or off (for example the horn in the quiet zone). The second picture has the same format as the map.

Who should paint? In a hospital the head of the ward, not the programmer.

SAFETY: take the last paragraph seriously. A painted zone depends on the localisation, on a file and on software. Each of them can fail. Functional safety is a topic of E3.

Ask: "Give me three more rules for this museum." School class at 10 o'clock in the north hall. Never faster than walking speed. Keep right.`,
  );
  await fig(s, A + 'C4_part1_topic4_rules.png', 'The map of the museum with coloured zones: keep out at the dinosaur, 0.3 metres per second in the north hall, a quiet zone, a preferred lane', {
    src: `Filters of Nav2: ${cites('nav2_keepout')}`,
  });

  s = D.slide(
    'Title only',
    'From the problem to the setting',
    null,
    `TUNING TABLE (3 min)
The names in the last column are the real names in the parameter file of Nav2.

1 Measure first. The radius or the outline must contain everything that sticks out.
2 The same in the other direction. The soft distance alone does not close a door, because its cost stays below 253.
3 The slope is too short or too steep.
4 A mark was never deleted.
5 No layer sees the table top. This is not a question of numbers: the robot needs a sensor that looks higher, and a layer with cubes.

RULES FOR TUNING
One number at a time. The same route every time, and write down the result. First in simulation, then in an empty hall, then with colleagues, then with visitors. Keep the file in version control, with a sentence why it was changed.

Ask: "Which of these numbers would you give to a learning program?" The slope, perhaps, with time and comfort as the goal. Never the radius of the robot. That is a fact.`,
  );
  D.table(
    s,
    [
      ['Problem', 'Reason', 'Look at'],
      ['Scratches the door frames', 'The robot is entered too small', 'robot_radius or footprint'],
      ['“No valid path” through an open door', 'Entered too large, or a ghost', 'robot_radius, then the ghost'],
      ['Drives too close to walls and people', 'The slope is short or steep', 'inflation_radius larger, cost_scaling_factor smaller'],
      ['Avoids something that has gone', 'The mark was never cleared', 'raytrace_max_range larger than obstacle_max_range'],
      ['Hits a table top', 'The laser looks under it', 'A second sensor, a layer with cubes'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 3.6, 4.33], fs: 17.5, rowH: [0.5, 0.72, 0.72, 0.78, 0.78, 0.72] },
  );
  D.txt(s, 'Change **one** number at a time, drive the same route, write down the result.', { x: 0.6, y: 5.9, w: 12.1, h: 0.6, fontSize: 20, valign: 'middle' });
  src(s, `Names: ${cites('nav2_params')}`);

  // ════════════════ exercise
  D.section('This week in simulation', '');
  s = D.slide(
    'Text left',
    'This week: the museum at night',
    [
      'A guard robot drives one round of 16 m through a small, empty museum and draws the map.',
      'At the start it comes back, says “I know this place”, and the map is pulled into shape.',
      'The whole SLAM program is short plain Python. You switch its abilities off, one by one.',
      '**Guess first,** because the first run starts by itself, with everything switched on: how large is the error of the calculated place at the end?',
      'Then open //museum_at_night.wbt// in Webots. A **control panel** opens in your browser.',
    ],
    `THE EXERCISE (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1. So collect the guesses first: smaller than 10 cm, 10 to 50 cm, or larger than 50 cm? Do not tell the result.
Show the recording. On the left the map that the robot draws, at the place that it calculates.

WHAT IS SIMPLIFIED: the robot is moved along a fixed path, it avoids nothing. The program adds the errors: the wheels count 2 percent too much and turn 1.2 degrees per metre to one side. The laser has 120 beams, 3.5 m, 3 cm. Closing the loop gives every step the same part of the error, real springs would do better. The README says so too.

The exercise museum is smaller (8 x 6 m) than the museum of the lecture. One round is 16 m.

Nothing is graded. The README explains each step.`,
  );
  await fig(s, G + 'C4_part1_slide46_simulation_ex1.gif', 'Recording: a guard robot drives through a small museum in the simulator while its map grows', {
    key: 'At the end the console prints the error of the place and counts the **wrong wall squares**.',
  });

  s = D.slide(
    'Text left',
    'You know this program already',
    [
      'The first part is the main loop, the second part the memory of one square.',
      '**wheels** gives the first guess (C4.2).',
      '**match** lays the scan on the scan before (C4.2).',
      '**compose** hangs the new step onto the last place (A2).',
      '**update** gives and takes points, with the limit 4 (C4.1).',
      'When the robot is near its start again, the new scan is matched with the first one, and **share_the_error** corrects all places.',
    ],
    `THE CODE (2 min)
The lines are from night_guard.py, a little shortened. Read them with the class.

WHEN THE LOOP IS CLOSED: at the first scan after more than 12 m of driving that lies less than 1.2 m from the start, as the robot calculates it.

match() is the front end, share_the_error() a very small back end. Both are in tools.py, about 25 and 10 lines long.

Ask: "What happens in the main loop if MATCH is False?" The line with match is skipped. The movement comes from the wheels alone.

Ask: "Which constant decides how fast the map forgets?" MISS.

After the round the program writes museum.pgm and museum.yaml. They are the two files of the slide "The map is a picture and a text file", with the same numbers.`,
  );
  D.code(
    s,
    `motion = guard.wheels()        # first guess
if MATCH and scans:
    motion = match(scan, scans[-1], motion)
pose = compose(pose, motion)


def update(value, beam_ends_here):
    if beam_ends_here:
        value = value + HIT    # 0.85
    else:
        value = value - MISS   # 0.40
    return max(-4.0, min(4.0, value))`,
    5.7, 1.35, 7.03, 4.3, 16,
  );
  D.txt(s, 'From //night_guard.py//, a little shortened.', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 15, color: X.G });

  // pictures: C4_shared_panel_pictures.py C4_1
  s = D.slide(
    'Text left wide',
    'The control panel: seven values',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the values for you.',
      'You see the real way and the calculated way. At the end the map of the robot lies on the real walls.',
      'Under **Your own values** you can change them yourself. They also stand at the top of **night_guard.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run. One round takes about 45 seconds, with "Fast" at the top a few seconds. Every finished run becomes a line in the table at the bottom of the page.

THE MAP IN THE PANEL: teal is the real way, orange the way that the robot calculates. At the end the wall squares of the robot appear: black ones are right, amber ones are wrong. The robot itself never sees the real walls, only the simulator knows them.

THE PROGRAM: controllers/night_guard/night_guard.py. Whoever prefers the program changes the values there, saves the file, and resets the simulation. The panel never changes the file.

If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.`,
  );
  D.table(
    s,
    [
      ['In night_guard.py', 'Start value', 'What it is'],
      ['**MATCH**', 'True', 'Correct the wheels with the laser'],
      ['**CLOSE_LOOP**', 'True', 'Recognise the start, repair the round'],
      ['**CELL**', '0.05 m', 'Side of one square'],
      ['**HIT**', '0.85', 'Points for a beam that ends here'],
      ['**MISS**', '0.40', 'Points for a beam that passes'],
      ['**VISITOR**', 'False', 'Somebody walks in front of the robot'],
      ['**SEED**', '4', 'Other random errors'],
    ],
    { x: 0.6, y: 3.45, w: 6.1, colW: [1.75, 1.15, 3.2], fs: 14, rowH: 0.39 },
  );
  await D.fit(s, A + 'C4_part1_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks how large the error is at the end of the round, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `PREDICT (3 min)
Let the students write down one prediction for each experiment before they run anything: how large is the error at the end, and what is wrong in the map?

In the control panel: choose the number of the experiment. It sets everything that it needs. In the program: change the line, save the file, reset the simulation, and set the constants back before the next experiment.

HINTS, only if somebody asks:
2: how large was the error of matching alone in the lecture?
4: which first guess does the loop get?
5: which squares does a visitor touch, and who takes the points away again?
6: a hit gives 0.85. What if one passing beam takes away more than one hit gives?`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Line in night_guard.py', 'Think first'],
      ['**1**  As delivered', 'nothing', 'How large is the error at the end?'],
      ['**2**  Without the loop', 'CLOSE_LOOP = False', 'Where in the map do you see the difference?'],
      ['**3**  Only the wheels', 'CLOSE_LOOP = False, MATCH = False', 'Where does the map go wrong first?'],
      ['**4**  Wheels and loop', 'MATCH = False', 'Can the loop alone save the map?'],
      ['**5**  A visitor', 'VISITOR = True, then also MISS = 0.05', 'When does a ghost stay in the map?'],
      ['**6**  Other squares', 'MISS = 1.5, later only CELL = 0.20', 'What gets thin? What gets thick?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.6, 4.53], fs: 17.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'Write down your six answers. Then run the experiments.', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 19 });

  s = D.slide(
    'Title only',
    'Six experiments: what we measured',
    null,
    `RESULTS (3 min). Show this slide only after the experiments.
Measured in Webots R2027a with the exercise world, run again in December 2026. Small differences between two computers are normal.

"Wrong" means: a wall square whose middle is more than 13.5 cm away from every real wall or thing (24 cm for the large squares).

1 All squares are right, about 1,530 of them.
2 Only 3 percent are wrong. The map looks good, and this makes it dangerous: a door of 80 cm leaves a robot of 50 cm only 15 cm on each side. With 18 cm it could touch the frame, if more than 15 cm of the error point to the side. (We measured the end of the round, not a door.) This result depends on luck: with ten other random numbers (SEED) the error at the end was between 1 and 39 cm.
3 The wheels turn 1.2 degrees too far in every metre. The map turns a little more with every metre, and a wrong direction makes the next straight way wrong.
4 The first guess for the loop is 74 cm wrong, so the scan snaps into a wrong position. The curve in the panel shows the 74 cm just before it jumps. And even a perfect end does not repair the scans in the middle. In 2 of 10 rounds with other random numbers the scan found the right place by luck. The program does not check the match and says "loop closed" in every case. A real program compares the scans once more and refuses a bad match.
5 With MISS = 0.40 the passing beams delete the visitor. With 0.05 they are too weak: 11 percent of the wall squares are wrong. Without the visitor MISS = 0.05 gives almost no wrong squares (4 of 2,134). So almost all of them come from the visitor: ghosts at places that he has left, and a few squares at the place where he stands at the end.
6 MISS = 1.5: beams that pass close to a wall delete squares, most of all at the door posts, which the laser sees at a flat angle. The walls get thinner and get small holes, but no wall disappears completely. 952 of 1,528 wall squares are left. The table counts only wrong squares, so holes do not appear in the third column. CELL = 0.20: the map needs 2 kB instead of 25 kB, and the door posts become as thick as castle walls.

Ask at the start of the next lecture: "Which result differed from your prediction?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Error at the end', 'Wrong wall squares', 'What happened'],
      ['**1**  As delivered', '3 cm, 0.4°', 'none', 'Small steps, one repair'],
      ['**2**  Without the loop', '18 cm, 2°', '3%', 'Looks right, but **is not**'],
      ['**3**  Only the wheels', '98 cm, 19°', '44%', 'Every metre turns the map more'],
      ['**4**  Wheels and loop', '51 cm, 2°', '44%', 'The loop cannot save bad steps'],
      ['**5**  Visitor, MISS = 0.05', '1 cm, 0.2°', '11%', 'Ghosts. With MISS = 0.40: hardly any'],
      ['**6**  MISS = 1.5', '3 cm, 0.4°', 'none', 'Thin walls: 952 of 1,528 squares left'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.3, 2.2, 2.4, 4.23], fs: 17.5, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**Good steps first, then the loop.** With large squares (CELL = 0.20) the map needs 2 kB instead of 25 kB, and the door posts get thick.', { x: 0.6, y: 5.75, w: 12.1, h: 0.85, fontSize: 19 });

  // ════════════════ closing
  D.section('Closing', '');
  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Cover the text, show only the numbers of the topics, and ask four students for one sentence each.

If they remember only one picture: places and springs. Every measurement is a spring, and one recognised place pulls the whole map into shape.

NEXT, part 2: today the robot had a flat laser. Next time it gets cameras and a laser that sees in three dimensions, maps that look like photographs, and maps that you can ask questions. And we measure how good a map is.`,
  );
  takeaway(
    s,
    [
      ['C4.1', 'A map keeps only what one question needs. A grid counts points for every square: wall, free, or not known yet.', X.S],
      ['C4.2', 'Every step adds a small error. A place that the robot recognises shares the error over the whole way.', X.INK],
      ['C4.3', 'On a finished map the robot guesses, weighs and draws again. It can be sure and wrong, so tell it where it starts.', X.T],
      ['C4.4', 'A costmap turns walls, visitors and rules into one number per square. Forbidden near the wall, uncomfortable beside it.', X.A],
    ],
    1.1,
    1.25,
  );

  H.quiz(
    [
      {
        name: 'maps and SLAM',
        ask: [
          'A hall of 80 × 40 m gets squares of 5 cm. How many squares are that?',
          'A square starts with 0 points. 2 beams end in it, then 5 beams pass (+0.85 and −0.40). How many points does it have? Wall or free?',
          'A robot drives twice, and each time the wheels say 3.3 m. A very exact sign says that it is 6.0 m from the start. Where was it after the first step?',
          'Why is a wrong loop worse than a missed loop?',
        ],
      },
      {
        name: 'the place and the costs',
        ask: [
          'A robot turns at 90° per second, its laser needs 0.1 s for one turn. How large is the shift that this makes at a distance of 4 m?',
          'All guesses of a robot lie within 10 cm. Is it at the right place?',
          'A robot has a radius of 30 cm, k = 5 and an inflation radius of 70 cm. Which cost has a square that is 50 cm from the wall? (252 × e^(−k × (d − r)))',
          'The robot says “no valid path”, but the door is open. Name two reasons.',
        ],
      },
    ],
    [
      '80 / 0.05 = 1,600 and 40 / 0.05 = 800. Together **1,280,000** squares.',
      '2 × 0.85 − 5 × 0.40 = **−0.30** points. Rather free (43% wall), but not sure. In the map file it stays grey.',
      'The wheels say 6.6 m, 0.6 m too much. Each step takes half: 3.3 − 0.3 = **3.0 m**.',
      'A missed loop leaves the old drift. A wrong one **pulls two different places together** and bends the whole map.',
      'The scan is bent by 9°. At 4 m that is **0.63 m**.',
      '**Not necessarily.** The guesses only agree with each other. They can agree on the twin place.',
      '252 × e^(−5 × 0.20) = 252 × 0.368 = 92.7. Nav2 stores **92**.',
      'For example: the robot is entered **too large**, a **ghost** stands in the door, the squares are too large, the robot is lost.',
    ],
    `ANSWERS (4 min)
1. 80 / 0.05 = 1,600 squares, 40 / 0.05 = 800 squares, 1,600 x 800 = 1,280,000. With one byte each: 1.28 MB.
2. 2 x 0.85 = 1.70. 5 x 0.40 = 2.00. 1.70 - 2.00 = -0.30. In per cent: 1 / (1 + e^0.30) = 43 percent. In the file of the exercise a square is white only below -0.6 points (35 percent) and black only above 0.6 points (65 percent). So -0.30 stays grey. (The 0.196 and 0.65 in the text file are something else: limits for the darkness of a pixel.)
3. Both steps are equally unsure, so they share the difference: 0.3 m each.
4. A missed loop changes nothing. A wrong loop is a strong spring between two places that do not belong together.
5. 90 degrees per second x 0.1 s = 9 degrees = 0.157 rad. 4 m x 0.157 = 0.63 m.
6. The size of the cloud says how much the guesses agree. In a museum with two similar halls they can agree on the wrong one.
7. 0.50 - 0.30 = 0.20. 5 x 0.20 = 1. e^-1 = 0.368. 252 x 0.368 = 92.7. Nav2 cuts off the decimals: 92. Who answers 93 has calculated correctly. If the inflation radius were smaller than 50 cm, the cost would be 0.
8. Entered radius larger than half of the door. A ghost of a visitor. Squares too large. The robot is at another place than it believes. The door was closed when the map was made.`,
  );

  D.terms(
    [
      ['Beam, scan', 'A beam is one measured distance in one direction. A scan is one full turn of the laser.', 'C4.1'],
      ['Pose', 'Place and direction together.', 'C4.1'],
      ['Occupancy grid', 'A map of small squares, also called cells. Each one stores how probable a wall is.', 'C4.1'],
      ['Points (log-odds)', 'The memory of a square: plus for a beam that ends, minus for a beam that passes.', 'C4.1'],
      ['Point cloud, voxel', 'Point cloud: all points that beams have hit. Voxel: a small cube of space, a square with a height.', 'C4.1'],
      ['Topological map', 'Places and connections, like a metro plan, with times on the lines.', 'C4.1'],
      ['Semantic map', 'A map that stores things with their names.', 'C4.1'],
      ['SLAM', 'Drawing the map and finding your place on it at the same time.', 'C4.2'],
      ['Odometry, drift', 'Odometry: the way of the robot, added up from the turns of its wheels. Drift: its error, which grows with the way.', 'C4.2'],
      ['Scan matching, ICP', 'Moving a new scan until it fits on an old one. The movement is the movement of the robot. ICP is the usual method.', 'C4.2'],
      ['Loop closure', 'Recognising an earlier place and correcting the whole way with it.', 'C4.2'],
      ['Pose graph', 'Places as rings, measurements as springs between them.', 'C4.2'],
      ['Front end, back end', 'The front end makes springs from scans. The back end relaxes all springs.', 'C4.2'],
      ['Localisation', 'Finding the place and the direction of the robot on a finished map.', 'C4.3'],
      ['Particle filter', 'Many guesses that are moved, weighed and drawn again. A guess is also called a particle.', 'C4.3'],
      ['Kidnapped robot', 'A robot that was carried to another place without noticing it.', 'C4.3'],
      ['map, odom', 'Two frames. From map to odom: the correction, it may jump. From odom to the robot: the wheels, smooth.', 'C4.3'],
      ['Nav2, AMCL', 'Nav2 is the navigation package of ROS 2. AMCL is its particle filter.', 'C4.3'],
      ['Costmap', 'A map with one number per square that says how unpleasant this place is for the robot.', 'C4.4'],
      ['Layer', 'One source of a costmap: the saved map, the laser, the safety distance, painted rules.', 'C4.4'],
      ['Inflation', 'The soft border around everything solid. Its cost falls with the distance.', 'C4.4'],
      ['Footprint', 'The outline of the robot, seen from above.', 'C4.4'],
      ['Marking, clearing', 'A beam that ends marks an obstacle. A beam that passes deletes old marks.', 'C4.4'],
      ['Ghost, hole', 'Ghost: marked, but nothing is there. Hole: marked as free, but something is there.', 'C4.4'],
    ],
    `WORDS OF THIS LECTURE
For reading at home, or as a quiz: one student reads the explanation, the others say the word.

The same words with the same explanations are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Books, courses and tutorials', ids: ['thrun2005', ['grisetti2010', 'The best first text on pose graphs'], ['stachniss2013', 'Free videos'], ['stachniss_teaching', 'Free videos']] },
      { head: 'Grid maps', ids: ['moravec1985', 'elfes1989', 'thrun2003', 'hornung2013', 'niessner2013'] },
      { head: 'Scan matching', ids: ['besl1992', 'chen1992', 'censi2008', 'olson2009'] },
      { head: 'Pose graphs and loops', ids: ['lu1997', 'konolige2010', 'kummerle2011', 'sunderhauf2012', 'agarwal2013', 'mangelson2018'] },
      { head: 'SLAM programs', ids: ['dissanayake2001', 'grisetti2007', 'hess2016', 'macenski2021', 'slam_toolbox_repo'] },
      { head: 'Finding the place on a map', ids: ['dellaert1999', 'thrun2001', 'fox2002', 'nav2_amcl', 'rep105'] },
      { head: 'Navigation and costmaps', ids: ['macenski2020', 'lu2014', 'fox1997', 'felzenszwalb2012', 'nav2_docs', 'nav2_params', 'nav2_mapserver', 'nav2_inflation', 'nav2_tuning', 'nav2_keepout'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures and animations were drawn, simulated or rendered by us. The museum and its exhibits are our own models',
          'All numbers without a source come from our own simulations: a museum of 16 × 10 m, a laser with 90 beams, 3.5 m and an error of 5 cm. The localisation (C4.3) uses an exact map. Real robots are usually better, real buildings more difficult',
          'The names and values of Nav2 and slam_toolbox were read in their source code for ROS 2 Lyrical in December 2026',
        ],
      },
    ],
    `SOURCES
Figures and animations not listed here were drawn, simulated or rendered for this course.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).

The calculations can be repeated: C4_part1_numbers.py prints the numbers of the slides.`,
  );
};
