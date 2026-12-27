// Lecture B4 "Through the door", one deck.   node B4/B4_deck.js   ->  decks/B4_Through_the_Door.pptx
// Order: opening, B4.1 to B4.6, exercise, wrap-up, Go deeper (B4.G1 to B4.G10).
// Numbers: B4/B4_numbers.py, B4_webots_experiments.py, B4_webots_checks.py. Pictures: see README.md in this folder.
const path = require('path');
const NAME = 'Through the door';
const H = require('../lib/head.js')('B4', NAME, 0, 'B4_title_picture.jpg');
const { D, X, A, G, md, W, src, cap, opener } = H;
const AMB = 'B9770E'; // darker amber for text

// a row of three cards with a round icon, a heading and a text
const three = async (s, list, y = 2.0, h = 3.6) => {
  for (let i = 0; i < 3; i++) {
    const [head, text, Ic, col] = list[i],
      x = 0.6 + i * 4.11;
    D.card(s, x, y, 3.91, h);
    D.dot(s, x + 0.25, y + 0.25, 0.95, col, '');
    await D.icon(s, Ic, x + 0.47, y + 0.47, 0.51, W, head);
    D.txt(s, head, { x: x + 0.25, y: y + 1.35, w: 3.45, h: 0.42, fontSize: 20, bold: true, color: col });
    D.txt(s, text, { x: x + 0.25, y: y + 1.82, w: 3.45, h: h - 1.92, fontSize: 16, paraSpaceAfter: 6 });
  }
};
// one key sentence in a card over the whole width
const key = (s, t, y = 5.85, h = 0.8, fs = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs, valign: 'middle' });
};
// the first line of a Go deeper slide without a text column: what the reader gets
const get = (s, t) => D.txt(s, '//' + t + '//', { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G });

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture B4', 'Whole-body motion: base, arm and legs together'],
    `WELCOME (1 min)
Today one ordinary job goes through the whole lecture: a robot opens a door and walks or drives through it.
The robot in the picture is the model of the humanoid G1 that its maker Unitree published. Its posture was calculated for this picture. The picture does not show what the real robot can do.

FIVE LESSONS OF 50 MINUTES (the minutes stand in the notes of each slide; together about 230)
Lesson 1: opening (13) and B4.1 (30).
Lesson 2: B4.2 (28) and B4.3 up to "The centre of pressure warns early" (19).
Lesson 3: rest of B4.3 (30) and B4.4 up to "Three ways to save the balance" (16).
Lesson 4: rest of B4.4 (7) and B4.5 (39).
Lesson 5: B4.6 (34) and the exercise with the end (16). The exercise itself is homework or a laboratory lesson.
SHORTER, FOUR LESSONS: leave "What was measured at real doors", "What so few tries prove", "Wheels, legs, or both?" and "A load in the hand" for reading.

90 MINUTES
Opening 6: slides 1, 2, 3, 4. B4.1 14: the circle, the arm alone, the wheels alone, together. B4.2 18: the comfortable arm, the rule, pull door, the hand stays. B4.3 24: push back, two turning forces, the formula, the centre of pressure, lean, wet floor. B4.5 18: wishes, compromise, order, two orders at one door. End 10: exercise, sentences to take home. B4.4 and B4.6 are for reading at home.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (B4.G1 to B4.G10) hold the equations.`,
  );

  s = D.slide(
    'Text top',
    'What you do at a door without noticing',
    ['Open a heavy door slowly and watch your **feet, your back and your hands**. They do four things, almost at the same time.'],
    `TRY IT (4 min)
Let two students open the door of the room, first a pull door if there is one. The class watches only the feet, then only the back.
Usually they see: one foot goes back before the hand pulls. The back leans a little. The free hand or the shoulder takes over the door. The person walks before the door is completely open.
QUESTION for the class: "Which of these did you decide?" Most people say: none. Children learn it by trying many times.
A robot has to calculate each of these things, or to learn it with many tries. This is the topic of today.`,
  );
  D.img(s, A + 'B4_opening_child.png', 1.55, 2.05, 10.2, 3.876, 'Four drawings of a person at a pull door: reach, lean back and pull, step out of its way, hold it and walk on');
  key(s, 'Hands, back and legs work together here. A robot has to calculate all of this, or to learn it.', 6.02, 0.62, 18);

  s = D.slide(
    'Text left',
    'One robot, one door, four ways to fail',
    [
      'Our robot today is simulated. It weighs **40 kg** and has four wheels, an upper body that can lean, and an arm of **90 cm**.',
      'The door has a **closer**: a spring that shuts it again. The robot must push against it all the way.',
      'In each picture one thing is different, and the robot fails.',
      'What went wrong each time? How would you repair it?',
    ],
    `FOUR FAILURES (4 min)
Do not explain yet. Collect guesses and write them on the board.
All four pictures come from the exercise of this lecture. The settings: only the arm moves (closer 30 N); only the wheels move (30 N); a closer of 90 N; a closer of 60 N on a wet floor (grip 0.15).
Topics: arm and wheels in B4.1 and B4.2, falling and sliding in B4.3.`,
  );
  await H.fig(s, A + 'B4_opening_four_failures.jpg', 'Four pictures of the simulated robot: only the arm moves and it gets stuck; only the wheels move and the hand slips off; a heavy door and the robot falls over; a wet floor and the wheels slide', {
    key: 'At the end of today the same robot gets through all four doors, or it says why it cannot.',
    fs: 17,
  });

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud. The small grey lines are for people who read the slides at home.
B4.4 and B4.6 are about legs. Someone who works only with wheels can read them later.`,
  );
  H.roadmap(
    s,
    [
      ['B4.1', 'Why can it not do it standing still?', 'The handle goes round, and the arm is short', '30 min', X.INK],
      ['B4.2', 'Who moves, the wheels or the arm?', 'One short rule, and freedom that is left', '28 min', X.A],
      ['B4.3', 'Why does it not push itself over?', 'Turning forces, leaning, sliding', '49 min', X.T],
      ['B4.4', 'When does it need a step?', 'Two small feet, and a door that suddenly comes free', '23 min', X.S],
      ['B4.5', 'What if it cannot do everything at once?', 'Limits first, then wishes in their order', '39 min', X.T],
      ['B4.6', 'Does it need a human shape?', 'What is inside a humanoid, and what has been measured', '34 min', AMB],
    ],
    12.13,
    0.8,
    0.88,
    1.3,
  );

  s = D.slide(
    'Title only',
    'What you need from earlier lectures',
    null,
    `BRIDGE (2 min)
Ask who remembers each line. If a line is new for somebody, this one sentence is enough for today.
A6 (stability in general), B3 (what fingers feel) and C7 (planning ahead with a model) are not repeated here.`,
  );
  H.rows(
    s,
    [
      ['A2  Jacobian', 'A table of numbers: how fast does the hand move when one motor turns?', X.S],
      ['A5  Centre of mass', 'The point where the whole weight seems to act. We draw a black and white disc.', X.T],
      ['A5  Grip', 'How hard can wheels or feet push? At most friction coefficient × weight.', X.A],
      ['B1  Support area', 'The area between the wheels or feet. A standing robot keeps its centre of mass above it.', X.T],
      ['B1  Capture point', 'Where a falling body should put its foot to stop the fall.', X.T],
      ['B2  Virtual spring', 'The motors act as if a spring led the hand, so the hand can give way.', X.S],
    ],
    0.6,
    1.3,
    12.13,
    0.76,
    0.12,
    3.2,
    { f2: 17 },
  );

  D.courseMap(
    'B4',
    `COURSE MAP (1 min)
B4 closes the part about moving and touching: B1 moved the body, B2 and B3 moved the hand. Today both move together.`,
  );

  // ═════════════════════════════ B4.1
  D.section('B4.1 Why not standing still', 'B4.1');
  s = opener('B4.1', 'Why can it not do it standing still?', ['The handle of a door moves on a circle. First we look at its way. Then we look for somebody who can follow it.'], 'About 30 minutes', `TRANSITION (1 min)
Go back to the pictures of the four failures: the first two belong to this topic.
The picture shows the robot of the exercise in front of its door.`);
  await D.fit(s, A + 'B4_topic1_opener.jpg', 7.3, 1.2, 5.4, 5.0, 'The simulated robot in front of the closed door');

  s = D.slide(
    'Text left',
    'The handle of a door travels 1.26 m',
    [
      'A door turns about its **hinge**. So its handle moves along a quarter of a circle.',
      'Our handle is **80 cm** from the hinge. For 90° it travels 0.80 m × 1.57 = **1.26 m**.',
      'At the end it is 86 cm deeper in the room and 74 cm further to the side.',
      'The hand that holds it has to go the same way. It cannot cut the corner.',
    ],
    `THE CIRCLE (3 min)
1.57 is 90 degrees in radians (π/2). Way = radius × angle in radians, from A0.
Draw the circle on the floor with chalk if you can, and let a student walk along it with one hand on the "handle".
The first 30 degrees go almost straight ahead: 41 cm forwards and only 8 cm aside. The second half goes mostly to the side. This matters on the next slides.
The numbers belong to the door of the exercise: leaf 90 cm wide, bar 6 cm in front of the leaf.`,
  );
  await H.fig(s, A + 'B4_topic1_circle.png', 'Door seen from above in four positions. The handle travels along a green quarter circle about the hinge', { key: 'The door decides the way. The robot decides the speed.' });
  D.deeper(s, 'B4.G9', 'Finding the hinge by feel');

  s = D.slide(
    'Text left',
    'The arm alone is too short',
    [
      'First try: the wheels stand still, and only the arm pushes.',
      'The arm is 90 cm long. The program leads the hand no further than 86 cm, because a stretched arm loses one direction of motion (B4.2).',
      'The robot gets stuck when the door is open by **16°** (15° to 20° in 10 tries).',
      'Can it stand closer to the door? Then the arm is folded at the start, and a pull door has no space to open.',
    ],
    `ARM ALONE (3 min)
Paper: with the shoulder 66 cm in front of the door, 86 cm end at a door angle of 15 degrees, and 90 cm at 19 degrees. The 86 cm are a limit for the goal of the hand. They are no stop inside the arm: the door can stretch the arm a little further. The simulated robot gets 16 degrees on average, because the start is different in each try and the base turns a little.
QUESTION: "And if the arm were 2 m long?" Then it would work for this door. But a long arm needs strong and heavy motors at the shoulder (A4), and the robot tips over more easily (B4.3).
Robots that open doors without driving exist, if the arm is long and the base stands at the right place beside the door.`,
  );
  await H.fig(s, A + 'B4_topic1_arm_only.png', 'Robot and door from above. The area in which the program leads the hand ends when the door is open by 15 degrees', { key: 'Standing still, the hand gets 22 cm far, not 126 cm.' });

  s = D.slide(
    'Text left',
    'The wheels alone cannot go round the corner',
    [
      'Second try: the arm is stiff, and only the wheels move.',
      'The wheels roll straight ahead. The handle turns away to the side.',
      'After **15°** the handle is only 1.2 cm beside the straight way. But a stiff arm does not give way: the hand pulls sideways with **100 N** and slips off the bar.',
      'This happened in 10 of 10 tries.',
    ],
    `WHEELS ALONE (3 min)
The picture shows 30 degrees, so that you can see the gap of 8 cm.
The hand of the exercise holds up to 100 N along the door. A real gripper can hold more or less. A stronger grip does not help: then the force bends the arm or turns the robot.
WITH A SOFT ARM (the virtual spring of B2) the hand would be pulled along for a few centimetres. That is the first step to the solution: the arm has to move.
QUESTION: "Could the robot steer?" Yes, it can drive along a curve. Then the wheels must follow the circle exactly, to a centimetre. Base errors are usually larger than this (B1).`,
  );
  await H.fig(s, A + 'B4_topic1_wheels_only.png', 'From above: the stiff hand goes straight on while the handle goes round. At 30 degrees they are 8 cm apart', { key: 'A straight way and a circle do not fit together.' });

  s = D.slide(
    'Text left',
    'Together they open the door',
    [
      'Third try: wheels and arm move **at the same time**.',
      'The wheels carry the arm forwards. The arm makes the turn to the side.',
      'The robot is through after **8.5 s**. It worked in 10 of 10 tries, each with a slightly different start, door and floor.',
      'The hand pushes with at most 42 N.',
      'This is called **whole-body motion**: one task, and all motors help.',
    ],
    `TOGETHER (3 min)
Let the animation run twice. First watch only the wheels, then only the elbow.
Closer 30 N, speed of the hand 0.25 m/s along the circle.
10 of 10 fits every true rate from 69% to 100% (95% interval). It does not mean "always" (B2.G25 and E4.G10 have more about counting tries).
The wall on the side of the handle is drawn only 30 cm high, so that we can see the robot. For the base it counts with its full height. The upper body and the arm touch nothing in this simulation, so the elbow can swing through the place of the wall. At a real frame it would have to stay inside the opening. We come back to this at the end.`,
  );
  await H.fig(s, G + 'B4_topic1_together.gif', 'Animation: the simulated robot pushes the door open, drives after it and goes through', { key: 'Each part does what the other one cannot do.', cap: 'Simulated in Webots. Black and white disc: centre of mass.' });

  s = D.slide(
    'Text left',
    'Four drives, two numbers',
    [
      'Where must the hand be? Two numbers say it: how far ahead, and how far to the side. The height stays the same.',
      'The robot has **four drives** for these two numbers: wheels, body, shoulder, elbow. So it can reach the same place in many ways.',
      'A robot that has more motors than its task needs is called **redundant**.',
      'You are redundant too: hold a finger on the table and move your elbow.',
    ],
    `REDUNDANT (3 min)
Do the finger experiment with everybody. The fingertip stays, elbow, shoulder and body move. An arm of a person has seven directions of motion, a hand position needs three numbers.
"Redundant" sounds like "not needed" in everyday English. In robotics it is a strength: the freedom can be used for balance or comfort.
The four wheel motors count as one drive here, because all wheels turn equally when the robot drives straight.
Numbers: 4 drives − 2 numbers of the hand = 2 directions in which the robot can move without moving the hand. Two kinds of wheels motion are missing here: our robot can also turn, and we leave this out.`,
  );
  await H.fig(s, A + 'B4_topic1_count.png', 'The robot from the side with its four drives: wheels, body, shoulder, elbow. The task has two numbers', { key: 'More drives than numbers: the robot is free to choose. B4.2 shows how it chooses.' });
  D.deeper(s, 'B4.G2', 'Wheels and arm, one matrix');

  s = D.slide(
    'Text left',
    'Push or pull is not the same job',
    [
      '**Push:** the door opens away from the robot. The robot can follow it.',
      '**Pull:** the door comes towards the robot and needs the place where the robot stands. So the robot must go back first, and then find a way around the door.',
      'With a closer, somebody has to **hold** the door while the body passes. A hand, a foot or a shoulder can do it.',
    ],
    `PUSH AND PULL (3 min)
QUESTION: "Which one do small children find harder?" Usually pull doors: the child has to go back, and the body is light.
Good studies count push and pull separately, because the results differ. We see examples in B4.6.
In our exercise the pull door ends at 70 degrees. The way around the open door is left as a project.`,
  );
  await H.fig(s, A + 'B4_topic1_push_pull.png', 'Two drawings from above. Push: the robot follows the door. Pull: the door sweeps through the place of the robot', { key: '“It opens doors” says little. Ask: push or pull? With a closer or without?', fs: 17 });

  s = D.slide(
    'Text left',
    'How hard does a door push back?',
    [
      'Force is measured in newtons (N). **10 N** is about the weight of one litre of water.',
      'In the USA, accessible hinged doors inside buildings may need at most **22 N** to swing them open. A closer must take at least 5 s from 90° to 12°.',
      'Fire doors and hinged doors to the outside are exceptions from the 22 N.',
      'In our exercise the closer pushes with 30, 60 or 90 N.',
    ],
    `DOOR FORCES (3 min)
22.2 N is 5 pounds of force, U.S. Access Board, guide to the ADA standards, chapter 4 (entrances, doors and gates). It is the force to keep the door moving until it is fully open. The first push against a seal and the latch do not count. For exterior hinged doors no maximum is given, fire doors follow the building code.
The closer of our simulated door (30 N) needs 5.1 s from 90 to 12 degrees when it starts from rest, so it just keeps the rule of 5 s. But 30 N is more than 22 N: our "light" door is not an accessible door. Our closer pushes with the same force at every angle above 1 degree. Most real closers push differently at each angle. The push at the handle is larger than the force of the closer, because the hand also sets the leaf (30 kg) in motion: 38 N instead of 30 N.
If you have a luggage scale: hang it on the handle of the door of the room, pull slowly, and read the force. Write the number on the board. It is the first number that a robot at this door needs.`,
  );
  await H.fig(s, A + 'B4_topic1_forces.png', 'Scale from 0 to 120 newtons: accessible doors indoors at most 22, our light door 30, heavy 60, very heavy 90. Above 84 newtons our robot tips over', { key: 'Our robot weighs 392 N. Even so, it falls over at a push of 84 N. B4.3 shows why.', src: H.cites('accessboard_doors') + '. Other numbers: our exercise.' });

  s = D.slide(
    'Title only',
    'Your turn: be the robot at a real door',
    null,
    `CLASS EXERCISE (7 min)
Two students at each door, or one door for everybody.
1: most people take one step back at a pull door, one forwards at a push door. 2: without steps the door opens by perhaps 30 to 50 degrees; let them guess first. 3: with a straight back the heels feel light, or the person bends at the hip. 4: stand still, look away from the door and move the handle only a few centimetres. People feel in which direction it goes: B4.G9 calculates this.
SAFETY: slowly, one person at a door, nobody behind it, fingers away from the side of the hinge.
Collect one sentence for each question.`,
  );
  H.rows(
    s,
    [
      ['1  Feet', 'Open the door slowly. When does the first foot move, before or after the hand?', X.S],
      ['2  No steps', 'Do it again without moving your feet. How far does the door open?', X.A],
      ['3  Back', 'Pull a door with a closer, once upright and once leaning back. What is different?', X.T],
      ['4  Look away', 'Move the handle a few centimetres. Can you feel on which side the hinge is?', X.S],
      ['5  Words', 'Write the four steps of opening a door for somebody who has never seen one.', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    0.92,
    0.13,
    2.6,
    { f2: 18 },
  );

  s = D.slide('Title only', 'What to remember from B4.1', null, `TAKEAWAY (1 min)
Cover the slide and ask three students for one sentence each. Then compare.`);
  H.takeaway(
    s,
    [
      ['Circle', 'The handle goes round the hinge: **1.26 m** for 90° at our door. The hand must go the same way.', X.INK],
      ['Alone', 'The arm alone stops at 16°, the wheels alone at 15°. **Together** they open the door.', X.A],
      ['Free', 'Four drives for two numbers: the robot can **choose** how it moves the hand.', X.T],
      ['Ask', 'Push or pull, light or heavy, with or without a closer: these are **different jobs**.', X.S],
    ],
    1.05,
    1.2,
  );

  // ═════════════════════════════ B4.2
  D.section('B4.2 Wheels or arm', 'B4.2');
  s = opener('B4.2', 'Who moves, the wheels or the arm?', ['Both can move the hand forwards. We need a rule that shares the work, and it should be short.'], 'About 28 minutes', `TRANSITION (1 min)
QUESTION: "You want a glass that stands 3 m away. What moves first, your feet or your arm? And for a glass at 40 cm?"
The answers contain the whole topic: feet for the long way, arm for the end, both in between.`);
  await D.fit(s, A + 'B4_topic2_opener.jpg', 7.3, 1.2, 5.4, 5.0, 'The simulated robot in the open door, the hand on the bar');

  s = D.slide(
    'Title only',
    'Two talents that fit together',
    null,
    `TWO TALENTS (3 min)
The numbers belong to our robot, except the position error of a base, which is a typical number from B1.6 (2 cm and 2 degrees).
Mass: the wheels must move all 40 kg. The arm of our robot is very light (2 kg). Most real arms of this length are heavier, and then their own weight also matters for the balance.
QUESTION: "Which of the two would you use to press a button?" The base brings the hand near, the arm presses.`,
  );
  D.table(
    s,
    [
      ['', 'Wheels', 'Arm'],
      ['**How far?**', 'As far as the floor is free', '90 cm'],
      ['**In which directions?**', 'Forwards, backwards, turn', 'All directions on its plane'],
      ['**How exact?**', 'Centimetres (B1)', 'Millimetres'],
      ['**What has to move?**', 'All 40 kg', 'Only the arm, 2 kg'],
      ['**Good for**', 'The long way', 'The exact end, and quick corrections'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 4.4, 4.53], fs: 19, rowH: [0.55, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  key(s, 'Large and slow corrections go to the wheels, small and quick ones to the arm. You do the same with feet and hands.', 5.7, 0.85);

  s = D.slide(
    'Text left',
    'Keep the arm where it moves well',
    [
      'A stretched arm can swing its hand sideways, but not move it further out. A folded arm also loses one direction.',
      'In between, the hand moves well in every direction. For our arm this is about **45 to 80 cm** from the shoulder.',
      'We choose **60 cm**. This is almost the best value for this arm.',
      'Try it: write your name in the air with a stretched arm, then with a bent elbow.',
    ],
    `THE COMFORTABLE ARM (3 min)
The curve is the "manipulability" of A2.8 (Yoshikawa): the area of the ellipse of hand speeds, when both joints together have a fixed budget of speed (sum of the squares). Best at an elbow of 90 degrees, 64 cm from the shoulder. At 60 cm: 99% of the best value. At 45 cm: 87%, at 80 cm: 81%.
Stretched or folded completely: 0. The arm loses one direction of motion and keeps the other one: a stretched arm still moves its hand to the side. This is called a singular position.
The number says "how much in all directions together". It does not say how fast the hand is in one given direction.
60 cm instead of 64 cm leaves a little more reserve to the stretched side.`,
  );
  await H.fig(s, A + 'B4_topic2_comfort.png', 'Curve: how well the arm can move its hand, over the distance from the shoulder. Best near 64 cm, zero at 0 and at 90 cm', { key: 'Wheels and body have one more job: they keep the arm in its good range.', src: 'Measure of the curve: ' + H.cites('yoshikawa1985') });
  D.deeper(s, 'B4.G2', 'Wheels and arm, one matrix');

  s = D.slide(
    'Text left',
    'One short rule for the wheels',
    [
      'The arm leads the hand along the circle. The wheels have one job: **keep the hand 60 cm in front of the shoulder**.',
      'Is the hand too far ahead? Drive forwards. Too close? Drive backwards.',
      'Example: the hand is 66 cm ahead. That is 0.06 m too far. The rule asks the wheels for 4 × 0.06 = **0.24 m/s**.',
    ],
    `THE RULE (4 min)
This is a P controller (A2.5): speed = strength × error. The strength 4 has the unit 1/s: with a hand that stands still, the error falls to 37% in 0.25 s and to 5% in 0.75 s. This is the formula alone.
THE RULE GIVES A WISH. Real wheels need time to speed up. The wheels of the exercise speed up with at most 0.6 m/s² and never drive faster than 0.5 m/s. With these limits, 68% of an error of 6 cm are left after 0.25 s, and 9% after 0.75 s.
THE RULE LOOKS ONLY FORWARDS: it holds the forward part of the distance at 60 cm. The true distance from the shoulder is 67 cm at the start and about 75 cm at 90 degrees, because the handle ends 45 cm beside the shoulder. All this is inside the good range of the slide before.
QUESTION: "The hand is 57 cm ahead. What do the wheels do?" 4 × (−0.03) = −0.12 m/s: slowly backwards.
A larger strength follows more closely, but reacts to every small shake. With 0.5 instead of 4 the robot still gets through, needs 10.4 instead of 8.5 s, and pushes with 61 instead of 39 N.
WITH 0.40 m instead of 0.60 m the robot drives too close: the front corner of its base touches the door and pushes it. From a door angle of 27 degrees on, the door leans on this corner and turns the whole robot away (10 of 10). With 0.80 m the arm is too stretched and the robot gets stuck (10 of 10).
An early paper with this idea: Yamamoto and Yun 1994.`,
  );
  D.img(s, G + 'B4_topic2_rule.gif', 5.7, 1.35, 7.03, 3.461, 'Animation from above: the same rule at a push door and at a pull door. The robot drives forwards after the door, or backwards');
  H.formula(s, 'B4_eq_rule', ['v: wanted wheel speed in m/s', 'd: from the shoulder to the hand, straight ahead', '4: how strongly, per second'], 5.7, 4.95, 7.03, 1.3, { fs: 20, split: 3.95, size: 15 });
  src(s, 'Idea: ' + H.cites('yamamoto1994') + '. Calculated with the numbers of the exercise.', 5.7, 6.38, 7.03);

  s = D.slide(
    'Text left',
    'The same rule drives backwards',
    [
      'Now a **pull door**. In the program we change one word: “push” becomes “pull”.',
      'The hand comes closer to the robot, for example 55 cm. The rule gives 4 × (−0.05) = **−0.20 m/s**. The robot drives backwards.',
      'The program has no line that says “go back”. It follows from the rule.',
      'The door was open by 70° after **4.1 s**, in 10 of 10 tries.',
    ],
    `PULL DOOR (3 min)
PREDICT FIRST: ask before you start the animation. Many expect that the robot stands still or drives into the door.
This is experiment 3 of the exercise.
The robot stops at 70 degrees. To go through, it would have to drive around the open door and keep it open with something else. This needs a plan (B4.4 and B4.G7).
With a closer of 60 N, 7 of 10 tries opened the pull door and 3 fell. Pulling is a little worse for this robot than pushing: its arm is in front, so the centre of mass is closer to the front wheels.`,
  );
  await H.fig(s, G + 'B4_topic2_pull.gif', 'Animation: the simulated robot pulls the door open and drives backwards', { key: 'A good rule can cover cases that its author did not write down. Test them all the same.', fs: 17 });

  s = D.slide(
    'Text left',
    'What the wheels really do',
    [
      'The program leads the hand along its circle with a steady 25 cm/s. The wheels do not move steadily.',
      'At first the handle moves straight away from the robot, and the wheels are fast. Then it moves more and more to the side, and the wheels become slower.',
      'After 5 s the push door is open. The robot speeds up to 40 cm/s and drives through.',
    ],
    `READ THE CURVE (3 min)
QUESTION before you explain: "Why does the orange curve fall between 1 and 5 seconds?" The handle turns to the side, there is less way forwards.
At 60 degrees the forward part of the hand speed is 56%. (For a bar exactly on the leaf it would be cos 60° = 50%; ours stands 6 cm in front of it.)
QUESTION: "Where is the moment when the door is open?" At 4.9 s, where the curve begins to rise. The wheels speed up with 0.6 m/s², so they reach 0.4 m/s about 0.6 s later.
STEADY is the goal of the hand. The hand itself hangs on a virtual spring: it starts slowly, is a little too fast after half a second, and moves with 25 cm/s from 0.75 s on.
The pull curve is almost the mirror image.`,
  );
  await H.fig(s, A + 'B4_topic2_wheels.png', 'Speed of the wheels over time. Push door: up to 0.24 metres per second, falling to 0.06, then 0.4 to drive through. Pull door: the same with a minus sign', { key: 'The curve was not planned. It follows from one rule and the circle of the door.' });

  s = D.slide(
    'Text left',
    'The base moves and the hand stays',
    [
      'The freedom also works the other way round: the robot moves, and its hand does not.',
      'Our robot rolls back with 10 cm/s. At the same time the shoulder turns with 12° per second and the elbow with 17° per second the other way. The hand stays at the bar.',
      'So a robot can look for a better place to stand **without letting go**.',
    ],
    `THE HAND STAYS (3 min)
TRY IT: hold a full cup (or a pen upright on the table) and walk half a circle around it.
In A2.G6 this was the "null space" of an arm: motion that the hand does not notice. Here the wheels are a part of it.
B1.6 looked at the same motion with errors: if the base slips by 1 cm and nobody measures it, the hand moves by 1 cm as well. The arm can only correct what the robot measures.
In the animation the base moves on a small closed curve. Our robot in the exercise could only do the part forwards and backwards.`,
  );
  await H.fig(s, G + 'B4_topic2_hand_stays.gif', 'Animation from above: the base moves on a small closed curve, shoulder and elbow turn, and the hand stays at the same place', {});
  D.deeper(s, 'B4.G2', 'Wheels and arm, one matrix');

  s = D.slide(
    'Text left',
    'Each motor moves the hand in its own direction',
    [
      'Turn one motor at a time and watch the hand:',
      '**Wheels:** straight ahead.',
      '[[t|Shoulder:]] forwards and to the left, around the shoulder.',
      '[[s|Elbow:]] mostly to the left, around the elbow.',
      'To move the hand straight ahead, the robot adds these arrows. It takes more of one and less of another, or even a backward piece.',
    ],
    `THREE ARROWS (3 min)
The three arrows are the three columns of the Jacobian. On the slide we need no matrix.
Arrow lengths: for equal joint speeds. The shoulder arrow is longer than the elbow arrow, because the hand is 67 cm from the shoulder and 45 cm from the elbow.
QUESTION: "Which two motors can move the hand straight to the left without the wheels?" Shoulder and elbow together.
The upper body is the fourth motor. Its arrow points in the same direction as the one of the wheels.`,
  );
  await H.fig(s, A + 'B4_topic2_directions.png', 'Robot from above with three arrows at the hand: wheels straight ahead, shoulder forwards and left, elbow left', { key: 'The hand moves by the sum of all arrows.' });

  s = D.slide(
    'Title only',
    'Four answers to the same wish',
    null,
    `FOUR ANSWERS (4 min)
The wish: hand 25 cm/s straight ahead. Pose at the start of the exercise (B4_numbers.py).
Check one line with the class if they know the Jacobian: 1 × 0.125 + 0.29 × 0.27 − 0.127 × (−0.37) = 0.25.
Minus means: the elbow opens while the shoulder turns.
"Little effort": the computer minimises wheels² + shoulder² + elbow². The metre per second of the wheels and the radian per second of a joint are different units. So somebody has to choose what 1 m/s costs. In the last line one unit of wheel speed costs 25 times more. The result changes completely. The price is a decision of the engineer.
This is also how the priority between base and arm is set in many real programs.`,
  );
  D.table(
    s,
    [
      ['Hand: 25 cm/s straight ahead', 'Wheels', 'Shoulder', 'Elbow'],
      ['Only the wheels', '25 cm/s', '0', '0'],
      ['Only the arm', '0', '31° per s', '−43° per s'],
      ['Half and half', '12.5 cm/s', '15° per s', '−21° per s'],
      ['Cheapest mix, if wheels are expensive', '8.7 cm/s', '20° per s', '−28° per s'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.23, 2.3, 2.3, 2.3], fs: 19, rowH: [0.55, 0.68, 0.68, 0.68, 0.68], align: ['left', 'center', 'center', 'center'] },
  );
  D.txt(s, ['The hand moves in the same way in all four lines, so the engineer may choose. Give each motor a **price** for moving. Then the computer finds the cheapest mix that moves the hand correctly.'], { x: 0.6, y: 4.85, w: 12.13, h: 0.85, fontSize: 18 });
  key(s, 'Useful prices: energy, distance from a limit, comfort of the arm. The best price today is **balance**.', 5.8, 0.75);
  D.deeper(s, 'B4.G2', 'Wheels and arm, one matrix');

  s = D.slide('Title only', 'What to remember from B4.2', null, `TAKEAWAY (1 min)
QUESTION: "Explain the rule of the wheels to somebody on the phone, in one sentence."`);
  H.takeaway(
    s,
    [
      ['Share', 'Wheels for the **long way**, arm for the **exact end**.', X.A],
      ['Rule', 'The wheels keep the hand **60 cm** in front of the shoulder. This one rule opens push and pull doors.', X.S],
      ['Stay', 'The base can move while the hand **stays**. So the robot can change its place without letting go.', X.T],
      ['Price', 'Many mixtures move the hand equally. A **price** for each motor picks one.', X.INK],
    ],
    1.05,
    1.2,
  );

  // ═════════════════════════════ B4.3
  D.section('B4.3 Not pushing itself over', 'B4.3');
  s = opener('B4.3', 'Why does it not push itself over?', ['The door is heavier now: 90 N instead of 30 N. The robot weighs 40 kg, and yet it falls after 0.7 seconds.'], 'About 49 minutes', `TRANSITION (1 min)
Let the animation run three times without a word. Then ask: "Who pushed the robot over?" The right answer is: the robot itself.`);
  await D.fit(s, G + 'B4_topic3_opener.gif', 7.5, 1.0, 5.3, 5.3, 'Animation: the robot pushes a heavy door and tips backwards');

  s = D.slide(
    'Text left',
    'Whoever pushes is pushed back',
    [
      'Sit on an office chair with wheels and push a wall. You roll away from it.',
      'The wall pushes back with **the same force**, in the opposite direction. This is Newton’s third law, and it holds for every touch.',
      'Our robot does not roll away, because its wheels grip the floor.',
      'But the push of the door arrives high up at the hand, and the grip acts down at the floor. Together they turn the robot.',
    ],
    `NEWTON'S THIRD LAW (3 min)
Do it sitting, with a chair that cannot tip easily. Do not stand on a skateboard or on a chair with wheels.
QUESTION: "Which force is larger, that of the robot on the door or that of the door on the robot?" They are equal at every moment, also while the door accelerates.
Convention of the course: F is the force of the hand on its surroundings. On this topic we draw what acts on the robot, because we want to know whether the robot falls.`,
  );
  await H.fig(s, A + 'B4_topic3_office_chair.png', 'A person sits on an office chair with wheels and pushes a wall. The wall pushes back and the person rolls away', { key: '60 N on the door are also 60 N on the robot.' });

  s = D.slide(
    'Text left',
    'Two turning forces act against each other',
    [
      'The door pushes at the hand, **1.0 m** above the floor. This tries to turn the robot backwards, over its back wheels.',
      'The weight acts at the **centre of mass**. It is 21 cm in front of the back wheels and holds the robot down.',
      'A turning force (**torque**, from A4) is force times distance. High up or far away, a small force is enough.',
    ],
    `TWO TURNING FORCES (4 min)
Show it with a tall box, for example a milk carton: push at the bottom, it slides. Push at the top, it tips.
The edge about which the robot turns is the line where the back wheels touch the floor. The forces of the floor on these wheels have no lever arm about this line, so they do not appear in the calculation.
Why 21.3 cm and not 20 cm? The arm is stretched forwards and moves the centre of mass by 1.3 cm.
A5.1 did the same for a robot that brakes. There the turning force came from its own inertia, here it comes from the door.`,
  );
  await H.fig(s, A + 'B4_topic3_two_turns.png', 'Side view of the robot at the door: the door pushes back at 1.0 m height, the weight acts 21 cm in front of the back wheels', { key: 'Compare two products: push × height against weight × distance.' });

  s = D.slide(
    'Text left',
    'When does it tip?',
    [
      'The robot tips when the door turns it more strongly than its weight holds it.',
      'Exactly at the limit both products are equal. For a slow push on flat ground this gives the largest push.',
      'Our robot: **84 N**. This is only a fifth of its weight.',
      'Three things help: more weight, a wider distance between the wheels, or a lower hand.',
    ],
    `THE FORMULA (4 min)
F z = m g b, divided by z.
CHECK with the class: 40 × 9.81 = 392 N, times 0.213 m is 83.6 N m, divided by 1.0 m.
QUESTIONS: "Handle at 60 cm?" 139 N. "Handle at 1.4 m?" 60 N. "Robot of 80 kg?" 167 N.
VALID FOR: a stiff robot on a flat floor, slow motion, a horizontal push straight at the robot, no sliding, no other support. "Distance" always means the shortest distance from the edge to the line of the force, at a right angle. In motion, the acceleration of the robot counts as well (A5.1): 0.6 m/s² moves the centre of pressure by 2.7 cm.
PULL: the edge is then the front wheels. The centre of mass is 18.7 cm behind them, so our robot tips at 73 N.`,
  );
  H.formula(s, 'B4_eq_tip', ['F: largest push at the hand', 'm g: weight of the robot', 'b: from the centre of mass to the back wheels', 'z: height of the hand'], 5.7, 1.35, 7.03, 1.75, { fs: 26, split: 2.7, size: 16 });
  H.rows(
    s,
    [
      ['m g', '40 kg × 9.81 = 392 N', X.T],
      ['b', '0.213 m', X.T],
      ['z', '1.0 m', X.A],
      ['F', '392 × 0.213 / 1.0 = **84 N**', X.A],
    ],
    5.7,
    3.3,
    7.03,
    0.7,
    0.12,
    1.3,
    { f1: 20, f2: 19 },
  );

  s = D.slide(
    'Title only',
    'Does the simulated robot obey this formula?',
    null,
    `CHECK BEFORE YOU TRUST (3 min)
We let the force grow by 5 N per second and wrote down the moment when the front wheels lost the floor.
Why do we do this? The next slides use hundreds of simulated tries. They are worth something only if the simulator gets this simple case right.
It did not at first. Our first version of the robot could not fall at all, and the second one fell in slow motion. Both were faults of the simulation. B4.G10 tells the story.
The values with the hand are 1 to 2 N lower or higher than the formula, because the arm gives way a little and the hand moves by some millimetres.
Program: source/B4/B4_webots_checks.py.`,
  );
  D.table(
    s,
    [
      ['The push grows slowly. When do the wheels lift?', 'Simulator', 'Formula'],
      ['Push in the middle, robot upright', '83.0 N', '82.8 N'],
      ['Push in the middle, body leans by 15 cm', '112.4 N', '112.2 N'],
      ['Hand pushes a blocked door, upright', '82.3 N', '83.6 N'],
      ['Hand pushes a blocked door, leans by 15 cm', '110.2 N', '111.0 N'],
      ['Hand pulls, upright', '74.4 N', '73.4 N'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [7.53, 2.3, 2.3], fs: 19, rowH: [0.55, 0.65, 0.65, 0.65, 0.65, 0.65], align: ['left', 'center', 'center'] },
  );
  key(s, 'The two never differ by more than 2%. For this question we may trust the simulator. Always do such a test first.', 5.55, 0.85);
  D.deeper(s, 'B4.G10', 'Two errors that we found');

  s = D.slide(
    'Text left',
    'The centre of pressure warns early',
    [
      'The floor pushes up at all wheels. Together these forces act like one force at one point: the **centre of pressure**.',
      'Without a push it lies under the centre of mass. Every 4 N of push move it back by 1 cm.',
      'When it reaches the back wheels, the front wheels lift.',
      'The way that is left is the **reserve**. Our exercise estimates it from the push of the hand.',
    ],
    `CENTRE OF PRESSURE (4 min)
A robot can measure it: a force sensor at each wheel or under each foot is enough. On flat ground it is the same as the zero moment point of walking robots (B1.G11).
OUR DISC IS CALCULATED, NOT MEASURED: from the centre of mass and the push that the program commands. The acceleration of the robot and touches of its base are left out. So it is an estimate for slow motion. A second estimate with the acceleration differs by up to 2 cm in 95% of the time, and for a moment by 12 cm (B4.G10).
QUESTION: "Our robot pushes with 41 N. How far has the point moved?" 41 / 3.9 = 10.4 cm. Half of the way is used.
The warning comes before anything moves. A tilt sensor says something only when the wheels are already in the air.
In the exercise the orange disc on the green ruler shows this point.`,
  );
  await H.fig(s, G + 'B4_topic3_ramp.gif', 'Animation from the side: the push grows, the orange centre of pressure moves to the back wheels, then the robot tips at 84 newtons', { cap: 'Green: the distance between the wheels. Orange: the centre of pressure.' });

  s = D.slide(
    'Text left',
    'The first half second is the dangerous one',
    [
      'The curves show the reserve during four runs.',
      '**30 N:** always more than 11 cm.',
      '**60 N:** only 2 cm are left after 0.35 s. Then it recovers.',
      '**90 N:** nothing is left after 0.25 s. The robot falls.',
      'At the start the hand must overcome the closer **and** set 30 kg of door in motion. So it pushes with 75 N at a closer of 60 N.',
    ],
    `RESERVE OVER TIME (3 min)
Dashed: 90 N with the body leaning by 15 cm. It first leans (the reserve grows), then pushes. The smallest reserve is 1.0 cm.
QUESTION: "What could the robot do to have a calmer start?" Push more slowly at first. With a hand speed of 0.8 m/s instead of 0.25 m/s even the light door (30 N) needs 105 N, and 7 of 10 robots fell.
THE RESERVE IS AN ESTIMATE FOR SLOW MOTION. Two examples from our tries: one robot with 0.8 m/s had a reserve of -3 cm for a moment and still got through. A robot that drives too close (0.40 m instead of 0.60 m) always has more than 11 cm, and still the door turns it away, because the calculation does not know that the door touches the base.
The red curve comes back up at the end: the robot already tilts, and the hand loses the pressure at the door.`,
  );
  await H.fig(s, A + 'B4_topic3_reserve.png', 'Reserve over time for closers of 30, 60 and 90 newtons, and for 90 newtons with a leaning body', { key: 'Slow starts save balance: fast starts need a larger push.' });

  s = D.slide(
    'Text left',
    'Lean into it',
    [
      'You lean forwards when you push a car. The robot can do the same.',
      'Its upper body moves forwards by 15 cm. Body and arm are about half of its mass, so its centre of mass moves by **7 cm**.',
      'It is now 28 cm in front of the back wheels.',
      'The limit grows from 84 N to **111 N**. The motors have not become stronger.',
    ],
    `LEAN (3 min)
Let a student push the wall upright and then leaning, and ask what the feet feel.
18.8 of the 40 kg move by 15 cm: 0.15 × 18.8 / 40 = 7.0 cm.
Pulling: lean backwards. The limit then grows from 73 to 101 N.
Real robots lean by bending at the hip or by moving a heavy battery. A robot without such a joint can only become heavier or wider, or hold the handle lower.
CAREFUL: leaning helps only while the door pushes. B4.4 shows what happens if it stops.`,
  );
  await H.fig(s, A + 'B4_topic3_lean.png', 'The robot upright and leaning by 15 cm. The centre of mass is 21 or 28 cm in front of the back wheels, the limits are 84 and 111 newtons', { key: 'Leaning moves the weight against the push.' });

  s = D.slide(
    'Text top',
    'The same door, once upright and once leaning',
    ['The closer pushes with **90 N** in both films. Before you look: what will the leaning robot do differently in the first second?'],
    `COMPARE (2 min)
Collect the guesses first, then let the films run. Then tell the result: left, 10 of 10 tries fell. Right, 9 of 10 went through, one fell.
WHAT IS DIFFERENT IN THE FIRST SECOND? The right robot gets ready first. For 0.8 s its body moves forwards, its wheels roll back by 11 cm, and the hand only touches the bar with about 7 N. Then the push grows quickly: 70 N after 1.0 s, 109 N after 1.2 s.
QUESTION: "Is 9 of 10 good enough for a hospital?" No. One fall in ten doors is far too many. In a real robot we would limit the push as well (B4.5), or choose a heavier base.`,
  );
  D.img(s, G + 'B4_topic3_fall_and_lean.gif', 1.6, 2.0, 10.1, 4.3, 'Two animations side by side. Upright: the robot tips over. Leaning by 15 cm: the robot opens the door');
  D.txt(s, '**Left:** the body stays upright. **Right:** the body leans by 15 cm. How often does each one work in 10 tries?', { x: 1.6, y: 6.33, w: 10.1, h: 0.34, fontSize: 16, align: 'center' });

  s = D.slide(
    'Text left',
    'A map of 340 tries',
    [
      'Each field stands for five tries with a slightly different start, door and floor. The number says how many went through.',
      'The dashed line is the limit from our formula.',
      'The robot already fails 10 to 20 N before the line. The formula is for a calm push. A door in motion needs more.',
      'Every 5 cm of leaning help with about 10 N.',
    ],
    `READ THE MAP (3 min)
4 rows × 17 columns × 5 tries = 340 tries.
Row 0 cm: all tries work up to 60 N, none from 80 N on. Row 15 cm: all work up to 90 N, none from 110 N on.
STRIPES: in 4 of the 340 tries the robot turned away before it fell or got through.
QUESTION: "The closer has 70 N. How far should the body lean?" 5 cm worked in 5 of 5 tries, 10 cm leaves more reserve.
Between green and red there is always a mixed zone. A robot that works in this zone works "sometimes". One successful film from this zone proves very little.`,
  );
  await H.fig(s, A + 'B4_topic3_map_lean.png', 'Map: leaning from 0 to 15 cm against the force of the closer from 40 to 120 newtons. The border between success and falling moves from about 65 to about 95 newtons', { key: 'Near the border, the result depends on chance.' });

  s = D.slide(
    'Text left',
    'On a wet floor it slides before it tips',
    [
      'The wheels can only push as hard as they grip. The limit is at most **grip × weight**. The grip here is the **friction coefficient** of A5.',
      'Dry floor, grip 0.8: 0.8 × 392 = **314 N**. This is much more than the 84 N for tipping.',
      'Wet and soapy, grip 0.15: only **59 N**.',
      'Now the closer pushes with 60 N. The robot does not fall. Its wheels slide and it turns away from the door, in 10 of 10 tries.',
    ],
    `SLIDING (3 min)
0.8 and 0.15 are round numbers for rubber on a dry floor and on a soapy one. Measure your own floor before you trust them.
Why does the robot turn? The hand pushes 29 cm beside the middle. The floor must stop the sliding AND the turning, so less is left against the push. Measured with a slowly growing force, grip 0.05, 0.10, 0.15: push in the middle 24, 43, 63 N (formula 20, 39, 59 N); push of the hand 20, 35, 48 N. With 0.25 the hand moves the robot at 71 N, the formula says 98 N.
So grip × weight is an upper bound. It is reached only if the push goes through the middle.
MEASURED in the tries: the wheels had slid by about 32 cm when the robot had turned by 60 degrees. There we stop the run, after 1.3 s on average, with the door open by 9 to 25 degrees. "Slid" is the difference between the rolling of the wheels and the real motion of the robot.
QUESTION: "Does leaning help now?" No. Leaning moves the weight, but the weight stays the same, and so does the grip. Measured: leaning by 15 cm on the same floor, 10 of 10 turned away.`,
  );
  await H.fig(s, A + 'B4_topic3_wet.jpg', 'The simulated robot has slid and turned to the side in front of the door', { key: 'Two limits: tipping and sliding. The smaller one decides.', cap: 'Closer 60 N, grip 0.15: the end of a try' });

  s = D.slide(
    'Text left',
    'Slide or tip? The floor decides',
    [
      'The same robot, upright, on floors with different grip: 400 tries.',
      '**Low grip:** the wheels slide, and the robot turns away (stripes).',
      '**High grip:** the robot tips over (red).',
      'Our formulas put the change at a grip of **0.21**: b divided by z, 21 cm / 100 cm.',
      'In the tries it comes later, between **0.3 and 0.4**. The hand pushes beside the middle, so the floor must also stop the turning.',
    ],
    `SLIDE OR TIP (3 min)
Set both limits equal: grip × m g = m g b / z. The weight cancels out. So a heavier robot tips and slides later, but the change between the two stays at the same grip.
0.21 IS THE VALUE OF THE SIMPLE MODEL: a slow push through the middle of the robot. In the map more grip still helps above it. Closer 60 N: 0 of 5 went through with a grip of 0.20, 1 of 5 with 0.25, 5 of 5 with 0.30. With 80 N and a grip of 0.30 all five robots still slid; with 0.40 four of five fell.
STRIPES (197 tries): the wheels had slid by more than 2 cm before the robot tilted by 1 degree. 193 of these robots turned away by 60 degrees, 4 got stuck. 7 of the 37 robots that fell over had slid first, too.
A5.5 found the same rule for a braking robot, with the height of its centre of mass instead of the height of the hand.
QUESTION: "Which failure do you prefer?" Sliding is usually less dangerous. Some engineers choose tyres so that the robot slides before it tips. But then it cannot open heavy doors.`,
  );
  await H.fig(s, A + 'B4_topic3_map_grip.png', 'Map: grip of the floor from 0.05 to 0.50 against the force of the closer. With heavy doors the wheels slide up to a grip of 0.3, and the robot falls from 0.4 on', { key: 'Tall and narrow robots tip. Low and wide robots slide.' });

  s = D.slide(
    'Text left',
    'A load in the hand moves the weight too',
    [
      'The robot does not push now. It holds a box, 80 cm in front of its middle.',
      'Robot and box have one common centre of mass. It moves forwards with every kilogram.',
      'With **10 kg** only 2 cm are left to the front wheels. One short stop, and the robot tips forwards.',
      'So carry loads close to the body, as you do with a heavy bag.',
    ],
    `LOAD (3 min)
The robot stretches its arm, so without a load its centre of mass is already 2.2 cm in front of the middle: 17.8 cm are left. Lever rule with 10 kg: (40 × 0.022 + 10 × 0.80) / 50 = 0.178 m, so 2.2 cm are left. 5 kg: 9.2 cm. 2 kg: 14.1 cm.
BRAKING: largest braking before the back wheels lift = g × distance / height of the centre of mass: 4.0 m/s² without a load, 1.8 with 5 kg, 0.4 with 10 kg. 0.4 m/s² is a very gentle stop.
The balance limit is often smaller than the limit of the motors. A data sheet may say "carries 10 kg", and this holds only for one posture.
QUESTION: "How could the robot carry 10 kg safely?" Hold it at 30 cm: 6 cm of shift. Lean backwards. Drive and stop slowly.
A5.1 has more about braking with a load.`,
  );
  await H.fig(s, A + 'B4_topic3_load.png', 'The robot holds a box far in front of it. The common centre of mass moves to the front wheels: 18, 9 and 2 cm are left for 0, 5 and 10 kg', { key: 'What a robot can carry depends on where it holds it.' });

  s = D.slide(
    'Title only',
    'Your turn: paper and pencil',
    null,
    `CLASS EXERCISE (6 min)
Four minutes alone, two minutes with a neighbour. Everybody needs only the two rules of this topic. The answers are on the next slide.`,
  );
  D.txt(s, ['Another robot stands in front of another door. It weighs **60 kg**. Its centre of mass is **25 cm** in front of its back wheels. Its hand pushes **1.1 m** above the floor. Calculate with g = 10 m/s².'], { x: 0.6, y: 1.3, w: 12.13, h: 0.85, fontSize: 19 });
  H.rows(
    s,
    [
      ['1', 'At which push does it tip over?', X.T],
      ['2', 'The floor has a grip of 0.2. Does the robot slide or tip first?', X.A],
      ['3', 'It leans, and its centre of mass moves forwards by 10 cm. What is the new limit for tipping?', X.T],
      ['4', 'The handle is at 0.7 m instead of 1.1 m, and the robot stands upright. What changes?', X.S],
    ],
    0.6,
    2.35,
    12.13,
    0.95,
    0.13,
    0.9,
    { f1: 22, f2: 19 },
  );

  s = D.slide(
    'Title only',
    'Paper and pencil: the answers',
    null,
    `ANSWERS (3 min)
1: 600 N × 0.25 m / 1.1 m = 136 N.
2: grip limit 0.2 × 600 N = 120 N. 120 is smaller than 136, so it slides. Check: b / z = 0.25 / 1.1 = 0.23, the floor has less than this.
3: 600 × 0.35 / 1.1 = 191 N. On the floor with grip 0.2 this does not help: it still slides at 120 N.
4: 600 × 0.25 / 0.7 = 214 N. A long vertical bar lets the robot choose the height.
Common mistake: to use the mass (60) instead of the weight (600).`,
  );
  H.rows(
    s,
    [
      ['1', '600 N × 0.25 m / 1.1 m = **136 N**', X.T],
      ['2', '0.2 × 600 N = **120 N**. This is less than 136 N, so it slides first.', X.A],
      ['3', '600 N × 0.35 m / 1.1 m = **191 N**. On the floor of question 2 this does not help: it still slides at 120 N.', X.T],
      ['4', '600 N × 0.25 m / 0.7 m = **214 N**. A lower hand is a stronger hand.', X.S],
    ],
    0.6,
    1.35,
    12.13,
    1.05,
    0.13,
    0.9,
    { f1: 22, f2: 19 },
  );
  key(s, 'Always calculate both limits. The smaller one is the real one.', 6.0, 0.62);

  s = D.slide('Title only', 'What to remember from B4.3', null, `TAKEAWAY (1 min)
QUESTION: "Which of these four sentences also holds for a person?" All of them.`);
  H.takeaway(
    s,
    [
      ['Back', 'Every push on the door is also a push **on the robot**.', X.A],
      ['Tip', 'It tips when push × height is larger than weight × distance to the wheels. Our robot: **84 N**.', X.T],
      ['Slide', 'It slides when the push is larger than grip × weight, or earlier if it also turns. The **smaller** limit decides.', X.S],
      ['Lean', 'Leaning by 15 cm gives **111 N**. A slow start and a lower hand help too.', X.INK],
    ],
    1.05,
    1.2,
  );

  // ═════════════════════════════ B4.4
  D.section('B4.4 When it needs a step', 'B4.4');
  s = opener('B4.4', 'When does it need a step?', ['Now the robot has legs. Its feet are small, but it can put them somewhere else.'], 'About 23 minutes', `TRANSITION (1 min)
All rules of B4.3 stay valid. Only the ground under the robot changes: two feet instead of four wheels.
The picture shows the model of the humanoid G1 in the middle of a step. The posture is calculated for this picture.`);
  await D.fit(s, A + 'B4_topic4_opener.png', 7.4, 0.8, 5.4, 5.8, 'The humanoid G1 in the middle of a step');

  s = D.slide(
    'Text left',
    'Two feet are a small piece of ground',
    [
      'Between the wheels of our robot there are 40 cm. A humanoid with its feet side by side has the length of one foot: **17 cm** for the model of the G1.',
      'We used the formula of B4.3 for this model. Upright and with stiff legs, a push of **17 N** at 1 m height tips it backwards.',
      'That is less than the 22 N that an accessible door may need.',
    ],
    `SMALL FEET (3 min)
G1 is a humanoid of the company Unitree, 1.32 m tall. The numbers come from the simulation model that is published in MuJoCo Menagerie: 33.3 kg, contact points of the foot 17 cm apart, centre of mass 5.3 cm in front of the back edge in the standing posture of the model.
33.3 × 9.81 × 0.053 / 1.0 = 17 N. For pulling: 38 N, because there is more foot in front.
This is a calculation for one posture, not a test of the real robot. The real robot leans, bends its knees and steps, and so it can push much harder.
With one foot 40 cm further back, and the weight above the middle between the feet, the same calculation gives 97 N. The support area is then a long slanted shape, and straight behind the centre of mass it reaches 30 cm back. Only if the weight is first moved sideways over the line of the back foot, it is 148 N (45 cm).`,
  );
  await H.fig(s, A + 'B4_topic4_feet.png', 'From above, to scale: the support area of our wheeled robot is 40 cm long, that of the G1 with feet side by side 17 cm, that of a person 25 cm', { key: 'With one foot 40 cm further back, the same calculation gives **97 N** instead of 17 N. This is why you step before you push.', fs: 20, src: 'Model: ' + H.cites('menagerie') + '. Calculated in B4_numbers.py.' });

  s = D.slide(
    'Text left',
    'People lean before they pull',
    [
      'A person of 60 kg pulls a door with 60 N, 1 m above the floor.',
      'Two products must be equal again: 60 N × 1.0 m = 589 N × distance. The distance is **10 cm**.',
      'So the person puts the weight 10 cm behind the middle of the foot. The door holds the person, and the person pulls the door.',
      'The heel is only 12.5 cm behind the middle. There is not much left.',
    ],
    `LEAN BACK (3 min)
Do it: pull at a closed door with a straight body, slowly harder. The toes feel more and more weight, because the door pulls the body forwards. Then you lean back without thinking, and the weight comes back to the middle of the foot.
Foot 25 cm long, centre of mass 90 cm high, both are round numbers for an adult.
Without leaning the largest pull is 589 × 0.125 / 1.0 = 74 N, with the whole weight on the toes: the pull of the door turns the body forwards, so the centre of pressure goes to the toes.
A robot has to begin to lean before the hand pulls. In our exercise the program waits 0.8 s for this.`,
  );
  await H.fig(s, A + 'B4_topic4_lean_back.png', 'A person of 60 kg leans back by 10 cm and pulls a door with 60 newtons at a height of 1 metre', { key: 'Lean first, pull second. The body gets ready before the hand pulls.', fs: 17 });

  s = D.slide(
    'Text left',
    'Then the door comes free',
    [
      'Some doors stick. You pull harder and harder, and suddenly the door opens easily.',
      'Now the pull of the door is gone. Only the weight is left, and it is 10 cm behind the middle of the foot.',
      'The body begins to fall backwards.',
      'The same happens when a hand slips off the handle, or when somebody opens the door from the other side.',
    ],
    `THE DOOR COMES FREE (3 min)
Everybody has felt this once. Ask for stories.
The strength of the pull changes in a few milliseconds. The lean needs several tenths of a second to change.
QUESTION: "And at a push door?" The same, forwards: you fall into the room.
For our robot on wheels: if it leans by 15 cm and the door gives way, its centre of mass is still 12 cm behind the front wheels. Wide wheels forgive this mistake, small feet do not.`,
  );
  await H.fig(s, A + 'B4_topic4_free.png', 'Left: a person pulls with 60 newtons and leans back, door and weight hold each other. Right: the door comes free, only the weight is left and the person begins to fall', { key: 'The lean that helped a moment ago is now the danger.' });

  s = D.slide(
    'Text left',
    'There is less time than you need to react',
    [
      'The curve shows where the falling body would have to put its foot: the **capture point** of B1.',
      'If the feet press as before, it passes the heel after **0.06 s**. From then on, pushing with the feet alone cannot save the person. A step can.',
      'In experiments with standing people, the first muscles answered after 0.07 to 0.11 s.',
      'So in this example the reaction comes too late to keep the feet where they are.',
    ],
    `TOO LATE (3 min)
Capture point (B1.3): x + v √(h/g), with h = 0.9 m. As long as the centre of pressure stays in the middle of the foot, it grows with e^(t / 0.30 s). Start 10.2 cm, heel at 12.5 cm: 0.30 s × ln(12.5 / 10.2) = 0.062 s. After 0.3 s it is 27 cm behind the middle of the foot.
ASSUMPTION: the person does not react at all in this time. Somebody who presses the heels down at once has longer. Somebody who pulled harder has less. So 0.06 s belongs to this example. It is no limit for all people.
The 73 to 110 ms come from Horak and Nashner (1986): standing people whose floor was moved suddenly. This is another situation than a door, so use the number only as a rough size.
A robot can react faster: in 1 to 10 ms if its force sensors are good. But then its motors must move the leg, and this takes several tenths of a second.
People prepare: one foot behind, knees bent, a second hand near the frame.`,
  );
  await H.fig(s, A + 'B4_topic4_late.png', 'Where the body would land, over the time after the door comes free. Start 10 cm, the heel at 12.5 cm is passed after 62 milliseconds, 27 cm after 300 milliseconds', { key: 'What saves you: one foot behind, knees bent.', src: 'Reaction times: ' + H.cites('horak1986') + '. Curve: own calculation.' });

  s = D.slide(
    'Text left',
    'Three ways to save the balance',
    [
      '**1  Ankles.** For a small push. The feet press harder on the toes or on the heels.',
      '**2  Hips and arms.** For a larger push. The body bends quickly, and the arms swing.',
      '**3  A step.** For a strong push. The foot goes to the capture point.',
      'Stand on one leg beside a wall and look at your foot. You see the small work of the ankle.',
    ],
    `THREE WAYS (3 min)
Ankle and hip strategy: Horak and Nashner (1986) described them for people. Stephens (2007) described the same three for humanoid robots, with the limits of each.
The person on one leg: beside a wall or a table, both hands free to hold. Nobody pushes.
1 moves the centre of pressure inside the foot. 2 uses the turning of the body (angular momentum, B4.G3). 3 makes a new support area.
At 0.5 m/s the capture point is 15 cm ahead (0.5 m/s × 0.30 s, B1.3). With another 0.3 s of delay it is 41 cm.
Which one comes first? People often mix them. A robot program can calculate all three in one step (B4.G5).`,
  );
  await H.fig(s, A + 'B4_topic4_three_ways.png', 'Three persons pushed from behind: the first uses the ankles, the second bends the hips and swings the arms, the third takes a step', { key: 'The stronger the push, the more the body must help.', src: H.cites('horak1986', 'stephens2007') });
  D.deeper(s, 'B4.G3', 'Momentum of the body');

  s = D.slide(
    'Text left',
    'A hand on the frame is a third foot',
    [
      'You climb stairs with a hand on the rail. Every touch with something solid gives support.',
      'A hand that presses against the door frame with only **20 N** at 1.2 m holds a person of 60 kg who leans 4 cm too far.',
      'Robots seldom do this. In the finals of a large competition in 2015 many humanoids fell, and none used a wall or a door frame as support.',
    ],
    `THIRD FOOT (3 min)
20 N × 1.2 m = 24 N m. 589 N × 0.041 m = 24 N m.
The competition: DARPA Robotics Challenge, finals in June 2015. One of the tasks was to open a door and go through. Atkeson and others (2015) wrote about it in their own words: most humanoids fell, and no robot on two legs that fell got up again.
WHY SO SELDOM? The program must plan a touch that is not needed for the task, know that the wall is strong enough, and calculate the forces of three or four contacts together (B4.G4).`,
  );
  await H.fig(s, A + 'B4_topic4_third_foot.png', 'A person leans with one hand against the door frame. 20 newtons times 1.2 metres equals the weight of 589 newtons times 4 centimetres', { key: 'The support area is no longer only on the floor.', src: H.cites('atkeson2015') });
  D.deeper(s, 'B4.G4', 'Balance with a hand');

  s = D.slide(
    'Text left',
    'Walking through needs a plan for feet and hands',
    [
      'Five steps are enough for a push door. But each step has conditions:',
      '- The foot must not stand where the door or the frame is.',
      '- While one foot is in the air, the hand must not push hard.',
      '- The hand can let go only when something else holds the door.',
      'The robot plans **steps and touches together**, a few seconds ahead.',
    ],
    `A PLAN FOR FEET AND HANDS (3 min)
Go through the picture: steps 1 to 3 with the hand at the door. Between 3 and 4 the shoulder or the forearm takes over the door. Then the hand is free.
QUESTION: "Why must the hand not push hard during a step?" Because one foot is even less ground than two: the limit is lower.
Planning over the next seconds with a model of the robot is the topic of C7. How contacts are chosen: B4.G7.
If the door is heavier than expected, the plan has to change on the way.`,
  );
  await H.fig(s, A + 'B4_topic4_footsteps.png', 'Five footsteps through a push door from above. The hand opens during steps 1 to 3, then the body holds the door', { key: 'Who holds the door, and where is the next foot? Both questions belong together.' });
  D.deeper(s, 'B4.G7', 'Planning feet and hands');

  s = D.slide('Title only', 'What to remember from B4.4', null, `TAKEAWAY (1 min)
QUESTION: "A child is light and has small feet. Why can it open a heavy door?" It leans, it steps, and it uses its whole body.`);
  H.takeaway(
    s,
    [
      ['Feet', 'Side by side they are only **17 to 25 cm** long. One foot further back changes everything.', X.S],
      ['Prepare', 'Lean **before** you pull. Get ready for the moment when the door comes free.', X.T],
      ['Save', 'Ankles, hips, step. When the capture point leaves the foot, the ankles alone are **too weak**.', X.A],
      ['Touch', 'A hand on the frame is a **third foot**. Steps and touches are planned together.', X.INK],
    ],
    1.05,
    1.2,
  );

  // ═════════════════════════════ B4.5
  D.section('B4.5 Not everything at once', 'B4.5');
  s = opener('B4.5', 'What if it cannot do everything at once?', ['The door needs 90 N, and the balance allows 84 N. The robot has to decide which wish is more important.'], 'About 39 minutes', `TRANSITION (1 min)
The picture: the robot stands safely in front of a closed door. It obeys its balance limit, and the door stays shut. Is this a success or a failure?
Let the class vote. We come back to it in four slides.`);
  await D.fit(s, A + 'B4_topic5_opener.jpg', 7.3, 1.2, 5.4, 5.0, 'The robot leans on the closed door and does not get through');

  s = D.slide(
    'Title only',
    'Seven things matter in the same moment',
    null,
    `SEVEN THINGS (3 min)
Let the class sort them first: which of these may be broken a little, and which may not?
A LIMIT comes from physics or from safety. A WISH may be fulfilled a little less.
"Do not touch people" is a limit too (E3). We leave it out of the list, because our simulated world has no people.
For a robot with 29 motors all these lines must be fulfilled by the same 29 numbers, many times per second.`,
  );
  D.table(
    s,
    [
      ['What we want', 'Kind', 'If it is broken'],
      ['The robot must not tip over', '[[a|Limit]]', 'It falls'],
      ['Wheels or feet must not slide', '[[a|Limit]]', 'It turns away or falls'],
      ['No motor gives more than it can', '[[a|Limit]]', 'Impossible, or the motor gets too hot'],
      ['The hand stays at the bar and follows the circle', '[[t|Wish]]', 'The door stops, or the hand slips off'],
      ['The arm stays comfortable', '[[t|Wish]]', 'Less freedom for the next second'],
      ['Little energy', '[[t|Wish]]', 'The battery is empty earlier'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.9, 1.6, 4.63], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'The seventh is a wish: be quick. **Limits** must never be broken. **Wishes** are fulfilled as well as possible.', 5.8, 0.75);

  s = D.slide(
    'Text left',
    'The compromise in the middle falls over',
    [
      'The door wants a push of **110 N**. The balance prefers **60 N**.',
      'One idea is to meet in the middle: **85 N**.',
      'This is the worst choice. The door stays shut, because it needs more. And our robot tips over, because its limit is 84 N.',
      'Averages work for wishes. They do not work for limits.',
    ],
    `NO AVERAGE HERE (3 min)
In a real program the average hides behind weights: "balance counts 1, door counts 1". The computer then minimises (F − 110)² + (F − 60)², and the result is 85 N.
With weights 3 to 1 for the balance: 72.5 N. This is safe here, but only by luck. With another door the same weights fall over again.
QUESTION: "Do you know an average from daily life that helps nobody?" A driver who cannot decide between left and right, and hits the tree in the middle.`,
  );
  await H.fig(s, A + 'B4_topic5_compromise.png', 'Scale of the push from 40 to 120 newtons. The balance wants 60, the door 110, the middle is 85 and lies just above the limit of 84', { key: 'First ask whether something is a limit. Only then compare how important the wishes are.', fs: 20 });

  s = D.slide(
    'Title only',
    'Limits first, then the wishes in their order',
    null,
    `THE ORDER (4 min)
Read the picture from left to right as a sieve. Every step may use only the freedom that the steps before have left.
EXAMPLE with our robot: of all pushes from 0 to 150 N the balance limit leaves 0 to 75 N (90% of 84 N). Of these the first wish (door: as close to 100 N as possible) chooses 75 N. The second wish would like to have the wheels stand still; it can still choose between wheels and arm.
If the first wish needs all motors, nothing is left for the second one. Then the second wish is not fulfilled, and that is intended.
Two ways to program it: strictly one after the other, or with very different weights. B4.G6 compares them.`,
  );
  const step = [
    ['Limits', ['Not tipping', 'Not sliding', 'Strength of the motors'], 'They cut away everything that is impossible or dangerous.', X.A],
    ['First wish', ['The hand opens the door'], 'It takes the best of what is left.', X.T],
    ['Second wish', ['The arm stays comfortable'], 'It uses only the freedom that the first wish does not need.', X.S],
    ['Last wish', ['Little energy'], 'It decides between answers that are otherwise equally good.', X.G],
  ];
  step.forEach((r, i) => {
    const x = 0.6 + i * 3.08;
    H.box(s, r[0], null, x, 1.45, 2.88, 0.75, r[3], { fs: 20 });
    D.card(s, x, 2.3, 2.88, 3.2);
    D.txt(s, r[1].map((t) => '- ' + t), { x: x + 0.2, y: 2.45, w: 2.5, h: 1.45, fontSize: 18, paraSpaceAfter: 4 });
    D.txt(s, r[2], { x: x + 0.2, y: 3.95, w: 2.5, h: 1.45, fontSize: 16, color: X.G });
  });
  key(s, 'A later step may never spoil the result of an earlier one. So the order is a decision about what matters most.', 5.75, 0.85);
  D.deeper(s, 'B4.G6', 'Order or weights');

  s = D.slide(
    'Title only',
    'Two orders at the same door',
    null,
    `TWO ORDERS (4 min)
All lines: closer 90 N, experiments 4, 5 and 7 of the exercise, 10 tries each. The two lines with "balance first" use the repaired function. With the mistake that you look for in experiment 7, the upright robot stops at 71 N.
Line 2 is the picture of the opener: upright, and not successful. For most jobs this is the better failure: the robot can still ask for help.
QUESTION: "Line 3 and line 4 both lean. Why is line 4 better?" In line 3 the push is not limited. When chance makes the door a little heavier, the robot follows and falls. In line 4 the push stays below 90% of the limit at every moment.
In line 4 the door still opens, because its closer needs 90 N and the limit is 100 N. With a closer of 100 N the robot would stand still again.
PUSH: the largest push of each try, average of 10 tries: 99, 75, 109, 102 N.
10 OF 10 IS NO GUARANTEE (95% interval 69 to 100%). A real robot also needs an answer for a slippery floor and for a door that suddenly comes free.`,
  );
  D.table(
    s,
    [
      ['Closer with 90 N', 'Result of 10 tries', 'Push (average)'],
      ['**Door first**, upright', '[[a|10 fell over after 0.7 s]]', '99 N'],
      ['**Balance first**, upright', '10 stay upright in front of a closed door', '75 N'],
      ['**Door first**, body leans by 15 cm', '9 went through, [[a|1 fell over]]', '109 N'],
      ['**Balance first**, body leans by 15 cm', '[[k|10 went through]]', '102 N'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.9, 5.23, 2.0], fs: 19, rowH: [0.55, 0.78, 0.78, 0.78, 0.78], align: ['left', 'left', 'center'] },
  );
  key(s, '“Balance first” alone keeps the robot upright, but the door stays shut. Together with leaning it worked in all tries: the body moves the limit, and the hand respects it.', 5.35, 1.1);

  s = D.slide(
    'Title only',
    'One round of the calculation, with numbers',
    null,
    `WORKED EXAMPLE (4 min)
Two unknowns: the push F and the lean s. The computer looks for the pair with the smallest price:
price = ((F − wanted push) / 100 N)² + 0.01 × (s / 15 cm)².
The first part punishes a push that is too small for the door. The second part is a small price for leaning, so that the robot does not lean without need.
Limits: F ≤ 0.9 × limit for tipping, and the limit grows with the lean. 0 ≤ s ≤ 15 cm.
60 N: below 75 N, no lean needed.
100 N: it leans by 13.0 cm and gets 96.5 N. Why not 100 N? The body cannot lean far enough: at 15 cm the limit is 99.8 N. The last 3 N would cost more lean than they are worth at this price.
120 N: everything is used. The robot knows now that 20 N are missing.
Calculated in B4_numbers.py, block qp. The same with matrices: B4.G5.`,
  );
  D.txt(s, ['The computer chooses two numbers: **push** and **lean**. The push must stay below 90% of the tipping limit. Leaning raises this limit, but it has a small price.'], { x: 0.6, y: 1.25, w: 12.13, h: 0.85, fontSize: 18 });
  D.table(
    s,
    [
      ['The door needs', 'The computer chooses', 'In words'],
      ['60 N', 'Push 60 N, lean 0 cm', 'Easy. It stays upright'],
      ['100 N', 'Push 96.5 N, lean 13 cm', 'It leans, and almost reaches 100 N'],
      ['120 N', 'Push 99.8 N, lean 15 cm', 'All limits are reached. **20 N are missing**'],
    ],
    { x: 0.6, y: 2.3, w: 12.13, colW: [2.5, 4.2, 5.43], fs: 19, rowH: [0.55, 0.75, 0.75, 0.75] },
  );
  key(s, 'The last line is useful too: this door is too heavy for this robot. The robot should say so, instead of pushing on.', 5.35, 1.0);
  D.deeper(s, 'B4.G5', 'The same with matrices');

  s = D.slide(
    'Title only',
    'This happens hundreds of times per second',
    null,
    `HOW FAST (2 min)
The numbers come from the humanoid Atlas of the MIT team (Kuindersma and others, 2016): about 0.2 ms to solve the problem, about 1 ms together with setting it up, and a controller that ran at about 800 rounds per second.
A humanoid with 29 motors has 59 unknowns in this calculation: 35 accelerations and 24 contact forces (two feet with 4 corners each, 3 numbers per corner).
Why so often? Between two rounds the robot moves without a new decision. At 800 per second this is 1.25 ms.
The calculation is a "quadratic program" (QP): a sum of squares gets as small as possible, and the limits are straight lines.`,
  );
  const lp = [
    ['Measure', 'Angles, tilt, forces at the feet and the hand', X.S],
    ['Set up', 'Which limits and wishes hold at this moment?', X.T],
    ['Solve', 'Find the best push and motion inside the limits', X.T],
    ['Act', 'Send one number to every motor', X.A],
  ];
  lp.forEach((r, i) => {
    const x = 0.6 + i * 3.08;
    H.box(s, r[0], null, x, 1.45, 2.88, 0.7, r[2], { fs: 19 });
    D.card(s, x, 2.25, 2.88, 1.35);
    D.txt(s, r[1], { x: x + 0.2, y: 2.25, w: 2.5, h: 1.35, fontSize: 17, valign: 'middle' });
  });
  H.big(s, 0.6, 3.95, 3.91, '59', 'unknown numbers for a humanoid with 29 motors and two feet', X.T, 1.45);
  H.big(s, 4.71, 3.95, 3.91, '0.2 ms', 'to solve the calculation, humanoid Atlas of a university team, 2016', X.S, 1.45);
  H.big(s, 8.82, 3.95, 3.91, '800 per second', 'rounds of measure, solve and act on this robot', X.A, 1.45);
  D.txt(s, 'A calculation of this kind is called a **quadratic program**: squares of errors become as small as possible, inside limits.', { x: 0.6, y: 5.65, w: 12.13, h: 0.6, fontSize: 18, valign: 'middle' });
  src(s, H.cites('kuindersma2016') + '. 59 = 35 accelerations + 24 contact forces, own count.');

  s = D.slide(
    'Text left',
    'A limit with the wrong number',
    [
      'In the exercise the robot leans by 15 cm and puts balance first. It should open the 90 N door. But it stops at **71 N**.',
      'This function calculates the largest allowed push. It gets the right distance, **0.28 m**.',
      'Calculate on paper: which push should be allowed?',
      'Then find the line that spoils it.',
    ],
    `FIND THE MISTAKE (4 min)
Give the class two minutes with pencil and paper. It is the function of experiment 7. The answer is also in the README of the exercise.
ANSWER: the line "centre = 0.20". The function receives the right distance and then replaces it by 20 cm, as if the centre of mass were always exactly in the middle of the robot. So the limit does not grow when the robot leans.
0.9 × 392 N × 0.20 m / 1.0 m = 71 N. With 0.283 m: 100 N. Without this line the leaning robot went through in 10 of 10 tries.
THE UPRIGHT ROBOT gets a better number too: its arm is in front, so its distance is 21.3 cm, and 75 N are allowed. This door needs more, so it still stays shut (10 of 10). Do both runs after the repair.
The program does not crash and gives no message. The robot stays upright, it only does not do its job. Such mistakes are found when somebody compares the result with a calculation on paper.
The other direction is worse: a limit that is too large. If the robot carries a box at its front and the program does not know it, the true limit for pulling is smaller than the calculated one, and the robot falls.
In B2.5 the arm sank because its program did not know the weight of a new gripper. Here a limit has the wrong centre of mass. It is the same kind of mistake.`,
  );
  D.code(
    s,
    `WEIGHT = 40 * 9.81   # N
HEIGHT = 1.0         # m

def allowed_push(centre):
    # centre: from the centre of mass
    # to the wheels where it tips, in m
    centre = 0.20
    return WEIGHT * centre / HEIGHT

most = 0.9 * allowed_push(robot.centre)`,
    5.7,
    1.35,
    7.03,
    3.6,
    16,
  );
  D.card(s, 5.7, 5.15, 7.03, 1.4);
  D.txt(s, 'A limit is only as good as its numbers. Calculate it for the body **as it stands now**, with everything that it carries.', { x: 5.95, y: 5.15, w: 6.55, h: 1.4, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Title only',
    'When a limit is reached, the robot has to say so',
    null,
    `SAY IT (3 min)
A robot that silently does less than it was asked to do is hard to work with. People think that it is broken, and they come close to look.
QUESTION: "What should a robot in a hospital do in front of a door that is too heavy?" Usually: stop, open the hand slowly, go back, tell a person, choose another way.
"Slowly" matters: the closer of a half open door hits whoever stands behind it, and a person may already be coming through (B4.4: the door comes free).
E2 is about how robots talk to people, E4.6 about writing down such cases.`,
  );
  H.rows(
    s,
    [
      ['Lean, step, slow down', 'Move the limit first. In our exercise the door opens then.', X.S],
      ['Try another way', 'Use the second hand, hold the bar lower, or push with the body.', X.T],
      ['Stop safely', 'Let the door close slowly. Do not jump back from it.', X.A],
      ['Tell somebody', '“This door needs more than 100 N. I cannot open it.” A number helps the person who repairs it.', X.INK],
      ['Remember it', 'Mark the door on the map and choose another route next time.', X.G],
    ],
    0.6,
    1.35,
    12.13,
    0.82,
    0.12,
    3.4,
    { f2: 18 },
  );
  key(s, 'Reaching a limit is normal. Hiding it is dangerous.', 6.05, 0.58);

  s = D.slide(
    'Title only',
    'Your turn: put the wishes in order',
    null,
    `CLASS EXERCISE (6 min)
Groups of three. Each group takes two situations and writes: which limits hold, which wish comes first, which second? Two minutes per situation, then compare. The next slide has one possible answer.
Remind them: a limit is something that must never be broken. If everything is a limit, the robot stands still.`,
  );
  H.rows(
    s,
    [
      ['A  Full cup', 'The robot carries a full cup of tea through a door with a closer.', X.S],
      ['B  A child', 'A child runs towards the door from the other side while the robot opens it.', X.A],
      ['C  Low battery', 'The battery is almost empty. The charging station is behind the door.', AMB],
      ['D  Fire alarm', 'The robot stands in the doorway. People want to leave the building.', X.T],
    ],
    0.6,
    1.35,
    12.13,
    0.92,
    0.13,
    2.8,
    { f1: 19, f2: 19 },
  );
  D.txt(s, ['For each situation: What are the **limits**? Which wish comes **first**, which one **second**? What does the robot do if it cannot fulfil them all?'], { x: 0.6, y: 5.65, w: 12.13, h: 0.85, fontSize: 19 });

  s = D.slide(
    'Title only',
    'One possible answer',
    null,
    `DISCUSSION (4 min)
There is no single right answer for the wishes. But "do not fall" and "do not hit a person" belong to the limits in every group. If a group has them among the wishes, ask: "How much of the child may the robot hit?"
A: "cup level" may also be a limit, if the tea is hot. B: the robot cannot let go of the door suddenly, because the closer would push it against the child. C: people often put "save energy" first here. But without opening the door the robot never reaches the station. D: safety rules of the building decide, not the robot. The way out must stay free.
E3 treats safety with standards.`,
  );
  D.table(
    s,
    [
      ['', 'Limits', 'First wish', 'Second wish'],
      ['**A**  Full cup', 'Not falling', 'Cup level', 'Open the door, slowly'],
      ['**B**  A child', 'Not hitting the child, not falling', 'Hold the door still', 'Speak, then wait'],
      ['**C**  Low battery', 'Not falling, motor limits', 'Open the door', 'Little energy'],
      ['**D**  Fire alarm', 'Not touching people, not falling', 'Free the doorway', 'Keep the door open, if it is not a fire door'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.3, 3.6, 2.73, 3.5], fs: 18, rowH: [0.55, 0.78, 0.78, 0.78, 0.85] },
  );
  key(s, 'The order of the wishes is written by people. It should be discussed before the robot drives, and written down.', 5.4, 0.95);

  s = D.slide('Title only', 'What to remember from B4.5', null, `TAKEAWAY (1 min)
QUESTION: "Is 'be quick' a limit or a wish for an ambulance robot?" Still a wish. A robot that falls arrives later.`);
  H.takeaway(
    s,
    [
      ['Limit', 'Tipping, sliding and motor strength are **limits**. They are never averaged with wishes.', X.A],
      ['Order', 'Then come the wishes, **one after the other**. A later one uses only what is left.', X.T],
      ['Now', 'Calculate the limits with the body **as it stands now**.', X.S],
      ['Say it', 'At a limit the robot changes its body, tries another way, or **tells somebody**.', X.INK],
    ],
    1.05,
    1.2,
  );

  // ═════════════════════════════ B4.6
  D.section('B4.6 A human shape?', 'B4.6');
  s = opener('B4.6', 'Does it need a human shape?', ['Doors were made for people. Does this mean that a robot for doors must look like a person?'], 'About 34 minutes', `TRANSITION (1 min)
Vote by hand before you begin: who says yes? Vote again at the end of the topic.
All facts about products in this topic are from December 2026 or earlier. They get old quickly. The date stands on each slide.`);
  await D.fit(s, A + 'B4_topic6_opener.png', 7.2, 0.5, 6.0, 6.3, 'The humanoid G1 holds the bar of a door, calculated picture');

  s = D.slide(
    'Text left',
    'What is inside a humanoid',
    [
      'A **humanoid** robot has a body like a person: two legs, two arms and an upper body.',
      'This model of the G1 has **29 motors**: 12 in the legs, 14 in the arms and 3 in the waist.',
      'For the basic version the maker states 1.32 m, about 35 kg, about 2 kg per arm and about 2 hours with one battery.',
      'Its feet are small and its hands are high. So it reaches the balance limit of B4.3 early.',
    ],
    `A HUMANOID (3 min)
G1 is only an example, because its model is public and drawn here. It is not a recommendation.
Statements of the maker Unitree, page of the G1, read in December 2026: 1320 mm, about 35 kg, 23 joints (EDU version 23 to 43), load of an arm about 2 kg (EDU about 3 kg; it "varies greatly" with the posture), battery about 2 h. So the drawn model with 29 motors is not the basic version.
The model in MuJoCo Menagerie weighs 33.3 kg and has 29 motors.
B1.3 used the same robot for walking.`,
  );
  D.img(s, A + 'B4_topic6_g1.jpg', 5.95, 1.35, 3.2, 5.257, 'The humanoid G1 of Unitree, drawn from its published model');
  H.rows(
    s,
    [
      ['14', 'motors in the two arms', X.A],
      ['3', 'motors in the waist', X.T],
      ['12', 'motors in the two legs', X.S],
      ['6', 'numbers **without** a motor: next slide', X.INK],
    ],
    9.4,
    1.35,
    3.33,
    1.2,
    0.15,
    0.95,
    { f1: 28, f2: 16 },
  );
  src(s, 'Data: ' + H.cites('g1_page') + ', statements of the maker, December 2026. Model: ' + H.cites('menagerie') + '.', 0.6, 6.78, 12.1);

  s = D.slide(
    'Text left',
    'Six numbers have no motor',
    [
      'Where is the robot in the room? Three numbers. How is it turned? Three more.',
      'No motor sits on these six numbers. An industrial arm is bolted to the floor; a humanoid is not bolted to anything.',
      'If it jumps, all 29 motors together cannot change the way of its centre of mass. Only the next touch with the floor can.',
      'So every push of the hand has to go **through the feet**.',
    ],
    `NOTHING HOLDS IT (4 min)
This is the deep reason why legs are harder than arms. Engineers call it the floating base.
TRY IT: sit on a chair with wheels, feet in the air. Can you move yourself forwards without touching anything? You can turn a little by swinging your arms, but you cannot travel.
For the model of the G1 we calculated it: if both arms made one full circle in the air, the body would turn by 24 degrees in the other direction, and the centre of mass would stay where it is (B4.G3).
Our robot on wheels has the same six numbers. As long as all wheels stand on the floor, we may forget them. When it tips, they come back.`,
  );
  await D.fit(s, A + 'B4_topic6_air.jpg', 6.4, 1.3, 5.3, 4.5, 'The humanoid G1 in the air above its shadow, without any contact');
  D.card(s, 5.7, 5.85, 7.03, 0.75);
  D.txt(s, 'In the air there is nothing to push against.', { x: 5.95, y: 5.85, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'B4.G1', 'The floating base');

  s = D.slide(
    'Title only',
    'Three layers think about one door',
    null,
    `THREE LAYERS (3 min)
A1.G3 and C6.1 show robot programs in layers. Here the layers share the time: the slow one looks far ahead, the fast one reacts.
The times are typical sizes, not values of one product.
The middle layer is the calculation of B4.5.
In some new robots one learned program replaces the two upper layers, or all three. Figure reports three neural networks that work at different speeds: a slow one for understanding the scene, one at 200 rounds per second for the body, and one at 1,000 per second for balance and contact (statement of the company, January 2026). The layers have not disappeared, they are learned.
D2 and D3 show how such programs learn.`,
  );
  const L3 = [
    ['Plan', 'Which foot goes where? When does the hand let go?', 'the next seconds', 'about 1 to 50 times per second', X.T],
    ['Whole body', 'Which forces and motions now, inside all limits?', 'this moment', 'about 200 to 1,000 times per second', X.S],
    ['Joint', 'Give exactly this turning force', 'one motor', 'more than 1,000 times per second', X.A],
  ];
  L3.forEach((r, i) => {
    const y = 1.35 + i * 1.42;
    H.box(s, r[0], null, 0.6, y, 2.5, 1.25, r[4], { fs: 21 });
    D.card(s, 3.25, y, 9.48, 1.25);
    D.txt(s, r[1], { x: 3.5, y: y + 0.12, w: 9.0, h: 0.5, fontSize: 20, bold: true, valign: 'middle' });
    D.txt(s, `Looks at ${r[2]}, ${r[3]}`, { x: 3.5, y: y + 0.65, w: 9.0, h: 0.45, fontSize: 17, color: X.G, valign: 'middle' });
  });
  key(s, 'Some new robots **learn** these layers from examples and simulation. The questions of the three layers stay the same.', 5.75, 0.85);
  D.deeper(s, 'B4.G8', 'Whole bodies that learned');

  s = D.slide(
    'Title only',
    'What was measured at real doors',
    null,
    `STUDIES (4 min)
All three are real robots at real doors, published by the people who built the system. We opened the papers in December 2026.
2025 (shown at a conference in November 2024), Zhang and others (ETH Zurich): the robot ANYmal with four legs and an arm. In these 40 tries at one door with a spring the robot opened the door every time and went through 38 times. Both failures: stuck in the doorway after opening. The place of handle and doorway came from a motion capture system (in other tests from a printed tag and a camera outside the robot).
2025, Xue and others: humanoid G1, trained in simulation. It uses the pictures of its own colour camera and the sensors of its joints and body, no measured place of the door from outside. Success means: 1 m behind the door frame. 83%, a person with remote control 80% (expert) and 60% (beginner). The preprint does not say how many real tries stand behind the percentages. A computer outside the robot did the work.
2026, Calvert (IHMC, dissertation): humanoid Alex. 11 and 12 openings are few. The same thesis shows the humanoid Nadia that goes through a push door with a spring in 14 s without stopping (2024).
"Opened" and "went through" are not the same task. Compare only what was measured in the same way.`,
  );
  D.table(
    s,
    [
      ['Study', 'Robot', 'Successful tries', 'What counted, and what to ask'],
      ['Zhang and others, 2025', 'Four legs and an arm', 'Pull 20 of 20, push 18 of 20', 'Opened and passed. Place of the handle given from outside'],
      ['Xue and others, 2025', 'Humanoid G1, own camera', '83%', 'Opened and passed. Number of tries not stated'],
      ['Calvert, 2026', 'Humanoid Alex', 'Pull 12 of 12, push 11 of 11', 'Opened only. Few tries'],
      ['Our exercise', 'Wheels and arm, simulated', 'Push 10 of 10, pull 10 of 10', 'Push: passed. Pull: opened. Closer 30 N, handle known'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 3.0, 3.1, 3.28], fs: 17, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  key(s, 'Robots can open doors today. No study here shows a robot that manages every door it meets.', 5.6, 0.85);
  src(s, H.cites('zhang2024doors', 'xue2025', 'calvert2026') + '. Read in December 2026.');

  s = D.slide(
    'Text left',
    'What so few tries prove',
    [
      '20 of 20 sounds perfect. But 20 tries cannot tell apart a robot that always works and one that works in 9 of 10 cases.',
      'The bars show the range that fits each result. It is a **95% interval**.',
      '12 of 12 fits every true rate from 74% to 100%.',
      'Five doors in a row, 95% each: 0.95 × 0.95 × 0.95 × 0.95 × 0.95 = **77%**.',
    ],
    `HOW MUCH DO TRIES PROVE? (3 min)
Exact two-sided 95% intervals (Clopper and Pearson), B2.G25 explains such intervals. It uses the formula of Wilson, so its numbers differ a little.
20/20: 83 to 100%. 18/20: 68 to 99%. 12/12: 74 to 100%. 11/11: 72 to 100%. Our own tries, 10/10: 69 to 100%, 9/10: 55 to 100%.
The bars of all robots overlap. So this picture gives no ranking of the robots. The tasks were different as well.
QUESTION: "How many tries without a failure do you need to say 'at least 99%'?" About 300 (rule of three, A1.G9; this is the one-sided 95% limit, the two-sided interval of the picture needs 368).
Five doors with 83% each: 39%. The multiplication is right only if the doors do not depend on each other. A nearly empty battery or a wet wheel can spoil all five.`,
  );
  await H.fig(s, A + 'B4_topic6_studies.png', '95 percent intervals for six results: 10 of 10 from 69 to 100 percent, 9 of 10 from 55 percent, 20 of 20 from 83 percent, 18 of 20 from 68 to 99 percent, 12 of 12 from 74 percent, 11 of 11 from 72 percent', { key: 'Few tries and different tasks: this picture gives no ranking.', src: H.cites('zhang2024doors', 'calvert2026') + '; own runs' });

  s = D.slide(
    'Title only',
    'Five questions to a film of a robot',
    null,
    `FILMS (3 min)
A film shows that something worked at least once. It does not say how often it was tried before.
Do this exercise with a film that the class chooses. Often the answers are not given. Then write "unknown", and do not guess.
Question 2: "remote control" is not cheating. Much work of robots is done this way, and people learn from it. But it has to be said.
Question 5: a study with numbers is worth more than ten films.`,
  );
  H.rows(
    s,
    [
      ['1  How often?', 'Is it one good take, or 20 tries in a row with a count of the failures?', X.S],
      ['2  Who decides?', 'The robot alone, or a person with a remote control?', X.T],
      ['3  Which door?', 'Push or pull, with a closer, with a handle that must be turned?', X.A],
      ['4  What was prepared?', 'Tags at the handle, cameras in the room, a map, a marked floor?', AMB],
      ['5  Who says it?', 'The maker, a university, or somebody who tested it independently?', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    0.82,
    0.12,
    3.0,
    { f2: 18.5 },
  );
  key(s, 'If a film does not answer a question, the right word is **unknown**.', 6.05, 0.58);

  s = D.slide(
    'Title only',
    'What the makers say, December 2026',
    null,
    `STATEMENTS OF COMPANIES (3 min)
Everything in this table is a statement of the company about its own product. We have not tested anything. The order is alphabetical and means no ranking.
Agility Robotics, 20 November 2025: more than 100,000 totes moved by Digit at one site.
Boston Dynamics, data sheet of Atlas, 2026: 1.9 m, 90 kg, 56 degrees of freedom, 30 kg sustained and 50 kg for a moment, battery 4 h, with heavy lifting 2 h.
Figure, 27 January 2026: a four-minute task at a dishwasher with walking in between. "One learned program for the whole body" is our short form.
Unitree, page of the G1: see the slide "What is inside a humanoid".
QUESTION: "Which of these lines would you like to see tested, and how?" For example: 30 kg, at which distance from the body (B4.3)?`,
  );
  D.table(
    s,
    [
      ['Company and robot', 'The company says', 'What we would still ask'],
      ['Agility Robotics, **Digit**', 'More than 100,000 boxes moved at one warehouse (November 2025)', 'How often did a person help?'],
      ['Boston Dynamics, **Atlas**', '1.9 m, 90 kg, 30 kg “sustained”, 4 hours, 2 with heavy lifting', 'How far from the body?'],
      ['Figure, program **Helix 02**', 'Four minutes of work at a dishwasher, all learned (January 2026)', 'How many tries, how many failures?'],
      ['Unitree, **G1**, basic version', '1.32 m, 35 kg, 2 kg per arm, 2 hours (“about”)', 'With which motion?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 5.4, 3.63], fs: 17, rowH: [0.55, 0.85, 0.85, 0.85, 0.85] },
  );
  key(s, 'Statements of the companies, in alphabetical order. A statement starts the questions, and a test answers them.', 5.6, 0.85, 17.5);
  src(s, H.cites('agility2025', 'atlas_spec', 'figure2026', 'g1_page') + '. Read in December 2026.');

  s = D.slide(
    'Title only',
    'Wheels, legs, or both?',
    null,
    `WHICH BASE? (3 min)
The first line comes from B4.3 and B4.4. The energy numbers are at the start of B1, part 2 (cost of transport).
Wheels with legs exist too: legs that end in wheels. They roll on flat floors and step over a sill.
QUESTION: "Which column would you take for a hospital with lifts?" Usually wheels: all floors are flat, and a wide base stands without any calculation.
QUESTION: "And for an old house with stairs?" Legs, or a robot on each floor.`,
  );
  D.table(
    s,
    [
      ['', 'Wheels', 'Legs'],
      ['**Standing still**', 'Usually stable without a motor', 'Two legs usually have to balance all the time'],
      ['**Pushing a heavy door**', 'Limited by the width of the base', 'Can put one foot further back'],
      ['**Stairs and sills**', 'A sill of a few centimetres can stop it', 'Can step over them'],
      ['**Narrow places**', 'A wide base is in the way', 'Can turn on the spot and go sideways'],
      ['**When something fails**', 'It usually stops', 'It may fall'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 4.4, 4.53], fs: 18.5, rowH: [0.55, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  key(s, 'Four legs stand between the two: more ground than two legs, and they can still step.', 5.55, 0.8);

  s = D.slide(
    'Text left',
    'A robot that can fall needs special rules',
    [
      'Switched off, many machines stop. A robot that walks on two legs usually **falls**.',
      '90 kg can hurt somebody. So distance and a controlled fall belong to safety.',
      'Do not count legs. Ask: does it stand **in this posture, with this load**, without power?',
      'A standard, **ISO 25785-1**, is still a draft (December 2026).',
    ],
    `FALLING (3 min)
Switching off is never safe by itself. Ask three questions for every machine: what still moves, what can fall, what stays dangerous when the power is gone? An arm without brakes sinks, a gripper may open, a robot on a ramp rolls. This is a part of the risk assessment (E3).
THE NUMBER OF LEGS DOES NOT DECIDE. A robot on three wheels tips over if its centre of mass is outside the triangle of the wheels. A robot on two legs can stand without power if its joints are locked and its weight is above its feet. What counts: posture, load, slope, brakes, and what the joints do without power.
ISO 25785-1: its title speaks of "dynamically stable industrial mobile robots (legged, wheeled, or other forms of locomotion)", so it does not count legs either. State in December 2026: committee draft (lecture E3 has the details and the link). A draft can still change.
90 kg is the weight that Boston Dynamics states for Atlas.
QUESTION: "What should a humanoid do when its battery is empty?" Sit or kneel down before that. Also after an emergency stop it needs energy for a safe posture.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.45);
  D.txt(s, 'Stable without power', { x: 5.95, y: 1.45, w: 6.5, h: 0.45, fontSize: 20, bold: true, color: X.S });
  D.txt(s, ['Examples: a low robot on four wheels, a humanoid that sits.', '**It stays upright without power.** But can the arm sink, a load fall, the robot roll away?'], { x: 5.95, y: 1.95, w: 6.5, h: 1.75, fontSize: 18, paraSpaceAfter: 6 });
  D.card(s, 5.7, 3.95, 7.03, 2.45);
  D.txt(s, 'Stable only while it calculates', { x: 5.95, y: 4.05, w: 6.5, h: 0.45, fontSize: 20, bold: true, color: X.A });
  D.txt(s, ['Examples: a walking humanoid, a robot on two wheels, a drone.', '**Without power it usually falls.** It needs energy until it sits, lies or has landed.'], { x: 5.95, y: 4.55, w: 6.5, h: 1.75, fontSize: 18, paraSpaceAfter: 6 });
  src(s, H.cites('isocd25785-1') + '. State of December 2026, see lecture E3.', 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'Which body for which door?',
    null,
    `CHOOSE THE BODY (3 min)
Vote again: does a robot for doors need a human shape? Most groups now say "it depends on the building".
The first line is the solution that engineers forget: change the door, not the robot. An automatic door also helps people with a wheelchair, a bed or a full tray.
A human shape is a good reason when one robot has to use many things that were made for people, in places that cannot be changed.
QUESTION: "Which doors are on the way from this room to the exit? Which body could pass them all?" Let the students count.`,
  );
  H.rows(
    s,
    [
      ['Change the door', 'An automatic door that opens by radio. Think of it first: it also helps people.', X.S],
      ['Wheels, no arm', 'Only automatic doors and lifts on flat floors.', X.S],
      ['Wheels and an arm', 'Light doors and lever handles. Wide or heavy enough for the closer.', X.T],
      ['Four legs and an arm', 'Stairs, sills and rough ground, and sometimes a door.', X.A],
      ['Two legs, two arms', 'Many tools, stairs and narrow places made for people, and nothing can be changed.', X.INK],
    ],
    0.6,
    1.35,
    12.13,
    0.82,
    0.12,
    3.4,
    { f2: 17.5 },
  );
  key(s, 'Start with the building and the job. The shape of the robot comes last.', 6.05, 0.58);

  s = D.slide('Title only', 'What to remember from B4.6', null, `TAKEAWAY (1 min)
Come back to the question of the beginning: "Why is it so hard for a robot, when a child can do it?" Let the class answer with the words of today: circle, both together, balance, prepare, order.`);
  H.takeaway(
    s,
    [
      ['Six', 'Six numbers of a free body have **no motor**. Every push goes through the feet.', X.T],
      ['Proof', 'Robots open doors in studies. **Few tries** leave a wide range for the true rate.', X.S],
      ['Ask', 'How often, who decides, which door, what was prepared, **who says it**?', X.A],
      ['Body', 'Start with the **building and the job**. A human shape is one answer among several.', X.INK],
    ],
    1.05,
    1.2,
  );

  // ═════════════════════════════ EXERCISE
  D.section('Exercise', 'Exercise');
  s = D.slide(
    'Text left',
    'Exercise: Through the door',
    [
      '**Guess first,** because the first run starts by itself. Wheels and arm open the door together, and the hand goes round with the handle. What do the wheels do?',
      'Then open **through_the_door.wbt** in Webots. In the control panel choose the next experiment, write what you expect, press **Run**.',
      'The green ruler on the floor shows the distance between the wheels. The orange disc is the calculated centre of pressure.',
      'The last experiment has a mistake in the program. Find it and repair it.',
    ],
    `EXERCISE (5 min to explain, about 60 to 90 min to do)
Folder: source/webots_exercises/B4_through_the_door. Start: README.md. You need Webots and Python, as before.
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 2 (closer 30 N). So collect the guesses first: do the wheels follow the circle, drive straight ahead, or drive to and fro? And does the robot get through? Do not tell the result.
The control panel works as in the other exercises: predict, run, compare. The values can also be changed at the top of door.py.
Nothing is collected and nothing is graded.
Every value of the panel is explained there. TRY = 0 has no chance, TRY = 1, 2, 3 ... change start, door and floor a little.`,
  );
  await H.fig(s, A + 'B4_exercise.jpg', 'The world of the exercise: the robot opens the door, on the floor the green ruler with the two discs', { key: 'Predict first, then run. A wrong guess shows you what is new for you.' });

  s = D.slide(
    'Title only',
    'Seven experiments: predict first',
    null,
    `PREDICT (3 min)
Students write their guess for every line before they start. The results are on the next slide, so stop here in class.
Experiments 1 to 3 belong to B4.1 and B4.2, 4 to 6 to B4.3, 7 to B4.5.`,
  );
  D.table(
    s,
    [
      ['', 'What changes', 'What do you expect?'],
      ['1', 'Only the arm moves, then only the wheels', 'How far does the door open?'],
      ['2', 'Both move', 'What do the wheels do?'],
      ['3', 'A pull door, the same program', 'Will it drive backwards?'],
      ['4', 'Closer 60 N, then 90 N', 'Is the robot heavy enough?'],
      ['5', '90 N, the body leans by 15 cm', 'Is this enough?'],
      ['6', '60 N on a wet floor', 'What happens first?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.7, 6.2, 5.23], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, '**7**  90 N, and the balance comes first: once upright, once leaning. Does the door open?', 5.75, 0.85);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
10 tries for each line, TRY = 1 to 10.
* For each try the largest push and the smallest reserve were noted. The table shows the averages of these 10 values, the brackets here in the notes the smallest and the largest one. "Push" is the force that the program commands. The reserve is an estimate from this push, without acceleration (B4.G10). Below zero for a short moment does not always mean falling.
1: 16° (15 to 20) and 15° (14 to 17). 2: 39 N (35 to 42). 3: 40 N (37 to 43). 4: 76 N (66 to 81) and 99 N (94 to 102). 5: 109 N (100 to 113); TRY = 9 falls. 6: 73 N (63 to 77); with a closer of 30 N the same wet floor is no problem, 10 of 10. 7: 71 N, 71 N, after the repair 75 N upright and 102 N (100 to 104) leaning.
All runs of 7 that get stuck stop at a door angle of 1 degree.
If your results differ much, check the version of Webots (R2027a) and the time step of the world (4 ms).`,
  );
  D.table(
    s,
    [
      ['', 'Result of 10 tries', 'Largest push*', 'Smallest reserve*'],
      ['1  Arm alone, wheels alone', '10 stuck at 16°; 10 lost the bar at 15°', '80 N; 103 N', '11.4 cm; 8.8 cm'],
      ['2  Both', '10 through, 8.5 s', '39 N', '11.6 cm'],
      ['3  Pull', '10 open, 4.1 s', '40 N', '8.5 cm'],
      ['4  60 N; 90 N', '10 through; 10 fell over', '76 N; 99 N', '2.1 cm; none'],
      ['5  90 N, leans', '9 through, 1 fell over', '109 N', '1.1 cm'],
      ['6  60 N, wet floor', '10 turned away, the wheels slid 32 cm', '73 N', '3.2 cm'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 4.63, 1.9, 2.1], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, '**7**  Balance first: 10 stuck, upright and leaning (71 N). After the repair: upright still 10 stuck (75 N), leaning **10 through** (102 N).', 5.85, 0.75);

  s = D.slide(
    'Title only',
    'What the simulator leaves out',
    null,
    `LIMITS OF THE SIMULATION (3 min)
Say this openly. It is a part of the result.
Base, wheels, door and wall can touch each other. The upper body and the arm have no collision shape: they touch nothing.
The wall at the side of the handle is drawn only 30 cm high, because we want to see the robot. The elbow swings through the place of the real wall. At a real frame this arm would hit, and the robot would need another motion, for example the elbow on the other side or a turned base.
The two mistakes of our first versions are in B4.G10: a robot that could not fall, and one that fell in slow motion.
What we may take from the exercise: the order of the effects, the two limits and their formulas. What we may not take: "a real robot needs 8.5 s", or "10 of 10, so it is safe". A real door needs its own risk assessment first (E3): people, fingers, trapping, and a door that suddenly comes free.`,
  );
  D.card(s, 0.6, 1.35, 5.95, 4.35);
  D.txt(s, 'Tested against pencil and paper', { x: 0.85, y: 1.45, w: 5.5, h: 0.45, fontSize: 19, bold: true, color: X.S });
  D.txt(s, ['- The push that tips the robot: within 2%', '- The push that makes it slide', '- The time of the closer: 5.1 s from 90° to 12°', '- Time steps of 2, 4 and 8 ms: same ends'], { x: 0.85, y: 2.05, w: 5.45, h: 3.6, fontSize: 19, paraSpaceAfter: 12 });
  D.card(s, 6.78, 1.35, 5.95, 4.35);
  D.txt(s, 'Not in the simulation', { x: 7.03, y: 1.45, w: 5.5, h: 0.45, fontSize: 19, bold: true, color: X.A });
  D.txt(s, ['- Fingers, a latch, a handle that must be turned', '- Errors and delay: the robot knows where the bar is', '- Hot motors, soft tyres, a sill', '- Touches of the arm: a real wall would stop it', '- People'], { x: 7.03, y: 2.05, w: 5.45, h: 3.6, fontSize: 19, paraSpaceAfter: 12 });
  key(s, 'The numbers belong to this robot and this door. The two limits hold for every robot that pushes.', 5.85, 0.75);
  D.deeper(s, 'B4.G10', 'Two errors that we found');

  // ═════════════════════════════ WRAP-UP
  D.section('Wrap-up', '');
  s = D.slide('Title only', 'Sentences to take home', null, `SENTENCES (2 min)
Read them aloud, or let six students read one each.
The answer to the first question of today: a child has two arms, legs, a body that leans, and years of practice. It uses all of them together without thinking. A robot has to calculate or to learn each part, and the parts depend on each other.`);
  H.takeaway(
    s,
    [
      ['B4.1', 'The handle goes round. Arm alone and wheels alone fail, **together** they succeed.', X.INK],
      ['B4.2', 'One rule is enough for the wheels: **keep the arm comfortable**. The hand can stay while the base moves.', X.A],
      ['B4.3', 'Whoever pushes is pushed back. Compare **push × height** with **weight × distance**, and with the grip.', X.T],
      ['B4.4', 'Small feet need preparation: lean first, keep a **step** or a **hand** ready.', X.S],
      ['B4.5', '**Limits first**, then the wishes in their order. At a limit the robot has to say so.', X.T],
      ['B4.6', 'Start with the building and the job. Ask **how often** it was tried.', AMB],
    ],
    0.8,
    0.9,
  );

  const quizNotes = 'CHECK YOURSELF (for reading, or as homework)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on a slide after the questions.';
  H.quiz(
    [
      {
        name: 'moving together',
        ask: [
          'The handle is 70 cm from the hinge. How far does it travel until the door is open by 90°?',
          'The hand is 57 cm in front of the shoulder. What do the wheels do with the rule of B4.2?',
          'A robot has 4 motors, and its task has 2 numbers. What can it do that a robot with 2 motors cannot?',
          'Why does the robot drive backwards at a pull door, although no line of the program says so?',
        ],
        notes: quizNotes,
      },
      {
        name: 'balance and order',
        ask: [
          'A robot of 50 kg: centre of mass 20 cm in front of the back wheels, hand at 1.0 m. At which push does it tip? Take g = 10 m/s².',
          'The same robot on a floor with a grip of 0.1. What happens first?',
          'A robot can push harder when it leans. Which number in the formula has changed?',
          'The balance and the door want different pushes. Why is the average a bad answer?',
          'A company film shows a robot that opens a door once. What do you know, and what not?',
        ],
        notes: quizNotes,
      },
    ],
    [
      '0.70 m × 1.57 = 1.10 m',
      '4 × (0.57 − 0.60) = −0.12 m/s: slowly backwards',
      'It can move its body without moving the hand, and choose the best posture',
      'The door brings the hand closer than 60 cm. The rule then gives a negative speed',
      '500 N × 0.20 m / 1.0 m = 100 N',
      'It slides: 0.1 × 500 N = 50 N, less than 100 N',
      'b, the distance from the centre of mass to the back wheels',
      'Balance is a limit. An average may lie above it, and the door still stays shut',
      'It worked once. Unknown: how often it failed, who controlled it, what was prepared',
    ],
    `ANSWERS
1: a quarter of a circle, π/2 × 0.70 m.
2: the rule is speed = 4 × (distance − 0.60 m).
3: redundancy, B4.1. Two directions are left in which the hand does not move.
4: B4.2. The rule reacts to the distance of the hand, and the door changes this distance.
5 and 6: B4.3, the smaller limit decides. Check: b / z = 0.2, the grip is 0.1, so it slides.
7: B4.3. Mass, g and height stay the same.
8: B4.5, example with 60, 85 and 110 N.
9: B4.6, five questions to a film.`,
  );

  D.terms(
    [
      ['Whole-body motion', 'One task, and all motors help: wheels or legs, body and arms at the same time.', 'B4.1'],
      ['Door closer', 'A spring with a brake that shuts a door again. The robot pushes against it all the way.', 'B4.1'],
      ['Redundant', 'A robot that has more motors than its task needs. The rest is freedom.', 'B4.1'],
      ['Newton (N)', 'The unit of force. 10 N is about the weight of one litre of water.', 'B4.1'],
      ['Comfortable arm', 'Our name for an arm that is neither stretched nor folded, so that its hand moves well in every direction.', 'B4.2'],
      ['Price of a motor', 'A number that says how much we dislike the motion of this motor. The computer finds the cheapest mix.', 'B4.2'],
      ['Turning force, torque', 'Force times distance to the axis or edge. It turns things.', 'B4.3'],
      ['Tipping over', 'The robot turns about the edge of its wheels or feet, because push × height is larger than weight × distance.', 'B4.3'],
      ['Centre of pressure', 'The place where all forces of the floor act like one force.', 'B4.3'],
      ['Reserve', 'The way from the centre of pressure to the edge of the wheels or feet. At zero the wheels begin to lift. Our exercise estimates it for slow motion.', 'B4.3'],
      ['Grip', 'The friction coefficient: the largest sideways force divided by the weight on the floor.', 'B4.3'],
      ['Support area', 'The area between all points that touch the floor, as if a rubber band ran around them.', 'B4.4'],
      ['Capture point', 'Where a falling body should put its foot to stop the fall.', 'B4.4'],
      ['Contact', 'A place where the robot touches something and forces go through: a foot, a hand, a shoulder.', 'B4.4'],
      ['Limit and wish', 'A limit is never broken. A wish is fulfilled as well as possible.', 'B4.5'],
      ['Quadratic program (QP)', 'A calculation that makes squares of errors as small as possible inside limits.', 'B4.5'],
      ['Humanoid', 'A robot with a body like a person: two legs, two arms, an upper body.', 'B4.6'],
      ['95% interval', 'The range of true values that fits a measured result. Few tries give a wide range.', 'B4.6'],
    ],
    `WORDS OF THIS LECTURE
For reading at home. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Good places to continue', ids: [['wieber2016', 'Handbook chapter on legged robots, for engineers'], ['kuindersma2016', 'A complete humanoid in one paper'], ['jain2010pull', 'Pulling doors and drawers with a mobile robot']] },
      { head: 'Doors', ids: ['accessboard_doors', 'jain2010doors', 'chitta2010', 'banerjee2015', 'zhang2024doors', 'xue2025', 'calvert2026'] },
      { head: 'Base and arm, order of tasks', ids: ['yamamoto1994', 'yoshikawa1985', 'nakamura1987', 'siciliano1991', 'chiaverini1997', 'sentis2005', 'escande2014'] },
      { head: 'Balance, contacts, planning', ids: ['horak1986', 'stephens2007', 'orin2013', 'caron2015', 'deits2014', 'koolen2016', 'sleiman2023', 'atkeson2015', 'fu2022'] },
      { head: 'Statements of makers, and the standard', ids: ['agility2025', 'atlas_spec', 'figure2026', 'g1_page', 'isocd25785-1'] },
      {
        head: 'Robots in the pictures, and tools',
        ids: ['menagerie', 'webots_contact', 'todorov2012', 'material_icons'],
        lines: [
          'Humanoid G1: model of Unitree in MuJoCo Menagerie (BSD 3-Clause). The postures were calculated for this course.',
          'Robot with wheels, door, all other pictures, animations and calculations: made for this course, programs in the folder source/B4.',
        ],
      },
    ],
    `SOURCES
Facts about products and studies were read in December 2026. What a company says about its own robot is marked as its statement.
Details to every number: source/B4/B4_facts_and_sources.md.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['B4.G1', 'A body that is bolted to nothing', 'The floating base, and six equations without a motor'],
      ['B4.G2', 'One matrix for wheels and arm', 'Jacobian, price of a motor, motion that the hand does not feel'],
      ['B4.G3', 'The momentum of the whole body', 'Why a jump cannot be steered, and what swinging arms do'],
      ['B4.G4', 'Balance with a hand on the frame', 'Friction cones, and how far one hand carries'],
      ['B4.G5', 'The whole body as one small optimisation', 'Unknowns, limits, an example with two unknowns'],
      ['B4.G6', 'Order or weights', 'Two ways to rank tasks, and what goes wrong with each'],
      ['B4.G7', 'Planning feet and contacts', 'Who touches what, and when'],
      ['B4.G8', 'Whole bodies that learned to move', 'What three studies trained and tested'],
      ['B4.G9', 'Finding the hinge by feel', 'A circle through a few centimetres of motion'],
      ['B4.G10', 'How far to trust the simulated robot', 'Two errors that we found, and the checks'],
    ],
    `GO DEEPER
From here on the slides are for readers who want details. In class, show at most one item. B4.G5 is the best one for engineers, B4.G10 for everybody who works with simulators.`,
  );

  // ───────────── G1
  s = D.deep(
    'B4.G1',
    'Title only',
    'A legged robot has six coordinates without a motor',
    null,
    `FLOATING BASE
p and R are place and orientation of one chosen body, usually the pelvis. R is a rotation matrix (3 numbers of freedom), so the velocity vector u has 6 + n entries, but q is not a plain vector of the same length. This is why we write u and not q-dot.
Model of the G1 in MuJoCo Menagerie: n = 29, so 35 velocities.
For a robot on wheels that all touch the ground, three of the six (height, roll, pitch) are fixed by the floor, and the other three follow from the wheels (B1.G1). When the front wheels lift, pitch and height are free again, and no motor acts on them directly.
"Virtual joints": some programs describe the base by six joints without motors between the world and the pelvis. The equations are the same.`,
  );
  get(s, 'Here you see where the sentence “six numbers have no motor” stands in the equations.');
  H.formula(s, 'B4_eq_state', null, 0.6, 1.75, 12.13, 1.6, { fs: 22 });
  await three(
    s,
    [
      ['Six for the body', ['Place and orientation of the pelvis. A sensor for turning (IMU) and the legs together estimate them.'], md.MdOutlineOpenWith, X.A],
      ['One per motor', ['29 joint angles for the model of the G1. Each has its encoder and its motor.'], md.MdOutlineSettings, X.S],
      ['35 velocities', ['The state needs 6 + n velocities, and there are only n motors. Six motions have to come from somewhere else.'], md.MdOutlineCalculate, X.T],
    ],
    3.55,
    2.95,
  );

  s = D.deep(
    'B4.G1',
    'Title only',
    'The upper six rows of the equation of motion',
    null,
    `EQUATION OF MOTION
M: mass matrix, h: gravity, centrifugal and Coriolis terms, J_c: Jacobian of contact c, f_c: force of the surroundings on the robot at contact c. A flat foot can also carry torques. We describe it by the forces at its four corners, so that every f_c is a pure force and the sums on this slide are complete. Whoever uses one force per foot instead must add its torque τ_c to the last equation.
SIGN: here f_c acts ON the robot. In B2 the letter F was the force of the hand on its surroundings; F = −f.
The upper six rows say: the change of the total momentum comes only from gravity and from contacts. No torque of a motor appears. Motors act on these rows only by changing the contact forces.
The six rows can be written for the centre of mass c and the angular momentum k about it (second card). These are the Newton-Euler equations of the whole robot.
Derivation: Lagrange with the generalised velocity u, or see Wieber, Tedrake and Kuindersma (Springer Handbook of Robotics, 2016).`,
  );
  get(s, 'Motors can only use what the contacts give back.');
  H.formula(s, 'B4_eq_float', ['M: masses, h: gravity and speed terms', 'τ: motors, f: contact forces on the robot'], 0.6, 1.75, 12.13, 1.7, { fs: 22, split: 7.9, size: 16 });
  H.formula(s, 'B4_eq_six', null, 0.6, 3.6, 12.13, 1.15, { fs: 20 });
  D.txt(s, ['c: centre of mass, k: angular momentum about it, p: place of a contact. **No motor appears here.** Whoever wants to accelerate the body to the right must find a contact that pushes to the right.', 'So whole-body control starts with the question: which contact forces are possible? The motor torques follow from the lower rows.'], { x: 0.6, y: 4.95, w: 12.13, h: 1.5, fontSize: 17.5, paraSpaceAfter: 6 });
  src(s, H.cites('wieber2016'));

  s = D.deep(
    'B4.G1',
    'Title only',
    'How many contact forces are there to choose from?',
    null,
    `COUNTING
The table counts numbers. Whether a force is possible depends also on friction and on the size of the foot (B4.G4).
AIR: the centre of mass follows a parabola. The angular momentum stays constant, but the orientation can still change (B4.G3).
POINT FOOT: 3 force components, no torque. Three of the six rows can be commanded.
ONE FLAT FOOT: 6, but the torques are small, because the centre of pressure must stay inside the foot.
TWO FLAT FEET: 12 numbers for 6 equations. The six extra ones press the feet against each other without moving the body: internal forces. They matter on slippery ground.
HAND ON THE FRAME: adds 3. Our example in B4.4.
A robot is called underactuated when some accelerations cannot be commanded at this moment. A humanoid is always underactuated in the air.`,
  );
  get(s, 'The number of contacts decides how much of the body can be commanded.');
  D.table(
    s,
    [
      ['Contacts', 'Numbers in f', 'What the robot can do with its six rows'],
      ['None, in the air', '0', 'Nothing. The centre of mass flies on a parabola'],
      ['One point foot', '3', 'Push itself in three directions, but the body turns too'],
      ['One flat foot', '6', 'All six, with small torques'],
      ['Two flat feet', '12', 'All six, and six more numbers to press the feet safely on the ground'],
      ['Two feet and a hand', '15', 'The same with a much larger support'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [3.2, 2.0, 6.93], fs: 17.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'More contacts give more freedom, but each one adds conditions. A planner chooses them (B4.G7).', 5.75, 0.85, 17.5);

  // ───────────── G2
  s = D.deep(
    'B4.G2',
    'Title only',
    'Wheels and arm in one Jacobian',
    null,
    `ONE JACOBIAN
Here you get the matrix behind the three arrows of B4.2.
ℓ = 0.45 m for both links. a and c are the directions of upper arm and forearm in the room; the robot looks along x.
At the start of the exercise the hand is (0.60, −0.29) m from the shoulder, q1 = −68 degrees and q2 = 84 degrees.
First column: the wheels move the whole arm along x. If the robot could also turn (ω), a fourth column (−y, x) of the hand seen from the middle of the axle would follow.
The leaning body of our robot has the same column as the wheels: (1, 0). So the hand cannot tell them apart. The balance can: leaning moves the centre of mass over the wheels, driving does not.
The rank falls to 1 when the arm is singular AND the wheels point along the one direction that the arm can still move. With a stretched arm that points straight ahead the wheels replace the lost direction, so the rank stays 2. With a stretched arm that points sideways (along y) the arm can only move its hand along x, and the wheels do the same: rank 1.
The body slide of our robot is held fixed in this example. Otherwise it would be a fourth column, equal to the first one.`,
  );
  get(s, 'The robot has one matrix for all its motors. Each column is one of the arrows of B4.2.');
  H.formula(s, 'B4_eq_jac', null, 0.6, 1.75, 12.13, 1.55, { fs: 21 });
  H.formula(s, 'B4_eq_jacnum', ['At the start of the exercise. Columns: wheels (m/s), shoulder and elbow (rad/s).', 'Rows: hand forwards, hand to the left (m/s).'], 0.6, 3.5, 12.13, 1.2, { fs: 22, split: 5.0, size: 16 });
  D.txt(s, ['- Three columns, two rows: there is one direction in which the motors move and the hand does not.', '- The wheels help only forwards and backwards. To the side the arm is alone. So a **stretched arm that points sideways** stays a problem, however well the wheels drive.'], { x: 0.6, y: 4.9, w: 12.13, h: 1.5, fontSize: 17.5, paraSpaceAfter: 6 });

  s = D.deep(
    'B4.G2',
    'Title only',
    'With prices we decide which motor moves',
    null,
    `WEIGHTED PSEUDO-INVERSE
Minimise q̇ᵀ W q̇ with J q̇ = v. Lagrange gives the formula. W is diagonal here: one price for each motor.
W = I gives the usual pseudo-inverse. But it adds (m/s)² and (rad/s)², so the result depends on the units: with the wheels in cm/s the answer would be another one. There is no "natural" choice.
Useful choices: W = mass matrix (smallest kinetic energy), W from the largest allowed speeds (equal use of all motors), or a price that grows near a joint limit.
A slow base also gets a high price, so that the arm does the quick part.
Values from B4_numbers.py, block "three answers". The hand moves with 0.25 m/s in every line.
The formula needs positive prices and a J of full rank (2). A singular arm alone does no harm: with a stretched arm that points straight ahead, the wheels supply the lost direction, and JJᵀ = diag(1, 1.01). Only when the direction that the arm has left is also the direction of the wheels, JW⁻¹Jᵀ becomes singular. Near this posture use damping (A2.G10).`,
  );
  get(s, 'The formula for “the cheapest mix that still moves the hand correctly”.');
  H.formula(s, 'B4_eq_pinv', null, 0.6, 1.75, 12.13, 1.05, { fs: 22 });
  D.table(
    s,
    [
      ['Price W (wheels, shoulder, elbow)', 'Wheels', 'Shoulder', 'Elbow'],
      ['1, 1, 1', '0.233 m/s', '2° per s', '−3° per s'],
      ['25, 1, 1', '0.087 m/s', '20° per s', '−28° per s'],
      ['Wheels blocked', '0', '31° per s', '−43° per s'],
    ],
    { x: 0.6, y: 3.0, w: 12.13, colW: [5.2, 2.3, 2.3, 2.33], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6], align: ['left', 'center', 'center', 'center'] },
  );
  D.txt(s, ['The prices compare metres per second with radians per second. Another unit gives another answer, so W is always a choice. Good choices: the mass matrix, the largest allowed speeds, or prices that grow near a joint limit.'], { x: 0.6, y: 5.5, w: 12.13, h: 1.0, fontSize: 17.5 });

  s = D.deep(
    'B4.G2',
    'Text left',
    'Motion that the hand does not feel',
    [
      '//Moving the body without letting go.//',
      'Every motion z is first sent through a filter. The matrix I − J⁺J removes the part that would move the hand.',
      'Our robot: wheels −0.10 m/s, shoulder +12° per s, elbow −17° per s. The hand stands still.',
      'Good uses: a more comfortable arm, distance to joint limits, better balance, a free view for the camera.',
    ],
    `NULL SPACE
Nakamura and others (1987) used it for a second task. Yamamoto and Yun (1994) let the platform follow so that the arm stays in its preferred posture; this is the origin of our rule in B4.2.
OUR RULE IN THIS LANGUAGE: z = (4 (d − 0.60 m), 0, 0). The filter would give the wheels only a part of this wish. In the exercise they get all of it, and the arm supplies what the hand is missing. This is the same as a very high price for every deviation of the wheels from their wish.
LIMITS OF THE FILTER: it is correct for velocities at this moment. Over a longer time the hand drifts, so the position error of the hand must be fed back in the first term (A2.G5, inverse kinematics).
With torques instead of velocities the filter must be weighted with the mass matrix: B2.G18.
A slipping wheel is not in J. Then the hand moves although the calculation says that it stands still.`,
  );
  D.img(s, A + 'B4_G2_null.png', 5.7, 1.3, 7.03, 3.816, 'From above: the base rolls back, the elbow bends less and less, the hand stays at the bar');
  H.formula(s, 'B4_eq_null', ['v: wanted velocity of the hand', 'z: any wish for the body'], 5.7, 5.25, 7.03, 1.1, { fs: 21, split: 4.2, size: 16 });
  src(s, H.cites('nakamura1987', 'yamamoto1994'), 5.7, 6.45, 7.03);

  // ───────────── G3
  s = D.deep(
    'B4.G3',
    'Title only',
    'Six numbers that no motor changes directly',
    null,
    `CENTROIDAL MOMENTUM
h_G has six entries: the linear momentum m ċ and the angular momentum k about the centre of mass. A_G is the centroidal momentum matrix (6 × (6 + n)); Orin, Goswami and Lee (2013).
Its time derivative does not contain any joint torque. For planning this is a gift: a robot with 35 velocities is described by six equations, as long as the legs are light or their momentum is taken into account.
Three levels of models:
1. Linear inverted pendulum: k = 0, constant height (B1.G11).
2. Centroidal model: c and k, with the contact forces as inputs. Used in many planners.
3. The full model of B4.G1.
SMALL WARNING: k is not "inertia times angular velocity of the body". There is no single angular velocity of a robot whose parts move.
HIP STRATEGY (B4.4): bending quickly at the hip changes k. The floor force then no longer has to point to the centre of mass. The effect ends when the hip reaches its limit.`,
  );
  get(s, 'A robot with 35 velocities can be planned with six equations.');
  H.formula(s, 'B4_eq_mom', null, 0.6, 1.75, 12.13, 1.6, { fs: 20 });
  H.rows(
    s,
    [
      ['Pendulum', 'All mass in one point, constant height, no turning. Good for steady walking (B1.G11).', X.S],
      ['Centroidal model', 'Centre of mass and total turning, driven by contact forces. Good for planning steps and touches.', X.T],
      ['Full model', 'All 35 velocities and all limits. Used many times per second for this moment (B4.G5).', X.A],
    ],
    0.6,
    3.55,
    12.13,
    0.85,
    0.12,
    2.9,
    { f2: 17.5 },
  );
  src(s, H.cites('orin2013'));

  s = D.deep(
    'B4.G3',
    'Text left',
    'Swinging arms turn the body, even in the air',
    [
      '//A calculation with the model of the G1 in the air, without gravity, everything at rest at the start.//',
      'Total momentum stays zero all the time. Even so, the posture at the end can be different.',
      'After one **full circle** of both arms every joint is back at its start. The body has turned by **24°**.',
      'The centre of mass has not moved.',
    ],
    `TURNING WITHOUT TOUCHING
Program: B4_numbers.py, block momentum. In each of 400 small steps the velocity of the base is chosen so that all six momentum numbers are zero.
RESULTS (plus = the body turns forwards): both arms from hanging to horizontal, 90 degrees: −0.5 degrees. Full circle: +24.1 degrees. Both legs forwards by 60 degrees: +33.9 degrees. The centre of mass moved by less than 0.2 mm, which is the error of the calculation.
WHY SO LITTLE FOR 90 DEGREES? Raising the arms has two parts that nearly cancel: the arms turn, and their mass moves forwards at shoulder height and pushes the trunk back.
WHY IS IT POSSIBLE? The condition "angular momentum = 0" is on velocities and cannot be integrated to a condition on angles (nonholonomic, like the parking car in B1.G2). Cats use it to land on their feet, divers and astronauts as well.
The shoulders of the real G1 cannot make a full circle; this is only a calculation about the model.`,
  );
  D.img(s, A + 'B4_topic6_air.jpg', 5.9, 1.3, 3.5, 3.5, 'The humanoid G1 in the air above its shadow');
  D.table(
    s,
    [
      ['Motion in the air', 'Body turns by'],
      ['Both arms 90° forwards', '−0.5°'],
      ['Both arms, full circle', '+24°'],
      ['Both legs 60° forwards', '+34°'],
    ],
    { x: 9.55, y: 1.5, w: 3.2, colW: [2.0, 1.2], fs: 15, rowH: [0.6, 0.75, 0.75, 0.75], align: ['left', 'center'] },
  );
  D.card(s, 5.7, 5.0, 7.03, 1.5);
  D.txt(s, 'So arms and hips can help the balance for a moment. They cannot replace a contact: the **centre of mass** goes on along its way.', { x: 5.95, y: 5.0, w: 6.55, h: 1.5, fontSize: 18, valign: 'middle' });

  // ───────────── G4
  s = D.deep(
    'B4.G4',
    'Text left',
    'Every contact has a cone',
    [
      '//When is a posture with several contacts possible?//',
      'Each contact force must lie in its **friction cone**: the sideways part is at most grip times the pressing part.',
      'All forces together must hold the weight and may not turn the body.',
      'If such forces exist, the posture can be held, provided that the motors are strong enough. If not, no controller can help.',
    ],
    `CONDITIONS FOR STANDING STILL
c: centre of mass, p_c: contact points, f_c: forces on the robot, n and t: parts normal and tangential to the surface.
The set of all centre of mass positions that can be held is, seen from above, a convex area. For a flat floor it is the usual support area. With a hand on a vertical wall it becomes larger and changes its form. It can be found with a few linear programs.
MOVING ROBOT: replace −m g by m (c̈ − g) and add the change of k (B4.G1).
FLAT FOOT: the 4 corner forces with friction pyramids are equivalent to a few inequalities for the whole foot; Caron, Pham and Nakamura (2015) give them for a rectangle, including the limit for turning (yaw).
MOTORS: the posture also needs torques τ = −Σ Jᵀ f plus gravity terms inside the limits of the motors. A stretched arm carries well along its direction, a bent arm badly.`,
  );
  await D.fit(s, A + 'B4_G4_contacts.png', 5.7, 1.3, 7.03, 4.1, 'A person leans with a hand on a wall. Friction cones at the foot and at the hand, and the weight at the centre of mass');
  H.formula(s, 'B4_eq_cwc', null, 0.6, 5.5, 12.13, 0.95, { fs: 22 });
  src(s, H.cites('caron2015', 'wieber2016'));

  s = D.deep(
    'B4.G4',
    'Title only',
    'How far can one hand carry?',
    null,
    `ONE HAND
All in one plane (seen from the side), at rest. The frame is in front of the robot. The question: how far in front of the toes may the centre of mass be?
N: pressing force of the hand, z_h: its height, ℓ_h: horizontal distance from the toes to the hand, μ_h: grip at the hand. The first part is the torque of the pressing force, the second one that of the friction at the wall that carries weight.
Assumptions: person 60 kg, foot 25 cm, hand at 1.2 m, 45 cm in front of the middle of the foot, so ℓ = 32.5 cm from the toes. G1 model: 33.3 kg, contact length 17 cm, hand at 0.9 m, 35 cm in front of the centre of mass of its standing posture, so ℓ = 23.3 cm. Grip of the hand 0.4, of the feet 0.6.
Solved twice: with the formula and with a linear program over all forces (B4_numbers.py, block support). Both agree.
The floor must hold the same N sideways: with 100 N and 33.3 kg this needs a grip of about 0.35 or more, because the hand also carries a part of the weight.
A G1 arm carries about 2 kg (basic version) or 3 kg (EDU) according to its maker, that is 20 to 30 N. How much it can press depends on the posture.`,
  );
  get(s, 'A small force high above the floor replaces several centimetres of foot.');
  H.formula(s, 'B4_eq_hand', ['Δx: how far in front of the toes the centre of mass may be', 'N: force of the hand, z: its height, ℓ: its distance from the toes, μ: its grip'], 0.6, 1.75, 12.13, 1.3, { fs: 23, split: 4.4, size: 16 });
  D.table(
    s,
    [
      ['The hand presses with at most', '10 N', '20 N', '50 N', '100 N'],
      ['Person, 60 kg, z = 1.2 m, ℓ = 32.5 cm', '2.3 cm', '4.5 cm', '11.3 cm', '22.6 cm'],
      ['G1 model, 33.3 kg, z = 0.9 m, ℓ = 23.3 cm', '3.0 cm', '6.1 cm', '15.2 cm', '30.4 cm'],
    ],
    { x: 0.6, y: 3.3, w: 12.13, colW: [5.33, 1.7, 1.7, 1.7, 1.7], fs: 18, rowH: [0.55, 0.7, 0.7], align: ['left', 'center', 'center', 'center', 'center'] },
  );
  key(s, 'The foot of the G1 model is 17 cm long. One hand with 50 N gives almost as much support again.', 5.6, 0.85);

  s = D.deep(
    'B4.G4',
    'Title only',
    'What makes contacts with walls difficult in practice',
    null,
    `PRACTICE
UNKNOWN SURFACE: a wall of plasterboard, a glass door, a chair that rolls. The planner needs to know what may be loaded. People test it with a small push first, and a robot can do the same. But a light press only sorts out loose things. A plasterboard that holds 10 N can break at 100 N. So the load has to grow slowly, the robot watches for motion, and until the end it must be able to stand without this hand.
WHEN DOES IT TOUCH? A hand that arrives 2 cm too early hits the wall with the speed of the body. Virtual springs (B2.3) and a slow last part help.
SWITCHING: the list of conditions changes with every contact. A force that jumps from 0 to 50 N in one step makes the motors jump. Controllers therefore let the allowed force grow over a few hundredths of a second.
SLIDING: once a foot slides, the direction of friction is given by the motion. The cone condition no longer describes a free choice.
In the DARPA finals of 2015 no robot used walls, railings or door frames for support (Atkeson and others).`,
  );
  get(s, 'The equations are short. These four points take most of the work.');
  H.rows(
    s,
    [
      ['Is it strong enough?', 'Press lightly, then slowly harder. Look for motion all the time, and keep a way back.', X.S],
      ['When does it touch?', 'Map and body position are a few centimetres wrong. Arrive slowly, with a soft hand.', X.T],
      ['The switch', 'A new contact adds new conditions at once. Let the allowed force grow within some hundredths of a second.', X.A],
      ['It slides', 'Friction then has a fixed direction and cannot be chosen. Notice it early and take the load away.', X.INK],
    ],
    0.6,
    1.8,
    12.13,
    0.95,
    0.14,
    3.2,
    { f2: 17.5 },
  );
  src(s, H.cites('atkeson2015'));

  // ───────────── G5
  s = D.deep(
    'B4.G5',
    'Title only',
    'The tasks: a sum of squares',
    null,
    `THE COST
Unknowns: accelerations u̇, motor torques τ, contact forces f. (Many programs remove τ with the lower rows of B4.G1; then 59 unknowns are left for a robot with 29 motors and two feet.)
Each task i has a Jacobian J_i and a wanted acceleration a_i*. It comes from a PD law: a* = a_ref + K_p (x_ref − x) + K_d (ẋ_ref − ẋ).
J̇u: the acceleration that the task point has already because of the motion.
The small last term prefers small contact forces, so the feet do not press against each other without need. It makes the forces unique. The accelerations are unique only if the tasks together fix all of them; the posture task usually does this.
EXAMPLES of tasks: centre of mass (3), angular momentum (3), hand (6), foot in the air (6), direction of the head (2), posture (29).
Sentis and Khatib (2005) formulated the order "constraints, tasks, posture" for whole bodies with torques. Koolen and others (2016) and Kuindersma and others (2016) describe complete controllers for Atlas with a quadratic program.`,
  );
  get(s, 'In each round the computer looks for accelerations, torques and contact forces that fit all tasks best.');
  H.formula(s, 'B4_eq_qpcost', null, 0.6, 1.75, 12.13, 1.3, { fs: 24 });
  D.table(
    s,
    [
      ['Task i', 'Numbers', 'Where its wanted acceleration comes from'],
      ['Centre of mass', '3', 'The plan for the next steps, plus feedback'],
      ['Hand at the door', '3 to 6', 'The circle of the handle, plus the virtual spring of B2'],
      ['Foot in the air', '6', 'A smooth way to the next foothold'],
      ['Posture', '29', 'A comfortable pose, with a small weight'],
    ],
    { x: 0.6, y: 3.25, w: 12.13, colW: [3.2, 1.8, 7.13], fs: 17.5, rowH: [0.5, 0.58, 0.58, 0.58, 0.58] },
  );
  src(s, H.cites('sentis2005', 'koolen2016', 'kuindersma2016'));

  s = D.deep(
    'B4.G5',
    'Text left',
    'The limits: straight lines',
    [
      '//Everything on the right is linear in the unknowns.//',
      'With a sum of squares this is a **convex quadratic program**: it has no false minimum, and it is fast.',
      '**Grip:** the round cone is replaced by a pyramid inside it.',
      '**Centre of pressure:** it needs no extra line. Corners can only push up, so it stays in the foot.',
      '**Joint limits** become limits for the acceleration.',
    ],
    `THE CONSTRAINTS
PHYSICS: 6 + n equations (B4.G1). S selects the rows with a motor.
FEET STAY: the acceleration of every standing contact is zero. In practice a small damping term is added.
GRIP: the pyramid inside the cone uses μ/√2 for the x and y direction. Its corners lie on the cone. Along the x and y axes, in the middle of its sides, it gives away up to 30% of the grip. More sides are more exact and slower.
JOINT LIMITS: q + dt u + dt²/2 u̇ ≤ q_max gives a linear limit for u̇. Close to the limit this can ask for impossible torques; good programs start to brake earlier.
COUNT for 29 motors and two feet with 4 corners: 24 force components, 32 grip inequalities, 8 for "only push", 58 motor limits.
CONVEX: M, h, J depend on q and u, but these are measured and constant within one round.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 4.0);
  D.eq(s, 'B4_eq_qpcon', 5.85, 1.45, { fs: 21, w: 6.73, h: 3.8 });
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.txt(s, '29 motors, two feet: 24 force numbers, 32 lines for the grip, 58 for the motors.', { x: 5.95, y: 5.5, w: 6.55, h: 1.0, fontSize: 18, valign: 'middle' });

  s = D.deep(
    'B4.G5',
    'Title only',
    'The same idea with only two unknowns',
    null,
    `A PROBLEM THAT FITS ON PAPER
F: push, s: lean. b0 = 0.213 m, k = 0.465 (the centre of mass moves by 46.5% of the lean), z = 1 m, m g = 392 N.
WITHOUT the limit the solution is F = F_door, s = 0. Is it allowed? For 60 N yes.
100 N: the tipping line is active. On this line F = 75.2 + 1.64 s (s in cm, F in N). Insert it into the cost and set the derivative to zero: s = 13.0 cm, F = 96.5 N.
120 N: two limits are active, tipping and largest lean. Nothing is left to choose.
ACTIVE LIMITS carry information. Their multipliers say how much the cost would fall if the limit were a little wider. A program can use this to say which limit stops it.
Computed with SLSQP in scipy, block qp of B4_numbers.py.`,
  );
  get(s, 'A push F and a lean s, as in B4.5. You can check every line by hand.');
  H.formula(s, 'B4_eq_toy', null, 0.6, 1.75, 12.13, 1.15, { fs: 20 });
  D.table(
    s,
    [
      ['Door', 'Push F', 'Lean s', 'Active limits', 'What the robot learns'],
      ['60 N', '60.0 N', '0 cm', 'None', 'The wish is fulfilled'],
      ['100 N', '96.5 N', '13.0 cm', 'Tipping', 'Leaning is worth its price, almost to the end'],
      ['120 N', '99.8 N', '15.0 cm', 'Tipping, largest lean', '20 N are missing: a message, no more pushing'],
    ],
    { x: 0.6, y: 3.1, w: 12.13, colW: [1.4, 1.6, 1.6, 2.9, 4.63], fs: 17.5, rowH: [0.5, 0.68, 0.68, 0.68] },
  );
  key(s, 'Read the active limits after each solution. They tell which part of the robot stops the job.', 5.75, 0.8);

  s = D.deep(
    'B4.G5',
    'Title only',
    'What goes wrong in real controllers',
    null,
    `IN PRACTICE
NO SOLUTION: with hard limits and hard contact equations the problem can be infeasible, for example when a foot already slides. Give the tasks and, if necessary, the contact accelerations a slack variable with a high price. Physics and motor limits stay hard.
JUMPS: when a contact appears or disappears, the solution jumps. Ramp the largest allowed normal force.
MODEL ERRORS: a load that the model does not know, friction in the gears, a floor that is softer. The feedback in a* corrects a part. Torque control needs good torque sensors or motors with small gears (A4).
ONLY THIS MOMENT: the program does not see the next second. It cannot know that a step is needed soon. That is the task of the planner above it (C7).
TIME: Kuindersma and others report about 0.2 ms for solving and 1 ms with setting up, at about 800 rounds per second, on a computer of 2016. They start from the active limits of the previous round (warm start), because the limits seldom change between two rounds.`,
  );
  get(s, 'Four typical troubles, and what engineers do about them.');
  D.table(
    s,
    [
      ['Trouble', 'What you see', 'What helps'],
      ['No solution', 'The solver stops, the robot goes limp', 'Extra variables with a high price for tasks. Physics and motors stay hard limits'],
      ['Jumps', 'A bang at every touch', 'Let the allowed contact force grow slowly'],
      ['Wrong model', 'A constant error, or it leans the wrong way', 'Feedback in every task, measured load, torque sensors'],
      ['Sees only this moment', 'It decides too late for a step', 'A planner above it that looks ahead (C7)'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [2.7, 4.1, 5.33], fs: 17.5, rowH: [0.5, 0.82, 0.72, 0.72, 0.72] },
  );
  key(s, 'Two rounds are nearly equal. So the solver starts from the limits that were active in the last round.', 5.6, 0.9, 17.5);
  src(s, H.cites('kuindersma2016'));

  // ───────────── G6
  s = D.deep(
    'B4.G6',
    'Title only',
    'Strict order: the second task gets only what is left',
    null,
    `STRICT ORDER
"Lexicographic" order, like words in a dictionary: the second letter counts only when the first one is equal.
N1 projects into the null space of task 1. A2 N1 is what task 2 can still do. The formula goes back to Nakamura, Hanafusa and Yoshikawa (1987) and Siciliano and Slotine (1991) for many levels.
ALGORITHMIC SINGULARITY: A1 and A2 can each be harmless and still fight each other. Near such a posture one singular value of A2 N1 becomes very small, and its pseudo-inverse asks for huge joint speeds. A conflict alone is no problem: if A2 N1 is exactly zero in a direction, the pseudo-inverse asks for nothing there, and task 2 is not fulfilled in it. Chiaverini (1997) uses N1 A2⁺ instead: the second task is then fulfilled less exactly, but the speeds stay small.
LIMITS: with inequalities the projector is not enough. Escande, Mansard and Wieber (2014) solve a cascade of quadratic programs with inequalities on every level, fast enough for control.
Limits as level 0, then door, then posture: this is the picture of B4.5.`,
  );
  get(s, 'The formula behind “limits first, then wishes in their order”.');
  H.formula(s, 'B4_eq_strict', null, 0.6, 1.75, 12.13, 1.0, { fs: 21 });
  H.formula(s, 'B4_eq_strictsol', null, 0.6, 2.9, 12.13, 1.0, { fs: 21 });
  D.txt(
    s,
    [
      '- N₁ removes everything from the second task that would disturb the first one.',
      '- With **limits** (inequalities) this formula is not enough. Then one quadratic program per level is solved, and each level keeps the result of the level before.',
      '- When task 1 leaves only very little freedom for task 2, one singular value of A₂N₁ is tiny, and the joints become very fast. Damping or a gentler formula helps.',
    ],
    { x: 0.6, y: 4.15, w: 12.13, h: 2.3, fontSize: 17.5, paraSpaceAfter: 7 },
  );
  src(s, H.cites('nakamura1987', 'siciliano1991', 'chiaverini1997', 'escande2014'));

  s = D.deep(
    'B4.G6',
    'Text left',
    'Weights: almost the same order, with a small error',
    [
      '//How large must a weight be to act like a strict order?//',
      'Task 1: the hand moves forwards with 0.25 m/s. Task 2: the wheels stand still. The third term is a small price for all speeds: here it creates the error.',
      'From a weight of about 10 on, ten times the weight gives a tenth of the error.',
      'With an almost stretched arm (89 of 90 cm) the error is more than ten times larger than with the hand at 60 cm.',
    ],
    `WEIGHTS
Our robot, three motors (wheels, shoulder, elbow). Minimised: w × (error of the hand)² + (speed of the wheels)² + 0.05² × (sum of all squared motor speeds). The last term is damping. Without it the error would be zero in both postures and with every weight: the arm alone can move the hand as task 1 wants, and the wheels can stand still. The damping makes fast joints expensive, so a little of the hand's speed is given up, and more of it when the arm is almost stretched. Comfortable: hand 60 cm in front of the shoulder. Almost stretched: 89.3 of 90 cm.
Error of the hand for weights 1, 10, 100, 1,000: comfortable 6.73, 0.69, 0.07, 0.007 mm/s; almost stretched 83.3, 11.9, 1.24, 0.125 mm/s.
STRICT ORDER with the stretched arm: error of the hand 0, but the fastest joint turns with 256 degrees per second, because the arm tries to do alone what it can hardly do. With weights the wheels start to help.
VERY LARGE WEIGHTS (10⁸) make the matrix badly conditioned; the solver loses digits. Usual ratios are 10 to 1,000.
UNITS: the weight compares (m/s)² with (m/s)² here. For a hand (m) and an angle (rad) it also contains a choice of units.
Program: B4_numbers.py, block priorities.`,
  );
  D.img(s, A + 'B4_G6_weights.png', 5.7, 1.3, 7.03, 4.318, 'Error of the hand over the weight of its task, both axes logarithmic. Two falling lines, the stretched arm about ten times higher');
  H.formula(s, 'B4_eq_soft', null, 5.7, 5.7, 7.03, 0.85, { fs: 19 });

  s = D.deep(
    'B4.G6',
    'Title only',
    'Which one should I take?',
    null,
    `CHOOSING
Many controllers mix both: physics, grip and motor limits are hard constraints, all tasks are in one weighted sum. This is one quadratic program per round, easy to tune roughly and hard to tune finely.
A strict hierarchy is clear on paper ("the hand is never disturbed by the posture") and easy to explain to a safety engineer. But it reacts sharply when tasks begin to fight.
CHANGING THE ORDER during the motion, for example from "door" to "hold a person's way free": with weights you let the numbers change slowly. With a strict order you need a special transition.
A limit for safety never belongs to the weighted sum. Compare the 85 N of B4.5.
TEST for a tuning: push the real limits on purpose in simulation (heavier door, less grip) and look which task gives way first. It has to be the one that you wanted.`,
  );
  get(s, 'Both are used. Safety limits stay outside the comparison.');
  D.table(
    s,
    [
      ['', 'Strict order', 'Weights'],
      ['**First task**', 'Never disturbed', 'Slightly disturbed, less with a larger weight'],
      ['**Tasks begin to fight**', 'Joint speeds can jump', 'The error grows smoothly'],
      ['**Change the order while moving**', 'Needs a special transition', 'Let the numbers change slowly'],
      ['**Tuning**', 'Only the order', 'Many numbers that depend on units'],
      ['**Calculation**', 'One program per level', 'One program'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [3.7, 4.0, 4.43], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, 'Common in practice: physics and safety as hard limits, all wishes in one weighted sum.', 5.8, 0.8);

  // ───────────── G7
  s = D.deep(
    'B4.G7',
    'Text left',
    'Who touches what, and when',
    [
      '//A plan for contacts looks like a score for musicians: one line for each foot and hand.//',
      'Each bar says: this foot or hand touches now, and forces may go through it.',
      'Two rules for our door: at every moment at least one foot stands, and in the doorway something always holds the door.',
      'With fixed bars the rest is an optimisation of motion and forces over time.',
    ],
    `CONTACT SCHEDULE
The schedule shows the five steps of B4.4: the left foot swings in steps 1, 3 and 5, the right one in steps 2 and 4. The orange band is the time in which something has to hold the door. The times are an example that we made, not a measurement.
"Mode": the set of all contacts at one moment. With 2 feet, a hand and a shoulder, and the 2 choices "touches or not", there are 16 modes at every moment; with a choice of places many more. Over 10 moments this gives 16^10, about 10^12 schedules. The two rules of this slide leave 3 of 4 states of the feet and 3 of 4 states of hand and shoulder, so 9 at each moment: 9^10 = 3.5 billion. Each one would need its own optimisation. Trying them all is impossible.
WITH A FIXED SCHEDULE: optimise c(t), k(t), f_c(t) and the footholds with the centroidal model of B4.G3, then follow with the controller of B4.G5. This is the usual way of model predictive control for legs (C7).
WITHOUT: the planner has to choose the bars as well. Next slide.`,
  );
  await H.fig(s, A + 'B4_G7_schedule.png', 'Contact schedule for a push door: bars over time for left foot, right foot, right hand on the bar and shoulder at the door', { key: 'Two feet, a hand and a shoulder, 10 moments: 16¹⁰ schedules. With our two rules 9¹⁰ = 3.5 billion are left.', fs: 20 });

  s = D.deep(
    'B4.G7',
    'Title only',
    'Four ways to find the contacts',
    null,
    `FINDING THE CONTACTS
BY HAND: works well for one kind of door, and it is the usual first solution.
WHOLE NUMBERS: Deits and Tedrake (2014) cut the free floor into convex pieces and let an optimiser with yes/no variables choose a piece for each step. A few steps in less than one second (abstract).
SEARCH: Sleiman, Farshidian and Hutter (2023) give the planner a description of the robot, the object and the possible contacts. It finds the sequence, among others for doors with springs and for a dishwasher, with a legged robot and an arm. The result is followed by a predictive controller.
CONTACT AS A PART OF THE PHYSICS: the optimiser treats "distance times force = 0" as an equation (complementarity). General, but the problem has many false minima. B3 has more about contact models.
LEARNING: the network finds the contacts by trying in simulation. Next item.`,
  );
  get(s, 'From fixed scripts to programs that find the touches themselves.');
  D.table(
    s,
    [
      ['Way', 'Idea', 'Good', 'Difficult'],
      ['By hand', 'An engineer writes the order', 'Clear and testable', 'A new door needs new work'],
      ['Yes or no variables', 'Each step chooses one free piece of floor', 'Good footholds in less than a second (2014)', 'Grows quickly with more contacts'],
      ['Search and optimise', 'The program tries orders and calculates the motion', 'Found touches for doors and dishwashers (2023)', 'Long calculation before the motion'],
      ['Learn it', 'Millions of tries in simulation', 'Fast on the robot', 'Hard to say why it fails'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [2.4, 3.5, 3.23, 3.0], fs: 16.5, rowH: [0.5, 0.75, 0.85, 0.85, 0.75] },
  );
  key(s, 'They can be combined: search first, then let a network copy the solutions.', 5.7, 0.8);
  src(s, H.cites('deits2014', 'sleiman2023'));

  s = D.deep(
    'B4.G7',
    'Title only',
    'A plan has to survive a surprise',
    null,
    `SURPRISES
A long plan is only useful together with checks. After every phase the robot compares what it expected with what it measures, and it has a prepared answer.
Calvert (2026) builds such behaviours for the humanoids Nadia and Alex: a list of actions that can overlap, conditions between them, and a person who can change the list while the robot runs. The thesis reports the way through a spring-loaded push door in 14 s without stopping.
THE DOOR COMES FREE: the right step depends on the direction. A robot that PUSHED and leaned forwards falls forwards, into the room: it steps forwards, if the floor is free. A robot that PULLED and leaned back falls backwards: it steps back. The capture point says where (B4.4). A step in the wrong direction makes the fall worse.
C6.2 has the tools for this layer: state machines and behaviour trees.
QUESTION for a project: extend our exercise by a door that is locked. What does the robot measure, and after how long should it give up? (In the exercise the program says "stuck" after 3 s without motion.)`,
  );
  get(s, 'After each phase: compare, and have an answer ready.');
  D.table(
    s,
    [
      ['Phase', 'What can surprise', 'How the robot notices', 'Prepared answer'],
      ['Take the bar', 'The hand misses it', 'No force when the hand closes', 'Look again, move back 5 cm'],
      ['Open', 'Locked, or too heavy', 'Force grows, angle does not', 'Lean, then stop and tell'],
      ['Open', 'It suddenly comes free', 'Force falls, body speeds up', 'Stop pushing, step to where it falls'],
      ['Go through', 'The closer is faster', 'Force at arm or shoulder', 'Hold the door again'],
      ['Go through', 'A person comes', 'Camera, laser scanner', 'Hold still and wait'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [2.0, 3.1, 3.6, 3.43], fs: 17, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  key(s, 'Fill in such a table before you program a behaviour, and leave no field empty.', 5.8, 0.8, 17.5);
  src(s, H.cites('calvert2026'));

  // ───────────── G8
  s = D.deep(
    'B4.G8',
    'Title only',
    'Learned whole bodies: what was trained and tested',
    null,
    `THREE STUDIES
D2 explains reinforcement learning. Here only what is special for whole bodies.
FU, CHENG, PATHAK 2022: one network for a robot with four legs and an arm. Before, legs and arm often had separate controllers. The legs bend and tilt the body so that the arm reaches further.
ZHANG AND OTHERS 2025 (ANYmal with arm): one policy for push and pull doors; it finds out during the motion in which direction the door opens. At one door with a spring it opened the door in all 40 tries and went through in 20 of 20 pull and 18 of 20 push tries. The position of the handle came from motion capture, in other tests from tags.
XUE AND OTHERS 2025 (G1): from the pictures of one colour camera, joint angles and body rotation to motions, trained only in simulation with many different doors. 83% in the real world (1 m behind the frame), compared with 80% for an expert and 60% for a beginner with remote control. The number of real tries is not given in the preprint, so no interval can be calculated.
We read the two papers of 2025, and the abstract of 2022.`,
  );
  get(s, 'Three studies, with the numbers that their authors published.');
  D.table(
    s,
    [
      ['', 'Fu, 2022', 'Zhang, 2025', 'Xue, 2025'],
      ['**Body**', 'Four legs and an arm', 'Four legs and an arm', 'Humanoid G1'],
      ['**What is new**', 'One network for legs and arm', 'Push and pull with one network', 'From camera pictures, trained in simulation'],
      ['**Opened and passed**', 'None in the abstract', '38 of 40 (opened: 40)', '83%, number of tries not stated'],
      ['**Given from outside**', 'Not in the abstract', 'Place of the handle', 'A computer beside the robot'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [2.7, 2.9, 3.0, 3.53], fs: 17.5, rowH: [0.5, 0.7, 0.8, 0.7, 0.7] },
  );
  key(s, 'In all three, the network was trained in simulation and then used on the real robot. How this step works is the topic of D2.', 5.5, 0.9, 17.5);
  src(s, H.cites('fu2022', 'zhang2024doors', 'xue2025'));

  s = D.deep(
    'B4.G8',
    'Title only',
    'Calculated or learned?',
    null,
    `CALCULATED OR LEARNED
Both sides need the same physics: the learned robot has learned in a simulator that contains the equations of B4.G1.
LIMITS: in the reward of a learned policy the limits are usually penalties, so they belong to the weighted sum. The robot may break them if this pays. Compare the compromise of B4.5. Research tries to add hard limits: a filter behind the network (E3.6) or a quadratic program that follows the network.
COMBINATIONS that are common: the network chooses footholds, goals or weights, and a quadratic program or a PD law executes them.
QUESTION: "Which parts of our exercise robot would you learn, and which would you calculate?" A good answer: learn how the door and the bar look; calculate the tipping limit, because we know the formula and need to trust it.`,
  );
  get(s, 'Strong and weak sides, and how the two are combined.');
  D.table(
    s,
    [
      ['', 'Calculated (B4.G5)', 'Learned (D2)'],
      ['**Needs**', 'A good model of robot and contacts', 'A good simulator and many tries'],
      ['**Limits**', 'Can be kept exactly, if the model is right', 'Usually a penalty: may be broken'],
      ['**Surprises**', 'Only those that somebody wrote down', 'Often handles variations of its training'],
      ['**Camera pictures**', 'Need a separate program', 'Can be used directly'],
      ['**Why did it fail?**', 'Look at the active limits', 'Hard to answer'],
    ],
    { x: 0.6, y: 1.75, w: 12.13, colW: [2.6, 4.7, 4.83], fs: 17.5, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, 'A common mix: a network chooses goals, and a calculation with hard limits carries them out.', 5.8, 0.8);

  // ───────────── G9
  s = D.deep(
    'B4.G9',
    'Text left',
    'A few centimetres of motion show the circle',
    [
      '//Our exercise knows where the hinge is. A real robot can feel it.//',
      'The hand holds the bar softly and pulls a little. It writes down where it goes.',
      'A circle through these points gives the hinge and the radius.',
      'After **10°** the radius comes out half as large as it is. After **30°**, 90% of the estimates lie between 77 and 81 cm. The door has 80 cm.',
    ],
    `FITTING A CIRCLE
With the three unknowns A, B, C the problem is linear (Kåsa's method). It is quick, but it underestimates the radius when the arc is short and the points are noisy. The table shows this bias. A nonlinear fit starting from here, or a known range of door widths (60 to 100 cm), helps much.
2,000 random tries per line, 60 points spread evenly over the arc, noise 1 mm in x and y. Median and the range of 90% of the tries: 10 degrees 39 cm (33 to 45), 20 degrees 75 cm (71 to 79), 30 degrees 79 cm (77 to 81).
The hinge itself after 30 degrees: 90% of the estimates are closer than 2.6 cm. A robot does not know the true radius. It can trust the circle when the estimate stops changing while the arc grows.
With 3 mm of noise: 8 cm after 10 degrees, 72 cm after 30 degrees.
Jain and Kemp measured the forces of 29 doors and 15 drawers in homes and an office, and they let the base move while the robot pulls: 37 of 40 tries.`,
  );
  D.img(s, A + 'B4_G9_hinge.png', 5.7, 1.3, 7.03, 3.9, 'Points of the hand on the first part of the circle, and the circles that were fitted after 10 and after 30 degrees');
  H.formula(s, 'B4_eq_circ', null, 5.7, 5.45, 7.03, 0.95, { fs: 16 });
  src(s, H.cites('jain2010doors', 'jain2010pull') + '. Fit: own calculation, noise 1 mm.', 5.7, 6.5, 7.03);

  s = D.deep(
    'B4.G9',
    'Title only',
    'Opening a door that the robot does not know',
    null,
    `UNKNOWN DOOR
This order is a proposal that follows from the numbers of the slide before; it is close to what Jain and Kemp do: the hand follows softly, and the estimate is improved during the motion.
START: pull or push? Try both and look which one moves. A force of 10 N proves nothing: the closers of our exercise need 30 N and more. So raise the force slowly, up to the smaller one of two limits: the push that the balance allows, and the force that the risk assessment allows near people. If nothing has moved then, the robot knows only one thing: "not with this force". It asks a person or looks for a latch.
SMALL RADIUS AT FIRST: the fit gives a radius that is too small, so the hand would turn in too early. A soft hand forgives this. So trust the direction of the motion first (tangent) and the circle later.
FORCE TABLE: with the angle and the force the robot can store "force over angle" for each door. Next time it knows how far to lean before it starts.
SLIDING DOORS: the points lie on a straight line. Do not wait for a very large radius: with 20 cm of motion and 1 mm of noise the circle fit gives a radius of about 16 cm, because short noisy arcs always look too curved. So fit a straight line and compare the error that remains with the noise of the hand, which the robot has measured before.
Our proposal: over 1.5 times the noise means a hinge. Under 1.25 times the noise after 40 cm means a sliding door. In all other cases the robot does not know yet, and moves on softly.
TESTED with 1,000 random tries per case, 60 points each. A door of 80 cm, noise 1 mm: after 20 cm the error is 2.2 times the noise, so the robot knows. Noise 3 mm: only 1.2 times after 20 cm (undecided), 2.7 times after 40 cm. A sliding door stays at 1.0. A wider door needs a longer way.
SAFETY: this is for a tested robot in a closed test area. Nobody stands behind the door or between door and frame, and somebody is at the stop. At a real door the risk assessment comes first (E3).`,
  );
  get(s, 'Start softly, learn while moving, and get firmer when the estimate is good.');
  H.rows(
    s,
    [
      ['1  Which way?', 'Pull, then push, slowly harder inside the balance limit. No motion? A closer, a latch or a lock: not known yet.', X.S],
      ['2  First 10°', 'Follow the motion with a soft hand. Do not trust the circle yet.', X.T],
      ['3  From 20° on', 'Fit the circle again and again. Lead the hand along it when it stops changing.', X.A],
      ['4  Line or circle?', 'Fit a line. Error as small as the noise of the hand: a sliding door. Clearly larger: a hinge. In between: not known yet, move on softly.', X.INK],
      ['5  Afterwards', 'Store hinge, radius and force. Next time the robot can lean before it pulls.', X.G],
    ],
    0.6,
    1.75,
    12.13,
    0.82,
    0.12,
    2.9,
    { f2: 17.5 },
  );

  // ───────────── G10
  s = D.deep(
    'B4.G10',
    'Text left',
    'The robot that fell in slow motion',
    [
      '//Our second version of the robot tipped at the right push, but it needed many seconds to fall.//',
      'Webots stops calculating bodies that hardly move, to save time. A robot that begins to tip hardly moves at first. So it was put to sleep again and again.',
      'After 5 s it had tilted by **1.3°**. Correct: **10°** after half a second.',
      'With this error a robot could go through doors that would throw it over in reality.',
    ],
    `SLOW MOTION
Push of 95 N in the middle of the robot, constant from second 0 on.
The settings are in WorldInfo: physicsDisableTime, physicsDisableLinearThreshold and physicsDisableAngularThreshold (default 0.01). In our world the two thresholds are 0, so nothing falls asleep. The cost is a little more computing time.
HOW DID WE FIND IT? By a check on paper: an inverted pendulum with this overload needs about half a second to 10 degrees. The simulation needed far more. "It looks stable" was not enough.
Other simulators have the same idea under names such as sleeping or auto-disable. Look for it whenever something starts to move very slowly.`,
  );
  await H.fig(s, A + 'B4_G10_sleep.png', 'Tilt over time for a push of 95 newtons. Calculated all the time: 10 degrees after half a second. With automatic sleep: 1.3 degrees after 5 seconds', { key: 'Calculate one case on paper before you believe the simulator.' });

  s = D.deep(
    'B4.G10',
    'Title only',
    'The robot that could not fall, and the checks that we made',
    null,
    `THE FIRST ERROR, AND THE LIST
Hand and bar were joined by a hinge about the vertical axis. A hinge also carries torques about the other two axes. So the door held the robot upright like a railing. MEASURED with this wrist: at a closer of 120 N the robot goes through and pushes with 139 N, and the largest tilt is 0.0 degrees. At a blocked door the front wheels never lift; the wheels slide at 225 N. Now a ball joint connects them, and only forces go through. With it 10 of 10 tries fall at 90 N.
A real gripper that closes firmly around a bar does carry some torque. The truth lies between the two. We chose the case that is less friendly to the robot.
CHECKS, all in source/B4/B4_webots_checks.py. Repeat them when you change masses, contacts or the version of Webots.
PUSH AND CENTRE OF PRESSURE: this is a comparison of two estimates, no proof. The panel shows the push that the program commands, and a disc without acceleration. The second estimate uses the measured motion. From the acceleration of the door we get only the part of the push along the circle; a push towards the hinge does not turn the door and stays invisible. The second disc contains the acceleration of the robot, with the arm as two point masses.
Four runs without a fall: closer 30 and 60 N, 90 N with lean, pull door. Left out: the first 40 ms, tilts of 0.5 degrees and more, door angles from 80 degrees on. At the push door about half of the samples remain. Largest push along the circle, commanded and from the motion: 38 and 36 N with 30 N, 109 and 105 N with 90 N and lean. Smallest reserve, shown and with acceleration: 11.7 and 10.0 cm, 1.0 and 0.2 cm. Middle difference: below 1 N and 0.4 cm. 95% of the samples differ by less than 2.1 to 3.9 N and 1.2 to 2.1 cm. Largest difference: 12 N and 12 cm, for a moment in the run with lean. So in quick moments the panel can be wrong, and it often shows a little too much reserve. Only force sensors under the wheels would settle it.
CLOSER: 5.1 s when the door starts from rest. An earlier version of our test gave the door a kick at the start and measured 4.9 s. A test program can be wrong as well.
OPEN: tyre and floor are rigid and use one friction number. Rolling resistance is not modelled. The push limit for sliding was measured with a slowly growing force and includes about 4 N of delay.
C2.3 discusses the gap between simulation and reality in general.`,
  );
  get(s, 'The first error, and five checks against such errors.');
  D.card(s, 0.6, 1.75, 12.13, 1.25);
  D.txt(s, ['**First version:** a hinge joined hand and bar and held the robot upright like a railing, even at 120 N. Now it is a ball joint. It transmits only forces.'], { x: 0.85, y: 1.75, w: 11.6, h: 1.25, fontSize: 18, valign: 'middle' });
  D.table(
    s,
    [
      ['Check', 'Result'],
      ['Slow push, when do the wheels lift? 8 cases', 'Within 2% of the formula'],
      ['Slow push in the middle: when does it slide? Grip 0.05, 0.10, 0.15', '24, 43, 63 N. Formula 20, 39, 59 N'],
      ['Push along the circle, and reserve: a second estimate, 4 runs', '95% within 4 N, 2.1 cm; largest 12 N, 12 cm'],
      ['Time steps of 2, 4 and 8 ms', 'Same ends, pushes within 1 N'],
      ['Closer from 90° to 12°, from rest', '5.1 s. On paper: 5.1 s'],
    ],
    { x: 0.6, y: 3.2, w: 12.13, colW: [7.0, 5.13], fs: 17.5, rowH: [0.5, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );

  await D.save(path.join(__dirname, '../decks/B4_Through_the_Door.pptx'));
})();
