// E2, opening, E2.1 (distance, readable motion, trust) and E2.2 (moving and working among people)
module.exports = async (H, { N, C, M }) => {
  const { D, pres, X, A, G, S, tb, W, src, cap, opener, fig, pic, bars, steps, formula, cites, box, big, rows, lines, DAMB } = H;
  const w = (k) => M[k].webots;
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    'Who goes first?',
    ['Introduction to Robotics, lecture E2', 'How does a robot behave so that people feel well beside it and understand it?', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture: evening in a library. A cart brings books back to the shelves, and a student walks towards it. The orange shape on the floor is the space that the student needs. The teal line is the way that the cart has planned; the cart shows it on the floor.

Ask before you say anything: "Who will step aside, and how do the two agree on it?" People solve this problem many times a day without a word, and most of us cannot say how. A robot needs an answer that can be written down.

HOW THE LECTURE IS DIVIDED
E2.1 distance, readable movement, trust. E2.2 moving among people. E2.3 speech and gestures. E2.4 steering together. E2.5 robots that touch us. E2.6 a small study with people.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (E2.G1 to E2.G14) are for readers who want formulas, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (2 min)
Total: about 190 minutes. Opening 10, E2.1 23, E2.2 38, E2.3 30, E2.4 17, E2.5 15, E2.6 27, exercise and end 30. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: the opening, E2.1, E2.2 and the exercise (about 80 minutes); then E2.3 to E2.6 and the end (about 110 minutes).

SHORT VERSION (about 65 minutes): the opening; E2.1 without the slide on several studies; E2.2 up to "The way of the robot changes the way of the person"; the exercise; the sentences to take home.

THE EXAMPLE is the library cart of the title picture. The cart and the library are invented. The exercise of this week uses the same cart.

WHERE THE NEIGHBOURS ARE: safety standards, law and responsibility in E3. Predicting people from sensor data in C3.8. Giving way to a push in B2. Surgery, training after an illness, exoskeletons and prostheses in E7.`,
  );
  H.roadmap(
    s,
    [
      ['E2.1', 'How close is too close, and what will it do next?', 'Distance, movement that people can read, trust', '23 min', X.S],
      ['E2.2', 'How does a robot move through a room full of people?', 'Politeness, prediction, making room', '38 min', X.A],
      ['E2.3', 'How do we talk to each other?', 'Speech, pointing, asking back, and people who do not speak or hear', '30 min', X.T],
      ['E2.4', 'What if a person and a robot steer together?', 'Sharing control, delay, one helper', '17 min', X.INK],
      ['E2.5', 'What changes when a robot touches somebody?', 'Announcing, few buttons, help that goes away', '15 min', X.OK],
      ['E2.6', 'How do I find out what people really think?', 'A small study: plan, answers, chance, permission', '27 min', X.G],
    ],
    12.13, 0.78, 0.89, 1.32,
  );

  s = D.slide(
    'Text left',
    'A person is not a box',
    [
      'The library cart meets five people. For a planner without manners they are moving boxes.',
      'In the upper corridor the cart touches nobody in this run. Its smallest gap is 12 cm.',
      'In the lower corridor the same cart plans with one more rule: **being close to a person is unpleasant for the person**. Now the smallest gap is 52 cm.',
      'And a person does something that no box does: the person **reacts** to the robot.',
    ],
    `A PERSON IS NOT A BOX (2 min)
Both corridors come from the exercise of this week: the same cart, the same five people, the same speed limit.

Above: POLITE = 0. The planner avoids collisions and ignores discomfort. Smallest gaps: ${w('1 polite 0').situations.map((q) => Math.round(q.gap * 100) + ' cm').join(', ')}. Comfort ${w('1 polite 0').comfort} of 10 points, arrival after ${w('1 polite 0').time} s.
Below: POLITE = 1. Gaps: ${w('2 polite 1').situations.map((q) => Math.round(q.gap * 100) + ' cm').join(', ')}. Comfort ${w('2 polite 1').comfort}, arrival after ${w('2 polite 1').time} s.

The points for comfort are invented for the exercise. They follow the ideas of this lecture, but no real person was asked.

ASK: "Would you call the upper cart safe? Would you like to stand there?" Two different questions. One run without a contact, with invented people, proves nothing about safety, and 12 cm at 1 m/s leaves no time to stop. Safety is lecture E3. Today is about the second question.

NOTHING IN THIS LECTURE PROTECTS PEOPLE. Politeness, prediction and signals make a robot pleasant and easy to understand. Protection comes from a risk assessment and from a separate, tested safety function that stops the robot in time (E3). Say this once now, and again when the class wants to try something with a real robot.

The last sentence on the slide carries the whole topic E2.2: the robot changes what the person does, and the person changes what the robot should do.`,
  );
  await pic(s, G + 'E2_slide03_opening_two.gif', 'Two corridors from above. Above, the cart passes five people very closely. Below, it keeps more distance', { cap: 'Grey circles: 60 cm. The numbers: smallest gap until this moment.', key: 'Arriving without a collision is the minimum. **People also want to feel well.**', src: 'Own simulation with invented people (exercise E2)' });

  s = D.slide(
    'Title only',
    'One day of the library cart',
    null,
    `THE EXAMPLE OF TODAY (3 min)
Six scenes, one for each topic. Go through them quickly and let the class name the problem in each picture.

1. 09:10. Somebody comes towards the cart. Who goes left? (E2.1)
2. 10:50. The lectures are over. Six people at once. Can the cart still move? (E2.2)
3. 12:00. "That red one, please." Which red one? (E2.3)
4. 14:20. A threshold at a door. The cart does not dare to cross it. A helper takes over, two floors away. (E2.4)
5. 15:30. A visitor wants a book from the top shelf. The arm hands it over. (E2.5)
6. 17:00. "Did you like the robot?" Everybody says yes. Is it true? (E2.6)

ASK: "Which of these six is the hardest for a robot today?" There is no agreed answer. Let two groups defend different choices.

The scenes are rendered for this course, and the library is invented.`,
  );
  {
    const q = [
      ['09:10  E2.1', 'Who goes left?', X.S, 'Cart and a walking person in front of a book shelf'],
      ['10:50  E2.2', 'Six people at once', X.A, 'Cart among six walking people'],
      ['12:00  E2.3', '“That red one, please.”', X.T, 'A person points at a book in the shelf'],
      ['14:20  E2.4', 'A threshold. Help!', X.INK, 'Cart in front of a threshold at a door, a helper at a laptop'],
      ['15:30  E2.5', 'A book, handed over', X.OK, 'The arm of the cart hands a book to a person in a wheelchair'],
      ['17:00  E2.6', '“Did you like it?”', X.G, 'A person with a clipboard, a visitor and the cart'],
    ];
    for (let i = 0; i < 6; i++) {
      const x = 0.6 + (i % 3) * 4.1,
        y = 1.25 + Math.floor(i / 3) * 2.8;
      D.card(s, x, y, 3.93, 2.68);
      await D.fit(s, A + `E2_slide04_opening_day${i + 1}.png`, x + 0.55, y + 0.05, 2.85, 2.05, q[i][3]);
      D.txt(s, q[i][0], { x: x + 0.2, y: y + 2.18, w: 1.55, h: 0.4, fontSize: 15, bold: true, color: q[i][2], valign: 'middle' });
      D.txt(s, q[i][1], { x: x + 1.72, y: y + 2.18, w: 2.15, h: 0.4, fontSize: 14.5, valign: 'middle' });
    }
  }

  D.courseMap(
    'E2',
    `WHERE WE ARE (1 min)
Part E is about robots with people and in the world. E1 looked at many robots together. E2 looks at one robot with people. E3 follows with safety, law and ethics.

What we use today from earlier lectures: the planner that gives every way a cost (C5), prediction of moving people (C3.8), the camera and the microphone as sensors (A3), the arm that gives way (B2). Each is explained again in one sentence where it appears.`,
  );

  // ════════════════ E2.1
  D.section('E2.1 Distance, readable motion, trust', 'E2.1');
  s = opener(
    'E2.1',
    'Will it stop in time?',
    ['How close may a robot come?', 'How do you see what it is going to do?', 'And how much should you trust it?'],
    '23 minutes',
    `TOPIC E2.1 (1 min)
The animation shows the cart and a person who come towards each other. Pause and ask: "What would you look at to decide whether this robot has seen you?" Typical answers: the eyes, the lamp, whether it becomes slower, whether it moves to the side. All of these are channels for a message, and a designer can use them.

Three questions, three parts: distance, readable movement, trust.`,
  );
  await D.fit(s, G + 'E2_slide05_topic1_opener.gif', 5.5, 1.0, 7.25, 5.5, 'The library cart and a person come towards each other');

  s = D.slide(
    'Text left',
    'How close is too close?',
    [
      'Stand up and walk towards a classmate. At some point one of you wants to stop.',
      'The anthropologist Edward Hall described this feeling in 1966 with four zones around a person. The closer the zone, the better the two people know each other.',
      'The space in which other people disturb us is called **personal space**.',
      'Hall watched and interviewed middle-class adults, mainly in the north-east of the United States. Other people have other borders.',
    ],
    `PERSONAL SPACE (3 min)
Do it in the class, without a robot: two volunteers, one stands, one walks slowly. The standing person says stop. Measure with a tape. Let people volunteer; somebody who does not want to take part says no without a reason.

HALL'S ZONES, with his own numbers in feet: intimate up to 1.5 feet (0.46 m), personal up to 4 feet (1.2 m), social up to 12 feet (3.7 m), public beyond.

CAREFUL: Hall himself wrote that his observations come from one group of people in one region. The numbers are printed in many robotics papers as if they were constants of nature. They are a description of 1966.

COMFORT IS NOT PROTECTION: "let people change it" means the distance at which a person feels well. The distance that protects a person from an injury comes from the risk assessment (E3). No visitor and no menu makes it smaller.

A robot adds more questions: how large is it, how fast, how loud, from which side does it come, and does the person know it?`,
  );
  await fig(s, A + 'E2_slide06_topic1_hall.png', 'Four zones around a person: intimate to 0.46 m, personal to 1.2 m, social to 3.7 m, public beyond', { cap: 'Four zones after Hall. The person looks to the right.', key: 'One number for all people does not exist. **Ask, measure, and let people change it.**', src: `Source: ${cites('hall1966')}` });

  s = D.slide(
    'Title only',
    'Two studies and one setting: three different distances',
    null,
    `WHAT STUDIES MEASURED (2 min)
Read the table row by row and always ask: who was asked, where, and how?

ROW 1. Sorokowska and many colleagues, 2017: 8,943 people in 42 countries, 391 of them in Türkiye. They made a pencil mark on a drawing with two figures, on a scale from 0 to 220 cm. Means over all countries: 135 cm for a stranger, 92 cm for somebody they know, 32 cm for a close person. Nobody stood in front of anybody. The differences between countries were large.

ROW 2. Lehmann, Rojik and Hoffmann, 2020, at a university in Prague: 40 people walked up to a small robot (NAO) that stood on a table at the height of their eyes. Mean 48 cm, standard deviation 11 cm. The three behaviours of the robot made no measurable difference.

ROW 3. The exercise: we chose 80 cm. It is a value for comfort, to start with and to change. It says nothing about the distance that a real robot needs to stop.

WHAT YOU MAY CONCLUDE: distances depend on the relation, on the robot, on the task and on the way of measuring. You may not conclude "people let small robots come to 48 cm". It was one robot, one room, 40 people.`,
  );
  D.table(
    s,
    [
      ['Who and where', 'How it was measured', 'Result (mean)'],
      ['8,943 people in 42 countries, 391 of them in Türkiye', 'a pencil mark on a drawing with two figures', 'stranger **135 cm**, known person **92 cm**, close person **32 cm**'],
      ['40 people in Prague', 'they walked up to a small robot on a table', '**48 cm**, and very different from person to person'],
      ['our library cart', 'not measured: a value to start with', '**80 cm**, and people can change it'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.2, 4.0, 3.93], fs: 17, rowH: [0.5, 1.05, 0.95, 0.95] },
  );
  D.card(s, 0.6, 5.3, 12.13, 0.95);
  D.txt(s, 'Before you use such a number, ask **who** took part, **where**, and **how** it was measured. On your own robot this distance for **comfort** can be a setting. The distance that **protects** people comes from the risk assessment (E3).', { x: 0.88, y: 5.3, w: 11.6, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `Sources: ${cites('sorokowska2017', 'lehmann2020')}`, 0.6, 6.45);

  s = D.slide(
    'Text left',
    'The space is an egg, and it grows with speed',
    [
      'A person who walks needs more room in front than behind. A surprise from the front is a collision.',
      'So planners often use a shape like an egg, with the thick end in the direction of walking.',
      'The faster the person walks, the longer the egg.',
      'For the planner the egg is a map of **cost**: the middle is expensive, the edge is cheap.',
    ],
    `THE EGG (2 min)
The animation changes the walking speed from 0 to 1.4 m/s and back. In front the egg grows from 0.9 m to 2.3 m; behind it stays at 0.5 m.

These sizes are values that WE chose for the drawing. Planners in the literature use similar shapes with other sizes (Kirby 2010 is an early example). E2.G1 has the formula and shows how to learn the values from the way people walk.

COST: C5 introduced it. Every way gets a number, and the planner takes the way with the smallest number. Lost time costs. Now unpleasant closeness costs too.

ASK: "Does somebody in a wheelchair have the same egg?" The body is wider and longer, a wheelchair needs room to turn, and it cannot step sideways. The shape must fit the person, so a robot should not assume walking people only.`,
  );
  await pic(s, G + 'E2_slide07_topic1_zone.gif', 'A walking person from above with an egg-shaped orange zone that grows with speed', { key: 'The planner sees a map of cost. **People see good manners.**', cap: 'Our own drawing. The sizes are chosen, and they are not measured.' });
  D.deeper(s, 'E2.G1', 'Comfort as a cost');

  s = D.slide(
    'Text left',
    'Can you see where it is going?',
    [
      'Two shelves, A and B. The cart starts below and drives to shelf B. When do you know it?',
      'On the left it takes the **shortest way**. It is efficient, but for a long time it could be going to A.',
      'On the right it turns a little **too far** to the right at the beginning. Its way is 3% longer.',
      'The bar shows how sure a computed observer is. The right cart is understood earlier.',
    ],
    `READABLE MOVEMENT (2 min)
Cover the bars first and let the class call out "now!" for each cart. Then show the bars.

The observer is a calculation, not a person: at each moment it asks "for which shelf would this way so far be a sensible way?" A way that would be a strange detour to A speaks for B.

NUMBERS OF OUR MODEL: after 30% of the way the observer is 69% sure on the left and 87% sure on the right. It reaches 90% after 57% of the way on the left and after 36% on the right. The way is 3% longer.
THE FIRST PICTURE shows this moment, 30% of the way.

People do the same when they carry something heavy together or play football: they show with the whole body where they are going.`,
  );
  await pic(s, G + 'E2_slide08_topic1_legible.gif', 'Two carts drive to shelf B. The left one takes the straight way, the right one swings out to the right and is understood earlier', { cap: 'Own calculation. The bar belongs to a computed observer.' });

  s = D.slide(
    'Title only',
    'A small detour tells the goal early',
    null,
    `LEGIBLE MOVEMENT, AND A STUDY (2 min)
The word is LEGIBLE: easy to read. Anca Dragan and colleagues separated two things in 2013. PREDICTABLE: I know the goal, and the movement is the one I expect. LEGIBLE: I do not know the goal, and the movement tells me early.

THE STUDY of 2015: 18 people from one town in the United States worked together with a robot arm on tea orders. Each person saw all three kinds of movement (functional, predictable, legible). With the legible one the time until the person knew what to do was 33% shorter than with the predictable one. The time for the whole task was also shorter on average, but this difference can be chance (p = .27; E2.6 explains such numbers). 12 of 18 people preferred the legible movement.

So the full report has two halves: understanding came earlier, and a faster task was not shown.

LIMIT: legible movement works when there are few possible goals and somebody is watching. An exaggerated curve in a crowd confuses others.`,
  );
  big(s, 0.6, 1.4, 3.85, '33% less time', 'until the person knew the goal, compared with the expected movement', X.S, 1.5);
  big(s, 4.74, 1.4, 3.85, '12 of 18', 'people liked this movement best, out of three', X.OK, 1.5);
  big(s, 8.88, 1.4, 3.85, 'not shown', 'that the whole task becomes faster', DAMB, 1.5);
  D.txt(
    s,
    [
      'Movement that shows its goal early is called **legible**: easy to read. It costs a small detour.',
      'In a study in 2015, 18 people worked with a robot arm that moved in three different ways. With the legible one they saw earlier where the arm was going.',
      'The whole task was not clearly faster. Report both halves.',
    ],
    { x: 0.6, y: 3.25, w: 12.13, h: 2.3, fontSize: 19, paraSpaceAfter: 10 },
  );
  D.card(s, 0.6, 5.6, 12.13, 0.72);
  D.txt(s, 'The library cart can do the same: go to its side **early**.', { x: 0.88, y: 5.6, w: 11.6, h: 0.72, fontSize: 18, valign: 'middle' });
  src(s, `Source: ${cites('dragan2015')}. The idea: ${cites('dragan2013')}`, 0.6, 6.45);
  D.deeper(s, 'E2.G2', 'Legible movement');

  s = D.slide(
    'Title only',
    'What a robot can say without a word',
    null,
    `SIGNALS (3 min)
Go through the rows and let the class find an example for each: a car, a lift, a washing machine, a dog.

TWO RULES
1. Two channels for each important message, because every row has somebody who misses it. A person who is blind does not see the arrow. A person who is deaf does not hear the beep. A person who looks at a phone misses both and still notices when the robot becomes slower.
2. The signal must come from the plan. If the arrow on the floor is drawn by one program and the wheels follow another one, the arrow will lie one day. In our cart the arrow shows the way that the planner has chosen, so a new plan changes both.

A SIGNAL MUST ALSO BE EARLY. The exercise shows it: if the cart plans with a person only from 2 metres on, the first person gives 4.9 points for comfort; from 8 metres on it is 8.0.

QUESTION: "Eyes on a robot: helpful or a trick?" Eyes that look where the robot will go help. Eyes that look at you although the camera is somewhere else promise something wrong.`,
  );
  D.table(
    s,
    [
      ['Channel', 'Example on the cart', 'Good for', 'Who misses it'],
      ['Movement', 'goes to its side early, becomes slower', 'everybody who can see or feel it', 'somebody who looks away'],
      ['Light on the floor', 'an arrow shows the next 3 metres', 'round corners, in noisy rooms', 'blind people; everybody in the sun'],
      ['Sound', 'a soft tone before it starts', 'people who look elsewhere', 'deaf people; everybody in noise'],
      ['Words', '“I am turning left.”', 'rare or unusual things', 'people who speak another language'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 3.9, 3.1, 2.93], fs: 17, rowH: [0.48, 0.68, 0.68, 0.68, 0.68] },
  );
  rows(s, [['Two channels', 'Use at least two for every important message.', X.S], ['From the plan', 'The arrow must show what the planner has decided.', X.T]], 0.6, 4.95, 12.13, 0.72, 0.12, 2.4, { f1: 18, f2: 17 });

  s = D.slide(
    'Text left',
    'Trust should fit the robot',
    [
      'Trust is a feeling about a machine: “it will do this well”. It can be too small or too large.',
      '**Too little:** people do not use a robot that works.',
      '**Too much:** people stop watching a robot that sometimes fails.',
      'The aim is a trust that **fits** what the robot can do. Researchers call it **calibrated trust**.',
      '“More trust” is a bad goal for a designer. “The right trust for this task” is a good one.',
    ],
    `CALIBRATED TRUST (2 min)
The picture has two axes: what the robot can do, and how much people trust it. On the line both fit. Above the line: too much trust. Below: too little.

Lee and See (2004) is the classic paper. They write about automation in general: autopilots, alarms, factories.

WHAT HELPS PEOPLE TO JUDGE A ROBOT
1. Say what it can do and what it cannot do, before the first use. "I bring books on this floor. I cannot use stairs."
2. Show when it is unsure: slower, a question, a different light.
3. Explain a failure at once, in one sentence, with what happens next. "I lost the map. I am waiting for a helper."

EXAMPLE for a place on the picture: ask the class where they would put a satnav, an automatic door, a language model, and why.

Trust also belongs to a task: a cart may be good at finding the shelf and bad at noticing a suitcase.`,
  );
  {
    const x0 = 6.7, y0 = 5.75, L = 4.35;
    // the line from the lower left to the upper right
    s.addShape(S.rect, { x: x0, y: y0 - L, w: L * 1.32, h: L, fill: { color: X.LT }, line: { type: 'none' }, objectName: 'field' });
    D.line(s, x0, y0, x0 + L * 1.32, y0 - L, { color: X.OK, w: 14 });
    D.line(s, x0, y0, x0 + L * 1.32 + 0.15, y0, { arrow: true, w: 3, color: X.INK });
    D.line(s, x0, y0, x0, y0 - L - 0.12, { arrow: true, w: 3, color: X.INK });
    D.txt(s, 'what the robot can do', { x: x0, y: y0 + 0.08, w: L * 1.32, h: 0.35, fontSize: 16, bold: true, align: 'center' });
    D.txt(s, 'trust', { x: x0 - 0.95, y: y0 - L, w: 0.8, h: 0.35, fontSize: 16, bold: true, align: 'right' });
    D.txt(s, ['**Too much trust**', 'people stop watching'], { x: x0 + 0.35, y: y0 - L + 0.35, w: 2.7, h: 0.8, fontSize: 17, color: 'B03A2E' });
    D.txt(s, ['**Too little trust**', 'people do not use it'], { x: x0 + 3.15, y: y0 - 1.35, w: 2.5, h: 0.8, fontSize: 17, color: X.T });
    D.txt(s, '**It fits**', { x: x0 + 2.05, y: y0 - 2.75, w: 1.3, h: 0.35, fontSize: 17, color: X.INK, align: 'center' });
  }
  src(s, `After ${cites('lee2004')}. Own drawing`, 5.7, 6.45, 7.03);

  s = D.slide(
    'Text left',
    'One failure, two stories',
    [
      'A counter keeps the trust. Every good ride adds one point. One failure counts like five good rides.',
      'The failure comes in ride 2, or in ride 20. In both stories 29 of 30 rides are good.',
      'With the early failure it takes until ride 24 to reach 80% again.',
      'The late failure costs little, because 19 good rides stand against it.',
      'The rule is invented. Whether people count like this must be asked in a study.',
    ],
    `ONE FAILURE, TWO STORIES (3 min)
THE RULE: trust = (good + 1) / (good + 5 × bad + 2). Without any ride it gives 50%. The factor 5 is our choice, and so is the whole rule.

NUMBERS: with a failure in ride 2 trust falls from 67% to 25% and passes 80% in ride 24. With a failure in ride 20 it falls to 77%. After 30 rides both are at 83%.

WHAT IT IS GOOD FOR: a model like this makes a prediction that can be tested: early failures should hurt longer. It is a hypothesis. In E2.6 we see how to test one.

CONSEQUENCE for a demonstration, if the rule is right: show first what works surely, and say before the first ride what can go wrong.

ASK: "How do you count yourself? A shop app that crashed on the first day?" The students have good stories.

CALCULATE: after 4 good rides and 1 failure: (4+1)/(4+5+2) = 45%.`,
  );
  lines(s, [...Array(31).keys()], [['failure in ride 2', N.trust.early, 'a'], ['failure in ride 20', N.trust.late, 't'], ['no failure', N.trust.none, 'g']], 5.7, 1.3, 7.03, 4.2, { title: 'Trust in percent, after each ride', xt: 'Ride', xu: 5, xf: '0', lo: 0, hi: 100, unit: 20, alt: 'Three curves of trust over 30 rides: an early failure keeps trust low until ride 24' });
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  D.txt(s, 'First impressions may last long. **Show the sure things first.**', { x: 5.95, y: 5.6, w: 6.5, h: 0.8, fontSize: 18, valign: 'middle' });
  src(s, 'Own model with an invented rule', 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'Follow me to the exit',
    null,
    `TOO MUCH TRUST: A REAL STUDY (3 min)
Robinette, Li, Allen, Howard and Wagner, 2016, at a university in the United States.

WHAT HAPPENED: 26 people, almost all students, followed a robot to a meeting room. For half of them the robot guided badly on the way: it went into a wrong room first. (Only 4 of these 13 called it a bad guide afterwards.) Then artificial smoke filled the corridor, and it set off a real smoke detector. Nobody had told the people that an emergency would come. The robot now stood in the corridor, with its sign lit, and pointed with both arms to a back doorway. All 26 went that way. The known way out was the main entrance through which they had come in, and a green exit sign pointed there; three people noticed it.
WHAT DID NOT HAPPEN: nobody left the building behind the robot. As soon as the choice of a person was clear, an experimenter stopped this person and explained that the alarm belonged to the study. Behind the doorway lay a storage room, hidden by a curtain. So the study measured a choice of direction.

HOW SURE IS "ALL"? With 26 of 26 the true share in such a group lies between 87% and 100% (95% interval, Wilson). For other people, buildings and robots the study says nothing directly. And 58% of the participants said afterwards that the emergency had seemed hardly real to them.

THE FOLLOW-UP with other failures had 5, 5 and 6 people. That is too few for percentages, so it is not on the slide.

THE AUTHORS call it OVERTRUST. One idea from their discussion: people may see the robot as an authority.

ETHICS: an ethics committee had approved the study, a fire marshal of the university guided it, people with certain illnesses could not take part, and all were told the truth at once afterwards. Never play a false alarm with a class: somebody can get hurt or badly frightened. More in E2.6.

QUESTION: "What should a robot do in an emergency if it is not sure of the way?" Say so, clearly, and send people to the marked exit.`,
  );
  D.card(s, 0.6, 1.4, 5.0, 4.35, { fill: X.DK });
  D.txt(s, '26 of 26', { x: 0.85, y: 1.65, w: 4.5, h: 1.0, fontSize: 54, bold: true, color: X.P, valign: 'middle' });
  D.txt(s, 'people went where the robot pointed, to a doorway they did not know, when smoke filled the corridor and an alarm sounded.', { x: 0.85, y: 2.8, w: 4.5, h: 1.3, fontSize: 20, color: X.W });
  D.txt(s, '13 of them had seen the same robot make a mistake a few minutes before.', { x: 0.85, y: 4.3, w: 4.5, h: 1.2, fontSize: 18, color: 'C9D2DA' });
  D.txt(
    s,
    [
      'In a study in the United States (2016) a robot guided people to a room. Then came smoke and an alarm. Nobody had told them that this belonged to the study.',
      'The marked exit was the way they had come in. The robot pointed to another doorway, and everybody chose it.',
      'Almost all were students. Still a warning: **people may follow a robot even after they saw it fail.**',
      'A robot that guides people must say when it does not know the way.',
    ],
    { x: 5.95, y: 1.45, w: 6.78, h: 4.3, fontSize: 19, paraSpaceAfter: 11 },
  );
  src(s, `Source: ${cites('robinette2016')}`, 0.6, 6.1);

  // ════════════════ E2.2
  D.section('E2.2 Moving and working among people', 'E2.2');
  s = opener(
    'E2.2',
    'After you!',
    ['What does politeness cost?', 'How do two agree who goes first?', 'And how do they share a table?'],
    '38 minutes',
    `TOPIC E2.2 (1 min)
C5 gave the robot a planner: every possible way gets a cost, and the cheapest way wins. A wall is forbidden, and a detour costs time. This topic adds people to that cost, and then it finds out that a cost is not enough, because people react.`,
  );
  await D.fit(s, G + 'E2_slide13_topic2_opener.gif', 5.5, 1.0, 7.25, 5.5, 'The library cart drives between walking people');

  s = D.slide(
    'Text left',
    'Politeness takes time. How much?',
    [
      'The planner compares ways on a scale with two sides.',
      'On one side: the time that the **robot** loses with a detour.',
      'On the other side: how unpleasant the way is for the **people**.',
      'One number decides how heavy the second side is. In our program it is called **POLITE**.',
      'With POLITE = 0 people are boxes. With a huge value the robot does nothing that could disturb somebody, not even its work.',
    ],
    `A SCALE WITH TWO SIDES (2 min)
In words: cost of a way = lost time of the robot + POLITE × discomfort of all people.

The formula stands in the program of the exercise in one line. It adds up the discomfort of every person at every moment of the planned way.

THE SCALE IS SIMPLIFIED. The planner of the exercise has a few more small costs: for changing the lane, for leaving the middle, and for passing on the side that people do not expect. And it throws away every way that comes closer than about 10 cm. So even with POLITE = 0 the cart has a few habits.

WHO SETS "POLITE"? Not the programmer alone. In a hospital at night, in a warehouse and in a kindergarten the right value is different. Ask the people who walk there, and the ones who wait for the books.

A HIDDEN QUESTION: whose discomfort counts? If the robot only knows the discomfort of people whom its camera finds, somebody in a wheelchair who is detected badly has a discomfort of zero for the planner. Good manners begin with seeing everybody.`,
  );
  {
    // a pair of scales from shapes
    D.line(s, 9.2, 1.75, 9.2, 5.0, { w: 7, color: X.INK });
    D.line(s, 8.2, 5.05, 10.2, 5.05, { w: 9, color: X.INK });
    D.line(s, 6.75, 2.3, 11.65, 1.75, { w: 7, color: X.INK });
    D.dot(s, 9.02, 1.83, 0.36, X.P);
    [[6.75, 2.3, X.A], [11.65, 1.75, X.T]].forEach(([x, y, c]) => {
      D.line(s, x, y, x - 0.85, y + 1.25, { w: 2.5, color: X.G });
      D.line(s, x, y, x + 0.85, y + 1.25, { w: 2.5, color: X.G });
      s.addShape(S.roundRect, { x: x - 1.05, y: y + 1.25, w: 2.1, h: 0.16, rectRadius: 0.08, fill: { color: X.INK }, line: { type: 'none' }, objectName: 'Pan' });
    });
    box(s, 'lost time', 'of the robot', 5.95, 2.75, 1.6, 0.78, X.A, { fs: 16, fs2: 14 });
    box(s, 'discomfort', 'of the people', 10.85, 2.2, 1.6, 0.78, X.T, { fs: 16, fs2: 14 });
    D.txt(s, '× POLITE', { x: 10.85, y: 3.25, w: 1.6, h: 0.4, fontSize: 18, bold: true, color: X.T, align: 'center' });
  }
  D.card(s, 5.7, 5.55, 7.03, 0.9);
  D.txt(s, '**cost of a way** = lost time + POLITE × discomfort. The cheapest way wins.', { x: 5.95, y: 5.55, w: 6.55, h: 0.9, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'How unpleasant is the cart right now?',
    [
      'The exercise needs a number for **discomfort**. Ours has two parts:',
      '- **Closeness:** 1 when the cart touches the person, 0 outside the personal space. Here 0.8 m, in front of the person 30% more: 1.04 m.',
      '- **Speed:** a fast cart is worse than a slow one at the same distance.',
      '**discomfort = max(0, 1 − gap / space) × (0.5 + speed)**, speed in m/s. In our example half the speed takes away a third, and double the distance more than half.',
    ],
    `A WORKED EXAMPLE (3 min)
Write it on the board. The person looks at the cart. Personal space 0.8 m, in front 30% more: 1.04 m.

CLOSENESS = 1 − gap / space. With a gap of 0.40 m: 1 − 0.40/1.04 = 0.615.
SPEED PART = 0.5 + speed. At 0.8 m/s: 1.3. At 0.4 m/s: 0.9.
DISCOMFORT = 0.615 × 1.3 = 0.80. With half the speed 0.615 × 0.9 = 0.55. With a gap of 0.80 m at 0.8 m/s: closeness 0.231, and 0.231 × 1.3 = 0.30. (Round only at the end: 0.62 × 1.3 would give 0.81.)

The formula in the program: max(0, 1 − gap/room) × (0.5 + speed).

EVERYTHING IN IT IS A CHOICE: the 0.8 m, the 30%, the 0.5. In experiment 6 of the exercise the students write their own function. And only a study with people can say which function is right.

ASK: "What is missing in this function?" Good answers: sound, size, coming from behind, whether the person has seen the cart, whether the person can step aside at all.`,
  );
  await pic(s, A + 'E2_topic2_discomfort.png', 'A person and a cart in three meetings: gap 40 cm at 0.8 metres per second gives 0.80, at 0.4 metres per second 0.55, gap 80 cm at 0.8 metres per second 0.30', { cap: 'The function of the exercise. Orange cloud: closeness alone.', key: 'Slower helps. **More distance helps more.**' });

  s = D.slide(
    'Text left',
    'Four runs, three values of POLITE',
    [
      'A corridor of 28 metres and five people: one comes towards the cart, one reads at the shelf, two talk, one walks slowly ahead.',
      'We run the same program with POLITE = 0, 1, 10, and 10 again.',
      'In the last run a blocked cart may also ask: “Excuse me, may I pass?”',
      '**Write down your guess** for each corridor: how does the cart drive, and how long does it need? Without people it is about 28 seconds.',
    ],
    `PREDICT FIRST (2 min)
Give the class one minute. Let them draw the way for POLITE = 1 with a finger in the air.

Collect two guesses for each row: time, and "does it arrive?" Write them on the board. The next slide has the result.

The circles around the people have a radius of 60 cm around the body. The two people who talk stand opposite each other: the space between them is theirs.`,
  );
  await pic(s, A + 'E2_topic2_lanes_question.png', 'Four empty corridors with five people, the cart waits on the left, the results are hidden', { cap: 'The start of all four runs. Grey circles: 60 cm around each person.' });

  s = D.slide(
    'Text left',
    'A little politeness is cheap, too much stops the work',
    [
      '**POLITE = 0:** fast and rude. Gaps of 12 to 20 cm for three of the four situations.',
      '**POLITE = 1:** 0.7 seconds longer, and the points nearly double.',
      '**POLITE = 10:** the cart stops in front of the two people who talk. Every way past them costs more than waiting, so it waits for ever.',
      '**It asks:** the two make room, and the cart arrives after 34.8 seconds.',
    ],
    `RESULT (2 min)
Measured in Webots with the program of the exercise:
POLITE 0: ${w('1 polite 0').comfort} points, ${w('1 polite 0').time} s.
POLITE 1: ${w('2 polite 1').comfort} points, ${w('2 polite 1').time} s.
POLITE 3: ${w('2 polite 3').comfort} points, ${w('2 polite 3').time} s. More politeness without more points.
POLITE 10: ${w('2 polite 10').comfort} points; it stops after ${w('2 polite 10').stopped_at} m and does not arrive. The last situation then counts 0 points. The program ends after 20 seconds without moving. It would stand there for ever, because nothing around it changes any more.
POLITE 10 and it asks: ${w('3 polite 10 asks').comfort} points, ${w('3 polite 10 asks').time} s.

The simulated people follow fixed rules, so the same program gives the same numbers every time. The points are an invention of the exercise.

WHY DOES IT STOP? The planner looks 6 seconds ahead. In these 6 seconds each way past the two people collects more discomfort than standing still loses time.

THE LAST ROW is the bridge to the rest of this topic: the solution came from the people. The planner calculates that people go on as they do now. It did not know that they can make room.`,
  );
  await pic(s, A + 'E2_topic2_lanes_result.png', 'The four corridors with the ways of the cart: 4.3 points and 29.4 seconds, 8.3 points and 30.1 seconds, 6.5 points and not arrived, 8.2 points and 34.8 seconds', { cap: 'Own simulation (exercise E2). Points from 0 to 10, invented for the exercise.' });

  s = D.slide(
    'Text left',
    'Drive to where the person will not be',
    [
      'A person crosses the corridor. Above, the cart avoids the place where the person is **now**. The person walks on, and the two nearly meet.',
      'Below, the cart continues the movement of the person in its head: “same direction, same speed”. It passes **behind**.',
      'This simple guess is called **constant velocity**. For the next one or two seconds it is hard to beat.',
      'The polite way is also the faster one here: 8.7 instead of 10.2 seconds.',
    ],
    `PREDICTION (2 min)
C3.8 showed how a robot sees people and predicts them. Here we use it.

NUMBERS OF THE ANIMATION: above 10.2 s for a way of 8.90 m and a smallest gap of 17 cm, below 8.7 s for 8.70 m and 50 cm. The time comes from waiting, and hardly from the longer way.

SCHÖLLER and colleagues (2020) compared the constant-velocity guess with neural networks on common data sets of walking people. The simple guess was as good as or better than the networks they tested. It is a good first solution and a good yardstick: a new method should beat it.

WHERE IT FAILS: at doors, at corners, when two people greet each other, when a child sees a dog. Then the goal of the person helps: E2.G9 calculates it.`,
  );
  await pic(s, G + 'E2_slide16_topic2_predict.gif', 'Two corridors: above, the cart steers in front of a crossing person; below, it passes behind the person', { cap: 'Own simulation. Violet circles: where the person will probably be.' });

  s = D.slide(
    'Text left',
    'A good guess for two seconds, a bad one for ten',
    [
      'A person walks at 1.4 metres per second. The robot sees the direction with an error of 10 degrees.',
      'After 1 second the guess is 24 cm wrong. After 4 seconds it is almost 1 metre.',
      'And people turn. In the simulation of lecture C3 they walk from goal to goal, and half of the guesses were more than 93 cm wrong after 2 seconds.',
      'So a robot plans with a guess that grows wider, and it makes a **new plan several times per second**.',
    ],
    `HOW FAR CAN YOU SEE INTO THE FUTURE? (2 min)
CALCULATE: way = 1.4 m/s × time. Error = way × 2 × sin(5°) ≈ way × 0.174. After 1 s 0.24 m, after 2 s 0.49 m, after 4 s 0.98 m.

The number from C3.8 (93 cm after 2 s) is the median error in a simulation with 5 people who walk from goal to goal. Both are our own calculations.

1.4 m/s is a usual walking speed. It lies in the range that Bohannon and Williams Andrews (2011) report for healthy adults, 0.94 to 1.43 m/s, depending on the group.

REPLANNING helps against a wrong guess: the cart of the exercise decides about five times per second. C5 has the same idea in the local planner.

NO PROTECTION: every model of how people walk is a guess. A child can turn round within one step. So the prediction makes the way pleasant, and a separate, tested safety function must stop the robot in time when the guess was wrong (E3).`,
  );
  bars(s, ['1 s', '2 s', '4 s'], [['error', [24, 49, 98], X.A]], 5.7, 1.3, 7.03, 4.15, { title: 'Error of the guess in cm (direction 10° wrong)', max: 120, unit: 40, alt: 'Bar chart: 24 cm after 1 second, 49 cm after 2 seconds, 98 cm after 4 seconds' });
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  D.txt(s, '**Predict briefly, look again, plan again.** And a guess protects nobody.', { x: 5.95, y: 5.6, w: 6.5, h: 0.8, fontSize: 19, valign: 'middle' });
  src(s, `Own calculation. Walking speed: ${cites('bohannon2011')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'E2.G3', 'Velocity obstacles');

  s = D.slide(
    'Text left',
    '“After you!” “No, after you!”',
    [
      'You know this dance: both step to the left, both step to the right.',
      'It happens when two agents follow the **same rule at the same moment**. Each one reacts to the other, and neither shows what comes next.',
      'Below, the cart moves to its side early and stays there. The person needs one small step.',
      'The dance ends when both know the **usual side**, when one **moves early**, or when one **waits**.',
    ],
    `THE DANCE (2 min)
Play it with two volunteers: "Both look at the other one, both step at my clap."

The animation is a drawing of the idea with a simple rule for both. Above, both choose the free side at the same moment, four times. Below, the cart decides 6 metres before the meeting.

THREE WAYS OUT
1. An agreed side: in a corridor of the exercise everybody keeps right. A robot must know which side is usual in ITS building, and signs help.
2. Early and clear: move to the side before the other one has to decide, and stay there.
3. One waits: the robot stops, shows it with a light or a word, and the person goes.

A robot is patient, so option 3 costs little when it happens rarely. But a robot that always waits is a robot that does not work in a full corridor. That is the next slide.`,
  );
  await pic(s, G + 'E2_slide18_topic2_dance.gif', 'Above, cart and person step to the same side four times. Below, the cart shows its side early and both pass', { cap: 'A drawing of the idea, with one simple rule for both.' });

  s = D.slide(
    'Text left',
    'The robot that never moves again',
    [
      'A careful planner thinks: “In 2 seconds each person can be anywhere inside a circle.” The circles grow.',
      'It checks 41 straight lanes. After 1 second all are free. After 2 seconds two are left. After 2.1 seconds there is none.',
      'So the planner says stop. And standing still does not help either: the circles reach the waiting cart after 2.9 seconds.',
      'Researchers call this the **freezing robot problem**.',
    ],
    `THE FREEZING ROBOT (3 min)
The upper picture is calculated: five people, each with a circle that grows by 42 cm per second. The cart drives at 0.9 m/s on straight lanes. Free lanes: 41 after 1.0 s, 23 after 1.5 s, 2 after 2.0 s, 0 after 2.1 s. With a slower cart the lanes close later: at 0.3 m/s after 3.0 s.
STANDING STILL: the first circle reaches a cart that waits in the middle after 2.9 s. After 3.8 s every one of the 41 starting places is covered.

"No way" means: none of the 41 straight lanes that this program tested. A curved way or a stop and go could exist for a moment longer. The effect stays the same.

The name comes from Trautman and Krause (2010). Their point: the mistake is in the assumption. The planner treats people as if they did not see the robot. Even a perfect prediction of each single person leads to freezing in a dense crowd.

You saw the same thing with POLITE = 10.

C3.8 has the same problem from the side of the sensors. Here we look for the way out.

ASK before the next slide: "You walk through a full market. Why do you not freeze?"`,
  );
  await pic(s, G + 'E2_topic2_freeze.gif', 'Above, circles around five people grow until no straight lane is free. Below, the people and the cart make room for each other', { cap: 'Above: own calculation. Below: a drawing.', src: `Problem described by ${cites('trautman2010')}` });

  s = D.slide(
    'Title only',
    'People make room, if they understand the robot',
    null,
    `THE WAY OUT (2 min)
In a full market you do not wait for a free lane. You start, slowly, and others move a little. You count on it. Trautman and colleagues put this into a planner (2010, 2015): it predicts the robot and the people TOGETHER, so that a small step of a person is part of the plan.

WHAT THE CART CAN DO TODAY, from cheap to expensive:
1. Drive slowly and visibly in one direction. This is an invitation, and nobody has to accept it.
2. Ask. One sentence, in the languages of the place. The exercise does it with "Excuse me, may I pass?"
3. Choose another way or another time. At 10:50 the corridor is full, at 11:05 it is empty.

THE LIMIT is important. Not everybody can make room: a person with crutches, a person who does not see the robot, a child, somebody who carries a table. So the robot may hope for room, and it must stop in time when it does not get any. That is the job of a separate, tested safety function (E3). The planner with its guesses is no such function, and a low speed alone protects nobody.

A robot that pushes through because "people move anyway" is rude and, for some people, dangerous.`,
  );
  steps(
    s,
    [
      ['Show it', 'Drive slowly in one clear direction. Many people see it and step aside.', X.S],
      ['Ask', '“Excuse me, may I pass?” This solved the traffic jam in the exercise.', X.T],
      ['Try later', 'At 10:50 the corridor is full, at 11:05 it is empty. Books can wait.', X.A],
    ],
    0.6, 1.4, 12.13, 2.5, 0.25, { f1: 20, f2: 18 },
  );
  D.txt(s, 'In a full market you do not wait for a free lane, because others move too. A planner can plan its way **together** with their small steps.', { x: 0.6, y: 4.2, w: 12.13, h: 0.9, fontSize: 19 });
  D.card(s, 0.6, 5.3, 12.13, 1.05, { fill: 'FCE9E4' });
  D.txt(s, '**But not everybody can step aside:** a person with crutches, somebody who does not see the robot, a child. A separate, tested safety function must stop the robot in time.', { x: 0.88, y: 5.3, w: 11.6, h: 1.05, fontSize: 18, valign: 'middle' });
  src(s, `Joint planning: ${cites('trautman2010', 'trautman2015')}`, 0.6, 6.45);

  s = D.slide(
    'Text left',
    'The way of the robot changes the way of the person',
    [
      'The same computed person meets three carts. All pass with a gap of 36 to 42 cm.',
      '**Keeps its line:** the person does all the work and goes 93 cm to the side.',
      '**Moves aside early:** they share the work, 40 cm for the person.',
      '**Changes its mind:** the person turns three times, for a moment comes no step forward, and loses 1.3 seconds.',
      'So “how people walk” depends on the robot beside them. Data from one robot need not fit the next one.',
    ],
    `THE ROBOT CHANGES THE PERSON (3 min)
Hide the numbers on the right and ask: "Which of the three persons is annoyed?" The gap is almost the same in all three meetings. What differs is the work.

THE MODEL: the person looks at the cart five times per second, expects it to go on as in the last 0.4 seconds, and wants 95 cm between the two middles when passing. It is our invention; no real person was measured.
Keeps its line: 93 cm to the side, no stop. Early: 40 cm. Changes its mind: 91 cm, three changes of direction, 1.3 s lost.

TWO CONSEQUENCES
1. A robot that learns from recordings of people learns how people react to the robot in the recordings. A new behaviour of the robot makes new behaviour of the people.
2. The robot can choose its movement FOR its effect. That is useful (make a clear offer) and it can be misused (push people aside because it works).

Sadigh and colleagues (2016) showed the effect with 10 people in a driving simulator: a computer-driven car chose its movements so that the person slowed down or went first at a crossing, and the people did. E2.G4 has the calculation and the ethical limit.`,
  );
  await pic(s, G + 'E2_topic2_people_react.gif', 'A person meets a cart that keeps its line, one that moves aside early, and one that changes its mind three times. Way of the person in violet', { cap: 'Own model. Violet: the person. Orange: the cart.' });
  D.deeper(s, 'E2.G4', 'Interaction and games');

  s = D.slide(
    'Title only',
    'Six situations that no map contains',
    null,
    `CLASS EXERCISE (4 min)
Six groups, one situation each. Two minutes: "What should the cart do, and how can it recognise the situation?" Then one sentence per group. The next slide has possible answers.

1 a queue at a desk. 2 a blind corner. 3 two people who talk. 4 a narrow door. 5 a person with a white cane. 6 somebody who runs.

QUESTION FOR FAST GROUPS: "Which two rules can contradict each other?" For example: keep to the right, and give room to a person who also walks on the right.`,
  );
  await D.fit(s, A + 'E2_slide20_topic2_six.png', 0.6, 1.25, 9.6, 4.8, 'Six sketches from above: queue, blind corner, two people talking, narrow door, person with a white cane, somebody runs');
  D.card(s, 10.4, 1.25, 2.33, 4.8, { fill: X.DK });
  D.txt(s, ['**Your task**', 'What should the cart do?', 'How does it **recognise** the situation?', 'Which mistake is worse here: too shy or too bold?'], { x: 10.62, y: 1.45, w: 1.95, h: 4.4, fontSize: 17, color: X.W, paraSpaceAfter: 12 });
  D.txt(s, 'Positions are not enough. In each picture the robot must understand **what people are doing**.', { x: 0.6, y: 6.2, w: 12.1, h: 0.4, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Six situations: possible answers',
    null,
    `POSSIBLE ANSWERS (3 min)
Compare with the answers of the groups. Other answers can be as good, if the group can say why.

1 Queue: people in a line, small equal gaps, all face the desk.
2 Corner: the map says where the cart cannot see. No camera needed for this one.
3 Two people talk: they stand still and face each other. The space between them is theirs.
4 Door: the gap is smaller than person plus cart. Wait at the side, never in the door.
5 White cane: this person does not see the arrow and the light. A sound and words help. Speak to the person, and do not touch the person or the cane. Hard to recognise, because training pictures contain few people with a cane. A good test set has them.
6 Somebody runs: stop early, stand still, be easy to avoid.

STATE OF DECEMBER 2026: models that connect pictures and language are tested for this. In the benchmark SocialNav-SUB (2025) the best model tested was still below a simple rule-based program and below the agreement among people. New models appear every few months, so check again.`,
  );
  D.table(
    s,
    [
      ['Situation', 'What the cart does', 'How it can recognise it'],
      ['1  a queue', 'goes to the end', 'people in a line'],
      ['2  a blind corner', 'slower, away from the corner, a soft tone', 'the map shows what it cannot see'],
      ['3  two people talk', 'goes around them', 'they stand and face each other'],
      ['4  a narrow door', 'waits at the side', 'too narrow for both'],
      ['5  a white cane', 'stops, says who and where it is', 'camera; hard, few examples'],
      ['6  somebody runs', 'stops early', 'speed of the person'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 4.8, 4.63], fs: 17, rowH: [0.46, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'Models for pictures and words are being tried. In a test of 2025 the best one was behind a simple rule-based program.', { x: 0.6, y: 5.8, w: 12.13, h: 0.65, fontSize: 17 });
  src(s, `Test SocialNav-SUB: ${cites('munje2025')}. State: December 2026`, 0.6, 6.55);

  s = D.slide(
    'Title only',
    'What is a good social robot?',
    null,
    `THREE COLUMNS (2 min)
One number is not enough, because the three columns can move in different directions. With POLITE = 10 the people whom the cart meets have more room than with any other value, and the cart never arrives. (The points of our exercise mix the first two columns: a meeting that never happens counts 0. So this run gets only 6.5 of 10 points.)

THE WORK: does it arrive, how long does it need?
THE PEOPLE, FROM OUTSIDE: gaps, speed near people, how often somebody had to step aside or stop. A computer can count these.
THE PEOPLE, FROM INSIDE: how did it feel, did you understand it? Only a person can tell. E2.6 shows how to ask.

In 2025 a large group of researchers (Francis et al.) agreed on eight principles for robots among people, among them safety, comfort, legibility and politeness. Details in E2.G5.

QUESTION: "Which column does a company look at first? Which one does a visitor of the library look at?"`,
  );
  steps(
    s,
    [
      ['The work', ['Does it arrive?', 'How long does it take?', 'How often does it need help?'], X.A],
      ['People, seen from outside', ['How close, how fast near people?', 'Who had to step aside?', 'Who had to stop?'], X.S],
      ['People, asked', ['How did it feel?', 'Did you understand what it wanted?', 'Would you use it again?'], X.T],
    ],
    0.6, 1.4, 12.13, 3.0, 0.25, { f1: 19, f2: 18 },
  );
  D.txt(s, 'The three can disagree. A cart with POLITE = 10 keeps the largest gaps, and it never arrives. A cart with POLITE = 0 arrives first, and somebody has to step aside.', { x: 0.6, y: 4.7, w: 12.13, h: 0.75, fontSize: 19 });
  D.card(s, 0.6, 5.6, 12.13, 0.75);
  D.txt(s, 'A computer can count the first two columns. For the third you have to **ask people**.', { x: 0.88, y: 5.6, w: 11.6, h: 0.75, fontSize: 19, valign: 'middle' });
  D.deeper(s, 'E2.G5', 'Measuring, state of 2026');

  s = D.slide(
    'Text left',
    'Two pairs of hands at one table',
    [
      'Now the cart stands still, and its arm sorts books on a table. A visitor reaches in from the other side.',
      'The arm watches the distance to the hand, dashed in the picture. When the hand comes close, the arm becomes slower. Very close, it stops and waits.',
      'The hand leaves, and the arm speeds up again, softly.',
      'These are good manners: **keep distance, be readable, let the person go first.** They do not protect the hand. That needs a separate, tested safety function (E3).',
    ],
    `ONE TABLE (2 min)
The curve below the table is the speed of the arm in percent of its usual speed. In the animation the arm is slower than 30% of its usual speed for 23% of the time, and it still finishes.

NOBODY TRIES THIS WITH A HAND. The distances belong to this drawing, and the program that watches the hand is no protective device: a camera can miss a hand, and a program can hang. How far a robot must stay away, and what may happen at a contact, comes from a risk assessment and from standards: E3. A program of your own at a real arm is tried with nobody within reach.

WHY NOT STOP WHENEVER A PERSON IS NEAR? Where the risk assessment asks for a stop, the arm stops, and politeness has no say. Farther away it is a question of comfort: slowing down keeps the work going and gives the person time.

A USEFUL HABIT from people who work together: take turns by place. "You take the left side, I take the right side." A robot can offer it.`,
  );
  await pic(s, G + 'E2_slide22_topic2_table.gif', 'Table from above: a robot arm sorts books, a hand reaches in, the arm slows down and stops', { cap: 'Own simulation, no safety design. Never try it with a hand and a real arm.' });

  s = D.slide(
    'Text left',
    'The moment of letting go',
    [
      'A book goes from hand to hand. When may the robot open its gripper?',
      'After a fixed time: the book falls if the person is late. When a camera sees the hand: seeing is not holding.',
      'Better: the robot **feels** how much weight is left. While the person takes over the weight, the robot opens step by step.',
      'In the animation the book weighs 0.9 kg. At the beginning the robot carries 8.8 newtons, at the end nothing.',
    ],
    `HANDING OVER (3 min)
Try it, person to person: hand a light book to your neighbour over the table and close your eyes. You feel when the other one has it.

WITH A REAL ROBOT this is no class experiment. Letting go at the right moment is manners. It needs a robot and a gripper that were made and assessed for handing things to people, and tests without people first. Nobody puts fingers between the jaws, and nothing hot, sharp or heavy goes from a robot to a person. The program that feels the weight is no protective device.

NUMBERS OF THE ANIMATION (own model): weight 0.9 kg × 9.81 = 8.8 N. The gripper presses with 14.7 N at the start, enough to hold the book by friction. The share that the person carries rises, the grip becomes weaker in step with it (always twice what friction needs for the weight that is left; two jaws, friction number 0.6), and after 2.7 s, when almost nothing is left, the gripper opens.
A WARNING: weight that disappears is not yet a hand. The book may lie on a table or slip. So the robot also checks that a hand is there, for example with the camera.

WHAT PEOPLE DO IN ADDITION, studied by Strabala and colleagues (2013): they look at the place where the object will change hands, they stretch the arm early, and they agree on the moment with small signals. A robot can use the same signals: stretch out the arm, stop, look, wait.

DIFFERENT PEOPLE: some reach slowly, some with one hand, some cannot close the hand firmly. A good robot waits without a time limit, offers a tray as a second way, and takes the book back if nobody comes.

B2 has the forces, and the exercise there has a button for a handover.`,
  );
  await pic(s, G + 'E2_slide23_topic2_hand.gif', 'A gripper hands a book to a person: grip force falls while the person takes over the weight', { cap: 'Own model of a book of 0.9 kg.', key: 'Let go when you **feel** that the other one holds it.' });
};
