// C1 part 1: opening and topic C1.1
module.exports = async (H, U) => {
  const { D, X, A, G, S, md, src, opener, fig, cap, cites } = H;
  const { shell, pieces, key, cases, node, pill, arr } = U;
  let s;
  D.section('Opening', '');

  D.slide(
    'Opening',
    'How do robot programs talk?',
    ['Introduction to Robotics, lecture C1, part 1', 'ROS 2: messages, frames, recordings', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture shows a home robot with an arm on a mast. Around it are the jobs that its computer does at the same time: look, listen, know the way, move the wheels, move the arm, close the gripper. The dots are messages between the programs.

Ask: "Would you write all this as one program?" Collect arguments for and against. We come back to them two slides later.

HOW C1 IS DIVIDED
Part 1, this deck: how programs talk (C1.1), how they agree about places and times (C1.2), how you record a robot and search for faults (C1.3).
Part 2: motor control in ROS 2, the network, small microcontrollers, tests, and when you should not use ROS at all (C1.4 to C1.8).

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (C1.G1 to C1.G8) are for people who build and debug ROS 2 systems. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved. The short version is described in the notes of the next slide.

The lecture and its exercise need no installation of ROS 2.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about ${U.MIN.total} minutes. The number in brackets at the top of every note is the time for that slide. Good places for a break: after the six cases in C1.1, and before C1.3.

TWO SESSIONS: C1.1 with the opening, then C1.2, C1.3 and the exercise.

SHORT VERSION (89 minutes): slides 1 to 4, 6 to 10, 12, 17, 19, 20, 29 to 32, 37, 38, 43, 45, 51, 52, 56, 58, 62, 64, 67, 69, 70 and 72. "Check yourself" is homework then. When you skip slide 27, say what echo and hz do. When you skip slide 24, say what a callback is: a function that ROS 2 calls when something happens.

WHAT THEY NEED: they have written a small program with a function and a loop. They need no experience with programs that run side by side.

THE THREAD THROUGH THE LECTURE: a robot is many programs that must agree. They agree on names (topics), on forms (messages), on places (frames) and on times (stamps). When one agreement is broken, there is usually no crash and no error message. The robot does nothing, or something strange. This is why the third topic is about searching.`,
  );
  H.roadmap(s, [
    ['C1.1', 'How do programs find each other and talk?', 'A notice board, a question, an order. And what happens when one of them stops', `${U.MIN.T1} min`, X.A],
    ['C1.2', 'Where is what, and when was it there?', 'Frames, the description of the robot, a picture of what it computes', `${U.MIN.T2} min`, X.S],
    ['C1.3', 'What happened, and why does nothing arrive?', 'Recording and replay, settings of a topic, searching in the right order', `${U.MIN.T3} min`, X.T],
  ]);
  D.txt(
    s,
    [
      '**This week in simulation:** a mail robot with five small programs. You slow one down, you stop another, and you replay a recorded drive.',
      '[[g|You do not need ROS 2 for it. A file of 108 lines plays its role.]]',
    ],
    { x: 0.6, y: 4.85, w: 12.1, h: 1.1, fontSize: 18, paraSpaceAfter: 6 },
  );

  s = D.slide(
    'Text left',
    'A robot does several jobs at the same time',
    [
      'A mail robot carries letters through a building. Its computer has five jobs.',
      'They run at different speeds. The speed of the wheels is controlled 50 times per second. The door signs are read once per second, and one picture needs a long time.',
      'None of the jobs may wait for the others to finish. The robot is driving all the time.',
      'This robot stays with us for the whole lecture and for the exercise.',
    ],
    `FIVE JOBS (3 min)
Go through the boxes. The colours are the same in the whole course: teal for sensing, violet for thinking, orange for acting.

Ask: "Which job must never be late?" Turning the wheels and looking with the laser. "Which one may be late without danger?" Reading the door signs, and drawing the map for a short while.

EVERYDAY COMPARISON: a cook watches the soup, cuts vegetables and answers the phone. The soup boils over when the phone call is long.

SMALL DEMONSTRATION: one student claps in a steady rhythm. Then he must also spell a long word backwards. The rhythm breaks. Give the word to a second student: the rhythm is steady again.

The rates are those of our simulated mail robot: laser 10 per second, wheels 50 per second, camera once per second.`,
  );
  await fig(s, A + 'C1_part1_opening_jobs.png', 'Drawing: a mail robot and its five jobs: look with the laser ten times per second, decide, draw a map, turn the wheels fifty times per second, read door signs once per second', {
    key: 'Five jobs, one computer. **How do we write this?**',
  });

  s = D.slide(
    'Text left',
    'One big program, or five small ones?',
    [
      'The first idea is one loop: read the laser, look at the camera, decide, drive, and again.',
      'Then the camera part meets a strange picture and crashes. In one big program **everything** stops, also the control of the wheels.',
      'With five small programs, one is gone and four go on. The fifth can be started again.',
      'Small programs can also be written by different people, in different languages, on different computers.',
    ],
    `ONE OR MANY (4 min)
Collect the arguments from the opening question.

FOR ONE PROGRAM: simple, fast, no messages that can get lost, easy to follow step by step.
FOR MANY: a crash stays local, several people work in parallel, Python for the neural network and C++ for the fast loop, a strong computer for the camera and a small one for the motors.

Computer engineers know this discussion under the names monolith and microservices.

A NODE AND A PROGRAM: strictly, a node is a part with a name of its own in the ROS network. Usually each node runs as a program (a process) of its own, and only then does a crash stay local. Several nodes can also share one process: this is faster, but one crash ends them all. On the main slides, node and program mean the same.

"Four go on" is good news only if they know what to do without the fifth. The robot on the right drives for a moment without its camera. Is that safe? It depends on what the camera was for. In the exercise the laser program dies, and that ends in a crash.

The animation is a sketch of the idea, no measurement.`,
  );
  await fig(s, G + 'C1_part1_slide03_opening_mono.gif', 'Animation: one big program stops completely after a crash; five small programs go on while one of them restarts', {
    key: 'A program that does one job is called a **node**. The nodes must talk to each other. **How they do it is the subject of this lecture.**',
  });

  D.courseMap(
    'C1',
    `COURSE MAP (1 min)
Part A was the body: mechanics, motors, sensors. Part B was moving. Part C is the software.

C1 connects what came before: the sensors of A3, the feedback loop of A4, the odometry of B1, the frames of A2. The following lectures use C1 all the time: simulation (C2), vision (C3), mapping (C4), planning (C5).

Security has a lecture of its own, E6. The emergency stop belongs to E3.`,
  );

  // ════════════════ C1.1
  D.section('C1.1 Nodes, topics, services, actions', 'C1.1');

  s = opener(
    'C1.1',
    'Many programs, one robot',
    ['Every box is a small program. Every dot is a message. There is no main program, and each box knows only the names of the messages it needs.'],
    `About ${U.MIN.T1} minutes`,
    `Transition slide (1 min).
Teal are the programs that sense, violet the ones that think, orange the ones that act. Amber is for people.

Ask: "Which box could you remove without stopping the robot?" The screen, certainly. The map, for a while. The safety program? The robot would still drive, and the people in the room would not notice. That makes it dangerous.

Ask: "Where is the main program?" There is none.`,
  );
  await D.fit(s, G + 'C1_part1_slide06_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: seven programs of a robot exchange messages, shown as moving dots');

  s = D.slide(
    'Text left',
    'Three ways to talk that you use every day',
    [
      '**The notice board.** Somebody writes, everybody who is interested reads. The writer does not wait for an answer.',
      '**The question.** You ask one person and get one answer. Until then you wait.',
      '**The order.** A letter to room 12 takes minutes. You hear how far it is, and you can cancel.',
      'Robot programs use the same three ways. In ROS 2, a widely used collection of robot software, they are called **topic**, **service** and **action**.',
    ],
    `THREE EVERYDAY PICTURES (3 min)
Do not explain ROS 2 yet. Let the class find more examples for each picture.

Notice board: the departure board in a station, a radio station, a group chat that you only read.
Question: "What time is it?", an information desk, looking up a word.
Order: a parcel, food delivery, a taxi with a dot on the map.

Then play a round: "You want to know the temperature outside all day long." Notice board. "You want to know the opening time of the library." Question. "The kitchen shall bake a pizza." Order.

These three pictures carry the whole of C1.1. The next slides take them one by one and add the ROS 2 words. The full name of ROS is Robot Operating System. What it is and what it is not comes a few slides later.`,
  );
  await fig(s, G + 'C1_part1_topic1_three_ways.gif', 'Animation in three parts: a notice board with one writer and two readers; a question with one answer; an order to a small robot that reports the remaining metres and can be cancelled', {
    key: '**Topic** for a stream of news, **service** for a question, **action** for a job that takes time.',
  });

  s = D.slide(
    'Text left',
    'A topic is a notice board with a name',
    [
      'The laser program puts every new measurement on the board **/scan**. This is called **publishing**.',
      'A program that wants the measurements reads the board. It **subscribes** to /scan.',
      'The two do not know each other. They only use the same name of the board. The board is called a **topic**, and one note on it is a **message**.',
      'There is no central program in between. At the start, the nodes find each other in the network.',
    ],
    `TOPICS (3 min)
The technical name is publish and subscribe: one writer, many readers, no answer. Several writers are allowed too. If two nodes publish speeds on the same topic, the wheels get two opinions. We meet this in a detective case at the end.

DEMONSTRATION: write "/scan" on the real board. One student is the laser. Every two seconds he writes a new number and wipes out the old one. Two others are readers. Send one reader out of the room. Does the laser notice? No.

Ask: "What is the difference from a phone call?" In a call both sides must be there, both know each other, and the caller waits.
Ask: "And from calling a function in your program?" A function call waits for the result. Publishing does not wait.

For those who know MQTT: there a central program, the broker, stands in the middle. ROS 2 with its standard settings has none. How the nodes find each other is a subject of part 2.`,
  );
  await fig(s, G + 'C1_part1_slide08_topic1_topic.gif', 'Animation: the laser driver publishes messages on the topic /scan; three subscribers receive copies, one of them joins later', {
    key: 'The writer does not wait and does not count its readers. **Good for a stream of data, bad for a question.**',
  });
  D.deeper(s, 'C1.G1', 'Complete nodes');

  s = D.slide(
    'Text left',
    'Join later: fine. Misspell the name: silence',
    [
      'A recorder that starts an hour later reads /scan too. The laser program is not changed and not restarted.',
      'So a robot can grow: a second screen, a new planner, a recorder.',
      'The same freedom has a weak side. A program that reads **/scann** opens a second board. It stays empty, and there is no error message.',
      'Capital letters count as well: /scan and /Scan are two boards.',
    ],
    `NAMES (2 min)
Continue the demonstration: the writer now writes on another board with the name "/scann". The readers wait in front of the old board. Nothing arrives, and there is no complaint.

Why does ROS 2 not warn? Because it cannot know what you meant. Perhaps the writer of /scann will start in a minute.

How do you find it? With the list of all topics, a few slides later. Two names that look nearly the same are the sign.

A good habit: copy names, do not type them. And let the nodes print at the start which topics they use.`,
  );
  await fig(s, A + 'C1_part1_topic1_misspelled.png', 'Drawing: the board /scan with three measurements is read by the navigator and a recorder; the board /scann with one letter too many stays empty, and the mapper reads it', {
    key: '**No error message does not mean that all is well.** A board without a writer looks like a quiet day.',
  });

  s = D.slide(
    'Title only',
    'The mail robot: five nodes, three topics',
    null,
    `THE RUNNING EXAMPLE (4 min)
Read the picture from left to right. The laser driver talks to the laser and publishes a scan ten times per second. The navigator reads it, decides, and publishes a speed. The base driver reads the speed, turns the wheels, and publishes how far the robot has come. The mapper reads the same scans and draws a map. The vision node reads the door signs once per second.

NAMES: /cmd_vel means "commanded velocity". /odom means "odometry", the counting of wheel turns from A3 and B1. These names are a habit of the ROS community. If your robot uses them, many ready packages work without changes.

A DRIVER is a program that speaks the language of one device and turns it into standard messages.

Ask: "How does the mapper find the laser?" By the name of the topic. This is enough.
Ask: "What must I change in the laser driver if I add the mapper?" Nothing.

The vision node has no arrow. It has nothing to do with driving. Remember it: in the exercise it makes the robot crash.

TWO VERSIONS OF THIS ROBOT are used in the lecture.
The exercise in Webots: 1 m/s, laser in the middle, around a corner to a box. All pictures and times of crashes come from it.
The version for a real ROS 2: 0.3 m/s, laser 10 cm in front of the middle, a straight corridor with a box. All terminal output, the recording and the RViz picture come from it.
The ideas and the names are the same, the numbers are not. The chapter has a table.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 4.1);
  const graph = (y0, small) => {
    node(s, 'laser_driver', 'reads the laser', 0.95, y0 + 0.9, 2.1, 0.85, X.S);
    node(s, 'navigator', 'decides', 5.6, y0 + 0.9, 2.1, 0.85, X.T);
    node(s, 'base_driver', 'turns the wheels', 10.25, y0 + 0.9, 2.1, 0.85, X.A);
    arr(s, 3.05, y0 + 1.325, 5.58, y0 + 1.325, X.S);
    arr(s, 7.7, y0 + 1.325, 10.23, y0 + 1.325, X.T);
    pill(s, '/scan', 3.75, y0 + 1.145, 1.1, X.S);
    pill(s, '/cmd_vel', 8.3, y0 + 1.145, 1.3, X.T);
  };
  graph(1.45);
  node(s, 'mapper', 'draws a map', 5.6, 4.2, 2.1, 0.85, X.T);
  node(s, 'vision', 'reads door signs', 0.95, 4.2, 2.1, 0.85, X.S);
  D.line(s, 4.3, 2.955, 4.3, 4.625, { w: 2.25, color: X.S });
  arr(s, 4.3, 4.625, 5.58, 4.625, X.S);
  D.line(s, 11.3, 2.35, 11.3, 1.78, { w: 2.25, color: X.A });
  D.line(s, 6.65, 1.78, 11.3, 1.78, { w: 2.25, color: X.A });
  arr(s, 6.65, 1.78, 6.65, 2.33, X.A);
  pill(s, '/odom', 8.4, 1.6, 1.1, X.A);
  [
    ['10 per second', 4.42, 3.05],
    ['10 per second', 8.3, 3.05],
    ['50 per second', 9.62, 1.45],
  ].forEach((r) => D.txt(s, r[0], { x: r[1], y: r[2], w: 1.5, h: 0.3, fontSize: 14, color: X.G }));
  D.txt(s, ['**/scan**: distances', '**/cmd_vel**: the wanted speed', '**/odom**: how far the wheels have come'], { x: 8.4, y: 4.05, w: 4.2, h: 1.2, fontSize: 16, paraSpaceAfter: 5 });
  D.txt(s, 'Boxes are **nodes**, the names on the arrows are **topics**. The laser driver does not know who reads. The mapper was added later, and no other program had to be changed.', {
    x: 0.6, y: 5.7, w: 12.1, h: 0.85, fontSize: 18,
  });

  s = D.slide(
    'Title only',
    'Sense, think, act now runs through three programs',
    null,
    `THE LOOP (3 min)
In A1 the robot had one program with one loop: sense, think, act, wait, and again. The same loop is here, but each step is a program of its own, and the arrows between them are messages.

Follow the loop with a finger: the laser driver senses, the navigator thinks, the base driver acts, the robot moves, and so the next scan looks different.

WHAT IS NEW: every arrow costs time, and every box can stop. If the navigator receives the scan 0.1 s later, the robot reacts 0.1 s later. If one box dies, the loop is open, and the others are not told. Both effects come back in this topic with measured numbers.

Ask: "Where does the rhythm come from now?" From the laser. The navigator is called when a scan arrives. It has no clock of its own.

In our exercise a scan is about 0.16 s old when it arrives. At 1 m/s this is 16 cm of driving.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 3.55);
  graph(0.95);
  [
    ['SENSE', 0.95, X.S],
    ['THINK', 5.6, X.T],
    ['ACT', 10.25, X.A],
  ].forEach((r) => D.txt(s, r[0], { x: r[1], y: 1.45, w: 2.1, h: 0.36, fontSize: 18, bold: true, color: r[2], align: 'center' }));
  D.line(s, 11.3, 2.7, 11.3, 4.3, { w: 3, color: X.INK });
  D.line(s, 2.0, 4.3, 11.3, 4.3, { w: 3, color: X.INK });
  arr(s, 2.0, 4.3, 2.0, 2.73, X.INK, { w: 3 });
  D.txt(s, '**the robot moves, and the next scan looks different**', { x: 3.6, y: 3.85, w: 6.1, h: 0.36, fontSize: 17, align: 'center' });
  [
    ['Each arrow takes time', 'In our exercise a scan is about 0.16 s old when it arrives. At 1 m/s the robot has driven 16 cm.', X.A],
    ['Each box can stop', 'Then the loop is open. The other programs get no message about it.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 5.1, 5.95, 1.45);
    D.txt(s, r[0], { x: x + 0.25, y: 5.2, w: 5.45, h: 0.4, fontSize: 18, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.25, y: 5.62, w: 5.45, h: 0.85, fontSize: 16.5 });
  });

  s = D.slide(
    'Text left',
    'A message is a form with fixed fields',
    [
      'Think of a printed form: name, date, address, each in its place. A message is such a form.',
      'Every topic has a **type**. It says which fields the form has, and in which order.',
      'The table shows the type of /scan, **LaserScan**, filled in by our robot.',
      'Nearly every message of a sensor says **when** and **where** it was measured.',
    ],
    `MESSAGE TYPES (3 min)
The form is written in a small text file. ROS 2 makes the Python and the C++ code from it. For computer engineers: it is like Protocol Buffers.

Read the table row by row.
stamp: the time, in seconds since 1 January 1970, here shortened.
frame_id: the name of the point from which the laser measures. Topic C1.2 is about these two fields.
angle_increment: 0.0175 rad is one degree. The field angle_min (not in the table) says where the first beam looks: −3.14 rad, that is straight back. Beam number 180 looks straight ahead.
range_min, range_max: this laser measures from 0.12 m to 8 m.
ranges: the 360 distances. The first two are nearly equal, because they hit the same wall behind the robot, one degree apart.

Ask: "Why is the smallest range in the message?" Because this laser cannot measure closer than 12 cm. A smaller number is no wall, it is nonsense, and the reader has to know.

SIZE: 360 distances with 4 bytes are 1,440 bytes. The whole message has 1,504 bytes (calculated and measured). Details are in C1.G2.

The most used types for mobile robots: LaserScan, Image, PointCloud2, Imu (sensor_msgs); Twist for a speed, Pose (geometry_msgs); Odometry, OccupancyGrid for a map (nav_msgs).`,
  );
  D.table(
    s,
    [
      ['Field', 'Our robot', 'What it says'],
      ['**stamp**', '1798202218.66', 'when it was measured (s)'],
      ['**frame_id**', 'laser_link', 'where the laser sits'],
      ['**angle_increment**', '0.0175', 'step between beams (rad)'],
      ['**range_min, max**', '0.12, 8.0', 'limits of this laser (m)'],
      ['**ranges**', '2.41, 2.41, …', '360 distances (m)'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.15, 1.95, 2.93], fs: 17, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, '**Ready forms exist** for laser, picture, speed, position and map.', 5.7, 5.15, 7.03, 1.3);
  D.deeper(s, 'C1.G2', 'Designing a message');

  s = D.slide(
    'Text left',
    'Why everybody uses the same form',
    [
      'A base from one company, a laser from another, a map program from a university: they fit, because all use the same form.',
      'A written rule adds the **units** in the table, and the directions: x forward, y left, z up.',
      'In 1999 NASA lost the spacecraft Mars Climate Orbiter. One program wrote pound-force seconds, another read newton seconds.',
    ],
    `UNITS (2 min)
The written rule for ROS is called REP 103. A REP is a "ROS Enhancement Proposal", a numbered document with an agreement of the community.

THE NUMBER: a push over a certain time is called an impulse. Its unit is newton second. One pound-force second is 4.45 newton seconds. So every small push of the spacecraft counted 4.45 times too little in the calculation of its path. The spacecraft came much too low over Mars. The report of the investigation board names the missing metric units in one file as the root cause.

The type of a message contains no unit that a computer could check. A field "ranges" with centimetres inside passes without an error. The rule helps only if people follow it.

Ask: "Your ultrasonic sensor gives centimetres. Where do you convert?" In the driver, once. Everything after the driver is in metres.

TEMPERATURE is sent in degrees Celsius.`,
  );
  D.table(
    s,
    [
      ['Quantity', 'In ROS messages', 'Do not send'],
      ['length', 'metre', 'cm, mm, inch'],
      ['angle', 'radian', 'degree'],
      ['time', 'second', 'ms'],
      ['speed', 'metre per second', 'km/h'],
      ['turning speed', 'radian per second', 'turns per minute'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 2.6, 2.23], fs: 17, rowH: 0.5 },
  );
  key(s, 'Your sensor gives centimetres? **Convert once, in its driver.** All programs behind it get metres.', 5.7, 4.6, 7.03, 1.6);
  src(s, `${cites('rep103', 'nasa_mco')}.`, 5.7, 6.4, 7.03);

  s = D.slide(
    'Title only',
    'ROS 2 brings the connection, the forms and the tools',
    null,
    `WHAT ROS 2 GIVES YOU (3 min)
Now the name has a meaning. ROS stands for Robot Operating System. The three cards are the three things you get.

1. THE CONNECTION: nodes find each other by the name of a topic, on one computer or on several.
2. THE FORMS: a laser scan looks the same for every laser. This is the reason why a map program written in one country runs on a robot built in another.
3. THE TOOLS AND PACKAGES: record, replay, look at the data. A package is a folder with programs that others can install. For Lyrical, 1,931 packages were listed as released on 26 December 2026. We counted them in the public list "rosdistro", file lyrical/distribution.yaml, version 2470d29: 663 repositories with a released version; a repository without a list of packages counts as one.

HISTORY: the first ROS comes from Stanford University and the company Willow Garage. Its support ended in May 2025. ROS 2 is a new design on top of an industrial network standard, made for products as well as for research (Macenski and others, 2022).

LINK TO AI: a neural network enters a robot as one more node. Pictures come in on one topic, commands go out on another.`,
  );
  [
    ['The connection', 'Programs find each other by the **name of a topic**, on one computer or on several.', md.MdHub, X.S],
    ['The forms', 'One form for a scan, one for a picture, one for a speed. **Every manufacturer can use them.**', md.MdDescription, X.T],
    ['The tools', 'Record, replay, look, measure. And packages with ready programs for maps, navigation and arms.', md.MdBuild, X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.35, 3.89, 3.3);
    D.dot(s, x + 0.25, 1.6, 0.8, r[3], '');
    D.txt(s, r[0], { x: x + 1.25, y: 1.6, w: 2.5, h: 0.8, fontSize: 21, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.7, w: 3.4, h: 1.8, fontSize: 18 });
  });
  await D.icon(s, md.MdHub, 0.98, 1.73, 0.54, 'FFFFFF', 'Network');
  await D.icon(s, md.MdDescription, 5.1, 1.73, 0.54, 'FFFFFF', 'Form');
  await D.icon(s, md.MdBuild, 9.22, 1.73, 0.54, 'FFFFFF', 'Tool');
  key(s, '**1,931 packages** were released for the ROS 2 of this course by December 2026. A new robot starts with the work of others, and a neural network joins as one more node.', 0.6, 4.9, 12.13, 1.3, 19);
  src(s, `Number of packages counted in the public list: ${cites('rosdistro')}. Design of ROS 2: ${cites('macenski2022')}.`);

  s = D.slide(
    'Title only',
    'What ROS 2 is not',
    null,
    `FOUR MISUNDERSTANDINGS (2 min)
The name causes the first one. ROS 2 does not start your computer and does not manage its memory. It is a set of libraries and programs on top of Linux, Windows or macOS.

It adds no intelligence. A bad navigator stays a bad navigator, now with good connections.

It is no simulator. Webots and Gazebo are separate programs that can be connected to ROS 2.

ROS 1 AND ROS 2: a tutorial with "roscore" or "catkin" is about the old system. Its last version reached the end of its support in May 2025. The commands of ROS 2 begin with "ros2".

A fifth misunderstanding for engineers: ROS 2 alone does not make a program run on time. Fast motor loops need more care. Part 2 treats this in C1.4.`,
  );
  D.table(
    s,
    [
      ['ROS 2 is not …', 'What is true'],
      ['… an operating system', 'It is a set of libraries and programs on top of Linux, Windows or macOS.'],
      ['… the brain of a robot', 'It carries messages. The decisions are made by the programs that you write or install.'],
      ['… a simulator', 'Webots and Gazebo are separate programs. They can be connected to ROS 2.'],
      ['… ROS 1', 'Tutorials with “roscore” or “catkin” are about the old system. Its support ended in May 2025.'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.4, 8.73], fs: 19, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  D.txt(s, 'The commands of ROS 2 begin with **ros2**. This is a quick test for a tutorial that you find in the web.', { x: 0.6, y: 5.65, w: 12.1, h: 0.5, fontSize: 18 });
  src(s, `End of ROS 1: ${cites('endoflife_ros1')}.`);

  s = D.slide(
    'Title only',
    'Which ROS 2? One with long support',
    null,
    `DISTRIBUTIONS (2 min)
A distribution is a set of versions that were tested together. A new one appears every year in May, near World Turtle Day on 23 May. The names go through the alphabet: Humble, Iron, Jazzy, Kilted, Lyrical. Every one has a turtle.

Every second one gets support for five years. The others live for about one and a half years.

ADVICE, December 2026
- A new project: Lyrical Luth on Ubuntu 26.04. Or Jazzy on Ubuntu 24.04, if a package that you need has not been released for Lyrical yet.
- A lab robot with Humble works until May 2027. Plan the change now.
- Do not mix two distributions on one robot. It may work and it may not.

BEFORE YOU INSTALL: which distribution does the driver of your robot support? This decides more than the calendar.

All terminal output in this deck was recorded with Lyrical Luth.`,
  );
  {
    const X0 = 3.55,
      W = 8.75,
      yr = (q) => X0 + ((q - 2022) / 10) * W;
    D.card(s, 0.6, 1.35, 12.13, 3.55);
    for (let y = 2022; y <= 2032; y++) {
      D.line(s, yr(y), 1.95, yr(y), 4.7, { w: 0.75, color: 'D3DAE0' });
      if (y < 2032) D.txt(s, String(y), { x: yr(y), y: 1.55, w: W / 10, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
    }
    [
      ['Humble', 'Ubuntu 22.04', 2022.39, 2027.4, X.G, 'until May 2027'],
      ['Jazzy', 'Ubuntu 24.04', 2024.39, 2029.4, X.S, 'until May 2029'],
      ['Kilted', 'Ubuntu 24.04', 2025.39, 2027.0, X.P, ''],
      ['Lyrical', 'Ubuntu 26.04', 2026.39, 2031.4, X.A, 'until May 2031'],
    ].forEach((r, i) => {
      const y = 2.02 + i * 0.67;
      D.txt(s, `**${r[0]}**`, { x: 0.85, y, w: 1.2, h: 0.52, fontSize: 18, valign: 'middle' });
      D.txt(s, r[1], { x: 1.95, y, w: 1.5, h: 0.52, fontSize: 14, color: X.G, valign: 'middle' });
      s.addText(r[5], {
        shape: S.roundRect, rectRadius: 0.06, x: yr(r[2]), y: y + 0.04, w: yr(r[3]) - yr(r[2]), h: 0.44,
        fill: { color: r[4] }, color: X.W, bold: true, fontSize: 15, align: 'center', valign: 'middle', margin: 2, objectName: r[0],
      });
      if (i === 2) D.txt(s, 'until December 2026', { x: yr(2027) + 0.12, y, w: 3, h: 0.52, fontSize: 15, color: X.G, valign: 'middle' });
    });
    D.line(s, yr(2026.98), 1.9, yr(2026.98), 4.8, { w: 2.5, color: X.INK, dash: 'dash' });
    D.txt(s, 'today', { x: yr(2026.98) - 0.8, y: 4.55, w: 0.72, h: 0.3, fontSize: 14, bold: true, align: 'right' });
  }
  D.txt(
    s,
    [
      '**For a new project** take the newest one with long support. In December 2026 this is **Lyrical Luth**.',
      '**For a robot that you have** ask first which one its driver supports.',
      '**In a tutorial** look for this name at the top of the page before you type a command.',
    ],
    { x: 0.6, y: 5.12, w: 12.1, h: 1.45, fontSize: 18, paraSpaceAfter: 6 },
  );
  src(s, `Dates: ${cites('endoflife_ros2', 'lyrical_release')}.`);

  s = D.slide(
    'Text left',
    'A service: one question, one answer',
    [
      '“Which floor is this map?” “Switch the lamp on.” For a short request there are **services**.',
      'One node offers the service. Another node sends a **request** and gets exactly one **response**.',
      'The answer can be late, or it never comes, because the other node has crashed. So the asking program must be able to go on without it.',
      'There is no report in between, and no cancel. Use a service for things that take a moment.',
    ],
    `SERVICES (3 min)
Topic: the news on the radio. Service: a question at the information desk.

GOOD EXAMPLES: clear the map, switch the camera on, start a calibration, give me the list of rooms.
BAD EXAMPLE: "Drive to the kitchen". The answer would come after two minutes. Until then you do not know whether the robot is driving or broken, and you cannot call it back.

THE BEGINNER'S MISTAKE: to ask inside a callback and to wait there for the answer. (A callback is a function that ROS 2 calls when something arrives. It comes in a few slides.) The answer needs the same worker that is waiting, so both wait for ever. C1.G3 shows the way out: ask, go on, and let ROS 2 call you when the answer is there.

For web people: a topic is a stream of events, a service is like a request to a web server.`,
  );
  await fig(s, G + 'C1_part1_slide13_topic1_srv.gif', 'Animation: a navigator asks the map server for the floor and receives one answer', {
    key: '**Ask only what can be answered at once**, and have a plan for the case that no answer comes.',
  });
  D.deeper(s, 'C1.G3', 'Inside services, actions');

  s = D.slide(
    'Title only',
    'Ask a service from the command line',
    null,
    `READ A COMMAND PIECE BY PIECE (3 min)
Many students see a command line for the first time. Read the command aloud like a sentence: "ros2, please call the service /lamp, whose form is SetBool, and fill in: data is true."

std_srvs/srv/SetBool has three parts: the package std_srvs (standard services), srv for "service", and the name of the form.

The form SetBool has two halves. Request: one field "data", true or false. Response: "success", true or false, and "message", a text.

The curly brackets are a short way to fill in the fields: name, colon, value. The quotation marks keep it together for the terminal.

The lamp is a node with 20 lines that we wrote for this test. The output is real, ROS 2 Lyrical.

Ask: "What happens if the lamp node is not running?" The command prints "waiting for service to become available..." and waits.`,
  );
  shell(s, `$ ros2 service call /lamp std_srvs/srv/SetBool "{data: true}"\nresponse:\nstd_srvs.srv.SetBool_Response(success=True, message='lamp is on')`, 0.6, 1.35, 12.13, 1.35, 17);
  pieces(
    s,
    [
      ['ros2 service call', 'the tool: I want to call a service', X.INK],
      ['/lamp', 'the name of the service', X.S],
      ['std_srvs/srv/SetBool', 'the form: one yes or no goes in, “success” and a text come out', X.T],
      ['"{data: true}"', 'the form filled in: the field **data** gets the value **true**', X.A],
      ["success=True, message=…", 'the response of the lamp node', '2E9E5B'],
    ],
    0.6, 2.95, 12.13, 0.6, 0.11, 3.75, { f1: 16, f2: 18 },
  );

  s = D.slide(
    'Text left',
    'An action: a long job that reports',
    [
      '“Bring this letter to room 12” takes minutes. For long jobs there are **actions**.',
      'The **goal** says what you want. The **feedback** reports again and again how it is going. The **result** says once how it ended.',
      'The node that sends the goal is the **client**. The node that does the work is the **server**.',
      'Driving to a room, moving an arm and charging the battery are offered as actions in many robots.',
    ],
    `ACTIONS (3 min)
The comparison that stays in the head: a food delivery. Goal: the order. Feedback: "in the kitchen", "on the way", a dot on the map. Result: delivered or not. Cancel: possible until it is too late.

In the animation the post office is the client, the navigator is the server.

REAL EXAMPLE: the navigation package Nav2 offers the action NavigateToPose. Its feedback contains the remaining distance, the estimated remaining time and the number of recoveries, that is, how often the robot had to free itself.

LINK TO AI: when a language model controls a robot, the actions can be its tools. The model chooses a goal, reads the feedback, and may cancel. The driving itself stays in the navigator. We come back to this in part D of the course.

What an action is made of (three services and two topics) is shown in C1.G3.`,
  );
  await fig(s, G + 'C1_part1_slide14_topic1_act.gif', 'Animation: the post office sends a goal to the navigator; the robot drives to room 12 and reports the remaining distance until it has arrived', {
    key: '**Goal, feedback, result.** And at any time the client may say: cancel.',
    src: `Example of a real navigator in the notes: ${cites('nav2_docs')}.`,
  });
  D.deeper(s, 'C1.G3', 'Inside services, actions');

  s = D.slide(
    'Text left',
    'Cancel: the client asks, the server stops safely',
    [
      'The letter is not needed any more. The client sends **cancel**.',
      'The robot is moving, so it cannot stop at once. The navigator brakes, brings the robot to a safe place if necessary, and then reports: cancelled.',
      'With an arm it is the same: first put down the glass, then stop.',
      '**Cancel is not an emergency stop.** The message can come late or get lost. No message in the network protects people. Lecture E3 shows what does.',
    ],
    `CANCEL (3 min)
Let the animation run twice. Ask: "Who decides where the robot stops?" The server. The client only asks.

Cancel is a request. The server may also refuse it, for example while a car is being lifted. The answer says whether the request was accepted.

Between "cancel" and "cancelled" some time passes. During this time the robot still moves. A client that sends the next robot into the corridor at once has made a mistake.

EMERGENCY STOP: the red button cuts the power of the motors or starts a safe stop in special hardware. It does not travel as a ROS message. And it is only an additional measure: it helps if a person sees the danger in time, and it replaces no other protection. A stop message in a network is no protective stop, whatever its name is. The standards for this are the subject of E3.

Ask: "The robot arrives in the same moment as the cancel. What does it report?" It may report success. The client must be ready for every ending.

The animation is a sketch. Speeds and distances are chosen so that one can see the braking.`,
  );
  await fig(s, G + 'C1_part1_topic1_cancel.gif', 'Animation: a robot drives to room 12; the client sends cancel; the robot brakes over a visible distance, stands, and the server reports: cancelled, I stand', {
    key: 'Between “cancel” and “cancelled” **the robot is still moving**. Wait for the report before you count on a free corridor.',
  });

  s = D.slide(
    'Title only',
    'Topic, service or action? Two questions decide',
    null,
    `COMPARISON (2 min)
Ask two questions about every new connection.
First: does somebody need an answer? If no: topic.
Second: how long does it take? A moment: service. Longer: action.

Read the table column by column, as three characters. Then cover it and let the students repeat it for a robot of their own project.

The numbers in the row "takes" are a rule of thumb, no limits of ROS 2. A useful test: can the caller stand still while it waits? If not, take an action.

HOW MANY SIDES: a topic may have many writers and many readers. A service and an action have one server and can have many clients.`,
  );
  D.table(
    s,
    [
      ['', 'Topic', 'Service', 'Action'],
      ['**Everyday picture**', 'notice board', 'information desk', 'order with delivery'],
      ['**Does an answer come?**', 'no', 'one answer', 'reports, then a result'],
      ['**How long?**', 'a stream without end', 'a moment', 'seconds to minutes'],
      ['**Can it be cancelled?**', 'nothing to cancel', 'no', '**yes**'],
      ['**Mail robot**', '/scan, /cmd_vel, /odom', 'save the map', 'drive to room 12'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 3.1, 2.8, 3.23], fs: 18, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  [
    ['1', 'Does somebody need an answer?', 'No: **topic**.'],
    ['2', 'Does it take longer than a moment?', 'No: **service**.  Yes: **action**.'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 5.1, 5.95, 1.4);
    D.dot(s, x + 0.25, 5.45, 0.65, X.DK, r[0], { fs: 22 });
    D.txt(s, r[1], { x: x + 1.15, y: 5.2, w: 4.6, h: 0.55, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 1.15, y: 5.75, w: 4.6, h: 0.6, fontSize: 18, valign: 'middle' });
  });

  s = D.slide(
    'Title only',
    'Your turn: topic, service or action?',
    null,
    `QUIZ (3 min)
Read the cases one by one. Students raise one finger for topic, two for service, three for action. Let one student with each opinion give a reason before you go on.

Do not tell the answers yet. They are on the next slide.

Case 6 is worth the discussion. Many say "service, because it is important". Ask back: "Who has to know that the robot has hit something?" More than one program.`,
  );
  const quiz = ['Temperature of a motor, twice per second', 'Drive to the charging station', 'Take one photo now', 'Angles of all joints, 500 times per second', 'Pick up the red cup', '“I have hit something!”'];
  quiz.forEach((t, i) => {
    const x = 0.6 + (i % 3) * 4.12,
      y = 1.35 + Math.floor(i / 3) * 2.05;
    D.card(s, x, y, 3.89, 1.85);
    D.dot(s, x + 0.25, y + 0.625, 0.6, X.DK, String(i + 1), { fs: 20 });
    D.txt(s, t, { x: x + 1.05, y: y + 0.15, w: 2.7, h: 1.55, fontSize: 19, bold: true, valign: 'middle' });
  });
  key(s, 'Ask the two questions for each case: **Does somebody need an answer? Does it take longer than a moment?** Then decide, and give your reason to your neighbour.', 0.6, 5.55, 12.13, 1.0);

  s = D.slide(
    'Title only',
    'Six cases: the answers',
    null,
    `ANSWERS (3 min)
1. Topic: a stream, several readers, no answer.
2. Action: long, with progress, must be cancelled if a person needs the robot.
3. Service: short, one answer. If the arm must first move for ten seconds: action.
4. Topic: a stream.
5. Action.
6. Topic: several nodes must know it at once, and the sender must not wait for an answer.

MORE ON CASE 6: a service goes to one node, and it fails if this node has crashed. Important does not mean service. And for the protection of people a message is not enough: a bumper must stop the motors without this way (E3).

If somebody argues well for another answer, accept it. In case 3 both are used in real cameras.`,
  );
  D.table(
    s,
    [
      ['Case', 'Way to talk', 'Reason'],
      ['**1** Temperature of a motor', '[[s|topic]]', 'a stream; a screen and an alarm may both read it'],
      ['**2** Drive to the charging station', '[[a|action]]', 'takes minutes, reports, can be cancelled'],
      ['**3** Take one photo now', '[[t|service]]', 'short, exactly one answer'],
      ['**4** Angles of all joints', '[[s|topic]]', 'a stream, 500 messages per second'],
      ['**5** Pick up the red cup', '[[a|action]]', 'takes seconds, can fail, can be cancelled'],
      ['**6** “I have hit something!”', '[[s|topic]]', 'several nodes must know it, and the sender must not wait'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 1.9, 6.23], fs: 18, rowH: [0.48, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  key(s, '**Case 6:** important does not mean service. And a message alone is not enough to protect people: the bumper must also stop the motors directly.', 0.6, 5.45, 12.13, 1.1);

  s = D.slide(
    'Title only',
    'How to read the two programs that follow',
    null,
    `BEFORE THE CODE (3 min)
The next two slides show programs in Python. This slide has the words that a beginner needs. Who writes Python every week can skip it.

THE STYLE IS NEW for many students. They know the loop: read, decide, wait, and again. Here you say which function belongs to which event, and then you hand over the control. ROS 2 waits and calls. People who write apps or web pages know this. It is called event-driven.

EVERYDAY PICTURE: you do not stand behind the door all day and look whether somebody comes. You mount a bell. "When it rings, then I open." The bell is the event, opening is the callback.

THE WORDS: a class is a plan. From the plan "Battery" one battery node is built when the program starts. "self" is this one node, so self.volts is a number that the node keeps from one call to the next.

Python counts from 0, and the second number of a range is not included: 160:200 are the values number 160 to 199.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.95);
  [
    ['1.0 second is over', 'tick()', 1.5, X.S],
    ['a scan arrives', 'on_scan(scan)', 2.42, X.S],
  ].forEach((r) => {
    H.box(s, r[0], '', 0.9, r[2], 3.2, 0.72, r[3], { fs: 18 });
    arr(s, 4.12, r[2] + 0.36, 5.08, 2.32 + (r[2] > 2 ? 0.2 : -0.2), X.G, { w: 2.5 });
    arr(s, 8.02, 2.32 + (r[2] > 2 ? 0.2 : -0.2), 8.98, r[2] + 0.36, X.G, { w: 2.5 });
    H.box(s, r[1], '', 9.0, r[2], 3.4, 0.72, X.T, { fs: 18 });
  });
  H.box(s, 'spin', 'waits and calls', 5.1, 1.77, 2.9, 1.1, X.DK, { fs: 22, fs2: 16 });
  D.txt(s, '**When** this happens, **then** call that function. A function that is called in this way is a **callback**.', { x: 0.6, y: 3.42, w: 12.1, h: 0.42, fontSize: 19 });
  pieces(
    s,
    [
      ['class Battery(Node)', 'the plan of our node. It can do everything that a **Node** of ROS 2 can do', X.INK],
      ['def __init__(self)', 'a function that runs once, at the start of the node', X.S],
      ['self', 'this node itself. **self.volts** is a number that it remembers', X.T],
      ['ranges[160:200]', 'a part of a list: the values number 160 to 199', X.A],
      ['# text', 'a remark for people. The computer skips it', X.G],
    ],
    0.6, 3.98, 12.13, 0.47, 0.07, 3.3, { f1: 16, f2: 17.5 },
  );

  s = D.slide(
    'Text right',
    'A program that speaks: the battery node',
    [
      'This node publishes the voltage of the battery once per second.',
      '**A** gives the node its name.',
      '**B** opens the topic **voltage**. Its form is Float32: one number. Up to 10 messages may wait.',
      '**C** orders a call of **tick** every 1.0 second.',
      '**D** fills in the form and publishes it.',
      '**E**: **spin** waits and calls **tick** when it is time. Without this line the program would end at once.',
    ],
    `A PUBLISHER (4 min)
Do not read all lines. Point to the five letters. A line that begins with # is a remark for people.

"class Battery(Node)" means: my program is a node and gets everything that a node can do.

super().__init__('battery') starts the part that comes from ROS 2, and gives the node its name in the network.

Why not "while True: publish, sleep one second"? It works, until the node must also listen to something. While it sleeps, it hears nothing.

The program was run exactly as shown, after the three lines "import" at the top, which are left out here. The complete file is on the first slide of C1.G1. In a second terminal, "ros2 topic echo /voltage" shows data: 12.55...

self.volts goes down by 0.01 in every call, so that one sees a change. A real node would ask the battery.`,
  );
  D.code(
    s,
    `class Battery(Node):
    def __init__(self):
        super().__init__('battery')              # A
        self.pub = self.create_publisher(
            Float32, 'voltage', 10)              # B
        self.create_timer(1.0, self.tick)        # C
        self.volts = 12.6

    def tick(self):
        self.volts -= 0.01
        self.pub.publish(
            Float32(data=self.volts))            # D

rclpy.init()
rclpy.spin(Battery())                            # E`,
    0.6, 1.35, 7.1, 5.0, 14,
  );
  D.deeper(s, 'C1.G1', 'Complete nodes');

  s = D.slide(
    'Text right',
    'A program that listens: the safety stop',
    [
      'In A1 this robot had a loop: sense, think, act, wait. Here ROS 2 calls **on_scan** for every scan.',
      '**A** takes the smallest distance straight ahead. Beam 180 looks forward.',
      '**B** makes a speed form. All its numbers are zero.',
      '**C**: if there are more than 0.6 m of space, the speed is 0.3 m/s.',
      '**D** publishes the speed. If C did not happen, this is a stop.',
      '[[a|Think:]] what does the robot do if no scan arrives any more?',
    ],
    `A SUBSCRIBER (4 min)
Compare with the loop of A1. The rhythm now comes from the laser.

STOPPING IS THE DEFAULT: Twist() is a form with six zeros, three speeds and three turning speeds. Only if the test succeeds does the robot get a speed. Write safety code in this order: stop, unless.

The function belongs into a node like the battery node. Only the part that is new is shown.

THE QUESTION ON THE SLIDE: if no scan arrives, on_scan is not called and nothing is published. The base driver keeps the last command. If it was 0.3 m/s, the robot drives on. The node cannot notice this, because it only wakes up when a message arrives. Leave the question open. The slides about silence and the watchdog answer it.

A SECOND WEAKNESS: the function fits our simulated laser, with 360 beams and no holes. A real laser reports "inf" for a beam without an echo and "nan" (not a number) for a failed one. min() of a list with nan gives sometimes nan and sometimes the smallest number, it depends on the order. Part 2 tests such a case, and C1.G1 says what to do.

THE NAME "safety stop" is the name of our small program. It stops the robot before a box. It does not protect people: that needs certified devices (E3).

WHICH FORM? Our small robot listens to the form Twist. Many real drive controllers, also the one in part 2, want TwistStamped: a Twist with a header, that is with a time stamp. If you send Twist to such a robot, nothing arrives, although the name of the topic is right. So look at the type first (next slide). The field is then cmd.twist.linear.x, and cmd.header.stamp gets the time of now.

The complete file is in C1.G1. There the 0.6 is a parameter, which comes in a few slides.`,
  );
  D.code(
    s,
    `def on_scan(self, scan):
    # A: beams 160 to 199 look ahead
    ahead = min(scan.ranges[160:200])

    # B: a new form, all speeds are zero
    cmd = Twist()

    # C: drive only if there is space
    if ahead > 0.6:           # m
        cmd.linear.x = 0.3    # m/s

    # D: publish on cmd_vel
    self.pub.publish(cmd)`,
    0.6, 1.35, 7.1, 4.6, 15,
  );
  D.deeper(s, 'C1.G1', 'Complete nodes');

  s = D.slide(
    'Title only',
    'Ask the running robot: who is there?',
    null,
    `COMMAND LINE, PART 1 (3 min)
The robot is running. From any terminal, also from another computer, you can look into it without changing or stopping a program.

The output is real: our simulated mail robot with ROS 2 Lyrical. (This version has four nodes. The exercise has five.) The dots stand for topics that ROS 2 adds itself, such as /rosout for the log.

READ IT TOGETHER: four programs are running. The topic /scan carries messages of the type LaserScan from the package sensor_msgs. "-t" means "show the types too".

/tf and robot_state_publisher belong to topic C1.2.

Ask: "Which node publishes /cmd_vel?" The list does not say it. The command ros2 topic info /cmd_vel -v does. The tools give pieces, and you put them together.

rqt_graph draws nodes and topics as a picture.

Remember the misspelled name? Here you would see /scan and /scann in one list.

TWO TYPES ON ONE NAME: if one node writes Twist and another one wants TwistStamped, the list shows both types in one pair of brackets. Then nothing arrives. Part 2 has such a robot: its drive controller wants TwistStamped.`,
  );
  shell(s, `$ ros2 node list\n/base_driver\n/laser_driver\n/robot_state_publisher\n/safety_stop`, 0.6, 1.35, 6.0, 2.1, 17);
  shell(s, `$ ros2 topic list -t\n/cmd_vel [geometry_msgs/msg/Twist]\n/odom [nav_msgs/msg/Odometry]\n/scan [sensor_msgs/msg/LaserScan]\n/tf [tf2_msgs/msg/TFMessage]\n...`, 0.6, 3.7, 6.0, 2.1, 15.5);
  key(s, ['**Which programs are running?**', '**ros2 node list** prints one line for each node. A name is missing? Then the program has not started, has crashed, or runs in another network.'], 6.85, 1.35, 5.88, 2.1);
  key(s, ['**Which boards exist, with which form?**', '**ros2 topic list -t** prints the name and, in brackets, the type. Look for two names that are nearly the same, and for two types on one name.'], 6.85, 3.7, 5.88, 2.1);
  D.txt(s, 'You can do this while the robot drives, from any computer in its network. The robot is not disturbed.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Ask the running robot: does data flow?',
    null,
    `COMMAND LINE, PART 2 (3 min)
hz is the short form of hertz, "per second". The command counts messages until you press Ctrl-C.

READ THE FIRST BLOCK: ten messages per second on average. The shortest pause was 95 ms, the longest 105 ms. For a safety function the longest pause matters more than the average.

echo shows the content of the messages. With --once it stops after the first one. The form Twist has six numbers. Here only one is not zero: forward with 0.3 m/s.

A THIRD COMMAND: ros2 topic bw /scan measures the amount of data. For our laser it says 1.50 KB per message.

Ask: "echo shows a wall at 0.00 m in every direction. What now?" Look at the laser and its cable, not at the navigator.

ORDER OF QUESTIONS: is the node there, is the topic there, does data flow, is the content sensible? We need this order again at the end of C1.3.`,
  );
  shell(s, `$ ros2 topic hz /scan\naverage rate: 10.00\n  min: 0.095s max: 0.105s std dev: 0.002s`, 0.6, 1.35, 6.0, 1.6, 15);
  shell(s, `$ ros2 topic echo --once /cmd_vel\nlinear:\n  x: 0.3\n  y: 0.0\n  z: 0.0\nangular:\n  x: 0.0\n  y: 0.0\n  z: 0.0`, 0.6, 3.2, 6.0, 3.3, 16);
  key(s, ['**How often does a message come?**', '10.00 per second. The longest pause was 0.105 s. **Look at the longest pause**, the average can hide it.'], 6.85, 1.35, 5.88, 1.6);
  key(s, ['**What is written in it?**', '**echo** prints the filled-in form, **--once** only one.', '**linear x** is the speed forward: 0.3 m/s. **angular z** is the turning speed: 0. So this robot drives straight on.', 'Do the numbers make sense? A wall at 0.00 m on all sides points to a broken laser or cable.'], 6.85, 3.2, 5.88, 3.3);

  s = D.slide(
    'Text left',
    'One worker serves all callbacks of a node',
    [
      'A node can have several callbacks: one checks the distance, one looks for door signs. Who calls them?',
      'The part of ROS 2 that calls them is the **executor**. Normally it has one worker, and this worker does one job after the other.',
      'Reading a door sign takes 0.35 s. During this time the distance is not checked, although the two jobs have nothing in common.',
      'Both functions are correct. Only together are they dangerous.',
    ],
    `THE EXECUTOR (3 min)
This is an important slide for people who write software, because the mistake cannot be seen in either function.

DEMONSTRATION: one student at a desk is the executor. Others bring cards with jobs: "clap once" (short) and "write the alphabet backwards" (long). The clapping stops. Now add a second student who takes only the long cards.

The same effect in a web browser: a slow function in JavaScript freezes the whole page.

WHAT CAN YOU DO?
1. Make the callback short. Do the long work somewhere else.
2. Give the node a second worker, and put the slow callback into a group of its own (callback group).
3. Put the slow job into a program (a process) of its own. Then a crash stays separate as well.
A second node alone does not help: two nodes in one program can share one worker. The exercise shows it.

The next slide shows measured numbers. C1.G4 explains in which order the worker takes the jobs.`,
  );
  await fig(s, A + 'C1_part1_topic1_worker.png', 'Drawing: three jobs wait for one worker, the executor; on the time line, the job door signs with 0.35 seconds stands between two checks of the distance', {
    key: 'A callback should return quickly. **Slow work gets a worker of its own**, or a program of its own.',
  });
  D.deeper(s, 'C1.G4', 'Executors and timing');

  s = D.slide(
    'Text left',
    'Measured: a slow job stops the safety check',
    [
      'We wrote a small ROS 2 node. A safety check shall run every 100 ms. A camera function runs once per second and takes 350 ms.',
      '**One worker:** the longest pause between two safety checks is **355 ms**.',
      '**Two workers**, and ROS 2 is told that both jobs may run at the same time: the longest pause is **105 ms**.',
      'At 1 m/s the robot drives 36 cm in the first case before it looks again. In the second case it is 11 cm.',
    ],
    `MEASURED (3 min)
Real measurement: a Python node, ROS 2 Lyrical, on a laptop. The camera work is a pause of 350 ms (time.sleep). Each teal line is one safety check, each violet block one run of the camera function. On another computer the numbers differ by some milliseconds.

WORKED NUMBERS: 1 m/s times 0.355 s = 0.355 m. 1 m/s times 0.105 s = 0.105 m.
If the robot has 60 cm to stop, more than half of it is gone before the program looks.

HOW DO TWO WORKERS LOOK IN CODE? MultiThreadedExecutor(num_threads=2), and a separate callback group for the slow function. The group is the sentence "both may run at the same time". A second worker alone does not help: with two workers and one group we measured 456 ms. The reason is in C1.G4.

A HINT FOR PYTHON: a slow loop in pure Python disturbs the second worker a little, because Python programs share one lock. We measured 120 ms. A separate program avoids this.

In the exercise the same effect lets the mail robot crash into a box, and one constant repairs it.`,
  );
  await fig(s, G + 'C1_part1_topic1_worker_measured.gif', 'Animation of a measurement over three seconds: with one worker the safety check has gaps of 355 milliseconds while the camera function works; with two workers the longest gap is 105 milliseconds', {
    key: 'The code of both functions stayed the same. **A second worker alone does not help:** without the permission it was 456 ms.',
    src: 'Own measurement: Python node, ROS 2 Lyrical, December 2026 (C1_part1_measurements.json).',
  });
  D.deeper(s, 'C1.G4', 'Executors and timing');

  s = D.slide(
    'Title only',
    'When a node dies, the others hear nothing',
    null,
    `SILENCE (3 min)
This slide answers the question from the safety node: what happens when no scan arrives any more?

The numbers come from the exercise (mail robot in Webots). The laser driver dies 6.0 seconds after the start, while the robot drives towards the box with 1 m/s. The navigator still hears the odometry, but its callback for scans is not called any more. Only this callback sends commands, so no new command comes. The base driver still has the last one: drive. After 9.6 seconds the robot hits the box.

WHY IS THERE NO ERROR? The reader of a notice board sees an empty board. It cannot tell "there is no news" from "the writer is dead". You have to build this difference yourself.

Ask: "Who could notice it?" The navigator could check the age of the last scan with a timer. The base driver could check the age of the last command. The operator could look at a screen. Each of them needs a clock, because no message comes.

Ask: "Where would you put the check?" Close to the motor. There it also notices a dead navigator and a broken network. But this check hears only that no command comes. It notices the dead laser only because our navigator falls silent too. A navigator that sends its last command again and again would hide the dead laser. So the navigator should also check the age of its scans.

IN THE EXERCISE the console prints "the node laser_driver has died" and "CRASH". This text comes from the simulator, which sees everything. The navigator gets nothing.`,
  );
  {
    const x0 = 1.0, W = 11.3, t = (q) => x0 + (q / 11) * W;
    D.card(s, 0.6, 1.35, 12.13, 2.75);
    const bar = (a, b, y, txt, col) =>
      s.addText(txt, { shape: S.rect, x: t(a), y, w: t(b) - t(a), h: 0.55, fill: { color: col }, color: X.W, fontSize: 16, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: txt });
    bar(0, 6, 2.2, 'scans arrive, the robot drives', X.S);
    bar(6, 9.6, 2.2, 'silence, the robot drives on', X.A);
    D.line(s, t(6), 1.95, t(6), 3.2, { w: 2.5, color: X.INK, dash: 'dash' });
    D.txt(s, 'the laser program dies', { x: t(6) - 3.2, y: 1.6, w: 3.1, h: 0.36, fontSize: 16, bold: true, align: 'right' });
    D.txt(s, '[[a|crash]]', { x: t(9.6) + 0.12, y: 2.2, w: 1.3, h: 0.55, fontSize: 20, valign: 'middle' });
    D.line(s, t(0), 3.35, t(11), 3.35, { w: 1.5 });
    for (let q = 0; q <= 10; q += 2) {
      D.line(s, t(q), 3.29, t(q), 3.42, { w: 1.5 });
      D.txt(s, q + ' s', { x: t(q) - 0.4, y: 3.48, w: 0.8, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
    }
  }
  [
    ['laser_driver', 'has crashed and sends nothing', X.S],
    ['navigator', 'sends a command only when a scan arrives. No scan, no command', X.T],
    ['base_driver', 'still has the last command: drive with 1 m/s', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 4.35, 3.89, 1.4);
    D.txt(s, r[0], { x: x + 0.25, y: 4.43, w: 3.4, h: 0.4, fontSize: 18, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.25, y: 4.85, w: 3.45, h: 0.82, fontSize: 16.5 });
  });
  D.txt(s, 'A reader cannot tell “there is no news” from “the writer is dead”. **ROS 2 sends no error message in this case.**', { x: 0.6, y: 5.98, w: 12.1, h: 0.45, fontSize: 18.5 });
  src(s, 'Times measured in the exercise of this lecture (Webots R2027a).');

  s = D.slide(
    'Text left',
    'A watchdog turns silence into a stop',
    [
      'Train drivers must press a pedal again and again. If they do not, the train brakes. A **watchdog** does the same with programs.',
      'The base driver measures the time since the last command. After 0.3 s without a command it stops the wheels.',
      'In the exercise this is one constant. The robot stands after 6.3 s, long before the box.',
      'How long should it wait? Commands come every 0.1 s. Three to five periods are a good start: 0.3 to 0.5 s.',
    ],
    `THE WATCHDOG (3 min)
Let the animation run twice: above without, below with the watchdog. Same robot, same moment of the crash.

Ask: "Why not 0.01 s?" Because commands arrive every 0.1 s. The robot would brake between two normal commands. "Why not 5 s?" It would drive 5 m first.

WHERE? In the base driver, close to the motor. It then notices a dead navigator and a broken network. It notices a dead laser program only if the navigator falls silent as well. Ours does, because it sends a command only when a scan arrives.

WHAT IT DOES NOT SEE: a navigator that goes on sending commands without new scans, or wrong commands in the right rhythm, or a laser that repeats an old picture. It notices silence, nothing else. So each node must watch its own input too (C1.G1).

IN REAL SYSTEMS: the drive controller for two wheels in ros2_control has such a time, cmd_vel_timeout, 0.5 s if you change nothing (part 2, C1.4). ROS 2 also has settings of a topic that report silence: "deadline" and "liveliness" (C1.G8).

Three to five periods is a rule of thumb. The right value follows from the speed and from the space you have: at 1 m/s, 0.3 s are 30 cm, plus the braking.

After the stop: should the robot drive on when the commands come back? Ours does. Think about the person who stands in front of it in this moment.

NO PROTECTION FOR PEOPLE: this watchdog is a rule in an ordinary program. What protects people is the subject of E3.`,
  );
  await fig(s, G + 'C1_part1_topic1_watchdog.gif', 'Animation with two lanes: without a watchdog the robot drives on after the laser driver has died and crashes at 9.6 seconds; with a watchdog of 0.3 seconds it stands at 6.3 seconds', {
    key: '**No command for 0.3 s means stop.** This decision belongs close to the motor.',
    src: `Measured in Webots R2027a. Watchdog in a real drive controller: ${cites('ros2_diff_drive')}.`,
  });

  s = D.slide(
    'Text left',
    'Parameters: change a number, leave the code alone',
    [
      'Our safety stop has the number 0.6 in its code. Good in the lab, too close in a hospital.',
      'Such a number becomes a **parameter**: it has a name and a first value, and you can change it **while the robot runs**.',
      'All parameters can stand in one text file: one for the lab, one for the hospital, the same program.',
      '[[a|Careful:]] read the parameter each time you need it. A copy from the start never changes.',
    ],
    `PARAMETERS (3 min)
The terminal output is real. After "set", the simulated robot kept a larger distance at the next approach.

READ THE COMMAND: param get, then the node, then the name of the parameter. "Double" is the type: a number with decimals.

THE MISTAKE IN THE LAST LINE: self.limit = self.get_parameter('stop_at').value in the start function, and then using self.limit. The command line says "successful", and nothing changes. It returns as a detective case.

WHAT IS A GOOD PARAMETER? A number that depends on the robot, on the place or on the wish of the customer. A safety limit that must not be changed without a new check is a bad one. A parameter can be declared read-only or get an allowed range.

For machine learning people: these are like hyperparameters, set by a person. They are no weights of a network.

The file has the ending .yaml. An example is in C1.G5.`,
  );
  shell(s, `$ ros2 param get /safety_stop stop_at\nDouble value is: 0.6\n$ ros2 param set /safety_stop stop_at 1.0\n+ Set parameter successful`, 5.7, 1.35, 7.03, 1.75, 16);
  pieces(
    s,
    [
      ['get', 'read the value', X.S],
      ['set', 'write a new value', X.A],
      ['/safety_stop', 'the node that owns the parameter', X.T],
      ['stop_at', 'the parameter: a distance in metres', X.INK],
    ],
    5.7, 3.3, 7.03, 0.52, 0.09, 2.2, { f1: 16, f2: 17 },
  );
  key(s, '**Ask for every number in your code:** who will want to change it?', 5.7, 5.8, 7.03, 0.8);

  s = D.slide(
    'Title only',
    'One command starts the whole robot',
    null,
    `LAUNCH FILES (2 min)
Without a launch file you open one terminal for each node and type each command by hand, every morning.

The file is a small Python program that returns a list: which nodes, with which parameters, with which names. Launch files can also be written in XML or YAML. C1.G5 shows a complete one.

Ctrl-C stops all of them together.

A launch file can include others. A real robot has one for the base, one for the sensors, one for navigation. In simulation the first two are replaced and the third stays the same.

Ask: "Which node starts first?" You do not know, and you must not rely on it. They start at the same time. A good node waits until the others are there. If your robot works only when you start things in a certain order, a node needs repair.

In the picture three things are started, as in the ROS 2 version of the exercise: the simulated robot, the safety stop with its parameter, and robot_state_publisher, which we need in C1.2.`,
  );
  shell(s, '$ ros2 launch ./post.launch.py', 0.6, 1.35, 12.13, 0.75, 20);
  D.card(s, 0.6, 2.35, 12.13, 2.6);
  H.box(s, 'launch file', 'a list of what to start', 1.0, 3.2, 2.6, 0.95, X.DK, { fs: 19, fs2: 15 });
  [
    ['robot.py', 'plays the laser and the wheels', X.S, 2.5],
    ['safety_stop.py', 'with stop_at = 0.8', X.T, 3.28],
    ['robot_state_publisher', 'with the description of the robot', X.INK, 4.06],
  ].forEach((r) => {
    arr(s, 3.62, 3.675, 5.18, r[3] + 0.33, X.G, { w: 2.5 });
    H.box(s, r[0], '', 5.2, r[3], 3.3, 0.66, r[2], { fs: 17 });
    D.txt(s, r[1], { x: 8.7, y: r[3], w: 3.9, h: 0.66, fontSize: 17, valign: 'middle' });
  });
  D.txt(
    s,
    [
      'A **launch file** starts all nodes with their names and parameters. Ctrl-C stops all of them.',
      'The nodes start at the same time. A good node waits until the others are there.',
      'For a simulation, two lines of the list change. The rest stays the same.',
    ],
    { x: 0.6, y: 5.15, w: 12.1, h: 1.4, fontSize: 18, paraSpaceAfter: 6 },
  );
  D.deeper(s, 'C1.G5', 'Names, launch, packages');

  s = D.slide(
    'Title only',
    'Two robots, one network: names keep them apart',
    null,
    `NAMESPACES (3 min)
You buy a second mail robot and switch it on. Both publish /scan. Now navigator 1 gets the walls of robot 2 as well, and it brakes for obstacles that are not there. This happens easily in a lab with several robots.

A NAMESPACE is a first name for everything that belongs to one robot. It works like a folder: /robot1/scan is the file "scan" in the folder "robot1".

The program does not change. It says "scan" without a slash, and the start command or the launch file adds "robot1". If the program says "/scan" with a slash, it means the board in the main folder, and the namespace has no effect.

Ask: "Two robots share one map. Which topics get a first name, and which do not?" /map stays common. Scan and commands are separate.

ANOTHER WAY is a different number, the domain ID, for each group in the lab. Then the robots do not see each other at all (C1.G5 and part 2).`,
  );
  [
    [0, '[[a|The same name for both]]', X.A],
    [6.18, '[[k|A first name for each robot]]', X.OK],
  ].forEach(([dx, t, col], k) => {
    D.card(s, 0.6 + dx, 1.35, 5.95, 3.0);
    D.txt(s, t, { x: 0.85 + dx, y: 1.47, w: 5.4, h: 0.42, fontSize: 19 });
    [2.15, 3.3].forEach((y, i) => {
      node(s, 'laser ' + (i + 1), '', 0.85 + dx, y, 1.25, 0.66, X.S, { fs: 16 });
      node(s, 'navigator ' + (i + 1), '', 4.75 + dx, y, 1.6, 0.66, X.T, { fs: 16 });
      if (k) {
        arr(s, 2.1 + dx, y + 0.33, 4.73 + dx, y + 0.33, X.S);
        pill(s, `/robot${i + 1}/scan`, 2.5 + dx, y + 0.13, 1.7, X.S, { fs: 15, h: 0.4 });
      }
    });
    if (!k) {
      arr(s, 2.1, 2.48, 2.95, 2.95, col);
      arr(s, 2.1, 3.63, 2.95, 3.17, col);
      arr(s, 3.95, 2.95, 4.73, 2.48, col);
      arr(s, 3.95, 3.17, 4.73, 3.63, col);
      pill(s, '/scan', 2.95, 2.86, 1.0, col, { fs: 16, h: 0.4 });
    }
  });
  D.txt(s, 'Each navigator gets the walls of both robots.', { x: 0.6, y: 4.5, w: 5.95, h: 0.4, fontSize: 17, align: 'center' });
  D.txt(s, 'Each navigator gets its own walls.', { x: 6.78, y: 4.5, w: 5.95, h: 0.4, fontSize: 17, align: 'center' });
  key(s, ['The first name is called a **namespace**. It works like a folder, and it is given at the start of the program.', 'In your code write the topic as **scan**, without a slash. **/scan** with a slash would stay the same for both robots.'], 0.6, 5.1, 12.13, 1.4);
  D.deeper(s, 'C1.G5', 'Names, launch, packages');

  s = D.slide(
    'Text left',
    'Everybody on the network can join',
    [
      'A new node only has to know the name and the form of the topic. This makes ROS 2 practical in the lab.',
      'It also means: a stranger in the same network can read the camera and send speeds to the wheels. ROS 2, as you install it, asks for no password.',
      'In 2017 and 2018 researchers searched the internet and found **more than 100** computers with the older ROS 1 that anyone could reach. Some belonged to real robots.',
      'Protection exists. It must be switched on. Lecture **E6** shows how.',
    ],
    `SECURITY, ONE SLIDE (2 min)
Keep it short here. The lecture E6 "Robot security" treats the subject.

As installed, ROS 2 has its security functions switched off. They need keys and permission files for every node (SROS 2). ROS 2 looks for other nodes only in the local network, as far as the network lets it.

THE STUDY: DeMarinis and others scanned the internet for ROS 1 systems between 2017 and 2018 and found over 100. Some were simulations, some real robots. With the permission of the owners they could read a camera and move a robot.

THREE RULES THAT NEED NO KNOWLEDGE
1. Do not connect a robot to the open Wi-Fi of the building.
2. Never make its computer reachable from the internet.
3. On your own laptop: with ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST, nodes look for each other only inside this computer. This is no lock. A program on another computer that has your address in its list (ROS_STATIC_PEERS) can still connect, and Zenoh does not read this variable. So rule 1 stays, and you never try a program with speed commands in a network with a robot.

Ask: "Who is in the network of our lab at this moment?"`,
  );
  await fig(s, A + 'C1_part1_topic1_open_network.png', 'Drawing: navigator and base driver in one Wi-Fi network; a stranger in the same network publishes a speed on the same topic, and the wheels obey', {
    key: 'Until then: **keep robots in a network of their own**, and never make them reachable from the internet.',
    src: `${cites('demarinis2019', 'ros2_docs_security')}.`,
  });
};
