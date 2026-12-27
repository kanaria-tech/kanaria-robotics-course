// C1 part 2: Go deeper C1.G9 to C1.G18
module.exports = async (H, U) => {
  const { D, X, A, G, S, src, fig, cap, cites } = H;
  const { shell, pieces, key, two, node, arr } = U;
  let s;

  D.deepOpener(
    [
      ['C1.G9', 'The control loop, seen from Linux', 'priority, measured lateness, settings of ros2_control'],
      ['C1.G10', 'A driver of your own for ros2_control', 'life of a driver, read and write, errors'],
      ['C1.G11', 'What DDS sends on the network', 'repairing losses, two steps of the search, ports'],
      ['C1.G12', 'Zenoh on two computers', 'two routers, settings, differences to DDS'],
      ['C1.G13', 'Pieces, buffers and bursts', 'why a connection hangs, losses in groups'],
      ['C1.G14', 'How two clocks agree', 'four times, one difference, the largest error'],
      ['C1.G15', 'micro-ROS from inside', 'layers, start of the program, fixed memory'],
      ['C1.G16', 'A serial protocol that notices damage', 'eight bytes, checksum, finding the start again'],
      ['C1.G17', 'Container, launch test, pipeline', 'a box for a product, a test with real nodes'],
      ['C1.G18', 'MAVLink and PX4 in detail', 'the bytes of a heartbeat, axes, handing over'],
    ],
    `GO DEEPER (1 min)
For engineers and graduate students, and for the teacher. Items C1.G1 to C1.G8 are in part 1.

Click a line to jump. The violet button on the first slide of an item leads back to the main slide.`,
  );

  // ───────────── G9
  s = D.deep(
    'C1.G9',
    'Text left',
    'Who gets the processor next?',
    [
      'After these four slides you can judge how punctual a loop on Linux is, and which settings change it.',
      'Linux shares the processor among all threads. A thread that sleeps until 10 ms must first be chosen again.',
      'With the usual rule it waits its turn. With **SCHED_FIFO** and a priority from 1 to 99 it goes before all ordinary threads.',
      'Measured here: two empty loops at the same time, 100,000 rounds each. Only one asked for priority.',
    ],
    `WHO IS NEXT? (4 min)
READ THE PICTURE: every bar counts rounds. To the right they are later, each main step ten times. The scale of the height is logarithmic too, so that the 2 rounds at the end are visible.

The program is part2_loop_timing.cpp. Laptop with macOS, about 5 of 18 cores busy. The two loops ran as two processes at the same time.

NOT THE SAME AS ON LINUX: macOS has a different scheduler. There the program asks for a "time constraint" thread (THREAD_TIME_CONSTRAINT_POLICY), the kind that sound programs use. SCHED_FIFO is used only when the program is built on Linux, and we did not run it there. The direction of the effect is the same, the numbers belong only to this laptop.

Median 2.0 ms and 9 µs, worst 9.8 ms and 0.222 ms. Much of the 2 ms is on purpose: laptops collect wake-ups to save energy.

SCHED_FIFO is dangerous when the loop never sleeps: it can starve everything else. Linux therefore leaves by default 5% of the time to ordinary threads.`,
  );
  await fig(s, A + 'C1_part2_G9_priority.png', 'Two histograms of the lateness of 100,000 rounds: a normal thread between 0.02 and 10 milliseconds, usual 2.0, worst 9.8; a thread with priority mostly below 0.02, worst 0.222 milliseconds', {
    key: 'Priority made the worst case about **40 times smaller** here.',
    src: `Own measurement, laptop with macOS. Rules of Linux: ${cites('linux_sched')}`,
  });

  s = D.deep(
    'C1.G9',
    'Title only',
    'The settings of ros2_control',
    null,
    `SETTINGS (3 min)
These are parameters of the controller manager. Defaults for ROS 2 Lyrical, read in December 2026.

WITHOUT PERMISSION the priority is refused, and the program writes a warning and goes on without it. On Linux the user needs the right rtprio, for example in /etc/security/limits.conf. In our log on macOS: "Successful set up FIFO RT scheduling policy with priority 50".

lock_memory: a page of memory that was moved to the disk or never touched costs a page fault, that can be milliseconds. mlockall keeps all pages in the memory. Needs the right memlock.

cpu_affinity ties the loop to one core. It does not keep others away from this core. With isolated cores (isolcpus) fewer of them run there. Interrupts, threads of the kernel, page faults and the firmware can still disturb. So this makes disturbances fewer and guarantees no limit.

overruns.manage: true means that missed appointments are left out. With false the loop tries to catch up with shorter rounds.

In containers: --cap-add=sys_nice --ulimit rtprio=99 --ulimit memlock=-1.`,
  );
  D.table(
    s,
    [
      ['Parameter', 'Default', 'What it does'],
      ['**update_rate**', '100', 'rounds per second'],
      ['**thread_priority**', '50', 'priority of the loop with SCHED_FIFO. Needs a permission (rtprio)'],
      ['**lock_memory**', 'only with a real-time kernel', 'keeps all memory in the RAM, no waiting for the disk'],
      ['**cpu_affinity**', 'none', 'ties the loop to one core. Others can still run there'],
      ['**overruns.manage**', 'true', 'after a round that is too long, leave out missed appointments and warn'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 3.0, 6.13], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'Look at the **first lines of the log**. They say whether the priority was granted. Without it the robot also drives, only less punctually.', 0.6, 5.3, 12.13, 1.0, 18);
  src(s, `${cites('ros2control_cm_lyrical')}`);

  s = D.deep(
    'C1.G9',
    'Title only',
    'Measure it on your robot',
    null,
    `MEASURING (3 min)
1. THE LOOP ITSELF. The controller manager publishes statistics about its own rounds, on /controller_manager/statistics/full and in /diagnostics. In our run with mock wheels: mean 100.2 per second, smallest 90.8, largest 111.1. That means one round came after 11.0 ms and one after 9.0 ms.

2. THE COMPUTER WITHOUT ROS. cyclictest from the package rt-tests is the usual tool. Example: cyclictest --mlockall --priority=80 --interval=1000 --duration=1h. Look at the column Max. We did not run it, it needs Linux.

3. UNDER LOAD. Camera on, recording on, map running, Wi-Fi busy, and an hour long. An idle computer can be late too, for example when it saves energy, and it says little about the busy one.

4. REPORT: worst value, number of rounds, duration, load, kernel, computer. Without these the number cannot be compared.

A histogram shows more than one number: a second hump far to the right points to one certain cause, for example a job that runs every second.`,
  );
  H.rows(
    s,
    [
      ['The loop', '**/controller_manager/statistics/full** gives the rate of the rounds. Our run: 100.2 on average, from 90.8 to 111.1 per second.', X.A],
      ['The computer', '**cyclictest** on Linux measures without ROS 2. Look at the worst value.', X.S],
      ['The load', 'Camera, recording, map and radio at the same time, for at least an hour.', X.T],
      ['The report', 'Worst value, number of rounds, load, kernel, computer.', X.G],
    ],
    0.6,
    1.35,
    12.13,
    0.88,
    0.13,
    2.6,
    { f1: 19, f2: 17.5 },
  );
  key(s, 'Compare the worst value with the **time that you can lose**: at 100 rounds per second one round is 10 ms.', 0.6, 5.5, 12.13, 0.95, 19);
  src(s, 'Rate of the rounds: own measurement, mock wheels, laptop with macOS, not a real-time system');

  s = D.deep(
    'C1.G9',
    'Title only',
    'What a priority does not solve',
    null,
    `LIMITS (3 min)
WAITING FOR A LOCK. The loop wants a lock that a slow, ordinary thread holds. A third thread of middle priority keeps the slow one from running. So the most important thread waits for the least important one. This is priority inversion. It stopped the computer of Mars Pathfinder in 1997 again and again (D4.4). ros2_control avoids locks in the loop: values are handed over with try_lock, and if the lock is taken, the value is left out in this round.

THE KERNEL. In an ordinary kernel a driver can hold the processor. The real-time option PREEMPT_RT makes most of the kernel interruptible. It has been part of the normal Linux kernel since version 6.12 (November 2024) and must be switched on when the kernel is built.

THE HARDWARE. The firmware can stop all cores for its own work, the processor changes its speed, and a hot chip slows down.

Therefore the split of C1.6: what must never be late is on a chip with nothing else to do.`,
  );
  D.table(
    s,
    [
      ['Cause of lateness', 'Example', 'What helps'],
      ['**Waiting for a lock**', 'a slow thread holds what the loop needs', 'no locks in the loop, leave a value out'],
      ['**New memory, disk**', 'the first use of a page', 'reserve at the start, lock_memory'],
      ['**A driver in the kernel**', 'network or graphics', 'kernel with PREEMPT_RT'],
      ['**The machine itself**', 'saving energy, heat, firmware', 'settings of the machine, cooling, a chip'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.4, 4.4, 4.33], fs: 17.5, rowH: [0.5, 0.75, 0.75, 0.75, 0.75] },
  );
  key(s, 'PREEMPT_RT lowers the worst case. It does not prove a limit. **D4.4** explains the theory, and what a proof needs.', 0.6, 5.1, 12.13, 1.0, 19);
  src(s, `Priority inversion: ${cites('jones1997')}. PREEMPT_RT in the kernel: ${cites('linux612')}`);

  // ───────────── G10
  s = D.deep(
    'C1.G10',
    'Text left',
    'The life of a driver',
    [
      'These three slides show a driver that we built, loaded and ran. Its motor board is simulated, everything else is real.',
      'A driver is a C++ class. ros2_control calls its functions in a fixed order.',
      '**on_configure** opens the port. **on_activate** allows movement and starts with zero. From then on **read** and **write** are called in every round.',
      '**on_deactivate** must leave the wheels standing.',
    ],
    `STATES (3 min)
The states are those of a managed node (lifecycle) in ROS 2, see C1.G1.

The class inherits from hardware_interface::SystemInterface (several joints that belong together). For one joint there is ActuatorInterface, for a device that only measures SensorInterface.

on_init reads the parameters of the robot description, for example the name of the port. Do not open the port there: the program may load the class only to look at it.

Files: src/two_wheels.cpp, two_wheels.xml (says which class is in the library), package.xml, CMakeLists.txt. The build took 4.5 s.

TWO COMMON ERRORS
- The start value of the command is not set. A command is "nan" until a controller writes it. If you send this to a motor, anything can happen. Our write() replaces it by zero.
- on_activate moves an arm to a stored position. It should take the measured position as the first command.`,
  );
  await fig(s, A + 'C1_part2_G10_life.png', 'Diagram: a driver goes from unconfigured to inactive to active; an error in read leads back to unconfigured', {
    src: `Functions: ${cites('ros2control_hw')}. Own driver, ROS 2 Lyrical`,
  });

  s = D.deep(
    'C1.G10',
    'Text right',
    'Two functions do the work',
    [
      '**read** talks to the board and stores what was measured. **write** takes the orders of the controller.',
      'They run in the loop. The time for the answer of the board is part of the 10 ms.',
      'The class is registered by its last line. Its name then stands in the robot description.',
      'Test: 0.2 m/s with a turn of 0.5 rad/s gave 2.5 and 5.5 rad/s, as with the mock wheels.',
    ],
    `THE CODE (4 min)
Shortened from part2_two_wheels/src/two_wheels.cpp. set_state and get_command are functions of the base class. Their names: joint, slash, interface.

THE SERIAL PORT. At 115,200 bits per second 8 bytes there and 12 back need 1.7 ms, that is one sixth of the round, and a missing answer costs the whole timeout. Better: a thread of its own talks to the port, and read() takes the newest value without waiting. Since 2024 ros2_control can also run a slow driver in a thread of its own (parameter is_async).

The simulated board behaves like a small motor: it approaches the ordered speed with a time constant of 50 ms. After 50 ms it has reached 63% of the change, after 150 ms 95%. So the wheels do not jump to 5.5, they rise to it. For a real robot, take or write the driver of its own board.

ORDER: read, update, write. write() sends the result of this round, so the delay from measuring to acting is less than one round.`,
  );
  D.code(
    s,
    `Answer read(const Time &, const Duration &dt) override {
  if (!board_.exchange(dt.seconds()))
    return Answer::ERROR;       // no answer
  for (size_t i = 0; i < info_.joints.size(); i++)
    set_state(info_.joints[i].name + "/velocity",
              board_.speed[i]);
  return Answer::OK;
}
Answer write(const Time &, const Duration &) override {
  for (size_t i = 0; i < info_.joints.size(); i++) {
    double w = get_command<double>(
                   info_.joints[i].name + "/velocity");
    board_.wanted[i] = std::isfinite(w) ? w : 0.0;
  }
  return Answer::OK;
}
PLUGINLIB_EXPORT_CLASS(two_wheels::TwoWheels,
    hardware_interface::SystemInterface)`,
    0.6,
    1.35,
    7.1,
    5.0,
    14,
  );
  src(s, 'Shortened from an own driver, built and run with ROS 2 Lyrical', 0.6, 6.55, 7.1);

  s = D.deep(
    'C1.G10',
    'Title only',
    'When the board falls silent',
    null,
    `ERRORS (3 min)
We let the simulated board stop answering after 6 s. read() returned ERROR. Result in the list of ros2_control: the hardware is "unconfigured", both controllers are "inactive". No more messages on /joint_states.

THE IMPORTANT POINT: ros2_control can no longer reach the wheels in this state. It cannot send a zero through a broken cable. Whether they stand is decided by the board alone (C1.6).

BEFORE THE FIRST DRIVE, in this order. The robot stands on a block, wheels in the air, hands away from the wheels, the switch of the power within reach.
1. MOTOR POWER DISCONNECTED, AND CHECKED: a command does not move the wheels. An emergency stop is not enough. Only now turn each wheel forwards by hand once: does its position rise by 6.28?
2. Hands away. Connect the power. A command of 0.05 m/s: do both wheels turn forwards? A wrong sign is a common error.
3. Start the wheels. Stop the sender: do they stop after cmd_vel_timeout?
4. Start again. Pull the cable: do they stop?
5. Start again. End ros2_control with kill -9: do they stop?
Start the wheels again before each of the three. Wheels that already stand prove nothing. Before you put the cable back, stop the sender. Otherwise the wheels can start at once.

Fallback controllers: for each controller you can name another one that takes over when it fails. This helps when the controller fails, not when the hardware does.`,
  );
  D.table(
    s,
    [
      ['What fails', 'What we saw', 'Who stops the wheels'],
      ['**The sender of the commands**', 'controller stays active, orders 0 after 0.5 s', 'the drive controller'],
      ['**The motor board, or its cable**', 'driver “unconfigured”, controllers “inactive”', 'only the board itself'],
      ['**ros2_control itself**', 'no more bytes arrive at the board', 'only the board itself'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.83, 3.4], fs: 18, rowH: [0.5, 0.8, 0.8, 0.8] },
  );
  key(
    s,
    ['**Before the first drive, wheels in the air.** Motor power disconnected and checked: one turn by hand, 6.28 rad? Power on, hands away: right direction?', 'Then three tests: stop the sender, pull the cable, end the program. **Start the wheels again before each one.**'],
    0.6,
    4.55,
    12.13,
    1.6,
    19,
  );
  src(s, 'Rows 1 and 2: own tests with ROS 2 Lyrical and a simulated board. Row 3 follows from the design');

  // ───────────── G11
  s = D.deep(
    'C1.G11',
    'Text left',
    'How DDS repairs a loss',
    [
      'After these four slides you can read the traffic of DDS and know what each setting changes.',
      'Every message has a number. From time to time the writer says which numbers it has: the **heartbeat**.',
      'The reader answers with the numbers that it misses. The writer sends them again.',
      'Later messages wait in the reader, because the program gets them in order.',
      'Best effort uses none of this.',
    ],
    `THE REPAIR (4 min)
In the standard the answer is called ACKNACK: "acknowledge" for what has arrived, "not acknowledge" for what is missing.

WHERE DOES THE TIME GO? The gap is noticed at the next heartbeat. Cyclone DDS sends one about every 100 ms when delivered (HeartbeatInterval), and with the first repetition lost it takes another round. In our measurement with 20% loss the ages lie at about 100, 200, 300 ms and so on, up to 708. Fast DDS has other standard times and lets you set them for each writer.

HOW LONG DOES THE WRITER KEEP A MESSAGE? As long as its history allows (depth). When number 42 has left the history, the writer says so, and the reader goes on with 43. So a short queue limits the waiting (C1.G8).

For computer engineers: compare with TCP. There the receiver confirms everything and the sender keeps the time. Here the reader asks, and one writer can serve many readers.`,
  );
  await fig(s, A + 'C1_part2_G11_repair.png', 'Sequence diagram: a writer sends data 41, 42 and 43; 42 is lost; after a heartbeat the reader asks for 42, it is sent again, and the reader hands 42 and 43 to the program', {
    src: `Heartbeat about every 100 ms: ${cites('cyclone_config')}`,
  });

  s = D.deep(
    'C1.G11',
    'Title only',
    'The search has two steps',
    null,
    `TWO STEPS (3 min)
STEP 1, programs find programs (SPDP, simple participant discovery protocol). A small announcement by multicast to 239.255.0.1. At the start several times, then regularly. If it stays away for the lease duration, the program counts as gone. In Cyclone DDS this is 10 s when delivered.

This is why "ros2 node list" still shows a node for some seconds after its program has crashed.

STEP 2, writers find readers (SEDP, simple endpoint discovery protocol). Now directly between the two programs, reliable, not by multicast: a list of all topics with type and quality of service. So every pair of programs exchanges the full lists. This is the part that grows with the square.

After that both sides check the settings (C1.G8). Only then the data flow.

ONE PROGRAM, one participant: all nodes of one process share it. Ten nodes in one process search only once.

ros2 topic list is quick because of the ROS 2 daemon, a program in the background that has done the search already.`,
  );
  D.table(
    s,
    [
      ['', 'Step 1: who is there?', 'Step 2: who has what?'],
      ['**Between**', 'programs', 'the writers and readers of two programs'],
      ['**How**', 'a call to all (multicast), again and again', 'directly and reliable, once for each pair'],
      ['**Content**', 'address and name of the program', 'topic, type, quality of service'],
      ['**Grows with**', 'the number of programs', 'the number of **pairs** of programs'],
      ['**Fails when**', 'the network blocks calls to all', 'a firewall blocks the ports'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.13, 4.8, 5.2], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, 'A crashed program stays in the lists until its time is over, **10 s** in Cyclone DDS. Other settings are possible.', 0.6, 5.35, 12.13, 0.95, 18.5);
  src(s, `${cites('fastdds_discovery', 'cyclone_config')}`);

  s = D.deep(
    'C1.G11',
    'Title only',
    'The ports behind the domain ID',
    null,
    `PORTS (3 min)
Useful when you must open a firewall or read the traffic with Wireshark.

d is the domain ID, p the number of the participant on this computer, counted from 0. A participant is what DDS sees of a program: usually one for each process. Each new one takes the next free number. The first port of a number, 7400 + 250 d, is for the call to all.

WORKED EXAMPLE: d = 2, first program: 7400 + 500 + 10 = 7910 for the search and 7911 for the data. The call to all goes to 7900.

THE LIMIT: 250 ports for each number, 2 for each participant. From p = 120 on the ports run into those of the next number: d = 1, p = 120 gives 7650 + 10 + 240 = 7900, the first port of number 2. We calculated it. In a simulation with a hundred robots it can happen.

WHY 0 TO 101? The largest port is 65,535. Numbers up to 232 fit, the last one only for p = 0 to 62. But Linux gives ports from 32,768 on to other programs, as delivered. Numbers 0 to 100 stay below this for all 120 participants. Number 101 begins at 32,650, so only p = 0 to 53 stay below, that is 54 participants. The ROS 2 documentation names the same 54. macOS and Windows begin higher, at 49,152.

NOT ALWAYS THIS FORMULA: Cyclone DDS can also take any free ports for the search and the data (setting ParticipantIndex, value none). Look at the real ports before you open a firewall.

Zenoh does not use these ports. There the number is part of the name of each topic.`,
  );
  H.formula(s, 'C1_part2_eq_ports', '**d**: domain ID. **p**: number of the participant (program) on this computer, from 0.', 0.6, 1.35, 12.13, 1.15, { fs: 23, split: 7.6, size: 17 });
  D.table(
    s,
    [
      ['Domain ID', 'Call to all', 'First program', 'Second program'],
      ['**0**', '7400', '7410 and 7411', '7412 and 7413'],
      ['**1**', '7650', '7660 and 7661', '7662 and 7663'],
      ['**2**', '7900', '7910 and 7911', '7912 and 7913'],
      ['**42**', '17900', '17910 and 17911', '17912 and 17913'],
    ],
    { x: 0.6, y: 2.7, w: 12.13, colW: [2.4, 2.9, 3.4, 3.43], fs: 18, rowH: [0.48, 0.55, 0.55, 0.55, 0.55] },
  );
  key(s, 'Each number has 250 ports, two for each program. Numbers **0 to 100** stay below the ports that Linux gives to other programs. Number 101 does so only for its first 54.', 0.6, 5.55, 12.13, 0.95, 18);
  src(s, `${cites('ros2_docs_domain')}. Values calculated`);

  s = D.deep(
    'C1.G11',
    'Title only',
    'Fewer calls, without changing programs',
    null,
    `FEWER CALLS (3 min)
THREE RECIPES. Take one of them, in new terminals. They are not three lines of the same file.

1. ONLY THIS COMPUTER, in every terminal:
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
Set no list of addresses beside it: one address on one side is enough, and the two computers find each other again. With OFF the programs do not even find each other on one computer.

2. LAPTOP AND ROBOT in a network that blocks calls to all. On the laptop the address of the robot, on the robot the address of the laptop:
export ROS_STATIC_PEERS="192.168.8.2"
Several addresses are separated by semicolons.

3. DISCOVERY SERVER, only with Fast DDS. First start it on one computer and let it run. The variable alone starts nothing:
fastdds discovery -i 0 -l 192.168.8.2 -p 11811
Then in every other terminal, on both computers:
export ROS_DISCOVERY_SERVER="192.168.8.2:11811"
It is close to the router of Zenoh. "ros2 topic list" then shows too little, because an ordinary client hears only what it needs. The documentation has a file that makes the command line a super client.

FEWER PROGRAMS helps with each of them: several nodes in one process (composition) share one participant.

We ran recipe 1 in all our measurements. The others follow the documentation.

The variables of recipes 1 and 2 belong to ROS 2 and work with the DDS programs. rmw_zenoh does not use them (December 2026), it has settings of its own.

A TRAP: a value that is set in one terminal and not in the other. Then half of the nodes are missing. Put them into one file that every terminal loads.`,
  );
  pieces(
    s,
    [
      ['ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST', '**1** search only on this computer. Good for homework and tests', X.S],
      ['ROS_STATIC_PEERS="192.168.8.2"', '**2** laptop and robot: each one gets the address of the other', X.S],
      ['ROS_DISCOVERY_SERVER="192.168.8.2:11811"', '**3** a server collects the announcements (Fast DDS). Start it first', X.A],
      ['several nodes in one process', 'they search only once, C1.G4. Helps with 1, 2 and 3', X.T],
    ],
    0.6,
    1.35,
    12.13,
    0.88,
    0.14,
    5.6,
    { f1: 15, f2: 17 },
  );
  key(s, '**Take 1, 2 or 3, not all.** Write it into one file that every terminal loads. A value that is missing in one terminal hides half of the robot.', 0.6, 5.5, 12.13, 0.95, 18);
  src(s, `${cites('ros2_docs_range', 'ros2_docs_discserver')}`);

  // ───────────── G12
  s = D.deep(
    'C1.G12',
    'Text left',
    'Each computer has its router',
    [
      'After these three slides you can connect a laptop and a robot with Zenoh, and you know what is different.',
      'Programs on one computer find each other through their router and then talk directly.',
      'Between two computers the data pass through the two routers, over **one connection**.',
      'Only topics that have a reader on the other side cross the radio.',
    ],
    `TWO ROUTERS (3 min)
The connection between the routers is TCP by default. TCP repeats lost packets by itself. This is good for the search and for goals. For streams it can create waiting, as with reliable. Zenoh can use other transports (UDP, QUIC), set in the same file.

ONE CONNECTION also means: one address, one port (7447), one line in the firewall.

WHAT THE STUDY FOUND (Zhang and others, 2024): over Ethernet Cyclone DDS had the smaller delay, over Wi-Fi and 4G Zenoh was better. They joined ROS 2 and Zenoh with a bridge program. The middleware rmw_zenoh of today works without it, so the numbers do not carry over.

THE ROUTER LISTENS on all network connections of the computer in its standard setting. In a foreign network limit it to one address, or use TLS (E6).

NOT RUN: we had one computer. The picture and the settings follow the documentation of rmw_zenoh. On one computer we ran it for all measurements of C1.5.`,
  );
  await fig(s, A + 'C1_part2_G12_routers.png', 'Diagram: three programs on the robot and two on the laptop are introduced by the router of their computer; the two routers are joined by one connection over Wi-Fi', {
    key: 'One connection, one port, **no call to all**.',
    src: `${cites('rmw_zenoh', 'zhang2024zenoh')}. Not run on two computers`,
  });

  s = D.deep(
    'C1.G12',
    'Title only',
    'The settings for laptop and robot',
    null,
    `SETTINGS (3 min)
192.168.8.2 is the address of the robot in this example.

ON BOTH: the variable must be set in every terminal, also for the commands ros2 topic and rviz2. A forgotten terminal uses Fast DDS and sees nothing.

ON THE ROBOT: start the router first. Programs that start without a router wait for it and print a warning.

ON THE LAPTOP: its router gets the address of the other one. One direction is enough.

The override is applied after the configuration files. For a robot that stays in use, put the lines into a file and name it with ZENOH_ROUTER_CONFIG_URI.

CHECK: ros2 topic list on the laptop. Then ros2 topic hz /scan. Then switch the router of the robot off and on again, and look whether the topics return.

ros2 daemon stop after a change of the middleware: the background program was started with the old one.

Not run on two computers. The lines come from the documentation, December 2026.`,
  );
  shell(
    s,
    `# on both computers, in every terminal
$ export RMW_IMPLEMENTATION=rmw_zenoh_cpp

# robot, address 192.168.8.2
$ ros2 run rmw_zenoh_cpp rmw_zenohd

# laptop: its router connects to the router of the robot
$ export ZENOH_CONFIG_OVERRIDE='connect/endpoints=["tcp/192.168.8.2:7447"]'
$ ros2 run rmw_zenoh_cpp rmw_zenohd`,
    0.6,
    1.35,
    12.13,
    3.0,
    16,
  );
  H.rows(
    s,
    [
      ['Nothing in the list?', 'The variable is missing in one terminal, or the background program is old: **ros2 daemon stop**.', X.A],
      ['Still nothing?', 'Does **ping** work? Is port 7447 open? Is the domain ID the same?', X.S],
    ],
    0.6,
    4.55,
    12.13,
    0.82,
    0.12,
    3.0,
    { f1: 18, f2: 17 },
  );
  src(s, `${cites('rmw_zenoh')}. Not run on two computers`);

  s = D.deep(
    'C1.G12',
    'Title only',
    'What behaves differently',
    null,
    `DIFFERENCES (3 min)
MEASURED, best effort writer and reliable reader, 60 messages: Fast DDS 0 and a warning, Cyclone DDS 0 and a warning, Zenoh 60 and no warning. The design page of rmw_zenoh says that there are essentially no incompatible settings. Convenient, but a program that was developed with Zenoh can fall silent with DDS. Test with both if you give it away.

LARGE MESSAGES on one laptop, nothing tuned, 400 messages of 2.76 MB: Zenoh 400, median 4.0 ms, worst 10.1 ms; the two DDS programs 0. For 1 kB there is no difference that a robot would notice. One laptop with macOS, so this is a hint and no ranking.

DOMAIN ID: works with Zenoh too, as a part of the name. Two groups with one router in between stay apart.

DEADLINE AND LIVELINESS (C1.G8): look into the design page before you rely on them.

THE OTHER SIDE: DDS has been in industrial use for much longer, and more devices speak it.`,
  );
  D.table(
    s,
    [
      ['Question', 'Fast DDS, Cyclone DDS', 'Zenoh in ROS 2'],
      ['**Best effort writer, reliable reader**', '0 of 60 arrive, a warning', '60 of 60 arrive, no warning'],
      ['**2.76 MB on one laptop, not tuned**', '0 of 400', '400 of 400, usually 4 ms'],
      ['**1 kB on one laptop**', '4 ms and 0.8 ms', '0.8 ms'],
      ['**Range and static peers**', 'variables of ROS 2', 'settings of its own'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.73, 3.7, 3.7], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'Zenoh accepts pairs of settings that DDS refuses. **A program tested only with Zenoh can be silent with DDS.**', 0.6, 5.1, 12.13, 1.0, 19);
  src(s, `Own measurements, laptop with macOS, December 2026. Design: ${cites('rmw_zenoh')}`);

  // ───────────── G13
  s = D.deep(
    'C1.G13',
    'Text left',
    'Why a connection hangs for seconds',
    [
      'These three slides explain two effects that the simple calculation of C1.5 does not show, and the settings for them.',
      'Linux keeps the pieces of an unfinished packet and waits for the missing one, up to **30 s**.',
      'The memory for this has 4 MB. Large pictures with losses fill it with leftovers.',
      'Then new packets find no room, also those of undamaged pictures.',
    ],
    `THE FULL MEMORY (3 min)
This happens when the middleware sends large UDP packets (up to 64 kB) and leaves the cutting to the operating system (IP fragmentation). Cyclone DDS cuts into 1,344 bytes itself, but packs several into a UDP packet of up to 14,720 bytes by default, so IP fragmentation takes place there too.

CALCULATION, from the source code of Linux 6.12. The limit is 4 MB. Linux also counts its own notes about every piece, so an unfinished packet of 64 kB costs about 130 kB there. 4,194,304 / 129,736 = 32 packets.
A raw picture of 921,600 bytes becomes 15 packets: 14 full ones and a short one with the rest. Ten pictures per second are 150 packets. With a loss of 0.1% about 6 of them lose a piece every second, nearly always a full one. So the memory is full after about 5 s, and the entries stay 30 s.
The page of ROS 2 still names 256 kB, the value of older systems. Look at your own: sysctl net.ipv4.ipfrag_high_thresh net.ipv4.ipfrag_time.

THE SIGN: it works for some seconds, then nothing for half a minute, then again. On the sending side everything looks normal.

LOOK: nstat -az | grep Reasm shows the failed packets on Linux.

macOS and Windows have other limits. We did not measure this effect. It is described in the ROS 2 documentation, and the time until the memory is full is our calculation.`,
  );
  await fig(s, A + 'C1_part2_G13_buffer.png', 'Drawing: a memory of 4 megabytes is filled by 32 unfinished packets of 64 kilobytes, new packets find no place', {
    key: 'The sign: some seconds of data, then **half a minute of silence**.',
    src: `${cites('ros2_docs_tuning', 'linux_ipfrag')}. Calculated, not measured`,
  });

  s = D.deep(
    'C1.G13',
    'Text left',
    'Losses come in groups',
    [
      'The formula of C1.5 assumes that each piece is lost independently of the others.',
      'On a radio, losses come together: a door closes, a microwave oven starts, somebody walks through the beam.',
      'In our calculation long groups hit **fewer pictures**, with the same share of lost pieces on average.',
      'For a small message sent again and again, groups are worse: ten scans in a row are missing, one second without sight.',
    ],
    `BURSTS (3 min)
OUR CALCULATION uses the simplest model with two states (Gilbert): in the good state nothing is lost, in the bad state everything. The mean length of a bad phase is 1, 10 or 100 pieces, and the share of lost pieces is 1% on average.

Small picture, 45 pieces: whole in 63.3%, 94.7% and 98.6% of the cases. (The formula of C1.5 gives 63.6% for independent losses.)
Raw picture, 686 pieces, 0.1% loss: 50.3%, 93.3%, 99.2%.
A simulation of the same model confirms the values. After each lost piece the bad state ends with the chance 1 / mean length.

THE PICTURE: 22 pictures of 45 pieces are 990 pieces. The last 10 of the 1,000 do not fill a picture.

FOR THE LONG GROUPS HERE, 10 and 100 pieces on average, THE FORMULA IS TOO PESSIMISTIC. This is no general rule: with groups of length 1 it is a little too optimistic (63.6 instead of 63.3%), because two losses never come together. A real radio can behave differently: measure it. And the damage moves to another place: during a long bad phase everything is lost, also the scans and the commands. This is what the watchdog is for.

MEASURE both numbers of your radio: the share of losses and the longest gap. The numbers in a ping log show the gaps.`,
  );
  await fig(s, A + 'C1_part2_G13_bursts.png', 'Drawing: 10 of 1,000 pieces are lost; spread one by one they damage 9 of 22 small pictures, in one group they damage 1 of 22', {
    key: 'Report two numbers for a radio: **share of losses and longest gap**.',
  });

  s = D.deep(
    'C1.G13',
    'Title only',
    'Settings for large messages',
    null,
    `SETTINGS (3 min)
FIRST SEND LESS (C1.5). Settings come second.

ipfrag_time: after 3 s the leftovers are thrown away. The documentation of ROS 2 suggests this value. It counts for the whole computer.
ipfrag_high_thresh: more room for leftovers. Look first: sysctl net.ipv4.ipfrag_high_thresh net.ipv4.ipfrag_time.
rmem_max: the receiving buffer. A burst of 627 pieces arrives faster than a busy program reads it. The middleware must also ask for the larger buffer, in its own configuration.
These three lines need administrator rights and are gone after a restart. Put them into /etc/sysctl.d/.

SHARED MEMORY of Fast DDS on one computer: 512 kB when delivered in our installation. We tested around it: 400 kB: 40 of 40 arrive. 600 kB: 0 of 40. With a segment of 32 MB: 600 kB, 40 of 40. Raw pictures of 921,600 bytes we did not test with 32 MB. Test the size of your own camera. The setting is an XML file, named by FASTDDS_DEFAULT_PROFILES_FILE.

A CAMERA AND A NEURAL NETWORK on one computer: put both nodes into one process and switch on the direct way (C++, use_intra_process_comms(true) in the options of the node). Then the picture can be handed over without copying.`,
  );
  D.table(
    s,
    [
      ['Setting', 'When delivered', 'Effect'],
      ['**net.ipv4.ipfrag_time**', '30 s', '3 s: leftovers go away sooner'],
      ['**net.ipv4.ipfrag_high_thresh**', '4 MB (older systems: 256\u00a0kB)', 'more room for unfinished packets'],
      ['**net.core.rmem_max**', 'depends on the system', 'room for a burst that arrives faster than it is read'],
      ['**segment_size** (Fast DDS)', '512 kB', '32 MB: messages of 600 kB arrive on one computer'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 3.0, 4.73], fs: 18, rowH: [0.5, 0.7, 0.7, 0.7, 0.7] },
  );
  key(s, 'Tested here: messages of 600 kB with Fast DDS, 0 of 40 with the delivered memory, **40 of 40 with 32 MB**.', 0.6, 5.0, 12.13, 1.0, 19);
  src(s, `Rows 1 to 3 (Linux): ${cites('ros2_docs_tuning', 'linux_ipfrag')}. Row 4: own test on macOS`);

  // ───────────── G14
  s = D.deep(
    'C1.G14',
    'Text left',
    'Four times are enough',
    [
      'After these two slides you can calculate the difference of two clocks, and the largest error of the result.',
      'The robot asks a server for the time. The answer also needs time, so the robot cannot use it directly.',
      'Both sides note when a message leaves and when it arrives: t1 to t4.',
      'With the clock of the robot too slow, the way back seems to take less than nothing.',
    ],
    `FOUR TIMES (3 min)
This is the exchange of NTP, the network time protocol. PTP works in the same way, with hardware that takes the times directly at the cable (A3.6).

The numbers are an example. The clock of the server is 202 ms ahead of the robot. The way takes 10 ms in each direction, the server needs 1 ms.
t1 = 100.000 (robot), t2 = 100.212 (server: 100.010 + 0.202), t3 = 100.213 (server), t4 = 100.021 (robot).

Way there: t2 − t1 = 0.212 s. Way back: t4 − t3 = −0.192 s. One difference contains way plus clock error, the other one way minus clock error. So the clock error drops out of the sum, and the way drops out of the difference. The next slide does it.`,
  );
  await fig(s, A + 'C1_part2_G14_four_times.png', 'Diagram: the robot asks at 100.000, the question arrives at 100.212 on the clock of the server, the answer leaves at 100.213 and arrives at 100.021 on the clock of the robot', {
    src: `Exchange as in NTP: ${cites('rfc5905')}. Numbers: example`,
  });

  s = D.deep(
    'C1.G14',
    'Title only',
    'The difference, and how wrong it can be',
    null,
    `THE ERROR (3 min)
DERIVATION: let θ be the difference of the clocks and a, b the times of the two ways.
t2 = t1 + a + θ, t4 = t3 + b − θ.
(t2 − t1) + (t3 − t4) = a − b + 2θ. If a = b, half of it is θ. Otherwise the error is (a − b) / 2.
Because a and b are not negative and a + b = δ, the error is at most δ / 2. Here 10 ms.

SO A SHORT WAY IS A GOOD WAY. NTP sends many questions and takes the answer with the shortest travel. On our Wi-Fi the usual travel was 16 ms, so at most 8 ms of error. An answer that needed 400 ms is useless.

ON A ROBOT: at 1 m/s 10 ms are 1 cm. For scans this is enough. For cameras and lasers that must fit together at high speed use a cable, PTP or a common trigger signal (A3.6).

SETTING A CLOCK: never jump backwards while nodes are running. tf2 and recordings expect time that only grows. chrony lets the clock run a little faster or slower until it fits. Let it jump only at the start.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.2);
  D.eq(s, 'C1_part2_eq_offset', 0.85, 1.35, { fs: 22, w: 11.6, h: 1.2 });
  D.card(s, 0.6, 2.7, 12.13, 0.95);
  D.eq(s, 'C1_part2_eq_trip', 0.85, 2.7, { fs: 22, w: 11.6, h: 0.95 });
  H.rows(
    s,
    [
      ['θ: difference', 'The clock of the server is 0.202 s ahead. Right, if both ways take equally long.', X.T],
      ['δ: travel', 'Both ways together. If they are not equal, the error of θ is at most **half of δ, here 10 ms**.', X.A],
      ['On the robot', 'Ask often and use the answer with the shortest travel. Move the clock slowly, never let it jump back while nodes run.', X.S],
    ],
    0.6,
    3.85,
    12.13,
    0.78,
    0.11,
    2.6,
    { f1: 18, f2: 17 },
  );
  src(s, `Method: ${cites('rfc5905')}`);

  // ───────────── G15
  s = D.deep(
    'C1.G15',
    'Text left',
    'The layers on the chip',
    [
      'After these three slides you know which parts are on the chip, what the program must do at the start, and where its limits are.',
      '**rclc** offers node, timer and executor in C. It is not the same as rclcpp, but the ideas are.',
      'The **XRCE client** sends short orders: “create a writer”, “write this”.',
      'The **agent** keeps the DDS part. It has the memory that the chip lacks.',
    ],
    `LAYERS (3 min)
XRCE-DDS is a standard of the OMG for very small devices. The library is called Micro XRCE-DDS.

A small real-time operating system (FreeRTOS, Zephyr) may lie below, but it is not necessary.

rclc has an executor with a fixed order: the callbacks run in the order in which you added them. This makes the timing easier to calculate than in rclcpp (C1.G4). It can also be started by a trigger, for example "when both sensors have new data".

STATE OF DECEMBER 2026: the branch for ROS 2 Lyrical exists. The component of Espressif for the ESP32 (November 2026) speaks through an agent that has to be of the same ROS 2 version as the rest. An attempt without an agent (embeddedRTPS) is listed as not working at the moment.

PX4 uses the same client and agent with its own messages (C1.G18).`,
  );
  await fig(s, A + 'C1_part2_G15_parts.png', 'Diagram: on the chip your functions, rclc, the XRCE client and the serial line; on the robot computer the agent and the other nodes', {
    src: `${cites('belsare2023', 'espressif2026', 'microros_setup')}`,
  });

  s = D.deep(
    'C1.G15',
    'Text right',
    'The start of the program',
    [
      'The order is fixed: support, node, subscription, timer, executor.',
      'The executor gets the **exact number** of its members. Here 2. With one too few, the last one is refused.',
      'Look at every return value. On a chip there is no error text on a screen.',
      'With ROS 2 Lyrical the timer function has **three** arguments. Older examples have two and do not compile.',
    ],
    `THE START (4 min)
From part2_chip_node/chip_node.c. OK(...) is a small macro of ours that checks the return value. Built and run on a laptop with ROS 2 Lyrical, where rclc talks directly to the normal middleware. On a chip two things are different: the transport must be chosen first (serial line or Wi-Fi), and the agent must be there.

IF THE AGENT IS NOT THERE at the start, rclc_support_init fails. A robust program tries again in a loop, and it watches the connection while it runs (rmw_uros_ping_agent). When the agent is gone, it frees everything and begins again. The motors are stopped before that, and they stay stopped after the new connection until a person gives the order to start. Otherwise the robot drives off by itself when somebody puts the plug back in.

WE MEASURED the watchdog: 19 times the order "speed 0" came between 302 and 322 ms after the last command, on a laptop and without a motor. The timer looks every 20 ms.

THE THIRD ARGUMENT, user_data, came into rcl with a newer version. The compiler says "incompatible function pointer types". We met this error ourselves.`,
  );
  D.code(
    s,
    `OK(rclc_support_init(&support, 0, NULL, &memory))
OK(rclc_node_init_default(&node, "wheels", "", &support))

OK(rclc_subscription_init_best_effort(&sub, &node,
     ROSIDL_GET_MSG_TYPE_SUPPORT(
         geometry_msgs, msg, Twist), "cmd_vel"))
OK(rclc_timer_init_default2(&timer, &support,
     RCL_MS_TO_NS(20), on_timer, true))

OK(rclc_executor_init(&executor, &support.context,
     2, &memory))        // 1 subscription + 1 timer
OK(rclc_executor_add_subscription(&executor, &sub,
     &command, &on_command, ON_NEW_DATA))
OK(rclc_executor_add_timer(&executor, &timer))

rclc_executor_spin(&executor);`,
    0.6,
    1.35,
    7.1,
    4.95,
    14,
  );
  src(s, 'Own program, built and run on a laptop with ROS 2 Lyrical, not on a board', 0.6, 6.55, 7.1);

  s = D.deep(
    'C1.G15',
    'Title only',
    'Everything has a fixed size',
    null,
    `FIXED MEMORY (3 min)
On the chip nothing is allocated while the motor turns. The numbers are chosen when the program is built.

NUMBER OF PARTS: constants of the build, for example RMW_UXRCE_MAX_PUBLISHERS. In the component of Espressif they are set in the project file. When delivered: one node, two writers, two readers, one service, one client. The call to create a third writer fails.

TEXT AND LISTS: a message with a text or a list of variable length has no memory of its own in C. You must give it some before the first message arrives: data, size, capacity. If you forget it, the message is lost or the program crashes. Twist has only fixed fields, a good choice for a chip.

THE WATCHDOG of C1.6 runs in the same executor as the subscription. If a callback hangs, it does not run. For this case the hardware watchdog of the chip restarts it.

SIZE OF A MESSAGE: the largest one depends on the connection (serial or Wi-Fi), on the settings of the build and on the memory that is reserved for the queue. Look at your own board before you send a laser scan of 1.5 kB.

BEST EFFORT OR RELIABLE also exists between client and agent. Reliable needs memory on the chip for repetition, and it can block.

Choose messages with fixed fields for the chip, and let a node on Linux make the larger ones, for example /odom from two wheel counters.`,
  );
  D.table(
    s,
    [
      ['What is fixed', 'When delivered (ESP32)', 'What happens beyond it'],
      ['**Nodes, writers, readers**', '1, 2, 2', 'creating one more fails'],
      ['**Members of the executor**', 'the number that you give', 'adding one more fails'],
      ['**Texts and lists in a message**', 'no memory until you give it', 'the message is lost, or a crash'],
      ['**Queue between chip and agent**', 'depends on connection and settings', 'larger messages do not fit'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 3.9, 3.83], fs: 18, rowH: [0.5, 0.7, 0.7, 0.7, 0.7] },
  );
  key(s, 'Send **small messages with fixed fields** from the chip, two wheel counters for example. A node on Linux makes /odom from them.', 0.6, 5.0, 12.13, 1.05, 19);
  src(s, `${cites('espressif2026', 'belsare2023')}. Not run on a board`);

  // ───────────── G16
  s = D.deep(
    'C1.G16',
    'Text left',
    'Eight bytes for one command',
    [
      'These three slides build a small protocol for a serial cable and test it with damaged data.',
      'A **frame** begins with a fixed byte. Then come a running number, the two speeds and a checksum.',
      'Speeds travel as whole numbers: 300 mm/s and −500 mrad/s need two bytes each.',
      'A line of text, “V 0.300 -0.500” and the end of the line, needs 15 bytes, and nothing in it shows damage.',
    ],
    `THE FRAME (3 min)
The program is part2_serial_frame.py. The frame in the picture is its output.

WHOLE NUMBERS instead of floating point: 16 bits with a sign reach from −32,768 to 32,767, so ±32 m/s in steps of 1 mm/s. Enough for a mail robot.

LOW BYTE FIRST (little endian): 300 is 0x012C, on the cable 2C 01. The chip and the laptop usually agree, but write it down.

THE RUNNING NUMBER shows gaps: after 7 comes 8. A jump from 7 to 10 means that two frames were lost. It also shows a sender that repeats the same frame for ever, because it hangs.

TIME: at 115,200 bits per second and 10 bits per byte, 8 bytes need 0.69 ms, so 1,440 frames per second at most.

The same ideas are in MAVLink (C1.G18) and in most motor protocols.`,
  );
  await fig(s, A + 'C1_part2_G16_frame.png', 'Drawing: the eight bytes AA 07 2C 01 0C FE BE F5 with their meaning: start, number, speed 300 millimetres per second, turning rate minus 500, checksum', {
    src: 'Own protocol, part2_serial_frame.py',
  });

  s = D.deep(
    'C1.G16',
    'Title only',
    'Adding up is not enough',
    null,
    `CHECKSUMS (3 min)
A SIMPLE SUM adds all bytes. It finds every single damaged byte. But a + b = b + a: two swapped bytes give the same sum. We exchanged two bytes at random places in 297,038 frames, and the sum noticed none. The sum in the table has 8 bits. A sum with 16 bits misses 0, 297,038 and 415 of the same frames: better, but blind for swapped bytes too. More bits alone do not help much: the sum of five bytes has only 1,276 different values, 0 to 1,275, and those in the middle are the most frequent.

CRC (cyclic redundancy check) divides the message by a fixed polynomial and sends the remainder. The place of each byte counts. With a CRC of 16 bits about 1 of 65,536 random damages stays hidden, because it spreads the messages evenly over its values: of 300,000 frames with four random bytes we expect about 5, and we found 2.

GUARANTEES: a CRC-16 finds all damages that lie inside 16 bits in a row, and, with a good polynomial, all cases of up to a few wrong bits in short messages. Which polynomial is good for which length is the subject of the paper of Koopman and Chakravarty.

OUR POLYNOMIAL is the one of MAVLink (CRC-16/MCRF4XX, 0x1021 reflected).

NOT ENOUGH FOR SECURITY: a CRC finds accidents. An attacker calculates a fitting one. For that you need a signature with a key (E6).`,
  );
  D.table(
    s,
    [
      ['Damage', 'Frames tested', '8-bit sum misses', 'CRC-16 misses'],
      ['**One byte replaced**', '298,789', '0', '0'],
      ['**Two bytes exchanged**', '297,038', { t: '**297,038**', color: 'C73E1D' }, '0'],
      ['**Four bytes replaced**', '300,000', { t: '1,138', color: 'C73E1D' }, '2'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.13, 2.6, 2.8, 2.6], fs: 19, rowH: [0.55, 0.78, 0.78, 0.78] },
  );
  key(
    s,
    ['A **CRC** is a remainder of a division. The place of each byte counts, so swapped bytes are noticed.', 'It finds accidents. It does not stop an attacker, who can calculate a fitting one.'],
    0.6,
    4.5,
    12.13,
    1.4,
    19,
  );
  src(s, `Own test, part2_serial_frame.py. Choice of the polynomial: ${cites('koopman2004')}`);

  s = D.deep(
    'C1.G16',
    'Text right',
    'The reader must find the start again',
    [
      'A cable has no beginning and no end. The reader may be switched on in the middle of a frame.',
      'It drops bytes until it sees AA. When eight are there, it checks.',
      'If the checksum is wrong, it drops **one** byte and searches on. AA can also be a part of the data.',
      'Test: 20,000 frames, some damaged, some with a missing byte. 17,103 arrived undamaged. All of them were accepted, and **no wrong one**.',
    ],
    `FINDING THE START (4 min)
THE COMMON ERROR: after a wrong checksum all eight bytes are thrown away. Then the reader can stay out of step for a long time, because the true start may be among the eight.

OUR TEST: 10% of the frames got one damaged byte, 5% lost one byte. On average 0.9 × 0.95 × 20,000 = 17,100 frames stay undamaged. In this run there were 17,103, and the reader got every one of them. Each accepted command was compared with the one that had been sent.

ON THE CHIP the same code is written with a fixed array. put() is called for each byte, for example from the interrupt of the serial port, and never waits.

THE WATCHDOG belongs behind it: only a frame with a correct checksum resets the time (C1.6). Otherwise noise on the cable keeps the robot driving.

READY SOLUTIONS: COBS removes one byte value from the data, so the start is always clear. MAVLink and the serial transport of micro-ROS have all of this inside.`,
  );
  D.code(
    s,
    `def put(self, byte):
    self.buffer.append(byte)
    while self.buffer and self.buffer[0] != START:
        del self.buffer[0]        # look for the start
    if len(self.buffer) < 8:
        return None               # not complete yet
    body = bytes(self.buffer[1:6])
    crc, = unpack('<H', self.buffer[6:8])
    if crc16(body) != crc:
        del self.buffer[0]        # damaged: search on
        return None
    self.buffer.clear()
    number, v, w = unpack('<Bhh', body)
    return number, v / 1000, w / 1000`,
    0.6,
    1.35,
    7.1,
    4.4,
    14,
  );
  src(s, 'Own program, part2_serial_frame.py, run', 0.6, 6.55, 7.1);

  // ───────────── G17
  s = D.deep(
    'C1.G17',
    'Text right',
    'A box for a product',
    [
      'These four slides turn the recipe of C1.7 into something you can give away: small, repeatable, tested.',
      '**Two stages.** The first one builds with all tools. The second one gets only the result.',
      'The **digest** (sha256) names exactly one image. The word “lyrical” can mean another one next month.',
      'package.xml is copied first. The slow installation is repeated only when it changes.',
    ],
    `TWO STAGES (3 min)
Read from the top.
FROM ... AS build: the full image with compiler. The digest stands on the page of the image; the dots stand for 64 characters.
COPY package.xml first, install, then COPY the rest: Docker repeats a layer only if its input has changed.
--install-base puts the result into a place of its own.
Second FROM: the small image ros:lyrical-ros-core. rosdep with "exec" installs only what is needed for running.

USER: do not run as administrator. The robot user needs access to its devices, for example the group dialout for serial ports.

NOT RUN: Docker did not work on the computer on which we prepared this. The file follows the documentation of the official image. Build it before you teach it.

FIXED VERSIONS inside: apt installs the newest packages. For a real product use a snapshot of the package server, or keep the finished image and never build it again.

A LIST OF PARTS (SBOM) of the image is wanted by more and more customers: which version of which package is inside. Tools read it from the image. More in E6.`,
  );
  D.code(
    s,
    `FROM ros:lyrical@sha256:... AS build
WORKDIR /ws
COPY src/mail_robot/package.xml src/mail_robot/
RUN apt-get update && rosdep update && \\
    rosdep install --from-paths src -y
COPY src/ src/
RUN . /opt/ros/lyrical/setup.sh && \\
    colcon build --install-base /opt/mail

FROM ros:lyrical-ros-core@sha256:...
COPY --from=build /opt/mail /opt/mail
COPY src/mail_robot/package.xml /tmp/mail/
RUN apt-get update && \\
    apt-get install -y python3-rosdep && \\
    rosdep init && rosdep update && \\
    rosdep install --from-paths /tmp/mail -y -t exec
USER 1000
CMD ["bash", "-c", ". /opt/mail/setup.bash && \\
      ros2 launch mail_robot robot.launch.py"]`,
    0.6,
    1.35,
    7.1,
    5.1,
    14,
  );
  src(s, `Follows the page of the official image (${cites('docker_ros')}). Not built for this lecture`, 0.6, 6.55, 7.1);

  s = D.deep(
    'C1.G17',
    'Text right',
    'A test that starts the real node',
    [
      'The small tests of C1.7 do not see topics, settings and timers. A **launch test** starts the node and talks to it.',
      'Here it sends scans with 161 broken beams and a box at 0.5 m. The node must order zero at once.',
      'It waits until the reader **is there**. A fixed pause of one second would fail on a slow server.',
      'Ours has three tests: clear path, box, silence. **In each one the robot drives first**, or a zero would prove nothing.',
    ],
    `A LAUNCH TEST (4 min)
The file is part2_launch_test.py. It tests the safety node of C1.G1. Start: launch_test part2_launch_test.py.

drive() sends scans with a clear path and checks that the node orders 0.3 m/s. show() sends ten scans, ten per second, and returns every order with its time after the first scan. connected() asks whether both directions exist: a reader for the scans and a writer for the speeds.

WHY 161 BROKEN BEAMS? The node looks at the beams 160 to 199. With 161 broken ones the first of them is nan. This is the case of the puzzle, now with the real message and the real settings.

THE BOX: the first answer must come in less than 0.1 s, and all orders must be zero. Without this time limit the test would also be green when the node stops only because of silence.

THE THIRD TEST is silence: after the last scan the first zero must come between 0.3 and 0.5 s.

DOES THE TEST FIND THE ERROR? We put the one-line error of C1.7 back into the node. The box test failed, the other two passed. Do this with every new test.

ISOLATION: two tests at the same time must not hear each other, and no real robot may hear them. Each test gets a domain ID of its own. In ROS 2 the runner run_test_isolated.py or the action EnableRmwIsolation does this. We used a number of our own and LOCALHOST.

TIME: 7.5 s for all three. LAUNCH TESTS ARE SLOW and sometimes fail without a reason in the program. Have few of them, for what small tests cannot see.`,
  );
  D.code(
    s,
    `def generate_test_description():
    return LaunchDescription([
        ExecuteProcess(cmd=[sys.executable, NODE]),
        launch_testing.actions.ReadyToTest()])

class TestSafetyStop(unittest.TestCase):
    ...           # setUp waits until both are connected

    def test_box_behind_a_broken_beam(self):
        self.drive()                   # first it drives
        orders = self.show(0.5, broken=161)
        self.assertLess(orders[0][0], 0.1)     # at once
        self.assertEqual({v for _, v in orders}, {0.0})`,
    0.6,
    1.35,
    7.1,
    4.2,
    14,
  );
  shell(s, `$ launch_test part2_launch_test.py
+ Ran 3 tests in 7.548s   OK`, 0.6, 5.65, 7.1, 0.82, 14);
  src(s, `Own test, ROS 2 Lyrical. Method: ${cites('ros2_docs_testing')}`, 0.6, 6.55, 7.1);

  s = D.deep(
    'C1.G17',
    'Text right',
    'The file for the server',
    [
      'GitHub reads this file and does the work after every change (C1.7).',
      '**container** names the same base image as the recipe. The server builds and tests in the same ROS 2.',
      '**colcon test** runs the tests of all packages.',
      'The last line makes the result red when a test has failed. Without it a failed test can look green.',
      'Begin with one test and this file.',
    ],
    `THE PIPELINE (3 min)
on: at every push and every pull request.
timeout-minutes: a hanging simulation must not run for hours.
actions/checkout: gets the code. Version 7 in December 2026.
shell: bash, because the setup file of ROS 2 for bash is used.

A TRAP: "colcon test" gives back success also when tests failed. Only "colcon test-result" gives the error code.

EVERY COMMAND HAS ITS OWN LINE. GitHub stops at the first line that fails. With "colcon build && colcon test" in one line a failed build does not stop it.

LOOK AT THE NUMBER OF TESTS in the last line of the output. "0 tests, 0 failures" is green too.

NOT THE SAME AS THE PRODUCT: this job tests the source code in the base image. The finished box of the slides before is another image; build it in a second job and start it once.

NOT RUN on GitHub. We checked that the file is valid YAML. The commands are those of the documentation.

GitLab, Jenkins and others work in the same way with other words.

MORE STEPS for a robot project: a replay of recordings (C1.G7), a simulation without a screen, building the container and storing it.

FOR FINAL PROJECTS this file is a good requirement: a project with a green tick is easier to mark and easier to continue.`,
  );
  D.code(
    s,
    `name: tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    container: ros:lyrical
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v7
        with: { path: src/mail_robot }
      - run: |
          apt-get update && rosdep update
          rosdep install --from-paths src -y
      - shell: bash
        run: |
          . /opt/ros/lyrical/setup.bash
          colcon build
          colcon test
          colcon test-result --verbose`,
    0.6,
    1.35,
    7.1,
    5.0,
    14,
  );
  src(s, `Parts: ${cites('actions_checkout')}, official image of ROS (${cites('docker_ros')}). Not run on GitHub`, 0.6, 6.55, 7.1);

  s = D.deep(
    'C1.G17',
    'Title only',
    'A test that sometimes fails',
    null,
    `FLAKY TESTS (3 min)
A test that is green in 19 of 20 runs is called flaky. Teams that press "again" get used to red, and then a real error passes.

HOW OFTEN MUST YOU RUN IT? If a test fails with a chance of 5%, 20 green runs in a row happen with 0.95 to the power of 20 = 36%. 59 green runs in a row happen with only 4.8% (0.95 to the power of 59). Then the upper bound for the chance is about 5%, at a confidence level of 95%. CONDITIONS: the number 59 was fixed before the start, the runs are independent, and nothing was changed between them. Rule of thumb: three divided by the chance, 3 / 0.05 = 60.

CAUSES
Fixed pauses: replace them by waiting for a condition with a time limit.
Tests hear each other: a domain ID for each.
The first messages are lost, because writer and reader have not found each other yet: wait for the number of readers.
Chance in the test itself: fix the seed, and print it.
A real error of timing in the node: this is the valuable case. Run it 100 times under load, record it, find it.

In the exercise of this lecture you saw the same thing: one success at 20% loss said little, 200 runs said more.`,
  );
  D.table(
    s,
    [
      ['Cause', 'Sign', 'What helps'],
      ['**A fixed pause**', 'fails on a slow computer', 'wait for a condition, with a time limit'],
      ['**Tests hear each other**', 'fails only when several run', 'an own domain ID for each test'],
      ['**The first message is lost**', 'fails at the start', 'wait until the reader is there'],
      ['**Chance**', 'fails now and then', 'fix the random numbers, print them'],
      ['**A real timing error**', 'fails under load', 'repair the node. The robot has it too'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.8, 3.9, 4.43], fs: 18, rowH: [0.5, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  key(s, 'After **59 green runs** in a row, planned before and independent, the upper bound for its failures is about 5%, at 95% confidence.', 0.6, 5.35, 12.13, 0.95, 19);
  src(s, 'Calculation: 0.95 to the power of 59 is 4.8%');

  // ───────────── G18
  s = D.deep(
    'C1.G18',
    'Text left',
    'A heartbeat, byte by byte',
    [
      'After these three slides you can read a MAVLink packet, convert the axes of PX4, and hand over the control safely.',
      'The packet in the picture is complete. We built it by hand and with the library pymavlink, and both are equal.',
      'The checksum includes one more byte, calculated from the definition of the message. This byte is never sent.',
      'So a partner with another definition of the message is usually noticed.',
    ],
    `THE PACKET (4 min)
READ IT: FD starts MAVLink 2. 09 is the length of the content. Two bytes of flags, the running number, system 1, component 1, three bytes for the kind of message (0 = heartbeat).
CONTENT, 9 bytes: custom mode (4 bytes, 00 00 04 03: main mode 4 = automatic, sub mode 3 = hold, in the counting of PX4), type 2 = quadrotor, autopilot 0C = 12 = PX4, base mode 81 = 129, that is "armed" (128) and a flag, status 4 = active, version 3.
"Active" does not say that it is in the air. The larger fields come first in the packet, therefore the order is not that of the definition.

THE HIDDEN BYTE is called CRC_EXTRA, 50 for the heartbeat.

SIZE: at least 12 bytes, at most 267, with a signature of 13 bytes at most 280. Zeros at the end of the content are left out (not here, because the last byte is a 3).

SPEED: see the formula. A real connection carries position, attitude and battery too, usually a few dozen packets per second.

Two components of our drone may have the same system number and different component numbers.`,
  );
  await fig(s, A + 'C1_part2_G18_packet.png', 'Drawing: the 21 bytes of a MAVLink 2 heartbeat, coloured by meaning: head, sender, kind of message, content and checksum', {});
  D.card(s, 5.7, 5.32, 7.03, 1.12);
  D.eq(s, 'C1_part2_eq_mav', 5.85, 5.32, { fs: 18, w: 6.75, h: 1.12 });
  src(s, `Format: ${cites('mavlink_serial')}. Bytes: own calculation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C1.G18',
    'Text left',
    'Two worlds, two sets of axes',
    [
      'ROS 2 counts x to the east, y to the north, z up. PX4 counts x to the north, y to the east, z **down**.',
      'For the world: swap x and y, and change the sign of z.',
      'On the body x points forward in both. y and z change their sign.',
      'Topics of PX4 always use its own axes, also when you see them in ROS 2.',
    ],
    `AXES (3 min)
ROS 2: world ENU (east, north, up), body FLU (forward, left, up).
PX4: world NED (north, east, down), body FRD (forward, right, down).

EXAMPLE: "2 m above the start, 5 m to the north" is (0, 5, 2) in ROS 2 and (5, 0, −2) in PX4.

DIRECTION: ROS 2 counts yaw from the east, to the left. PX4 counts from the north, to the right. So yaw(PX4) = 90° − yaw(ROS 2). Facing east: 0° in ROS 2, 90° in PX4.

For attitudes use quaternions and the ready functions (px4_ros_com, frame_transforms), not three angles by hand.

TEST ON THE GROUND WITHOUT PROPELLERS. First disconnect the battery and take the propellers off. Then connect the battery again, and do not arm the motors. Only now lift the drone by hand by 0.5 m. In the raw topic of PX4 (/fmu/out/...) z FALLS by 0.5, after your conversion it must RISE by 0.5. Turn its nose to the left: the raw yaw falls, after the conversion it must rise.

A2 has the theory of frames. A sign error here does not give an error message.`,
  );
  await fig(s, A + 'C1_part2_G18_frames.png', 'Drawing: the axes of ROS 2 with z up and those of PX4 with z down; climbing 2 metres is plus 2 in ROS 2 and minus 2 in PX4', {
    key: '“2 m up” is z = −2 for PX4. **With the wrong sign the goal lies 2 m under the ground.**',
    src: `${cites('px4_ros2')}`,
  });

  s = D.deep(
    'C1.G18',
    'Title only',
    'Handing over the control, and taking it back',
    null,
    `OFFBOARD MODE (4 min)
"Offboard" is the mode in which PX4 follows a computer. All parameters here: PX4 version 1.18, read in December 2026.

BEFORE: the stream of signs of life (OffboardControlMode in ROS 2, or MAVLink setpoints) must already run. Otherwise PX4 refuses the change.
DURING: the sign says which kind of order is valid: position, speed, acceleration. With ROS 2 the order itself comes in a second message. PX4 WATCHES ONLY THE SIGN. If the orders stop and the sign goes on, there is no failsafe. So send the sign from the program that calculates the orders, and only after a new order.

THE END: no sign for longer than COM_OF_LOSS_T, 1.0 s as delivered. Then COM_OBL_RC_ACT decides: 0 position mode (as delivered, for a pilot at the sticks), 3 return, 4 land, 5 hold, 7 stops the motors. "Return" needs a position from satellites.
WITHOUT A REMOTE CONTROL the position mode is impossible. What comes then? The release notes of 1.18 say: hold. The program of 1.18.0 (failsafe.h) takes the action for a lost remote control, NAV_RCL_ACT, as delivered: return. Do not trust either: set 3, 4 or 5 yourself and test it.

THE PILOT, way 1: a quick stick movement. MAN_OVERRIDE_SPD = 1 as delivered: half of the way in about 0.5 s changes to the position mode (altitude mode without a position). Only the speed of the stick counts. A stick that is pushed far and held still does nothing. Only for drones with several rotors. -1 switches it off; whoever had switched the old parameter COM_RC_OVERRIDE off keeps it off after the update.
Way 2: the mode switch of the remote control, if it is set up. All other stick movements are ignored in this mode.
AFTER A FAILSAFE HAS STARTED PX4 holds for COM_FAIL_ACT_T, 5 s as delivered. In this time the sticks do not take over, the mode switch does.
THE KILL SWITCH stops all motors, and the drone falls. If it is switched back within 5 s, the motors start again (PX4 Guide, safety).

THE ORDER OF THE TESTS: (1) Simulator: PX4 runs completely on a laptop (SITL) with Gazebo. Stop the program in flight. Stop only the orders. Take over with the stick and with the switch. (2) The real drone, propellers off. (3) An open place without people, an experienced pilot at the remote control. Test the takeover before every flight.

VERSIONS: the guide of PX4 v1.18 recommends an older ROS 2 (Humble) on Ubuntu 22.04. For Lyrical a newer agent and a build option are needed. Check the page before you install.

NOT RUN: these slides follow the documentation.`,
  );
  H.rows(
    s,
    [
      ['1  Before', 'The sign of life is already running. Without it PX4 refuses the change.', X.S],
      ['2  Hand over', 'The mode changes to “offboard”. PX4 follows your positions or speeds.', X.T],
      ['3  During', 'The sign goes on, sent by the program that calculates the orders.', X.T],
      ['4  Silence', 'After a time limit PX4 holds, lands or returns. Choose it yourself.', X.A],
      ['5  The pilot', 'Takes over with a quick stick movement or the mode switch, as you have set it.', X.OK],
    ],
    0.6,
    1.35,
    12.13,
    0.76,
    0.1,
    2.5,
    { f1: 19, f2: 17.5 },
  );
  key(s, 'Test the loss and the takeover: **1** in the simulator, **2** without propellers, **3** in a safe place with an experienced pilot.', 0.6, 5.75, 12.13, 0.72, 18);
  src(s, `PX4 v1.18: ${cites('px4_offboard', 'px4_release', 'px4_commander')}. Not run`);
};
