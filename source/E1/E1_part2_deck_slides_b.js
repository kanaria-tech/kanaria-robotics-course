// second part of deck E1_2: E1.6, exercise, closing
// All facts about VDA 5050: version 3.0.1 of 2 December 2026, read in the document itself.
module.exports = async (H, { T, M, P, J, Z }) => {
  const { D, X, A, G, src, opener, big, box, rows, fig, cites, lines, bar, key, takeaway } = H;
  const n0 = (v) => Math.round(v);
  let s;
  // ════════════════ E1.6
  D.section('E1.6 Fleet management', 'E1.6');

  //   animation E1_part2_slide24_topic6_opener.gif made by E1/E1_part2_opener_animations.py, part "p3"
  s = opener(
    'E1.6',
    'Who speaks with the lift?',
    ['Three makers, one corridor, one lift.'],
    'About @T6@ minutes',
    `OPENER (1 min)
Three groups of robots in three colours. Each group belongs to another maker and has its own centre. All need the same lift in the middle.

Ask: "Who decides which robot may use the lift first?" Collect ideas. The topic gives one answer for orders (VDA 5050) and one for shared places (Open-RMF).`,
  );
  await D.fit(s, G + 'E1_part2_slide24_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: robots of three colours exchange messages with their centres and with a lift in the middle');

  s = D.slide(
    'Title only',
    'Three levels, three clocks',
    null,
    `THREE LEVELS (3 min)
WAREHOUSE SOFTWARE: knows orders, stock and lorries. "Forty boxes to the packing tables by 10:30." It thinks in minutes and hours. It does not know robots.
FLEET MANAGER: knows the map, all robots and their batteries. It does E1.3 and E1.4: who, which way, when. It thinks in seconds.
ROBOT: knows its wheels, its sensors and the next metres. It follows the way and brakes. It thinks in hundredths of a second.

A RULE FOR GOOD DESIGN: the shorter the time to react, the closer to the wheels. A fleet manager that has to stop a robot in front of a child is a mistake in the design: the message may come too late or not at all (C1, E3).

SEPARATE COMPUTERS help when one of them fails. But they still have things in common, such as the power supply, the network or the same software. If the fleet manager is off, the robots finish what is released and stop. If the warehouse software is off, the fleet goes on with the orders that it already has.

COMPARE WITH C6.4: there we looked at the same levels from the side of one warehouse.`,
  );
  [
    ['Warehouse software', 'What must be done?', '“Forty boxes to the packing tables by 10:30”', 'minutes to hours', X.G],
    ['Fleet manager', 'Who, which way, and when?', '“Robot 7: fetch box 12 and bring it to table 3”', 'seconds', X.T],
    ['Robot', 'How do I drive the next metre?', 'follows its way, sees people, brakes', 'hundredths of a second', X.A],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.4;
    D.card(s, 0.6, y, 12.13, 1.15);
    box(s, r[0], null, 0.8, y + 0.2, 2.9, 0.75, r[4], { fs: 18 });
    D.txt(s, r[1], { x: 3.95, y: y + 0.1, w: 5.7, h: 0.48, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: 3.95, y: y + 0.57, w: 5.7, h: 0.48, fontSize: 17, color: X.G, valign: 'middle' });
    D.txt(s, r[3], { x: 9.8, y, w: 2.75, h: 1.15, fontSize: 18, bold: true, color: r[4], align: 'right', valign: 'middle' });
    if (i < 2) D.line(s, 2.25, y + 1.17, 2.25, y + 1.38, { arrow: true, w: 3, color: X.DK });
  });
  key(s, 'The shorter the time to react, the closer to the wheels.', 0.6, 5.65, 12.13, 0.8, { fs: 21 });

  s = D.slide(
    'Title only',
    'An order is not a brake',
    null,
    `FLEET MANAGER AND SAFETY FUNCTION (4 min)
Keep this distinction, it comes back in E3.

FLEET MANAGER: gives orders over a network. It prevents jams, and robots that meet by plan. It may be wrong, slow or silent. It sees only what the robots report. A person in the aisle is in no table.
SOFTWARE OF THE ROBOT: sees obstacles and drives around them. This is useful, but it is normal software on a normal computer. It is not a safety function either.
SAFETY FUNCTION: a small, tested part inside the robot, for example a safety laser scanner that cuts the drive when something comes too near. It works without network, without map and without fleet manager. For driverless trucks the standard ISO 3691-4 asks for such functions (E3). "Designed so that a fault leads to a stop" is a goal with limits: how reliable the function must be is decided for each hall and then proved.

VDA 5050 says about itself that it shall not be regarded or applied as a safety standard. In the state message a robot REPORTS an emergency stop and a violated protective field. The stop itself is the work of the robot. The report says that it was triggered. It does not prove that the robot stands still.

THE QUESTION for every design: "The radio fails now. Is every person in the hall still protected?" If not, the design is wrong. It is a question for the drawing board. Nobody tests it with people in the hall. An emergency stop button is an additional measure and replaces no other protection (E3).

Our simulation has no people and no scanner. "No robots met" in E1.4 is a statement about plans, not about safety.`,
  );
  D.table(
    s,
    [
      ['', 'What it does', 'What it needs', 'If it fails'],
      ['**Fleet manager**', 'gives orders, prevents jams', 'network, map, reports of the robots', 'robots finish what is released and stop'],
      ['**Software of the robot**', 'follows the way, drives around obstacles', 'its own sensors and computer', 'the safety function must stop the robot'],
      ['**Safety function**', 'stops the robot in front of a person', 'its own safety sensor, no network', 'is designed so that a fault leads to a stop (E3)'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 3.4, 2.9, 3.23], fs: 18, rowH: [0.5, 0.95, 0.95, 0.95] },
  );
  key(s, 'The question for every hall: if **the radio fails**, is every person still protected?', 0.6, 5.1, 12.13, 0.9, { fs: 21 });
  src(s, `Scope of VDA 5050: ${cites('vda5050')}. Driverless trucks: ${cites('iso3691-4-2023')} and lecture E3`, 0.6, 6.55);

  s = D.slide(
    'Text left',
    'Three makers, one kind of message',
    [
      'A hall buys robots from three makers. Each maker has its own fleet manager and its own messages.',
      '**VDA 5050** describes one message format between one fleet manager and robots of all makers.',
      'It comes from two German industry associations. Everybody may read and use it for free.',
      'Its use is voluntary. Both sides must support the same version.',
    ],
    `VDA 5050 (3 min)
VDA is the German Association of the Automotive Industry, VDMA the association of German machine builders. Car factories were early users: they have many driverless vehicles of many makers.

VERSIONS: 1.0 in 2019, 2.0 in 2022, 3.0.0 in March 2026. Since 2 December 2026 the valid version is 3.0.1. The title is now "Interface for the communication between mobile robots and a fleet control". The word in the document for our fleet manager is "fleet control".

WHAT IS NEW IN VERSION 3 (press release of VDA, 20 April 2026): areas on the map with their own rules (zones), robots that share their planned way, error messages in several languages, and a mode that saves power. 

ROBOTS THAT FIND THEIR OWN WAY: version 2.1 of August 2024 already had corridors. In a corridor a robot may leave its line, for example to drive around an obstacle. Version 3 goes further, with zones and with planned ways that the robot itself chooses and reports.

A CHANGE OF THE FIRST NUMBER (2 to 3) means: old and new do not understand each other automatically. Ask a seller always for the version, not only for "VDA 5050".

OTHER EFFORTS exist, for example MassRobotics AMR Interoperability in the USA. We do not treat them here.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 2.35);
    D.txt(s, 'Without a common format', { x: 5.95, y: 1.42, w: 6.5, h: 0.4, fontSize: 17, bold: true, color: X.A });
    [['Maker A', X.S], ['Maker B', X.T], ['Maker C', X.P]].forEach((m, i) => {
      const x = 6.0 + i * 2.25;
      box(s, 'manager ' + 'ABC'[i], null, x, 1.92, 1.9, 0.55, X.DK, { fs: 15 });
      D.line(s, x + 0.95, 2.5, x + 0.95, 2.95, { w: 4, color: m[1] });
      box(s, 'robots ' + 'ABC'[i], null, x, 2.98, 1.9, 0.55, m[1], { fs: 15 });
    });
    D.card(s, 5.7, 3.9, 7.03, 2.35);
    D.txt(s, 'With VDA 5050', { x: 5.95, y: 3.97, w: 6.5, h: 0.4, fontSize: 17, bold: true, color: X.S });
    box(s, 'one fleet manager', null, 6.0, 4.47, 6.4, 0.55, X.DK, { fs: 16 });
    [['Maker A', X.S], ['Maker B', X.T], ['Maker C', X.P]].forEach((m, i) => {
      const x = 6.0 + i * 2.25;
      D.line(s, x + 0.95, 5.05, x + 0.95, 5.5, { w: 4, color: X.DK });
      box(s, 'robots ' + 'ABC'[i], null, x, 5.53, 1.9, 0.55, m[1], { fs: 15 });
    });
  }
  src(s, `Version 3.0.1 of 2 December 2026: ${cites('vda5050', 'vda2026press')}`, 5.7, 6.55, 7.03);

  //   animation E1_part2_slide26_topic6_base.gif made by E1/E1_part2_animations_traffic_and_lifting.py, part "base"
  s = D.slide(
    'Text left',
    'Base and horizon',
    [
      'An order is a chain of points (**nodes**) and the ways between them (**edges**).',
      'The first part is released: the **base**. The robot may drive it.',
      'The rest is the **horizon**. The robot knows it, but must not enter it yet.',
      'At the last released point the robot stops and waits. An **update** releases more points, usually before it gets there. Then the robot does not even brake.',
    ],
    `BASE AND HORIZON (4 min)
This is the central idea of VDA 5050. It is the same idea as booked cells: the fleet manager releases only a piece of the way that is free for this robot.

THE LAST RELEASED NODE is called the DECISION POINT.
AN UPDATE has the same order number and a new update number. It starts with the last node of the old base, so that both pieces fit together.
THE HORIZON may change with every update, or disappear. The base is a promise: an update cannot change it. A complete order can be cancelled. Then the robot stops as soon as possible, which may be only at the next node. So a cancel is no safe way to clear a road.

IN THE ANIMATION: nodes 1 to 3 are released first. The first update comes in time and releases 4 and 5, so the robot does not brake. The second update comes late. The robot waits at node 5 until 6 and 7 are released.

WHY TELL THE ROBOT THE HORIZON AT ALL? It can choose its speed, prepare its fork, and check whether it can reach the later points.

COMPARE: a taxi driver gets "straight ahead, then probably left". The green traffic light is the release.`,
  );
  await fig(s, G + 'E1_part2_slide26_topic6_base.gif', 'Animation: a robot drives along seven numbered points. Green points are released, grey ones are only planned. It waits at the last green point until an update releases the next points', {
    key: 'Released means: this piece of the way is **yours**.',
    src: `Terms: ${cites('vda5050')}. Own drawing`,
  });

  s = D.slide(
    'Text left',
    'The radio is silent. How far does it drive?',
    [
      'The robot keeps its order. It drives to the last released point and waits there.',
      'So the length of the base decides how far it drives without contact.',
      'A **short** base: the robot must brake at every point, if the update is a little late.',
      'A **long** base: a large piece of road is closed for all others.',
    ],
    `HOW LONG SHOULD THE BASE BE? (3 min)
The rule in VDA 5050: if the robot loses the connection to the broker, it keeps the order and fulfils it up to the last released node.

THE TABLE: a robot that shall not brake needs a new release while it still has enough released road for braking. We assume a gentle braking of 0.5 m/s² and an update that comes 0.5 s late.
1.0 m/s: braking 1.0² / (2 x 0.5) = 1.0 m, plus 1.0 x 0.5 = 0.5 m. Together 1.5 m.
1.5 m/s: 2.25 + 0.75 = 3.0 m.
2.0 m/s: 4.0 + 1.0 = 5.0 m.
The braking distance grows with the square of the speed (B1, E3).

We also assume that the speed stays the same until the brake begins, and that the braking is even.

Ask: "What happens with ten robots in our hall if each one keeps five metres?" Along an aisle the crossings are 5 cells apart, 2.5 m from centre to centre. Five metres are two such pieces of aisle and the crossing between them. All of this would be closed for the others.

THIS IS A PERMISSION THAT ENDS BY ITSELF. The same idea is in C6: after the reserved squares the robot waits.
It is NOT the emergency brake. If a person steps in front of the robot, the safety function stops it, with or without radio.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 1.95);
    const y = 2.55;
    D.line(s, 6.2, y, 10.1, y, { color: X.OK, w: 7 });
    D.line(s, 10.1, y, 12.3, y, { color: 'B9C3CB', w: 4, dash: 'dash' });
    [6.2, 7.5, 8.8, 10.1, 11.2, 12.3].forEach((x, i) => D.dot(s, x - 0.17, y - 0.17, 0.34, i < 4 ? X.OK : 'B9C3CB', ''));
    D.dot(s, 6.65, y - 0.25, 0.5, X.DK, 'R', { fs: 15 });
    D.txt(s, 'released', { x: 7.0, y: 2.75, w: 2.6, h: 0.4, fontSize: 16, color: X.OK, bold: true, align: 'center' });
    D.txt(s, 'stops here', { x: 9.2, y: 1.75, w: 1.8, h: 0.4, fontSize: 16, color: X.A, bold: true, align: 'center' });
    D.txt(s, 'only planned', { x: 10.4, y: 2.75, w: 2.1, h: 0.4, fontSize: 16, color: X.G, align: 'center' });
  }
  D.table(
    s,
    [
      ['Speed', 'Braking', 'Update 0.5 s late', 'Base ahead, at least'],
      ['1.0 m/s', '1.0 m', '0.5 m', '**1.5 m**'],
      ['1.5 m/s', '2.25 m', '0.75 m', '**3.0 m**'],
      ['2.0 m/s', '4.0 m', '1.0 m', '**5.0 m**'],
    ],
    { x: 5.7, y: 3.5, w: 7.03, colW: [1.35, 1.35, 2.05, 2.28], fs: 18, rowH: [0.5, 0.48, 0.48, 0.48] },
  );
  key(s, 'Twice the speed, more than three times the released road.', 5.7, 5.65, 7.03, 0.75);
  src(s, `Own calculation, braking with 0.5 m/s². Rule: ${cites('vda5050')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'An order as text',
    [
      'The format is **JSON**: names and values in plain text. People and programs can read it.',
      'Nodes and edges are counted together: node 0, edge 1, node 2, edge 3, node 4.',
      '//released// is true for the base and false for the horizon. This robot may fetch the box, but it may not go to table 3 yet.',
      'Every action has its own name. So the robot can report: “p1 is finished.”',
    ],
    `THE MESSAGE (3 min)
The example is ours. It follows version 3.0.1, and we checked the complete message with the official schema (order.schema).

MISSING ON THE SLIDE: the head of the message (number, time, version, maker and serial number of the robot) and the two edges with the numbers 1 and 3. The complete message is in E1.G18.

orderId: the name of the order. orderUpdateId: 0 for a new order, then 1, 2, 3.
sequenceId: the common counting of nodes and edges. So nodes have even numbers and edges odd numbers.
actions: must be there, also if the list is empty.
blockingType HARD: the robot must stand still, and no other action may run at the same time.

Ask: "Which line would the next message change, so that the robot may drive to the table?" released of table-3 becomes true, orderUpdateId becomes 1, and the message starts at shelf-12, the last released node. Shelf-12 keeps its action p1 unchanged.

FOR COMPUTER ENGINEERS: a schema file describes which fields must be there and which values are allowed. Check every message against it before you use it.`,
  );
  D.code(
    s,
    `{ "orderId": "kettle-17",
  "orderUpdateId": 0,
  "nodes": [
    { "nodeId": "aisle-4",  "sequenceId": 0,
      "released": true,  "actions": [] },
    { "nodeId": "shelf-12", "sequenceId": 2,
      "released": true,  "actions": [
        { "actionType": "pick", "actionId": "p1",
          "blockingType": "HARD" } ] },
    { "nodeId": "table-3",  "sequenceId": 4,
      "released": false, "actions": [
        { "actionType": "drop", "actionId": "d1",
          "blockingType": "HARD" } ] } ] }`,
    5.7, 1.35, 7.03, 4.3, 15,
  );
  D.txt(s, 'Shortened: the head of the message and the edges 1 and 3 are missing.', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 16, color: X.G });
  src(s, `Own example in the format of ${cites('vda5050')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G18', 'VDA 5050 field by field');

  s = D.slide(
    'Text left',
    'Five topics that every robot must know',
    [
      'The messages travel over **MQTT** (C1). A program in the middle, the **broker**, passes them on.',
      'Each kind of message has its own address, called a **topic**.',
      'Orders are sent once, without repetition. So the fleet manager must check the state: did my order arrive?',
      'A robot also leaves a **last will** with the broker: “If I disappear, tell the others.”',
    ],
    `TOPICS (3 min)
order: from the fleet manager to the robot. instantActions: do it now, for example startPause, cancelOrder, stateRequest.
state: the robot sends it when something changes, and in normal operation at least every 30 seconds. The exception is hibernation, the mode that saves power: the robot stands still, stays connected and sends no state. The topic connection then says HIBERNATING. So look there before you call a silent robot broken.
connection: the broker publishes the last will when the connection breaks without a goodbye. Then the topic says CONNECTION_BROKEN. The standard warns: this topic does not tell whether the robot is healthy.
factsheet: size, speed, load. So the fleet manager knows which roads the robot can use.
Three more topics are optional: visualization, zoneSet and responses.

ADDRESS: for example vda5050/v3/KIT/0001/order. Name of the interface, first number of the version, maker, serial number, topic.

QUALITY OF SERVICE (C1): the standard uses level 0, "at most once", for orders and states, and level 1, "at least once", for the connection topic. An order that got lost is noticed because the state does not mention it. Then the fleet manager sends the same order again. What can go wrong then is on the slide "The same message twice".`,
  );
  D.table(
    s,
    [
      ['Topic', 'From', 'What it says'],
      ['**order**', 'fleet manager', 'where to go, what to do'],
      ['**instantActions**', 'fleet manager', 'at once: pause, cancel, report'],
      ['**state**', 'robot', 'place, battery, errors'],
      ['**connection**', 'robot or broker', 'online or broken'],
      ['**factsheet**', 'robot', 'size, speed, load'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.95, 1.75, 3.33], fs: 17, rowH: [0.5, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  key(s, 'No answer is also news: look for your order in the next state.', 5.7, 5.5, 7.03, 0.8);
  src(s, cites('vda5050', 'mqtt311'), 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G18', 'VDA 5050 field by field');

  s = D.slide(
    'Title only',
    'What the standard says, and what it leaves to you',
    null,
    `LIMITS (3 min)
LEFT: what is written in version 3.0.1.
RIGHT: what the document leaves out, partly in its own words. Its scope excludes safety requirements, the logic of the traffic (routes, priorities, congestion, deadlocks), interfaces to other equipment and buildings, and measures for cybersecurity.

DEADLOCKS are mentioned: resolving them is a job of the fleet control. How it does this is not said. This is why E1.4 is still needed.
DOORS AND LIFTS: the fleet control speaks with them. The format is not part of VDA 5050. Open-RMF is one answer, on the next slides.
MAPS: a robot can be told to download a map. The standard does not say how a map must look. The maker BlueBotics names this as an open point: there is no common map format.

WHO MAY SEND AN ORDER? Passwords and certificates are the topic of lecture E6.

FOR A BUYER: "supports VDA 5050" is the beginning of a conversation. Ask: which version, which optional parts, tested with which fleet manager?`,
  );
  {
    const col = (x, t, c, L) => {
      D.card(s, x, 1.35, 5.95, 3.95);
      D.txt(s, t, { x: x + 0.3, y: 1.45, w: 5.4, h: 0.5, fontSize: 21, bold: true, color: c });
      D.txt(s, L, { x: x + 0.3, y: 2.05, w: 5.4, h: 3.1, fontSize: 19, paraSpaceAfter: 9 });
    };
    col(0.6, 'The standard describes', X.S, ['how an order, a state and an error look', 'base and horizon, updates, cancelling', 'a list of actions, such as pick, drop, pause', 'zones with rules, for example a speed limit', 'how a robot says goodbye, or disappears']);
    col(6.78, 'Your job', X.A, ['who gets which box, and who drives first', 'how jams are prevented and solved', 'doors, lifts and other machines', 'one common map for robots of all makers', 'the safety of people, and who may send orders']);
  }
  key(s, 'A standard for messages makes it possible to talk. It does not say what is wise.', 0.6, 5.5, 12.13, 0.85, { fs: 20 });
  src(s, `Checked in version 3.0.1: ${cites('vda5050')}. Maps: ${cites('rayner2026')}`, 0.6, 6.55);
  D.deeper(s, 'E1.G18', 'VDA 5050 field by field');

  s = D.slide(
    'Text left',
    'One building, three fleets, one lift',
    [
      'In a hospital every fleet often keeps its own manager. But corridors, doors and lifts are shared.',
      '**Open-RMF** is free software for this case. RMF stands for robotics middleware framework.',
      'Each fleet gets an **adapter**: a small program that translates between the fleet and the common system.',
      'Lifts and doors get adapters, too. So each side learns only **one** new interface.',
    ],
    `OPEN-RMF (3 min)
MIDDLEWARE: software between other programs, here between fleets, doors and lifts.

ONE ADAPTER FOR EACH SIDE. Without a common system, 3 fleets that speak with 2 lifts and 1 door directly need 3 x 3 = 9 connections. With it they need 3 + 3 = 6 adapters. With 6 fleets and 6 machines: 36 or 12.

WHERE IT COMES FROM: work with hospitals in Singapore was important. In May 2022 Changi General Hospital, CapitaLand Investment and KONE announced a common test of robots with lifts of the newest kind, in two buildings, with the middleware RoMi-H, which uses Open-RMF. The announcement names a Singapore guideline for data between robots, lifts and doors (TR 93). This is the state of 2022. We did not find a public report about the results.

STATE OF THE PROJECT: in April 2026 the developers published a roadmap for a new generation of Open-RMF. It wants to connect VDA 5050, Nav2 and robots with their own interfaces. They say openly that they cannot promise dates.

A BUILDING HAS MORE than doors and lifts. The access control must open doors for robots, too. And when the fire alarm rings, the robots must leave the escape ways and may not call a lift. Ask early who tells them.

VDA 5050 AND OPEN-RMF are no rivals. VDA 5050: one fleet manager and its robots. Open-RMF: several fleets and the building.`,
  );
  {
    const y1 = 1.5, y2 = 3.35, y3 = 5.15;
    D.card(s, 5.7, 1.35, 7.03, 4.95);
    [['deliveries', X.S], ['cleaning', X.A], ['laboratory', X.T]].forEach((m, i) => {
      const x = 5.95 + i * 2.25;
      box(s, m[0], 'fleet of maker ' + 'ABC'[i], x, y1, 2.05, 0.85, m[1], { fs: 17, fs2: 14 });
      box(s, 'adapter', null, x + 0.35, y1 + 1.05, 1.35, 0.42, X.G, { fs: 14 });
      D.line(s, x + 1.02, y1 + 0.87, x + 1.02, y1 + 1.03, { w: 3, color: X.DK });
      D.line(s, x + 1.02, y1 + 1.49, x + 1.02, y2 - 0.02, { w: 3, color: X.DK });
    });
    box(s, 'Open-RMF', 'common timetable, bids, lifts and doors', 5.95, y2, 6.55, 0.85, X.DK, { fs: 20, fs2: 15 });
    [['door', X.P], ['lift', X.P]].forEach((m, i) => {
      const x = 7.05 + i * 2.3;
      D.line(s, x + 1.02, y2 + 0.87, x + 1.02, y3 - 0.28, { w: 3, color: X.DK });
      box(s, 'adapter', null, x + 0.35, y3 - 0.27, 1.35, 0.42, X.G, { fs: 14 });
      D.line(s, x + 1.02, y3 + 0.17, x + 1.02, y3 + 0.32, { w: 3, color: X.DK });
      box(s, m[0], null, x, y3 + 0.34, 2.05, 0.6, m[1], { fs: 18 });
    });
  }
  src(s, cites('openrmf_book', 'openrmf2026', 'cgh2022'), 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'One timetable for all fleets',
    [
      'Every fleet tells the common system which ways its robots **intend** to take.',
      'If two fleets want the same place at the same time, the system warns both.',
      'Then they make proposals, and a **judge** decides. The judge is a program with a rule.',
      'New jobs go out as an auction, as in E1.3: the fleets send bids.',
    ],
    `TIMETABLE AND JUDGE (3 min)
THE TRAFFIC SCHEDULE of Open-RMF is a common table of intended ways: which robot will be where, and when. It is the booking table of E1.4 with one difference. A booking is a permission. An entry in the timetable is an intention, and it may collide with others.

PREVENTION FIRST: a fleet that reads the timetable plans around the others. Then nothing happens.
NEGOTIATION: when a robot is late, new conflicts appear. Each fleet proposes a way for itself, and answers to the ways of the others. A judge chooses the set of proposals. The rule of the judge can prefer an emergency, for example a robot with blood for the operating theatre.

JOBS: the dispatcher sends a bid notice to all fleet adapters. Each fleet that can do the job answers with its cost. The dispatcher compares, for example by the earliest finish or by the lowest cost. The rule can be set.

Ask: "Who writes the rule of the judge in a real hospital?" Not the programmer alone. It is a decision of the hospital: medicine before laundry.

LINK TO E1.7: strangers need a common custom. Here somebody writes it down.`,
  );
  {
    const L = [
      ['1', 'Tell', 'My robots will drive here, at this time', X.S],
      ['2', 'Compare', 'Two robots at the lift at 10:03?', X.A],
      ['3', 'Propose', '“We come at 10:05.” “We take the other lift.”', X.T],
      ['4', 'Decide', 'The judge takes the proposals that fit its rule', X.DK],
    ];
    L.forEach((r, i) => {
      const y = 1.35 + i * 1.08;
      D.card(s, 5.7, y, 7.03, 0.95);
      D.dot(s, 5.9, y + 0.19, 0.57, r[3], r[0], { fs: 19 });
      D.txt(s, r[1], { x: 6.7, y, w: 1.35, h: 0.95, fontSize: 19, bold: true, color: r[3], valign: 'middle' });
      D.txt(s, r[2], { x: 8.1, y, w: 4.5, h: 0.95, fontSize: 17, valign: 'middle' });
    });
  }
  key(s, 'The owner of the building writes the rule, for example: medicine before laundry.', 5.7, 5.7, 7.03, 0.75);
  src(s, `Source: ${cites('openrmf_book')}. The times are examples`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'How much may the common system decide?',
    null,
    `FOUR LEVELS OF CONTROL (3 min)
These are the four categories in the documentation of Open-RMF (read in December 2026).

FULL CONTROL: Open-RMF may choose the way of every robot. Best result.
TRAFFIC LIGHT: the fleet keeps its own ways, but Open-RMF may stop a robot and let it go on.
READ ONLY: Open-RMF only sees where the robots are and where they want to go. The others must drive around them. At most ONE such fleet may be in a shared space. If two such fleets meet, neither of them gives way.
NO INTERFACE: does not fit into the system at all. The documentation expects deadlocks.

QUESTION FOR THE CLASS: "Your hospital has a fleet of cleaning robots of the kind read only. Now somebody wants to buy robots of another maker, also read only. What do you say?" No, or only with separate floors or times. A second robot for the SAME fleet is no problem: its own fleet manager keeps the two apart.

TRAFFIC LIGHT needs more work: the documentation describes an interface in C++, and the builder of the system connects doors and lifts himself or herself.

IT IS A QUESTION FOR BUYERS: write the wanted level into the contract, before the robots are ordered. Afterwards the interface of a robot rarely changes.`,
  );
  D.table(
    s,
    [
      ['Level', 'The common system may …', 'In one corridor'],
      ['[[k|Full control]]', 'see the robots and choose their ways', 'several fleets work together'],
      ['[[t|Traffic light]]', 'see the robots, stop them and let them go on', 'works; useful at narrow places, doors and lifts'],
      ['[[a|Read only]]', 'only see where they are and where they want to go', 'at most one such fleet'],
      ['**No interface**', 'nothing', 'does not work together'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.4, 5.3, 4.43], fs: 19, rowH: [0.55, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, 'Two fleets that never give way block each other. Ask for the level **before** you buy a robot.', 0.6, 5.35, 12.13, 0.95, { fs: 20 });
  src(s, `Levels: ${cites('openrmf_book')}`, 0.6, 6.55);

  //   animation E1_part2_slide30_topic6_lift.gif made by E1/E1_part2_animations_traffic_and_lifting.py, part "lift"
  s = D.slide(
    'Text left',
    'One lift for three fleets',
    [
      'Three fleets share one lift. The number on a robot is the floor to which it wants to go.',
      'A lift is like a crossing for one robot. But a ride takes much longer than one step: we assume **90 seconds**, with the empty way and the doors.',
      'The robots come at random times. Sometimes no robot waits, and a minute later four do.',
      'At 36 rides per hour: how long does a robot wait on average?',
    ],
    `THE LIFT (2 min)
Let the class guess the waiting time and write the guesses down. 36 rides x 90 s = 3,240 s = 54 minutes of each hour. So the lift is free for six minutes in every hour. It sounds as if this were enough.

THE ANIMATION shows one robot in the lift at a time. Its times are shortened for the picture.

IN REALITY people use the lift, too. Many hospitals keep one lift for transports.

SAFETY: a robot in a lift with a person is a case for the risk assessment (E3). A robot must also know what to do when the lift stops between two floors: stay, report, and wait for help.`,
  );
  await fig(s, G + 'E1_part2_slide30_topic6_lift.gif', 'Animation: robots in three colours wait on four floors for one lift; the number on each robot is the floor to which it wants to go', { src: 'Own simulation, times shortened' });

  s = D.slide(
    'Text left',
    'Why the queue suddenly grows',
    [
      'With 36 rides an hour the lift is busy for 90% of the time. A robot waits **almost 7 minutes** on average.',
      'With 20 rides it was only 45 seconds. Not even twice the traffic, and nine times the waiting.',
      'The robots come at random. If three come together, all later ones wait, too. A lift that is almost always busy catches up only slowly.',
      'Two rides more, and it is 14 minutes.',
    ],
    `THE QUEUE (4 min)
We assume that robots come at random times and that every ride takes exactly 90 s.
RIDES PER HOUR, SHARE OF THE TIME IN USE, AVERAGE WAIT
20: 50%, 45 s. 30: 75%, 2 min 15 s. 36: 90%, 6 min 45 s. 38: 95%, 14 min 15 s. 40: there is no average any more. The longer the day, the longer the wait.

The curve comes from a formula (E1.G19). Our simulation with 40 x 200 hours gives the same values: 45 s, 135 s, 397 s, 839 s.

ONE DAY IS NOT THE AVERAGE: on single days of eight hours with 36 rides the average wait was between 2.4 and 11.3 minutes (90% of 400 days).

THE SAME EFFECT appears at a cash desk, a web server and a motorway: with little free time the wait grows faster and faster. The numbers of this curve hold only for one lift, rides of equal length, and very many robots that come independently of each other. One helper for a small team of robots (C6, E2) needs its own calculation, because a robot that already waits does not call again. As a first guess, plan a shared machine so that it is busy for 60 to 70% of the time, not for 95%. Then calculate the wait that your hall can accept.

QUESTION: "What if the robots come exactly every 100 seconds?" Then no robot waits, although the lift is 90% busy, because every ride takes exactly 90 s. If the rides take different times, robots wait again, but less. Chance is the problem, not the number of rides. So a timetable helps.`,
  );
  {
    const xs = [];
    for (let i = 0; i <= 38; i++) xs.push(i);
    const w = xs.map((r) => +((r / 40) * 1.5 / (2 * (1 - r / 40))).toFixed(2));
    lines(s, xs, [['Average wait', w, 'a']], 5.7, 1.35, 7.03, 4.2, {
      title: 'Average wait for the lift (minutes)', xt: 'Rides per hour', xu: 5, x0: 0, x1: 40, xf: '0', lo: 0, hi: 15, unit: 3,
      alt: 'Line chart: average wait against rides per hour. 45 seconds with 20 rides, 2 minutes with 30, almost 7 minutes with 36, 14 minutes with 38',
    });
  }
  key(s, 'Keep some free time in every shared machine. Free time is what makes the queue short.', 5.7, 5.6, 7.03, 0.85);
  src(s, 'Own calculation: random arrivals, every ride takes 90 s', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G19', 'The formula of the queue');

  s = D.slide(
    'Text left',
    'What helps at the lift?',
    [
      'A faster ride helps more than one expects: 75 instead of 90 seconds, and the wait falls to less than a third.',
      '**Fewer rides** help most without building: finish all jobs of one floor first, or carry two things in one ride.',
      'A second lift costs much. But it nearly removes the queue.',
      'The fleet manager can also send robots so that they do not come together.',
    ],
    `FOUR WAYS (3 min)
All with 36 jobs per hour that need the lift, random arrivals.
As it is: 90 s for each ride: 405 s = 6 min 45 s.
A ride of 75 s (shorter door times, the lift waits at the right floor): in use 75% of the time, 112.5 s = 1 min 53 s.
Half the rides: 18 per hour, in use 45% of the time, 37 s. This is for rides that still come at random. If a robot first waits for a second job to share the ride, this costs 50 s more for each job on average. So combine jobs that are already there.
A second lift: 12 s (simulation, 40 x 200 hours).

LINK TO E1.3: the bid of a robot should contain the ride AND the expected wait at the lift. Then jobs on the same floor are cheaper, and the robots change floors less often. The auction does the rest.

LINK TO E1.4: the lift is a cell that is booked for 90 steps. A booked ride does not wait by chance.

Ask: "Which way would you try first, and what does it cost?" Usually: first the software (fewer rides), then the lift company (door times), and the second lift last.`,
  );
  bar(
    s, ['as it is', 'ride of 75 s', 'half the rides', 'second lift'],
    [['Seconds', [405, 113, 37, n0(J.two_lifts[0])], 's']],
    5.7, 1.35, 7.03, 4.0,
    { title: 'Average wait with 36 jobs per hour (seconds)', hi: 480, gap: 60, alt: 'Bar chart: 405 seconds as it is, 113 seconds with a ride of 75 seconds, 37 seconds with half the rides, 12 seconds with a second lift' },
  );
  key(s, 'First ask which rides are needed at all.', 5.7, 5.5, 7.03, 0.8, { fs: 20 });
  src(s, 'Own calculation, random arrivals. Second lift: own simulation', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G19', 'The formula of the queue');

  s = D.slide(
    'Text left',
    'Twelve batteries, empty together',
    [
      'Twelve robots start in the morning with full batteries. They drive 60 minutes and need 20 minutes at one of three chargers.',
      'After an hour **all** batteries are empty. For 20 minutes no robot works.',
      'If the first charges are spread over the hour, at least six robots work all the time.',
      'So a charger is one more shared place. It needs bookings, too.',
    ],
    `CHARGING (3 min)
ALL START FULL: after 60 minutes all twelve stop, three charge and nine wait. After 80 minutes three drive again, after 100 six, after 120 nine. From then on the fleet is in rhythm: nine drive, three charge.
SPREAD: the robots start with batteries for 5, 10, 15 ... 60 minutes, so with less energy than in the first case. In a real hall one gets the same effect by sending some robots to the charger early.
300 RANDOM STARTS: at the worst moment between 3 and 6 robots drive (90% of the starts).

IN 8 HOURS the averages are close: 8.6 and 8.9 robots. The difference is the bad 20 minutes in the morning, when all customers wait.

WHY NINE? There are two limits.
ROBOTS: each one drives 60 of 80 minutes. 12 x 60 / 80 = 9.
CHARGERS: each charger fills three batteries per hour, and each battery gives one hour of driving. 3 chargers x 3 = 9 robots.
For twelve driving robots you need both: 16 robots AND 4 chargers. 16 robots with 3 chargers would still give nine.

RULES IN PRACTICE: charge early and often, in every short break; keep a free charger for a robot that is almost empty (it costs capacity: with only two of the three chargers in use, six robots can drive all the time); put the battery into the bid (E1.3).`,
  );
  {
    const xs = J.charge_full.curve.map((_, i) => i).filter((i) => i <= 240),
      at = (k) => xs.map((i) => (i ? J[k].curve[i - 1][0] : 12)); // curve[0] is the state after the first minute
    lines(s, xs, [
      ['All start full', at('charge_full'), 'a'],
      ['First charges spread', at('charge_spread'), 's'],
    ], 5.7, 1.35, 7.03, 4.2, {
      title: 'Robots that drive (of twelve)', xt: 'Minutes after the start', xu: 60, x0: 0, x1: 240, xf: '0', lo: 0, hi: 12, unit: 3,
      alt: 'Line chart: with full batteries twelve robots drive for one hour, then none for twenty minutes, then in steps up to nine. With spread charges the number stays between six and twelve and then at nine',
    });
  }
  key(s, 'Chargers, lifts and doors: book every shared place.', 5.7, 5.65, 7.03, 0.75);
  src(s, 'Own simulation: 12 robots, 3 chargers', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The same message twice',
    [
      'The manager sends “drive two metres forward”. The robot does it and answers “done”.',
      'The answer gets lost. The manager waits, then sends the same order again.',
      'The robot drives two metres **more**.',
      'If 2% of all messages get lost, this happens with about 19 of 1,000 orders.',
    ],
    `REPEATED MESSAGES (3 min)
The manager cannot see the difference between "the order got lost" and "the answer got lost". In both cases it hears nothing. If it never repeats, orders are lost. If it repeats, some are executed twice.

19 OF 1,000: simulation with 400 x 1,000 orders; each message, order or answer, gets lost with 2% probability, and the manager repeats until it hears an answer. The range of 90% of the runs is 13 to 26.

EXAMPLES THAT HURT: "pick one more box" (the second box falls), "pay 20 lira", "open the door" sent to a button that switches between open and closed.

Ask: "How do you solve this when you order something in a web shop and the page hangs?" Many shops give the order a number before you press the button.

COMPUTER SCIENCE: no exchange of messages over a bad line can remove this doubt completely (E1.G20). But we can build orders for which it does not matter. This is the next slide.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 4.0);
    const xm = 7.0, xr = 11.4;
    box(s, 'manager', null, xm - 0.95, 1.5, 1.9, 0.5, X.T, { fs: 16 });
    box(s, 'robot', null, xr - 0.95, 1.5, 1.9, 0.5, X.DK, { fs: 16 });
    D.line(s, xm, 2.0, xm, 5.2, { color: 'B9C3CB', w: 3 });
    D.line(s, xr, 2.0, xr, 5.2, { color: 'B9C3CB', w: 3 });
    D.line(s, xm + 0.05, 2.45, xr - 0.05, 2.75, { arrow: true, w: 3, color: X.T });
    D.txt(s, '“two metres forward”', { x: xm + 0.4, y: 2.15, w: 3.6, h: 0.35, fontSize: 15, align: 'center' });
    D.line(s, xr - 0.05, 3.1, xm + 2.2, 3.3, { w: 3, color: X.G, dash: 'dash' });
    D.txt(s, '[[a|✕]]', { x: xm + 1.85, y: 3.08, w: 0.5, h: 0.45, fontSize: 22, bold: true, align: 'center' });
    D.txt(s, '“done” gets lost', { x: xm + 2.3, y: 3.3, w: 2.1, h: 0.35, fontSize: 15, color: X.G, align: 'center' });
    D.line(s, xm + 0.05, 4.1, xr - 0.05, 4.4, { arrow: true, w: 3, color: X.T });
    D.txt(s, 'the same again', { x: xm + 0.4, y: 3.8, w: 3.6, h: 0.35, fontSize: 15, align: 'center' });
    D.txt(s, '[[a|four metres]]', { x: xm + 1.4, y: 4.75, w: 2.8, h: 0.4, fontSize: 18, align: 'right' });
  }
  key(s, 'Silence does not tell what happened. Was it the order that got lost, or the answer?', 5.7, 5.5, 7.03, 0.9);
  src(s, 'Own simulation, 400 × 1,000 orders', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G20', 'Can we be sure?');

  s = D.slide(
    'Text left',
    'Say the goal, not the step',
    [
      '“Be at table 3” can arrive twice without harm. The second time the robot is already there.',
      'An order that has the same result once or many times is called **idempotent**.',
      'Give every order a **number**. The robot remembers the numbers that it has done.',
      'VDA 5050 does both: orders and actions have names, and the list of actions says which ones are idempotent.',
    ],
    `IDEMPOTENT (3 min)
In mathematics: f(f(x)) = f(x). Rounding is idempotent, adding one is not. Computer engineers know it from the web: PUT and DELETE are idempotent, POST in general is not.

IN VDA 5050, version 3.0.1: the table of predefined actions has a column "idempotent". pick: no. drop: no. startPause, startCharging and cancelOrder: yes.
What happens with a repeated order? If orderId, orderUpdateId and content are the same, the robot ignores it. If the content differs, it reports an error.

SO WHICH ORDERS ARE RISKY? Those that say how much MORE: two metres further, one more box, turn by 90 degrees. Better: a place, a box number, a direction on the map.

EXERCISE FOR THE CLASS: change these orders. "Turn left by 90 degrees" becomes "look to the north". "Switch the light" becomes "light on". "Fill in one more litre" becomes "fill up to 5 litres".

IDEMPOTENT IS NOT ENOUGH IF OTHER ORDERS COME IN BETWEEN: "be at table 3", then "be at the charger", then a late copy of the first order. The robot would drive back to table 3. So the number must also show which order is newer. In VDA 5050 an update with a lower number than the last one is old and gets refused.

BOX 4711: the number of the box alone does not help. "Pick up box 4711" is not idempotent, because the second time the box is no longer on the shelf. "Box 4711 shall be on table 3" is.`,
  );
  D.table(
    s,
    [
      ['Order', 'Arrives twice', 'Better'],
      ['“two metres forward”', '[[a|four metres]]', '“be at node 12”'],
      ['“one more box”', '[[a|two boxes]]', '“box 4711 to table 3”'],
      ['“switch the light”', '[[a|dark again]]', '“light on”'],
      ['“pause”', '[[k|still paused]]', 'fine as it is'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.6, 2.05, 2.38], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65, 0.65] },
  );
  key(s, 'Repeat until you get an answer, and build orders that may be repeated.', 5.7, 4.75, 7.03, 0.95, { fs: 19 });
  src(s, `Column “idempotent” in the list of actions: ${cites('vda5050')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G20', 'Can we be sure?');

  // ════════════════ exercise
  D.section('Exercise and wrap-up', '');

  //   animation E1_part2_slide33_simulation_sim2.gif made by E1/E1_shared_webots_recordings_to_gif.py
  s = D.slide(
    'Text left',
    'This week in simulation: a small warehouse',
    [
      '**Guess first,** because the first run starts by itself. Eight robots, narrow aisles, and no traffic rule: each one takes the shortest way and waits if a robot stands in front of it. How many boxes arrive in 600 steps? One robot alone needs 1,155 steps for forty boxes.',
      'Then open **small_warehouse.wbt** in Webots. At the end the program prints a report.',
      'Now you are the fleet manager. You choose the number of robots, the way to give out jobs, and the traffic rule.',
      'Nothing is collected, and nothing is graded.',
    ],
    `EXERCISE 2 OF E1 (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1, as delivered: 8 robots, no booked cells, no signs. So collect the guesses first, and do not tell the result. A second question for the class: two robots meet face to face in a narrow aisle. What happens?

Folder: E1_2_small_warehouse, world worlds/small_warehouse.wbt. In the browser: choose the experiment in the control panel. On your own computer: Webots R2027a and Python, no other packages.

THE BOARD in the picture shows the hall from above: robots, open boxes, booked ways (violet). A robot that has waited for a long time becomes orange. The bars below show how many boxes were delivered.

WHAT IS REAL: the planning. It is the program of this lecture.
WHAT IS SIMPLIFIED: there are no wheels and no physics. The program moves the robots from cell to cell, and no robot is ever late. The plan knows only cells: when one robot follows another one round a corner, the two boxes overlap a little in the picture. A planner for real robots keeps more distance.
THE TIME: one step is one second, as on all slides. Webots shows the hall five times faster, so 600 steps last two minutes.

The exercise always starts with the same random number (ORDERS = 4). So everybody has the same first twelve orders and gets exactly the same numbers. (Later orders depend on the setting, because a new order never comes for a shelf that is still in use.) How typical this list is, you see on the slides with the results.`,
  );
  await fig(s, G + 'E1_part2_slide33_simulation_sim2.gif', 'Recording of the simulation: small robots carry boxes from blue shelves to packing tables; a board shows the hall from above', {
    key: 'Can you bring more than 200 boxes to the tables?',
    src: 'Webots R2027a, own recording with 12 robots and booked cells',
  });

  // pictures: E1_panel_pictures.py part2
  s = D.slide(
    'Text left',
    'The control panel',
    [
      'It opens in your browser when you press play. Put it beside the Webots window.',
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'After the run the map shows the hall from above. Orange robots wait, and an orange arrow shows the cell that each of them wants to enter. The dark arrows are the one-way signs.',
      'Every finished run becomes a line in a table, so you can compare. Under **Your own values** you can change all numbers yourself.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line.

If it does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

"Fast" at the top runs the simulation faster than real time.

THE RIGHT PICTURE shows the end of a run with ten robots, booked cells and signs. These values are in none of the experiments, so the picture gives no answer away.

AFTER EXPERIMENT 1 the next question is: who waits for whom? The map at the end of the run shows it.

THE PROGRAM has the same values at the top of fleet.py. Whoever prefers the program changes them there, saves the file, and reloads the world. The panel never changes the file.`,
  );
  await D.fit(s, A + 'E1_part2_exercise_panel_first.png', 6.29, 1.35, 2.81, 3.25, 'Control panel in the browser: experiment 1 is open. It asks what happens without booked cells and one-way signs, offers three answers, and has a button Run');
  await D.fit(s, A + 'E1_part2_exercise_panel_run.png', 9.33, 1.35, 2.81, 5.15, 'Control panel after a run with ten robots, booked cells and one-way signs: a map of the hall with the robots, two of them orange with an arrow, and the number of boxes');

  s = D.slide(
    'Text left',
    'What you can change',
    [
      'The settings stand at the top of //fleet.py//. In the browser you find the same settings in the control panel.',
      'Change **one** thing at a time. Write your prediction down before you press start.',
      'These robots exist only in the simulation. A real fleet needs more: robots that are late, people, and a protection in every robot.',
      'The function //bid// is for experiment 7.',
    ],
    `THE SETTINGS (2 min)
ROBOTS: 1 to 24.
JOBS: "turn" is the oldest order first; "nearest" the nearest box for each free robot; "auction" the lowest bid wins; "best" the smallest total of all free robots (the Hungarian method). Twelve orders are always waiting on the list, so in one step at most twelve robots get a box. The others wait.
PATHS: "blind" means that every robot takes its shortest way and waits if a robot stands in the next cell. While its packing table is in use, a robot also stays out of the cell in front of the table. The robots move one after the other, number 1 first; with another order the hall stops at another time. "booked" means booked cells, planned with A* in space and time.
ONE_WAY: True gives every road one direction. "old" are the signs of last year, with a mistake. They belong to experiment 8.
ORDERS: the random number for the orders. Another number gives other orders. It shows whether a result was luck. With the same number the first twelve orders are the same in every run. Later ones can differ, because a new order never comes for a shelf that is still in use.

Connect every line with a slide of today.

After a change in the program: save the file and reload the world.`,
  );
  D.code(
    s,
    `ROBOTS = 8            # 1 to 24
JOBS = "nearest"      # "turn", "nearest",
                      # "auction" or "best"
PATHS = "blind"       # "blind" or "booked"
ONE_WAY = False       # True: one direction
                      # for every road
                      # "old": experiment 8
ORDERS = 4            # the random number

def bid(robot, box):  # only for "auction"
    return steps(robot.free_at, box.shelf)`,
    5.7, 1.35, 7.03, 4.1, 17,
  );
  D.txt(s, 'From //fleet.py//, comments shortened.', { x: 5.7, y: 5.6, w: 7.03, h: 0.4, fontSize: 15, color: X.G });

  s = D.slide(
    'Title only',
    'Experiments 1 to 4: predict first',
    null,
    `PREDICT (2 min)
Each student writes down one number for each line: how many boxes arrive in 600 steps? Line 1 is the first run. If the world has already run, this guess is on paper before it.

In the browser: choose the number of the experiment. In the program: change the line, save, reload the world.

HINTS, only if somebody asks:
1: what does a robot do if another one stands in the next cell? After the run: who waits for whom?
2: signs make the ways longer. Is that bad?
3: whoever books later drives around the others.
4: twice as many robots. Twice as many boxes?`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Settings', 'Think first'],
      ['**1**  As delivered', 'nothing', 'No rules for the traffic: what happens?'],
      ['**2**  Road signs', 'ONE_WAY = True', 'Are signs enough?'],
      ['**3**  Booked cells', 'ONE_WAY = False, PATHS = "booked"', 'More or fewer boxes than with signs?'],
      ['**4**  Sixteen robots', 'ROBOTS = 16: only signs, only booked, then both', 'Which rule brings the most boxes?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 4.9, 4.33], fs: 18, rowH: [0.5, 0.78, 0.78, 0.78, 0.95] },
  );
  key(s, 'Write down for each one: how many boxes arrive in 600 steps? Then run the experiment.', 0.6, 5.4, 12.13, 0.9, { fs: 19 });

  const E = (k) => M[k],
    rng = (z) => `${n0(z[0])} (${n0(z[1])}–${n0(z[2])})`,
    signs = (k) => `${n0(Z[k].boxes)}, and [[a|${n0(Z[k].stuck / 10)} of 100 halls stop]]`; // 1,000 lists
  s = D.slide(
    'Title only',
    'Experiments 1 to 4: what we measured',
    null,
    `RESULTS (4 min). Show this slide only after the experiments.
"Your hall" is the list of orders in the exercise. Everybody gets these numbers. We ran them in Webots R2027a and without Webots: the same. "Other lists" were run without Webots with the same program. The number is the average, in brackets the range of 90% of 100 lists.

1: 4 boxes, stands still from step 30. All 100 other lists stop, too. WHO WAITS FOR WHOM? Three pairs stand face to face: robots 2 and 4, 3 and 5, 6 and 7. Robot 1 waits behind 2, and robot 8 behind 3.
2: 156 boxes. No other list stops, also not in 1,000 lists. If every road has one direction, robots can block each other only in a ring of roads, and the shortest one has 16 cells, too many for 8 robots. (The way to a table has two directions. There another rule helps: while its table is in use, a robot stays out of the cell in front of it.)
3: 147 boxes. No list stops. A robot that books later drives around the others, 27 cells for each box instead of 25.
4 with signs only: 238. Booked: 226. Both: 263. With 16 robots a full ring is possible, but it did not happen in 1,000 lists.

ARE SIGNS BETTER THAN BOOKING? In this small hall yes, by a few boxes. The signs make the trips longer, but nobody meets anybody. Booking needs no signs, and it knows before the start when each box arrives. Together they bring the most.

THE NEXT QUESTION comes in experiment 8: what if one sign is missing?`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Your hall', 'Other lists of orders'],
      ['**1**  As delivered', '4 boxes, stops at step 30', `${n0(E('blind8').boxes[0])}, and [[a|all halls stop]]`],
      ['**2**  Signs', '**156** boxes', rng(E('fullsigns8').boxes)],
      ['**3**  Booked', '147 boxes', rng(E('booked8').boxes)],
      ['**4**  16 robots, signs', '238 boxes', rng(E('fullsigns16').boxes)],
      ['**4**  16 robots, booked', '226 boxes', rng(E('booked16').boxes)],
      ['**4**  16 robots, both', '**263** boxes', rng(E('fullboth16').boxes)],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.1, 4.13], fs: 18, rowH: [0.48, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  key(s, 'Signs or bookings: with each of them the hall works, and no other list stops. With sixteen robots both together bring the most.', 0.6, 5.35, 12.13, 1.05, { fs: 18 });
  src(s, 'Own measurement in Webots R2027a. Other lists: the same program, average (range of 90%) of 100 lists', 0.6, 6.55);

  s = D.slide(
    'Title only',
    'Experiments 5 and 6: predict first',
    null,
    `PREDICT (2 min)
For experiment 5 let them draw the curve on paper before they measure: boxes upwards, robots to the right. Then they put the measured points on the same paper.

In the program: switch the signs off again after experiment 4, ONE_WAY = False. The control panel does this alone.

Experiment 6: 8 robots, booked. There are two winners: the fastest, and the fairest. The report prints the boxes delivered, the longest time from order to table, and the oldest order that is still open.

HINT for 6: which method lets a box wait at the back?`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Settings', 'Think first'],
      ['**5**  More and more robots', 'ONE_WAY = False, PATHS = "booked", ROBOTS = 1, 4, 8, 12, 16, 24', 'Draw the curve before you measure it'],
      ['**6**  Who gets the box?', 'ONE_WAY = False, PATHS = "booked", ROBOTS = 8, JOBS = "turn", "nearest", "best"', 'Which one is the fastest? Which one is the fairest?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 5.5, 3.53], fs: 18, rowH: [0.5, 1.0, 1.0] },
  );
  key(s, 'In the report look at the boxes delivered, at the **longest** time from order to table, and at the oldest **open** order.', 0.6, 4.25, 12.13, 1.0, { fs: 20 });

  s = D.slide(
    'Title only',
    'Experiments 5 and 6: what we measured',
    null,
    `RESULTS (3 min)
5, YOUR HALL: 24, 84, 147, 196, 226, 245 boxes with 1, 4, 8, 12, 16 and 24 robots. AVERAGE OF 100 OTHER LISTS: 23, 81, 144, 194, 227, 248.
A robot brings about 23 boxes when it is alone, and about 10 when there are 24. Cells driven for each box: 22 with one robot, 42 with 24.

6, YOUR HALL: turn 135 boxes, longest wait 103 steps, oldest open order 88. nearest 147, 341 and 600. best 148, 494 and 600.
AVERAGE OF 100 OTHER LISTS: turn 133 and 109. nearest 144 and 347. best 144 and 353.
So "nearest" and "best" bring almost the same number here. The slide "Forty boxes" explains why. "Turn" is the fairest one and brings about 11 boxes less.

TWO NUMBERS FOR WAITING: the longest wait counts only boxes that have ARRIVED. With "nearest" and "best", an order from the first step is still open after 600 steps in 94 of 100 lists, also in your hall. You see this box only in the line "Oldest order still open". With "turn" this never happened: the oldest open order was 89 steps old on average.

THE LONGEST WAIT differs much from list to list: with "nearest" between 224 and 545 steps (90% of the lists). In these runs the maximum changed much more than the average.`,
  );
  {
    const N = [1, 4, 8, 12, 16, 24];
    bar(s, N.map(String), [['Boxes', N.map((n) => n0(M['booked' + n].boxes[0])), 's']], 0.6, 1.35, 5.95, 4.0, { title: '5: boxes in 600 steps, booked', hi: 295, gap: 50, xt: 'Robots', alt: 'Bar chart: 23, 81, 144, 194, 227 and 248 boxes with 1, 4, 8, 12, 16 and 24 robots' });
    D.table(
      s,
      [
        ['6: jobs', 'Boxes', 'Longest wait of boxes that arrived', 'Halls with an order open since the start'],
        ...[['turn', 'k'], ['nearest', 'a'], ['best', 'a']].map(([k, c]) => [`**“${k}”**`, String(n0(M['jobs_' + k].boxes[0])), `${n0(M['jobs_' + k].wait[0])} steps`, `[[${c}|${M['jobs_' + k].never} of 100]]`]),
      ],
      { x: 6.78, y: 1.45, w: 5.95, colW: [1.35, 0.95, 1.8, 1.85], fs: 17, rowH: [1.1, 0.6, 0.6, 0.6] },
    );
    key(s, 'Your hall differs a little: 24, 84, 147, 196, 226 and 245 boxes in experiment 5.', 6.78, 4.6, 5.95, 0.75, { fs: 16 });
  }
  key(s, 'More robots bring more boxes, but each one brings fewer. The fair rule brings about 11 boxes less, and no order from the start stays open.', 0.6, 5.55, 12.13, 0.85, { fs: 18 });
  src(s, 'Own simulation with the program of the exercise, average of 100 other lists of orders', 0.6, 6.55);

  s = D.slide(
    'Text left',
    'Experiment 7: write a better bid',
    [
      'Set JOBS = "auction" with 8 robots and booked cells. As delivered, a robot bids only its way to the box.',
      'First improvement: a busy robot must say when it will be free. Use the estimate //robot.free_in//.',
      'Second improvement: let no box wait for ever. Use //box.age//.',
      'Predict: how many boxes, and how long is the longest wait? Can you be fast **and** fair?',
    ],
    `THE REAL TASK (4 min)
Do not show the solution yet. All parts are on the slides "What belongs in a bid?" and "The box at the back waits".

robot.free_at: the cell where this robot will be free. robot.free_in: the estimated steps until then, 0 for a free robot. It counts the shortest way and knows no waiting and no detours. In one run half of the estimates were too low, the worst one by 50 steps.
box.shelf: the place of the box. box.age: how many steps ago it was ordered.
steps(a, b): the steps from cell a to cell b without other robots.

A bid may be negative. Only the order of the bids counts.

HOW THE AUCTION OF THE EXERCISE WORKS (a little different from the slide "Let them bid")
1 In every step each robot, also a busy one, names a bid for each open box.
2 The lowest of all bids wins. This robot and this box are out, then the next lowest bid wins, and so on.
3 If the winner is free, it starts. If it is busy, the box stays in the list, and the next step begins with a new auction.
EXAMPLE: R1 is busy for 25 more steps, and then the box is 5 steps away. R2 is free, 18 steps away. As delivered R1 bids 5 and R2 bids 18: R1 wins, but it is busy, so nobody fetches the box now. With free_in it is 30 against 18, and R2 starts.

ONE SOLUTION: return robot.free_in + steps(robot.free_at, box.shelf) - 0.1 * box.age

QUESTIONS WHILE THEY WORK: "What does your number mean for the last box in the corner?" "What happens with 1.0 instead of 0.1?" Then one step of age counts as much as one step of way. On average 136 boxes and a longest wait of 112 steps, close to "oldest first" (133 and 109), but not the same: an order that is one step older and five steps farther away still loses.`,
  );
  D.code(
    s,
    `def bid(robot, box):
    # robot.free_at   cell where it will be free
    # robot.free_in   estimated steps until then
    # box.shelf       where the box stands
    # box.age         steps since it was ordered
    # steps(a, b)     steps from cell to cell
    return steps(robot.free_at, box.shelf)`,
    5.7, 1.35, 7.03, 2.75, 16,
  );
  D.table(
    s,
    [
      ['As delivered', 'Boxes', 'Longest wait of boxes that arrived'],
      ['Your hall', '146', '325 steps'],
      ['100 other lists', String(n0(M.bid_near.boxes[0])), `${n0(M.bid_near.wait[0])} steps`],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [2.6, 1.3, 3.13], fs: 18, rowH: [0.75, 0.5, 0.5] },
  );
  src(s, 'Own measurement in Webots R2027a, and with the same program for 100 other lists', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Fast and fair: what a better bid brings',
    [
      'With //free_in// the robots bring about two boxes more. But in 94 of 100 halls an order from the start is still open.',
      'With ageing the longest wait is 170 steps on average. This costs about three boxes of 145.',
      'Your hall: 148 boxes, but one order is open since the start. With ageing 143 boxes, and the oldest open order is 138 steps old.',
      'Which one is better? The report cannot tell you. The people who wait for the boxes can.',
    ],
    `RESULTS (3 min)
AVERAGE OF 100 OTHER LISTS, in brackets the range of 90%. First the boxes, then the longest wait of all orders, also of those that are still open at the end:
As delivered: 143 boxes (139 to 147), 540 steps (418 to 600).
With free_in: 145 (141 to 149), 598 steps. In 94 of 100 lists an order from the first step is still open.
With free_in and 0.1 x age: 141 (137 to 145), 170 steps (158 to 184).
IF WE COUNT ONLY BOXES THAT ARRIVED: 408, 368 and 170 steps. Then free_in looks better than it is. This is why the report also prints the oldest order that is still open.

YOUR HALL (Webots), boxes, longest wait of the boxes that arrived, oldest open order: 146, 325, 542; 148, 428, 600; 143, 169, 138.
A maximum of one run is mostly chance. In your hall the second number goes up with free_in, on average it goes down.

OTHER DISCOUNTS (average of 100 lists): 0.05: 143 boxes, 229 steps. 0.2: 139 boxes, 136 steps. 0.4: 137 boxes, 120 steps. 1.0: 136 boxes, 112 steps.

GOING FURTHER, for fast students: take two packing tables away (STATIONS in tools.py). How many robots are useful now? Or write a rule for "blind", only for this simulation: who has waited ten steps drives to a free cell beside it, waits there for five steps, and goes on. Does it save the hall?`,
  );
  {
    const L = ['as delivered', '+ free_in', '+ free_in and age'], K = ['bid_near', 'bid_free', 'bid_aged'];
    bar(s, L, [['Boxes', K.map((k) => n0(M[k].boxes[0])), 's']], 5.7, 1.35, 7.03, 2.0, { title: 'Boxes delivered in 600 steps', hi: 190, gap: 70 });
    bar(s, L, [['Steps', K.map((k) => n0(M[k].longest[0])), 'a']], 5.7, 3.35, 7.03, 2.0, { title: 'Longest wait in 600 steps, open orders included', hi: 780, gap: 70 });
  }
  D.code(s, `return (robot.free_in - 0.1 * box.age
        + steps(robot.free_at, box.shelf))`, 5.7, 5.55, 7.03, 0.85, 15);
  src(s, 'Own simulation with the program of the exercise, average of 100 other lists', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Experiment 8: which sign is missing?',
    null,
    `PREDICT (2 min)
THE STORY: these are the signs of last year. The hall worked in the first test, and everybody was happy. Weeks later it stood still one morning.

It is a true story. The first version of this exercise had these signs, and we did not know it.

In the browser: experiment 8 has three buttons. In the program: first back to JOBS = "nearest" and PATHS = "blind". Then ONE_WAY = "old", then ORDERS = 9, then ORDERS = 4 and ROBOTS = 16.

HOW TO FIND IT: small arrows show the direction of each road, on the board in the 3D world and on the map of the control panel. Look for a piece of road without an arrow. Or look where two robots stand face to face.

FOR FAST STUDENTS: the rule is the function one_way_ok in tools.py.`,
  );
  D.table(
    s,
    [
      ['Run', 'Settings', 'Think first'],
      ['**A**', 'ONE_WAY = "old"', 'Eight robots, the same random number as before. Does the hall stop?'],
      ['**B**', 'ONE_WAY = "old", ORDERS = 9', 'Only the random number is new, so other orders come. Can this matter?'],
      ['**C**', 'ONE_WAY = "old", ROBOTS = 16', 'More robots, the first random number again. What do you expect?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.9, 4.9, 6.33], fs: 18, rowH: [0.5, 0.78, 0.78, 0.78] },
  );
  key(s, 'Two robots can still meet face to face. Between which two rows of cells is an arrow missing?', 0.6, 4.65, 12.13, 0.9, { fs: 19 });

  s = D.slide(
    'Title only',
    'Experiment 8: a test can pass by luck',
    null,
    `RESULTS (4 min)
A: 156 boxes, exactly as many as with complete signs. Nothing looks wrong.
B: 39 boxes, the hall stands still since step 176. With complete signs and the same random number 143 boxes arrive. (The first 26 orders are the same in both runs. Later ones differ, because a new order never comes for a shelf that is still in use.)
C: 46 boxes, stands still since step 140. With complete signs 238.

THE MISSING ARROWS: between the middle road (row 6) and the cell above it (row 7), in every aisle and in the lane at the tables. There both directions are allowed, and two robots can meet face to face.

TALK ABOUT RUN A. After this one test a student would say: "The signs are fine." With 1,000 other lists 32% of the halls stop with 8 robots, and 77% with 16. "Stops" means that no robot moves any more. In 2% (8 robots) and 6% (16 robots) of the lists some robots block each other for ever, and the rest goes on working. The panel counts them in the column "Robots that block each other". A single good result is an example, not a proof (E4).

HOW MANY TESTS? If 32 of 100 mornings go wrong, five good mornings in a row still happen in 15 of 100 cases (0.68 x 0.68 x 0.68 x 0.68 x 0.68 = 0.15).

BETTER THAN MANY TESTS: a reason. With complete signs robots can block each other only in a ring of roads, and eight robots cannot fill one. The tables have their own rule (see the slide with the 200 starts). This is a proof for this hall.`,
  );
  D.table(
    s,
    [
      ['Old signs', 'What we measured', 'With complete signs', '1,000 other lists, old signs'],
      ['**A**  8 robots', '[[k|156 boxes]]', '156 boxes', signs('hall 8 gap')],
      ['**B**  8 robots, ORDERS = 9', '[[a|39 boxes, stops at step 176]]', '143 boxes', 'the same as A'],
      ['**C**  16 robots', '[[a|46 boxes, stops at step 140]]', '238 boxes', signs('hall 16 gap')],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 3.6, 2.13, 3.3], fs: 17.5, rowH: [0.5, 0.75, 0.75, 0.75] },
  );
  key(s, 'The arrows between the middle road and the cell above it are missing, in every aisle. Run A does not show it.', 0.6, 4.4, 12.13, 0.9, { fs: 19 });
  D.txt(s, 'Many tests help. A **reason** helps more: with complete signs eight robots cannot fill a ring, so they cannot block each other.', { x: 0.6, y: 5.5, w: 12.13, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own measurement in Webots R2027a. Other lists: the same program', 0.6, 6.55);

  // ════════════════ closing
  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (3 min)
Let a student give an example for each sentence before you explain it.

1 The three robots and three boxes: 26 or 20. And the box at the back.
2 The booking table. And the signs: with a small gap 25 of 200 halls stopped, with complete signs or with bookings none.
3 151 of 200 halls against 0: the same plans, once with times and once with an order.
4 Base and horizon, the last will, the levels of control.
5 One start, one film, one list of orders: an example. Many starts with their spread: a result.

THE ANSWER FOR THE NEWCOMER: ten robots, forty boxes, narrow aisles. Who does what? The lowest bid, with a discount for waiting. Who waits? The one that booked later. How do robots of different makers understand each other? With one format for messages, and with adapters for the rest.

NEXT: E2, robots and people. People do not book their cells.`,
  );
  takeaway(s, [
    ['E1.3', 'Look at the whole team, not at the nearest box. And let no box wait for ever.', X.T],
    ['E1.4', 'Book the cell **and** the time. Whoever books later drives around the others.', X.A],
    ['E1.4', 'Plans fail when robots are late. Keep the order at the crossings, and forget the clock.', X.A],
    ['E1.6', 'A robot drives only where the way is released. People are protected by the robot itself, not by the radio.', X.S],
    ['All', 'One good run is an example. Test many starts, and show how much they differ.', X.INK],
  ]);

  H.quiz(
    [
      {
        name: 'jobs and ways',
        ask: [
          'Robot 1 needs 2 s to box A and 3 s to B. Robot 2 needs 4 s to A and 9 s to B. Total with “smallest number first”? Best total?',
          'R1 is free in 20 s and then 4 s away. R2 is free now and 22 s away. The bid counts time. Who wins? The box has waited for a long time: does the discount for age change the winner?',
          'Two robots stand in neighbouring cells. Each one has booked the cell of the other for the next step. No cell is booked twice. Why is the plan still wrong?',
          'Three robots in a hall with 100 cells: how many situations are there **at most**?',
        ],
      },
      {
        name: 'late robots, lifts, messages',
        ask: [
          'The plan says “B crosses at step 5”. Robot A, which should cross before, is three steps late. Which other kind of plan would still work?',
          'A lift ride takes 60 seconds, and there are 45 rides per hour. For how many per cent of the time is the lift busy? And with 57 rides?',
          'A robot loses the radio. Two more nodes are released, four more are in the horizon. Where does it stop?',
          'Which orders may arrive twice without harm: “drive to table 3”, “two metres forward”, “one more box”, “drive at most 0.5 m/s”?',
        ],
      },
    ],
    [
      'Smallest first: 2 + 9 = **11**. Best: 3 + 4 = **7**.',
      'R1 bids 24, R2 bids 22: **R2** wins. The discount is the same for both robots, so the winner stays the same.',
      'They would drive through each other: a **conflict on the edge**. The program must also compare the moves.',
      '100 × 100 × 100 = **1,000,000**.',
      'A plan with an **order**: “B crosses after A.” Then B waits until A has left the crossing.',
      '45 × 60 s = 45 minutes: **75%**. With 57 rides: **95%**, and the queue becomes very long.',
      'At the **second** of the two released nodes, the end of its base. It must not enter the horizon.',
      '“Drive to table 3” and “at most 0.5 m/s”. The other two say how much **more**.',
    ],
    `ANSWERS (3 min)
1 Smallest first takes 2 (robot 1, box A), then only 9 is left.
2 20 + 4 = 24 and 0 + 22 = 22. The discount belongs to the box, not to the robot. It changes which BOX is given out first.
3 The slide "Three ways to be in the way".
4 The number grows by the factor 100 with every robot. If two robots may not share a cell, 100 x 99 x 98 = 970,200 are left.
5 The price: A must tell B when it has left the crossing.
6 For those who read E1.G19: the average waits are 90 s and 9.5 minutes.
7 The safety function can stop it earlier.
8 An order is idempotent if it says how the world should be afterwards.`,
  );

  D.terms(
    [
      ['Assignment problem', 'Every robot gets one job, every job one robot, and the total cost is as small as possible.', 'E1.3'],
      ['Greedy', 'A rule that always takes what looks best at this moment, without looking at what is left for the others.', 'E1.3'],
      ['Auction, bid', 'Each robot says what a job would cost it (the bid). The lowest bid gets the job.', 'E1.3'],
      ['Starvation', 'A job or a robot never gets its turn, because others are always preferred.', 'E1.3'],
      ['Ageing', 'A rule against starvation: whoever has waited longer gets a better place in the order.', 'E1.3'],
      ['Conflict', 'Two plans do not fit together: two robots in one cell, or two robots that change places.', 'E1.4'],
      ['Deadlock', 'Robots or programs wait for each other in a ring. Without help from outside they wait for ever.', 'E1.4'],
      ['Reservation table', 'A list that says which robot has booked which cell for which step.', 'E1.4'],
      ['Prioritised planning', 'The robots plan one after the other. Each one plans around the bookings of the earlier ones.', 'E1.4'],
      ['Complete (of a method)', 'The method finds a plan whenever a plan exists.', 'E1.4'],
      ['Well-formed hall', 'A hall in which all places where robots start or stay lie beside the road and never block the way of others.', 'E1.4'],
      ['Multi-agent path finding', 'Find ways for many robots on one map so that no two are in conflict. Short: MAPF.', 'E1.4'],
      ['Conflict-based search', 'Each robot plans alone. For each conflict the program tries both repairs and goes on with the smaller total.', 'E1.4'],
      ['Priority inheritance', 'An important robot lends its rank to the robot that is in its way, so that this one can make room.', 'E1.4'],
      ['Fleet manager', 'The program that gives jobs, ways and releases to all robots of a fleet. In VDA 5050: fleet control.', 'E1.6'],
      ['VDA 5050', 'A free standard from Germany for the messages between one fleet manager and robots of different makers.', 'E1.6'],
      ['Open-RMF', 'Free software that connects several fleets with each other and with the doors and lifts of a building.', 'E1.6'],
      ['Node, edge', 'A node is a point on the map where a robot can stop or do something. An edge is the way between two nodes.', 'E1.6'],
      ['Base', 'The part of an order that is released. The robot may drive it, also without contact.', 'E1.6'],
      ['Horizon', 'The part of an order that is planned but not released. The robot must not enter it.', 'E1.6'],
      ['Last will', 'A message that a robot leaves with the broker. The broker sends it if the connection breaks.', 'E1.6'],
      ['Adapter', 'A small program that translates between a fleet, a door or a lift and the common system.', 'E1.6'],
      ['Utilisation', 'The share of the time in which a machine is busy. Near 100% the queue becomes very long.', 'E1.6'],
      ['Idempotent', 'An order that has the same result, whether it is done once or several times in a row.', 'E1.6'],
    ],
    `WORDS OF THIS LECTURE
For reading at home, or as a quiz: one student reads the explanation, the others say the word.

The words are also in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Who does what', ids: ['kuhn1955', ['crouse2016', 'The method inside SciPy'], 'scipy_lsa', 'smith1980'] },
      { head: 'Passing each other', ids: ['hart1968', 'silver2005', 'cap2015', 'sharon2015', 'okumura2019', 'okumura2022', 'honig2019', 'li2021', 'arita2026', 'movingai', 'robotrunners2026'] },
      { head: 'Fleets in companies', ids: ['wurman2007', 'amazon2025', 'agaskar2025'] },
      { head: 'Fleet management', ids: ['vda5050', 'vda2026press', 'rayner2026', 'iso3691-4-2023', 'mqtt311', 'openrmf_book', 'openrmf2026', 'cgh2022'] },
      { head: 'Go deeper', ids: ['lagoudakis2005', 'bertsekas1988', 'yu2013', 'coffman1971', 'kendall1951', 'little1961', 'akkoyunlu1975'] },
      { head: 'Programs, icons', ids: ['tabler'], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures and animations were drawn, simulated or rendered by us',
          'All numbers without a source come from our own programs. The assumptions are in the notes of each slide',
          'The numbers of the hall come from the program of the exercise with 100 to 1,000 random lists of orders. 20 settings were checked in Webots R2027a',
        ],
      },
    ],
    `SOURCES
The best first article about warehouses with many robots is still the one by Wurman, D'Andrea and Mountz (2007 in the list).

Figures and animations not listed here were drawn, simulated or rendered for this course.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).

The calculations can be repeated with the programs in the folder E1: E1_part2_numbers.py, E1_part2_ten_robots.py, E1_part2_warehouse_many_starts.py, E1_part2_signs.py, E1_part2_second_road.py, E1_part2_paths.py and E1_part2_measure_exercise.py.`,
  );
};
