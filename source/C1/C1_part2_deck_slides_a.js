// C1 part 2: opening, topic C1.4
module.exports = async (H, U) => {
  const { D, X, A, G, S, md, src, opener, fig, cap, cites } = H;
  const { shell, pieces, key, cases, two, node, pill, arr } = U;
  let s;
  D.section('Opening', '');

  D.slide(
    'Opening',
    'Why does it fail\nin the building?',
    ['Introduction to Robotics, lecture C1, part 2', 'Motors, radio, small chips, tests', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
In part 1 the programs of a robot learned to talk. All of them ran on one computer. Today the robot leaves the desk.

The picture shows the way of one speed command from the top to the bottom. Your program says "0.2 metres per second". The ROS 2 library packs it into a message. The middleware finds the receiver. The network carries it. At the bottom a motor turns.

Ask: "At which of these layers can the command get lost? At which can it come late?" Collect guesses. At the end of the lecture you ask again.

HOW C1 IS DIVIDED
Part 1: nodes, topics, frames, recordings (C1.1 to C1.3).
Part 2, this deck: motors (C1.4), several computers and the radio (C1.5), small chips (C1.6), tests (C1.7), and robots without ROS (C1.8).
Each of the five topics can be taught alone. Hide the others.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (C1.G9 to C1.G18) are for people who build, tune and test ROS 2 systems. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

WHAT WAS RUN: terminal output and measurements come from a real ROS 2 Lyrical on a laptop (macOS). A laptop is no real-time system, and the slides say so where it matters. Not run: a microcontroller board, a container, the file for GitHub, a real drone.`,
  );

  s = D.slide(
    'Text left',
    'On the desk it works. In the building it stops',
    [
      'The mail robot of part 1 has passed every test on the desk. Laptop and robot are connected by a cable.',
      'Then it drives into the corridor. The laptop stays in the office, and a server in the next room looks for people in the pictures.',
      'After 20 metres the robot hesitates, touches a door frame and stands still. On the desk it works again.',
      'No program was changed. **What is different in the building?**',
    ],
    `THE STORY OF TODAY (3 min)
The story is invented, but every team that builds a robot has lived it.

Let the class collect differences for one minute before you go on. Write them on the board. Usual answers: the Wi-Fi is weak, the battery is lower, people walk around, the floor is different.

Today we follow the answers that belong to software and networks: radio, delay, lost messages, several computers, several clocks. The floor and the battery belong to B1 and A3.

Keep the list on the board. At the end of C1.5 tick off what we have explained.`,
  );
  await fig(s, A + 'C1_part2_opening_desk_building.png', 'Drawing: on the desk a laptop and a small robot are joined by a cable; in the building laptop, server and robot are in three rooms, and the radio connection to the robot is late or lost', {
    key: 'One computer became three, and a cable became **radio**.',
    src: 'The story is invented. Its causes are measured in this lecture',
  });

  s = D.slide(
    'Title only',
    'Five things change on the way to the corridor',
    null,
    `FIVE DIFFERENCES (3 min)
Compare the table with the list on the board.

1. RADIO: a cable belongs to two devices. Radio is shared by everybody in the building, and walls make it weaker.
2. DELAY: inside one computer a network packet needs well under a millisecond, and a ROS 2 message between two Python programs usually less than 5 ms (C1.5). We measure the radio on the next slide.
3. LOST MESSAGES: in part 1 we met best effort and reliable. On the desk you see no difference between them.
4. MANY COMPUTERS: they must find each other first.
5. CLOCKS: many messages carry a time stamp, for example those of the laser and the camera (C1.2). Two computers have two clocks, and they do not agree by themselves.

The last column says where we answer. Delay also returns in the exercise: there you decide how bad the radio is.`,
  );
  D.table(
    s,
    [
      ['What', 'On the desk', 'In the building', 'Answer'],
      ['**Connection**', 'a cable for two', 'radio for everybody', 'C1.5'],
      ['**Delay**', 'usually below 5 ms', 'from a few ms to some 100 ms', 'C1.4, C1.5'],
      ['**Lost messages**', 'hardly any', 'some, often several in a row', 'C1.5'],
      ['**Computers**', 'one', 'laptop, robot, server, small chips', 'C1.5, C1.6'],
      ['**Clocks**', 'one', 'one in each computer', 'C1.5'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 3.2, 4.4, 1.93], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  D.txt(s, 'Each of the five was already in the program on the desk. **There it had no effect.** So the test on the desk did not show it.', { x: 0.6, y: 5.5, w: 12.1, h: 0.9, fontSize: 19 });

  s = D.slide(
    'Text left',
    'The same small packet, by radio',
    [
      'We sent a small packet to the Wi-Fi router in the next room and waited for the answer. 1,500 times, ten times per second.',
      'Usually the answer came after **16 ms**. One in a hundred needed more than **207 ms**. The slowest needed 406 ms, and one never came back.',
      'Inside the laptop the same packet needs 0.06 ms.',
      'A mean value would hide this. **For a robot, the slow ones count.**',
    ],
    `MEASURED WI-FI (4 min)
Each dot is one packet: there and back, between a laptop and its home router. The tool is ping. It is on every computer.

THE NUMBERS: 1,500 packets of 64 bytes, 10 per second, 1,499 came back. Median 16 ms, that means half of them were faster and half slower. 99% were below 207 ms. The worst needed 406 ms. 55 of them needed more than 100 ms. To the own computer: median 0.06 ms, worst 2.2 ms.

READ THE PICTURE: the slow ones do not come alone. They come in groups. Ask why. The laptop saves power, neighbours use the same channel, somebody streams a film, the radio repeats a packet several times.

This is one laptop, one flat, one evening. In another building the picture looks different. Let students repeat it: "ping -i 0.1 -c 1500" and the address of the router. Between 0.1 and 0.2 s some systems ask for administrator rights.

CONNECT WITH A1: at 1 m/s, 207 ms are 21 cm of driving without new information.`,
  );
  await fig(s, A + 'C1_part2_opening_wifi.png', 'Chart: time there and back for 1,500 small packets over Wi-Fi; most lie below 50 milliseconds, groups of packets need 100 to 400 milliseconds', {
    key: 'At 1 m/s the robot drives **21 cm in 207 ms.**',
    src: 'Own measurement with ping, laptop to Wi-Fi router, 150 s, December 2026',
  });

  s = D.slide(
    'Title only',
    'Five questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about ${U.MIN.total} minutes. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: opening, C1.4 and C1.5. Then C1.6, C1.7, C1.8 and the exercise.

SHORT VERSION (about 90 minutes): slides 1, 2, 4, 5, 7; C1.4: 8 to 10, 18; C1.5: 21, 23, 27, 30, 31, 34; C1.6: 39, 42; C1.7: 46, 50 to 52; C1.8: 58; the exercise 64, 66, 67 and 69; the summary 72. "Check yourself" is homework then.

WHAT THEY NEED: the words of part 1 (node, topic, message, best effort, reliable). No course in networks.

THE THREAD: at every place where something can be late, lost or silent, somebody must decide what the robot does then. The good systems decide it close to the motor.`,
  );
  H.roadmap(
    s,
    [
      ['C1.4', 'How does a command reach a motor in time?', 'One loop, one owner for each wheel, and a stop when the commands stop', `${U.MIN.T4} min`, X.A],
      ['C1.5', 'How do several computers talk by radio?', 'Finding each other, large messages, lost messages, two clocks', `${U.MIN.T5} min`, X.S],
      ['C1.6', 'What does the small chip at the motor do?', 'It works when the big computer or the cable fails', `${U.MIN.T6} min`, X.T],
      ['C1.7', 'How do you find the error before the robot does?', 'The same box everywhere, small tests, a server that repeats them', `${U.MIN.T7} min`, X.OK],
      ['C1.8', 'When is it better without ROS?', 'Drones, small devices, products', `${U.MIN.T8} min`, X.G],
    ],
    12.13,
    0.85,
    0.96,
    1.35,
  );
  D.txt(s, '**This week in simulation:** a robot in a corridor, steered by a laptop over a bad radio.', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 18 });

  D.courseMap(
    'C1',
    `COURSE MAP (1 min)
Part 1 of C1 was about programs on one computer. Part 2 connects them with the hardware below and with other computers.

Clocks were introduced in A3 (topic A3.6). Real-time computers come in D4, the emergency stop in E3, security in E6.`,
  );

  s = D.slide(
    'Title only',
    'A command on its way down',
    null,
    `THE LAYERS (4 min)
Go down the stairs once. On each step ask: "Who has written this? And what happens when it stops?"

1. YOUR PROGRAM, for example the navigator. Python or C++.
2. THE ROS 2 LIBRARY: rclpy for Python, rclcpp for C++. It gives you nodes, topics, timers.
3. THE MIDDLEWARE: software "in the middle". It finds the other programs and carries the bytes. Topic C1.5.
4. ros2_control: turns "0.2 m/s" into a speed for each wheel, in a fixed rhythm. Topic C1.4. Its ready controller listens to a topic of its own, /base/cmd_vel in our test. The names are joined when the programs are started. The type must be the same on both sides, too: this controller wants a speed with a time stamp (TwistStamped).
5. THE MICROCONTROLLER: a small computer in one chip. It measures the wheel and drives the motor. Topic C1.6.

The rates are typical values, not limits. We come back to them at the end of C1.4.

Further down the rhythm is faster, the computer is smaller, and a delay is more dangerous.

THE ORDER OF THE TOPICS: we begin with the motor (C1.4), because it shows what "in time" means. Then comes the radio, which is not in time.`,
  );
  [
    ['Your program', 'decides: “drive with 0.2 m/s”', 'navigator, 10 times per second', X.T, ''],
    ['The ROS 2 library', 'packs it into a message on /cmd_vel', 'the same for everybody', X.S, ''],
    ['The middleware', 'finds the receiver and carries the bytes', 'inside one computer, by cable or by radio', X.P, 'C1.5'],
    ['ros2_control', 'calculates a speed for each wheel', '100 times per second', X.OK, 'C1.4'],
    ['The microcontroller', 'measures the wheel, drives the motor', '1,000 times per second', X.A, 'C1.6'],
  ].forEach((r, i) => {
    const y = 1.35 + i * 0.98,
      x = 0.6 + i * 0.55;
    H.box(s, r[0], '', x, y, 3.0, 0.8, r[3], { fs: 18 });
    D.txt(s, r[1], { x: x + 3.2, y: y + 0.06, w: 6.2, h: 0.36, fontSize: 18, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 3.2, y: y + 0.42, w: 6.2, h: 0.34, fontSize: 15, color: X.G, valign: 'middle' });
    if (r[4]) D.txt(s, r[4], { x: 11.7, y, w: 1.0, h: 0.8, fontSize: 18, bold: true, color: X.G, align: 'right', valign: 'middle' });
  });
  D.txt(s, 'Each step down has a faster rhythm and a smaller computer. **A delay is more dangerous there.**', { x: 0.6, y: 6.2, w: 12.1, h: 0.42, fontSize: 18 });

  // ════════════════ C1.4
  D.section('C1.4 ros2_control', 'C1.4');

  s = opener(
    'C1.4',
    'The last step to the motor',
    ['Read, think, write, and again. The same small loop runs in a toy car and in a robot arm of a factory. It must never wait.'],
    `About ${U.MIN.T4} minutes`,
    `Transition slide (1 min).
The wheel turns, and around it runs the loop: read the sensors, calculate, write to the motors. This is sense, think, act of lecture A1 in its smallest and fastest form.

Ask: "You have written a controller for the wheels in the simulator. What must change when the real robot arrives?" Most students say: everything. The answer of this topic is one line in a file, and new numbers.`,
  );
  await D.fit(s, G + 'C1_part2_slide04_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a turning wheel, around it the three steps read, update and write light up one after the other');

  s = D.slide(
    'Text left',
    'The controller does not know the motor',
    [
      'A first program often mixes everything: read the serial port, calculate, send bytes to motor type X. With a new motor, much of it is useless.',
      '**ros2_control** cuts it in two. Above is the **controller**. It works with names such as “left wheel, velocity”.',
      'Below is the **driver** of the motor. It knows which bytes this motor needs.',
      'Between them is a plug with a fixed form, the **interface**. Simulated wheels fit into it, and real ones too.',
    ],
    `ONE PLUG (4 min)
The comparison is a printer driver: a word processor says "print this page". It does not know the printer.

The three plugs in the animation exist:
- simulated wheels: Gazebo and Webots have ready ones,
- real wheels: written by the manufacturer or by you (C1.G10 shows one that we built and ran),
- mock wheels: "mock" means that something stands in for the real part in a test. They repeat the command as if it had been measured. This part comes with ros2_control (mock_components/GenericSystem). We use it for all measurements of this topic, because it needs no robot.

The speed of 4 rad/s in the picture is 0.2 m/s with a wheel of 5 cm radius.

THE LIMIT: the program stays the same, its numbers do not. A gain that works in the simulator can be too strong for the real motor. The gap between simulation and reality is a subject of C2.

Ask: "Who should write the lower part?" The one who knows the motor. Before you buy an arm, look whether the manufacturer offers a driver for ros2_control.

In the documentation the driver is called "hardware component".`,
  );
  await fig(s, G + 'C1_part2_slide05_topic4_swap.gif', 'Animation: the same controller is connected to real wheels, simulated wheels and mock wheels, one after the other', {
    key: 'Like printing: the text program says “print this page” to **every** printer.',
    src: `Idea of ros_control: ${cites('chitta2017')}`,
  });

  s = D.slide(
    'Text left',
    'Read, update, write',
    [
      'The heart is one loop. **Read** the sensors, let the controllers **update** their result, **write** the commands.',
      'It has a timetable. At **100 times per second** a round starts every 10 ms.',
      'In the animation one calculation takes too long. The round ends after 12 ms, so the next appointment is already over.',
      'ros2_control writes a warning, leaves this appointment out, and starts again at the next one.',
    ],
    `THE CONTROL LOOP (4 min)
The times in the animation are chosen by us: 1.6 ms for reading, 3 ms for the update, 1.2 ms for writing. In the fifth round the update takes 9.2 ms, so the round lasts 12 ms.

WHAT HAPPENS THEN: the round of 40 ms ends at 52 ms. The appointment at 50 ms has passed. The program prints "Overrun detected!" and waits for 60 ms. So the next round starts 20 ms after the last start instead of 10. The commands themselves are written at about 36, 52 and 66 ms. We read this in the source code of ros2_control (December 2026). It is the standard setting and can be changed.

The program that runs the loop is called controller manager. Its standard rhythm is 100 per second.

Ask: "Is a computer with twice the speed a solution?" On average yes. But one page that must be loaded from the disk, or another program, can still hold the loop for 20 ms.

The missing round comes back at the end of this topic, with measured times.`,
  );
  await fig(s, G + 'C1_part2_topic4_round.gif', 'Animation: a time line with a round every 10 milliseconds; one round takes 12 milliseconds, the appointment at 50 milliseconds is left out and the next round starts at 60', {
    cap: 'Example with chosen times. Behaviour as in the standard settings of ros2_control.',
    key: 'What counts is that **every** round starts on time. A fast average does not help.',
    src: `Behaviour after a round that is too long: ${cites('ros2control_cm_lyrical')} and its source code`,
  });

  s = D.slide(
    'Title only',
    'What may stand inside the loop?',
    null,
    `INSIDE AND OUTSIDE (3 min)
Go through the right column and ask each time: "How long can this take in the worst case?"

- Waiting for a message: for ever, if it never comes.
- A file: the disk may be busy, some ten milliseconds.
- New memory: the operating system must find some. Usually microseconds, sometimes much longer.
- Printing: the text goes to a screen or a file, and this can wait.

How does the result get out of the loop, for example to /odom? The loop puts it into a BUFFER, a small place in the memory where data wait, and goes on. A second THREAD takes it from there and publishes it. A thread is a line of work inside a program; one program can have several at the same time. If the buffer is in use, the loop does not wait; the value is left out.

This is why the loop and the controllers are written in C++. Python cleans up its memory at times that you do not choose.

Those who know operating systems: the controller manager asks Linux for a higher priority. C1.G9 shows it with measurements, and D4 has a topic about real time.`,
  );
  two(
    s,
    [
      ['Allowed', X.OK, ['- add, multiply, compare', '- use memory that was reserved at the start', '- put a value into a **buffer** and go on', '- leave a value out when the buffer is in use']],
      ['Not allowed', X.A, ['- wait for a message or a file', '- ask the system for new memory', '- print to the screen', '- talk over a network']],
    ],
    1.35,
    3.35,
  );
  key(s, 'The test for every line: **how long can it take in the worst case?** If the answer is “I do not know”, it belongs outside.', 0.6, 4.95, 12.13, 1.1, 20);
  D.deeper(s, 'C1.G9', 'The loop, seen from Linux');

  s = D.slide(
    'Text right',
    'One line decides: mock or real wheels',
    [
      'The description of the robot (**URDF**, part 1) gets a new section. For each joint it lists two things.',
      'A **command interface** is something the joint accepts. A wheel accepts a velocity.',
      'A **state interface** is something it reports: position and velocity.',
      'The line **plugin** names the driver. Exchange this line, and the same controllers move the real robot.',
    ],
    `THE DESCRIPTION OF THE WHEELS (4 min)
This is a part of the file ctl.urdf that we used with ROS 2 Lyrical. The second wheel looks the same as the first. The line "param" belongs to the mock wheels: they calculate their position from the speed.

A PLUGIN is a part that is loaded by its name when the program starts. The name here is that of the mock wheels.

THREE KINDS of command interfaces are usual: position (servo motors, many arms), velocity (wheels), effort (that is force or torque, for arms that should give way).
Ask: "Which one do you need for polishing a surface?" Effort, because the force must be controlled. See B2.

COMMON MISTAKES
- A joint is spelled differently here and in the next file. The controller refuses to start, and says so.
- The interface does not fit: the controller wants to write a velocity, the driver offers only a position.

BEFORE YOU CHANGE THE LINE on a robot: wheels in the air. A wrong sign in the driver makes the robot drive backwards.

C1.G10 shows a driver of our own, with all functions.`,
  );
  D.code(
    s,
    `<ros2_control name="wheels" type="system">
  <hardware>
    <plugin>mock_components/GenericSystem</plugin>
    <param name="calculate_dynamics">true</param>
  </hardware>
  <joint name="left_wheel_joint">
    <command_interface name="velocity"/>
    <state_interface name="position"/>
    <state_interface name="velocity"/>
  </joint>
  <!-- the same for right_wheel_joint -->
</ros2_control>`,
    0.6,
    1.35,
    7.1,
    3.75,
    14.5,
  );
  key(s, 'For a real robot the line names **the driver of its motor board**, from the manufacturer or your own.', 0.6, 5.25, 7.1, 1.2, 17);
  D.deeper(s, 'C1.G10', 'A driver of your own');

  s = D.slide(
    'Text right',
    'The second file: who moves the wheels, and how?',
    [
      'This file lists the controllers. Ours is called **base**. Its type is the ready controller for two driven wheels.',
      'It must know the names of the wheels, their distance and their radius.',
      'The last line is a **watchdog**: a part that acts when nothing arrives. After 0.5 s without a command the wheels stop.',
      'We wrote no line of C++ for this robot.',
    ],
    `THE CONTROLLERS (3 min)
This is the part of controllers.yaml that matters here. We used the file together with the description on the slide before. The full file prepares two more controllers.

update_rate: rounds per second.
type: which ready controller. The next but one slide has a list.
wheel_separation and wheel_radius in metres. If the radius is wrong by 5%, everything runs, and after 10 metres the robot is half a metre off.
cmd_vel_timeout: the watchdog. 0.5 s is also the standard value. In part 1 our own base driver used 0.3 s. Which one is right? Ask: "How far does the robot drive in this time?" At 1 m/s half a metre. A slow robot can wait longer than a fast one.

Remember the exercise of part 1: without a watchdog the robot drove into the box after the laser program had died.

NAMES: the controller is called base, so it listens to /base/cmd_vel (type TwistStamped, a speed with a time stamp) and publishes /base/odom. If other programs use /cmd_vel and /odom, the topics get these names at the start ("remap", as with the recording in C1.3).
A TRAP: remap changes the name and not the type. A program that sends Twist, without a time stamp, does not reach this controller. "ros2 topic info /base/cmd_vel --verbose" shows the types on both sides. Repair: send TwistStamped, with the time of now in the header.

HOW IT STARTS: a launch file (ctl.launch.py) starts the program ros2_control_node with this file, then "spawner" activates the controllers. All commands are in C1/C1_ros2_programs/run_04_ros2_control.sh of the course package.`,
  );
  D.code(
    s,
    `controller_manager:
  ros__parameters:
    update_rate: 100      # rounds per second
    base:
      type: diff_drive_controller/DiffDriveController

base:
  ros__parameters:
    left_wheel_names: [left_wheel_joint]
    right_wheel_names: [right_wheel_joint]
    wheel_separation: 0.30    # metres
    wheel_radius: 0.05
    cmd_vel_timeout: 0.5      # seconds: watchdog`,
    0.6,
    1.35,
    7.1,
    3.95,
    14,
  );
  key(s, 'Two text files replace a program of your own. **The numbers in them must be measured on your robot.**', 0.6, 5.45, 7.1, 1.1, 17);

  s = D.slide(
    'Text left',
    'From one speed to two wheels',
    [
      'The navigator orders a speed **v** and a turning rate **w**. The robot has a left and a right wheel.',
      'In a left curve the right wheel has the longer way, so it must turn faster.',
      'The distance between the wheels is **b**, their radius is **r**, and **ω** is the turning speed of a wheel.',
      'The controller also calculates backwards. From the measured positions of the wheels it gets the movement of the robot, the odometry.',
    ],
    `TWO WHEELS (4 min)
On the board, with v = 0.2 m/s, w = 0.5 rad/s, b = 0.30 m, r = 0.05 m:
Half the distance times w: 0.15 × 0.5 = 0.075 m/s.
Left wheel: 0.2 − 0.075 = 0.125 m/s, divided by 0.05 gives 2.5 rad/s.
Right wheel: 0.2 + 0.075 = 0.275 m/s, divided by 0.05 gives 5.5 rad/s.

We gave the same order to the real controller with mock wheels. It wrote 2.5 and 5.5.

Ask: "What do the wheels do for v = 0 and w = 1?" Left backwards, right forwards, equally fast. The robot turns on the spot.
Ask: "The file says 0.30 m, but the wheels are 0.33 m apart. What happens?" In curves the robot turns about 9% too little (0.30 / 0.33). Straight on you see nothing.

The formulas come from B1, where the way back is derived too.

The controller also limits speed and acceleration, if you give it limits. A sudden jump from 0 to 2 m/s makes the wheels slip, and then the odometry is wrong (A3).`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 2.95);
    const cx = 9.2,
      cy = 3.05;
    s.addShape(S.roundRect, { x: cx - 0.75, y: cy - 0.5, w: 1.5, h: 1.0, rectRadius: 0.1, fill: { color: X.INK }, line: { type: 'none' }, objectName: 'Robot' });
    [
      [1, 2.0, '5.5 rad/s'], // the robot drives to the right, so its right wheel is at the bottom
      [-1, 0.92, '2.5 rad/s'],
    ].forEach(([sd, L, t]) => {
      const y = cy + sd * 0.72;
      s.addShape(S.roundRect, { x: cx - 0.35, y: y - 0.12, w: 0.7, h: 0.24, rectRadius: 0.05, fill: { color: X.A }, line: { type: 'none' }, objectName: 'Wheel' });
      arr(s, cx + 0.4, y, cx + 0.4 + L, y, X.A, { w: 4 });
      D.txt(s, t, { x: cx + 0.5 + L, y: y - 0.2, w: 1.3, h: 0.4, fontSize: 17, bold: true, color: X.A, valign: 'middle' });
    });
    D.txt(s, 'left wheel', { x: 7.0, y: cy - 0.92, w: 1.7, h: 0.4, fontSize: 15, align: 'right', valign: 'middle' });
    D.txt(s, 'right wheel', { x: 7.0, y: cy + 0.52, w: 1.7, h: 0.4, fontSize: 15, align: 'right', valign: 'middle' });
    arr(s, cx + 0.1, cy, cx + 1.55, cy, X.S, { w: 4 });
    D.txt(s, 'v = 0.2 m/s', { x: cx + 1.65, y: cy - 0.2, w: 1.7, h: 0.4, fontSize: 17, bold: true, color: X.S, valign: 'middle' });
    D.txt(s, 'From above: a curve to the left, w = 0.5 rad/s', { x: 5.95, y: 1.45, w: 6.5, h: 0.35, fontSize: 15, color: X.G });
    D.txt(s, 'b = 0.30 m', { x: 5.95, y: cy - 0.2, w: 1.25, h: 0.4, fontSize: 14, color: X.G, valign: 'middle' });
    D.line(s, 7.25, cy - 0.72, 7.25, cy + 0.72, { both: true, arrow: true, w: 1.5 });
  }
  D.eq(s, 'C1_part2_eq_wheel', 5.7, 4.4, { fs: 24, w: 7.03, h: 1.0 });
  key(s, 'With r = 0.05 m the wheels turn with **2.5** and **5.5 rad/s**. The ready controller of ros2_control calculated the same values.', 5.7, 5.5, 7.03, 1.0, 17);

  s = D.slide(
    'Title only',
    'Take a ready controller',
    null,
    `READY CONTROLLERS (2 min)
Do not read the table aloud. The message: these programs exist, they are tested by many people, and they are free.

Rows 1 and 2: wheels. Row 3: arms. The joint_trajectory_controller gets a list of points with times ("at second 1 here, at second 2 there") and moves all joints through them. The arm software MoveIt sends such lists (B2).
Row 4: an arm that yields when somebody pushes it.
Row 5: a "broadcaster" moves nothing. It publishes the measured angles of the joints on /joint_states, and RViz and tf2 use them (part 1).

Ask: "Which controller does a robot need that opens a door?" One that yields to the force, row 4.

If none fits, you write your own class with a few functions. It then works with every driver that has the right interfaces.`,
  );
  D.table(
    s,
    [
      ['Robot', 'Ready controller', 'What it does'],
      ['**Two driven wheels**', 'diff_drive_controller', 'one speed to two wheels, and the odometry back'],
      ['**Car, mecanum wheels**', 'ackermann_steering_…, mecanum_drive_…', 'the same for other kinds of wheels'],
      ['**Arm**', 'joint_trajectory_controller', 'moves all joints through a list of points'],
      ['**Arm that gives way**', 'admittance_controller', 'measures the force at the hand and yields'],
      ['**Every robot**', 'joint_state_broadcaster', 'moves nothing, publishes the measured angles'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.33, 4.8], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'Look into this list **before you write a controller**. Before you buy a robot, ask whether it has a driver for ros2_control.', 0.6, 5.3, 12.13, 1.0, 19);
  src(s, `Names: ${cites('ros2controllers_list')}`);

  s = D.slide(
    'Text left',
    'One wheel, one owner',
    [
      'Two controllers want to move the same wheel. In a program of your own both would write, and the motor would jump between two orders.',
      'Here a controller must **claim** an interface before it may write to it. A second one is refused.',
      'We tried it. The answer names the wheel and the reason.',
      'You can **switch**: one controller stops and another starts in the same round.',
      'Reading is open to all.',
    ],
    `CLAIMING (3 min)
The output is real and shortened. Two drive controllers were prepared for the same two wheels. The first one is active. The second one, second_base, is refused.

Compare with part 1: when two nodes publish on /cmd_vel, the wheels stutter, and there is no warning. On the level of topics there is no owner. At the motor there is one.

For computer engineers: a lock on a resource. Reading is shared, writing is exclusive.

Ask: "Why is this checked at the start and not in every round?" It costs nothing in the loop, and the mistake is found before the robot moves.

Switching: "ros2 control switch_controllers --activate a --deactivate b". Both happen in the same round. Ask what an arm does that has no controller for one second. It falls, unless its motors have brakes. So try this only with the arm down on a support and nobody within its reach.

These commands also move a real robot, if one is in the same network. For a try use mock wheels, a domain ID of your own, and no robot in the network.`,
  );
  shell(
    s,
    `$ ros2 control list_controllers
+ base   diff_drive_controller/...   active

$ ros2 control list_hardware_interfaces
command interfaces
  left_wheel_joint/velocity   [available] [claimed]
  right_wheel_joint/velocity  [available] [claimed]`,
    5.7,
    1.35,
    7.03,
    2.35,
    14,
  );
  shell(
    s,
    `! Unable to activate controller 'second_base'
! since the command interface
! 'left_wheel_joint/velocity' is currently
! claimed by another controller.`,
    5.7,
    3.85,
    7.03,
    1.3,
    14,
  );
  key(s, 'On a topic two senders are possible, and there is no warning. **At the motor there is one owner.**', 5.7, 5.3, 7.03, 1.1, 18);

  s = D.slide(
    'Text left',
    'Several programs want to drive',
    [
      'The navigator drives the mail robot. A person with a joystick wants to take over. Both send speeds.',
      'A small node stands in between: **twist_mux**. Every sender has its own topic and a priority. The highest one that is active drives.',
      'We measured the way back. **0.33 to 0.37 s** after the last order of the joystick the navigator drives again.',
      'A **lock** closes the way for all.',
    ],
    `WHO MAY DRIVE? (4 min)
The rates in the animation: navigator 0.3 m/s with priority 10, joystick 0.1 m/s with priority 100. The settings are in part2_twist_mux.yaml.

THE RULE of the program: an order passes only if no active sender has a higher priority. The other orders are thrown away. They do not wait.

MEASURED at the output of twist_mux, without wheels. In 20 tries the first order of the navigator came 327 to 369 ms after the last order of the joystick, median 349 ms. The time limit in the file is 0.3 s; then twist_mux needs the next order of the navigator, and those come every 50 ms. While both sent, about as many orders came out as one sender gives (38 in two seconds; the navigator alone 36). Our record does not say in which moment the speed changed, so we give no time for the takeover.

THE LOCK is a topic with a yes or no. While it says yes, no speed passes. In our test one last order came out 5 ms after the lock, probably already on its way, and then none in the rest of the two seconds. Note: twist_mux then sends nothing, not even a zero. The wheels stop because of the watchdog of the controller, 0.5 s later. Two parts must work together. And if the program that sends the lock has crashed before, there is no lock.

THIS IS NO EMERGENCY STOP, for three reasons (E3.1, E3.G3).
1. An emergency stop must not depend on the ordinary programs of the robot. This lock is one of them. A certified safety controller may run software.
2. An emergency stop is an additional measure. It replaces no other protection.
3. It needs a person who sees the danger. A danger that comes faster than a person can react needs an automatic protection.
Whether the motors lose their power at once or brake first follows from the risk assessment.

Ask: "Which priority does a program get that avoids collisions?" Higher than the navigator. Whether it should be higher than the joystick is a good discussion.

Why is this needed when wheels have one owner? The owner is the drive controller. It receives /cmd_vel and does not know who sent it.`,
  );
  await fig(s, G + 'C1_part2_topic4_mux.gif', 'Animation: a navigator with priority 10 and a joystick with priority 100 send speeds to twist_mux; while the joystick sends, only its commands reach the robot', {
    key: 'The lock is **no emergency stop**. That one must not depend on the ordinary programs, and it replaces no other protection.',
    src: `Program: ${cites('twist_mux')}. Times: own measurement with ROS 2 Lyrical`,
  });

  s = D.slide(
    'Text left',
    'The commands stop. And the wheels?',
    [
      'The laptop is closed, or the radio is gone. The last command was “0.2 m/s”. No new one arrives.',
      'We stopped the sender 20 times and watched the wheel. It stood still between **511 and 526 ms** after the last command.',
      'The limit in the file was 500 ms. The controller looks at the clock once per round, and its answer needs time, too.',
      'Choose the limit from the speed: **how far may the robot drive blind?**',
    ],
    `SILENCE (4 min)
Measured with the ready drive controller and mock wheels. "Stood still" means: the reported speed was 0. Mock wheels stop at once. A real robot needs its braking distance in addition.

THE WAY DRIVEN BLIND: speed times time. 0.2 m/s × 0.526 s = 10.5 cm. At 1 m/s it is 53 cm.

Ask: "Our robot drives 1 m/s and may drive 20 cm blind. Which limit do you write?" 0.2 s minus reserve, for example 0.15 s, and the braking distance comes on top. But the limit must also be longer than the time between two commands plus the time of travel. With ten commands per second 0.1 s are gone already. With the Wi-Fi of our measurement, 1% of the packets needed more than 207 ms there and back, so at least one of the two ways took more than 0.1 s. The robot would stop now and then without need. So: drive slower, or steer on the robot and not over the radio. This is the main idea of today.

Ask: "Why does the wheel not stop at exactly 500 ms?" The controller counts from the time stamp IN the command, so the travel time of the command does not make the stop later. But it looks at the clock only once per round, every 10 ms, and we see the stop only when the reported speed arrives at our program.

A TRAP: the stamp comes from the clock of the sender. If this clock is 0.2 s ahead, the wheels stop 0.2 s later. If it is more than 0.5 s behind, the controller ignores every command. So two computers need the same time (C1.5). A watchdog on the chip that counts from the arrival does not have this problem (C1.6).`,
  );
  await fig(s, A + 'C1_part2_topic4_silence.png', 'Chart over time: commands arrive 20 times per second, then the sender stops; the wheel goes on turning and stands still 511 to 526 milliseconds later', {
    key: 'A watchdog turns silence into a stop. **Without it the last command stays.**',
    src: `Own measurement, mock wheels. 0.5 s: ${cites('ros2_diff_drive')}`,
  });

  s = D.slide(
    'Title only',
    'Who decides how fast?',
    null,
    `RHYTHMS OF A ROBOT (3 min)
The numbers are typical values from practice, for orientation. They are not limits, and we did not measure them. Each step to the right is ten times faster.

The rule of three to ten compares how fast two loops RESPOND, not how often they run. It does not say that an order is finished before the next one comes. EXAMPLE: the speed loop answers a step with a time constant of 50 ms, and the position loop around it needs about 500 ms. The position loop may still send an order every 10 ms. In these 10 ms the inner loop does only 18% of a step (1 − e^(−10/50)). This is no fault, because the order changes little from round to round. These are the loops inside each other of A2.6.

WHERE DOES IT RUN? Above about 1,000 per second a computer with ordinary Linux is the wrong place. That is the work of the chips at the motors (C1.6). Between 100 and 1,000: ros2_control. Below: ordinary ROS 2 nodes.

LARGE AI MODELS: a model that understands sentences and pictures often needs about half a second to ten seconds for an answer; that is 2 to 0.1 answers per second. It can choose a goal. It cannot hold the balance of a robot. This is why robots with such models have two speeds: a slow model that chooses, and a fast controller that moves (part D of the course).

Ask: "Where does the radio belong in this picture?" At 10 to 50 per second it already hurts, as we saw. For everything to the right of it, radio is out of the question.`,
  );
  {
    const R = [
        ['Current in the motor', 'chip', 4, 4.6, X.A, '10,000 to 40,000'],
        ['Speed of the motor', 'chip', 3, 3.9, X.A, '1,000 to 8,000'],
        ['All joints together', 'ros2_control', 2, 3, X.OK, '100 to 1,000'],
        ['Follow a path', 'ROS 2 node', 1, 1.7, X.T, '10 to 50'],
        ['Plan a new path', 'ROS 2 node', 0, 0.5, X.T, '1 to 3'],
        ['Understand a sentence', 'large AI model', -1, 0.3, X.S, '0.1 to 2'],
      ],
      x0 = 5.2,
      k = 1.2;
    D.card(s, 0.6, 1.35, 12.13, 4.5);
    for (let q = -1; q <= 4; q++) {
      const x = x0 + (q + 1) * k;
      D.line(s, x, 1.85, x, 5.75, { w: 0.75, color: 'D3DAE0' });
      D.txt(s, ['0.1', '1', '10', '100', '1,000', '10,000'][q + 1], { x: x - 0.5, y: 1.48, w: 1, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
    }
    R.forEach((r, i) => {
      const y = 1.95 + i * 0.64;
      D.txt(s, `**${r[0]}**`, { x: 0.85, y, w: 2.6, h: 0.5, fontSize: 16, valign: 'middle' });
      D.txt(s, r[1], { x: 3.4, y, w: 1.7, h: 0.5, fontSize: 14, color: X.G, valign: 'middle' });
      s.addShape(S.roundRect, { x: x0 + (r[2] + 1) * k, y: y + 0.06, w: (r[3] - r[2]) * k, h: 0.38, rectRadius: 0.06, fill: { color: r[4] }, line: { type: 'none' }, objectName: r[0] });
      if (i) D.txt(s, r[5], { x: x0 + (r[3] + 1) * k + 0.12, y, w: 2.0, h: 0.5, fontSize: 14, valign: 'middle' });
      else D.txt(s, r[5], { x: x0 + (r[2] + 1) * k - 2.02, y, w: 1.9, h: 0.5, fontSize: 14, valign: 'middle', align: 'right' });
    });
  }
  D.txt(s, '**Times per second, typical values.** An inner loop should respond three to ten times faster than the loop around it.', { x: 0.6, y: 6.05, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Text left',
    'Usually on time is not enough',
    [
      'We ran an empty loop on a laptop, 100 rounds per second, and noted how late each round started.',
      'Usually it was **2 ms**. The worst value depends on how long you watch. After one second it was 2.5 ms, after 1,000 seconds 9.8 ms.',
      'One more millisecond, and a round would have been missed.',
      'A test of ten seconds would have reported 3.5 ms. **So a worst value always needs the number of rounds beside it.**',
    ],
    `A LOOP THAT COMES LATE (4 min)
MEASURED: 100,000 rounds, 1,000 seconds, C++, a laptop with macOS and other programs running. Median 2.0 ms, 99% below about 5 ms, worst 9.8 ms. This laptop is not a real-time system, and the numbers belong only to it.

REAL TIME means: there is a limit that is known and kept. It does not mean fast. A measurement can only show that the limit was kept so far.

Ask: "The manufacturer says: our loop is 0.1 ms late on average. What do you ask back?" The worst value, the number of rounds, and what else the computer did at that time.

WHAT HELPS: a higher priority for the loop. At the same time a second loop with priority was at most about 0.22 ms late, in this run. C1.G9 has the picture. The motor chips (C1.6) are better still: there is no other program.

Lecture D4 (topic D4.4) treats real time in detail.`,
  );
  await fig(s, A + 'C1_part2_topic4_late.png', 'Bar chart: usual delay of a round 2.0 milliseconds; worst delay after 1, 10, 100 and 1,000 seconds is 2.5, 3.5, 5.8 and 9.8 milliseconds', {
    key: '**Real time** means: each answer has a deadline. It does not mean fast.',
    src: 'Own measurement on a laptop with macOS, no real-time system, 100,000 rounds, December 2026',
  });
  D.deeper(s, 'C1.G9', 'The loop, seen from Linux');

  await require('./C1_part2_deck_slides_a2.js')(H, U);
};
