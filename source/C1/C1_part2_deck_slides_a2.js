// C1 part 2: topic C1.5
module.exports = async (H, U) => {
  const { D, X, A, G, S, md, src, opener, fig, cap, cites } = H;
  const { shell, pieces, key, cases, two, node, pill, arr } = U;
  let s;

  // ════════════════ C1.5
  D.section('C1.5 DDS, Zenoh, several machines', 'C1.5');

  s = opener(
    'C1.5',
    'Hello, who is there?',
    ['You switch on a laptop next to the robot, and its topics appear by themselves. No address was typed in. How does this work, and why does it sometimes fail?'],
    `About ${U.MIN.T5} minutes`,
    `Transition slide (1 min).
The rings are calls into the network: "I am here, and I have these topics." The dots are data.

Ask those who had a course in computer networks: "How can a program reach all computers in a network without knowing their addresses?" Broadcast or multicast. This is what happens here.

Ask: "What does the administrator of a university network think about it?" Often such calls are blocked. This is one reason why a first try in the Wi-Fi of a university can fail.

A good place for a break is before this slide.`,
  );
  await D.fit(s, G + 'C1_part2_slide12_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: two robots and a laptop send rings of search messages and exchange data');

  s = D.slide(
    'Text left',
    'ROS 2 leaves the transport to others',
    [
      'ROS 2 did not write its own network program. It uses finished ones, called **middleware**.',
      'The usual kind is **DDS**, an industrial standard for publishing and subscribing. **Fast DDS** is the default, **Cyclone DDS** is another.',
      '**Zenoh** is newer and has a different design. We compare them soon.',
      'One line before the start selects it. Your programs stay the same.',
      'Use the same one on all computers of a robot.',
    ],
    `THE MIDDLEWARE (3 min)
DDS means Data Distribution Service. It is a standard of the Object Management Group (OMG) and is used outside robotics too. The settings best effort and reliable from part 1 come from it.

Fast DDS is the default in ROS 2 Lyrical (December 2026). The first terminal line shows how to ask. Both lines were run.

WHY MORE THAN ONE? Different strengths, and a way out: when one has a bug that hits you, you select another and go on.

For computer engineers: the thin layer between ROS 2 and these programs is called rmw, "ROS middleware interface". It is the same idea as the plug in ros2_control: where something may change, define an interface.

Can two different ones talk to each other? DDS is also a standard on the wire, so Fast DDS and Cyclone DDS often can. The documentation advises against relying on it. Zenoh and DDS cannot without a bridge.

Some robots speak DDS without ROS. Unitree's robots use Cyclone DDS inside, and ROS 2 can read their messages.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.6);
    node(s, 'your node', '', 5.95, 1.55, 6.53, 0.5, X.T, { fs: 17 });
    node(s, 'ROS 2 library', 'rclpy for Python, rclcpp for C++', 5.95, 2.2, 6.53, 0.68, X.S, { fs: 17, fs2: 14 });
    node(s, 'the plug', '', 5.95, 3.03, 6.53, 0.42, X.INK, { fs: 16 });
    [
      ['Fast DDS', 'default', X.A],
      ['Cyclone DDS', '', X.G],
      ['Zenoh', '', X.OK],
    ].forEach((r, i) => node(s, r[0], r[1], 5.95 + i * 2.22, 3.6, 2.09, 0.62, r[2], { fs: 16, fs2: 14 }));
    node(s, 'memory of the computer, cable or Wi-Fi', '', 5.95, 4.35, 6.53, 0.45, X.G, { fs: 15 });
  }
  shell(
    s,
    `$ ros2 doctor --report | grep middleware
middleware name    : rmw_fastrtps_cpp

$ export RMW_IMPLEMENTATION=rmw_zenoh_cpp`,
    5.7,
    5.1,
    7.03,
    1.35,
    14,
  );
  src(s, `${cites('ros2_docs_middleware', 'unitree_ros2')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'How do programs find each other?',
    [
      'A new program does not know who else is there. The search is called **discovery**.',
      'With **DDS** it sends one packet to all who listen (**multicast**): “I am here”. The others answer with their topics.',
      'With **Zenoh**, ROS 2 uses a small helper program, the **router**. Every program asks it for the others.',
      'After the introduction, programs on one computer send their data directly to each other in both cases.',
    ],
    `DISCOVERY (4 min)
CLASSROOM DEMONSTRATION: five students stand up, and everybody shakes hands with everybody. Count the handshakes: 10. Now all go to a sixth student at a "front desk" who writes down names and tells them to the others: 5 visits. Then they can shake hands with those they need.

MULTICAST: one packet, and every computer that has registered for this address gets it. Here these are the computers on which ROS 2 with DDS runs. We call it "a call to all" from now on. It needs no central program and no configuration.

THE ROUTER is also a weak point. Ask: "What happens when it stops?" Programs on one computer that already know each other go on. New ones find nobody until it runs again. The router is started with "ros2 run rmw_zenoh_cpp rmw_zenohd".

Between two computers, the two routers are connected, and the data pass through them. C1.G12 shows it.

DDS has something similar if you want it: a discovery server and lists of addresses. C1.G11 shows what DDS sends in detail.`,
  );
  await fig(s, G + 'C1_part2_topic5_discovery.gif', 'Animation in two parts: with DDS six programs call to all; with Zenoh six programs ask one router; afterwards the programs in both parts are connected directly', {
    key: 'A call to everybody needs no helper. A helper needs **far fewer calls**.',
    src: `Design: ${cites('fastdds_discovery', 'rmw_zenoh')}`,
  });
  D.deeper(s, 'C1.G11', 'What DDS sends');

  s = D.slide(
    'Text left',
    'Twice as many programs, three times the packets',
    [
      'We started 2, 4, 8 and 16 small programs with DDS on one computer and counted packets.',
      'Every program introduces itself to every other one. With 4 programs there are 6 **pairs**, with 16 there are 120.',
      'Each doubling gave about **three times** as many packets.',
      'On one computer this is no problem: all had found each other in 0.7 s. In a weak radio network with several robots it can be.',
    ],
    `COUNTING PACKETS (3 min)
MEASURED: ROS 2 Lyrical with the default Fast DDS, all programs on one laptop, first 12 seconds after the start. We counted all UDP packets that the computer sent and took away those of an idle computer (287 in the same time). Each program had one writer and one reader.

2 programs: 610. 4: 1,800. 8: 5,700. 16: 16,200. All programs had seen all others after 0.4 to 0.7 s.

PAIRS: n (n − 1) / 2. For 16 programs 16 × 15 / 2 = 120.

Ask: "Why does the number not grow as fast as the pairs?" A part of the packets belongs to each program alone, for example its regular call. For large numbers the pairs win.

THE CONSEQUENCE IN PRACTICE: 30 students with 10 programs each in one network are 300 programs. Give each group its own number. This comes in a few slides.

Several nodes in one process share one participant, so they count as one here.`,
  );
  await fig(s, A + 'C1_part2_topic5_datagrams.png', 'Bar chart: packets in the first 12 seconds for 2, 4, 8 and 16 programs: 610, 1,800, 5,700 and 16,200', {
    key: 'The number of **pairs** grows much faster than the number of programs.',
    src: `Own measurement on one computer, December 2026. Why it grows: ${cites('ros2_docs_discserver')}`,
  });

  s = D.slide(
    'Text left',
    'Wi-Fi carries a call to all badly',
    [
      'When a Wi-Fi packet goes to **one** computer, the receiver confirms it. Without an answer it is sent again.',
      'A call to **all** (multicast) has no confirmation. If a packet is lost, the sender does not learn it.',
      'It is also sent at a low speed, so that the farthest computer can hear it. That takes air time from all others.',
      'Many networks of universities and companies block such calls. Then two programs sit side by side and never meet.',
    ],
    `MULTICAST ON WI-FI (4 min)
This is the most common reason for "at home it works, in the university it does not".

THE SOURCE is a document of the engineers who maintain the rules of the internet, RFC 9119. It says: multicast frames in Wi-Fi are not acknowledged, they are sent at a low basic rate, and a loss of 5% or more is not unusual.

HOW DO YOU PROVE IT? On one computer "ros2 multicast receive", on the other "ros2 multicast send". Do it in both directions, and send a normal ping too. If ping works and the call does not arrive, the network or a firewall on one of the computers stops it. One failed try is a hint, no proof. Then connect both computers to the hotspot of a phone. If it works there, look for the reason in the first network.

WHAT CAN YOU DO?
- a small router of your own that belongs to the robot,
- write the address of the other computer into a list (ROS_STATIC_PEERS, for DDS),
- Zenoh, which does not use the call to all in ROS 2,
- a discovery server.

Ask: "Why does the farthest computer decide the speed?" As in a lecture hall: if everybody must understand, you speak slowly and clearly.`,
  );
  await fig(s, G + 'C1_part2_topic5_call_to_all.gif', 'Animation: on the left a packet to one robot is lost, sent again and confirmed; on the right a call to three devices reaches two of them, and the third one does not know that it missed something', {
    key: 'The search needs these calls. **It fails first when the radio is weak.**',
    src: `${cites('rfc9119', 'ros2_docs_discserver')}`,
  });

  s = D.slide(
    'Title only',
    'DDS or Zenoh?',
    null,
    `COMPARISON (3 min)
State of December 2026. In ROS 2 Lyrical, Fast DDS is the default, and Zenoh is fully supported.

ADVICE FOR STUDENTS
- One computer, or a cable: leave the default.
- Laptop and robot over Wi-Fi: try Zenoh, or a router of your own.
- A robot that you bought: use what the manufacturer uses.

WHAT RESEARCH SAYS: a group in Finland compared them between computers (Zhang and others, 2024). Over a cable Cyclone DDS was better, over Wi-Fi and a mobile phone network Zenoh was better. In their tests ROS 2 itself always used DDS, and a bridge program passed the messages on to Zenoh. The Zenoh middleware of today's ROS 2 works without this bridge, so the numbers do not carry over. Measure your own case.

Ask: "Your project works at home. In the university the laptop does not see the robot. What do you suspect first?" The call to all is blocked, by the network or by a firewall.

One warning: Zenoh lets a best effort writer talk to a reliable reader. DDS refuses this pair with a warning (C1.G8). A program that was tested only with Zenoh can fall silent with DDS. We measured it: Zenoh 60 of 60 messages, both DDS programs 0 of 60.`,
  );
  D.table(
    s,
    [
      ['', 'DDS', 'Zenoh in ROS 2'],
      ['**In use by default**', 'yes (Fast DDS)', 'no, one more package and one setting'],
      ['**How do programs meet?**', 'a call to all who listen', 'they ask a router'],
      ['**Extra program**', 'none', 'a router on each computer'],
      ['**Two computers, cable**', 'works by itself', 'write one address into a file'],
      ['**Wi-Fi of a university**', 'often blocked', 'needs no call to all'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.33, 4.2, 4.6], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'In one study Cyclone DDS was better over a cable, and Zenoh, joined by a bridge program, over Wi-Fi. **Measure in your own building.**', 0.6, 5.25, 12.13, 0.95, 19);
  src(s, `${cites('ros2_docs_middleware', 'rmw_zenoh', 'zhang2024zenoh')}`);
  D.deeper(s, 'C1.G12', 'Zenoh on two computers');

  s = D.slide(
    'Text left',
    'Thirty students, one room',
    [
      'Three groups start the same exercise. All publish **/cmd_vel** in the same network. Whose robot drives?',
      'Every robot hears every laptop.',
      'The **domain ID** separates them. It is a number, and programs with different numbers do not hear each other.',
      'Set it in every terminal and on the robot. The default is **0, for everybody**.',
      'For homework, keep your programs inside your own computer.',
    ],
    `KEEPING GROUPS APART (3 min)
Do this before the first laboratory with several groups, also in simulation.

THE NUMBER: take one from 1 to 100. The default is 0, so everybody who does nothing is in the same group. The ROS 2 documentation says 0 to 101. C1.G11 has the reason, and a limit for number 101. Write the line into the start file of the shell (.bashrc). With DDS the number chooses the network ports. With Zenoh it is a part of the name of each topic.

THE SECOND SETTING, ROS_AUTOMATIC_DISCOVERY_RANGE, belongs to DDS: SUBNET (the whole local network, the default), LOCALHOST (search only on this computer), OFF. LOCALHOST is no lock: a program on another computer that knows the address of yours can still connect. Older tutorials use ROS_LOCALHOST_ONLY=1, which is outdated. For Zenoh the router decides, and it does not call into the network by itself.

NAMESPACES from part 1 are something else: they separate names inside one group, /robot1/scan and /robot2/scan. Two robots that work together: namespaces. Two groups that have nothing to do with each other: numbers.

Ask: "Your robot suddenly drives, and you have not touched the keyboard. What do you do?" First nobody goes near it, and somebody stops it. Then check the number, and who else is in the room.

NOT MEASURED: that groups with different numbers do not hear each other is from the documentation. Try it before you trust it: "ros2 topic list" with your number, while another group publishes.`,
  );
  [
    ['Group 1', 1, X.S],
    ['Group 2', 2, X.T],
    ['Group 3', 3, X.A],
  ].forEach((r, i) => {
    const x = 5.7 + i * 2.39;
    D.card(s, x, 1.35, 2.25, 2.75);
    D.txt(s, r[0], { x, y: 1.45, w: 2.25, h: 0.35, fontSize: 17, bold: true, color: r[2], align: 'center' });
    node(s, 'laptop', '', x + 0.4, 1.95, 1.45, 0.45, r[2], { fs: 15 });
    arr(s, x + 1.125, 2.42, x + 1.125, 3.03, r[2]);
    node(s, 'robot', '', x + 0.4, 3.05, 1.45, 0.45, X.INK, { fs: 15 });
    D.txt(s, 'number ' + r[1], { x, y: 3.6, w: 2.25, h: 0.35, fontSize: 16, bold: true, align: 'center' });
  });
  shell(s, `$ export ROS_DOMAIN_ID=2
$ export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, 5.7, 4.25, 7.03, 0.85, 14);
  D.txt(s, 'First line: the number of your group, 1 to 100. Second line: search only on this computer (DDS). It is no lock.', { x: 5.7, y: 5.2, w: 7.03, h: 0.6, fontSize: 16 });
  src(s, `${cites('ros2_docs_domain', 'ros2_docs_range')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C1.G11', 'Ports behind the number');

  s = D.slide(
    'Text left',
    'The number of a group is not a lock',
    [
      'Everybody can type any number. Whoever is in the same network can listen to the robot and can also send it speeds.',
      'ROS 2 can encrypt messages and check who sends them. This must be **switched on**, and most tutorials leave it off.',
      'In 2017 and 2018 researchers searched the internet and found more than 100 open computers with ROS\u00a01.',
      'Until lecture E6, keep one rule: **a robot belongs in a network of its own.**',
    ],
    `NO LOCK (2 min)
Keep this short. Security has its own lecture, E6. Part 1 of C1 showed the same point for one network cable.

Connect the robot to a small router that belongs to it, without a connection to the outside. The laptop joins this network when it works with the robot.

THE STUDY: N. DeMarinis and others, "Scanning the Internet for ROS", ICRA 2019. They looked for ROS 1 masters that answered from anywhere. During this search they only asked which topics exist, and moved nothing. Later, with the permission of its owners, they read the camera of one robot over the internet and moved its neck. So an open computer is not only a list of names.

Ask: "What could a person in the same café network do with your robot?" Look through its camera, and drive it.

FOR ZENOH: the router of ROS 2 answers on all network connections of the computer in its standard setting. In a foreign network this matters too.

What E6 adds: keys, who may do what, updates, and what to do after an attack.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.35);
    D.txt(s, 'One network, everybody inside', { x: 5.95, y: 1.45, w: 6.5, h: 0.4, fontSize: 17, bold: true });
    node(s, 'your laptop', 'number 2', 6.0, 2.05, 1.95, 0.85, X.S, { fs: 16, fs2: 14 });
    node(s, 'robot', 'number 2', 10.45, 2.05, 1.95, 0.85, X.INK, { fs: 16, fs2: 14 });
    node(s, 'a guest', 'types 2 as well', 8.2, 3.6, 2.1, 0.85, X.A, { fs: 16, fs2: 14 });
    arr(s, 7.97, 2.47, 10.43, 2.47, X.S);
    pill(s, '/cmd_vel', 8.55, 2.29, 1.3, X.S);
    arr(s, 10.0, 3.58, 10.9, 2.94, X.A);
    D.txt(s, '/cmd_vel too', { x: 10.65, y: 3.3, w: 1.9, h: 0.35, fontSize: 15, bold: true, color: X.A });
  }
  key(s, '**Own network** for the robot, no unknown guests, and the emergency stop within reach.', 5.7, 4.85, 7.03, 1.15, 18);
  src(s, `${cites('demarinis2019', 'ros2_docs_security')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'One picture travels in 627 pieces',
    [
      'A network packet holds at most 1,500 bytes. A laser scan fits into two.',
      'A small raw picture, 640 × 480 pixels, has 921,600 bytes. It is cut into **627 pieces**.',
      'All pieces must arrive. If one is missing, the picture cannot be put together, and with best effort it is thrown away.',
      'So each picture must be lucky 627 times in a row.',
    ],
    `PIECES (3 min)
THE CALCULATION: 640 × 480 × 3 bytes = 921,600 bytes. A packet of 1,500 bytes has room for 1,472 bytes of data, the rest is the address. 921,600 / 1,472 = 626.1, so 627 pieces.

In the animation one piece is lost, chosen at random.

This rule is old. A famous paper of 1987 has the title "Fragmentation considered harmful": if one piece is lost, the work for all the others was useless.

EVERYDAY PICTURE: a jigsaw puzzle sent by post, every piece in its own envelope. The receiver shows the picture only when it is complete.

Ask before the next slide: "One envelope in a thousand gets lost. How many of 100 pictures arrive?" Collect guesses and write them down.

With 1,472 bytes the pieces are as large as possible. Some programs cut smaller: Cyclone DDS takes 1,344 bytes and makes 686 pieces of the same picture. We use this value for the measurement on the slide after the next.`,
  );
  await fig(s, G + 'C1_part2_slide17_topic5_frag.gif', 'Animation: two copies of a picture are put together from 627 pieces; on the right one piece is missing, and nothing is delivered', {
    key: 'A large message is only as safe as **all of its pieces together**.',
    src: `One lost piece loses the whole packet: ${cites('rfc8085', 'kent1987')}`,
  });

  s = D.slide(
    'Title only',
    'Predict: how many arrive whole?',
    null,
    `PREDICT FIRST (3 min)
Two minutes in pairs. Every pair writes six numbers between 0 and 100, one for each question mark. Then show the next slide.

HELP for those who want to calculate: the chance that one piece arrives is 0.99 for a loss of 1%. That two arrive: 0.99 × 0.99. That 45 arrive: 0.99 multiplied 45 times with itself.

Most people guess too high for the pictures. "Only one in a thousand" sounds harmless.

WHY 686 AND NOT 627? The program of our measurement, Cyclone DDS, cuts pieces of 1,344 bytes. The raw picture is the 640 × 480 picture from before: 921,600 / 1,344 = 685.7. The small picture is compressed as in a photo (JPEG): 60 kB, 45 pieces.`,
  );
  D.table(
    s,
    [
      ['Message', 'Pieces', '1 of 1,000 pieces lost', '1 of 100 pieces lost'],
      ['**Laser scan**', '2', '?', '?'],
      ['**Small picture** (JPEG)', '45', '?', '?'],
      ['**Raw picture**', '686', '?', '?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.7, 1.83, 3.3, 3.3], fs: 20, rowH: [0.6, 0.8, 0.8, 0.8] },
  );
  D.card(s, 0.6, 4.6, 12.13, 1.75);
  D.txt(s, ['A program sends 100 of each. **How many arrive whole?** Write down your numbers before you go on.', '[[g|Best effort: a lost piece is not repeated. Losses at random. Pieces of 1,344 bytes, as in the program that we measure next.]]'], { x: 0.9, y: 4.6, w: 11.5, h: 1.75, fontSize: 20, valign: 'middle', paraSpaceAfter: 6 });

  s = D.slide(
    'Text left',
    'Small messages arrive, large ones do not',
    [
      'The lines are calculated. The dots are measured with ROS 2 messages of these three sizes.',
      'A loss of 1 in 1,000: the scan arrives, the small picture nearly always, the raw picture only every **second** time.',
      'A loss of 1 in 100: the scan still arrives. Of 300 raw pictures **one** came through.',
      'P is the share that arrives whole, p the loss of one piece, n the number of pieces.',
      '“The laser works, the camera is broken”? Look at the radio first.',
    ],
    `CALCULATED AND MEASURED (4 min)
Compare with the guesses of the class.

THE NUMBERS, calculated, for a loss of 0.1% and 1%:
scan, 2 pieces: 99.8% and 98%.
small picture, 45 pieces: 95.6% and 63.6%.
raw picture, 686 pieces: 50.3% and 0.1%.
Measured, 300 messages each: scan 298 and 294; small picture 288 and 185; raw picture 162 and 1.

HOW WE MEASURED: two programs on one computer with Cyclone DDS. The messages have the size of a scan, a JPEG picture and a raw picture; no real pictures were sent. It has a setting for tests that throws away a chosen share of the pieces at random. So this is a real program with an artificial loss.

REAL RADIO is different in one point: losses come in groups. The same share of lost pieces then hits fewer pictures. C1.G13 has the numbers. The order stays the same: large messages suffer most.

Ask: "Your boss says: take reliable then." The answer comes three slides later.`,
  );
  await fig(s, A + 'C1_part2_topic5_whole_pictures.png', 'Chart: share of messages that arrive whole against the share of lost pieces, for 2, 45 and 686 pieces; lines are calculated, circles measured', {});
  H.formula(s, 'C1_part2_eq_whole', 'With 0.1% loss and 686 pieces: 0.999 multiplied 686 times gives **50%**.', 5.7, 5.12, 7.03, 1.25, { fs: 22, split: 3.4, size: 17 });
  src(s, 'Own measurement: Cyclone DDS with an artificial random loss, 300 messages for each dot, December 2026', 5.7, 6.55, 7.03);
  D.deeper(s, 'C1.G13', 'Pieces, buffers, bursts');

  s = D.slide(
    'Title only',
    'What helps against lost pieces?',
    null,
    `WHAT HELPS (3 min)
The order is on purpose: first send less.

1. COMPRESS: 921,600 bytes become about 60,000 as a JPEG, one fifteenth. In ROS 2 the package image_transport does it. How small it gets depends on the picture and on the quality that you choose.
2. LESS OFTEN: does the person at the screen need 30 pictures per second? Usually 5 are enough.
3. THINK ON THE ROBOT: the sentence "person, 3 m, 20° to the left" fits into one packet. For AI students: this is a strong reason to run the network on the robot. The picture stays on board, only the answer travels.
4. SHORT DISTANCE, OWN CHANNEL: the network belongs to the robot.

WHAT DOES NOT HELP: a stronger computer. The program sends the same pieces.

Ask: "A raw picture ten times per second, how much is it?" 9.2 MB/s or 74 million bits per second. Many Wi-Fi connections are slower than this at the end of a corridor.`,
  );
  H.rows(
    s,
    [
      ['Make it smaller', 'A JPEG picture of 60 kB needs 45 pieces, the raw one 686. The package **image_transport** does this in ROS 2.', X.S],
      ['Send it less often', 'A person at a screen can work with 5 pictures per second.', X.S],
      ['Think on the robot', 'Send “person, 3 m, 20° to the left”. It fits into **one** packet.', X.T],
      ['Improve the radio', 'A network of its own for the robot, few walls, no guests.', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.95,
    0.14,
    3.3,
    { f1: 20, f2: 18 },
  );
  key(s, 'The best picture for a weak radio is **the one that stays on the robot**.', 0.6, 5.75, 12.13, 0.8, 20);

  s = D.slide(
    'Text left',
    'Small arrives, large does not, and no error',
    [
      'This time without radio: two programs on one laptop, 400 messages of each size, all settings as delivered.',
      'Small messages needed a few milliseconds.',
      'With the default, Fast DDS, **not one** of the raw pictures arrived. There was no error message.',
      'The reason was the size of a shared memory. With a larger one, messages of 600 kB came through.',
      '**Look at both ends before you trust a connection.**',
    ],
    `AGE ON ONE COMPUTER (4 min)
READ THE PICTURE: the dot is the usual age (median), the short line at the right end is the worst of 400. Each step is about two times larger. 0.92 MB is the raw picture 640 × 480, 2.76 MB the picture 1280 × 720.

MEASURED on a laptop with macOS, ROS 2 Lyrical, Python programs, 20 messages per second, best effort, nothing tuned. On Linux the standard memory settings are different, so the limits can be at other sizes.

THE REASON: Fast DDS passes messages through a shared piece of memory of 512 kB. We tested around this size: with 400 kB all 40 messages arrived, with 600 kB none. With 32 MB of shared memory 600 kB arrived, 40 of 40. We did not repeat the test with the raw pictures of 0.92 and 2.76 MB and the larger memory. For the 2.76 MB with Cyclone DDS we did not look for the reason.

THE MESSAGE IS NOT "take Zenoh". Every program has such limits at some size. Test with the sizes that your robot uses.

HOW DO YOU SEE IT? "ros2 topic hz" on the receiving side. In part 1 we had the rule: no error message does not mean that all is well.

Between two computers this measurement would need clocks that agree. That is the next but one slide.`,
  );
  await fig(s, A + 'C1_part2_topic5_age.png', 'Chart: usual and worst age of messages of four sizes with three middleware programs; with Fast DDS nothing arrives from 0.92 megabytes, with Cyclone DDS nothing at 2.76 megabytes', {
    cap: 'Dot: usual age. Line at the right end: worst of 400.',
    key: 'Silence can mean **“too large”**.',
    src: 'Own measurement, one laptop (macOS), standard settings, best effort, December 2026',
  });
  D.deeper(s, 'C1.G13', 'Pieces, buffers, bursts');

  s = D.slide(
    'Text left',
    'Repeat, or let go?',
    [
      'Now 20% of the pieces are lost, and we send messages as large as a laser scan.',
      '**Best effort** lets go. About a third of the scans is missing. Those that arrive are at most 4 ms old.',
      '**Reliable** repeats. All 300 arrive, but some are **0.7 s** old. The newer ones wait behind the lost one.',
      'For steering, a missing scan is less harm: usually the next one follows soon. An old scan shows a place where the robot is no longer.',
    ],
    `REPEAT OR LET GO (4 min)
Part 1 introduced best effort and reliable, and C1.G8 has all settings. Here you see what they do on a bad connection.

MEASURED with Cyclone DDS and artificial loss, 300 scans, 10 per second. Best effort: 193 of 300 arrive (calculated 0.8 × 0.8 = 64%, that is 192). Reliable: 300 of 300, the oldest 708 ms. The messages have the size of a scan, two pieces.

BEST EFFORT HAS HOLES TOO: the longest one in this run was 0.7 s, and 22 were longer than 0.25 s. So the program that steers needs a watchdog with both settings.

WHY WAIT? The reader must get the messages in the right order. When number 42 is missing, 43 and 44 lie ready, and the program does not get them before 42 has come. The writer notices the gap only at its next regular check, about every 0.1 s in this program. You see the steps of 100 ms in the picture.

WHEN IS RELIABLE RIGHT? When every message counts and age matters little: a map, a setting. "Start" and "door open" must arrive too, but they can also become old: a robot that starts five minutes later surprises people. Then the receiver looks at the time stamp.
QUESTION FOR EVERY TOPIC: "Is an old message still worth something?"

At 1 m/s, 0.7 s are 70 cm.

The exercise of this week lets you drive with both.`,
  );
  await fig(s, A + 'C1_part2_topic5_repeat.png', 'Two charts of 300 laser scans with 20 percent loss: with best effort 193 arrive and the oldest is 4 milliseconds old, with reliable all arrive and the oldest is 708 milliseconds old', {
    key: 'Reliable turns **holes into waiting**.',
    src: 'Own measurement: Cyclone DDS, artificial loss of 20%, 300 scans, 10 per second, December 2026',
  });

  s = D.slide(
    'Title only',
    'Which program runs on which computer?',
    null,
    `WHERE DOES IT RUN? (4 min)
The question from the opening slide: the laptop is in the office, the robot in the corridor. Let the class sort before you show the table. Write the six jobs on the board.

THE RULE: ask what the robot does when the radio is silent for one second.
- It must still be safe: the program runs on the robot.
- It may wait: the program can run on a server.
- A person only looks: laptop.

THE MAIL ROBOT: the navigator moves from the laptop to the robot. That was the error of the story. The camera pictures are examined on the robot, too, or the answer may come late. Then nobody's safety may depend on "person ahead". Protecting people is the job of a safety function on the robot, for example with a safety scanner (E3.1). An ordinary program that reads a laser is no safety function either.

LARGE AI MODELS on a server are fine for "bring this letter to room 12". The robot asks, waits some seconds, and stands still or finishes the last order meanwhile.

Ask: "Is the radio useless then?" No. Goals, pictures for people, reports and new maps travel by radio. A late goal costs time. A late speed costs a door frame.`,
  );
  D.table(
    s,
    [
      ['If the radio is silent for one second …', 'Where', 'Examples'],
      ['**it becomes dangerous**', 'on the robot', 'steering, avoiding, stopping, watchdogs'],
      ['**the robot waits a little**', 'robot or server', 'a new route, “which room is this?”, a large AI model'],
      ['**a person sees an old picture**', 'laptop', 'RViz, status, recordings'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.6, 2.4, 5.13], fs: 19, rowH: [0.55, 0.8, 0.8, 0.8] },
  );
  key(s, 'Send **goals** by radio and keep **speeds** on board. A late goal costs time. A late speed costs a door frame.', 0.6, 4.6, 12.13, 1.25, 22);

  s = D.slide(
    'Text left',
    'Two computers, two clocks',
    [
      'The laser is connected to a second computer. Its clock is 0.2 s ahead.',
      'The robot asks tf2 (part 1): “Where was I when this scan was taken?” This time has not come yet on the robot. **tf2 refuses.**',
      'If the clock is behind, there is an answer, and it is wrong. At 0.3 m/s the place was **6 cm** behind the right one, without any warning.',
      'So all computers of a robot get the same time over the network.',
    ],
    `TWO CLOCKS (4 min)
We ran both cases with tf2 of ROS 2 Lyrical. The robot drives with 0.3 m/s.
Clock 200 ms ahead: "Lookup would require extrapolation into the future". The numbers in the picture are from this run.
Clock 200 ms behind: the answer is 0.237 m, right would be 0.297 m. 0.3 m/s × 0.2 s = 6 cm.

Ask: "Which of the two errors is worse?" The second. The first one is reported.

HOW DO CLOCKS GET APART? Each quartz runs a little faster or slower. A computer that was switched off for weeks, or a small board without a battery, can be wrong by minutes or years after the start.

WHAT HELPS is known from A3.6: NTP over the network gives milliseconds, PTP with suitable hardware much better. On Linux the program chrony does it. On a robot without internet, one computer of the robot is the clock for the others.

CHECK: "chronyc tracking" on both, or as a first look "date".

C1.G14 shows how two computers find out the difference although the answer itself needs time.`,
  );
  await fig(s, A + 'C1_part2_topic5_clocks.png', 'Drawing: the clock of the laser computer is 0.2 seconds ahead of the clock of the robot; a scan has a time stamp later than the newest known place of the robot, and tf2 answers with an error', {
    key: 'An error message is the good case. **A clock that is behind gives a wrong place in silence.**',
    src: 'Own test with tf2, ROS 2 Lyrical. Numbers shortened',
  });
  D.deeper(s, 'C1.G14', 'How two clocks agree');

  s = D.slide(
    'Title only',
    'Check the network before you blame your program',
    null,
    `CHECKLIST (4 min)
For the first day with two computers. From top to bottom, as in the search tree of part 1.

1. ping with the address of the robot. Look at the lost packets and at the longest time, not at the mean.
2. The same domain ID, the same middleware, the same ROS 2 version? "printenv | grep ROS" on both sides.
3. On one side "ros2 multicast receive", on the other "ros2 multicast send", then the other way round. Nothing arrives, but ping works? Then look at the network and at the firewalls.
4. "chronyc tracking", or "date" on both.
5. "ros2 topic bw" shows bytes per second of one topic. Add them up.
6. A firewall is often active on laptops. For a test in your own network switch it off, and afterwards on again.

BACK TO THE LIST ON THE BOARD from the opening: which differences are explained now? Radio, delay, losses, many computers, clocks.

THE ADVICE for a project: buy a small Wi-Fi router and take it with you. It belongs to the robot, there are no guests, and the addresses stay the same.`,
  );
  H.rows(
    s,
    [
      ['Do they reach each other?', '**ping** the robot: how many are lost, and how long is the longest?', X.S],
      ['Do they speak the same language?', 'the same **ROS_DOMAIN_ID**, middleware and version on both', X.S],
      ['Is the call to all allowed?', '**ros2 multicast receive** here, **ros2 multicast send** there', X.A],
      ['Do the clocks agree?', '**date** on both, or better **chronyc tracking**', X.T],
      ['Is the radio full?', '**ros2 topic bw** for the pictures, and add up', X.T],
      ['Is a firewall in the way?', 'test in a small network of your own', X.G],
    ],
    0.6,
    1.35,
    12.13,
    0.68,
    0.1,
    4.6,
    { f1: 18, f2: 17 },
  );
  key(s, 'Start at the top. **Suspect your own program last.**', 0.6, 6.1, 12.13, 0.55, 18);
};
