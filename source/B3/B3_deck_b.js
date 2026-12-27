// Lecture B3, second part of the main slides: B3.3 to B3.6, exercise, wrap-up. Loaded by B3_deck.js.
module.exports = async (H) => {
  const { D, pres, X, A, G, S, W, src, cap, opener, N, R, mean, AMB, key, choose, curve, secs, side } = H;
  let s;
  const worst = (k) => Math.max(...R[k].map((r) => r[5])).toFixed(0);           // largest side force in the worst of the ten sets (mean of 20 ms)

  // ═════════════════════════════ B3.3 (24 min)
  D.section('B3.3 Slip', 'B3.3');
  s = opener(
    'B3.3',
    'How does a hand notice that something slips?',
    ['A glass begins to slide in your fingers, and you press harder before you have thought about it. What did your skin feel?'],
    'About 24 minutes',
    `OPENER (1 min)
Hold a pen loosely with the point down. Let a neighbour pull at it slowly. Your fingers press harder by themselves.
A4.7 used this as a rule: press harder by a certain amount for every bit of slip. There the slip was known. Today we ask where this knowledge comes from.`,
  );
  await D.fit(s, G + 'B3_topic3_opener.gif', 7.0, 0.95, 5.7, 5.7, 'Animation: two robot fingers hold a thing that slowly slides down between them; the fingers close further and it stops');

  s = D.slide(
    'Text left',
    'The block turns the pin between the fingers',
    [
      'The hand presses the pin down and moves it sideways. The block pushes back at the tip, 50 mm below the fingers.',
      'This is a lever. A short push of 15 N at 50 mm makes a torque of **0.75 Nm**.',
      'Two flat pads that grip with 15 N can hold only 0.13 Nm against turning (D1.2).',
      'So the pin turns in the hand, and the program does not see it. The hand must grip much harder, use a groove, or **feel** the turning.',
    ],
    `A LEVER IN THE HAND (2 min)
Try it: hold a long pen near its upper end and push its tip sideways. It turns in your fingers with almost no force.
CALCULATE: 15 N × 0.05 m = 0.75 Nm. 15 N is an example of a short push, when the pin drops into the hole or gets caught at its rim. In the exercise the largest side force in a set of 20 pins is ${side('spiral')} N as the mean of ten sets, and ${worst('spiral')} N in the worst set.
WHILE THE PIN ONLY SLIDES over the block, the side force is about 3 N: 3 N × 0.05 m = 0.15 Nm. Even this is more than two flat pads can hold.
THE 0.13 Nm come from lecture D1.2 and D1.G13: two pads of 12 × 30 mm, 15 N of grip.
IS IT ENOUGH TO HOLD THE PIN LOWER? A lever of 10 mm still gives 0.15 Nm. And pads that already carry a side force have less left against turning: with 12 N along the pads only 0.08 of the 0.13 Nm remain (ellipse of D1.G13).
WHAT HANDS DO: grip lower AND harder, use a third finger, or use pads with a V-shaped groove. Our exercise assumes such a groove: there the pin does not turn in the fingers. We come back to this assumption at the end.`,
  );
  await H.fig(s, A + 'B3_topic3_turning_force.png', 'A pin held 50 mm above its tip. The block pushes with 15 newtons to the left at the tip. The torque of 0.75 newton metres turns the pin, two pads hold only 0.13', {
    key: 'Slip can be a **turning**, not only a sliding down.',
    src: 'Own calculation; 0.13 Nm from lecture D1',
  });
  D.deeper(s, 'B3.G21', 'Rolling a pencil');

  s = D.slide(
    'Title only',
    'Predict first: where does a soft pad let go?',
    null,
    `PREDICT (1 min)
Press your fingertip on the table and push it sideways, slowly, until it slides. Watch the skin, or do it on the glass of your phone and look from below.
Ask for the guess before you show the next slide. "Everywhere at once" is the most frequent answer.`,
  );
  D.txt(s, 'A soft round pad presses on a glass plate. You push it sideways, harder and harder, until it slides. Where does it slide **first**?', { x: 0.6, y: 1.4, w: 12.13, h: 0.9, fontSize: 20 });
  choose(s, [['A', 'In the middle, where it presses hardest'], ['B', 'At the edge, where it presses least'], ['C', 'Everywhere at the same moment']]);
  key(s, 'Try it: press a fingertip on glass, push sideways, and watch the skin.');

  s = D.slide(
    'Text left',
    'The edge gives way first',
    [
      'A round pad presses hard in the middle and gently at its edge. Where it presses gently, friction can hold only little.',
      'So a ring at the edge slides first, while the middle still sticks. This is called **incipient slip**: slip that is beginning.',
      'At half of the largest side force, 63% of the area still sticks. At 90% it is only 22%.',
      'During all this time the thing in the hand has hardly moved.',
    ],
    `THE RING (3 min)
The picture shows the pad from below, through a glass plate. Teal: sticks. Amber: slides already.
THE VALUES come from a formula for a round soft pad that is more than 70 years old (B3.G10): sticking share of the area = (1 − T)^(2/3), where T is the side force as a share of the largest possible one. 0.5^(2/3) = 0.63. 0.1^(2/3) = 0.22.
YOUR FINGERTIP is not a perfect ball, but the order is the same: edge first, middle last.
WHY IS IT GOOD NEWS? There is a time in which the slip has begun and the thing is still safe. A hand that can see the ring has a warning. In people, the nerves report such local slips at small parts of the skin (Johansson and Westling, 1987).`,
  );
  await H.fig(s, G + 'B3_topic3_edge_first.gif', 'Animation: a round pad seen through glass; the side force grows from 0 to 100 percent of what friction can hold, and the sticking teal area shrinks from the edge to the middle until the whole pad slides', {
    key: 'Between “safe” and “falls” there is a **warning**.',
    src: 'Own calculation for a round elastic pad. Local slip in people: ' + H.cites('johansson1987'),
  });
  D.deeper(s, 'B3.G10', 'The ring in a formula');

  s = D.slide(
    'Title only',
    'Why the warning matters: falling is fast',
    null,
    `FALLING (2 min)
CALCULATE: way = ½ × 9.81 × t². After 0.020 s: 2 mm. After 0.074 s: 27 mm.
74 ms is the time after which people in the experiment of Johansson and Westling (1987) pressed harder when a thing slipped a little (mean value; spread 9 ms). Our time to react by thinking and pressing a button is longer.
A glass that is really loose is 27 mm lower after this time. In most cases it does not fall freely, because the fingers still brake it.
A robot can be faster than 74 ms, but its measurement, its filter and its motor need time, too. A4.7 showed a gripper that failed with a delay of 20 ms for some things.
THE CONCLUSION: a hand that starts to react when the thing is already falling is late. It should react to the ring at the edge.`,
  );
  [['After 20 ms', '2 mm', 'a fast robot reacts', X.S], ['After 74 ms', '27 mm', 'people press harder', AMB], ['After 200 ms', '196 mm', 'nearly 20 cm lower', X.A]].forEach(([v, f, t, c], i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 2.15, 3.91, 2.7);
    D.txt(s, v, { x: x + 0.25, y: 2.3, w: 3.4, h: 0.4, fontSize: 18, bold: true });
    D.txt(s, f, { x: x + 0.25, y: 2.8, w: 3.4, h: 0.95, fontSize: 48, bold: true, color: c, valign: 'middle' });
    D.txt(s, t, { x: x + 0.25, y: 3.95, w: 3.4, h: 0.6, fontSize: 16, color: X.G });
  });
  D.txt(s, 'You let go of a glass. How far has it fallen after a short time, without any friction?', { x: 0.6, y: 1.4, w: 12.13, h: 0.5, fontSize: 20 });
  key(s, 'If the hand waits until the thing falls, it is too late. It has to notice the **beginning** of the slip.', 5.2, 1.0);
  src(s, 'Falling: ½ × 9.81 m/s² × time². 74 ms: ' + H.cites('johansson1987'));

  s = D.slide(
    'Text left',
    'Three signs that something begins to slip',
    [
      '**It trembles.** Small parts of the skin catch and jump back. A tiny vibration sensor in the finger feels it.',
      '**The pattern moves.** Dots inside a soft pad follow the thing. When the edge slips, the outer dots stay behind. A small camera behind the pad sees it.',
      '**The side force is high.** Compared with the grip, it comes near the limit of the friction. For this the hand has to know the friction.',
    ],
    `THREE SIGNS (3 min)
1 TREMBLING is stick-slip in small: hundreds of tiny jumps. Howe and Cutkosky (1989) put an acceleration sensor on the inner side of a rubber skin. In your phone there is the same kind of sensor. Weak point: the motors of the hand tremble, too.
2 THE PATTERN: the GelSight pads of A3.7. Dots are printed on the inside of the soft pad. If the thing sticks, all dots move with it. If the edge begins to slip, the outer dots move less than those in the middle. The picture shows what this camera sees: long arrows in the middle, short ones or none at the edge. Yuan and others (2015) showed that the beginning can be seen before the whole pad slides.
3 THE RATIO of side force and grip force: 2.4 N at 10 N of grip are 0.24. With a friction of 0.3 this is 80% of the limit. Weak point: the friction is different for each thing, and water or dust change it.
Good hands use more than one sign. Chen and others (2018) compare many designs.`,
  );
  await H.fig(s, A + 'B3_topic3_three_signs.png', 'Three signs. It trembles: a signal with a burst of fast shaking at the moment of slip. The pattern moves: dots in a pad, those in the middle have long arrows, those at the edge short ones or none. The side force is high: arrows that come near to the edge of the friction cone', {
    key: 'You hear it, you see it, or you calculate it.',
    src: H.cites('howe1989', 'yuan2015', 'chen2018'),
  });

  s = D.slide(
    'Title only',
    'How often is a robot right about a slip?',
    null,
    `A PUBLISHED TEST (2 min)
Siyuan Dong, Wenzhen Yuan and Edward Adelson let a gripper with an improved GelSight pad lift 37 everyday things. People watched whether a thing slipped, and compared this with what the pad reported.
116 times something slipped. The pad noticed 84%. 147 times the grip was good. The pad reported no slip in 79%, and gave a false alarm in the others.
52 further cases could not be decided clearly, not even by the people. They are not in these numbers. In 60% of them the pad reported no slip; right or wrong cannot be said there.
QUESTION: "Which of the two mistakes is worse?" It depends. For a glass: a slip that is not noticed. For a robot that packs 1,000 boxes: a false alarm in every fifth grip costs a lot of time.
The next slide shows that one mistake can be exchanged for the other.`,
  );
  H.big(s, 0.6, 1.5, 5.95, '84%', 'of 116 real slips were noticed', X.S, 1.7);
  H.big(s, 6.78, 1.5, 5.95, '79%', 'of 147 good grips were called good', X.S, 1.7);
  D.txt(
    s,
    [
      'A gripper with a soft camera pad (GelSight, lecture A3.7) lifted 37 everyday things: cups, tools, fruit.',
      'So one slip in six was **missed**, and one good grip in five gave a **false alarm**.',
      'These two mistakes belong together. If the hand is more careful, it misses less and gives more false alarms.',
    ],
    { x: 0.6, y: 3.45, w: 12.13, h: 2.1, fontSize: 19, paraSpaceAfter: 8 },
  );
  key(s, 'Which mistake is worse? That depends on what is in the hand.', 5.7, 0.8);
  src(s, H.cites('dong2017'));

  s = D.slide(
    'Text left',
    'Too many alarms, or too few',
    [
      'The signal of a finger has noise, like every sensor (A3.3).',
      'With a **low** limit the noise alone gives a false alarm every 7 seconds.',
      'With a **high** limit false alarms are rare, but a slip is above it in only half of the values.',
      'Better: a low limit, but **three times in a row**. One false alarm in 47 days, and 93% of the slips are found with their first three values.',
    ],
    `ALARM LIMITS (3 min)
THE SIGNAL is made by the computer: noise with a standard deviation of 1, 100 values per second. At 17 s a slip begins, and the signal is 5 units higher on average.
LOW LIMIT, 3 units: a single value of pure noise is above it in 0.13% of the cases. At 100 values per second this is one false alarm every 7.4 s. The picture shows one at 3 s.
HIGH LIMIT, 5 units: hardly any false alarm (one in ten hours). But a slip that lifts the signal by 5 units is above the limit only in half of the values. A slip that lasts is found with one of the next values, a short one can be missed.
THREE IN A ROW: 0.0013 × 0.0013 × 0.0013 is tiny. One false alarm in 47 days. For a slip of 5 units each value is above 3 with 97.7%, three in a row with 93%. The cost: 20 ms of waiting, the time from the first to the third value.
CONDITIONS: the noise has a bell curve, and the noise of the three values is independent. The vibration of a motor lasts longer than three values, and then the rule fails.
B2.4 used the same trick with a counter in the state machine.`,
  );
  await H.fig(s, A + 'B3_topic3_alarms.png', 'A noisy signal over 20 seconds with a limit line at 3 units. One value of noise crosses the line at 3 seconds, a false alarm. At 17 seconds a real slip lifts the signal far above the line', {
    key: 'Asking three times costs 20 ms and saves thousands of false alarms.',
    src: 'Own calculation: independent noise with a bell curve, 100 values per second, slip 5 times as large as the noise',
  });
  D.deeper(s, 'B3.G11', 'Choosing the limit');

  s = D.slide(
    'Title only',
    'What can a hand do when something slips?',
    null,
    `ANSWERS TO A SLIP (2 min)
Go through the rows and ask each time: "For which thing is this a bad idea?" Press harder: a strawberry, a paper cup. Move more slowly: does not help if the thing slips under its own weight. Put it down: not possible over a staircase.
PRESS HARDER is the reflex of A4.7. It needs an upper limit, otherwise the hand crushes what it wants to save.
MOVE MORE SLOWLY: friction has to carry the weight and the acceleration. In A4.7 the grip force was m (g + a) / (2 μ). Without acceleration the same grip has a reserve.
PUT IT DOWN AND GRIP AGAIN is slow and safe. We come back to it in B3.6 with numbers.
LET IT SLIP ON PURPOSE: people let a pen slide through their fingers to hold it further down. For robots this is a research topic (B3.G21).`,
  );
  D.table(
    s,
    [
      ['Answer', 'Good for', 'Careful'],
      ['Press harder', 'a small, sudden slip', 'needs an upper limit: soft things break'],
      ['Move more slowly', 'a slip while speeding up or turning', 'does not help if the weight alone is too much'],
      ['Support it from below', 'heavy and tall things', 'needs a second hand or a table'],
      ['Put it down, grip again', 'a bad first grip', 'costs seconds'],
      ['Let it slip on purpose', 'changing the grip', 'only with a good slip sensor'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [3.3, 4.2, 4.63], fs: 18, rowH: 0.7 },
  );
  key(s, 'Pressing harder is the fastest answer. It is not always the right one.', 5.95, 0.72);

  s = D.slide(
    'Text left wide',
    'People press a little more than they need',
    [
      'Lift a glass with dry fingers. Then wet your fingers with soap water and lift it again. You press harder, without thinking about it.',
      'Experiments show: when people lift a thing, grip force and lifting force rise **together**, and the grip stays a little above what the friction needs. For a slippery surface it is higher.',
      'If a small slip happens, the grip rises after 60 to 80 ms.',
      'With numb fingertips this balance is lost. It needs the feeling of the skin.',
    ],
    `A SMALL RESERVE (2 min)
THE SOURCE: Johansson and Westling (1984) let people lift a small thing between thumb and finger. Its surface was rougher or more slippery. The ratio of grip force and load was adapted to the surface already about 0.1 s after the first touch.
"Numb": in the experiment the fingers were made insensitive by a local anaesthetic. Please do not try this at home. Cold fingers in winter give an idea of it.
WHY NOT PRESS AS HARD AS POSSIBLE? It is tiring, it breaks things, and one feels less. Robots with strong grippers often do it, and therefore they cannot hold a raspberry.
CONNECTION to A4.7: START was the first gentle grip, GAIN × slip was the reflex. The measured human behaviour is the model for this rule.
THE CHART is drawn from the formula of A4.7 for 0.5 kg: grip = weight ÷ (2 × friction), and 30% more as an example of a reserve. It shows no measured data.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'Needed', labels: ['rough (0.8)', 'dry (0.5)', 'soapy (0.2)'], values: [3.1, 4.9, 12.3] }, { name: 'With a reserve of 30%', labels: ['rough (0.8)', 'dry (0.5)', 'soapy (0.2)'], values: [4.0, 6.4, 15.9] }], {
    x: 7.9, y: 1.35, w: 4.83, h: 4.6, barDir: 'col', barGapWidthPct: 45, chartColors: [X.G, X.A], ...D.chartFonts, catAxisLabelFontSize: 14, showValAxis: false, valAxisHidden: true, valGridLine: { style: 'none' }, showValue: true, dataLabelFontSize: 14, dataLabelFormatCode: '0.0',
    showLegend: true, legendPos: 'b', legendFontSize: 14, showTitle: true, title: 'Grip of each finger for 0.5 kg (N)', titleFontSize: 15, titleColor: X.INK, valAxisMinVal: 0, valAxisMaxVal: 18,
    altText: 'Bar chart: grip force needed for half a kilogram with three friction values, and 30 percent more: 3.1 and 4.0, 4.9 and 6.4, 12.3 and 15.9 newtons', objectName: 'Grip force and reserve',
  });
  src(s, 'Behaviour: ' + H.cites('johansson1984') + '. Chart: own example with the formula of lecture A4.7');

  s = D.slide(
    'Title only',
    'Some things you learn only by moving',
    null,
    `FEELING IS AN ACTION (3 min)
Pass a closed bag with some things around. Watch the hands, not the faces: they stroke, press, lift and follow edges. Lederman and Klatzky (1987) found that people choose the movement that fits the question. The table follows a free article that lists their results.
A CAMERA can answer some of these questions without touching. Weight, hardness, temperature and friction are not visible.
FOR ROBOTS the table is a list of small programs. "How heavy is it?" lift it by 1 cm and read the force. "Is the box full?" shake it. "Is it slippery?" press gently and push sideways until it slides.
OUR PIN: whether the hole is below the pin cannot be seen. The next two topics are such movements that ask a question.`,
  );
  D.table(
    s,
    [
      ['What you want to know', 'What a hand does', 'What a robot can do'],
      ['How rough is it?', 'strokes over it', 'slide a finger, measure the trembling'],
      ['How hard is it?', 'presses', 'press, compare force and movement'],
      ['How heavy is it?', 'lifts it without support', 'lift by 1 cm, read the force'],
      ['What shape has it?', 'follows the edge', 'slide along with a small, constant force'],
      ['Is it warm?', 'rests on it', 'touch with a temperature sensor'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [3.6, 3.8, 4.73], fs: 18, rowH: 0.7 },
  );
  key(s, 'Seeing waits for the light. Touch has to **do** something to learn something.', 5.95, 0.72);
  src(s, 'First two columns after Lederman and Klatzky (1987), as listed in ' + H.cites('carey2020'));

  // ═════════════════════════════ B3.4 (22 min)
  D.section('B3.4 Jamming', 'B3.4');
  s = opener(
    'B3.4',
    'Why does it get stuck?',
    ['The drawer is half open, and now it does not move. You pull harder, and it sits even tighter. What holds it?'],
    'About 22 minutes',
    `OPENER (1 min)
Ask who has a drawer at home that sticks. "What do you do?" The usual answers: pull at both sides, push it back a little, shake it, rub it with soap or a candle. All four are right, and at the end of the topic we know why.
In the animation one hand pulls at one side, and the drawer stops. Then both hands pull, and it opens.`,
  );
  await D.fit(s, G + 'B3_topic4_opener.gif', 7.0, 0.95, 5.7, 5.7, 'Animation: a drawer that is pulled at one side turns a little and gets stuck; pulled with both hands it opens');

  s = D.slide(
    'Text left',
    'Predict first: which drawer opens?',
    [
      'A drawer from above, 200 mm to the left and right of its middle line. We pull at the right knob, straight out.',
      '**A**: 300 mm of the drawer are still inside.',
      '**B**: 100 mm are still inside.',
      'The friction at the guides is 0.3.',
      'Which one moves, and which one sticks? Does it help to pull twice as hard?',
    ],
    `PREDICT (2 min)
Let the class vote. Then try it with a drawer in the room if there is one: pull it at one corner, first when it is almost closed, then when it is almost open.
The knob is 200 mm beside the middle line. This is called a in the formula of the next slide.`,
  );
  await H.fig(s, A + 'B3_topic4_drawer_question.png', 'Two drawers from above, both pulled at the right knob. A: 300 mm are still inside the guides. B: 100 mm are still inside', {
    key: 'Which one sticks: **A**, **B**, both or none?',
  });

  s = D.slide(
    'Text left',
    'Two contacts can hold each other',
    [
      'B sticks. The pull at one side turns the drawer a little, and it touches the guides at **two** places.',
      'The more you pull, the harder both places press, and the more friction they have. So pulling harder does not help.',
      'Whether it sticks depends on lengths only: how much is still inside (L), and how far beside the middle you pull (a).',
    ],
    `THE DRAWER (3 min)
DERIVATION for those who want it. The pull F at the distance a makes a torque F × a. Two contacts at the distance L take it: each presses with P = F × a / L. Friction at both: 2 × μ × P = 2 × μ × F × a / L. The drawer moves if F is larger than this: 1 > 2 μ a / L, so L > 2 μ a. The force F has disappeared: this is why pulling harder does not help.
NUMBERS: 2 × 0.3 × 200 mm = 120 mm. A has 300 mm inside and moves. B has 100 mm and sticks.
WHAT HELPS, read from the formula: pull in the middle (a = 0), less friction (soap, wax, rollers), or a longer guide.
The clamp of a carpenter uses the effect on purpose: its sliding arm is loaded on one side, and it holds by itself.
We leave out the weight of the drawer and assume that it does not bend.`,
  );
  D.img(s, A + 'B3_topic4_drawer_forces.png', 5.7, 1.35, 7.03, (7.03 * 680) / 1240, 'The drawer has turned a little. Two grey arrows press on it from the guides at the front left and at the back right, white arrows show the friction that holds it back');
  H.formula(s, 'B3_eq_drawer', ['[[a|L]]: length still inside. It sticks if this is true', 'μ: friction, a: distance of the pull from the middle'], 5.7, 5.3, 7.03, 1.2, { fs: 24, split: 2.5, size: 16 });

  s = D.slide(
    'Text left',
    'A crooked pin in a hole has the same problem',
    [
      'The pin sits 4° crooked in the hand. That is little: 5 mm on a length of 70 mm.',
      'It enters the hole and slides along **one** wall.',
      'About 10 mm deep, its upper side meets the other wall. Now it has **two** contacts, one on each side, as the drawer.',
      'In our simulation it stops there. The hole is 30 mm deep.',
    ],
    `TWO CONTACTS (2 min)
Take a long pencil and a narrow bottle or a ring. Put the pencil in crooked and push. You feel the second contact as a sudden stop.
The orange lines on the pin show 10, 20 and 30 mm.
WHY AT 10 mm? The pin has a play of 0.6 mm. If it leans by 4°, it wanders sideways by 0.7 mm for each 10 mm of depth. After a little less than 10 mm the play is used up. The next slide does this for all angles.
How does a pin become crooked? The hand gripped it a little crooked, the pin turned in the fingers (B3.3), or the arm is not exactly upright.`,
  );
  await H.fig(s, A + 'B3_topic4_two_contacts.png', 'Left: a crooked pin touches one wall of the hole and slides on. Right: 10 mm deep it touches both walls, the left one with its tip and the right one at the rim, and is stuck', {
    key: 'One contact guides the pin. **Two** contacts can hold it.',
    src: 'Own simulation in Webots: tilt 4°, stiff hand. 186 of 200 pins stopped at about 10 mm, 14 did not find the hole',
  });

  const deg = [1, 2, 3, 4, 5, 6];
  s = D.slide(
    'Text left',
    'The more crooked, the sooner it touches both walls',
    [
      'The play of 0.6 mm is soon used up. The depth of the second contact is roughly play ÷ tan(tilt).',
      '2° touches after 18 mm, 4° after 10 mm, 6° after 7 mm.',
      'With 1° the second contact would come at 35 mm. But the hole is only 30 mm deep, so this pin reaches the bottom.',
      'The points of the simulation lie a little deeper than the calculated line, because its walls are built from flat pieces.',
    ],
    `DEPTH OF THE SECOND CONTACT (2 min)
SHORT FORMULA for 4°: 0.6 mm ÷ tan 4° = 0.6 ÷ 0.0699 = 8.6 mm. The rounded edge of the tip adds about 1 mm: 9.5 mm. B3.G12 has the exact formula.
AT 1° the formula gives 35 mm: the second contact would come in a deeper hole. Ours ends at 30 mm, so the chart begins at 2°.
THE SIMULATION: 20.1, 13.4, 10.2, 8.3 and 7.1 mm for 2° to 6°. Its hole consists of 24 flat walls and the pin of 16 rods, so that the pin has a little more room: about 0.66 mm of play in the direction of its lean. With this play the formula gives the measured values within 0.2 mm.
QUESTION: "At which depth would you check whether everything is fine?" At once after the pin has entered. If it stops before 30 mm, the depth even tells how crooked it is. A stuck pin is a measurement, too.`,
  );
  H.lines(s, deg.slice(1), [['Calculated', deg.slice(1).map((t) => N[`two contacts at ${t} deg`][0]), 't'], ['Simulation in Webots', [20.1, 13.4, 10.2, 8.3, 7.1], 'a']], 5.7, 1.35, 7.03, 4.6, {
    x0: 0, x1: 7, xu: 1, xf: '0', lo: 0, hi: 30, unit: 10, xt: 'Tilt of the pin in degrees', title: 'Depth of the second contact (mm)',
    alt: 'Line chart: the calculated depth falls from 18 mm at 2 degrees to 9.5 mm at 4 degrees and 6.6 mm at 6 degrees; the simulated values lie close to it, up to 2 mm deeper',
  });
  src(s, 'Own calculation and own simulation: play 0.6 mm, hole 30 mm deep', 5.7, 6.1, 7.03);
  D.deeper(s, 'B3.G12', 'The exact depth');

  s = D.slide(
    'Title only',
    'Less play means: be straighter',
    null,
    `PLAY (1 min)
The angle that is still allowed at the bottom: tan(angle) = play ÷ depth. 0.6 ÷ 30 gives 1.1°.
0.1 mm of play is a loose fit in a machine; a good metal part has less, a few hundredths of a millimetre.
QUESTION: "How exactly can your robot hold a part?" Errors of 1° in a grip are normal. So the hand cannot do it by accuracy alone. It must give way.
Boards for tests of robots exist, with holes, screws and plugs and different play (Kimble and others, 2020). They make it possible to compare robots fairly.`,
  );
  [['0.1 mm', '0.2°', 'parts of a machine', X.A], ['0.6 mm', '1.1°', 'our pin', AMB], ['1.0 mm', '1.9°', 'a plug in a loose socket', X.OK]].forEach(([v, f, t, c], i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 2.15, 3.91, 2.7);
    D.txt(s, 'Play ' + v, { x: x + 0.25, y: 2.3, w: 3.4, h: 0.4, fontSize: 18, bold: true });
    D.txt(s, f, { x: x + 0.25, y: 2.8, w: 3.4, h: 0.95, fontSize: 48, bold: true, color: c, valign: 'middle' });
    D.txt(s, t, { x: x + 0.25, y: 3.95, w: 3.4, h: 0.6, fontSize: 16, color: X.G });
  });
  D.txt(s, 'How crooked may a pin be and still reach the bottom of a hole that is 30 mm deep?', { x: 0.6, y: 1.4, w: 12.13, h: 0.5, fontSize: 20 });
  key(s, 'A hand cannot hold every part to a fifth of a degree. So it must be able to **give way**.', 5.2, 1.0);
  src(s, 'Own calculation: tan(tilt) = play ÷ depth. The kinds of parts are examples. Test boards for robots: ' + H.cites('kimble2020'));

  s = D.slide(
    'Text left',
    'Jammed or wedged? Two ways to be stuck',
    [
      '**Jammed**: the force points in the wrong direction. Friction at the two contacts can balance it. Push from another side, and the pin moves on.',
      '**Wedged**: each contact lies inside the friction cone of the other one. Then the walls can squeeze the pin, and the forces can stay even if you let go. Pushing does not help in any direction.',
      'Then only one thing is left: pull it back.',
    ],
    `TWO WORDS (3 min)
In everyday language both are "stuck". For a program the difference is important, because the answers are different.
JAMMED is the drawer: pull in the middle, or equally at both knobs, and it opens. Pulling only at the other knob does not solve it: a is again 200 mm, and the drawer can jam the other way round.
WEDGED is a door stop: you kick it under the door and go away, and it still holds. The picture on the right: the line between the two contacts lies inside both cones. Both contact forces can point exactly at each other.
WHEN CAN A PIN WEDGE? Only if it is very crooked at the moment of the second contact: for our pin more than 7° at friction 0.24, or more than 3.3° at friction 0.5 (B3.G14). Our pins with up to 6° lie below this limit: they jam. The angle only says that wedging is possible. Whether the walls really squeeze depends on how hard the pin was pushed.
Daniel Whitney analysed both for the assembly of machines and published it in 1982.
SAFETY for real robots: a wedged part is under tension. Pull it out slowly and with a limited force.`,
  );
  await H.fig(s, A + 'B3_topic4_jammed_or_wedged.png', 'Left, jammed: a pin that leans a little in the hole; pushing from the left jams it, pushing from the right helps. Right, wedged: a pin that leans more; the friction cones of both contacts contain each other, and only pulling back helps', {
    key: 'Jammed: change the **direction**. Wedged: go **back**.',
    src: H.cites('whitney1982', 'whitney2004'),
  });
  D.deeper(s, 'B3.G13', 'The jamming diagram');

  s = D.slide(
    'Title only',
    'Pressing harder does not help',
    null,
    `FOUR TIMES THE FORCE (2 min)
Ask before you show the numbers: "The pin is stuck with 10 N. What happens with 40 N?"
THE RESULT of our simulation: a pin that sits 4° crooked in a stiff hand gets stuck at 10 mm with 10 N and with 40 N. The difference is a larger force on the walls and on the hand.
WHY: the same reason as for the drawer. The force has disappeared from the formula. If the friction holds 10 N, it also holds 40 N, because the contacts press harder.
IN REALITY parts bend and scratch, and with a very large force the pin goes in and the hole is damaged. Many broken plugs come from this.
A GOOD PROGRAM has a limit: no progress for 0.7 s means "stuck". Then it changes something.
B3.G14 shows the case in which no direction helps any more.`,
  );
  D.table(
    s,
    [
      ['Pin 4° crooked, stiff hand', 'Pressing force 10 N', 'Pressing force 40 N'],
      ['Pins at the bottom, of 20', '0', H.T40[0]],
      ['Stuck', H.T10[1], H.T40[1]],
      ['Depth where it stops', '10 mm', '10 mm'],
      ['Largest side force in a set', H.T10[2] + ' N', H.T40[2] + ' N'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [5.0, 3.5, 3.63], fs: 19, rowH: 0.74, align: ['left', 'center', 'center'] },
  );
  key(s, 'Four times the force, the same depth. **Force is no answer to jamming.** A program should notice “no progress” and change something else.', 5.35, 1.05);
  src(s, 'Own simulation in Webots, mean of ten sets of 20 pins. The other pins did not find the hole');
  D.deeper(s, 'B3.G14', 'Wedged');

  s = D.slide(
    'Text left',
    'Let the pin turn about its tip',
    [
      'A crooked pin touches twice: its tip at one wall, its side at the **rim** of the hole. The push of the rim can turn it straight, if the wrist is soft against turning.',
      'The point about which such a wrist turns is its **compliance centre**. Where should it be?',
      'High up in the hand: then the tip has to move sideways while the pin turns. The walls do not allow it.',
      'At the tip: then the tip stays where it is. The pin turns on the spot and slides in.',
    ],
    `THE COMPLIANCE CENTRE (2 min)
Do it with a pen: hold it at the upper end with two loose fingers and push its tip against the table edge. It swings away. Then hold it near its tip and push the upper end: it turns about the tip.
Your hand does the second thing when you put in a key: the fingers are near the lock and loose.
WHICH PUSH TURNS THE PIN? A push that goes through the compliance centre has no lever, so it turns nothing. With the centre at the tip this is true for the push of the wall at the tip. The push of the rim has a lever: 10 N at 10 mm above the tip make 0.10 Nm. Our soft wrist (2 Nm for each radian) gives way by 2.9° for it. The deeper the pin is, the longer is this lever.
IN THE PICTURE the violet dot is the compliance centre. On the left the hand would have to go to the left by several millimetres to make the pin straight, but the hand holds its place. On the right nothing has to move sideways.
The pin is drawn twice as crooked as in the exercise, so that one can see it.`,
  );
  await H.fig(s, G + 'B3_topic4_soft_point.gif', 'Animation: left, the wrist turns about a point in the hand, the pin stays crooked and cannot go in. Right, it turns about the tip of the pin, the pin becomes straight and slides to the bottom', {
    key: 'A soft wrist is good. It must turn about the **right point**.',
  });

  s = D.slide(
    'Title only',
    'Three wrists, twenty crooked pins',
    null,
    `THREE WRISTS (2 min)
Ask for the guess before you uncover the numbers.
STIFF: 186 of the 200 pins find the hole, and all of them get stuck at about 10 mm. The other 14 do not find it.
SOFT, TURNS AT THE HAND: worse than stiff. When the block pushes at the tip, the pin swings away like a pendulum. The search pulls the hand, and the tip stays behind. Calculated: a push of 10 N at the tip turns the pin by 29° before the wrist holds it. So the tip is much softer than we wanted: 192 N/m instead of 5,000 N/m (B3.G15). Many holes are not even found.
SOFT, TURNS AT THE TIP: a side push at the tip has no lever and does not turn it. So it searches as well as a stiff hand. In the hole the push of the rim turns it straight.
THE INVENTION: a passive wrist with this property has existed since the 1970s. It is called remote centre compliance (RCC): its compliance centre lies outside the wrist, far away at the tip. It has no motor and no program. It is a clever arrangement of rubber and metal. An arm with torque control can do it by software.`,
  );
  const wrists = [['Stiff', 'B3_exercise_wrist_stiff.jpg', '0 of 20', 'most get stuck at about 10 mm', X.A], ['Soft, turns at the hand', 'B3_exercise_wrist_hand.jpg', '0 of 20', 'most do not even find the hole', X.A], ['Soft, turns at the tip', 'B3_exercise_wrist_tip.jpg', `${mean('tilt 4 tip').toFixed(1)} of 20`, 'as good as a straight pin', X.OK]];
  for (let i = 0; i < 3; i++) {
    const [t, f, n, u, c] = wrists[i], x = 0.6 + i * 4.11;
    D.card(s, x, 1.35, 3.91, 4.5);
    D.txt(s, t, { x: x + 0.2, y: 1.42, w: 3.5, h: 0.4, fontSize: 18, bold: true, valign: 'middle' });
    await D.fit(s, A + f, x + 0.12, 1.88, 3.67, 2.5, `Picture from the simulator, wrist ${t.toLowerCase()}: the pin 4 degrees crooked at the end of its try`);
    D.txt(s, n, { x: x + 0.2, y: 4.45, w: 3.5, h: 0.7, fontSize: 32, bold: true, color: c, valign: 'middle' });
    D.txt(s, u, { x: x + 0.2, y: 5.2, w: 3.5, h: 0.5, fontSize: 16, color: X.G });
  }
  key(s, 'A wrist with its compliance centre at the tip: **remote centre compliance**.', 5.98, 0.66);
  src(s, 'Own simulation in Webots: pin 4° crooked, ten sets of 20 pins. The wrist: ' + H.cites('whitney1982', 'whitney2004'));
  D.deeper(s, 'B3.G15', 'The compliance centre');

  s = D.slide(
    'Title only',
    'What helps when things jam?',
    null,
    `WHAT HELPS (2 min)
The list goes from the design of the part to the program. Ask for examples from the classroom: the USB plug (edges sloped), the drawer with rollers, the key with a rounded tip, the glass stopper with a cone.
THE BEST TIME to solve a jamming problem is when the part is designed. A slope of 1 mm at the edge costs nothing.
SHAKING works because sliding friction points against the movement. A small quick movement sideways takes the friction away from the direction in which we want to go. Hands do it with a tight lid.
THE DRAWER: both hands pull equally, so that the pull goes through the middle.
PUSHING IN LINE does not make a crooked pin straight, and a pin that is 4° crooked can still touch both walls. But the push adds no turning of its own, and then the contacts press less.
GOING BACK A LITTLE opens one of the two contacts.
MORE PLAY is not always possible: a wheel on an axle must not wobble.`,
  );
  D.table(
    s,
    [
      ['What', 'Why it helps', 'Example'],
      ['A slope or rounding at the edge', 'the pin slides in although it is beside the hole', 'plug, key'],
      ['A wrist that turns about the tip', 'the rim makes the pin straight', 'a loose hand near the lock'],
      ['Push in line with the hole', 'the push does not turn the pin, so it jams less', 'both hands at the drawer'],
      ['Less friction', 'the contacts hold less', 'wax, oil, rollers'],
      ['Go back a little, wiggle', 'one contact opens', 'a tight lid'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.2, 4.9, 3.03], fs: 18, rowH: 0.7 },
  );
  key(s, 'Four of the five need no better camera and no stronger motor.', 5.95, 0.72);

  // ═════════════════════════════ B3.5 (26 min)
  D.section('B3.5 Finding a hole by touch', 'B3.5');
  s = opener(
    'B3.5',
    'How do you find a hole that you cannot see?',
    ['The pin stands on the block, about 2 mm beside the hole. It feels hard and smooth in all directions. Where do you go now?'],
    'About 26 minutes',
    `OPENER (1 min)
Repeat the pen and cap with closed eyes, or draw a small circle on paper and let somebody find a hole with a pencil.
Collect patterns that people suggest: back and forth, a star, a spiral, random. Ask: "Which one is sure to find it? Which one finds it soon?"`,
  );
  await D.fit(s, G + 'B3_topic5_opener.gif', 7.0, 0.95, 5.7, 5.7, 'Animation: a hand moves a key in small circles over a lock until it finds the slot');

  s = D.slide(
    'Title only',
    'Predict first: how many pins go in without a search?',
    null,
    `PREDICT (1 min)
Remind them of the numbers: the camera is typically 2 mm wrong to the right and to the front. The pin has 0.3 mm of room on each side, and its edge is rounded with 1 mm.
Collect the guesses, then go on.`,
  );
  D.txt(s, 'The hand goes to the place that the camera reports, and presses down with 10 N. It does not search. The camera is typically 2 mm wrong in each direction. How many of 20 pins drop into the hole?', { x: 0.6, y: 1.4, w: 12.13, h: 1.0, fontSize: 20 });
  choose(s, [['A', 'None'], ['B', 'About 2 or 3'], ['C', 'About 10'], ['D', 'Nearly all: the hole is large'],], 2.65, 2.5);
  key(s, 'Hint: how far beside the middle may the pin stand so that it still slides in?');

  s = D.slide(
    'Text left',
    'Without a search: one pin in eight',
    [
      'Each dot is a place that the camera could report. The hole is in the middle.',
      'The pin drops in if it stands less than about **1 mm** beside the middle: inside the green circle.',
      'That happens in 12 of 100 cases, or 2 to 3 of 20 pins.',
      `In our simulation it was ${H.NONE} of 20 on average, and in single runs anything from ${H.NONER}.`,
    ],
    `ONE IN EIGHT (2 min)
CALCULATED for a camera that is right on average, with a bell curve of 2 mm in both directions: share inside a circle with the radius r = 1 − exp(−r² / (2 σ²)) = 1 − exp(−1/8) = 11.8%. The same formula stands in B2.4.
"FROM ... TO": 20 pins are few. With a chance of 12%, some runs have no success, and some have six or more. A single run says little. Our numbers in this lecture are means of ten runs with 200 pins or more, and we give the range.
A BETTER CAMERA with 1 mm gives 39%, a very good one with 0.5 mm gives 86%. Even then every seventh pin fails.
1 mm IS NOT A SHARP BORDER. It is the result of a simple model: a round pin that stands still (next slide). In Webots the pin comes down with some speed, and the friction depends on the direction. We also ran 100 sets without a search. Of the 2,000 reported places 250 lay less than 1.0 mm beside the hole, and 270 pins went in. At least one of them stood 1.10 mm beside the middle.
QUESTION: "Why does the pin slide in at 1 mm, although it has only 0.3 mm of room?" Next slide.`,
  );
  await H.fig(s, A + 'B3_topic5_dots.png', 'A cloud of 200 dots around a small green circle with a radius of 1 mm; 24 dots lie inside the circle', {
    key: 'Seeing alone is not enough: the error is twice the target.',
    src: 'Own calculation: error 2 mm in each direction (standard deviation)',
  });

  s = D.slide(
    'Text left',
    'A rounded edge helps by almost a millimetre',
    [
      'The tip of the pin is rounded. If it stands a little beside the hole, the rim touches the rounding, and there the surface is a **slope**.',
      'On a steep slope the pin slides into the hole. On a gentle one friction holds it. The limit is the angle of the friction cone, here 17°.',
      'So the pin may stand up to about **1 mm** beside the middle, instead of 0.3 mm.',
    ],
    `THE ROUNDING (2 min)
It is the friction cone again: a thing on a slope begins to slide when the slope is steeper than the friction angle (A5.5, the box on the ramp).
0.8 mm beside the middle: the rim touches the rounding where its slope is 30°. It slides. 1.2 mm: 6°, it stays.
CALCULATION: 0.3 mm of room + 1 mm × (1 − sin 17°) = 1.0 mm. This is for a pin that stands still. In the simulator the border is near this value, but not sharp (slide before). B3.G16 derives it.
AREA: the target is a circle. With 1.0 mm instead of 0.3 mm of radius its area is 11 times as large. This is why plugs, keys and screws have a slope at the tip.`,
  );
  await H.fig(s, A + 'B3_topic5_rounded_edge.png', 'The rounded corner of the pin at the rim of the hole, much enlarged. 0.8 mm beside the middle the slope is 30 degrees and the pin slides into the hole. At 1.2 mm the slope is 6 degrees and friction holds it', {
    key: 'One millimetre of rounding makes the target **11 times** as large.',
    src: 'Own calculation: friction 0.31, rounding 1 mm',
  });
  D.deeper(s, 'B3.G16', 'Why one millimetre?');

  s = D.slide(
    'Text left',
    'Search on a spiral, and keep pressing',
    [
      'Start where the camera points: there the hole is most likely. Then move outwards on a **spiral**. Sideways the hand follows the plan like a spring. Downwards the program orders a force.',
      'Over the hole this force pushes the pin down by itself. The hand feels: **the depth grows**.',
      'The program stops the search when the pin is 2 mm deep.',
      `Result: **${H.SPIRAL}** of 20 pins instead of ${H.NONE}.`,
    ],
    `SPIRAL (4 min)
Let the animation run twice. The first time look at the map on the left, the second time at the height of the pin on the right.
PLACE AND FORCE: this is the idea of B2.3 (hybrid control, B2.G19). In the free directions the program orders a place, in the closed one a force, and there the place may change by itself. Our hand orders its downward force and does not measure and correct it.
WHY A SPIRAL? It visits the most likely places first and leaves almost no gap. Lines back and forth would find the hole too, but later on average.
OUR VALUES: 1.5 mm between two lines, 20 mm/s, 10 N. Up to 5 mm from the start this is a way of 52 mm, or 2.6 s. On average the search is much shorter, because most holes are near the start.
WHO MISSES? The middle of 4 of 100 holes lies farther away than 5 mm, the end of the plan. The pin drops in up to about 1 mm beside the middle, so a few of them are still found: ${N['beyond the radius'][0]} of ${N['beyond the radius'][1]} in our small model. The others that are missed are passed by: next slides.
HISTORY: Chhatpar and Branicky compared search patterns on a real robot in 2001, also one in which the pin is tilted.
THE ANIMATION comes from our own small model, not from Webots. With these values both find nearly the same number of holes (${N['model spiral'][0]} and ${H.SPIRAL} of 20).`,
  );
  await H.fig(s, G + 'B3_topic5_spiral.gif', 'Animation: left, from above, the tip of the pin draws a spiral from the reported place until it meets the green circle of the hole. Right, from the side, the pin slides over the block and drops into the hole', {
    key: 'The hand does not see the hole. It feels that the **floor is missing**.',
    src: 'Own calculation. Search patterns on a robot: ' + H.cites('chhatpar2001'),
  });

  s = D.slide(
    'Text left',
    'How far apart may the lines be?',
    [
      'The pin drops in if a line passes within about 1 mm of the middle of the hole. So lines at a distance of up to **2 mm** should find everything.',
      'In the simulation some holes are lost already at 2 mm. A moving pin has less time to drop, and it lags behind its plan.',
      `Narrow lines find more, but take longer: ${secs('line 0.5')} s for each pin at 0.5 mm, ${secs('spiral')} s at 1.5 mm.`,
    ],
    `DISTANCE OF THE LINES (3 min)
Think of a lawn mower: the lines must overlap a little.
Read the chart together: 0.5 mm: 19.5 of 20. 1.5 mm: 18.6. 3 mm: 11.5. 4 mm: 8.3.
Even with 4 mm the search finds more than twice as many as without a search.
WHY IS IT NEVER 20? The plan ends 5 mm from the start, and the middle of 4 of 100 holes lies farther away: 0.9 of 20 on average. Only a few of these are still found at the rim.
QUESTION: "Which value would you choose for a hole that costs a lot if it is missed? Which one for 10,000 cheap parts?" There is no best number without a price for time and for a failure.
The time is that of a whole cycle: camera, going there, coming down, searching, pushing in and lifting.`,
  );
  const L = [0.5, 1.0, 1.5, 2.0, 2.5, 3, 4];
  curve(s, 'Pins in the hole', L, L.map((v) => (v === 1.5 ? 'spiral' : `line ${v.toFixed(1).replace(/^([34])\.0$/, v === 3 ? '3' : '4.0')}`)), {
    x0: 0, x1: 4.5, xu: 1, xt: 'Distance between two lines of the spiral (mm)', title: 'Pins in the hole, of 20 (mean of ten runs)', h: 4.05,
    alt: 'Line chart: 19.5 pins at 0.5 mm, 18.7 at 1 mm, 18.6 at 1.5 mm, 15.5 at 2 mm, 14.0 at 2.5 mm, 11.5 at 3 mm, 8.3 at 4 mm',
  });
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.txt(s, 'Rule of thumb: the lines a little **closer** than the width of the target.', { x: 5.95, y: 5.5, w: 6.55, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation in Webots, 200 pins for each point', 5.7, 6.47, 7.03);
  D.deeper(s, 'B3.G17', 'How long does it take?');

  s = D.slide(
    'Text left',
    'In a hurry, the pin flies over the hole',
    [
      'The target is 2 mm wide. At 20 mm/s the pin crosses its middle in 100 ms.',
      'In this time it must sink so far that the rim holds it.',
      'At 60 mm/s it has 33 ms and sinks by 1 mm. At 120 mm/s it is only 0.3 mm.',
      'Then the other rim lifts it out again, and the search goes on.',
    ],
    `FLYING OVER (2 min)
CALCULATE: 2 mm ÷ 20 mm/s = 0.1 s = 100 ms. This is the best case: a line that passes beside the middle has a shorter way over the hole.
Falling needs time. The hand has 4.6 kg in this direction, and only 10 N push it down. So it accelerates with about 2 m/s², less than a quarter of the value of a falling stone.
A golf ball that is hit too hard rolls over the hole for the same reason.
IS IT REALLY THE FALLING? At 60 mm/s the hand of the exercise is also held back by its own brake, and cuts the curves. We checked it with our second program: without this effect the pin is faster and finds even fewer holes, ${N['lag with brake 60 mm/s'][5]} of 20 and not ${N['lag with brake 60 mm/s'][2]}.
QUESTION: "How could the search become faster?" Press harder (more push downwards, but also more friction), or make the moving part lighter. Some robot hands have a small light finger tip or a wrist that moves alone. B3.G18 calculates it.`,
  );
  await H.fig(s, A + 'B3_topic5_over_the_hole.png', 'Three pictures of a pin over a hole. At 20 mm per second it has 100 ms and sinks 6 mm, at 60 mm per second 33 ms and 1 mm, at 120 mm per second 17 ms and 0.3 mm', {
    key: 'A search has a **speed limit**. It comes from the mass of the hand.',
    src: 'Own calculation: through the middle, 4.6 kg, 10 N, damping of the hand 100 Ns/m',
  });
  D.deeper(s, 'B3.G18', 'Too fast for the hole');

  s = D.slide(
    'Text left',
    'Three times as fast, but not better',
    [
      'The chart shows the same spiral at six speeds.',
      `From 20 to 60 mm/s the time for each pin falls from ${secs('spiral')} s to ${secs('speed 60')} s. But the number of pins falls from 19 to 12.`,
      'A missed pin costs a second attempt or a person. So the fast search is not the fast solution.',
      `The largest side force grows as well: from ${side('spiral')} N to ${side('speed 60')} N (mean of ten sets).`,
    ],
    `SPEED (1 min)
At 10 mm/s: 19.0 of 20, ${secs('speed 10')} s for each pin. At 20 mm/s: 18.6 and ${secs('spiral')} s. At 40: 14.6 and ${secs('speed 40')} s. At 60: 11.6 and ${secs('speed 60')} s. At 120: 6.3 and ${secs('speed 120')} s.
Why does the time fall so little? Going there, coming down and lifting take most of it. They do not depend on the speed of the search.
THE SIDE FORCE: when the pin begins to drop, the hole holds it, but the plan runs on until the pin is 2 mm deep. A fast plan gets farther ahead in this time and stretches the spring more. And the wall has to stop the whole hand.
WHAT THE FORCE NUMBERS MEAN, here and on the next slides: the program takes the mean over 20 ms and keeps the largest value of each set of 20 pins. We give the mean of these largest values of ten sets. Single sets reach more: ${worst('spiral')} N at 20 mm/s, ${worst('speed 60')} N at 60 mm/s. And a peak that is shorter than 20 ms can be much higher.`,
  );
  const V = [10, 20, 40, 60, 80, 120];
  curve(s, 'Pins in the hole', V, V.map((v) => (v === 20 ? 'spiral' : `speed ${v}`)), {
    x0: 0, x1: 130, xu: 20, xt: 'Speed of the search (mm/s)', title: 'Pins in the hole, of 20 (mean of ten runs)', h: 4.05,
    alt: 'Line chart: 19 pins at 10 mm per second, 18.6 at 20, 14.6 at 40, 11.6 at 60, 9.2 at 80, 6.3 at 120',
  });
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.txt(s, 'Count the pins that are **in**, not the movements for each minute.', { x: 5.95, y: 5.5, w: 6.55, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation in Webots, 200 pins for each point', 5.7, 6.47, 7.03);

  s = D.slide(
    'Text left',
    'Press, but not too hard',
    [
      '**2 N** is too gentle: the pin gets caught at the rim. The sideways spring presses it there, and it hangs. Almost no pin goes in.',
      '**10 to 20 N** work well.',
      '**50 N** is too much: friction holds the pin back by 3 mm. The search ends before the pin has reached the outer places.',
      'The best force lies in the middle, because two effects work against each other.',
    ],
    `FORCE (2 min)
Ask before: "Is it better to press very gently or very hard?" Both answers are wrong here.
2 N: 2.8 of 20, as many as without a search. In the record of one set 2 pins went in, and 17 others came to the hole, sank by 0.3 to 1.4 mm and hung there. The plan ran on, the spring pressed them against the rim with up to 40 N, and friction there is stronger than 2 N. 3 N: 13.0. 5 N: 16.1. 10 N: 18.6. 20 N: 18.1. 35 N: 16.7. 50 N: 14.1.
THE LAG at 50 N: 0.31 × 50 N ÷ 5,000 N/m = 3.1 mm (B3.1).
A curve with a hill in the middle is typical when a force both helps and hinders. The same picture appeared in A4.7: a grip that is too weak drops the thing, one that is too strong breaks it.
In a real workshop hard pressing also scratches the parts.`,
  );
  const F = [2, 3, 5, 10, 20, 35, 50];
  curve(s, 'Pins in the hole', F, F.map((v) => (v === 10 ? 'spiral' : `press ${v}`)), {
    x0: 0, x1: 60, xu: 10, xt: 'Pressing force (N)', title: 'Pins in the hole, of 20 (mean of ten runs)', h: 4.05,
    alt: 'Line chart: 2.8 pins at 2 newtons, 13.0 at 3, 16.1 at 5, 18.6 at 10, 18.1 at 20, 16.7 at 35 and 14.1 at 50 newtons',
  });
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.txt(s, 'Enough force to **drop**, little enough to **slide**.', { x: 5.95, y: 5.5, w: 6.55, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation in Webots, 200 pins for each point', 5.7, 6.47, 7.03);

  s = D.slide(
    'Text left',
    'Not too soft and not too stiff',
    [
      'A **soft** hand (500 N/m): its spring has to stretch by 5 to 7 mm before the pin slides. The plan ends at 5 mm. So the pin hardly moves: 5 of 20 pins.',
      `A **stiff** hand (20,000 N/m) follows well. But if a pin hangs at the rim and the plan runs on, the side force becomes large: ${side('stiffness 20000')} N, not ${side('spiral')} N.`,
      'In our case 2,000 to 5,000 N/m work well.',
      'So “soft is safe” (B2.3) is only half of the truth. The hand must be stiff enough for the task.',
    ],
    `STIFFNESS (2 min)
All forces: largest value of a set, mean of ten sets.
500 N/m: 5.0 of 20, ${side('stiffness 500')} N. 1,000: 12.0. 2,000: 17.0. 5,000: 18.6 and ${side('spiral')} N. 10,000: 17.9 and ${side('stiffness 10000')} N. 20,000: 17.4 and ${side('stiffness 20000')} N.
THE STIFF HAND: most pins drop with less than 20 N. In most sets one pin gets caught, about 1 mm deep, while the plan goes on by several millimetres. 20,000 N/m × 5 mm = 100 N. The largest value in the ten sets was ${worst('stiffness 20000')} N.
A PROGRAM THAT LISTENS does better. We changed one line of the exercise: as soon as the pin begins to sink (deeper than 0.2 mm), the plan runs with a tenth of its speed. Then the stiff hand puts ${mean('wait, stiffness 20000').toFixed(1)} of 20 pins in, and the largest side force falls from ${side('stiffness 20000')} N to ${side('wait, stiffness 20000')} N (mean of ten sets). This is no limit: the worst set had ${worst('wait, stiffness 20000')} N, and in an earlier series one set had 30 N. With 3 N of pressing it is ${mean('wait, press 3').toFixed(1)} and not ${mean('press 3').toFixed(1)}. At 60 mm/s it helps only a little, ${mean('wait, speed 60').toFixed(1)} and not ${mean('speed 60').toFixed(1)}: there the pin flies over. This is a good task for the exercise.
CALCULATE THE LAG: 3.1 N ÷ 500 N/m = 6.2 mm, with the mean friction 0.31. Exactly, the start depends on the direction, because the friction in Webots does (B3.G24): straight to the right or to the front 2.4 N are enough, and this is a stretch of 4.8 mm. On the diagonal it is 6.8 mm. The plan goes up to 5 mm. So the pin begins to slide only at the very end of the search, or not at all.
WITH 1,000 N/m the lag is 3.1 mm. The pin starts later and reaches only the inner part: in our small model it finds nearly all holes up to 2 mm from the start, half of those between 2 and 3 mm, and almost none farther out.
SOFT CAN WORK if the program knows the lag and moves its plan farther, or if it presses less.
Look at the numbers below the bars: each bar has about twice the stiffness of the one before.
CONNECTION: a good arm changes its stiffness during the job. Stiff sideways while it searches, soft when the pin is in the hole and the walls lead it.`,
  );
  const K = [500, 1000, 2000, 5000, 10000, 20000];
  s.addChart(pres.charts.BAR, [{ name: 'Pins in the hole', labels: K.map((k) => k.toLocaleString('en-US')), values: K.map((k) => mean(k === 5000 ? 'spiral' : `stiffness ${k}`)) }], {
    x: 5.7, y: 1.35, w: 7.03, h: 4.05, barDir: 'col', barGapWidthPct: 40, chartColors: [X.A], ...D.chartFonts, catAxisLabelFontSize: 14, valAxisLabelFontSize: 13, valAxisMinVal: 0, valAxisMaxVal: 20, valAxisMajorUnit: 5, valGridLine: { color: 'D9E0E6', size: 0.75 }, showLegend: false,
    showValue: true, dataLabelFontSize: 14, dataLabelFormatCode: '0.0', dataLabelPosition: 'outEnd', showCatAxisTitle: true, catAxisTitle: 'Stiffness sideways (N/m)', catAxisTitleFontSize: 14, catAxisTitleColor: X.G, showTitle: true, title: 'Pins in the hole, of 20 (mean of ten runs)', titleFontSize: 15, titleColor: X.INK,
    altText: 'Bar chart: 5.0 pins at 500 newtons per metre, 12.0 at 1,000, 17.0 at 2,000, 18.6 at 5,000, 17.9 at 10,000 and 17.4 at 20,000', objectName: 'Stiffness and success',
  });
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.txt(s, 'Stiff enough to follow the plan, soft enough for a pin that **gets caught**.', { x: 5.95, y: 5.5, w: 6.55, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation in Webots, 200 pins for each point', 5.7, 6.47, 7.03);

  s = D.slide(
    'Text left',
    'Predict first: read this measurement',
    [
      'These curves are all that the hand knows about one pin. There is no picture and no camera.',
      'Above: how deep the pin is. Below: how the block pushes back, upwards and sideways.',
      'When did the pin touch the block?',
      'When did it find the hole?',
      'What happened at the end?',
    ],
    `READ A MEASUREMENT (1 min)
Give the class one minute, alone. Then in pairs. Let them put a finger on the time axis for each answer.
This is the real record of the eighth pin in our simulation (set 1, spiral). Engineers who look for errors in robots look at such curves every day.`,
  );
  await H.fig(s, A + 'B3_topic5_story_question.png', 'Two charts over time without labels for the phases: the depth of the pin, and the upward and sideways force of the block', {
    key: 'You are the hand. What is happening?',
  });

  s = D.slide(
    'Text left',
    'Force and depth tell the whole story',
    [
      '**Down**: no force. Then the block pushes back with 10 N: touch.',
      '**Search**: 10 N upwards, about 3 N sideways. This is the friction. The depth stays the same.',
      '**In**: the upward force disappears, the depth grows. The pin has found the hole. The wall gives a short push to the side.',
      '**Up**: at 30 mm a short peak: the bottom. Then the hand lets go and lifts.',
    ],
    `THE STORY (2 min)
CHECK THE NUMBERS: about 3 N sideways ÷ 10 N upwards = 0.3: the hand has measured the friction on the way, without extra work.
EXACTLY: for this pin the mean of side force ÷ upward force is 0.315. The 0.31 of our example has another definition: it counts only the part of the friction that points against the movement (B3.G24). For this pin that part is 0.28.
This hole was 4.7 mm away from the reported place. The search took 2.3 s.
WHAT WOULD A JAMMED PIN LOOK LIKE? The depth grows to 10 mm and then stops, and the force comes back. Success and failure are different curves, so a program can tell them apart.
AN IMPORTANT CHECK: "The pin is in" must not mean "the movement is finished". It means: depth of 30 mm AND a force at the end. The exercise tests exactly this: deeper than 29.5 mm, and the block pushes back with more than half of the pressing force. This is a good sign of the bottom, but no proof: the hand cannot tell which part of the block pushes. A hole that is too short, dirt in the hole or a wrong pin show up here.
B3.G19 shows that a torque at the wrist can even tell the direction to the hole.`,
  );
  await H.fig(s, A + 'B3_topic5_story.png', 'The same charts with labels: down, search, in, up. The upward force is 10 newtons during the search and zero while the pin goes in, with a peak at the bottom', {
    key: 'A program that reads this curve knows **what happened** and **what to do**.',
    src: 'Own simulation in Webots, one pin',
  });
  D.deeper(s, 'B3.G19', 'Which way to the hole?');

  s = D.slide(
    'Title only',
    'Eyes and touch together',
    null,
    `TOGETHER (3 min)
The camera brings the hand near the hole. Touch does the last millimetres. This is what our program does with fixed rules.
A PUBLISHED EXAMPLE that learns: Lee and others (2019) trained a program to put pegs of five shapes into holes, with a play of about 2 mm. It received pictures, forces and the place of the hand. In their simulation it succeeded in nearly 80% of the tries. The versions without pictures or without the force stayed below 5%.
On a real robot they trained again, 300 tries for each of three shapes, and tested each result 100 times: 71%, 73% and 92%. The program for one shape put two new shapes in with 62%, and with 81% and 92% after more training for them.
CAREFUL WITH THE COMPARISON: other pins, another play, another robot. Our spiral has it easier: round pins that stand upright, and a hole that does not move.
WHAT LEARNING ADDS: the rule for moving is found from examples and not written by hand. How this works is the topic of D2 (learning by trying, and learning from examples). B3.G23 has a few more facts.
QUESTION: "When is a camera better than touch?" Far away, for the shape of things, for things that must not be touched.`,
  );
  D.table(
    s,
    [
      ['', 'Camera', 'Touch'],
      ['Range', 'metres', 'only at the contact'],
      ['Exact to', 'about 2 to 3 mm in our examples', 'about 0.5 mm, one direction at a time'],
      ['Fails when', 'the hand hides the place, or things shine', 'nothing is touched'],
      ['Tells', 'what is there, and roughly where', 'force, friction, slip, depth'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [1.9, 5.0, 5.23], fs: 18, rowH: 0.66 },
  );
  D.txt(s, 'A robot that **learned** to put pegs into holes: nearly 80% success in simulation with camera **and** force, below 5% without one of the two.', { x: 0.6, y: 4.95, w: 12.13, h: 0.8, fontSize: 18, valign: 'middle' });
  key(s, 'First look, then feel. Each sense begins where the other one **ends**.', 5.88, 0.74);
  src(s, H.cites('lee2019touch') + '. More about learning: lecture D2');
  D.deeper(s, 'B3.G23', 'Learning to put things in');

  // ═════════════════════════════ B3.6 (12 min)
  D.section('B3.6 Letting go and trying again', 'B3.6');
  s = opener(
    'B3.6',
    'When do you let go and try again?',
    ['The key does not go in. You could push harder, try again, look at the key, or go to the neighbour. How should a robot decide?'],
    'About 12 minutes',
    `OPENER (1 min)
Ask: "How often do you try a key before you look at it?" Most people say two or three times. Then they turn it round, or they check whether it is the right key. They change something.
A robot without such a rule tries the same thing the whole night.`,
  );
  await D.fit(s, G + 'B3_topic6_opener.gif', 7.0, 0.95, 5.7, 5.7, 'Animation: a robot hand pulls a key back from a lock, turns it and tries again');

  s = D.slide(
    'Title only',
    'Every failure needs its own answer',
    null,
    `FAILURES (2 min)
Cover the right column and let the class fill it in.
"Search again in the same way" appears nowhere in the table. A second try helps only if something is different.
THE SIGNS come from B3.3 to B3.5. Each of them is a comparison: what did the hand expect to feel, and what did it feel?
"PROBABLY": one sign can have several causes. A pin that stops too early can also stand on dirt. A good program makes a second test before it believes its first idea: pull back by 1 mm, push again, look whether it stops at the same depth.
AT THE END OF EVERY ROW stands an additional rule: count. After the third failure somebody has to look.`,
  );
  D.table(
    s,
    [
      ['What the hand feels', 'What has happened', 'What to do'],
      ['No touch at the expected height', 'the block is missing or lower', 'stop, look again'],
      ['Search is over, still on top', 'the hole is farther away, or was passed over', 'go up, look again, search farther'],
      ['Depth stops before 30 mm', 'probably jammed', 'back a little, let it turn about its tip, push again'],
      ['Pin turns or trembles in the hand', 'probably slip', 'put it down, grip again'],
      ['Force above the limit', 'something is in the way', 'stop at once, back off, ask'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.2, 3.7, 4.23], fs: 18, rowH: 0.7 },
  );
  key(s, 'First find out **what** went wrong. Then choose the answer.', 5.95, 0.72);

  s = D.slide(
    'Text left',
    'First take the force away, then move',
    [
      'A soft hand that pushes sideways is a stretched spring. If the fingers open now, the spring jumps, and it can throw the pin over.',
      'So the order is: **force to zero, open, wait, go up**.',
      'The same order holds when you hand over a book (E2.2): the giver lets go when the other person holds it.',
      'And after a jam: first stop pushing, then pull back gently.',
    ],
    `THE ORDER (2 min)
Show it: press your hands together, one palm against the other, and take one away suddenly. The other one jumps.
HOW FAR DOES IT JUMP? With 10 N and 5,000 N/m the spring is stretched by 2 mm. With a soft hand of 500 N/m it would be 20 mm.
HOW DOES A PROGRAM TAKE THE FORCE AWAY? It sets the goal of the spring to the place where the hand is now. Then the error is zero, and with it the force.
OUR EXERCISE never pulls harder than 8 N while the pin is in the hole. If the pin is not out after 3 seconds, the program stops, holds the hand at its place with little force, and prints a message. A real robot must call somebody then, and not pull harder.
E2.2: the book of 0.9 kg weighs 8.8 N. The robot opens its fingers when this force has gone from 8.8 N to about zero and it also sees a hand at the book. The force alone is not enough: it also falls when the book lies on a table or slips.`,
  );
  await H.fig(s, G + 'B3_topic6_release.gif', 'Animation: left, the fingers open while the hand still pushes to the right, and the hand jumps. Right, the force goes to zero first, then the fingers open and nothing jumps', {
    key: 'Let go of the **force** before you let go of the **thing**.',
  });

  s = D.slide(
    'Title only',
    'Trying again helps if something changes',
    null,
    `A SECOND TRY (2 min)
THE CASE: a worse camera with an error of 4 mm. The spiral of 5 mm finds only half of the holes.
THREE LOOKS: after a failed search the hand goes up, the camera takes a new picture with a new error, and the search starts at another place.
SEARCH FARTHER: up to 10 mm. It finds even more pins in about the same time.
THE COMPARISON IS NOT QUITE FAIR: three searches up to 5 mm may last 7.9 s together, one search up to 10 mm 10.5 s. One search up to 8.5 mm has nearly the same longest way as three looks: ${mean('camera 4 radius 8.5').toFixed(1)} pins in ${secs('camera 4 radius 8.5')} s. So with the same way both find about the same number, and going up and down costs half a second (B3.G17).
So "look again" is not always better than "search on". It is better when the first picture was wrong for a reason that has gone: a shadow, a hand in the picture.
WHAT DOES NOT HELP: the same picture again and the same search again. If the hole lies 7 mm away, it lies there in the second try, too.
THE RULE OF THUMB "three tries of 50% give 88%" needs independent tries. B2.4 used it: 85% became 98%.`,
  );
  const tr = [['One search', 'camera 4', 'up to 5 mm', X.G], ['Up to three looks', 'camera 4 looks 3', 'a new picture for each search', X.S], ['Search farther', 'camera 4 radius 10', 'one search, up to 10 mm', X.OK]];
  D.txt(s, 'A bad camera, typically **4 mm** wrong. Which plan brings in the most pins?', { x: 0.6, y: 1.35, w: 12.13, h: 0.5, fontSize: 20 });
  tr.forEach(([t, k, u, c], i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 2.0, 3.91, 3.0);
    D.txt(s, t, { x: x + 0.25, y: 2.12, w: 3.4, h: 0.4, fontSize: 19, bold: true });
    D.txt(s, u, { x: x + 0.25, y: 2.52, w: 3.4, h: 0.35, fontSize: 16, color: X.G });
    D.txt(s, mean(k).toFixed(1), { x: x + 0.25, y: 2.95, w: 3.4, h: 1.0, fontSize: 48, bold: true, color: c, valign: 'middle' });
    D.txt(s, `of 20 pins, ${mean(k, 4).toFixed(1)} s for each`, { x: x + 0.25, y: 4.1, w: 3.4, h: 0.5, fontSize: 17 });
  });
  key(s, 'Search farther, look from another place, hold it differently. **The same again gives the same again.**', 5.3, 1.0);
  src(s, 'Own simulation in Webots, mean of ten sets of 20 pins');

  s = D.slide(
    'Text left wide',
    'Put it down and grip again, a little harder',
    [
      'The gripper with the soft camera pads (B3.3) used its slip alarm like this:',
      '1  Grip very gently and lift.',
      '2  If the pad reports a slip: stop, put the thing down, let go.',
      '3  Grip again, and close until the signal of the pad is 1.2 times as strong.',
      '4  Repeat until it holds.',
      'It lifted the things in **88 of 99** experiments, after 2.3 tries on average, without a table of weights or friction values.',
    ],
    `GRIP AGAIN (1 min)
Here something changes in every try: the grip. So trying again makes sense.
WHAT IS 1.2 TIMES LARGER? The gripper closes until the pad reports a certain change of its shape or of its dots. This limit is raised by 1.2 each time. So the hand grips harder, but the paper gives no force in newtons.
CALCULATE: 1.2 × 1.2 × 1.2 × 1.2 × 1.2 = 2.5. At the sixth try the limit is 2.5 times as high as at the start.
WHY NOT DOUBLE IT EACH TIME? Fewer tries, but soft things are crushed. Small steps find the gentlest grip that holds.
33 different things, three experiments with each: 99 experiments. 11 failed. Four other things were left out, because the robot could not lift them.
WHAT IS MISSING: an upper limit. For a raw egg the program needs one, otherwise it goes on until the egg breaks.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'Limit', labels: ['1', '2', '3', '4', '5', '6'], values: [1, 1.2, 1.44, 1.73, 2.07, 2.49] }], {
    x: 7.9, y: 1.35, w: 4.83, h: 4.4, barDir: 'col', barGapWidthPct: 35, chartColors: [X.A], ...D.chartFonts, catAxisLabelFontSize: 14, showValAxis: false, valAxisHidden: true, valGridLine: { style: 'none' }, showValue: true, dataLabelFontSize: 14, dataLabelFormatCode: '0.0', showLegend: false,
    showCatAxisTitle: true, catAxisTitle: 'Number of the try', catAxisTitleFontSize: 14, catAxisTitleColor: X.G, showTitle: true, title: 'Limit of the pad signal, first try = 1', titleFontSize: 15, titleColor: X.INK, valAxisMinVal: 0, valAxisMaxVal: 2.8,
    altText: 'Bar chart: the limit of the pad signal grows by a factor of 1.2 with every try, from 1 to 2.5 at the sixth try', objectName: 'Limit of the pad signal in six tries',
  });
  key(s, 'Each try is stronger than the last. That is why trying again makes sense here.', 5.9, 0.76);
  src(s, H.cites('dong2017') + '. Chart: own calculation, 1.2 multiplied by itself');

  s = D.slide(
    'Text left',
    'When should the robot stop trying?',
    [
      'Suppose 95 of 100 blocks have a hole at all. If there is one, a search finds it with 80%.',
      'Before the first try, success is possible with 95%.',
      'After **one** failure it is still 79%. After **three** failures it is 13%.',
      'Each failure is also a piece of news: perhaps the task is impossible. The block may be turned, or it has no hole.',
      'So a program needs a **number** at which it stops and asks.',
    ],
    `WHEN TO STOP (2 min)
COUNT WITH 1,000 BLOCKS: 950 have a hole, 50 do not. First search: 760 found, 190 not found although there is a hole, 50 have none. So after one failure the chance of a hole is 190 ÷ 240 = 79%.
After the second failure: 38 ÷ 88 = 43%. After the third: 7.6 ÷ 57.6 = 13%.
The numbers 95% and 80% are an example. The better your search is, the sooner a failure means "impossible": a very good searcher may stop after one try.
THE LIMIT is written into the program before the start: three tries, 10 seconds, 5 mm. Then the robot puts the pin away, says what it felt, and goes on or calls a person. D1.G17 did the same calculation for a gripper in a box.
B3.G20 has the formula.`,
  );
  {
    const p = 0.95, q = 0.2, post = [0, 1, 2, 3, 4].map((n) => (100 * p * q ** n) / (p * q ** n + 1 - p));
    s.addChart(pres.charts.BAR, [{ name: 'Possible', labels: ['before', '1', '2', '3', '4'], values: post.map((v) => Math.round(v)) }], {
      x: 5.7, y: 1.35, w: 7.03, h: 4.05, barDir: 'col', barGapWidthPct: 40, chartColors: [X.T], ...D.chartFonts, catAxisLabelFontSize: 15, showValAxis: false, valAxisHidden: true, valGridLine: { style: 'none' }, showValue: true, dataLabelFontSize: 16, dataLabelFormatCode: '0"%"', showLegend: false, valAxisMinVal: 0, valAxisMaxVal: 110,
      showCatAxisTitle: true, catAxisTitle: 'Number of failed searches', catAxisTitleFontSize: 14, catAxisTitleColor: X.G, showTitle: true, title: 'How likely is it that there is a hole at all?', titleFontSize: 15, titleColor: X.INK,
      altText: 'Bar chart: 95 percent before the first search, 79 after one failure, 43 after two, 13 after three and 3 after four', objectName: 'Belief after failures',
    });
  }
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.txt(s, 'Decide **before the start** how many tries there are.', { x: 5.95, y: 5.5, w: 6.55, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own example: 5% of the blocks without a hole, a search finds 80%', 5.7, 6.47, 7.03);
  D.deeper(s, 'B3.G20', 'Look again, or stop?');

  s = D.slide(
    'Title only',
    'The whole program in one picture',
    null,
    `THE STATE MACHINE (2 min)
Go through it with the finger: first the good way along the top, then the three orange ways: no touch, nothing found, no progress.
Every arrow has an event on it that the hand feels, or a limit.
COUNT THE LIMITS: 5 mm for the search, 0.7 s without progress, 8 N for pulling back, 3 tries, and a largest force in every state. A program without limits works in the demonstration and fails on the first real day.
"IN EVERY STATE": this rule stands beside the picture, because it belongs to all boxes. The value of the largest force depends on the parts, the robot and the people around it. For contact with people there are rules of their own: lecture E3.
WHAT THE EXERCISE HAS: the good way along the top, the end of the search after 5 mm, the 0.7 s without progress (0.2 mm deeper counts as progress), at most 5 s for pushing in, and the pull of 8 N at most. If it feels no block, or if the pin does not come out, it stops, holds its place and says so.
WHAT IT DOES NOT HAVE: a largest force in every state, a limit for the whole time, and a new try after a jam. After a search without success it looks again only if LOOKS is larger than 1. Its fingers never open, because the next pin is already in the hand. Adding the missing parts is a good task for people who like to program. A program for a real arm needs all of them.`,
  );
  D.img(s, A + 'B3_topic6_states.png', 0.6, 1.35, 12.13, (12.13 * 900) / 2100, 'States: look, go down, search, push in, let go. Three ways lead to back off: from go down if there is no touch, from search if nothing is found after 5 mm, and from push in if there is no progress for 0.7 seconds. From there the way goes to look again, or after three tries to ask a person. In every state: force above the limit means stop and back off');

  // ═════════════════════════════ EXERCISE AND END (6 min)
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Your turn: find the hole',
    [
      'A hand tries 20 times to put a pin into a hole. Each time the camera has a new error, typically 2 mm in each direction.',
      '**Guess first,** because the first run starts by itself, without a search: how many of the 20 pins go in?',
      'Then open **worlds/find_the_hole.wbt** in Webots. Switch the spiral on, change its lines, its speed, the force and the stiffness.',
      'At the end you tilt the pin, and you write your own search pattern.',
      'The program is **only for the simulation**, not for a real robot. Nothing is graded.',
    ],
    `THE EXERCISE (1 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1: the hand presses at the place that the camera reported and does not search. The recording on this slide shows the spiral of experiment 2, so it gives no answer. Collect the guesses, and do not tell the result: it stands on the slide "What we measured".
FILES: unzip B3_find_the_hole.zip and open worlds/find_the_hole.wbt.
WHAT THE PROGRAM USES: at the first touch the force and the speed, during the search the depth, at the end the depth and the force of the bottom.
You need Webots (free) and Python, as for the other exercises. Nothing is downloaded.
The block is cut open so that one sees the pin in the hole. The teal ring shows the place that the camera reported.
Time at home: about 60 to 90 minutes for the nine experiments.
NOT FOR A REAL ROBOT. The program has no limit for the side force (up to ${worst('stiffness 20000')} N in our runs), it does not check its sensors, it does not know whether a person is near, and nobody has tested it for safety. Do not copy it to a real arm.
A QUESTION FOR THE CLASS: what would a program for a real arm need before its first movement? Collect: a limit for every force and speed, checked sensors, a safe state after every error, a study of the dangers by people who know the machine (E3), and an emergency stop in addition. It replaces none of the others, and nobody is within reach of the arm during a test.`,
  );
  await H.fig(s, G + 'B3_exercise_spiral.gif', 'Recording from the simulator: the hand presses the pin on the block, moves it on a spiral, the pin drops into the hole and goes down to the bottom', {
    key: 'Watch the **depth**. It tells the program that the hole is found.',
    src: 'Own simulation in Webots',
  });

  s = D.slide(
    'Text left',
    'The control panel shows what the hand feels',
    [
      'The panel opens in your browser. Put it beside the Webots window.',
      '**Experiments**: choose one, write down what you expect, then press Run.',
      '**The map** shows the way of the tip from above. Each circle is a hole. Filled: the pin is in. Empty: not found. With an x: stuck.',
      '**Your own values**: you can change eleven values.',
      'Every run becomes a line in a table, so that you can compare.',
    ],
    `THE PANEL (1 min)
Show it once, live or with this picture. "Fast" at the top runs the simulation without waiting for real time: 20 pins take a few seconds.
THE MAP: its middle is always the place that the camera reported. If the camera may look again, a pin can have several circles, one for each look. The table counts pins.
"Set of camera errors" changes the random errors. The same number always gives the same first look at each of the 20 pins, whatever the other values are, so two runs can be compared fairly. Let students use at least three different sets before they believe a result.`,
  );
  await D.fit(s, A + 'B3_exercise_panel.png', 5.7, 1.3, 7.03, 5.2, 'The control panel in the browser: list of experiments on the left, the map of the search and the depth of the pin on the right');

  s = D.slide(
    'Title only',
    'The search is one short function',
    null,
    `THE CODE (1 min)
Read it aloud: "The plan has come so far: how far has it turned, how far outside is it, where is that?"
WHY THE ROOT? The length of a spiral grows with the square of its angle. If the angle grew evenly with time, the pin would become faster and faster outside. With the root its speed stays nearly the same. (Only in the first millimetre the plan is faster; the whole spiral is 52.9 mm long, and the short formula says 52.4. The pin itself follows behind the plan.)
TEST BY HAND: way = 0 gives 0, 0. way = 52.4 mm and a distance of 1.5 mm give an angle of 20.9 rad and a radius of 5.0 mm: the end of the search.
my_pattern(way) is the place for own ideas. The one that is delivered goes to the right and to the left on a line, and it is a bad one. To use it, choose "My own" in the panel or write PATTERN = "mine".
RULES FOR AN OWN PATTERN: way grows from 0 to MY_WAY (a number of its own, 60 mm). Return x and y in millimetres, seen from the reported place. Start near 0, 0, because the pin starts there, and do not jump.
GOOD IDEAS: a square that grows, a star, a pattern that uses the side force. hand.force_x and hand.force_y are the push of the block to the right and to the back, in newtons, with their signs.`,
  );
  D.code(
    s,
    `def spiral(way):
    """Where should the pin be after about this way (mm)?"""
    angle = sqrt(4 * pi * way / LINE_DISTANCE)
    radius = LINE_DISTANCE * angle / (2 * pi)
    return radius * cos(angle), radius * sin(angle)

while hand.depth < 2 and way < end:         # 2 mm deep: found
    way = min(way + SPEED * hand.dt, end)   # the plan moves on
    x, y = spiral(way)                      # where to go
    hand.press(x, y, PRESS)                 # go there, keep pressing`,
    0.6, 1.4, 12.13, 3.75, 18,
  );
  D.txt(s, '**way** is about the length of the planned path so far, in millimetres. After each full turn the spiral is one line distance farther out. The loop ends when the pin is 2 mm deep, or when the plan has reached its **end**.', { x: 0.6, y: 5.3, w: 12.13, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, 'controllers/find_hole/find_hole.py, shortened');

  s = D.slide(
    'Title only',
    'Predict first, then run',
    null,
    `NINE EXPERIMENTS (homework)
Write the prediction down before you press Run. A wrong prediction shows what is worth thinking about.
Experiments 3 to 8 all start from the spiral of experiment 2, and only the listed values change. The buttons of the panel do this by themselves: each one sets all eleven values.
If you have little time: 1, 2, 4 and 7.
THE RACE: find your values with the sets of errors 1 to 10. Then test them once with the sets 11 to 20. Only this mean counts, because the first ten sets were used for the choice.
The results are on the next slide. Do not look before you have run them.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'What changes', 'Predict first'],
      ['1, 2  Camera, then spiral', 'no search, then the spiral', 'How many of 20 pins go in?'],
      ['3  Lines', '0.5 mm, then 3 mm', 'What do narrow lines cost?'],
      ['4  In a hurry', '60 mm/s', 'The same, only sooner?'],
      ['5, 6  Force, stiffness', '3 and 50 N; 500 and 20,000 N/m', 'More is better?'],
      ['7  The crooked pin', '4° and three wrists', 'Which wrist gets it in?'],
      ['8  Bad camera', '4 mm; farther, or look again', 'What helps more?'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.9, 4.3, 3.93], fs: 17, rowH: 0.62 },
  );
  key(s, '**9  The race:** at least 19 of 20 pins as the mean of ten sets, in the shortest time. Fixed: camera 2 mm, straight pin, stiff wrist, one look.', 5.9, 0.85);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (next lesson)
All numbers are means of ten different sets of camera errors, 200 pins for each line. In brackets: the worst and the best set.
FOR THE DISCUSSION
1 and 2: The spread of a single run is large. Who had 8 of 20 without a search? Who had 0?
4: Three times as fast saves ${(mean('spiral', 4) - mean('speed 60', 4)).toFixed(1)} s for each pin and loses seven of 20 pins.
7: A soft wrist that turns about the wrong point is not better than the stiff one.
8: These are three complete plans. They differ in the number of looks and also in the longest way of the search (B3.G17).
THE RACE: our best values are in the README. We searched only a few combinations. You will probably find a better one.
Small differences on your computer are normal.`,
  );
  const rg = (k) => { const v = R[k].map((r) => r[0]); return `${mean(k).toFixed(1)} (${Math.min(...v)} to ${Math.max(...v)})`; };
  D.table(
    s,
    [
      ['Experiment', 'Pins in, of 20', 'Experiment', 'Pins in, of 20'],
      ['No search', rg('none'), 'Crooked, stiff wrist', rg('tilt 4 stiff')],
      ['Spiral', rg('spiral'), 'Crooked, turns at the hand', rg('tilt 4 hand')],
      ['Lines 0.5 / 3 mm', rg('line 0.5') + ' / ' + rg('line 3'), 'Crooked, turns at the tip', rg('tilt 4 tip')],
      ['60 mm/s', rg('speed 60'), 'Bad camera, one look', rg('camera 4')],
      ['Pressing with 3 / 50 N', rg('press 3') + ' / ' + rg('press 50'), 'Bad camera, search farther', rg('camera 4 radius 10')],
      ['500 / 20,000 N/m', rg('stiffness 500') + ' / ' + rg('stiffness 20000'), 'Bad camera, three looks', rg('camera 4 looks 3')],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 3.5, 3.2, 2.53], fs: 16, rowH: 0.62 },
  );
  key(s, 'Compare your runs with the **range** in brackets, not only with the mean.', 5.95, 0.7);
  src(s, 'Own simulation in Webots R2027a, ten sets of 20 pins for each value');

  s = D.slide(
    'Title only',
    'What the simulation leaves out',
    null,
    `LIMITS OF THE EXERCISE (1 min)
We tested which results depend on the simulator: smaller and larger time steps, contacts ten times softer and harder, a finer shape of pin and hole, half and one and a half times the friction. And a second, independent program without Webots. The large differences stayed the same each time: no search is worst, then the soft hand, then the fast search, and the spiral is best. The numbers changed, and the soft hand changed most: with half the friction it found 9 pins and not 3. Details: B3.G24.
THE FORCE in the exercise is calculated from the forces of the motors and the movement of the hand (mean of 20 ms). In free air it shows 0.01 to 0.02 N on average, and up to 2.5 N for a moment when the hand starts suddenly.
What we could not test is on the slide. A real workshop has all of it.
FRICTION IN THE SIMULATOR is not the same in all directions; 0.31 is the mean of the part that works against the movement (B3.G24). The independent program has the same friction in all directions, and it shows the same large differences.
THE FINGERS: a real gripper with two flat pads would let the pin turn (B3.3). We assume fingers with a groove.`,
  );
  D.table(
    s,
    [
      ['In the exercise', 'In a workshop'],
      ['The pin does not turn in the fingers', 'Two flat pads let it turn at 0.13 Nm'],
      ['The force is known without noise', 'A force sensor has noise and drifts'],
      ['Pin and block are perfectly hard and clean', 'Scratches, dust, oil, parts that bend'],
      ['Every block has its hole', 'Some blocks lie upside down'],
      ['The hand is a mass on springs', 'An arm with joints, friction and delay'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [5.9, 6.23], fs: 19, rowH: 0.7 },
  );
  key(s, 'Trust the **large differences**. Do not carry the **numbers** to another robot.', 5.95, 0.72);
  D.deeper(s, 'B3.G24', 'Physics or simulator?');

  // ───────────────────────────── end
  D.section('Sentences to take home', '');
  s = D.slide(
    'Title only',
    'Sentences to take home',
    null,
    `TAKE HOME (2 min)
Let six students read one sentence each and give an example from the kitchen or the workshop.
Then come back to the key in the dark: "Which of the six sentences did your hand use?" All of them.`,
  );
  H.takeaway(s, [
    ['B3.1', 'A contact sticks, slides, rolls or separates. Inside the friction cone it sticks.', X.INK],
    ['B3.2', 'When you push, you can know the side to which it turns. You cannot know the angle. Two fingers or a wall make this unimportant.', X.A],
    ['B3.3', 'Slip begins at the edge of the pad. A good hand reacts to this beginning.', X.S],
    ['B3.4', 'Two contacts can hold a pin fast. More force does not help. A wrist that turns about the tip does.', X.A],
    ['B3.5', 'Search on a spiral, press all the time, and feel when the depth grows.', X.S],
  ], 0.82, 0.92);
  D.card(s, 0.6, 1.35 + 5 * 0.92, 12.13, 0.82);
  D.txt(s, 'B3.6', { x: 0.88, y: 5.95, w: 1.2, h: 0.82, fontSize: 22, bold: true, color: X.T, valign: 'middle' });
  D.txt(s, 'Trying again helps only if something changes. Decide before the start when to stop.', { x: 2.15, y: 5.95, w: 10.35, h: 0.82, fontSize: 18.5, valign: 'middle' });

  H.quiz(
    [
      {
        name: 'contact and pushing',
        ask: [
          'You push on a light pin at 20° from the vertical line. The friction is 0.3, and its weight does not matter. Does it stick or slide? What changes if you push twice as hard?',
          'A hand of 2,000 N/m presses with 10 N. The friction is 0.3. How far does the pin stay behind the plan before it slides?',
          'You push a book straight ahead with one finger, 3 cm to the left of its middle. To which side does it turn? Can you say by how much?',
          'Your robot has no camera. How can it bring a box into a known place and angle?',
        ],
      },
      {
        name: 'slip, jamming and search',
        ask: [
          'Why does a slip sensor look at the edge of the pad and not at the middle?',
          'A pin has a play of 0.4 mm and leans by 3°. At about which depth does it touch both walls?',
          'Your search finds 12 of 20 holes at 60 mm/s and 19 of 20 at 20 mm/s. Name a reason.',
          'A robot has tried three times to put a plug in, without success. What should be different in the fourth try, or should there be none?',
        ],
      },
    ],
    [
      'It slides: the cone of 0.3 ends at 17°. Pushing harder changes nothing.',
      '0.3 × 10 N = 3 N. 3 N ÷ 2,000 N/m = 1.5 mm.',
      'To the right, seen in the direction of the push. The angle: no.',
      'Push it with two fingers against a wall, and then along the wall into a corner. You must know roughly how it is turned.',
      'At the edge the pad presses least, so it slides there first.',
      '0.4 mm ÷ tan 3° = 0.4 ÷ 0.052 = 7.6 mm. A rounded edge makes it a little more.',
      'The pin is over the hole for only a third of the time and does not drop far enough.',
      'Another picture, another grip, a wider search. If nothing can change, stop and ask a person.',
    ],
    `ANSWERS (homework)
1 tan 17° = 0.3. At 20° the side force is 0.36 of the pressing force, more than 0.3. For a heavy block the weight presses as well, and then a gentle push at 20° does not move it.
2 Lag = μ N / k. In the lecture: 0.6 mm with 5,000 N/m and friction 0.31.
3 Three votes. The finger moves straight ahead, at a right angle to the side of the book. So line 3 passes 3 cm to the left of the middle. One edge of the cone passes there as well, and these two votes are enough. The other edge may pass on the right: with friction 0.3 and a middle that is 12 cm ahead, the edges pass 66 mm to the left and 6 mm to the right. The book turns to the right.
4 "Sensorless" means without a sensor for the place. The robot must only know that it has pushed far enough.
5 At half of the largest side force 37% of the area slides already.
6 The short formula: play ÷ tan(tilt).
7 2 mm ÷ 60 mm/s = 33 ms instead of 100 ms.
8 With the numbers of B3.6 the chance that the task is possible at all has fallen to 13% after three failures.`,
  );

  D.terms(
    [
      ['Contact', 'The place where two things touch. There they push on each other, and they never pull.', 'B3.1'],
      ['Normal force', 'The part of a contact force at a right angle to the surface. It is what presses.', 'B3.1'],
      ['Stick, slide, roll', 'Stick: the surfaces do not move against each other. Slide: they do. Roll: the contact wanders without sliding.', 'B3.1'],
      ['Friction cone', 'All directions in which you can push without sliding. Its half angle is 17° for a friction of 0.3.', 'B3.1'],
      ['Lag', 'How far a soft hand stays behind its plan while it drags something: friction ÷ stiffness.', 'B3.1'],
      ['Stick-slip', 'Waiting and jumping in turn, because friction is smaller in motion than at rest.', 'B3.1'],
      ['Guarded move', 'A movement that ends when a force is felt: “go down until the force is above 3 N”.', 'B3.1'],
      ['Event', 'A change at a contact that a hand can feel: touch, slip, drop, bottom.', 'B3.1'],
      ['Pressure distribution', 'On which spots a thing presses on the table, and how hard. It is usually unknown.', 'B3.2'],
      ['Three votes', 'Rule for the side to which a pushed thing turns: both edges of the cone and the push direction vote.', 'B3.2'],
      ['Stable push', 'A push with two or more contacts in which the thing stays at the fingers.', 'B3.2'],
      ['Extrinsic dexterity', 'Skill with the help of the table, a wall, gravity or a fast movement.', 'B3.2'],
      ['Incipient slip', 'The beginning of slip: the edge of a pad slides while its middle still sticks.', 'B3.3'],
      ['False alarm', 'A report without a reason: the hand reports a slip, and nothing slips.', 'B3.3'],
      ['Grip reserve', 'How much harder a hand presses than the friction needs.', 'B3.3'],
      ['Play', 'Diameter of the hole minus diameter of the pin. In our example 0.6 mm.', 'B3.4'],
      ['Jammed', 'Stuck because the force points in the wrong direction. Another direction frees the pin.', 'B3.4'],
      ['Wedged', 'Stuck because two contacts squeeze the pin, even without a push. Only pulling back helps.', 'B3.4'],
      ['Compliance centre', 'The point about which a soft wrist turns. Good for pins: at the tip.', 'B3.4'],
      ['Remote centre compliance', 'A soft wrist without motors whose compliance centre lies at the tip of the pin (RCC).', 'B3.4'],
      ['Capture radius', 'How far beside the middle a pin may stand and still slide into the hole. Here about 1 mm.', 'B3.5'],
      ['Spiral search', 'Moving outwards in circles and pressing all the time, until the pin drops.', 'B3.5'],
      ['Back off', 'Take the force away, go back a little, and begin again.', 'B3.6'],
      ['Limit of tries', 'A number, chosen before the start, after which the robot stops and asks.', 'B3.6'],
    ],
    `WORDS OF THIS LECTURE (for reading at home)
Each word stands here with the topic in which it is explained. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Pushing and friction', ids: ['mason1986', 'mason2001', 'lynch1996', 'goyal1991', 'zhou2016', 'yu2016', 'howe1996', 'popov2017', 'stewart1996', 'anitescu1997', 'erdmann1988', 'dafle2014', 'hogan2020'] },
      { head: 'Touch and slip', ids: ['johansson1984', 'johansson1987', 'johansson2009', 'carey2020', 'howe1989', 'yuan2015', 'dong2017', 'chen2018', 'romano2011'] },
      { head: 'Putting things in, planning, learning', ids: ['whitney1982', 'whitney2004', 'lozano1984', 'chhatpar2001', 'newman2001', 'kimble2020', 'posa2014', 'pang2023', 'lee2019touch', 'luo2025'] },
      { head: 'Further reading', ids: ['lynch2017', 'siciliano2016'] },
      {
        head: 'Models and pictures',
        ids: [['menagerie', 'Shadow Hand in the title picture and on the topic slides']],
        lines: [
          'All pictures, animations and measurements are our own. The licence of the hand is in the README of this lecture.',
          'Simulation of the exercise: Webots R2027a, Cyberbotics Ltd.',
        ],
      },
    ],
    `SOURCES
Every source was opened for this lecture. Where we read only the summary of a paper, the facts file of the lecture says so (source/B3/B3_facts_and_sources.md).`,
  );
};
