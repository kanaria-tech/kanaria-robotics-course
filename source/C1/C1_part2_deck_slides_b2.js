// C1 part 2: topic C1.8 and the end of the main part
module.exports = async (H, U) => {
  const { D, pres, X, A, G, S, md, src, opener, fig, cap, cites, takeaway } = H;
  const { shell, pieces, key, cases, two, node, pill, arr } = U;
  let s;

  // ════════════════ C1.8
  D.section('C1.8 When not to use ROS', 'C1.8');

  s = opener(
    'C1.8',
    'When ROS does not fit',
    ['A drone needs no ROS to fly. A toy car does not need it either. When is it worth the effort, and what do the others use?'],
    `About ${U.MIN.T8} minutes`,
    `Transition slide (1 min).
The dots are messages between the drone and a remote control on the ground. Their language is called MAVLink. We look at one of its messages.

Ask: "You have learned ROS 2 for two lectures. Why should a company not use it?" Collect: size, energy, starting time, certificates for safety, long support, knowledge in the team. Tick them off during the topic.`,
  );
  await D.fit(s, G + 'C1_part2_slide36_topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a drone hovers and exchanges messages with a remote control on the ground');

  s = D.slide(
    'Title only',
    'What do you get, and what do you give?',
    null,
    `BOTH SIDES (3 min)
The benefits are largest in research and teaching: the robot changes every week, and many people work on it.

The costs are largest in a product that is built 100,000 times and does one thing. Every megabyte counts there, one team looks after the program for ten years, and the laser is never exchanged.

A MIDDLE WAY is common: develop with ROS 2, find out what the robot needs, then replace parts. Or keep ROS 2 on the large computer and leave everything urgent on the small one.

SUPPORT: a version of ROS 2 with long support gets updates for five years, the present one until May 2031. A machine in a factory often runs longer. Who takes care of it in year six? Ask this before the sale.

SAFETY: ROS 2 as you download it has no certificate for functional safety. In machines that need one, the safety part is separate (E3).

Ask: "Your final project: with or without?" A line follower with one chip: without. A robot with a laser that finds its way: with.`,
  );
  two(
    s,
    [
      ['You get', X.OK, ['- finished parts: drivers, maps, navigation, arms', '- tools: record, replay, look, measure', '- parts that can be exchanged, thanks to common messages', '- many people who know it already, and no licence fee']],
      ['You give', X.A, ['- a computer with Linux and its battery', '- weeks of learning', '- a new version every year, support for at most five years', '- no safety certificate in the box']],
    ],
    1.35,
    3.4,
  );
  key(s, 'ROS 2 is strong when the robot **changes** and many people work on it. For one small robot that is built 100,000 times, something smaller is usually better.', 0.6, 5.0, 12.13, 1.2, 19);
  src(s, `Support until May 2031: ${cites('lyrical_notes')}`);

  s = D.slide(
    'Text left',
    'One small program, measured',
    [
      'A program that says “hello” once per second. We wrote it without ROS, and as a node of ROS 2.',
      'As a node in Python it needs **7 times the memory**, 70 MB instead of 10. In C++ it is 28 MB.',
      'From the start to the first message it takes 0.17 s instead of 0.01 s.',
      'On a laptop you will not notice it. On a chip with 520 kB it is impossible.',
    ],
    `WHAT ONE NODE COSTS (2 min)
MEASURED on a laptop with macOS and ROS 2 Lyrical, median of ten starts each. The first start of a series is not counted, because the disk has to deliver the files first. The time of the C++ node is missing: our example waits one second before its first message, so the comparison would be unfair.

Ask: "Ten nodes in Python, how much memory?" About 700 MB, if every node is a program of its own. A part is shared between them, so it is somewhat less. Several nodes in one program need less (C1.G4).

THE OTHER SIDE of the calculation is not in the picture: the hours that you save because the driver, the recording and the display are ready.`,
  );
  await fig(s, A + 'C1_part2_topic8_cost.png', 'Bar charts: memory of a small program is 10 megabytes in Python without ROS, 28 as a C++ node, 70 as a Python node; the first message comes after 0.01 and 0.17 seconds', {
    key: 'Costs that do not matter on a laptop decide **on a chip**.',
    src: 'Own measurement, laptop with macOS, ROS 2 Lyrical, median of 10 starts, December 2026',
  });

  s = D.slide(
    'Text left',
    'The autopilot flies without ROS',
    [
      '**PX4** is a complete autopilot for drones. It runs on a small flight controller and keeps the drone level hundreds of times per second.',
      'To see and to plan, a second computer with ROS 2 comes on board. An agent translates between them, as with micro-ROS.',
      'The roles are clear. ROS 2 says **where to**. PX4 decides **how**.',
      'If the ROS 2 computer fails, PX4 runs on. **Your settings decide** what it does.',
    ],
    `PX4 AND ROS 2 (3 min)
The connection is called uXRCE-DDS, the same family of protocol as micro-ROS. After that the topics of the autopilot appear in ROS 2 under /fmu/out/, and orders go to /fmu/in/.

THE PATTERN is more important than the product: something small that keeps the machine level and inside its limits, and something large that gives orders. Robot dogs and arms are often built like this too: the box of the manufacturer keeps the limits, your program sends orders.

"PX4 runs on" does not mean "nothing can happen". PX4 may hold the place, land, fly home or, with other settings, stop the motors. The next slide and C1.G18 say what decides.

Ask: "Why does the small one have the last word?" It is simple enough to be tested thoroughly, and it does not depend on the radio.

A TRAP: PX4 counts x to the north, y to the east and z DOWN. ROS 2 uses x east, y north and z UP. With a wrong sign the drone wants to fly into the ground. C1.G18 has the conversion.

NOT RUN: we had no drone. Facts from the PX4 guide, version 1.18, December 2026. More about flying in B1.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.55);
    [
      [5.95, 2.75, X.A, 'flight controller', [['PX4', 'keeps it in the air', X.A], ['client', 'short messages', X.INK]]],
      [9.73, 2.75, X.S, 'computer with Linux', [['your nodes', 'see, plan', X.T], ['agent', 'translates', X.INK]]],
    ].forEach(([x, w, col, t, b]) => {
      s.addShape(S.roundRect, { x, y: 1.85, w, h: 2.85, rectRadius: 0.08, fill: { color: X.W }, line: { color: col, width: 2 }, objectName: t });
      D.txt(s, t, { x, y: 1.45, w, h: 0.36, fontSize: 16, bold: true, color: col, align: 'center' });
      b.forEach((q, i) => node(s, q[0], q[1], x + 0.25, 2.02 + i * 1.65, w - 0.5, 0.85, q[2], { fs: 17, fs2: 14 }));
      arr(s, x + w / 2, 2.89, x + w / 2, 3.65, X.G, { both: true });
    });
    arr(s, 8.48, 4.1, 9.96, 4.1, X.G, { both: true });
    D.txt(s, 'cable', { x: 8.72, y: 3.74, w: 0.99, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
  }
  key(s, 'The small one keeps the machine level. **The large one says where to go.**', 5.7, 5.05, 7.03, 1.2, 19);
  src(s, `PX4 Guide (${cites('px4_xrce')}). Not run`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C1.G18', 'MAVLink and PX4');

  s = D.slide(
    'Text left',
    'Silence is a message, too',
    [
      '**MAVLink** is the common language of open drones. Every partner sends a **heartbeat** about once per second: “I am here”. When four or five are missing, it counts as gone.',
      'A computer that steers the drone must do more. PX4 wants its **sign of life**, again and again. A crashed computer cannot send it.',
      'After a short silence PX4 leaves this mode. It holds, lands or flies home: **your settings decide**.',
    ],
    `PROOF OF LIFE (3 min)
Compare with our robot: the same idea as the watchdog, but the reaction is another one. Stopping the motors is right for the mail robot and wrong for a drone.

THREE DIFFERENT SIGNS. (1) HEARTBEAT: a MAVLink message of 21 bytes, usually once per second on a radio connection. Four or five missing ones mean: disconnected. From the MAVLink guide. (2) SIGN OF LIFE for steering from outside ("offboard"). With MAVLink these are the setpoints themselves. With ROS 2 it is the message OffboardControlMode. A heartbeat alone is not enough. (3) THE ORDER itself, for example "fly to this point". With ROS 2 it is a second message.

A TRAP WITH ROS 2: PX4 watches only the sign of life, not the orders. The PX4 guide warns: if the orders stop and the sign goes on, there is no failsafe. PX4 then follows the last order. So the program that calculates the orders must also send the sign, and only after a new order. A separate small program that sends the sign for ever hides the crash.

THE SETTINGS, PX4 version 1.18, as delivered. COM_OF_LOSS_T: 1.0 s without the sign, then PX4 leaves the offboard mode. COM_OBL_RC_ACT: what it does then. As delivered this is the position mode, a mode for a pilot at the sticks. Without a remote control PX4 takes another action, and its release notes and its program do not name the same one (C1.G18). So choose the action yourself and test it.

THE PILOT TAKES OVER. As delivered in version 1.18, a QUICK movement of a stick is enough on a drone with several rotors: about half of the way in half a second (MAN_OVERRIDE_SPD = 1). A stick that is held still does nothing. The value -1 switches this off. The mode switch of the remote control is the second way, if it was set up. Older versions have other parameters and another rule.

THE RULE FOR THE CLASS: know your settings, stop the program in the simulator, then test the takeover without propellers, then in a safe place with an experienced pilot. After every update of PX4 test again.

Ask: "Why must the sign be sent all the time and not only once at the start?" Because the failure itself sends no message. A computer that has crashed cannot say that it has crashed.

Ask: "Which reaction would you choose for a drone in a hall with people?" The first answer: none of them makes this flight safe. No people under or beside the drone, and a net between them and the drone. Then compare: landing ends the flight, holding needs a good position, and flying home needs a position from satellites, which a hall does not have. A kill switch stops the motors, and the drone falls.

The 21 bytes are taken apart in C1.G18.`,
  );
  await fig(s, A + 'C1_part2_topic8_proof.png', 'Drawing over time: a computer sends signs of life and dies; the autopilot follows it until a time limit has passed, then it does what was set before the flight: hold, land or return', {
    key: '**Before you fly:** know your settings. Test the takeover without propellers, then in a safe place with an experienced pilot.',
    src: `${cites('mavlink_heartbeat', 'px4_offboard', 'px4_release')}. Not run`,
  });
  D.deeper(s, 'C1.G18', 'MAVLink and PX4');

  s = D.slide(
    'Title only',
    'Other languages for robots',
    null,
    `ALTERNATIVES (2 min)
A table to look things up, not to learn by heart.

MAVLink: see the slide before.
LCM: Lightweight Communications and Marshalling. It comes from a team that built a car without a driver at MIT and is still used in research.
ZeroMQ and gRPC come from the world of servers. Projects with a large neural network on another computer often use them.
MQTT is the language of connected devices. It has a central program, the broker, that passes everything on. Good for a fleet: "robot 12, battery 34%", once per minute.
THE LIBRARY OF THE MANUFACTURER is often the quickest way to a moving robot, and sometimes the only way to a certain function. Your program then belongs to this one robot.

YOU CAN MIX: one node talks to the foreign part, and the rest of the robot speaks ROS 2. The robots of Unitree are closer than that: they speak DDS inside.

Ask: "A neural network runs on a server in the next room and steers an arm. What do you use?" ZeroMQ or gRPC to the server, and on the robot something that keeps it safe when the answer comes late.`,
  );
  D.table(
    s,
    [
      ['What', 'In one sentence', 'Take it when …'],
      ['**MAVLink**', 'very short messages for drones', 'the radio is slow, the partner is an autopilot'],
      ['**LCM**', 'publish and subscribe, and little else', 'one research team with fast loops'],
      ['**ZeroMQ, gRPC**', 'connections from the world of servers', 'a neural network runs on another computer'],
      ['**MQTT**', 'one post office for many devices', 'a fleet reports its state once per minute'],
      ['**Manufacturer’s library**', 'made for this one robot', 'you need a function that only it has'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.33, 4.8], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  key(s, '**You can mix them.** One node talks to the foreign part, and the rest of your robot speaks ROS 2.', 0.6, 5.35, 12.13, 0.9, 19);
  src(s, `LCM: ${cites('huang2010')}. Unitree speaks DDS: ${cites('unitree_ros2')}`);

  s = D.slide(
    'Title only',
    'Five questions before you decide',
    null,
    `DECISION (3 min)
A tool for the first meeting of a project. Let the class choose a robot and go through the questions.

THE MAIL ROBOT: laser, map, several people, two copies. All answers point to ROS 2.
A ROBOT THAT WATERS PLANTS: one sensor, one pump, one chip, a battery for a month. All answers point the other way.

Usually the answers do not all agree. Then the last question decides more than people expect: what does your team know?

"We may need it later" is not on the list. Start with what you need this year. If the deciding part of your program is separate from ROS (C1.7), you can put ROS 2 around it later.`,
  );
  D.table(
    s,
    [
      ['Question', 'Speaks for ROS 2', 'Speaks against it'],
      ['**Which computer is on board?**', 'Linux with some gigabytes', 'one chip, a small battery'],
      ['**What must it know?**', 'maps, 3D, arms, several sensors', 'one or two numbers'],
      ['**How many people, how many changes?**', 'a team, new parts every month', 'one person, ready in three weeks'],
      ['**How many robots, for how long?**', 'a few, for some years', 'many thousands, for ten years'],
      ['**What do you know already?**', 'somebody knows ROS 2', 'no experience, and the date is near'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.73, 3.7, 3.7], fs: 18, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  key(s, 'If the deciding part of your program does not know ROS 2, **you can add it or remove it later**.', 0.6, 5.6, 12.13, 0.9, 19);

  s = D.slide(
    'Title only',
    'Your turn: with ROS 2 or without?',
    null,
    `SIX CASES (7 min)
Groups of three, one minute for each case. A vote by hand, then the reasons. Show the answers afterwards.

Ask each group for two reasons and one doubt. The doubt is the more interesting part.

Use the five questions of the slide before.`,
  );
  cases(
    s,
    [
      ['Line follower', 'A school competition in three weeks. One chip, two motors, five light sensors.', X.S],
      ['Master’s thesis', 'An arm learns to sort waste. A camera, a gripper, recordings for training.', X.T],
      ['Lawn mower', 'A company wants to build 50,000 pieces per year.', X.A],
      ['Racing drone', 'Light and fast, flown by a pilot with a remote control.', X.S],
      ['Rescue robot', 'Eight students, laser, thermal camera, a bad radio in a ruin.', X.T],
      ['Greenhouse', '200 sensors, and three robots that harvest tomatoes.', X.A],
    ],
    1.35,
    2.25,
    2.4,
    { fs: 17 },
  );
  D.txt(s, '**With ROS 2, without, or a mix?** Two reasons and one doubt for each.', { x: 0.6, y: 6.15, w: 12.1, h: 0.45, fontSize: 19 });

  s = D.slide(
    'Title only',
    'Six cases: what we would do',
    null,
    `OUR ANSWERS (3 min)
These are opinions with reasons. Another answer with better reasons is welcome.

1. The others drive while you still install.
2. Driver, camera, frames and recordings exist already. The trained network is one node.
3. One euro more for a stronger computer in each piece is 50,000 euros per year. For the first prototype ROS 2 is a good choice.
4. A ready autopilot flies. The radio is slow and every millisecond counts.
5. Many sensors, many people, changes every week. And remember the radio: everything urgent runs on board.
6. The sensors send one number per minute: MQTT. The robots have ROS 2 inside. One node connects both.

Closing question: "In which of these cases would you have answered differently two weeks ago?"`,
  );
  D.table(
    s,
    [
      ['Case', 'Our answer', 'The strongest reason'],
      ['**1  Line follower**', 'without', 'one chip, one loop, three weeks'],
      ['**2  Master’s thesis**', 'with', 'drivers, frames and recordings are ready'],
      ['**3  Lawn mower**', 'prototype with, product probably without', '50,000 pieces, one job'],
      ['**4  Racing drone**', 'without', 'a ready autopilot, a slow radio'],
      ['**5  Rescue robot**', 'with, everything urgent on board', 'many sensors, eight people, a bad radio'],
      ['**6  Greenhouse**', 'a mix', 'sensors with MQTT, robots with ROS 2'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.6, 4.53], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );

  // ════════════════ end
  D.section('Exercise and summary', '');

  s = D.slide(
    'Text left',
    'This week in simulation: the bad radio',
    [
      'A robot drives through a corridor. The program that steers it runs on a laptop. Laser scans and speeds go by radio.',
      '**You decide how bad the radio is** and how it treats lost packets.',
      '**Guess first,** because the first run starts by itself, with a perfect radio. How old is a scan when its command reaches the robot: 0, 40 or 400 ms?',
      'Then open **worlds/bad_radio.wbt**. A **control panel** opens in your browser. You do not need ROS 2.',
    ],
    `THE EXERCISE (3 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1. So collect the guesses before that, and do not tell the result: it stands on the slide "What we measured" and in the notes of the next slide.
Unzip C1_2_bad_radio.zip first. Nothing is collected and nothing is graded.

The recording shows experiment 5: 40% loss, everything "reliable", queue of one message. The upper left picture is the path from above. The upper right one shows the age of the scan behind the last command. Green is fresh (below 0.15 s), amber is older, red is above 0.4 s. When the red bars come, look at the path. At the end the robot touches the wall.

THE STEERING IS CORRECT in every experiment. Students will want to repair the function steer(). Tell them that the error is not there.

THE RADIO is a small model: each packet is lost independently, and a reliable message is repeated after 0.1 s. Real systems repeat in cleverer ways. That lost messages turn into waiting is real, as our measurement in C1.5 showed. The exact limits belong to this model.

The files were tested as delivered with Webots R2027a, on macOS.`,
  );
  await fig(s, G + 'C1_part2_slide43_simulation_ex2.gif', 'Recording: a robot drives through a corridor with bends; a board shows its path and the age of the scan behind the last command; at the end it touches the wall', {
    key: 'Question for all experiments: **is an old message still worth something?**',
  });

  // picture: C1_panel_pictures.py
  s = D.slide(
    'Text left wide',
    'The control panel: open, predict, run',
    [
      'Open an experiment, choose what you expect, and press the button. Every finished run becomes a line in a table.',
      'Under **Your own values** you can change everything yourself. The same values stand at the top of the program **remote.py**.',
    ],
    `THE PANEL (2 min)
Show it once live with experiment 1. Put the browser beside the Webots window. "Fast" at the top runs the simulation faster than real time. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

THE CURVE shows the age of the scan behind the last command, at each moment, also while the watchdog has stopped the robot. With a perfect radio it is a saw between 40 and 120 ms: every 0.1 s a new command arrives, and until the next one the data get older.

LUCK is the number that decides which packets are lost. The same number gives the same run again, so all students see the same results. Another number is another day with the same radio.

WHY 40 MS with a perfect radio? The radio itself needs about 16 ms for the way there and back. But the laptop and the robot look for new messages only every 20 ms. So the scan is used at the next look, and the command at the one after it.

EXPERIMENT 7 repeats experiment 5 with four other numbers for LUCK. EXPERIMENT 8 needs no simulator, it is the test at the end.`,
  );
  D.table(
    s,
    [
      ['In remote.py', 'Start value', 'What it is'],
      ['**LOSS**', '0.0', 'Share of lost packets'],
      ['**SCAN, COMMAND, START**', 'best effort', 'How each topic travels'],
      ['**CAMERA**', '0 kB', 'Size of a picture'],
      ['**WATCHDOG**', '0.5 s', 'Silence until the robot stops'],
      ['**SPEED**', '0.8 m/s', 'Speed of the robot'],
      ['**LUCK**', '1', 'Which packets are lost'],
    ],
    { x: 0.6, y: 3.4, w: 6.1, colW: [2.45, 1.2, 2.45], fs: 14, rowH: 0.42 },
  );
  await D.fit(s, A + 'C1_part2_exercise_panel.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 4 is open. It says that scans and commands are now repeated until they arrive, asks whether the robot drives better, offers three answers, and has a button Run.');

  const pre = `PREDICT FIRST (3 min)
Every group writes its prediction before the run. Without it the experiment teaches less.`;
  s = D.slide(
    'Title only',
    'Experiments 1 to 3: what do you expect?',
    null,
    `${pre}

BEST EFFORT AND RELIABLE as in part 1. "Queue" is the number of messages that may wait.

EXPERIMENT 1 is for looking: which picture shows what? The age is 40 ms when a command arrives, and it grows until the next one comes.
EXPERIMENT 2 has a small surprise. The message "start" is sent only once. In the second run it is reliable.
EXPERIMENT 3 keeps this and makes the radio worse. The robot has a watchdog: 0.5 s without a command, and it stops.

The control panel has the same experiments with the same numbers. Whoever prefers the program changes the constants in the third column in remote.py, saves, and reloads the world.`,
  );
  D.table(
    s,
    [
      ['', 'What you do', 'In the program', 'Predict'],
      ['**1**', 'Change nothing.', 'LOSS = 0.0', 'How old are the data?'],
      ['**2**', 'One packet in five is lost. In a second run “start” becomes reliable.', 'LOSS = 0.2, then also\nSTART = ("reliable", 1)', 'What can go wrong if each message is sent once?'],
      ['**3**', '“Start” stays reliable. 40% are lost, then 60%.', 'LOSS = 0.4, then 0.6', 'Does it still arrive? How long does it take?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.7, 4.1, 3.73, 3.6], fs: 18, rowH: [0.5, 0.9, 0.95, 1.15] },
  );
  key(s, 'Scans and speeds are **best effort** here: what is lost stays lost.', 0.6, 5.2, 12.13, 0.9, 20);

  s = D.slide(
    'Title only',
    'Experiments 1 to 3: what we measured',
    null,
    `RESULTS (3 min)
Measured in Webots R2027a, one run for each setting. On a straight piece, the robot touches the wall when it is 38 cm away from the middle.

1. Arrives after 13.8 s, largest distance from the middle 8 cm.
2. First run: the robot never starts. "Start" was sent once, with best effort, and got lost. There is no error message. Second run, with START reliable: it arrives after 13.9 s, 8 cm.
3. 40%: 15.0 s, stopped by the watchdog for 1.1 s, 10 cm. 60%: 24.2 s, stopped for 9.7 s, 21 cm.

TWO DIFFERENT AGES. The third column is the age at the moment when a command ARRIVES, always 40 ms: what arrives is fresh, whatever the radio loses. But the robot goes on with this command until the next one comes, and the scan behind it gets older. The curve in the panel shows this. With 60% loss the robot drives on for up to 0.5 s after the last command, and the scan behind its movement is then about half a second old. After that the watchdog stops it, and the curve goes on rising while it stands.

Ask: "Why does the robot survive 60% loss?" Often one of the next scans gets through after 0.1 or 0.2 s, and the watchdog stops the robot in the longer gaps. It is slow, and it arrives in most runs. It is not safe: with other lost packets, 10 of 200 runs touched the wall.

The number LUCK decides which packets are lost. With LUCK = 1 everybody gets these numbers. With other numbers the robot starts in about 4 of 5 runs in experiment 2.`,
  );
  D.table(
    s,
    [
      ['', 'Result', 'Age on arrival', 'Why'],
      ['**1**', 'arrives after 13.8 s', '40 ms', 'the way through the radio, there and back'],
      ['**2**, all sent once', { t: '**never starts**', color: 'C73E1D' }, 'no command', '“start” got lost and was not repeated'],
      ['**2**, “start” reliable', 'arrives after 13.9 s', '40 ms', '“start” was repeated until it arrived'],
      ['**3**, 40% lost', 'arrives after 15.0 s', '40 ms', 'one of the next scans gets through soon'],
      ['**3**, 60% lost', 'arrives after 24.2 s', '40 ms', 'in the gaps the watchdog stops it, for 10 s'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 2.9, 2.1, 4.53], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'What arrives is **fresh**. In a gap the robot drives on with the last command, until the watchdog stops it.', 0.6, 5.1, 12.13, 0.9, 20);
  src(s, 'Measured in the exercise, Webots R2027a, one run for each line');

  s = D.slide(
    'Title only',
    'Experiments 4 to 6: what do you expect?',
    null,
    `${pre}

EXPERIMENT 4: now each scan and each command is repeated until it arrives. Only a full queue can still drop messages. START stays reliable in experiments 4 and 5. With best effort the robot would not even start here. Most groups predict that the robot drives better. Do not correct them.
EXPERIMENT 5: only the newest message may wait. This throws old ones away.
EXPERIMENT 6: back to a perfect radio and best effort. But a camera uses the same radio. Let them calculate first: the radio carries 250 kB per second. The packets of this radio hold 1.5 kB each, so a picture of 20 kB needs 14 packets, that is 21 kB. 10 pictures per second are 210 kB/s, with the scans 225. For 30 kB it is 300 and 315 kB/s. The way back to the robot has 250 kB/s of its own.

The control panel has the same experiments.`,
  );
  D.table(
    s,
    [
      ['', 'What you do', 'In the program', 'Predict'],
      ['**4**', '40% are lost. Scans and speeds are repeated until they arrive, up to 100 may wait.', 'LOSS = 0.4\nSCAN = COMMAND =\n("reliable", 100)', 'Everything is repeated until it arrives. Does it drive better?'],
      ['**5**', 'The same, but only one message may wait.', 'LOSS = 0.4\nSCAN = COMMAND =\n("reliable", 1)', 'Does the short queue help?'],
      ['**6**', 'No loss, best effort. A camera sends 10 pictures per second, first 20 kB, then 30 kB.', 'LOSS = 0.0\nCAMERA = 20, then 30', 'The radio carries 250 kB/s. When is it full?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.7, 4.7, 3.73, 3.0], fs: 17, rowH: [0.5, 1.2, 1.2, 1.25] },
  );
  key(s, 'In 4 and 5, **START** is ("reliable", 1). All other values are as at the start. Write down your answers, then run.', 0.6, 5.7, 12.13, 0.8, 18);

  s = D.slide(
    'Title only',
    'Experiments 4 to 6: what we measured',
    null,
    `RESULTS (4 min)
Measured in Webots R2027a, one run for each setting.

The ages are again those on arrival. Until the next command comes, the data get older still.

4. Crash after 8.7 s. Typical age 280 ms, oldest 1,100 ms. Nearly every scan arrives in the end, but everything waits behind the one that is repeated. The robot steers with an old picture of the corridor.
5. Crash after 10.8 s, oldest 660 ms. The short queue helps, but repeating itself takes time.
6. 20 kB: arrives after 13.8 s, 120 ms. 30 kB: 300 kB/s for the pictures and 15 kB/s for the scans are more than 250. The queue grows without end. Crash after 4.6 s, oldest 1,040 ms, although not one packet was lost.

WITH ANOTHER NUMBER FOR LUCK other packets are lost, and the run ends in another place. Experiment 7 in the panel repeats experiment 5 with LUCK = 2, 3, 4 and 5: one run arrives, three crash. How often it goes well, the next slide shows: with the short queue in 64 of 200 runs, with the long one in none.

Ask: "So is reliable bad?" No. For "start" it was the right choice, because it is sent once. (On a real robot, a start signal that comes seconds late is dangerous too, so it needs a time stamp.)

Ask: "What would you change in the robot itself?" Put the steering on the robot and send only goals by radio.`,
  );
  D.table(
    s,
    [
      ['', 'Result', 'Oldest on arrival', 'Why'],
      ['**4**, queue 100', { t: '**crash** after 8.7 s', color: 'C73E1D' }, '1,100 ms', 'new scans wait behind the lost one'],
      ['**5**, queue 1', { t: '**crash** after 10.8 s', color: 'C73E1D' }, '660 ms', 'repeating takes time, too'],
      ['**6**, 20 kB', 'arrives after 13.8 s', '120 ms', '225 kB/s fit into the radio'],
      ['**6**, 30 kB', { t: '**crash** after 4.6 s', color: 'C73E1D' }, '1,040 ms', '315 kB/s do not fit, the queue grows'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.3, 3.0, 2.3, 4.53], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'With 40% loss and best effort the robot arrived. **With everything repeated it crashed.** Old data are more dangerous here than missing data.', 0.6, 5.1, 12.13, 1.1, 20);
  src(s, 'Measured in the exercise, Webots R2027a, one run for each line');

  s = D.slide(
    'Text left',
    'One run is one run. So we did 200',
    [
      'One run can be luck. So we rebuilt the exercise as a small program and let each setting drive **200 times**.',
      '**Best effort**: up to 40% loss all arrive. At 60% still 190 of 200.',
      '**Reliable, queue 100**: at 20% loss 197 arrive, at 30% only 60, at 40% none.',
      '**Reliable, queue 1** lies between them: at 30% 185 arrive, at 40% 64.',
      'We compared it with Webots, 55 runs: 52 ended in the same way.',
    ],
    `MANY RUNS (3 min)
Our own program C1_part2_bad_radio_many_runs.py: the same radio, the same corridor, the same steering, without pictures. The random numbers of the losses and of the laser noise are different in every run. The names of the lines belong to scans and speeds; the message "start" is always reliable here, so that every run begins.

READ THE PICTURE from left to right: at 20% loss all three settings still look good. One step further the long queue falls, and one more step the short one.

COMPARED WITH WEBOTS (C1_part2_bad_radio_against_webots.py): five settings, 11 numbers for LUCK in each. In 52 of the 55 pairs the single run ended in the same way. In the others the robot passes the wall very closely, and the noise of the laser decides.

Ask: "You tested once at 30% loss with reliable and a short queue, and it arrived. What do you report?" With 185 of 200, only one test in 13 would have shown the crash. Experiment 7 in the panel makes the same point at 40%. A single success says little. This is the same idea as in C1.4: a worst value needs the number of tries.

THE LIMIT: a model. In a real building losses come in groups, and reliable programs repeat in cleverer ways. The order of the three lines is the message, not the exact percentages.`,
  );
  await fig(s, A + 'C1_part2_simulation_many_runs.png', 'Line chart: number of runs out of 200 that arrive, against the share of lost packets; best effort stays high up to 70 percent, reliable with a long queue falls to 60 at 30 percent, reliable with queue 1 falls to 64 at 40 percent', {
    key: 'A single success says little. **Repeat, count, then report.**',
    src: 'Own simulation, 200 runs for each point, same model as in the exercise. “Start” is always reliable',
  });

  s = D.slide(
    'Text left',
    'Second part: a test finds an error',
    [
      'The folder **tests** needs no simulator. It contains the safety stop of C1.7 and four tests.',
      '**First** run them: 2 passed, 2 failed.',
      '**Then** repair safety.py until all four are green.',
      '**At the end** write two tests of your own. Which other strange lists can a laser send?',
      'An idea to begin with: only “infinity” in the whole list. Is the way clear, or is the laser blind?',
    ],
    `THE SECOND PART (2 min)
This can be done on any computer with Python, also on a phone with a Python app.

If pytest is installed: "pytest". Otherwise "python3 test_safety.py", which prints the same.

IDEAS FOR OWN TESTS: only nan (then nothing was seen: stop); minus infinity, which means "too near to measure" (stop); only infinity; 0.0 for "no measurement"; negative numbers; one good value among 359 bad ones; a list that is one second old (then the function needs the time as well).

THERE IS NOT ALWAYS ONE RIGHT ANSWER. For a list with only infinity: in a large hall it means that the way is clear. In front of a glass wall it means danger. The students should decide, write it as a test, and give the reason in the name of the test.

Ask them to exchange tests with a neighbour. Does your repair pass the tests of the others?`,
  );
  shell(
    s,
    `$ cd tests
$ python3 test_safety.py
passed  test_free_way
passed  test_box_ahead
! FAILED  test_one_beam_without_echo
! FAILED  test_no_data_at_all
2 passed, 2 failed`,
    5.7,
    1.35,
    7.03,
    2.85,
    16,
  );
  key(s, ['“No data” means stop.', '**See a test fail before you trust it.**'], 5.7, 4.4, 7.03, 1.3, 20);

  s = D.slide(
    'Title only',
    'Six sentences to take home',
    null,
    `SUMMARY (3 min)
Show only the numbers and let six students complete the sentences.

BACK TO THE FIRST PICTURE: at which layers can a command get lost, at which can it come late? Now the class has the answers.

BACK TO THE STORY: why did the mail robot fail in the building? The laptop in the office steered over the radio. What do we change? The navigator moves onto the robot, scans are best effort, the pictures stay on board, the clocks are set by the network, the wheels stop by themselves, and a recording of the corridor becomes a test.

NEXT: C2, simulators. Where do simulated wheels and worlds come from, what can they teach, and when are they wrong?`,
  );
  takeaway(
    s,
    [
      ['C1.4', 'Every round must start on time. Every wheel has one owner, and it stops when the commands stop.', X.A],
      ['C1.5', 'Large messages die on a bad radio, small ones arrive. An old message can be worse than a missing one.', X.S],
      ['C1.5', 'Goals travel by radio. Speeds stay on the robot.', X.S],
      ['C1.6', 'What must be in time belongs on the chip. Pull the plug before the first drive.', X.T],
      ['C1.7', 'Keep the decision apart from ROS 2 and test it. Every accident becomes a test.', X.OK],
      ['C1.8', 'ROS 2 is for robots that change. One small robot with one job is better without it.', X.G],
    ],
    0.76,
    0.88,
  );

  H.quiz(
    [
      {
        name: 'motors and radio',
        ask: [
          'The watchdog acts 0.5 s after the last command. How far does a robot with 0.6 m/s drive before it begins to brake?',
          'A message has 100 pieces. Each piece is lost with a chance of 1%, independently of the others. About how many of 100 messages arrive whole?',
          'At home laptop and robot see each other, in the university they do not. What do you suspect first?',
          'Laser scans, best effort or reliable? And the message “start”?',
        ],
        notes: `CHECK YOURSELF (4 min)
Alone, with pencil and calculator. Then compare with a neighbour. The answers follow after the second set.
Hint for question 2: 0.99 multiplied 100 times with itself.`,
      },
      {
        name: 'chips, tests, decisions',
        ask: [
          'Why does the watchdog for the wheels belong on the chip and not into the navigator?',
          'What does min([nan, 0.4]) < 0.6 give in Python? What does the robot do?',
          'A maker says: “Our loop is 0.1 ms late on average.” Which two questions do you ask?',
          'A container makes laptop and robot equal. Name two differences that remain.',
        ],
        notes: `CHECK YOURSELF (4 min)
The second set. The answers are on the next slide, the way to them is in its notes.`,
      },
    ],
    [
      '30 cm, and the braking distance in addition.',
      'About 37 of 100.',
      'The network or a firewall blocks the call to all. Try it with the hotspot of a phone.',
      'Scans: best effort, the next one comes soon. “Start”: reliable, it is sent once.',
      'It must also work when the cable, the radio or the large computer has failed.',
      'False, because min gives nan. The robot does not stop.',
      'What was the worst value? In how many rounds, and with what else running?',
      'For example radio, delay, clocks, cameras and the numbers of the wheels.',
    ],
    `ANSWERS (4 min)
1. 0.6 m/s × 0.5 s = 0.30 m. A few millimetres more, because the loop looks at the clock only once per round.
2. 0.99 to the power of 100 = 0.366. This needs independent losses. If the same 1% comes in long groups, more messages arrive whole (C1.G13).
3. The search uses a call to all who listen (multicast). Try "ros2 multicast receive" and "ros2 multicast send" in both directions, a normal ping, and another network. Check the firewalls and the domain ID too.
4. Ask for each topic: is an old message still worth something? With best effort several scans in a row can be missing, so the watchdog stays.
5. The navigator runs on the large computer. When this one hangs, its watchdog hangs with it.
6. nan is not smaller than 0.4, 0.4 is not smaller than nan. min keeps the first value, nan. nan < 0.6 is False.
7. An average says nothing about the round that comes too late.
8. A container carries programs. It does not carry devices, networks or time.`,
  );

  D.terms(
    [
      ['ros2_control', 'A part of ROS 2 that runs the loop of the motors. Above are controllers, below are the drivers of the motors.', 'C1.4'],
      ['Command and state interface', 'Named values between controller and driver: what a joint accepts, and what it reports.', 'C1.4'],
      ['Watchdog', 'A part that acts when nothing arrives, for example by stopping the wheels.', 'C1.4'],
      ['Buffer', 'A small place in the memory where data wait until another part takes them.', 'C1.4'],
      ['Thread', 'A line of work inside a program. One program can have several at the same time.', 'C1.4'],
      ['twist_mux', 'A small node between several senders of a speed. The active one with the highest priority drives.', 'C1.4'],
      ['Real time', 'Each answer has a deadline, the latest moment that was agreed. In hard real time it is always kept. It does not mean fast.', 'C1.4'],
      ['Median', 'The value in the middle: half of the measurements are smaller, half are larger.', 'C1.4'],
      ['Middleware', 'The program below ROS 2 that finds the others and carries the messages.', 'C1.5'],
      ['DDS', 'An industrial standard for publishing and subscribing. Fast DDS and Cyclone DDS are two programs for it.', 'C1.5'],
      ['Zenoh', 'A newer middleware. In ROS 2 a router introduces the programs to each other.', 'C1.5'],
      ['Discovery', 'The search of the programs for each other after the start.', 'C1.5'],
      ['Multicast', 'One packet to all computers that listen for it. On Wi-Fi it is slow and is not confirmed.', 'C1.5'],
      ['Domain ID', 'A number that separates groups in one network. It is no protection.', 'C1.5'],
      ['Packet, piece', 'A network carries at most about 1,500 bytes at once. Larger messages are cut into pieces.', 'C1.5'],
      ['Microcontroller', 'A complete small computer in one chip, with pins that switch and measure.', 'C1.6'],
      ['Hardware watchdog', 'A counter in the chip. It restarts the chip when its program hangs.', 'C1.6'],
      ['micro-ROS, agent', 'ROS 2 for microcontrollers. The agent on the Linux computer translates.', 'C1.6'],
      ['Checksum', 'Extra bytes that are calculated from a message. They show whether it was damaged.', 'C1.6'],
      ['Container, image', 'A box with a program and all that it needs. The image is the finished box, built from a recipe.', 'C1.7'],
      ['Continuous integration', 'A server builds the program and runs all tests after every change.', 'C1.7'],
      ['PX4', 'A complete autopilot for drones. It runs on a small flight controller.', 'C1.8'],
      ['MAVLink', 'The common language of open drones: very short messages with a checksum.', 'C1.8'],
      ['Heartbeat', 'A short message “I am here”, sent again and again. When it is missing, the partner acts.', 'C1.8'],
    ],
    `WORDS (1 min)
For reading at home. The number behind each word is the topic where it is explained. The Turkish words are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Motors (C1.4)', ids: ['ros2control_cm_lyrical', 'ros2_diff_drive', 'ros2controllers_list', 'ros2control_hw', 'chitta2017', 'twist_mux', 'jones1997', 'linux_sched', 'linux612'] },
      { head: 'Networks (C1.5)', ids: ['ros2_docs_middleware', 'ros2_docs_domain', 'ros2_docs_range', 'ros2_docs_discserver', 'ros2_docs_tuning', 'ros2_docs_security', 'rmw_zenoh', 'cyclone_config', 'fastdds_discovery', 'zhang2024zenoh', 'rfc9119', 'rfc8085', 'kent1987', 'linux_ipfrag', 'demarinis2019', 'unitree_ros2', 'rfc5905'] },
      { head: 'Small chips (C1.6)', ids: ['microros_setup', 'espressif2026', 'belsare2023', 'koopman2004'] },
      { head: 'Tests (C1.7)', ids: ['rep117', 'docker_ros', 'docker_overview', 'ros2_docs_testing', 'actions_checkout'] },
      { head: 'Without ROS (C1.8)', ids: ['mavlink_heartbeat', 'mavlink_serial', 'px4_offboard', 'px4_release', 'px4_commander', 'px4_xrce', 'px4_ros2', 'huang2010', 'lyrical_notes'] },
      { head: 'Pictures and models', ids: [['menagerie', 'Skydio X2 in the opening of C1.8']], lines: ['All other drawings, animations and measurements were made for this course.'] },
    ],
    `SOURCES (1 min)
Documentation was read in December 2026. Papers were compared with the pages of their publishers.

OWN WORK: every measurement and simulation of this deck has its program in the folder source/C1. The numbers are printed by C1_part2_numbers.py, the measured values are in C1_part2_measurements.json.

NOT RUN: micro-ROS on a board, the Dockerfile, the file for GitHub, PX4. The slides say so.

The equations are pictures. Their LaTeX source is in the alternative text (right click, View Alt Text).`,
  );
};
