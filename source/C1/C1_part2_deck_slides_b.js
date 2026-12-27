// C1 part 2: topics C1.6 and C1.7
module.exports = async (H, U) => {
  const { D, pres, X, A, G, S, md, src, opener, fig, cap, cites } = H;
  const { shell, pieces, key, cases, two, node, pill, arr } = U;
  let s;

  // ════════════════ C1.6
  D.section('C1.6 micro-ROS on microcontrollers', 'C1.6');

  s = opener(
    'C1.6',
    'The small computer at the motor',
    ['A chip for a few euros controls the wheel a thousand times per second. It has less memory than one photo needs. It must go on working when everything above it has failed.'],
    `About ${U.MIN.T6} minutes`,
    `Transition slide (1 min).
520 kilobytes is the working memory of an ESP32, a popular chip with Wi-Fi. One raw picture of 640 × 480 pixels needs 921 kilobytes. It does not fit.

A MICROCONTROLLER is a complete computer in one chip: processor, memory, and pins that switch and measure. It runs one program, without an operating system like Linux.

Ask: "Your laptop is far stronger. Why not connect the motor to the laptop?" Let them collect: it has no pins for it, its loop comes late now and then (C1.4), it goes to sleep, it makes updates.`,
  );
  await D.fit(s, G + 'C1_part2_slide21_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a chip with 520 kilobytes of memory, signals run through its connections in both directions');

  s = D.slide(
    'Title only',
    'Which computer for which job?',
    null,
    `DIVISION OF WORK (4 min)
Let the class sort before you show the slide. Write on the board: count the steps of the wheel sensor, recognise a person, limit the motor current, draw the map, stop when the cable falls out, choose the next room.

THE QUESTION for each job: what happens if it comes 0.1 s late?
- Nothing special: Linux.
- Something breaks: microcontroller.
- Somebody gets hurt: a SAFETY FUNCTION (E3). It is separate from the ordinary programs, tested, and acts by itself, because no person presses a button within 0.1 s. It can be a circuit without any program, or a certified safety controller that runs software.

IS THAT THE RED BUTTON? No. The emergency stop is an additional measure for a person who sees a danger. It must not depend on the ordinary programs, and it replaces no other protection (E3.1, E3.G3).

THE WHEEL SENSOR: 4,096 steps per turn at 5 turns per second are 20,480 steps per second. Linux cannot look at a pin so often without missing one. The chip has a counter for this that needs no program at all.

FOR AI STUDENTS: small neural networks also run on microcontrollers (TinyML): a wake word, a vibration that announces a broken bearing. A person detector for large pictures does not fit.`,
  );
  two(
    s,
    [
      ['Microcontroller: in time, every time', X.A, ['- count 20,000 steps of the wheel sensor per second', '- control the current and the speed of a motor', '- watch battery, temperature and bumper', '- **stop when no commands arrive any more**']],
      ['Linux computer: strong, sometimes busy', X.S, ['- see: camera, laser, neural networks', '- know: map, position, rooms', '- decide: next goal, path, speech', '- **everything that you change every week**']],
    ],
    1.35,
    3.5,
  );
  key(s, '**What happens if it comes 0.1 s late?** Nothing: Linux. Something breaks: microcontroller. Somebody gets hurt: a separate, tested **safety function** (E3).', 0.6, 5.1, 12.13, 1.25, 20);

  s = D.slide(
    'Text left',
    'The chip takes part through a translator',
    [
      '**micro-ROS** brings ROS 2 onto microcontrollers. The chip has a node with topics, like all the others.',
      'The full language of DDS is too large for it. So it speaks a short form over a cable or Wi-Fi.',
      'On the Linux computer a program called **agent** translates. It opens the topics in the name of the chip.',
      'From outside, the wheel node looks like any other node.',
    ],
    `THE AGENT (3 min)
The short language is called XRCE-DDS: DDS for "extremely resource constrained environments".

The chip has one connection, to the agent. The agent creates the node, the writers and the readers in the ROS 2 network. "ros2 node list" shows /wheel_node, and you cannot tell that it lives on a chip.

Ask: "What do the other nodes see when the agent stops?" The wheel node disappears. "And the chip?" It must notice by itself and stop the wheels. This is the next slide.

The flight controller PX4 uses the same family of protocol (C1.8).

NOT RUN: we had no board for this lecture. The facts come from the documentation of micro-ROS and from Espressif, the maker of the ESP32 (November 2026). What we ran is the program of the chip on a laptop, two slides later.`,
  );
  await fig(s, G + 'C1_part2_slide22_topic6_agent.gif', 'Animation: a microcontroller sends odometry through a cable to an agent, which passes it on to the ROS 2 nodes; commands travel back', {
    key: 'The agent is one more part that can stop. **The chip must be safe without it.**',
    src: `${cites('espressif2026', 'belsare2023')}. Not run on a board`,
  });
  D.deeper(s, 'C1.G15', 'micro-ROS from inside');

  s = D.slide(
    'Text left',
    'When the cable falls out',
    [
      'A plug works loose, the laptop goes to sleep, a program hangs. Expect it.',
      'Without a watchdog the motor keeps its last command. The robot drives on with 0.8 m/s.',
      'With a watchdog on the chip it stands still after **37 cm**: 0.3 s of waiting, then braking.',
      'Test it. The robot stands on a box, wheels in the air, hands away. Start it and **pull the plug**.',
    ],
    `THE CABLE (3 min)
The animation is a small simulation of ours: speed 0.8 m/s, the cable is pulled after 2.5 s. The watchdog waits 0.3 s (24 cm), then the robot brakes (13 cm). Without a watchdog it reaches the wall 2.9 s after the cable.

This is the third watchdog of the lecture: in the base driver of part 1, in the drive controller (C1.4), and here on the chip. The lowest one is the most important, because it needs neither the cable nor the Linux computer.

THE TEST costs one minute. Do it with every robot that you build, before it touches the ground for the first time, and again after changes. If the wheels go on turning, the robot stays on the box.

THE PLUG GOES BACK IN. Stop the sender first. This program drives as soon as the next command arrives, so the wheels can start at once. A robot among people must not do this: after such a stop it waits until a person gives the order for a new start (E3.1).

Ask: "Is standing still always safe?" For our mail robot yes. A drone would fall. A walking robot would fall over. Every robot needs its own safe state. The drone comes in C1.8.

WHAT IF THE PROGRAM ON THE CHIP HANGS? Then this watchdog hangs with it, because it is a part of the program. For this case most chips have a second one built in, the HARDWARE WATCHDOG: a counter that restarts the chip if the program does not reset it in time. After a restart the motors must be off, and they stay off until a person starts the robot again.`,
  );
  await fig(s, G + 'C1_part2_slide26_topic6_watch.gif', 'Animation: two robots lose their cable while driving; the one without a watchdog hits a wall, the other one stops after 37 centimetres', {
    key: '**Standing still is not always safe.** A drone would fall. Every robot needs its own safe state.',
    src: 'Own simulation: 0.8 m/s, watchdog 0.3 s, braking with 2.5 m/s²',
  });

  s = D.slide(
    'Text right',
    'The watchdog is six lines on the chip',
    [
      'The first function is called when a command arrives. It notes the time.',
      'The second one is called by the clock of the chip, **50 times per second**, with or without a network.',
      'If the last command is older than 300 ms, it orders the speed 0.',
      'We ran this program on a laptop, without a motor, and switched the sender off 19 times. The order 0 came after 302 to 322 ms.',
    ],
    `THE CODE (4 min)
The program is part2_chip_node/chip_node.c, shortened here. It uses rclc, the C library of micro-ROS, which also runs on a normal computer. So we could try it without a board. On a chip, now_ms() is the clock of the chip and set_motors() writes to the motor driver.

WHAT IS NOT ON THE SLIDE: set_motors() stores the wanted speeds. A third function, called about 1,000 times per second by a timer of the chip, measures the wheels and controls the motors. That is the fast loop of C1.4.

Both functions on the slide are called by the same part of the program. If this part hangs, the check does not run either. Then the hardware watchdog of the chip must restart it (slide before).

Ask: "Why is the check not in on_command?" Because this function is not called when nothing arrives. The same trap as in part 1.

Ask: "Why 302 to 322 ms and not 300?" The clock looks every 20 ms. In the worst case the limit is passed right after a look.

THE TIME LIMIT: commands come ten times per second. The limit of 300 ms allows two missing commands in a row.

A TRAP on small chips: a counter of milliseconds with 32 bits jumps back to zero after 49.7 days. If you subtract as on the slide, with unsigned numbers of 32 bits, the result stays right. If you compare "now > last + 300", it fails. Our program uses a counter with 64 bits, which does not have this problem.`,
  );
  D.code(
    s,
    `void on_command(const void *msg) {     // it arrives
  const Twist *m = msg;
  last_ms = now_ms();
  set_motors(m->linear.x, m->angular.z);
}

void on_timer(...) {                   // every 20 ms
  if (now_ms() - last_ms > 300)
    set_motors(0, 0);                  // watchdog
}`,
    0.6,
    1.35,
    7.1,
    3.4,
    15,
  );
  key(s, 'The stop needs **no message, no agent and no Linux**. It needs only that the program of the chip runs.', 0.6, 4.95, 7.1, 1.15, 19);
  src(s, 'Own program with the library rclc, ROS 2 Lyrical, run on a laptop, not on a board', 0.6, 6.55, 7.1);
  D.deeper(s, 'C1.G15', 'micro-ROS from inside');

  s = D.slide(
    'Text left',
    'How small is small?',
    [
      'The working memory of a chip is measured in **kilobytes**, that of a laptop in gigabytes. One GB is a million kB.',
      'A small Python node needs 70 MB. No chip in the picture has room for it. micro-ROS is made for chips of this size.',
      'A laser scan has 1.5 kB and fits. A raw picture has 922 kB and fits only into the largest one.',
      'Therefore everything is reserved at the start. While the motor turns, the program never asks for memory.',
    ],
    `MEMORY (3 min)
Each vertical line in the picture is ten times more than the one before.

SOURCES: board sizes from the documentation of micro-ROS (branch for ROS 2 Lyrical), December 2026. 70 MB is our own measurement (C1.8). 16 GB is an example.

Ask: "How many speed commands of 52 bytes fit into the ESP32?" 520 kB / 52 bytes = 10,000. Messages for motors are no problem.

"Reserved at the start" is the same rule as in the loop of C1.4. A chip with a full memory in the middle of a drive would be a robot without control.

The number of topics is fixed too when the program is built. The component of Espressif starts with one node, two writers and two readers. You can raise it, and each one costs memory.

WHICH BOARD for a two-wheeled robot? An ESP32 is a common choice: Wi-Fi inside, enough memory, cheap.`,
  );
  await fig(s, A + 'C1_part2_topic6_memory.png', 'Bar chart with steps of ten: Raspberry Pi Pico 264 kilobytes, ESP32 520 kilobytes, Arduino Portenta H7 8 megabytes, a Python node of ROS 2 70 megabytes, a robot computer 16 gigabytes', {
    src: `Boards: ${cites('microros_setup')}. Python node: own measurement`,
  });

  s = D.slide(
    'Title only',
    'micro-ROS, or a small protocol of your own?',
    null,
    `WHAT CONNECTS CHIP AND COMPUTER? (3 min)
Think of the people who will look after the robot in two years.

A LINE OF TEXT ("V 0.20 0.50") can be tested by hand with a terminal program. For a first robot with one chip it is often enough. It hardly notices damage: "0.20" can become "0.90".

OWN BYTES WITH A CHECKSUM: C1.G16 shows one of 8 bytes that we tested with damaged frames.

CAN is the cable of cars and of many motors (A3). It finds damage by itself and connects many devices. The laptop needs an adapter.

micro-ROS: when several chips are in the robot, or when others should use your board.

What they share: somebody on the Linux side must translate into topics. For micro-ROS it is the ready agent. For the others you write a small node, or a driver for ros2_control.

Ask: "Which one can you test without the chip?" The text: you type it.`,
  );
  D.table(
    s,
    [
      ['', 'Own protocol on a cable', 'CAN bus', 'micro-ROS'],
      ['**Looks like**', 'V 0.20 0.50, or a few bytes', 'a number and up to 8 bytes', 'a normal topic'],
      ['**Notices damage**', 'only with a checksum', 'yes, built in', 'yes'],
      ['**Several chips**', 'one cable each', 'one cable for all', 'one connection each'],
      ['**On the Linux side**', 'you write a node', 'you write a node', 'the agent is ready'],
      ['**Good for**', 'a first robot, one chip', 'arms, vehicles', 'boards that others use'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.63, 3.4, 3.2, 2.9], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  key(s, 'For a small project take the one that is **easiest to test**.', 0.6, 5.35, 12.13, 0.85, 20);
  D.deeper(s, 'C1.G16', 'A protocol with a checksum');

  // ════════════════ C1.7
  D.section('C1.7 Containers, tests, integration', 'C1.7');

  s = opener(
    'C1.7',
    'Test before it drives',
    ['An error in a web page costs a click. An error in a robot can cost a door frame. So a program is examined before it reaches the wheels.'],
    `About ${U.MIN.T7} minutes`,
    `Transition slide (1 min).
Every box on the belt is a change of the program. The machine examines each one. The bad one is found before it leaves the factory.

Ask: "Who has written a test for a program before?" And: "Who has written one for a robot program?" The usual reason against it: "You cannot test it without the robot." This topic shows how much can be tested without it.

BACK TO THE STORY: the mail robot worked on the desk and failed in the building. Some of the reasons can be found at the desk, if you look for them.`,
  );
  await D.fit(s, G + 'C1_part2_slide28_topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: boxes with program code pass under a test machine; good ones get a green tick, one gets a red cross');

  s = D.slide(
    'Text left',
    '“It works on my computer”',
    [
      'The robot needs a certain Linux, a certain ROS 2 and twelve packages. Your friend has other versions. The robot has a third set.',
      'A **container** is a box in which a program lives together with everything that it needs.',
      'The box is built once from a recipe. Then it is copied to laptop, robot and test server.',
      'It uses the Linux below it and brings no second one. When you do not need it any more, you delete it.',
    ],
    `CONTAINERS (4 min)
Docker is the best known program for containers.

For computer engineers: a virtual machine brings its own operating system kernel. A container shares the kernel of the computer and has only its own files, processes and network names. On Windows and macOS, containers run inside a hidden virtual machine with Linux.

FOR STUDENTS: "docker run -it ros:lyrical" gives a terminal with ROS 2, without installing Ubuntu. An old package from an older ROS 2 can live in a second container beside it.

The picture shows the layers from bottom to top: operating system, ROS 2, the packages, your program. Layers that did not change are not copied again.

Ask: "What is NOT in the box?" Collect answers. The slide after the next has ours.

NOT RUN: Docker was not available on the computer on which we prepared this lecture. The commands follow the page of the official image (December 2026).`,
  );
  await fig(s, G + 'C1_part2_slide29_topic7_cont.gif', 'Animation: four layers from the operating system to your program are packed into one container and copied to a laptop, a robot and a test server', {
    key: 'The same box on every computer. **One difference less** between desk and building.',
    src: `${cites('docker_ros', 'docker_overview')}`,
  });

  s = D.slide(
    'Text right',
    'The recipe is a text file',
    [
      'The recipe is called **Dockerfile**. It lists the steps from a small Linux with ROS 2 to your running program.',
      'It lies in the same folder as the program. A new member of the team needs one command instead of one day.',
      'It also answers the question: what does our robot need? What is missing here was installed by hand and forgotten.',
    ],
    `THE RECIPE (3 min)
Read the lines from top to bottom.
FROM: begin with the official image, a box that has ROS 2 inside.
WORKDIR, COPY: put our package into the box.
RUN: install what the package asks for, then build it.
CMD: what starts when the box starts.

Every line makes one layer. If only your program changed, the first layers stay as they are.

NOT RUN: we did not build this file for the lecture. It follows the documentation of the official image. C1.G17 has a version for a product, with fixed versions and a smaller result.

BEFORE YOU START A BOX with a robot program: is a real robot in the same network? Then it would hear the commands. Use another domain ID.

Ask: "What happens if you build the same recipe again in a year?" FROM ros:lyrical then brings newer packages. For a product, the exact version is written down (C1.G17).`,
  );
  D.code(
    s,
    `FROM ros:lyrical

WORKDIR /mail_ws
COPY src/ src/

RUN apt-get update && rosdep update && \\
    rosdep install --from-paths src -y

RUN . /opt/ros/lyrical/setup.sh && colcon build

CMD ["bash", "-c", ". install/setup.bash && \\
      ros2 launch mail_robot robot.launch.py"]`,
    0.6,
    1.35,
    7.1,
    3.75,
    14.5,
  );
  key(s, 'From the desk to the robot in two commands: **docker build** and **docker run**.', 0.6, 5.25, 7.1, 1.05, 18);
  src(s, `Follows the page of the official image (${cites('docker_ros')}). Not built for this lecture`, 0.6, 6.55, 7.1);
  D.deeper(s, 'C1.G17', 'Container, test, pipeline');

  s = D.slide(
    'Title only',
    'What the box does not carry',
    null,
    `NOT IN THE BOX (2 min)
Compare with the answers of the class.

DEVICES: a container sees no camera and no USB port. You allow each one, for example --device=/dev/ttyUSB0. The switch --privileged allows everything. Do not use it as a habit.

NETWORK: normally a container has a network of its own, and the calls of DDS do not leave it. With --net=host it uses the network of the computer.

IN TIME: a container has the same kernel as the computer. It makes a loop neither more nor less punctual. For a higher priority it needs a permission.

THE NUMBERS OF YOUR ROBOT: wheel radius, position of the laser, limits. They belong into files outside the box, one set for each robot.

DATA: files that are written inside the box disappear with it, unless a folder of the computer is connected.

Ask: "So which of the five differences of today does a container remove?" None of the five. It removes a sixth one: different versions of programs.`,
  );
  H.rows(
    s,
    [
      ['Cameras, USB, motors', 'Each device must be allowed when the box starts.', X.S],
      ['The network', 'A box has a network of its own. For ROS 2 it usually shares that of the computer.', X.S],
      ['Being in time', 'The box uses the Linux below it. A busy computer stays busy.', X.A],
      ['The numbers of your robot', 'Wheel radius and limits stay in a file for each robot.', X.T],
      ['Radio, delay, clocks', 'A box changes nothing here.', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.78,
    0.12,
    4.0,
    { f1: 19, f2: 18 },
  );
  key(s, 'A container makes the **programs** equal. It does not make the **buildings** equal.', 0.6, 5.95, 12.13, 0.7, 20);

  s = D.slide(
    'Title only',
    'Many small tests, few large ones',
    null,
    `FOUR FLOORS (4 min)
Known from software engineering as the test pyramid. For robots it has two more floors, because the real world is expensive.

FROM BELOW
Small tests: one function, no ROS, no robot. A thousand of them run in seconds.
Recordings: play an old drive and look at what the new program decides (C1.3, C1.G7).
Simulation: the whole robot in Webots or Gazebo. Does it arrive, does it touch something?
The real robot: for slipping, light, dust, people.

Each floor finds other errors. The lower the floor, the cheaper the error.

HOW DO YOU MAKE A ROBOT PROGRAM TESTABLE? Separate the decision from ROS. The function must_stop(distances, limit) knows nothing about nodes and topics. The node around it only carries data in and out.

FOR AI STUDENTS: a test set for a neural network is a relative of the lowest floors. The answer is a percentage, and you must decide what the wrong ones may cost.

Ask: "Your robot sometimes does not stop in front of dark boxes. On which floor do you begin?" With a recording of a dark box. Then a small test with these numbers.`,
  );
  {
    const F = [
      ['Real robot', 'hours', 'slipping, light, dust, people', X.A, 3.2],
      ['Simulation', 'minutes', 'wrong decisions, collisions', X.P, 4.7],
      ['Recordings', 'seconds', 'strange data from a real day', X.T, 6.2],
      ['Small tests', 'milliseconds', 'wrong formulas, forgotten cases', X.S, 7.7],
    ];
    F.forEach((r, i) => {
      const y = 1.35 + i * 1.08,
        w = r[4],
        x = 0.6 + (7.7 - w) / 2;
      H.box(s, r[0], '', x, y, w, 0.98, r[3], { fs: 22 });
      D.txt(s, `**${r[1]}**`, { x: 8.6, y: y + 0.08, w: 4.1, h: 0.4, fontSize: 18, valign: 'middle' });
      D.txt(s, r[2], { x: 8.6, y: y + 0.48, w: 4.1, h: 0.4, fontSize: 16, color: X.G, valign: 'middle' });
    });
  }
  key(s, 'Keep the **decision apart from ROS**. A function that gets numbers and returns yes or no can be tested without node and robot.', 0.6, 5.75, 12.13, 0.9, 18.5);

  s = D.slide(
    'Text left',
    'Find the error',
    [
      'This is the safety stop of a robot, one line long. In the simulator it always worked.',
      'In front of a black, shiny box the real robot **does not stop**.',
      'The laser has sent [nan, 0.5, 3.1]. **nan** means “not a number”. A laser sends it when the measurement of one beam has failed.',
      'What does Python answer to min([nan, 0.5, 3.1])? Think for a minute, in pairs.',
    ],
    `THE PUZZLE (4 min)
One minute in pairs. Do not show the next slide too early.

If somebody has a laptop: python3, then "from math import nan", then "min([nan, 0.5, 3.1])". Let them guess before they press the key.

Ask for two more inputs that could be dangerous. Usual answers: an empty list, only infinity, zero, a negative number, a list that is ten seconds old. Write them down, they are used on the slide with the tests.

The story with the black box is invented. The behaviour of min() is real. Black shiny surfaces do give lasers trouble (A3): the light goes away sideways and little comes back.

THE RULE IN ROS (REP 117): nan is a failed measurement, +inf means nothing within reach, -inf means too near to measure. Not every driver keeps to it, so look at the data of your own laser.`,
  );
  D.code(s, `def must_stop(ranges, stop_at):
    return min(ranges) < stop_at`, 5.7, 1.35, 7.03, 1.15, 18);
  D.table(
    s,
    [
      ['The laser sends', 'Right would be', 'The program says'],
      ['[3.0, 2.9, 3.1]', 'drive', { t: 'drive', color: '1E7A43' }],
      ['[3.0, 0.5, 3.1]', 'stop', { t: 'stop', color: '1E7A43' }],
      ['[nan, 0.5, 3.1]', 'stop', { t: '**?**', color: 'C73E1D' }],
      ['[ ]  no data at all', 'stop', { t: '**?**', color: 'C73E1D' }],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [2.7, 2.05, 2.28], fs: 18, rowH: [0.48, 0.54, 0.54, 0.54, 0.54] },
  );
  key(s, 'The limit is 0.6 m. Two of the four cases go wrong.', 5.7, 5.55, 7.03, 0.85, 18);
  src(s, `Meaning of nan and infinity: ${cites('rep117')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Is 0.5 smaller than nan? No.',
    [
      'min() goes through the list and keeps the smallest value so far. It starts with the first one: **nan**.',
      'Is 0.5 smaller than nan? No. Is 3.1 smaller than nan? No. So nan stays.',
      'Then the program asks: is nan smaller than 0.6? No. So it does not stop.',
      'If the bad beam is not the first one, the result is right. **So the error can hide for a long time.**',
      'With an empty list the program crashes.',
    ],
    `THE ANSWER (3 min)
Write the steps on the board and let the class answer each question with "no".

min([nan, 0.5, 3.1]) gives nan.
min([0.5, nan, 3.1]) gives 0.5.
We ran both. In C++ std::min_element behaves in the same way, we tried that too.

WHY DOES nan BEHAVE LIKE THIS? The standard for computer numbers (IEEE 754) says so: the questions "smaller", "larger" and "equal" are answered with no when one side is "not a number". Only "different" gives yes: nan != nan is true. This is also a way to find it.

THE EMPTY LIST: "ValueError: min() iterable argument is empty". The node ends. If the wheels have a watchdog, they stop. If not, the robot drives on.

FOR AI STUDENTS: the same nan appears in the training of networks. One bad picture, and all numbers of the model are nan. There too no error message appears.`,
  );
  D.table(
    s,
    [
      ['Step', 'Smallest so far', 'Question', 'Answer'],
      ['1', '**nan**', 'start with the first value', ''],
      ['2', '**nan**', '0.5 < nan ?', 'no'],
      ['3', '**nan**', '3.1 < nan ?', 'no'],
      ['stop?', '**nan**', 'nan < 0.6 ?', { t: '**no**', color: 'C73E1D' }],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.0, 1.9, 2.93, 1.2], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'The box is 0.5 m away, the limit is 0.6 m, and **the robot drives on**.', 5.7, 4.6, 7.03, 1.1, 20);
  src(s, 'Tried with Python 3.14 and with C++', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Four tests, two red, one repair',
    null,
    `THE REPAIR (4 min)
The output is real. Both files are in the zip of the exercise, folder tests. They run without ROS and without a robot.

Left: one of the four tests. It says in one line what we want: one beam without an echo, a box at 0.5 m, must stop. A computer checks this sentence every day.

Right: the repair. It drops the nan values and keeps all others. If none is left, "not seen" is true, and the robot stops. No data means stop.

INFINITY STAYS IN THE LIST, on purpose. In ROS +inf means "nothing within reach": the way is clear, and min() handles it. -inf means "nearer than the laser can measure": it is smaller than every limit, so the robot stops. A repair with isfinite() would throw this warning away.

THE ORDER OF WORK: write the test that shows the error. See it fail. Repair. See it pass. A test that you have never seen failing may test nothing.

After that the test stays. The same error cannot come back unnoticed.

FOR AI STUDENTS: an assistant can write such functions and the tests too. Read the tests yourself. If the same model makes the same wrong assumption in program and test, everything is green and wrong.

DOES THE REPAIR SOLVE EVERYTHING? No. Two things are missing. FIRST, nan in 300 of 360 places: the few values that are left are a thin basis for "drive". Let the class write a fifth test. SECOND, no list at all: when the laser falls silent, this function is not called. A timer must notice it. C1.G1 of part 1 has a longer version with both.`,
  );
  D.code(s, `from math import nan
def test_one_beam_without_echo():
    assert must_stop([nan, 0.5, 3.1], 0.6)`, 0.6, 1.35, 5.95, 1.15, 14);
  shell(
    s,
    `$ pytest
! FAILED test_one_beam_without_echo
! FAILED test_no_data_at_all
2 failed, 2 passed`,
    0.6,
    2.65,
    5.95,
    1.55,
    15,
  );
  D.code(s, `from math import isnan
def must_stop(ranges, stop_at):
    seen = [r for r in ranges if not isnan(r)]
    return not seen or min(seen) < stop_at`, 6.78, 1.35, 5.95, 1.15, 14);
  shell(s, `$ pytest
+ 4 passed`, 6.78, 2.65, 5.95, 1.55, 15);
  [
    ['1', 'Write the test and see it fail', X.A],
    ['2', 'Repair until it is green', X.OK],
    ['3', 'Keep it. The error cannot come back unnoticed', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 4.45, 3.89, 1.0);
    D.dot(s, x + 0.18, 4.68, 0.55, r[2], r[0], { fs: 18 });
    D.txt(s, r[1], { x: x + 0.9, y: 4.45, w: 2.9, h: 1.0, fontSize: 17, valign: 'middle' });
  });
  key(s, '**“No data” means stop.** It never means “the way is clear”.', 0.6, 5.65, 12.13, 0.85, 21);

  s = D.slide(
    'Text left',
    'A server runs all tests after every change',
    [
      'Who runs the tests on a Friday evening, right before the demonstration? A tired person forgets them.',
      'So a server does it. After each change it takes a fresh container, builds everything and runs all tests. This is called **continuous integration**.',
      'If one step is red, the change stays outside.',
      'The cheap tests come first. If they fail, the long simulation does not start.',
    ],
    `THE SERVER (3 min)
The animation tells the story of our error. Change 1 contains the one-line program. The small tests stop it. Change 2 contains the repair, and all four steps are green.

Students know green ticks and red crosses from GitHub. This is where they come from. C1.G17 shows the file that GitHub reads.

A simulation can be one of the steps: Webots and Gazebo run without a screen. A program looks whether the robot has arrived and whether it has touched something. The exercises of this course are checked in this way.

WHAT A SERVER CANNOT CHECK: whether the robot behaves well among people. Green is a permission to try it on the real robot. It is no proof that the robot is safe.

Ask: "What do you do with a test that fails once in twenty runs for no visible reason?" The tempting answer is to run it again. Often it is a timing error in the program, and the robot will have it too, once a day.`,
  );
  await fig(s, G + 'C1_part2_topic7_server.gif', 'Animation: a first change is stopped by the small tests; the repaired change passes build, small tests, old recording and simulation', {
    key: 'Green is a **permission to try**. It is no proof that the robot is safe.',
  });
  D.deeper(s, 'C1.G17', 'Container, test, pipeline');

  s = D.slide(
    'Text left',
    'An old recording is a test, too',
    [
      'The robot has driven through the building once and recorded everything (C1.3).',
      'Now you change the program. It gets the old laser scans again and decides anew. A small program checks: does it order “stop” as soon as the box is nearer than 0.6 m?',
      'So the building comes to the desk, with its glass doors, dark boxes and missing echoes.',
      'The limit: the recorded robot does not react. If the new program would drive another way, you need a simulation.',
    ],
    `A RECORDING AS A TEST (3 min)
This connects C1.3 with C1.7. In part 1 we replayed a drive and looked at the result ourselves. Here a program looks, after every change, on the server.

THE QUESTION must be answerable with yes or no. "Does the new program order stop in every scan in which the box is nearer than 0.6 m?" is a good one. "Does it drive nicely?" is none. "Does the robot stand still before the box?" cannot be answered with a recording: it needs the braking distance, so a simulation.

WHICH DRIVES SHOULD YOU KEEP? Every one in which something went wrong. After a year this is a valuable collection: everything that has ever happened to your robot. Keep the recordings small: only the topics that the test needs.

BACK TO THE OPENING STORY: a recording with the scans from the corridor would have shown late data at the desk, if the times are kept. C1.G7 has a replay without a player, where the same recording always gives the same result.

Ask: "The test with the recording is green, and the robot still touches the wall. How can that be?" The recorded robot drove the old way.`,
  );
  await fig(s, A + 'C1_part2_topic7_replay.png', 'Drawing: a recording of a real drive is fed into the new program, and a small program checks whether it orders stop from 0.6 metres before the box on', {
    key: 'Every accident becomes a recording, and **every recording becomes a test**.',
  });

  await require('./C1_part2_deck_slides_b2.js')(H, U);
};
