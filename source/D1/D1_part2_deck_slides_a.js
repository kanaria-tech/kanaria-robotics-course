// D1, part 2: opening, D1.2 (what makes a grasp good). Loaded by D1_part2_deck.js
module.exports = async (H, M, N) => {
  const { D, X, A, G, src, opener, lines, big, rows, fig, formula, cites } = H;
  const p0 = (v) => Math.round(100 * v);
  let s;
  // ════════════════════════════════════════════════ OPENING
  D.section('Opening', '');
  D.slide(
    'Opening',
    'Where do I hold it?',
    ['Introduction to Robotics, lecture D1, part 2', 'Friction, good grasps, learned grasping, heaps, glass and towels', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
Each coloured fork around the cup is one possible grasp: two fingers and a palm. Green forks are good, orange ones are bad. A program calculated the marks from the shape of the cup alone. These marks count only how straight the fingers press and how near the heavy middle is. The slide “Back to the cup” asks another question, how well a grasp forgives errors, and there other grasps win.

Ask: “Take your pen so that you can write. Now hand it to your neighbour.” Most people change the grasp between the two jobs. For a robot, each grasp is a decision.

HOW D1 IS DIVIDED
Part 1 found the cup: its points, its place, its name. Part 2, this deck: where the fingers go (D1.2), who chooses (D1.3), and what is still hard (D1.7).

TWO LAYERS: the main slides need only school mathematics. The slides “Go deeper” at the end have the formulas, the limits and the literature. Links lead there and back.

SHORT VERSION (about 90 minutes): from D1.2 the slides up to “Two hold, two slip”, the hammer, “Leave room for the error” and “Guess, mark, choose the best”; from D1.3 “Remember the grasp, or look for one”, “Guess, draw, compare”, “From marks to a network” and “What does 93% mean?”; from D1.7 the heap, the glass and the towel; then the exercise. D1.7 can also be left out completely.

ALL NUMBERS come from our own calculations and simulations if nothing else is written on the slide.`,
  );

  s = D.slide(
    'Title only',
    'Three questions about one cup',
    null,
    `QUESTIONS OF TODAY (2 min)
About 170 minutes in all: 135 for the three topics and 35 for the opening, the exercise and the questions at the end. Good places for a break are after D1.2 and after D1.3.

ONE EXAMPLE goes through the lecture: the breakfast table of part 1 with the cup, the can and the orange. In D1.2 and in the exercise a hammer, an angle iron and a slice of cake are added, because they have difficult shapes.

FROM EARLIER LECTURES we use grippers and friction (A4.7), the frame of the hand (A2.1), and part 1 of this lecture. Each word is explained again in one sentence when it appears.`,
  );
  H.roadmap(
    s,
    [
      ['D1.2', 'What makes a grasp good?', 'Friction, the line between the fingers, the heavy middle, and room for errors', '55 min', X.A],
      ['D1.3', 'Who chooses the grasp?', 'A person who teaches it once, or a network that has seen millions of grasps', '50 min', X.T],
      ['D1.7', 'What is still hard?', 'Heaps, glass and towels', '30 min', X.S],
    ],
    12.13,
    1.05,
    1.22,
  );
  D.txt(s, '**This week in simulation:** two fingers lift a book, a hammer, a slice of cake and three more things. You write one line: the mark of a grasp.', { x: 0.6, y: 5.4, w: 12.1, h: 0.8, fontSize: 18 });

  D.courseMap(
    'D1',
    `COURSE MAP (1 min)
Before: A4 built the gripper and explained friction. B2 moved the arm to a pose without collisions, and it made the arm give way at a contact. Part 1 of D1 found the cup.

After: D2 and D3 are about robots that learn whole movements. They still need what we learn today: a movement that ends in a bad grasp is a bad movement.`,
  );

  s = D.slide(
    'Text left',
    'The robot knows where the cup is',
    [
      'Part 1 found the cup: its points, and its **pose**. The pose is its place and its turn.',
      'The hand opens 85 mm. The cup is 80 mm wide at the rim. In the best case, each finger has 2.5 mm of free space.',
      'But the place is typically about 7 mm wrong: camera, calibration and arm together.',
      'So two questions remain. **Where should the fingers go? And how sure can the robot be that the cup does not slip?**',
    ],
    `THE QUESTION OF TODAY (2 min)
The picture is drawn to scale. Look at the small orange bar on the right: this is the usual error of the place, and it is almost three times as large as the free space beside the cup.

WHERE THE 7 MM COME FROM: part 1, “From a picture to a place for the hand”. Typical errors of 5 mm for the camera, 5 mm for the calibration and 1 mm for the arm add up to the root of 51, about 7 mm.

So with these numbers the obvious grasp, two fingers around the body, often fails: a finger lands on the rim. We will see that other grasps on the same cup forgive much more.

Ask: “Where would you hold the cup if you could not see well?” Many people say: at the rim, or at the handle. We calculate this later in D1.2.`,
  );
  await fig(s, A + 'D1_part2_topic0_fingers.png', 'A cup from the side between two fingers, to scale: hand open 85 mm, cup 80 mm, 2.5 mm free on each side, usual error of the place 7 mm', {
    key: 'A correct place is not yet a good grasp.',
    src: 'Sizes of our own model. Opening of the gripper: ' + cites('robotiq_manual') + '. Error: part 1, opening',
  });

  s = D.slide(
    'Text top',
    'The same cup, three jobs',
    ['Many places on a cup work. Which one is good depends on **what comes next**.'],
    `THE JOB DECIDES (2 min)
DRINK OR POUR: the hand at the handle keeps the fingers away from the rim, and the cup can be tilted.
PUT IT AWAY: across the cup from above. Nothing on the table is in the way.
HAND IT OVER: at the far rim. The handle stays free for the person who takes the cup.

Demonstration: ask a student to hand you a pair of scissors. Many people turn the scissors so that the handles point to you. The best place for the giver is not the best place for the taker.

In research this is called task-oriented or functional grasping. Today a language model can help to choose the part: hand over a knife with the handle first (D3).

SAFETY: this slide is about the place, not about the hand-over itself. A program that chooses a good place on the cup does not make a robot safe that hands something to a person. This needs a study of the dangers and its own protection (E3.1). Sharp and hot things are not for a first test, whatever part of them points to the person.

For the rest of the lecture we answer the first question: does the thing stay in the hand?`,
  );
  await D.fit(s, A + 'D1_part2_topic0_three.jpg', 1.4, 2.0, 10.53, 3.81, 'Three grasps on the same red cup: at the handle, across the cup from above, and at the thin rim opposite the handle');
  [
    ['Drink', 'at the handle', X.A],
    ['Put it away', 'across, from above', X.S],
    ['Hand it over', 'at the far rim, the handle stays free', X.T],
  ].forEach((r, i) => {
    const x = 1.4 + i * 3.564;
    D.txt(s, r[0], { x, y: 5.9, w: 3.4, h: 0.4, fontSize: 19, bold: true, align: 'center', color: r[2] });
    D.txt(s, r[1], { x, y: 6.3, w: 3.4, h: 0.35, fontSize: 15.5, align: 'center' });
  });

  s = D.slide(
    'Text left',
    'A grasp is seven numbers',
    [
      'For a hand with two parallel fingers, seven numbers are enough: three for the [[a|place]], three for the [[t|turn]], one for the [[s|width]] of the opening.',
      'If the hand always comes straight from above, **four** numbers remain: x, y, one turn and the width. The height comes from the depth picture.',
      'So the question of today is: which seven numbers are good ones?',
    ],
    `SEVEN NUMBERS (2 min)
The picture shows two directions of the hand. The blue arrow is the approach: from the palm to the thing. The red arrows show how the fingers close. The third direction is then fixed.

COUNT: a pose in space has six numbers (A2.1), plus the width. A hand with five fingers and 20 joints needs 6 + 20 numbers. This is one reason why two fingers are so common: there is less to choose.

FROM ABOVE: x and y, the turn around the vertical axis, and the width. The exercise of this week works like this.

Ask: “Which turns are the same grasp?” If the two fingers are equal, half a turn around the approach direction gives the same grasp. A good program uses this: the wrist takes the shorter way.`,
  );
  await D.fit(s, A + 'D1_part2_slide04_opening_seven.jpg', 6.3, 1.35, 5.8, 4.2, 'A gripper above a cup, with arrows for the approach direction and for the closing direction of the fingers');
  D.card(s, 5.7, 5.68, 7.03, 0.92);
  D.eq(s, 'D1_part2_eq_seven', 5.9, 5.72, { fs: 22, w: 6.6, h: 0.84 });

  // ════════════════════════════════════════════════ D1.2
  D.section('D1.2 What makes a grasp good', 'D1.2');
  s = opener(
    'D1.2',
    'Two fingers and friction',
    ['A finger can push. It can hold a little to the side. It cannot pull. This is enough to lift a cup, if the fingers are in the right places.'],
    'About 55 minutes',
    `TOPIC OPENER (1 min)
The cup is transparent here, so that one can see two orange cones inside. Each finger can push in all the directions of its cone. The grasp is good because each finger lies in the cone of the other one. We now build this sentence step by step.

Ask: “Can you hold a book with the tips of two pens?” Try it. The book swings around the line between the tips. Two finger tips stop this. We come back to it.`,
  );
  await D.fit(s, G + 'D1_part2_slide05_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: two fingers close on a transparent cup, and the friction cones of the two contacts become visible');

  s = D.slide(
    'Text left',
    'Friction holds the can',
    [
      'A full can has a mass of 350 g. Its **weight** pulls down with 3.43 N.',
      'The fingers push from the sides, and nothing is under the can. It is **friction** that carries it: the rubber resists sliding along the metal.',
      'The **friction coefficient** [[s|μ]] (say “mu”) says how much. With μ = 0.5, each finger can carry half of its push.',
      'So each finger must push with 3.43 N or more: take 3.5 N. If the arm speeds up upwards, or if the can is wet, it needs more.',
    ],
    `FRICTION CARRIES THE CAN (3 min)
This continues A4.7. There we found: push of each finger = mass times (gravity + acceleration), divided by 2 times μ.

THE NUMBERS: 0.350 kg times 9.81 = 3.43 N. Two fingers share it, 1.72 N each. With μ = 0.5 each finger must push with 1.72 / 0.5, a little more than 3.43 N. A force that is needed is always rounded UP, here to 3.5 N; a force that is allowed is rounded down.
SPEEDING UP: F = m (g + a) / (2 μ). With a = 5 metres per second squared upwards it is 5.2 N. A high speed that does not change needs no extra force; speeding up does. WET: with μ = 0.2 and the same a it is 13 N.

HOW MUCH IS SAFE? One chooses a reserve, often a factor of 2 or more, because friction is the least known number in this lecture. Water, dust, fat and age change it. But a soft can must not be crushed either.

Ask: “Does a larger rubber pad give more friction?” In our simple rule: no, the area does not appear. For soft rubber it is more complicated. D1.G13 shows what an area is good for: it resists twisting.

Robots that feel the slip and then press harder come in A4.G18.`,
  );
  await D.fit(s, A + 'D1_part2_topic2_can.png', 5.7, 1.35, 7.03, 3.74, 'A can between two fingers. Each finger pushes with 3.5 N, friction holds with 1.7 N on each side, the weight pulls down with 3.43 N');
  formula(s, 'D1_part2_new_hold', '[[a|F]]  push of each finger\n[[g|m g]]  weight of the can\n[[s|μ]]  friction', 5.7, 5.25, 7.03, 1.35, { fs: 22, split: 4.75, size: 14.5 });

  s = D.slide(
    'Text left',
    'Press straight, or the finger slips',
    [
      'Put a finger on the table and press. Now lean it more and more. At some angle it slips.',
      'Friction is at most μ times the push **into** the surface. When the finger leans, more of the push goes **along** the surface.',
      'All directions that hold form a cone, the **friction cone**. With μ = 0.5 it goes 27° to each side, with μ = 0.2 only 11°.',
    ],
    `THE FRICTION CONE (4 min)
The animation shows the same finger on two surfaces. On the left it holds up to 27 degrees, on the right only up to 11.

Demonstration, please do it with the class: finger on the table, press, lean slowly. Everybody can feel the moment when it slips. Then press twice as hard and do it again.

ON A CALCULATOR: type μ, then the key for the inverse of tan (written tan⁻¹ or atan), with the calculator set to degrees.

SCHOOL MATHEMATICS: the push F at the angle a has a part into the surface, F times cos a, and a part along it, F times sin a. It slips when sin a is larger than μ times cos a. This is the same as tan a larger than μ.

A5.5 uses the same angle for a box that slides down a ramp.

VALUES: 0.1 gives 6 degrees, 0.3 gives 17, 0.5 gives 27, 0.7 gives 35. Which value belongs to which pair of materials must be measured. The names in the animation (rubber on wood, metal on wet metal) are examples.`,
  );
  await D.fit(s, G + 'D1_part2_slide06_topic2_cone.gif', 5.7, 1.35, 7.03, 3.3, 'Animation: a finger leans to both sides on two surfaces. It slips as soon as the push leaves the friction cone');
  formula(s, 'D1_part2_new_cone', '[[a|α]]  the largest angle\n**tan⁻¹**  inverse tangent, a key on the calculator', 5.7, 4.95, 7.03, 1.35, { fs: 22, split: 4.25, size: 14.5 });

  s = D.slide(
    'Text left',
    'Outside the cone, force does not help',
    [
      'A finger pushes with 20 N on a sloping side. We split the push into two parts: into the surface and along it.',
      '**20° crooked:** 6.8 N go along the surface. Friction can take 9.4 N. It holds.',
      '**30° crooked:** 10.0 N go along the surface. Friction can take 8.7 N. It slips.',
      'Now push twice as hard. All four numbers double. At 30° the finger **still slips**.',
    ],
    `PRESSING HARDER (3 min)
THE CALCULATION for μ = 0.5:
20 degrees: along 20 times sin 20 = 6.8 N; into the surface 20 times cos 20 = 18.8 N; friction at most half of it, 9.4 N.
30 degrees: along 10.0 N; into the surface 17.3 N; friction at most 8.7 N.

Both sides of the comparison grow with the push. So the push cancels, and only the angle and μ remain.

BE CAREFUL WITH THE OPPOSITE SENTENCE. Inside the cone, a harder push does help: it leaves more friction for the weight. At 20 degrees and 20 N, friction has a reserve of 2.6 N in the direction of the slope; at 40 N it is 5.1 N. In the exercise a slice of cake shows both cases.

SAFETY: fingers of a gripper can push with 20 to 235 N (A4.7). They can crush the thing, and they can crush your finger. Nobody holds a hand between the fingers of a gripper that has power, not even with a small force.`,
  );
  await fig(s, A + 'D1_part2_topic2_push.png', 'A push of 20 N on a slope of 20 degrees: 6.8 N along the surface, friction up to 9.4 N, holds. On a slope of 30 degrees: 10.0 N against 8.7 N, slips', {
    key: 'Outside the cone, change the **direction** of the push, not its strength.',
    src: 'Own calculation, friction 0.5',
  });

  s = D.slide(
    'Text left',
    'Two fingers, two cones',
    [
      'Draw a line from one finger to the other. Along this line the two pushes meet.',
      'If the line lies **inside both cones**, the pushes can cancel each other, and no finger slips. This is an **antipodal grasp**: two points opposite each other.',
      'The rule needs the shape and the friction. It does not need the name of the thing.',
      'On this shape, a finger that presses straight finds a good partner at 62% of all places.',
    ],
    `THE LINE BETWEEN THE FINGERS (3 min)
The animation walks one finger around the outline. This finger always presses straight. The second one stands where the line comes out on the other side. The outline becomes green where the second finger is also inside its cone.

THE FORMULA: beta 1 and beta 2 say how crooked the two fingers press. Both must be smaller than the cone angle alpha.

62% is for μ = 0.5 and for a first finger that presses straight. If the first finger may also be crooked, 95% of the places have some partner. But of two places chosen at random, only 10% work. So one has to search.

WHAT THE RULE DOES NOT SAY: how hard to push. The weight still needs enough force (the slide with the can).

The word antipodal comes from the poles of the earth: north and south pole are antipodes.

Ask: “Where are the good places on a ball?” Everywhere: each point has a partner exactly opposite. “And on an egg?” Mostly at the two ends and around the belly.`,
  );
  await D.fit(s, G + 'D1_part2_topic2_line.gif', 5.7, 1.35, 7.03, 3.9, 'Animation: two fingers walk around a flat shape. The outline becomes green where the line between the fingers lies inside both friction cones');
  D.card(s, 5.7, 5.3, 7.03, 1.25);
  D.eq(s, 'D1_part2_eq_anti', 5.9, 5.32, { fs: 25, w: 6.6, h: 0.72 });
  D.txt(s, '[[a|β]]  how crooked each finger presses     [[t|α]]  angle of the friction cone', { x: 5.9, y: 6.05, w: 6.6, h: 0.4, fontSize: 15, align: 'center' });
  src(s, 'Rule for two soft fingers: ' + cites('nguyen1988') + '. Own calculation, friction 0.5', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Which of these four hold? Predict first',
    [
      'You look from above. The dashed line connects the two fingers. The friction is 0.5, so each cone goes 27° to each side.',
      'For each finger: which direction is straight into the surface? How far is the dashed line from it?',
      'Write down for A, B, C and D: **holds** or **slips**.',
    ],
    `PREDICT FIRST (2 min)
One minute alone, one minute with the neighbour. Do not show the next slide before everybody has written four words.

A hint for those who do not know how to begin: draw a short line at a right angle to the surface, at the place of the finger. Then compare it with the dashed line.

D is the difficult one. The fingers are exactly opposite each other, but they are not at the middle of the can.`,
  );
  await fig(s, A + 'D1_part2_topic2_ask.png', 'Four grasps from above: A a can across its middle, B a book at a corner, C a slice of cake, D a can beside its middle', { key: 'Holds or slips?', src: '' });

  s = D.slide(
    'Text left',
    'Two hold, two slip',
    [
      '**A** presses straight on both sides.',
      '**B** is 66° crooked at one finger. The corner of the book escapes.',
      '**C** is 18° crooked, because the sides of the cake are not parallel. This is inside the cone of 27°, so it holds. With a friction of 0.3 the cone has only 17°, and the cake is lost.',
      '**D** is 40° crooked. The can is pushed out to the side.',
    ],
    `THE ANSWERS (2 min)
The numbers are for the worse one of the two fingers.

D surprises many students: “opposite each other” is not enough. The surface must also face the finger. On a can both fingers press exactly straight only on a line through the middle. The line may pass a little beside the middle, as long as it stays inside both cones: for this can (radius 33 mm, friction 0.5) up to 14.7 mm. D passes 21 mm beside it.

C: the tip of the slice has 36 degrees, so each side is 18 degrees crooked. No straight grasp across the slice can be better than this. The friction decides whether the cake can be held at all.

Ask: “What can you change if a thing has no good place for two fingers?” A finger with more friction, a finger with a different shape, a third finger, or a suction cup.`,
  );
  await fig(s, A + 'D1_part2_topic2_answer.png', 'The same four grasps with friction cones. A: 0 degrees, holds. B: 66 degrees, slips. C: 18 degrees, holds. D: 40 degrees, slips', {
    key: 'Opposite is not enough. The surface must **face** the finger.',
    src: 'Own calculation, friction 0.5',
  });

  s = D.slide(
    'Text left',
    'The number of fingers does not decide',
    [
      'All four pictures show the same box. In each row, both hands have the **same number** of fingers.',
      'On the left, the fingers can answer every push. On the right, they cannot: the box can move away in the direction of the arrow.',
      'A third finger on the same side does not help. **Where** the fingers are, and how much friction they have, is more important than how many there are.',
    ],
    `SAME NUMBER, DIFFERENT RESULT (3 min)
Ask before you explain: “Two fingers, two fingers. Why does one hand hold the box and the other not?”

TOP RIGHT: both fingers push to the left and up. Nothing pushes to the right or down. So the box leaves to the upper left.
BOTTOM RIGHT: three fingers, all push down. The box leaves at the bottom.

A FAMOUS RESULT says how many contacts CAN be enough if they are placed well. In the plane: four without friction, two with friction. It does not say that two contacts always hold the thing.

THE FULL LIST of what decides: the places, the directions of the surfaces, the friction, the kind of contact (next slide), and how hard the motors can push.

D1.G11 has the test as a calculation, and a table with six hands.`,
  );
  await fig(s, A + 'D1_part2_topic2_count.png', 'Four hands on the same box. Two opposite fingers hold it, two fingers at one corner do not. Two fingers above and one below hold it, three fingers above do not', {
    key: 'Same number of fingers, different result.',
    src: 'Own calculation, friction 0.5',
  });
  D.deeper(s, 'D1.G11', 'Force closure');

  s = D.slide(
    'Text top',
    'Hard point, soft pad, suction cup',
    ['Not every contact can do the same. Look at the arrows: what can each contact do to the thing below it?'],
    `THREE KINDS OF CONTACT (3 min)
HARD POINT: it can press, and friction holds a little to the side. Two hard points on a book: the book swings around the line between them, like a door on its hinges.
SOFT PAD: it touches with an area. The area also resists twisting. This is why two rubber pads can hold a book level.
SUCTION CUP: the air outside presses the thing against the cup. So the cup can also pull, and one contact can be enough. It needs a smooth and tight surface.

Demonstration: hold a book with two pen tips, then with two finger tips. With the pens it swings.

A4.7 has the numbers for a cup: 40 mm across and 0.6 bar less pressure give 75 N.

LIMITS: “can hold against twisting” does not mean “against every twist”. The next slides show how small the limit is.`,
  );
  await D.fit(s, A + 'D1_part2_topic2_contacts.png', 0.6, 2.0, 12.13, 3.65, 'Three contacts on wood. A hard point presses and holds to the side. A soft pad also holds against twisting. A suction cup can also pull');
  D.txt(s, '**Try it:** hold a book with the tips of two pens. It swings like a door. Now take two finger tips: the soft skin touches with an area, and the area stops the swinging.', { x: 0.6, y: 5.85, w: 12.1, h: 0.8, fontSize: 18 });
  D.deeper(s, 'D1.G13', 'Three contacts');

  s = D.slide(
    'Text left',
    'Held against every push, up to a limit',
    [
      'A grasp has **force closure** if the fingers can answer a push from **every** direction, and also every twist.',
      'One asks for it when pushes may come from anywhere. The test looks only at places, directions and friction.',
      'So a grasp can pass this test and still lose the thing. Four questions stay open.',
    ],
    `FORCE CLOSURE (3 min)
The word appears in almost every text about grasping. In German it is “Kraftschluss”. In simple words: whatever pushes at the thing, the fingers can find forces that cancel it.

FOR TWO SOFT FINGERS the test is the line rule that we already have: the line between the fingers lies inside both cones.

IS IT ALWAYS NEEDED? No. Two hard points can lift a can: they carry the weight, although the can may swing around the line between them. For one known job it is enough that the fingers can answer the forces of this job. Force closure is the stronger demand: every push and every twist.

WHAT IT DOES NOT SAY is on the right. The weight and the error of the hand are the next slides. “How strong?” has its own number, the quality of a grasp (D1.G12).

A frequent mistake in reports: “The grasp has force closure, so the thing cannot fall.” It can: the fingers may be too weak, the friction may be smaller than assumed, or the hand arrives beside the plan.`,
  );
  rows(
    s,
    [
      ['Every direction?', 'yes, this is what the test checks', X.OK],
      ['How strong?', 'a weak hand passes the test too', X.A],
      ['How heavy?', 'the weight and its lever are not in it', X.A],
      ['How exact?', 'an error of the place is not in it', X.A],
      ['How soft?', 'an egg passes the test and breaks', X.A],
    ],
    5.7,
    1.4,
    7.03,
    0.84,
    0.16,
    2.5,
    { f1: 18, f2: 17 },
  );
  src(s, 'Overview: ' + cites('prattichizzo2016'), 5.7, 6.5, 7.03);
  D.deeper(s, 'D1.G12', 'One number');

  s = D.slide(
    'Text left',
    'Find the heavy middle',
    [
      'The same hammer, twice. Both hands press straight with 15 N.',
      'On the left the fingers are far out on the handle. The head sinks by 51°. On the right they are near the steel head, and the hammer stays level.',
      'The weight pulls at the **heavy middle**, the point where the hammer would balance on one finger (its **centre of mass**).',
      'Take a thing as near to its heavy middle as you can.',
    ],
    `THE HEAVY MIDDLE (3 min)
This is a recording from the exercise of this week, with simulated contact in Webots.

Demonstration: hold your bag at one end with two fingers. Then walk with the fingers to the middle. At some point it hangs level: you have found the heavy middle without a calculation.

HOW DOES A ROBOT FIND IT? The first guess is the middle of the visible shape. For the hammer this guess is wrong, because steel is much heavier than wood. Then the robot can lift the thing a few millimetres and watch: does it tilt? A force sensor in the wrist (A3.7) also shows the twist. If it tilts, put it down and take it further to that side.

SAFETY: a thing that turns in the hand can fall, and everything that the hand holds can fall when the power goes off. Nobody stands or reaches under a robot hand, also in a small laboratory. The test lift of a few millimetres is made low above the table, with nobody's hand below it.`,
  );
  await fig(s, G + 'D1_part2_slide09_topic2_hammer.gif', 'Recording: a hammer that is held 102 mm from its heavy middle turns down. Held 13 mm from it, it stays level', {
    key: 'Same hammer, same force. Only the place is different.',
    src: 'Exercise D1_2_hold_it in Webots R2027a, friction 0.5',
  });

  s = D.slide(
    'Text left',
    'A long arm twists more',
    [
      'The weight of the hammer is 6.9 N. The distance to the fingers works like a **lever**.',
      'Weight times distance is the **twist** (a torque, A2.4). Far out on the handle it is 0.70 Nm, near the head 0.09 Nm.',
      'Two rubber pads of 12 × 30 mm that press with 15 N can hold at most about 0.13 Nm.',
      'So near the head it is enough. Far out on the handle the twist is more than five times too large.',
    ],
    `THE TWIST IN NUMBERS (3 min)
THE HAMMER has 0.7 kg, so 6.9 N. Times 0.102 m = 0.70 Nm. Times 0.013 m = 0.09 Nm.

THE PADS: friction acts at every point of the pad. Points far from the middle of the pad have a longer lever. The mean distance of a point from the middle of our pad is 8.5 mm. Two pads: 2 times 0.5 times 15 N times 0.0085 m = 0.127 Nm, about 0.13. This assumes that the pressure is the same everywhere on the pad, and that the pads do nothing else. While they also carry the weight of the hammer, about 0.11 Nm are left (D1.G13).

HOW MUCH FORCE WOULD HOLD IT FAR OUT, 102 mm from the heavy middle? About 83 N with this rule. At the very end of the handle, 172 mm from the heavy middle, it would be about 140 N. In our Webots exercise 60 N are enough, because the simulated contact sits in the corners of the pad, where the lever is longest. This is a property of the simulation, not of rubber.

Ask: “Which is better, press five times harder or move the fingers?” Moving the fingers costs nothing and does not crush anything.`,
  );
  await fig(s, A + 'D1_part2_topic2_twist.png', 'The hammer held at two places. 102 mm from the heavy middle the weight twists with 0.70 Nm, two pads hold about 0.13 Nm, the head sinks. At 13 mm it is 0.09 Nm and the hammer stays level', { src: 'Own calculation: friction 0.5, even pressure on the pads' });
  D.card(s, 5.7, 5.25, 7.03, 1.15);
  D.eq(s, 'D1_part2_new_twist', 5.85, 5.27, { fs: 21, w: 6.7, h: 0.62 });
  D.txt(s, '[[a|M]]  twist     [[g|m g]]  weight     [[t|ℓ]]  distance from the fingers to the heavy middle', { x: 5.85, y: 5.9, w: 6.7, h: 0.4, fontSize: 14.5, align: 'center' });
  D.deeper(s, 'D1.G13', 'How much can a pad hold');

  s = D.slide(
    'Text left',
    'The hand arrives beside the plan',
    [
      'An angle iron, seen from above. Both grasps press almost straight, and both are near the heavy middle (black dot).',
      'From the middle of the finger to the next corner it is 8 mm at **A** and 21 mm at **B**.',
      'Each finger is 12 mm wide, 6 mm to each side. Now the hand arrives 7 mm further down than planned, the usual error from part 1.',
      '**Predict:** what happens at A, and what happens at B?',
    ],
    `PREDICT FIRST (2 min)
Let the students draw the fingers again, 7 mm lower. The scale: the arm of the angle iron is 30 mm wide.

THE FREE SPACE: at A it is 8 - 6 = 2 mm between the edge of the finger and the corner, at B 21 - 6 = 15 mm.

Ask also: “And if the hand arrives 7 mm further up?” Then A works too: the finger moves away from the corner. A robot does not know the direction of its error, so it needs room on both sides.

If one looks only at the angle and at the heavy middle, A is the better grasp: its arm is 2 mm, the arm of B is 16 mm. So a program with these two marks chooses A. This is the grasp that the program of the exercise finds with these two marks.`,
  );
  await fig(s, A + 'D1_part2_topic2_room.png', 'Two planned grasps on an angle iron. A: 1 degree crooked, arm 2 mm, next corner 8 mm away. B: 1 degree crooked, arm 16 mm, next corner 21 mm away', { key: 'Which grasp survives an error of 7 mm?', src: '' });

  s = D.slide(
    'Text left',
    'One finger lands on the iron',
    [
      'At **A** only 2 mm were free beside the finger. Now it comes down on the metal. The hand stops, or it damages something.',
      'At **B**, both fingers still find free space, and the grasp works.',
      'A was better on paper. B is better in a world with errors.',
      'So a good mark needs a third number: the **room**, the distance to the next corner.',
    ],
    `THE ANSWER (2 min)
WHAT A REAL ROBOT DOES WHEN A FINGER LANDS ON METAL: many arms notice the force and stop. A soft wrist or impedance control (B2.3) makes the hit weaker. Then the robot opens, moves away and looks again.

SAFETY: a finger that comes down on a thing presses with the force of the whole arm, not with the force of the gripper. This is much more. When grasps are tested, nobody is within reach of the arm. If a finger is stuck on the thing, do not pull at it: before anybody touches the arm, arm down on a support, power disconnected, checked (A5.7).

Ask: “Is more room always better?” Up to a point. Beyond two or three times the usual error it does not help any more. This is why the exercise counts at most 20 mm.`,
  );
  await fig(s, A + 'D1_part2_topic2_room_answer.png', 'The same two grasps, 7 mm lower than planned. At A a finger lands on the iron. At B both fingers find room', {
    key: 'A good grasp also works **a little beside** the plan.',
    src: 'Own calculation with the shape of the exercise',
  });

  s = D.slide(
    'Text left',
    'Leave room for the error',
    [
      'We tested this on the six things of the exercise, with 60 sets of random guesses for each thing.',
      'One program gave marks for the angle and the heavy middle. The other one **also for the room**.',
      'Without errors, both work. With an error of 7 mm, the grasp of the first program still works in 85% of the tries, the grasp of the second one in 96%.',
      'A test without errors cannot show this difference.',
    ],
    `ROBUST GRASPS (3 min)
THE EXPERIMENT: for each thing, 60 different sets of 400 random grasps. Each program takes its best grasp. Then the hand arrives with a random error to the side. The horizontal axis is the typical size of the error (standard deviation: about two of three errors are smaller). A grasp still works if the open fingers find free space (with a reserve of 3 mm on the inner side) and both fingers press inside their cones (friction 0.5). Falling later is not counted here.

THE SPREAD over the 60 sets, at 7 mm: 82 to 88% for the first program, 96 to 97% for the second (the middle 80% of the sets).

THE THINGS ARE DIFFERENT, at 7 mm, first program: book 100%, puck 98, hammer 65, angle iron 58, cake 89, nut 99. With the mark for room the hammer rises to 96 and the angle iron to 97. The cake stays at 89: there the mark for room does not help. The sides lean, and the corners are far away, so both programs take the same grasp. Among its 400 guesses in the exercise there is a better one, with 97%, but its arm is 27 mm, and both programs refuse it because of this.

THE GENERAL IDEA: do not look for the highest peak, look for a wide hill. Students of machine learning know the same idea for minima.

D1.G14 does it better: test every candidate with many random errors, and take the best average.`,
  );
  {
    const r = M.robust;
    lines(s, r.errors, [['marks for angle and middle', r.mid.mean.map((v) => +(100 * v).toFixed(1)), 'a'], ['also marks for room', r.room.mean.map((v) => +(100 * v).toFixed(1)), 's']], 5.7, 1.35, 7.03, 3.85, {
      title: 'Grasps that still work, percent of the tries', xt: 'Typical error of the hand to the side (mm)', xu: 2, xf: '0', x0: 0, x1: 12, lo: 60, hi: 100, unit: 10,
      alt: 'Line chart: with growing error the program without marks for room falls to 76 percent at 12 mm, the program with marks for room to 86 percent',
    });
    big(s, 5.7, 5.3, 3.43, p0(r.mid.mean[7]) + '%', 'error 7 mm, no mark for room', X.A, 1.2);
    big(s, 9.3, 5.3, 3.43, p0(r.room.mean[7]) + '%', 'error 7 mm, with a mark for room', X.S, 1.2);
  }
  src(s, '“Works”: the open fingers find free space, both press inside their cones. Own calculation, 60 sets of guesses', 5.7, 6.6, 7.03);
  D.deeper(s, 'D1.G14', 'Forgiving grasps');

  s = D.slide(
    'Text top',
    'Back to the cup: where to hold it?',
    ['We moved 689 good grasps on the cup by random errors, typically 7 mm long. How often do they still pass the same test?'],
    `THE CUP (3 min)
Ask first: “Which of the three places forgives most?” Let the class vote.

WHAT WE DID: 170 grasps around the body, 475 at the rim (across the wall, in the upper third of the cup), 44 at the handle. Each of them passes a test without an error. Then we moved the hand 200 times by a random error in the plane of the table and tested again.

THE TEST has two parts. The open hand, with two fingers of 22 x 9 mm and a palm, must find free space. And the line between the middles of the two pads must meet the cup inside both cones (friction 0.5).

WHAT THE TEST DOES NOT SEE: the width of the pads while they close. A flat pad touches the hollow inner wall first with an edge, not with its middle. Then a light cup moves or turns a little. With a stricter rule (stiff pads, the cup does not move, the first touch must be inside the cone) only 139 of the 475 rim grasps work at all, and 53% of their tries survive the error. Body: 163 of 170, and 40%. Handle: only 20 of 44, and 83%. So the space at the rim is a fact, but the percentages belong to the rule. Only a test with a moving cup can decide (D1.3).

THE ERROR: 7 mm is the typical length of the whole error (root mean square), 5 mm in x and 5 mm in y. This is the 7 mm of part 1. On the slide before, the hand was moved 7 mm in the one direction that matters there, along the surface. So the two tests are not the same, and their percentages must not be compared.

WHY THE RIM WINS HERE: the wall is only about 4 mm thick and the hand opens 85 mm. So there are about 40 mm of space on each side. Around the body only 2.5 to 12.5 mm are left on each side, because the cup is 60 to 80 mm wide.

WHY THE HANDLE LOSES HERE: the hole of the ring is small, and the finger must hit it.

THE NUMBERS ARE AVERAGES. The best tenth of the grasps reach 63% at the body, 100% at the rim and 76% at the handle, on average.

This is a statement about finding the place. Whether the grasp is good for the job is another question: fingers inside a cup are not wanted before drinking.`,
  );
  await D.fit(s, A + 'D1_part2_topic2_cup.jpg', 1.4, 1.95, 10.53, 3.56, 'Three pictures of the red cup with grasps as small forks. Around the body and at the handle they are yellow and orange, at the rim mostly green');
  [
    ['Around the body', p0(M.cup.body.mean[2]) + '%', 'little space beside the cup', 'B87503'],
    ['At the rim', p0(M.cup.rim.mean[2]) + '%', 'thin wall, much space', X.OK],
    ['At the handle', p0(M.cup.handle.mean[2]) + '%', 'the finger must hit a small hole', X.A],
  ].forEach((r, i) => {
    const x = 1.4 + i * 3.564;
    D.txt(s, `${r[0]}: ${r[1]}`, { x, y: 5.55, w: 3.4, h: 0.42, fontSize: 20, bold: true, align: 'center', color: r[3] });
    D.txt(s, r[2], { x, y: 5.97, w: 3.4, h: 0.35, fontSize: 15.5, align: 'center' });
  });
  src(s, 'Own calculation, friction 0.5, 200 errors for each grasp. Tested: free space for the open hand, and the line between the middles of the pads. Not tested: their width');

  s = D.slide(
    'Text left',
    'Guess, mark, choose the best',
    [
      'There is no formula that gives the best grasp of a hammer. But there is a short program:',
      '- **Guess** a few hundred grasps',
      '- **Throw away** those where a finger hits something',
      '- **Give marks** to the rest',
      '- **Take** the best one',
      'It is the same idea as RANSAC in part 1: a guess costs little, and a mark is quickly given.',
    ],
    `SAMPLE AND SCORE (3 min)
Three things from the exercise. Each thin line is one guess: the line between two fingers. Green is good, orange is bad. In the end the winner remains. The marks count angle, arm and room, with the rule of the next slide.

Look at the slice of cake: because its sides are not parallel, no grasp across it is better than 18 degrees on both sides. The winner has 21 degrees at its worse finger, because it is nearer to the heavy middle.

WHAT THE PROGRAM IS TOLD: the outline and the heavy middle. The middle of the outline alone would be 40 mm wrong for this hammer, because steel is heavier than wood.

THE COST: a short program in Python needs a few milliseconds for 400 guesses.

GRASPS IN SPACE work in the same way, with the points of a point cloud and their normals (D1.G2) instead of an outline. A classic free program is GPD.

Ask: “What do we do if the arm cannot reach the winner?” Take the second one. So keep the whole list, not only the best grasp.`,
  );
  await fig(s, G + 'D1_part2_slide11_topic2_sample.gif', 'Animation: random grasps on a hammer, an angle iron and a slice of cake appear one after the other, and the best one remains', {
    key: 'The program needs the outline and a guess of the heavy middle. It does not need the name of the thing.',
    src: 'Own simulation, 400 guesses, marks as on the next slide. For point clouds: ' + cites('tenpas2017'),
  });

  s = D.slide(
    'Text left',
    'Give the marks by hand',
    [
      'Three guesses for the hammer. The rule for the mark:',
      '**mark = − crooked − arm + 2 × room**\n(room counts up to 20 mm)',
      '**A:**  0 − 102 + 2 × 20 = **−62**',
      '**B:**  0 − 13 + 2 × 13 = **13**',
      '**C:**  −1 − 19 + 2 × 18 = **16**',
      'C wins, although B has the smaller angle and the shorter arm. C leaves more room.',
    ],
    `MARKS BY HAND (3 min)
Let the students calculate A, B and C before you read the results. They need only the table in the picture.

A is far out on the handle: a huge arm, but much room.
B is close to the head: a short arm, but the next corner is only 13 mm away.
C is 5 mm further away from the head.

WHERE DOES THE FACTOR 2 COME FROM? We chose it. One degree, one millimetre of arm and half a millimetre of room cost the same. This is a decision, not a law of nature. In the exercise you change these numbers and see what happens.

AN OPEN QUESTION for the next topic: who finds good numbers, if there are not three things but three thousand?`,
  );
  await fig(s, A + 'D1_part2_topic2_marks.png', 'Three guesses on the hammer. A: 0 degrees, arm 102 mm, room 70 mm. B: 0 degrees, arm 13, room 13. C: 1 degree, arm 19, room 18', {
    key: 'The numbers in the rule are **our decision**. Other numbers give another winner.',
    src: 'Three of the 400 guesses of the exercise, rounded',
  });

  s = D.slide(
    'Text left',
    'The same marks as a program',
    [
      '**best** keeps the best grasp so far, **most** its mark. We start with a very bad mark, so that the first grasp can win.',
      'The loop looks at one guess after the other. If a finger would hit something, **continue** goes to the next guess.',
      'The line with **mark** is the only place where the program says what a good grasp is. In the exercise you choose its numbers.',
    ],
    `THE PROGRAM (4 min)
Read it aloud, line by line. Everything that is hard is inside two functions: random_grasps makes the guesses from the points, hits_something checks the space for the fingers.

IF NO GRASP IS LEFT, best is still None. The last two lines handle this: the robot reports it instead of driving to a wrong place. Forgetting this case is a frequent mistake.

IN THE EXERCISE Python's max does the same in one line: best = max(candidates, key=score, default=None). The word default is needed: without it, max stops the program with an error when the list is empty.

WHAT THE PROGRAM KNOWS: the exact outline, the friction and the heavy middle. A robot has to measure or guess all three. This is why it lifts carefully and checks.

LINK TO AI: this is a search with a hand-made score. In D1.3 we replace the line with the mark by a network, and leave the rest as it is.`,
  );
  D.code(
    s,
    `best, most = None, -1e9

for g in random_grasps(points, 400):
    if hits_something(g):
        continue
    mark = -g.angle - g.arm + 2 * min(g.room, 20)
    if mark > most:
        best, most = g, mark

if best is None:
    print("no good place for two fingers")
else:
    hand.go_to(best)`,
    5.7,
    1.35,
    7.03,
    3.9,
    16,
  );
  D.card(s, 5.7, 5.45, 7.03, 1.0);
  D.txt(s, 'angle in degrees, arm and room in millimetres. **min(g.room, 20)**: more than 20 mm of room gives no extra marks.', { x: 5.95, y: 5.45, w: 6.55, h: 1.0, fontSize: 16.5, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Four questions for every grasp',
    null,
    `SUMMARY OF D1.2 (2 min)
Take one thing from your bag, for example a pair of glasses, and answer the four questions together with the class.

1. ANGLE: the line between the fingers lies inside both cones.
2. ARM: the shorter it is, the less force you need.
3. ROOM: between the EDGE of the finger and the next corner at least as much as the usual error, better two or three times as much. Our marks count from the MIDDLE of the finger. A finger is 12 mm wide, so from its middle it is at least 6 + 7 = 13 mm.
4. FORCE: enough for the weight and for the acceleration of the arm, with a reserve, but not so much that the thing breaks. This is A4.7.

BREAK: here is a good place for a break.`,
  );
  [
    ['1', 'Do both fingers press straight?', 'Angle smaller than the friction cone', X.A],
    ['2', 'Is the heavy middle near?', 'Short arm, small twist', X.T],
    ['3', 'Is there room for an error?', 'From the edge of the finger to the next corner: more than the usual 7 mm', X.S],
    ['4', 'Is the force right?', 'Enough for the weight, not too much for the thing', X.OK],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.28;
    D.card(s, 0.6, y, 12.13, 1.12);
    D.dot(s, 0.85, y + 0.21, 0.7, r[3], r[0], { fs: 22 });
    D.txt(s, r[1], { x: 1.85, y: y + 0.14, w: 10.6, h: 0.44, fontSize: 21, bold: true });
    D.txt(s, r[2], { x: 1.85, y: y + 0.6, w: 10.6, h: 0.38, fontSize: 17, color: X.G });
  });
};
