// Deck E4, part b: topics E4.2 "Integration and finding a fault" and E4.3 "Buy or build"
module.exports = async (H, J, L) => {
  const { D, X, A, G, S, md, src, opener, lines, big, HX } = H;
  const { bar, key, keyR, AMB } = L;
  let s;

  // ═════════════════════════════ E4.2
  D.section('E4.2 Integration and finding a fault', 'E4.2');

  s = opener(
    'E4.2',
    'Why do the parts not work together?',
    ['On paper the robot fits. Now the parts meet for the first time. This step is called **integration**.'],
    'About 43 minutes',
    `TRANSITION (1 min)
The robot hangs in the air, taken apart. The white dots are electric current and messages that run through the cables. Count the connections: nine cables for this small robot, and each cable has two ends, a plug, a voltage, a language and an owner.
Ask: "Where would you look first if nothing moves?" Collect the answers. Programmers often say: in the program. People from the workshop often say: at the plugs.`,
  );
  await D.fit(s, G + 'E4_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot in pieces with glowing cables, light dots run along the cables');

  s = D.slide(
    'Text top',
    'Interface: the place where two parts meet',
    ['An **interface** is a promise of two sides. Five things must be clear.'],
    `INTERFACES (3 min)
Go through the five lines. For each one ask for an example from the students' own projects.
FORM: the cheapest check is a cardboard model at full size.
POWER: a plug that can be turned around will be turned around one day.
DATA: metres or millimetres, degrees or radians, which byte comes first, which direction is positive.
TIME: the laser sends 10 times per second, the program expects 20. Who waits? What happens if a message is missing?
SILENT ASSUMPTIONS are dangerous because they are not written down. The next slides show a famous one.
FOR MACHINE LEARNING: a network has an interface too: size of the picture, order of the colours (RGB or BGR), values from 0 to 1 or 0 to 255. If this is wrong, the network does not crash. Its answers become worse.`,
  );
  D.table(
    s,
    [
      ['Interface', 'What must be clear', 'What happens if it is not'],
      ['**Form**', 'Holes, screws, space for a hand and a tool', 'The battery fits, but not with its plug'],
      ['**Power**', 'Voltage, highest current, plus and minus, plug', 'Smoke, or a restart'],
      ['**Data**', 'Units, order, names, positive direction', 'It turns left when it should turn right'],
      ['**Time**', 'How often, how old, what if nothing comes', 'It drives on with an old picture'],
      ['**Silent assumptions**', 'Everything that seems too obvious to write down', 'Ariane 5, on the next slides'],
    ],
    { x: 0.6, y: 2.05, w: 12.13, colW: [2.8, 4.9, 4.43], fs: 18, rowH: [0.52, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );

  s = D.slide(
    'Text left',
    'One page that both sides sign',
    [
      'Write one page for each interface **before** the parts are built. Both sides sign it.',
      'The last lines are easily forgotten: what if the camera is silent, and who decides about changes?',
      'With this page, each side can test alone. If something changes, the page changes first.',
    ],
    `AN INTERFACE SHEET (2 min)
The example is the camera of the courier. The numbers are the ones of the time budget: 30 pictures per second are one every 33 ms.
PRACTICE for a project: one page per interface, in the same folder as the program, under version control (E4.6).
Programmers know the idea from the description of an API. ROS 2 message types (C1.1) fix the names and types of the fields. They do not fix how often the message comes, and units stand only in comments.
ONE MORE LINE for a real sheet: 30 pictures arrive, the network looks at 12. Write down that the computer always takes the newest picture and throws the others away (E4.1).
THIS SHEET WATCHES ONLY THE CAMERA. The network behind it can hang while new pictures still arrive. So the next interface, network → motor board, needs its own limit. Each answer carries the time of its picture. In normal work this picture is at most 0.033 + 2 x 0.11 = 0.25 seconds old. A small separate program on the motor board brakes if it is older than 0.4 seconds, or if no answer comes at all. The way until the robot stands is then 1.2 x (0.4 + 0.07) + 0.72 = 1.28 metres, less than the allowed 1.40. The check must not run inside the network program: if that program hangs, the check would hang too.
QUESTION: "What would you add for the interface between frame and battery?" Size, screws, mass, where the hand goes, how it is secured.`,
  );
  D.table(
    s,
    [
      ['Camera → computer', 'Promise'],
      ['Plug', 'USB, with a screw lock'],
      ['Power', '5 V, at most 0.5 A'],
      ['Message', 'Picture, 640 × 480, colours in the order RGB'],
      ['How often', '30 per second, with the time of the picture'],
      ['If it is silent', 'After 0.2 s the computer brakes'],
      ['Changes', 'Only with both names: Ada, Mert'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.5, 4.53], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  keyR(s, 'What does **your** part promise, and what does it expect?', 5.75, 0.8, 18);

  s = D.slide(
    'Text left',
    'A silent assumption: Ariane 5, 1996',
    [
      'The new rocket Ariane 5 used a navigation unit from the older Ariane 4, where it had worked well.',
      'One number in it grows with the sideways speed. It had to fit into 16 bits with a sign, at most 32,767. On the path of Ariane 4 it always did.',
      'Ariane 5 flew a different path. After about **37 seconds** the number was too large. The navigation unit and its backup stopped. The main computer then steered with wrong data, and the rocket was lost.',
      'The written requirements did not contain the new path.',
    ],
    `ARIANE 501, 4 June 1996, first flight (2 min). Source: the report of the inquiry board.
WHAT HAPPENED: the inertial reference system converted a 64-bit floating-point number, related to the horizontal velocity, into a 16-bit signed integer. The value was too large. There were two such units. The backup failed first, the active one 0.05 seconds later, for the same reason: same program, same data. The active unit then sent an error report, and the main computer read it as flight data and turned the nozzles fully. About 39 seconds after the start the rocket broke up.
The function that failed was needed before the start. On Ariane 4 it had to run on for about 40 seconds. On Ariane 5 it had no purpose after the start.
The report recommends tests with as much real equipment as feasible, and with the real path of the flight.
TWO IDEAS FOR LATER
A spare part with the same fault does not help (common cause, E4.5).
The part had been tested, but not with the data of its new place.
The picture shows the idea. The curves are not flight data.`,
  );
  await H.fig(s, A + 'E4_topic2_ariane.png', 'Drawing: a number grows over time. For Ariane 4 it stays below the limit of 16 bits with a sign, for Ariane 5 it crosses the limit after about 37 seconds', {
    key: 'Tested in the old rocket. **Not tested for the new one.**',
    src: D.cite('ariane1996') + '. Own drawing.',
  });

  s = D.slide(
    'Text left',
    'One part after the other, not all at once',
    [
      'Twelve parts, and it does not work. Which **two** of them do not fit? There are 66 possible pairs.',
      'Add one part after the other and test each time. Then only pairs with the **newest** part are suspects, at most eleven.',
      'So start with a robot that can do almost nothing: battery, one motor, one button. It drives on the first day. Then it grows.',
      'Small steps feel slow. The search at the end is much shorter.',
    ],
    `STEP BY STEP (3 min)
LEFT: everything is put together on the last day. Every line is a pair of parts that never met before.
RIGHT: after each new part a short test. Green lines are pairs that have already worked together. Violet lines are the new suspects.
THE NUMBER OF PAIRS grows with the square: 12 parts: 66. 20 parts: 190. 50 parts: 1,225.
IN SOFTWARE this is called continuous integration: every small change is put together with everything else on the same day, and automatic tests run (lecture C1.7).
A SMALL COMPLETE CHAIN FIRST: button, message, computer, motor board, motor, each as basic as possible. Then replace the parts one by one. In machine learning: first the complete pipeline with a trivial model, then the better model.
CLASS QUESTION: "Which part would you add last?" A good answer: the one that costs most when it burns.
LIMIT: some faults need three parts at the same time, or a certain temperature. Pairs do not find them.`,
  );
  await D.fit(s, G + 'E4_topic2_bang.gif', 5.7, 1.35, 7.03, 4.31, 'Animation: left all 66 pairs of twelve parts are suspects, right one part is added after the other');
  D.card(s, 5.7, 5.76, 7.03, 0.85);
  D.eq(s, 'E4_eq_pairs', 5.8, 5.76, { fs: 17, w: 6.8, h: 0.85 });

  s = D.slide(
    'Title only',
    'Five checks before the first start',
    null,
    `THE FIRST START (3 min)
For small robots with a battery of up to 24 volts. Do the checks in this order, with two people: one reads, one does it.
1. LOOK, with the battery out. Pull each cable gently. Loose strands of copper and screws that fell into the robot cause short circuits.
2. MEASURE with the battery and every other supply disconnected, all fuses in and all switches on: the resistance between plus and minus. Never measure ohms at a battery or at anything with voltage: this can destroy the meter and burn your hand. Close to zero ohms means a short circuit. Capacitors charge from the instrument, so wait until the number is steady.
3. POLARITY: check the voltage and the sign at the open plug, before the device is connected. The meter is set to volts, its red lead is in the socket for volts, and the two tips never touch each other. Then take the battery out again before you connect the device.
4. ELECTRONICS FIRST: the plug of the motor branch is pulled. A laboratory supply with a current limit takes the place of the battery. If the current is much larger than in the power budget, switch off.
5. EMERGENCY STOP: with the battery out, put the robot firmly on a stand, wheels free. Then connect the battery and step back: hands, hair and tools away from the wheels. One motor after the other, slowly. Then press the stop while a wheel turns. No wheel stops at once. Before the test, write down how long it may turn. After the stop it must stay off until a person resets it and starts it again.
Before somebody touches the robot again: battery out, and check that nothing moves. The emergency stop alone is not enough.
This goes with the checks before the first day outside in A5.4.

DANGER: a battery can deliver hundreds of amperes. Take off rings, never work on the wiring while the battery is connected, charge only with the right charger and under supervision.
Chargers and everything on the mains side are not for this course: a qualified person does this work.`,
  );
  D.table(
    s,
    [
      ['Check', 'How', 'Stop if'],
      ['**1  Look**', 'Battery out. Follow every cable', 'a plug is loose, a wire is bare'],
      ['**2  Short circuit**', 'Battery out, switches on. Ohms between plus and minus', 'the value is close to zero'],
      ['**3  Plus and minus**', 'Measure at the open plug, no device connected', 'sign or voltage is wrong'],
      ['**4  Electronics**', 'Motors disconnected, supply with a current limit', 'it takes far more than planned'],
      ['**5  Emergency stop**', 'Robot on a stand, hands away. One slow motor, then press the button', 'it turns longer than planned, or starts again'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 5.5, 3.88], fs: 18, rowH: [0.52, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  key(s, 'For small robots with up to 24 volts. **Mains voltage is work for a qualified person.**', 5.8, 0.8);
  D.deeper(s, 'E4.G2', 'The electrical drawing');

  s = D.slide(
    'Text left',
    'Six details of a good cable',
    [
      '**1  Fuse** as close to the battery as possible. It protects the cable.',
      '**2  Plug** that fits only one way, with a lock.',
      '**3  Cable tie** before the plug, so that a pull goes into the frame.',
      '**4  Name** at both ends, the same as in the drawing.',
      '**5  Loop** of spare length, for movement and repairs.',
      '**6  Distance** between signal cables and motor cables.',
      'A robot shakes all day. A plug without a lock will come **loose**.',
    ],
    `CABLES (3 min)
Go through the numbers in the drawing.
1. FUSE: it protects the wire behind it, and nothing in front of it. So it sits as close to the battery as possible. A person who has learned it chooses the fuse and the wire. What you prepare for this person: E4.G2.
2. PLUG: if a plug can be put in the wrong way, one day somebody will do it.
3. STRAIN RELIEF: with the battery out, pull at the cable. The force must go into the frame, not into the plug.
4. LABEL: M3 at both ends. After six months you will be glad.
5. LOOP: a cable that is exactly long enough is too short. At a joint, bend it over a large radius.
6. DISTANCE: strong currents that change fast disturb small signals. If the cables must cross, then at a right angle. Three slides later we see it.
DEMONSTRATION without equipment: take the charger of a laptop, not connected to the mains. Find the soft sleeve at the plug, the plug that fits only one way, and the label.
ASK: "Which of the six would have helped the student team?" None of them. Their fault comes on the next slide.`,
  );
  await D.fit(s, A + 'E4_topic2_cables.png', 5.7, 1.35, 7.03, 4.95, 'Drawing of a wiring with fuse, one-way plug, cable tie, labels, loop and separated signal cable, numbered 1 to 6');

  s = D.slide(
    'Text left',
    'It restarts when it starts to drive',
    [
      'Back to the student team. A motor that does not turn yet is only a long copper wire. For a moment the current is **many times larger** than later.',
      'This current also flows through the battery, the cable and the plugs. There it loses voltage: current times resistance.',
      'At the plug only **17.4 volts** are left. The computer needs 19, and it restarts.',
      'Both teams are right: the motors work, and the computer works.',
    ],
    `VOLTAGE UNDER LOAD (3 min)
The formula is Ohm's law, known from A5.3: U = U0 - R x I. R is the resistance of everything on the way: battery, cable, plugs.
NUMBERS: 25 V, 0.25 ohm, 30.5 A. The loss is 7.6 V, and 17.4 V are left.
WHERE DO 30.5 A COME FROM? Four motors with 2.4 ohm each, side by side 0.6 ohm. Together with 0.25 ohm on the way: 25 V / 0.85 ohm = 29 A, plus 1.5 A of the electronics (calculated exactly in E4.G3).
When the motors turn, they produce a voltage of their own against the battery (A4). The current falls.
DEMONSTRATION: in some old houses the light becomes darker for a moment when the refrigerator starts. The reason is the same.
Computers that take 24 V directly, or through a good converter, tolerate more. Read the lowest allowed voltage in the data sheet.`,
  );
  await H.fig(s, A + 'E4_topic2_circuit.png', 'Circuit: battery with 25 volts, 0.25 ohm on the way, motors at rest and electronics take 30.5 amperes together, 17.4 volts are left for the computer', {});
  D.card(s, 5.7, 5.2, 7.03, 1.35);
  D.eq(s, 'E4_eq_drop', 5.8, 5.2, { fs: 17, w: 6.8, h: 0.75 });
  D.txt(s, 'U: voltage at the plug, U₀: battery without load, R: resistance on the way, I: current', { x: 5.95, y: 5.92, w: 6.6, h: 0.55, fontSize: 15, color: X.G, align: 'center', valign: 'middle' });

  s = D.slide(
    'Text left',
    'A thicker cable and a soft start',
    [
      'The voltage is too low for only **39 thousandths of a second**. A hand-held meter is too slow to show it. A recording with 1,000 values per second does.',
      'Two things help:',
      '**A thicker, shorter cable** has less resistance.',
      '**Soft start:** the program raises the power of the motors within 0.3 seconds.',
      'With both, the voltage stays above 23 volts. A few lines of software solve half of a hardware problem.',
    ],
    `HOW TO REPAIR IT (3 min)
LEFT: full power at once, 0.25 ohm. Lowest value 17.4 V, below 19 V for 39 ms.
RIGHT: 0.08 ohm, and the program raises the power over 0.3 s. Lowest value 23.8 V.
EACH ALONE in the same model: soft start with the thin cable 21.7 V, thick cable without soft start 22.0 V. Both would help already.
The curves are calculated with a simple motor model (E4.G3). A5.3 calculates the same for a smaller robot: 41 ms below the limit.

WHY IS IT DIFFICULT TO FIND? The computer team says: "We have a hardware problem." The motor team says: "Your computer crashes, that is software." The fault lives only while both work together.
HOW DO YOU FIND IT? Three hints: it happens when the robot STARTS. It happens more often when the battery is half empty. It does not happen when the computer has its own supply. The last test takes a few minutes. Change the wiring only with the battery out. The second supply must have the voltage that the computer needs, and a current limit.
A third way: a converter with a small energy store for the computer.
ASK: "Would a larger battery help?" A little, because its inner resistance is smaller. The thin cable stays.`,
  );
  await H.fig(s, G + 'E4_topic2_drop.gif', 'Animation: with a thin cable the voltage drops below 19 volts and the computer restarts, with a thick cable and soft start it keeps running', {
    key: 'It happens **only at the start**: this is the hint.',
    src: 'Own calculation, four motors with 2.4 ohm each, without load.',
    fs: 17,
  });
  D.deeper(s, 'E4.G3', 'Voltage, ground, noise');

  s = D.slide(
    'Text left',
    'Noise jumps from cable to cable',
    [
      'The motor board switches its current thousands of times per second. Each time, a short **spike** can appear in the cables beside it.',
      'A wheel sensor sends pulses. The robot counts them and knows how far it has driven.',
      'A spike can look like a pulse. In our simulation the robot counts **33 pulses, and only 24 were sent**. It believes that it has driven farther.',
    ],
    `INTERFERENCE (2 min)
The curve is simulated. Above the dashed line the receiver reads 1, below it 0. A spike that crosses the line is counted as a pulse.
WHERE DO SPIKES COME FROM? A current that changes fast has a magnetic field that changes fast, and this pushes a voltage into every loop of wire nearby. Numbers in E4.G3.
HOW DO YOU NOTICE IT? The fault appears only while the motors run, and it becomes stronger with their power. Compare with the motor power disconnected and checked, and the robot on a stand: only the electronics run, and a person turns the wheel slowly by hand. Then the count is right.
NEXT SLIDE: a better way than distance alone.`,
  );
  D.img(s, A + 'E4_topic2_spikes.png', 5.7, 1.35, 7.03, 2.273, 'Signal of a wheel sensor with spikes. Some spikes cross the threshold and are counted as pulses: 33 counted, 24 sent');
  D.txt(s, 'What helps', { x: 5.7, y: 3.82, w: 7, h: 0.35, fontSize: 18, bold: true });
  H.rows(
    s,
    [
      ['Distance', 'Signal cables leave the motor on the other side', X.S],
      ['Right angle', 'If they must cross, then like a plus sign', X.S],
      ['Shield', 'A metal coat around the cable', X.S],
      ['Two wires', 'Next slide', X.OK],
    ],
    5.7,
    4.25,
    7.03,
    0.5,
    0.08,
    1.9,
    { f1: 17, f2: 16 },
  );
  src(s, 'Own simulation.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Two twisted wires: subtract the noise',
    [
      'One wire carries the signal, the other its **mirror image**: when one goes up, the other goes down.',
      'A spike hits both wires in almost the same way. The receiver takes the **difference**. What is equal in both disappears, and the signal stays.',
      'The two wires are **twisted**, so that each of them is sometimes nearer and sometimes farther from the source.',
      'Ethernet, USB data lines and CAN, the bus in cars and many robots, use such pairs.',
    ],
    `DIFFERENTIAL SIGNALS (2 min)
UPPER PICTURE: one wire, 33 pulses counted.
LOWER PICTURE: teal and violet are the two wires. Both have the same spikes. Teal minus violet (green) is clean: 24 sent, 24 counted. In the simulation the two spikes are almost equal. In a real cable a small rest stays.
Noise-cancelling headphones also subtract, but they must first measure the noise and calculate its mirror image.
SAME IDEA ELSEWHERE: a comparison with a control group in medicine subtracts what is the same in both groups.
TWO DIFFERENT IDEAS: "twisted" describes the cable, "signal and mirror image" describes the way of sending. They are used together.
The pair has limits: a simple receiver accepts only a certain voltage between the two devices, so they need a common ground (E4.G3). Ethernet has small transformers at both ends and does not need it.`,
  );
  await H.fig(s, G + 'E4_topic2_noise.gif', 'Animation: spikes are counted as pulses in a single wire, the difference of two twisted wires stays clean', {
    key: 'Make the noise **the same twice**, then subtract.',
    src: 'Own simulation.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'Radio is disturbed too: distance helps',
    [
      'The depth camera runs, and the Wi-Fi becomes bad. Can a USB plug disturb a radio?',
      '**Yes.** Intel measured it: USB 3 devices send out noise around 2.4 GHz. Many wireless mice and Wi-Fi networks use the same band.',
      'In one test a mouse did not answer while its receiver was plugged in right above a USB 3 stick. With an extension cable the receiver was moved to the other side of the laptop. The mouse worked again.',
      'Also use the 5 GHz band if you can.',
    ],
    `USB 3 AND RADIO (2 min)
Source: Intel white paper, April 2012. The test used a laptop with a USB 3 flash drive and a wireless mouse at 2, 3 and 5 feet (0.6, 0.9 and 1.5 m).
Receiver directly above the USB 3 port with the drive: no response at all three distances. Receiver on the opposite side of the notebook with an extension cable: OK at all three.
The noise floor in the 2.4 GHz band rose by nearly 20 dB close to the device. A better shield helped, but did not remove all noise.
Newer devices may be better shielded. Test your own robot: Wi-Fi speed with the camera off and on.
This is a good example of a fault that no program can explain.`,
  );
  await H.fig(s, A + 'E4_topic2_usb.png', 'Two drawings: with the receiver right beside a USB 3 stick a wireless mouse does not answer at 0.6, 0.9 and 1.5 m; with the receiver on the other side it answers at all three', {
    key: 'Move the antenna **before** you change the program.',
    src: 'Own drawing after the test in ' + D.cite('intel2012usb3') + '.',
  });

  s = D.slide(
    'Title only',
    'Find a fault in five steps',
    null,
    `A METHOD (3 min)
This slide answers the second half of our question: how do I find out?
1. MAKE IT COME BACK. A fault that you cannot repeat cannot be tested. When, where, how often? Ten attempts, count.
2. WRITE what you expect and what you see, with numbers. "It is slow" is not enough. "The picture arrives after 0.4 s instead of 0.1 s."
3. CUT IN HALF: next slide.
4. ONE CHANGE at a time. If you change three things and it works, you do not know why, and tomorrow the fault may be back.
5. PROVE IT. Take the repair out: does the fault return? Put it back: does it disappear? Each change with the battery out, and only for a fault that cannot hurt anybody. How many good runs you need when a fault comes only sometimes: E4.G4.
A NOTEBOOK with time, change and observation belongs to all five steps.
Changing one thing at a time is called an ablation in papers about machine learning.`,
  );
  [
    ['1', 'Repeat it', 'When, where, how often? Try ten times and count.', X.T],
    ['2', 'Write it down', 'What did you expect? What do you see? With numbers.', X.S],
    ['3', 'Cut in half', 'Measure in the middle. Which half is still good?', X.OK],
    ['4', 'Change one thing', 'Only one. Then test again.', X.A],
    ['5', 'Prove it', 'Take the repair out: does the fault come back?', X.INK],
  ].forEach((r, i) => {
    const x = 0.6 + i * 2.456;
    D.card(s, x, 1.5, 2.3, 3.9);
    D.dot(s, x + 0.7, 1.75, 0.9, r[3], r[0], { fs: 30 });
    D.txt(s, r[1], { x: x + 0.12, y: 2.9, w: 2.06, h: 0.72, fontSize: 20, bold: true, align: 'center', valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.15, y: 3.72, w: 2.0, h: 1.55, fontSize: 17, align: 'center' });
    if (i < 4) D.line(s, x + 2.32, 3.4, x + 2.45, 3.4, { arrow: true, w: 2.5, color: X.INK });
  });
  key(s, 'If you do not know **why** a fault went away, expect it to come back.', 5.7, 0.85, 20);
  D.deeper(s, 'E4.G4', 'Faults that come and go');

  s = D.slide(
    'Text left',
    'Step 3: cut the problem in half',
    [
      'You press the button, and the wheel does not turn. Between them there are 16 stations: plug, cable, board, message, program, motor … Where do you measure first?',
      '**In the middle.** Is the signal still good at station 8? Then the first half is fine. Now take the middle of the rest.',
      'Four measurements are enough for 16 stations, and ten for 1,024. Each one halves the rest.',
      'This needs places where you can look: test points, lamps, messages.',
    ],
    `HALVING (3 min)
UPPER ROW: one after the other. In our example 12 measurements.
LOWER ROW: always in the middle: station 8 good, 12 bad, 10 good, 11 good. So number 12 is the broken one: its input is good, its output is bad.
THE 16 STATIONS: button, plug, cable, board, driver, message, network, computer, planner, control, message, converter, amplifier, cable, motor, wheel. The converter is broken.
PLAY IT ONCE: "Think of a number between 1 and 1,000." Ten questions are enough.
IN PRACTICE the middle is a place near the middle that is EASY to measure. Often this is the message between software and hardware: "Does the speed command arrive at the motor board?" One look, and half of the robot is out of the search.
SAFETY: the robot stands on a firm stand, and hands stay away from the wheels. When you find the fault, the wheel can start at once. Change a plug or a part only with the battery out.
CONDITION: one fault that stays. If there are two faults, or if the fault comes and goes, halving can lead you to the wrong place (E4.G4).
In E4.6 we use the same idea to search in time instead of in space.`,
  );
  await H.fig(s, G + 'E4_topic2_halve.gif', 'Animation: searching one after the other needs twelve measurements, searching in the middle needs four', {
    key: '2 × 2 × 2 × 2 = 16, so **four measurements** find one of 16.',
  });

  s = D.slide(
    'Title only',
    'Hardware or software? Six cheap tests',
    null,
    `SIX TESTS (3 min)
"It is the hardware." "No, it is the software." This discussion can cost days. These six tests cost minutes.
Cover the right column and let the class say what each test tells.
BEFORE YOU TOUCH A ROBOT: arm down on a support, power disconnected, checked. An emergency stop is not enough. A stop can be reset, a contact can stick, and another person can start the program again.
1. SWAP, with the battery out: does the fault move with the part, or does it stay in the robot? A strong test, and a reason to build two equal robots if you can.
2. WHEELS IN THE AIR: put the robot on a firm stand with the battery out. Then connect it, step back and keep hands away from the wheels.
3. MOVE THE SIGNAL CABLES. This is the only test with a hand inside a robot that is partly on. Four steps: (a) Robot on a firm stand, an arm down on its support, battery out. (b) Pull the plug of the motor branch, so that no motor has power. (c) Supply only the electronics, at most 24 volts, best from a laboratory supply with a current limit. Send a slow command: nothing may move. (d) Now move one signal cable after the other, gently, by its insulation, and watch the messages. Power cables are looked at only with the battery out. Nothing on the mains side is ever touched.
4. PLAY THE RECORDING: feed the recorded sensor data into the program at your desk (C1). If the same mistake comes again, you can search without the robot.
5. GO BACK: load the version of last week. If the fault stays, the last change is not the cause.
6. WAIT: a fault that comes after 20 minutes often has to do with heat, memory or the battery.
Change one thing at a time, and write it down. Each answer is a hint and not a proof. Two different tests that point to the same place are much stronger.`,
  );
  D.table(
    s,
    [
      ['Test', 'What it tells you'],
      ['**1  Swap** parts with a good robot', 'Does the fault move with the part?'],
      ['**2  Wheels in the air:** robot on a firm stand', 'Fault gone? Load, current or jolts'],
      ['**3  Move signal cables**, motor power disconnected', 'Comes and goes? A plug or a broken wire'],
      ['**4  Play a recording** into the program', 'Same mistake again? Look in the software'],
      ['**5  Go back** to the version of last week', 'It works? Look at the last changes'],
      ['**6  Wait** 20 minutes and try again', 'Only now it fails? Heat, memory or battery'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.5, 5.63], fs: 18, rowH: [0.5, 0.63, 0.63, 0.63, 0.63, 0.63, 0.63] },
  );
  key(s, '**Before you touch a robot:** arm down on a support, power disconnected, checked. **An emergency stop is not enough.**', 5.8, 0.8, 18);
  src(s, D.cite('osha1910_147') + '.', 0.6, 6.68, 12.13);

  s = D.slide(
    'Title only',
    'Your turn: three robots, three symptoms',
    null,
    `CLASS EXERCISE (3 min)
Groups of two, one robot each. They answer both questions: a guess, and the first test. Then the next slide.
Do not accept "I would look at the code". Ask: "Which measurement tells you that it is the code?"
There can be more than one good answer. The order of the tests counts: cheap and strong first.`,
  );
  [
    ['1', 'The door sill', 'It stops for two seconds, always at the same two places: the door sills. Then it drives on.', md.MdDoorFront, X.S],
    ['2', 'After twenty minutes', 'In the morning everything works. After 20 minutes it becomes slow and brakes late. After lunch it is fine again.', md.MdTimer, X.A],
    ['3', 'Since yesterday', 'Yesterday it was perfect. Today it turns left when it should turn right.', md.MdEvent, X.T],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 1.4, 3.91, 3.3);
    D.dot(s, x + 0.25, 1.62, 0.7, r[4], r[0], { fs: 24 });
    D.txt(s, r[1], { x: x + 1.1, y: 1.62, w: 2.7, h: 0.7, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.25, y: 2.55, w: 3.45, h: 2.0, fontSize: 18 });
  });
  key(s, 'For each robot: **what do you suspect, and which test do you do first?** The test should take less than ten minutes.', 5.0, 1.0, 20);

  s = D.slide(
    'Title only',
    'Ask first: when, where, since when?',
    null,
    `POSSIBLE ANSWERS (2 min)
1. ALWAYS AT THE SAME PLACE: something in the world. A jolt at the sill moves a loose plug. Test: robot on a stand, motor power disconnected and checked, only the electronics on. Move the camera plug gently and watch the messages. Repair, with the battery out: a plug with a lock, a cable tie. The riddle of the exercise is of this kind.
2. AFTER SOME TIME: something fills up or warms up. Many computers lower their speed when they are hot. Memory that is never given back is another candidate. First test, five minutes: open the log of this morning and look at temperature, clock rate and free memory over time. If the log does not have them, start this recording now. Second test: the same recording for half an hour, while the robot works on a stand. This robot BRAKES LATE: it does not drive among people until the cause is found and repaired.
3. SINCE A DATE: a change. A sign in the program, two motor plugs exchanged, a new settings file. Test: load the version of the day before yesterday. If it still turns the wrong way, look at the plugs, with the battery out. This robot too stays on the stand until it is repaired.
The three questions also work for a fleet of robots (E4.4).`,
  );
  D.table(
    s,
    [
      ['Hint', 'Suspect', 'First test'],
      ['**Where?** Always at the door sills', 'A jolt opens a loose plug', 'Motor power disconnected: move the plug, watch the messages'],
      ['**When?** Only after 20 minutes', 'Heat: the computer slows down. Or the memory is full', 'Read temperature and memory in the log of this morning'],
      ['**Since when?** Since yesterday', 'A change: a sign, a file, two plugs exchanged', 'Load the version of two days ago'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.1, 4.4, 3.63], fs: 19, rowH: [0.55, 1.05, 1.05, 1.05] },
  );
  key(s, 'A place points to the **world**, a duration to **heat or memory**, a date to a **change**.', 5.6, 0.85, 20);

  // ═════════════════════════════ E4.3
  D.section('E4.3 Buy or build', 'E4.3');

  s = opener(
    'E4.3',
    'Buy it or build it?',
    ['Engineers love to build things. They also need to know what to leave to others.'],
    'About 21 minutes',
    `TRANSITION (1 min)
The courier comes apart and goes together again. Each of these pieces has a price, a supplier, a delivery time, and a person who chose it.
Ask: "Which of these parts would you build yourself?" Let the class vote for frame, wheels, motors, battery, motor board, computer, laser, camera, box. Write the votes down and compare after the next slide.`,
  );
  await D.fit(s, G + 'E4_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: the courier flies apart into its parts and comes together again');

  s = D.slide(
    'Title only',
    'What makes your robot special?',
    null,
    `BUY, ADAPT OR BUILD (3 min)
Three questions for each part:
1. Would a customer choose our robot because of this part? If yes, build it.
2. Is there a finished one that is good enough? "Good enough" means that it fits into the budgets.
3. Can it hurt somebody? Then buy a certified product. A self-made stop circuit or a self-made lithium battery is a bad idea.
MOTOR BOARD: "two weeks of work" easily become months: heat, noise, protection against short circuits.
NAVIGATION: Nav2 is free and used by many teams. A planner of your own is a good exercise, but seldom a good product.
SAMPLE LOGISTICS: which box goes first, who gets a message, what happens if the laboratory is closed? This is where a small company should spend its time.
TWO TRAPS: to build everything again because we do not trust the work of others, and to buy everything until no person in the team understands the robot.
FOR AI STUDENTS: train your own detector for people? Take one that exists. A detector for the special boxes of this hospital? Adapt one with your own pictures.`,
  );
  const cell = (t, fill, color) => ({ t, fill, color, align: 'center' });
  D.table(
    s,
    [
      ['Part of the courier', 'Decision', 'Why'],
      ['Battery with protection board', cell('buy', X.S, X.W), 'Dangerous if it is badly made'],
      ['Motors, gears, motor board', cell('buy', X.S, X.W), 'Many good ones exist. Our own would cost half a year'],
      ['Finding the way', cell('adapt', X.P), 'Free packages exist. We set the parameters'],
      ['Recognising people and boxes', cell('adapt', X.P), 'A finished network, trained further with our pictures'],
      ['Frame and holder for the cooling box', cell('build', X.A, X.W), 'Made for exactly this box'],
      ['Which sample first? Who gets a message?', cell('build', X.A, X.W), '**This is why the hospital buys our robot**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.7, 1.5, 5.93], fs: 17.5, rowH: [0.5, 0.63, 0.63, 0.63, 0.63, 0.63, 0.63] },
  );
  key(s, '**Buy what everybody has. Build what makes you different.**', 5.85, 0.75);

  s = D.slide(
    'Text left',
    'When is it cheaper to build it yourself?',
    [
      'A motor board costs 900 euros. “We can build this for 260!” says a student. The parts really cost 260.',
      'He has forgotten his time. Design, three versions, tests and documents take half a year: **36,000 euros** before the first good board exists.',
      'For one robot this makes no sense. The two lines cross at **56 boards**. Above that number, building is cheaper.',
      'And only if the board works, and if somebody can still repair it in five years.',
    ],
    `THE BREAK-EVEN POINT (3 min)
CALCULATION: buying n boards costs 900 n. Building costs 36,000 + 260 n. Equal at n = 36,000 / 640 = 56.25. At 56 boards buying is still 160 euros cheaper, at 57 building wins.
The 36,000 euros of the example: 6 months of work at 5,000 euros per month, prototypes 3,000, tests 3,000. All values are invented (December 2026). The shape is typical: a high start and a flat line against no start and a steep line.
NOT IN THE CHART
Time: with a bought board the robot drives next week.
Risk: the self-made board may never become good.
Knowledge: sometimes you build something once in order to understand it. For students this is a good reason.
ASK: "What changes if the bought board falls to 400 euros?" 36,000 / 140 = 257 boards.
SAME CHART FOR AI: pay for each call of a language model, or run your own model on your own computers?`,
  );
  lines(
    s,
    J.bb.n,
    [
      ['Buy: 900 each', J.bb.buy.map((v) => v / 1000), 'a'],
      ['Build: 36,000 first, then 260 each', J.bb.build.map((v) => v / 1000), 's'],
    ],
    5.7,
    1.35,
    7.03,
    4.2,
    { title: 'Total cost (thousand euros)', xt: 'Number of boards', xu: 20, x1: 120, xf: '0', lo: 0, hi: 120, unit: 20, alt: 'Line chart: buying is cheaper for up to 56 boards, building is cheaper for more' },
  );
  D.card(s, 5.7, 5.65, 7.03, 0.88);
  D.eq(s, 'E4_eq_even', 5.8, 5.65, { fs: 15, w: 6.8, h: 0.88 });
  src(s, 'n: number of boards. Example values, December 2026.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Title only',
    'The parts list: more than a shopping list',
    null,
    `THE PARTS LIST (3 min)
BOM = bill of materials. In real life one line for each part, with the exact number, price, mass, delivery time, supplier and a second source. The sums are the budgets of E4.1: 1,920 euros and 18.6 kg. If somebody changes a line, the budgets change with it. So keep it in one file, under version control.
THREE COLUMNS THAT BEGINNERS FORGET
1. THE EXACT NUMBER: "motor, 24 V" is not enough. "RM-24-19, version B" is. (Invented number.)
2. WEEKS until it arrives.
3. SECOND SOURCE: who else sells something that fits?
READ THE TABLE with the class: "Where is the danger?" The motors: 14 weeks, and only one supplier. Another motor means another bracket, another board, another mass, another push on the ramp. Then the budgets of E4.1 start again. Second danger: the laser.
GOOD HABIT: when you choose an important part, choose the second one on the same day, while you still remember why.
FOR PROGRAMMERS: requirements.txt or package.json is the parts list of a program. "numpy" without a version is like "motor, 24 V".
The total delivery time is the longest line, not the sum: everything is ordered on the same day.`,
  );
  const no = { t: '**no**', color: X.W, fill: X.A, align: 'center' };
  D.table(
    s,
    [
      ['Part', 'Euros', 'Weeks', 'Second source?'],
      ['Frame, cover, wheels', '560', '3', 'yes'],
      ['**Motors, gears, motor board: RM-24-19, version B**', '**320**', { t: '**14**', color: X.W, fill: X.A, align: 'right' }, no],
      ['Battery, 24 V, 480 Wh', '380', '6', 'yes'],
      ['Laser scanner: LS-12', '220', '4', { t: 'no', fill: X.P, align: 'center' }],
      ['Computer, camera', '250', '2', 'yes'],
      ['Router, cables, plugs, screws: separate list', '190', '1', 'yes'],
      ['**All together**', '**1,920**', '**14**', ''],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.6, 1.6, 1.5, 2.43], fs: 18, rowH: [0.5, 0.54, 0.54, 0.54, 0.54, 0.54, 0.54, 0.54], align: ['left', 'right', 'right', 'center'] },
  );
  key(s, 'Which line can stop the whole project? The motors: **14 weeks, and only one supplier.**', 5.8, 0.75);
  src(s, 'Example values and invented part numbers, December 2026.');

  s = D.slide(
    'Text left',
    'One robot costs more than its parts',
    [
      'The parts cost 1,920 euros. Can we sell the courier for 2,500? We would lose money with every robot.',
      'Somebody puts it together and tests it. Some parts arrive broken. For three years somebody repairs it, the battery gets old, and the software needs care.',
      'In our example one courier costs **6,080 euros** in three years. The parts are less than a third.',
      'So a more expensive part that breaks less often can be the cheaper one.',
    ],
    `THE COST OF THE WHOLE LIFE (3 min)
THE EXAMPLE, for one of ten robots:
Parts 1,920. Assembly and tests 40 hours at 25 euros = 1,000. Broken and spare parts about 20% of the parts, 380. Service: two visits per year for three years, 150 each = 900. One new battery 380. Software care: 15,000 euros in three years, shared by ten robots = 1,500. Sum 6,080 euros, 3.2 times the parts.
The values are invented (December 2026). In a real project fill in your own. The list of the items is the useful part. It is called total cost of ownership.
STILL MISSING: development, approval and tests by others, rent, insurance, sales, profit.
ASK: "Which item becomes smaller with 100 robots instead of 10?" Software care per robot, and assembly with better tools. "Which one stays?" Service.
A DECISION: motors for 100 euros more that halve the service visits? 100 euros more now, 450 euros less later. You see this only if you look at the whole life.`,
  );
  bar(
    s,
    ['Parts', 'Software care, share', 'Assembly, tests', 'Service visits', 'Broken and spare parts', 'New battery'],
    [1920, 1500, 1000, 900, 380, 380],
    5.7,
    1.35,
    7.03,
    3.9,
    { title: 'One courier in three years (euros)', colors: [HX.g, HX.t, HX.s, HX.a, HX.a, HX.p], fmt: '#,##0', max: 2300 },
  );
  big(s, 5.7, 5.35, 2.25, '1,920', 'euros for the parts', X.G, 1.15);
  big(s, 8.09, 5.35, 2.25, '6,080', 'euros in three years', X.A, 1.15);
  big(s, 10.48, 5.35, 2.25, '3.2 ×', 'the cost of the parts', X.INK, 1.15);
  src(s, 'Example values, December 2026.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Title only',
    'The slowest part decides the date',
    null,
    `DELIVERY TIME (4 min)
READ THE CHART: one bar for each task, week by week. The frame arrives after 3 weeks, the laser after 4, the battery after 6. All of them wait on a shelf, because the motors need 14 weeks. Then 2 weeks of assembly, 4 weeks of integration, 4 weeks of tests in the hospital. Sum: 24 weeks.
THE CRITICAL PATH is the chain motors, assembly, integration, test (orange). One day later there means one day later at the end. The battery has 8 weeks of reserve. The method was published in 1959 by Kelley and Walker.
WHERE DO YOU SPEND MONEY to become faster? On the orange chain. Motors from stock (1 week) make the project 8 weeks shorter, not 13: now the battery with 6 weeks is the slowest part: 6 + 2 + 4 + 4 = 16 weeks.
WHAT DOES THE TEAM DO IN THE 14 WEEKS? It tests the software in the simulator, with a rented robot, or with a cheap motor (C2).
ORDER ON THE FIRST DAY the part with the longest delivery time, even if the rest of the design is not finished.
CLASS QUESTION: "The robot must drive at a fair in 20 weeks. What do you do?" (Motors from another supplier, a demonstration with other motors. Shorter tests would be dangerous.)
FOR COMPUTER SCIENTISTS: this is the longest path in a graph without cycles.`,
  );
  {
    const x0 = 3.7,
      w = 8.8 / 24,
      y0 = 1.95,
      h = 0.45,
      g = 0.115;
    for (let k = 0; k <= 24; k += 2) {
      D.line(s, x0 + k * w, 1.85, x0 + k * w, 5.8, { color: 'D9E0E4', w: 1 });
      D.txt(s, String(k), { x: x0 + k * w - 0.3, y: 1.48, w: 0.6, h: 0.3, fontSize: 14, color: X.G, align: 'center' });
    }
    D.txt(s, 'weeks', { x: 0.6, y: 1.48, w: 2.8, h: 0.3, fontSize: 14, color: X.G });
    [
      ['Frame', 0, 3, X.G],
      ['Laser', 0, 4, X.G],
      ['Battery', 0, 6, X.G],
      ['Motors', 0, 14, X.A],
      ['Assembly', 14, 2, X.A],
      ['Integration', 16, 4, X.A],
      ['Test in the hospital', 20, 4, X.A],
    ].forEach((r, i) => {
      const y = y0 + i * (h + g);
      D.txt(s, r[0], { x: 0.6, y, w: 2.9, h, fontSize: 18, bold: true, valign: 'middle' });
      s.addText(r[2] > 2 ? r[2] + ' weeks' : '2', {
        shape: S.roundRect,
        rectRadius: 0.05,
        x: x0 + r[1] * w,
        y,
        w: r[2] * w,
        h,
        fill: { color: r[3] },
        color: X.W,
        bold: true,
        fontSize: 15,
        align: 'center',
        valign: 'middle',
        margin: 2,
        objectName: r[0],
      });
    });
    D.txt(s, 'they wait on the shelf', { x: x0 + 6 * w + 0.2, y: y0 + h + g, w: 3.2, h, fontSize: 15, color: X.G, valign: 'middle', italic: true });
  }
  key(s, '**24 weeks.** Orange is the **critical path**: one day lost there is one day lost at the end. With motors from stock: 16 weeks.', 5.92, 0.72, 17.5);
  src(s, 'The method: ' + D.cite('kelley1959') + '. Example values, December 2026.');

  s = D.slide(
    'Text left',
    'Software has a parts list too',
    [
      'Your program uses packages of others, and these use further packages. In the end there may be hundreds.',
      'One morning you read: “Package X has a serious fault.” Is it in our robots? A list answers this in a minute.',
      'The list is called **SBOM**, software bill of materials.',
      'From 11 December 2027, many products with digital parts need such a list in the EU, at least for the packages that they use directly.',
    ],
    `SOFTWARE PARTS LIST (2 min)
Regulation (EU) 2024/2847, the Cyber Resilience Act, Annex I Part II: the maker draws up a software bill of materials in a commonly used and machine-readable format, covering at least the top-level dependencies. The main duties apply from 11 December 2027, the duty to report actively used weaknesses has applied since 11 September 2026. NOT EVERY PRODUCT: the regulation is for products with a data connection that are made available on the EU market in the course of business, sold or free of charge (summary of the European Commission). Some with laws of their own are excluded, for example medical devices and cars (Article 2). What else is needed: E3 and E6. No legal advice.
FORMATS that machines can read: SPDX and CycloneDX. Many package managers can write them.
THE LIST ON THE SLIDE is shortened and the names are invented. Ask: "Which line worries you?" The last one: no version, no licence. And the first one, if we want to sell the robot: next slide.
EXERCISE for home: run "pip list" in one of your own projects and count. How many of the packages did you choose yourself?`,
  );
  D.code(
    s,
    '# parts list of the program (invented names)\nperson-detector    3.1.0   research only\nnav-package        1.4.2   Apache-2.0\ncamera-driver      2.0.7   BSD-3-Clause\ntiny-math-helper   ?       ?',
    5.7,
    1.45,
    7.03,
    2.5,
    15,
  );
  D.txt(s, 'Three things for every package', { x: 5.7, y: 4.2, w: 7, h: 0.35, fontSize: 18, bold: true });
  H.rows(
    s,
    [
      ['Name', 'Which package, and from where?', X.T],
      ['Version', 'This one was tested', X.S],
      ['Licence', 'What are we allowed to do?', X.A],
    ],
    5.7,
    4.65,
    7.03,
    0.55,
    0.08,
    1.6,
    { f1: 17, f2: 16 },
  );
  src(s, D.cite('eu2024-2847') + ', Annex I, Part II. No legal advice.', 5.7, 6.62, 7.03);
  D.deeper(s, 'E4.G9', 'Software parts, updates');

  s = D.slide(
    'Title only',
    'May we sell a robot with this package?',
    null,
    `LICENCES (2 min), in our own words. No legal advice.
A LICENCE says what others may do with a program. The texts differ in details, so read them.
APACHE 2.0: you may use, change and sell it. Give the licence text along, keep the notices, mark files that you changed. MIT and BSD are shorter and similar.
GPL: selling is allowed too. But if you give the program to somebody, you must also give or offer the complete source code under the same licence, also of the parts that you added to it. How exactly depends on the version of the GPL (2 or 3). If you only use it inside your own company and give it to no other person, you do not have to publish anything. Whether two programs form one work is a question for a lawyer.
RESEARCH ONLY or NON-COMMERCIAL: look carefully at the weights of neural networks and at data sets. The program and its weights can have different licences.
NO LICENCE: the author keeps all rights. "It was public on the internet" is no permission.
In a company there is a list of allowed licences. Ask before the package is in the product.`,
  );
  D.table(
    s,
    [
      ['Licence', 'Sell the robot?', 'What we must do'],
      ['**Apache 2.0, BSD, MIT**', { t: 'yes', color: X.W, fill: X.OK, align: 'center' }, 'Give the licence text along, keep the notices, mark files that you changed (Apache)'],
      ['**GPL**', { t: 'yes, but', fill: X.P, align: 'center' }, 'Give the complete source code, or offer it, to everybody who gets the program'],
      ['**“Research only”**', { t: 'no', color: X.W, fill: X.A, align: 'center' }, 'Find another one, or ask the owner for a contract. Look at **network weights and data** too'],
      ['**Nothing is written**', { t: 'no', color: X.W, fill: X.A, align: 'center' }, 'Ask. Without a licence the author keeps all rights'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.3, 2.2, 6.63], fs: 19, rowH: [0.55, 0.85, 0.85, 1.0, 0.85] },
  );
  key(s, 'Check the licence **on the day you choose the package**, not on the day you sell the robot.', 5.7, 0.85, 19);
  src(s, H.cites('apache2', 'osi_mit', 'osi_bsd3', 'gnu_gplfaq', 'choosealicense_none') + '. No legal advice.');
};
