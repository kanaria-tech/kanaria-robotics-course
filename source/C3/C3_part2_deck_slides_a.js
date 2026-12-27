// first part of deck C3_2: opening, C3.2, C3.3
// "±" always means one sigma. A 95% circle or ellipse is always called so.
// Colours: violet = guess (moving), teal = measured (looking), orange = corrected result
module.exports = async (H, J) => {
  const { D, pres, X, A, G, md, src, opener, big, rows, roadmap, fig, formula, cites, lines, bars, eqc, HX, T } = H;
  let s;
  const n = (v, k = 1) => +v.toFixed(k);
  D.section('Opening', '');

  D.slide(
    'Opening',
    'How sure are you?',
    ['Introduction to Robotics, lecture C3, part 2', 'Filters: how a robot combines weak information', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture shows a floor plan at night. The robot (white) stands in the upper room and measures with its laser. The orange clouds are the places that its program thinks possible. There are two clouds, because the lower room has the same walls. The program answers: "upper room or lower room, I cannot tell yet". Today we see how a program can give such an answer.

Ask: "What should the robot do now?" Drive out of the door and look at the corridor. In the section on particle filters we watch this happen.

THE QUESTION OF THE DAY: how can a robot know where it is when every sensor is a little wrong?

HOW C3 IS DIVIDED
Part 1: from a picture to positions in metres.
Part 2, this deck: every number of part 1 had an error, now we calculate with the errors. Belief and Bayes (C3.2), Kalman filter (C3.3), particle filter (C3.4), tracking people (C3.8), following one thing (C3.10), factor graphs (C3.9).

TWO LAYERS
The main slides need school maths only: averages, squares, fractions. The slides "Go deeper" at the end (C3.G11 to C3.G19, and C3.G21) hold the matrices, the derivations, the tests and the literature. A violet button at the bottom of a main slide jumps to them, and a button there jumps back.

TIME: the full lecture takes about ${T.total} minutes, that is six to seven lessons of 45 minutes. Good places for a break: after "Three doors, one robot" and after "Wheels alone, and with four beacons".

SHORT VERSION (100 minutes): the opening; in C3.2 the bell, the 100 circles and the three doors; in C3.3 the two sensors, the gain, "Predict, look, correct", the program, the four beacons, the gate and the table with the ellipse; in C3.4 the animation, "Here, or there?" and "Move, weigh, draw again"; in C3.8 the first two slides; in C3.10 the four steps and "Lost, and knowing it"; in C3.9 the first two slides and "Which one do you take?"; the exercise.

C3.8, C3.10 and C3.9 can be left out without a gap. C3.10 stands alone after the Kalman filter and needs only one sentence of C3.8. C3.9 prepares the maps of C4.`,
  );

  s = D.slide(
    'Title only',
    'Questions of today',
    null,
    `QUESTIONS (2 min)
Read the six questions with the class. Collect guesses for the second one: "One sensor says 2.00 m, the other 2.12 m. What do you tell your boss?" Do not correct them yet.

The thread of the lecture: the first three methods repeat two steps. The robot moves, and it knows less. It looks, and usually it knows more. The fourth one, the graph, collects everything and solves it together. The methods differ in how they write down what they know.

WHAT WE USE FROM BEFORE: the standard deviation sigma and the smoothing of a signal (A3), the wheels that add up small errors (B1). Both are repeated in one sentence.`,
  );
  roadmap(
    s,
    [
      ['C3.2', 'What does the robot know, and how sure is it?', 'Noise, belief and Bayes’ rule', `${T['C3.2']} min`, X.S],
      ['C3.3', 'Two sensors disagree. Whom do you trust more?', 'The Kalman filter: wheels, beacons and a gyroscope', `${T['C3.3']} min`, X.A],
      ['C3.4', 'Where am I, if I have no idea at all?', 'The particle filter: a thousand guesses on a map', `${T['C3.4']} min`, X.INK],
      ['C3.8', 'Who is who?', 'Following people, also when they are hidden', `${T['C3.8']} min`, X.T],
      ['C3.10', 'Where did it go?', 'Following one thing by its look, and noticing the loss', `${T['C3.10']} min`, X.P],
      ['C3.9', 'Can a robot correct the past?', 'Factor graphs: every measurement is a spring', `${T['C3.9']} min`, X.OK],
    ],
    12.13, 0.8, 0.85, 1.2,
  );
  D.txt(s, '**This week in simulation:** a robot drives laps. You decide how much it trusts its wheels and its radio beacons.', { x: 0.6, y: 6.3, w: 12.1, h: 0.4, fontSize: 17 });

  D.courseMap(
    'C3',
    `WHERE WE ARE (1 min)
Part 1 turned pictures into positions. Part 2 combines many weak measurements into one good answer.

It uses sensors (A3) and the wheels as a sensor (B1). It is needed for maps (C4), for planning around people (C5), and for every robot that carries more than one sensor.`,
  );

  s = D.slide(
    'Title only',
    'Two robots give the same answer',
    null,
    `THE QUESTION (2 min)
Ask: "Which robot may drive?" Let the class argue. Nobody can answer from this slide, because one piece of information is missing.

Do not solve it here. The next slide gives the missing number.`,
  );
  for (const [i, r] of [['Robot A', X.OK], ['Robot B', X.A]].entries()) {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 1.4, 5.95, 2.6);
    D.dot(s, x + 0.35, 1.85, 1.3, r[1], '');
    await D.icon(s, md.MdSmartToy, x + 0.6, 2.1, 0.8, 'FFFFFF', r[0]);
    D.txt(s, r[0], { x: x + 2.0, y: 1.7, w: 3.6, h: 0.45, fontSize: 22, bold: true, color: r[1] });
    D.txt(s, '“I stand exactly in the middle of the door.”', { x: x + 2.0, y: 2.25, w: 3.7, h: 1.4, fontSize: 21 });
  }
  D.txt(
    s,
    ['The door is 90 cm wide, each robot 50 cm. So there are 20 cm of free space on each side.', '**Which robot may drive through the door?**', 'Position sensors are always a little wrong. What would you like to ask the robots before you decide?'],
    { x: 0.6, y: 4.4, w: 12.13, h: 1.9, fontSize: 20, paraSpaceAfter: 10 },
  );

  s = D.slide(
    'Text left',
    'The same answer, a different risk',
    [
      'Robot A knows its place to about **5 cm**, robot B to about **20 cm**. Usually the error is smaller, sometimes it is larger.',
      'The picture shows 40 possible places for each robot. All of them fit to the answer “in the middle”.',
      'Is one contact in 16,000 acceptable? Then robot A may drive. Robot B should look for the door frame first.',
      'So a position alone is only half of an answer. The other half is **how wrong it can be**.',
    ],
    `WHY UNCERTAINTY (3 min)
The numbers assume that the errors form a bell (next topic) with a sigma of 5 and 20 cm, and that the robot drives straight. The 40 places are only an illustration. The robot touches the frame when it is more than 20 cm beside the middle:
5 cm: 4 sigma, 0.006 percent, 1 in 16,000.
20 cm: 1 sigma, 32 percent, about 1 in 3. In the picture it is 11 of 40, because 40 examples are only a sample.
In between, 10 cm: 2 sigma, 4.6 percent, 1 in 22.

Is 1 in 16,000 good enough? This is a decision about risk, and the filter does not make it. For a cup on a tray yes, for a wheelchair perhaps not. And the number is only as good as the bell: real errors have outliers (C3.2), so large errors are more frequent than a bell says.

What can robot B do? Stop, look for the door frame with the laser, and correct. Or choose another way. A robot that knows its uncertainty can ask for more information.

Ask: "Where do you see an uncertainty in everyday life?" The blue circle around your position in the map app of your phone. Weather forecast: 70 percent rain.

LINK TO MACHINE LEARNING: part 1 showed that the score of a detector is not automatically a probability. Today the numbers must be good probabilities, because we multiply them.`,
  );
  await fig(s, A + 'C3_part2_opening_doors.png', 'Two doors seen from above, each with 40 circles for possible places of the robot. With 5 cm no circle touches the frame, with 20 cm eleven do');
  big(s, 5.7, 4.75, 3.4, '1 in 16,000', 'robot A touches the frame', X.OK, 1.35);
  big(s, 9.33, 4.75, 3.4, '1 in 3', 'robot B touches the frame', X.A, 1.35);
  D.txt(s, 'Calculated for errors that form a bell, and for a straight drive.', { x: 5.7, y: 6.2, w: 7.03, h: 0.35, fontSize: 14.5, color: X.G });

  s = D.slide(
    'Text left',
    'Move and look, again and again',
    [
      'The first three methods of today repeat two steps. The hill shows where the robot can be: high means likely.',
      '[[t|Move.]] The wheels say “one metre further”. The hill moves along. It gets **wider**, because no wheel is exact.',
      '[[a|Look.]] A sensor fits to some places better than to others. The hill usually gets **narrower**.',
      'A robot does this ten to a thousand times per second. Such a program is called a **filter**.',
    ],
    `THE TWO STEPS (3 min)
Draw the circle in the air: move, look, move, look. It never stops while the robot is switched on.

MOVE uses the model: I told the wheels to turn, so I should be further. After this step the robot knows less. The technical word is prediction.
LOOK uses the sensors: what I see fits better to this place than to that one. After this step the robot usually knows more. The technical word is correction. (A single very surprising measurement can also make it less sure for a moment. On average looking helps.)

Ask: "What happens to the hill if the robot drives with closed eyes for a long time?" It gets wider and wider.

The word "filter" comes from radio technology: separate the signal from the noise.

LINK TO MACHINE LEARNING: a recurrent network does something similar. It has a hidden state and updates it with each input. Here we can say what every number of the state means.`,
  );
  await fig(s, A + 'C3_part2_opening_steps.png', 'Left: a hill moves to the right and gets wider. Right: a sensor value makes the hill narrower', {
    cap: 'Left: after moving. Right: after looking.',
    key: 'Moving makes the robot **less sure**, looking usually makes it **more sure**. The fourth method, the graph, collects everything first.',
  });

  // ════════════════ C3.2
  D.section('C3.2 Uncertainty and the Bayes filter', 'C3.2');
  s = opener(
    'C3.2',
    'What does a robot know?',
    ['Every sensor is a little wrong. So the robot gives each possible place a number: how likely is it that I am here?'],
    `About ${T['C3.2']} minutes`,
    `TRANSITION (1 min)
The animation shows a belief: every bar is a place, its height says how likely it is that the robot is there. First all bars are equal: no information. Then three hills appear: one of three places. The robot moves, the hills move along and become flatter. Then one hill is left.

THE WORD "BELIEF" is a technical term of robotics. It means this list of numbers and nothing more. No feelings are involved.

Ask: "What could the robot have seen, so that three hills appear?" Something that exists three times. In a few minutes we will see: a door.`,
  );
  await D.fit(s, G + 'C3_part2_slide05_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: bars that show a belief change from flat to three hills, then to one hill');

  s = D.slide(
    'Text left',
    'Noise has a shape',
    [
      'A robot measures the distance to the same wall 2,000 times. The wall is 200 cm away. The answers differ from each other. This is called **noise**.',
      'But the answers have an order. Most lie near 200, few lie far away. They form a **bell**.',
      'The width of the bell is called **sigma**. Here it is 3 cm. About two thirds of all measurements lie within one sigma, about 95% within two.',
      'So “200 cm ± 3 cm” stands for 2,000 numbers. In this lecture **± always means one sigma**.',
    ],
    `THE BELL CURVE (4 min)
Simulated: 2,000 measurements with a sigma of 3 cm. 20 of them also got a detour (next slide). With these 20 the standard deviation of all values is 3.7 cm, without them 3.0.
Counted: 67.9 percent within 3 cm, 94.4 percent within 6 cm. An ideal bell has 68.3 and 95.4.

Sigma is the standard deviation from A3. The square of sigma is called the variance. We will need it soon.

DEMONSTRATION: every student estimates the length of the board in centimetres, silently, on paper. Collect the numbers in a histogram. You get something like a bell and usually one or two outliers.

Why a bell? When many small independent disturbances add up, the sum is similar to a bell, whatever each one looks like (central limit theorem). With dice: one die is flat, the sum of three dice already looks like a bell.

LINK TO MACHINE LEARNING: whoever trains with the squared error assumes that the noise is a bell. That is why single wild labels disturb a regression.`,
  );
  {
    const h = J.bell;
    bars(s, h.x.map((v) => (v % 5 ? '' : v)), h.h, 5.7, 1.35, 7.03, 3.85, { title: 'How often was which distance measured? (2,000 measurements)', xt: 'Distance (cm)', show: false, gap: 8, lf: 13, alt: 'Column chart: a bell around 200 cm. Most measurements lie between 194 and 206 cm' });
  }
  big(s, 5.7, 5.35, 3.4, '68%', 'within 1 sigma (± 3 cm)', X.S, 1.25);
  big(s, 9.33, 5.35, 3.4, '94%', 'within 2 sigma (± 6 cm)', X.S, 1.25);

  s = D.slide(
    'Text left',
    'The bell does not know everything',
    [
      'The same 2,000 measurements, enlarged. On the right are 18 values that are 12 cm or more too long.',
      'The signal took a detour: it hit a second wall before it came back. This happens with radio, sound and light.',
      'The bell expects only 0.06 such values in 2,000 measurements, so usually **none**. It has two numbers, middle and sigma, and they say nothing about detours.',
      'Such a value is called an **outlier** (A3.3). Later today a single one will pull a filter to a wrong place.',
    ],
    `THE TAIL (2 min)
According to a bell with sigma 3 cm, a measurement more than 4 sigma too long appears once in about 30,000 cases. In 2,000 measurements we expect 0.06. So in 94 of 100 such series there is none, and one would be bad luck. We see 18, the farthest at 233 cm. This is strong evidence that a bell alone is the wrong description.

Statisticians say: the real distribution has a heavy tail. Many accidents of the kind "this cannot happen" live there.

Ask: "What would you do with the 18 values?" Throw them away. "And how does the program know which ones?" That is the topic of the gate in C3.3.

RANSAC in part 1 (C3.7) had the same problem: a few points that are completely wrong.`,
  );
  await fig(s, A + 'C3_part2_topic2_tail.png', 'The lower part of the bell, enlarged. To the right of it lie 18 single values between 215 and 233 cm', {
    key: 'Real noise is a bell **plus a few outliers**. We calculate with the bell first and take care of the outliers later.',
  });

  s = D.slide(
    'Text left',
    'Random errors partly cancel, constant errors add up',
    [
      'A robot takes 100 steps. [[s|Case 1:]] each step is wrong by about 1 cm, sometimes too long, sometimes too short. The errors partly cancel.',
      'Rule: random errors grow with the **square root** of the number of steps. After 100 steps: 10 cm.',
      '[[a|Case 2:]] each step is only 3 mm too long, but always. Nothing cancels. After 100 steps: 30 cm.',
      'A filter can calculate with the random part. The constant part must be removed first. This is called **calibration**.',
    ],
    `RANDOM AND CONSTANT ERRORS (4 min)
The animation: 60 simulated robots (teal), each with 100 steps and a random error of 1 cm per step. The violet curve is 2 x the square root of the number of steps: about 95 percent of the robots should be inside. We counted 97 percent. The orange line: 3 mm too much in each step. After about 12 steps it is larger than the typical random error.

THE RULE: independent random errors add like the sides of a right-angled triangle. 3 cm and 4 cm give 5 cm. 100 times 1 cm gives the square root of 100, that is 10 cm.

DEMONSTRATION: ten students toss a coin and take a step to the left or to the right. After 9 throws: how far are they from the start? Typically about 3 steps, not 9. Then ten others take a step to the right each time.

Ask: "Which of the two is a badly measured wheel diameter?" The constant one. "And small stones on the floor?" Random. Wheels have both kinds (B1).

LINK: this is also why averaging helps only by the square root. Four times the measurements, half the error.`,
  );
  await fig(s, G + 'C3_part2_slide07_topic2_walk.gif', 'Animation: sixty random paths spread slowly, a constant error grows in a straight line and overtakes them');
  eqc(s, 'root', 5.7, 4.95, 3.4, 1.0, 20);
  eqc(s, 'syst', 9.33, 4.95, 3.4, 1.0, 20);
  D.txt(s, 'random: with the square root', { x: 5.7, y: 6.05, w: 3.4, h: 0.35, fontSize: 14.5, color: X.S, align: 'center' });
  D.txt(s, 'constant: with every step', { x: 9.33, y: 6.05, w: 3.4, h: 0.35, fontSize: 14.5, color: X.A, align: 'center' });

  s = D.slide(
    'Text left',
    'The sensor says “door”. Is it true?',
    [
      'A robot drives through a corridor. One fifth of all places are doors. Its door sensor makes two kinds of mistakes: it reports only 80% of the doors, and it also rings at 10% of the walls.',
      'It rings. How sure can the robot be? Most people say 80%. **Count the circles instead.**',
      '16 doors ring. 8 walls ring too, because there are so many walls. So the robot is right in 16 of 24 cases: **67%**.',
      'This way of counting is called **Bayes’ rule**.',
    ],
    `BAYES' RULE BY COUNTING (5 min)
Let the class vote before you show the solution: 80, 67, 50, 90 percent? Then count together.

With letters: P(door | alarm) = P(alarm | door) x P(door) / P(alarm) = 0.8 x 0.2 / (0.8 x 0.2 + 0.1 x 0.8) = 0.16 / 0.24 = 0.67. Read the vertical line as "if": the probability of a door, if the alarm rings.

The answer depends on the sensor and on what we knew before: how many doors there are.

The rule works the same way for a medical test, a spam filter and a smoke detector.

LINK TO MACHINE LEARNING: this is the precision from part 1. Precision depends on how frequent the object is. The same detector has another precision in another building.`,
  );
  await fig(s, A + 'C3_part2_slide08_topic2_100.png', 'One hundred circles: 20 doors, 16 of them ring, 80 walls, 8 of them ring. 16 of 24 is 67 percent');
  eqc(s, 'bayes', 5.7, 5.1, 7.03, 1.45, 20);

  s = D.slide(
    'Text left',
    'What we knew before changes the answer',
    [
      'The sensor rings a second time. Now 67% is **what we knew before**. Count again: 94%.',
      'A filter does the same: one result is the start of the next round.',
      'This is correct only if the two mistakes have **nothing to do with each other**. If a dark painting fools the sensor, the second ring is worth nothing.',
      'If doors are rare, even a good sensor is mostly wrong.',
    ],
    `THE SAME RULE, FOUR CASES (4 min)
Second ring: 0.8 x 0.67 / (0.8 x 0.67 + 0.1 x 0.33) = 0.94. Third ring: 99 percent.
Rare doors: 1 percent of the places. 0.008 / (0.008 + 0.099) = 7.5 percent.
No ring: 0.2 x 0.2 / (0.2 x 0.2 + 0.9 x 0.8) = 5 percent. "No ring" is information too.

Ask: "The sensor rings ten times at the same place. Am I sure now?" If the errors are independent: yes. If a painting causes them: no. The program cannot see the difference. It multiplies, and it becomes too sure.

This is the most common mistake in practice. We meet it again in the slides about ROS 2: the same information counted twice.

An alarm for a rare event is mostly a false alarm, even with a good sensor. Doctors know this from screening tests.`,
  );
  D.table(
    s,
    [
      ['What happens', 'Before', 'After'],
      ['The sensor rings once', '20%', '**67%**'],
      ['It rings a second time', '67%', '**94%**'],
      ['It does **not** ring', '20%', '**5%**'],
      ['Rare doors, it rings once', '1%', '**7%**'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [4.03, 1.5, 1.5], fs: 19, rowH: [0.55, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 5.7, 5.15, 7.03, 1.4);
  D.txt(s, '**How likely is a door?** The sensor is the same in all rows.', { x: 5.95, y: 5.15, w: 6.55, h: 1.4, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Three doors, one robot',
    [
      'The robot has a map with three doors. It does not know where it stands. The violet bars are its **belief**: one number for every place, together 100%.',
      '[[a|It sees a door.]] Three hills. It could stand in front of any of them.',
      '[[t|It drives 1.5 m.]] All hills move along and get flatter, because driving is not exact.',
      '[[a|It sees a door again.]] Only two of the doors are 1.5 m apart. One hill grows, the others shrink.',
    ],
    `THE BAYES FILTER (6 min) - the most important slide of this topic
Stop at each step and let the class predict the next picture. "Where will the hills be after driving?" "Which hill survives?"

The animation is calculated: corridor of 10 m in 400 cells, doors at 2.0, 3.5 and 8.0 m, each 65 cm wide. The sensor reports a door with 80 percent and rings at a wall with 10 percent. Driving 1.5 m has an error of 20 cm (sigma). The number on the right is the probability of all places within 35 cm of the real one.

DEMONSTRATION: a student stands in the corridor of your building with closed eyes. The others say only "door" or "wall", and "you walked three steps". After how many hints does the student know the place?

THE TWO STEPS HAVE NAMES: moving the belief is a convolution. Looking is a multiplication, followed by a division by the sum.

Good moment for a short break after the next slide.`,
  );
  await fig(s, G + 'C3_part2_topic2_corridor.gif', 'Animation: a robot in a corridor with three doors. Its belief changes from flat to three hills and then to one high hill', {
    key: 'No single measurement told the robot where it is. **All of them together did.**',
  });
  D.deeper(s, 'C3.G11', 'The filter as formulas');

  s = D.slide(
    'Text left',
    'Why the second door decides',
    [
      'Look at the five moments from top to bottom. The hill at the real place starts with 22% and ends with 54%.',
      'After driving, three places are possible: 3.5 m, 5 m and 9.5 m. Only at 3.5 m is there a door. So the second “door” fits only there.',
      'After each drive the best number gets a little smaller. After each look the picture gets clearer.',
      '54% is no certainty. But every other place has less than 10%.',
      'If all doors had the same distance, **all hills would stay**.',
    ],
    `FIVE MOMENTS (3 min)
The numbers: 22, 20, 55, 50, 54 percent within 35 cm of the real place. Compared with this, the best other place of the same width has 22, 20, 9, 9 and 9 percent.

Look at the first row: the three doors have the same height. The sensor cannot distinguish them.
Second row: again three equal hills, only shifted and flatter.

Ask: "What if all doors had the same distance?" Then every hill would find a door after every drive, except at the ends of the corridor. Long hotel corridors are difficult for robots, and for guests as well.

Ask: "Why does the last look bring so little?" "No door" fits to almost every place. It excludes little.`,
  );
  await fig(s, A + 'C3_part2_topic2_corridor_steps.png', 'Five diagrams below each other: three equal hills, three flatter hills, one high hill at the second door, a flatter hill, one high hill at 5 metres');

  s = D.slide(
    'Text left',
    'The same filter as a short program',
    [
      'Ten places in a ring: 1 is a door, 0 is a wall. The belief is a list of ten numbers.',
      '**look:** p is the chance of a ring, 0.8 at a door and 0.1 at a wall. Silence has the chance 1 − p. Multiply, then divide by the sum, so that the total is 1 again.',
      '**move:** shift the list. A tenth arrives one place too early, a tenth one place too late.',
      'After “door, two places further, door” the probability of place 4 is 0.58. No other place has more than 0.09.',
    ],
    `CODE (4 min)
Run it live if you can. It needs only numpy. The output is real.

After the first door: 0.26 at places 2, 4 and 8, the three doors. 0.03 everywhere else.
After moving two places: 0.21 at 4, 6 and 0. Place 8 plus 2 is 10, and the corridor is a ring (np.roll), so 10 is place 0.
After the second door: only place 4 is a door and had a large number. 0.58.

The numbers are those of the door sensor from the slide with 100 places: 0.8 and 0.1 for "door", so 0.2 and 0.9 for "no door". A common mistake is to use 0.8 and 0.1 for "fits" and "does not fit" in both cases. The program for the particle filter uses the same function.

LINK TO MACHINE LEARNING: "move" is a one-dimensional convolution with the kernel (0.1, 0.8, 0.1). "look" is a product and a normalisation, similar to a softmax.`,
  );
  D.code(
    s,
    `import numpy as np
world  = np.array([0, 0, 1, 0, 1, 0, 0, 0, 1, 0])
belief = np.ones(10) / 10           # no idea

def look(b, door):
    p = np.where(world == 1, 0.8, 0.1)  # ring?
    b = b * (p if door else 1 - p)
    return b / b.sum()

def move(b, n):
    b = np.roll(b, n)
    return (0.8 * b + 0.1 * np.roll(b, 1)
                    + 0.1 * np.roll(b, -1))

b = look(belief, 1)
b = move(b, 2)
b = look(b, 1)
print(b.round(2))`,
    5.7, 1.35, 7.03, 4.55, 14.5,
  );
  D.table(s, [['Place', ...[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(String)], ['Result', ...J.places.b3.map((v, i) => (i === 4 ? '**.58**' : v.toFixed(2).slice(1)))]], {
    x: 5.7, y: 6.05, w: 7.03, colW: [0.93, ...Array(10).fill(0.61)], fs: 14, rowH: [0.35, 0.38],
  });

  s = D.slide(
    'Text left',
    'Never write a zero',
    [
      'What if you tell the program: “My sensor finds every door”? Then silence at a door has the probability 0.',
      'The robot stands at the door of place 4. The sensor answers six times. The second answer is a mistake: silence.',
      '[[t|With 0.2]] for silence at a door the probability of place 4 falls and comes back.',
      '[[a|With 0]] all doors are lost. Zero times anything is zero. The sensor rings four more times, and it does not help.',
      'So allow a small probability for every mistake. **No sensor is always right.**',
    ],
    `NEVER BE 100 PERCENT SURE (3 min)
The calculation continues the program of the last slide: 0.58 at place 4. Then the answers door, no door (wrong), door, door, door, door. The robot does not move.
The sensor finds 80 percent of the doors: 0.58, 0.74, 0.65, 0.75, 0.77, 0.77, 0.77.
"It finds every door" (0.8 becomes 1.0): 0.58, 0.74, then 0. The whole belief is now on the walls, 0.29 at places 0 and 6. The program is sure that it stands at a wall, although the sensor rings and rings.

AND IF THE ROBOT DRIVES ON? Then the zeros are filled again, because a part of the belief moves from the walls to the doors. Own calculation, the robot drives four places further, to the door at place 8, and the sensor rings: place 4 gets 0.70, the right place 8 only 0.05. So the belief is no longer zero, but it is at a wrong door. The damage is there for ever only if the robot stands still.

This is the most important rule for all filters. A probability of zero means "impossible, whatever happens later".

Ask: "Where does the same mistake happen without a zero in the program?" When a filter is told that a sensor is perfect. We see it in C3.3 and in the exercise.

LINK TO MACHINE LEARNING: this is why one adds a small number before taking a logarithm, and why label smoothing exists.`,
  );
  lines(
    s,
    [0, 1, 2, 3, 4, 5, 6],
    [
      ['“It finds 80% of the doors”', J.places.zero['0.8'], 't'],
      ['“It finds every door”', J.places.zero['1.0'], 'a'],
    ],
    5.7, 1.35, 7.03, 4.3,
    { title: 'Probability of the right place', xt: 'Answers of the sensor (the second one is wrong)', xu: 1, xf: '0', x0: 0, x1: 6, lo: 0, hi: 1, unit: 0.2, alt: 'Line chart: with 0.2 for silence at a door the value falls from 0.74 to 0.65 and rises again to 0.77. With 0 it falls to zero and stays there' },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, 'One wrong answer, and a robot that stands still never finds its place again.', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 18, bold: true, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Why not always a list of places?',
    null,
    `MEMORY (3 min)
The list with one number for every place is called a histogram filter. It can represent any belief. Its problem is the size.

A hall of 10 x 10 m, cells of 5 cm: 200 x 200 = 40,000 cells. The direction in steps of 5 degrees: 72. Together 2.88 million numbers. For each movement every cell must be spread over its neighbours, several times per second.
A drone: x, y, height, roll, pitch, yaw. With the same fineness and a height of 5 m: 200 x 200 x 100 x 72 x 72 x 72 = 1.5 million million. Each new unknown multiplies. This is called the curse of dimensionality.

Almost all of these numbers are nearly zero. So the next three topics look for a shorter way to write down a belief.
One hill for x, y and direction: 3 numbers for the middle and 6 for the widths and their connections.

Ask: "What do we lose with one single hill?" We can no longer say "at one of three doors".

Where such lists are still used: small worlds, and grid maps, where every cell has its own small filter "free or occupied" (C4).`,
  );
  D.card(s, 0.6, 1.35, 5.95, 2.25);
  D.txt(s, ['**A robot in a hall of 10 × 10 m**', 'Cells of 5 cm, directions in steps of 5°'], { x: 0.9, y: 1.47, w: 5.4, h: 0.8, fontSize: 17, paraSpaceAfter: 3 });
  D.eq(s, 'C3_part2_eq_cells', 0.9, 2.3, { fs: 24, w: 5.4, h: 0.65 });
  D.txt(s, 'numbers, updated several times per second', { x: 0.9, y: 3.05, w: 5.4, h: 0.4, fontSize: 15, color: X.G });
  D.card(s, 6.78, 1.35, 5.95, 2.25);
  D.txt(s, ['**A drone needs three unknowns more**', 'Height, roll and pitch, with the same fineness'], { x: 7.08, y: 1.47, w: 5.4, h: 0.8, fontSize: 17, paraSpaceAfter: 3 });
  D.txt(s, '1.5 million million', { x: 7.08, y: 2.3, w: 5.4, h: 0.65, fontSize: 32, bold: true, color: X.A, align: 'center', valign: 'middle' });
  D.txt(s, 'Every new unknown multiplies the list', { x: 7.08, y: 3.05, w: 5.4, h: 0.4, fontSize: 15, color: X.G });
  D.txt(s, '**Three shorter ways to write down a belief:**', { x: 0.6, y: 3.85, w: 12, h: 0.4, fontSize: 18 });
  rows(
    s,
    [
      ['One hill', 'Only its middle and its width: 9 numbers. It cannot say “at one of three doors”. (C3.3, C3.8)', X.A],
      ['Many guesses', 'A thousand possible places, only where the robot can be. (C3.4)', X.INK],
      ['A net of springs', 'All places of the whole drive, connected by measurements. (C3.9)', X.OK],
    ],
    0.6, 4.4, 12.13, 0.66, 0.1, 2.6, { f1: 18, f2: 16.5 },
  );

  // ════════════════ C3.3
  D.section('C3.3 The Kalman filter', 'C3.3');
  s = opener(
    'C3.3',
    'Whom do you trust more?',
    ['Two sources, both a little wrong. Together they can be better than each of them alone.'],
    `About ${T['C3.3']} minutes`,
    `TRANSITION (1 min)
The animation shows a robot on its laps. The violet points are radio beacons that tell a distance. The orange ellipse belongs to a program that only counts wheel turns: it grows and grows. The small teal ellipse belongs to a program that also listens to the beacons. Same robot, same wheels.

This is the exercise of this week.

Ask: "Which ellipse do you want in front of a staircase?"`,
  );
  await D.fit(s, G + 'C3_part2_slide12_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a robot drives laps, a large orange ellipse grows, a small teal ellipse stays small');

  s = D.slide(
    'Text left',
    'Two sensors, one wall',
    [
      '[[t|An ultrasonic sensor]] says 2.00 m. It is wrong by about 10 cm. [[s|A laser]] says 2.12 m. It is wrong by about 5 cm. Where is the wall?',
      'The plain average is 2.06 m. But the laser is twice as exact. It should count more.',
      'The right answer is [[a|2.10 m]], close to the laser. The next slide shows how to calculate it.',
      'Look at the widths: the common curve is narrower than both others. **Even the weaker sensor helps**, if you know how weak it is.',
    ],
    `FUSION OF TWO MEASUREMENTS (4 min)
Take votes first: 2.00, 2.06, 2.10, 2.12?

The ultrasonic curve is low and wide, the laser curve high and narrow. The common curve is their product (Bayes: independent information is multiplied), scaled to the same area.

SIMULATED 400,000 TIMES: ultrasonic 10 cm, laser 5 cm, weighted 4.5 cm, plain average 5.6 cm. So the plain average is worse than the laser alone!

Ask: "Is the common answer better every time?" No. In 42 percent of the single cases the laser alone is nearer to the truth. On average the common answer wins. This is a statement about many measurements.

If the ultrasonic sensor has a constant error of 30 cm that is not known, it pulls the result away, and the calculated width does not show it.

DEMONSTRATION: two students estimate the length of a table by eye, one measures it with a ruler. "How do we combine the three numbers?"

This was prepared in A3: two sensors that fail in different ways.`,
  );
  {
    const t = J.two.chart;
    lines(s, t.x, [['Ultrasonic: 2.00 m ± 10 cm', t.a, 't'], ['Laser: 2.12 m ± 5 cm', t.b, 's'], ['Together: 2.10 m ± 4.5 cm', t.c, 'a']], 5.7, 1.35, 7.03, 5.25, {
      title: 'Where is the wall? High means likely',
      xt: 'Distance (m)', xu: 0.1, xf: '0.0', x0: 1.6, x1: 2.5, lo: 0, hi: 10, unit: 2, fmt: ';;;',
      alt: 'Line chart: three bell curves. The common one is the narrowest and highest and lies near the laser',
    });
  }

  s = D.slide(
    'Text left',
    'Why the laser counts four times',
    [
      'Measure four times with the ultrasonic sensor and take the average. Random errors partly cancel: the average is wrong by 10 cm divided by √4. That is **5 cm, as good as one look with the laser**.',
      'So one laser value has the same weight as four ultrasonic values.',
      'Take the average of five opinions: once 2.00 m and four times 2.12 m.',
      'The rule: a sensor that is twice as exact counts four times. The weight is **1 divided by sigma squared**.',
    ],
    `SCHOOL MATHS (4 min)
Everything needed is the square root rule from C3.2.

Ultrasonic: sigma 10 cm. The average of 4 values: 10 / square root of 4 = 5 cm. This is exactly the sigma of the laser.
The laser is therefore worth 4 ultrasonic opinions. Together with the one that we have: 5 opinions.
Average: (2.00 + 4 x 2.12) / 5 = 10.48 / 5 = 2.096 m.
Width: 10 / square root of 5 = 4.47 cm.

Ask: "A third sensor is wrong by 2.5 cm. How many ultrasonic opinions is it worth?" (10 / 2.5) squared = 16.

Condition: the errors of the sensors must be independent. Two sensors on the same shaky mast have a common error, and the square root rule fails.

Four times 2.12 does not mean that we measured four times. It is one measurement with the weight of four.`,
  );
  await fig(s, A + 'C3_part2_topic3_four_looks.png', 'Four ultrasonic values of 10 cm width averaged give one value of 5 cm width, as good as one laser value. Below: five equal opinions, one of 2.00 m and four of 2.12 m');
  eqc(s, 'five', 5.7, 4.75, 4.2, 1.6, 22);
  eqc(s, 'fivesig', 10.1, 4.75, 2.63, 1.6, 22);
  D.deeper(s, 'C3.G13', 'Adding certainties');

  s = D.slide(
    'Text left',
    'The gain: how far to go towards the measurement',
    [
      'The same calculation in a second form. A robot needs this one, because it already has a guess when a measurement arrives.',
      'Start at the [[t|guess]]. The difference to the measurement is the **surprise**. Go a part of this way. The part is the **gain K**.',
      'In our example K = 0.8, because four of five opinions come from the laser.',
      'K = 0: ignore the measurement. K = 1: forget the guess. K = 0.5: meet in the middle.',
    ],
    `THE KALMAN GAIN (4 min)
Calculate on the board: 2.00 + 0.8 x (2.12 - 2.00) = 2.00 + 0.096 = 2.096 m. The same as with five opinions.

Everyday example: you know your way to the university very well. Somebody says "turn left here". K is small. In a foreign city K is large.

The technical word for the surprise is innovation.

LINK TO MACHINE LEARNING: this looks like a step of learning: new = old + rate x error. K plays the role of the learning rate. It is calculated in every step.

LINK TO A3: the smoothing filter y = y + alpha (x - y) has the same form with a fixed alpha. The Kalman filter calculates its alpha from the two uncertainties.

A DETAIL: K lies between 0 and 1 because the sensor measures the wanted number itself. If a sensor measures something else, for example centimetres instead of metres, or a distance to a beacon, K has another size (C3.G12).`,
  );
  eqc(s, 'upd', 5.7, 1.35, 7.03, 1.25, 21);
  eqc(s, 'twonum', 5.7, 2.75, 7.03, 1.1, 22);
  [
    [0, 'K = 0', 'ignore it'],
    [0.5, 'K = 0.5', 'the middle'],
    [0.8, 'K = 0.8', 'our example'],
    [1, 'K = 1', 'forget the guess'],
  ].forEach((r, i) => {
    const x = 6.6 + 5.1 * r[0];
    if (!i) D.line(s, 6.6, 4.95, 11.7, 4.95, { w: 5, color: 'C9D1D8' });
    D.dot(s, x - 0.15, 4.8, 0.3, [X.T, X.G, X.A, X.S][i], '');
    const up = i === 2;
    D.txt(s, `**${r[1]}**`, { x: x - 0.8, y: up ? 4.05 : 5.2, w: 1.6, h: 0.3, fontSize: 15, align: 'center' });
    D.txt(s, r[2], { x: x - 0.85, y: up ? 4.35 : 5.5, w: 1.7, h: 0.35, fontSize: 14, align: 'center', color: X.G });
  });
  D.txt(s, ['[[t|guess]]', '2.00 m'], { x: 5.6, y: 4.6, w: 0.85, h: 0.75, fontSize: 14, align: 'center', valign: 'middle', paraSpaceAfter: 0 });
  D.txt(s, ['[[s|measured]]', '2.12 m'], { x: 11.85, y: 4.6, w: 1.0, h: 0.75, fontSize: 14, align: 'center', valign: 'middle', paraSpaceAfter: 0 });

  s = D.slide(
    'Text left',
    'The gain follows from the two uncertainties',
    [
      'The filter calculates K in every round from two numbers: how wrong the guess can be, and how wrong the sensor can be.',
      'σ means sigma. The squares come from “twice as exact counts four times”.',
      'Good guess, bad sensor: K is small. Bad guess, good sensor: K is close to 1.',
      'This rule is the heart of the **Kalman filter** from 1960. It helped to navigate the Apollo capsule to the Moon.',
    ],
    `HOW K IS CALCULATED (4 min)
Let the class fill in the last column before you show it.
Guess 10 cm, sensor 50 cm: 100 / (100 + 2500) = 0.04.
Both 20 cm: 400 / 800 = 0.5.
Guess 50 cm, sensor 10 cm: 2500 / 2600 = 0.96.

Check with the wall: guess (ultrasonic) 10, sensor (laser) 5: 100 / 125 = 0.8.

After the correction the squared width is (1 - K) times the old one: 0.2 x 100 = 20 square centimetres, that is 4.5 cm.

HISTORY: Kalman 1960. At NASA Ames, Stanley Schmidt's group turned the paper into a working method for the way to the Moon. The report of McGee and Schmidt from 1985 tells the story and is worth reading.

FOR STRONGER STUDENTS: when the guess is very exact, K becomes nearly 0 and the filter no longer reacts. If the calculated width is too small, this is a disaster. Experiment 4 of the exercise shows it.`,
  );
  eqc(s, 'K', 5.7, 1.35, 7.03, 1.5, 24);
  D.table(
    s,
    [
      ['Guess', 'Sensor', 'K', 'What the filter does'],
      ['± 10 cm', '± 50 cm', '**0.04**', 'It almost ignores the sensor'],
      ['± 20 cm', '± 20 cm', '**0.50**', 'It takes the middle'],
      ['± 50 cm', '± 10 cm', '**0.96**', 'It takes over the measurement'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [1.35, 1.35, 0.93, 3.4], fs: 17, rowH: [0.5, 0.7, 0.7, 0.7] },
  );
  src(s, `History: ${cites('kalman1960', 'mcgee1985')}`, 5.7, 6.2, 7.03);
  D.deeper(s, 'C3.G12', 'Where it comes from');

  s = D.slide(
    'Text left',
    'Predict, look, correct',
    [
      'A cart drives along a rail. The same three steps in every round:',
      '[[t|Predict.]] The wheels say 1.15 m, with an error of ± 25 cm. The hill moves, and its width grows from 25 to 35 cm.',
      '[[s|Look.]] A sensor reports the place, with ± 35 cm.',
      '[[a|Correct.]] Guess and measurement are combined, as with the two sensors at the wall. The result is narrower than both.',
      'So the prediction takes the place of the first sensor. This is the Kalman filter.',
    ],
    `THE KALMAN FILTER IN ONE DIMENSION (5 min)
Let the animation run twice. First only watch. Then let the class call out the step: "predict", "look", "correct".

The numbers: each drive adds a random error of 25 cm (sigma), the sensor has 35 cm.
Predict: sigmas add like the sides of a right-angled triangle: square root of (24.8 squared + 25 squared) = 35.2 cm.
Correct: K = 35.2 squared / (35.2 squared + 35 squared) = 0.50. New width: 24.8 cm.

The cart (black) is usually beside the middle of the hill. That is correct. In about two of three rounds it should be within one sigma.

Ask: "Which step makes the hill wider, and why?" Predict, because the wheels are not exact.`,
  );
  await fig(s, G + 'C3_part2_slide15_topic3_kf1.gif', 'Animation: a cart moves on a rail, a violet hill becomes wider, a teal hill appears, a narrower orange hill results');
  big(s, 5.7, 5.2, 2.25, '35 cm', 'after driving', X.T, 1.35);
  big(s, 8.09, 5.2, 2.25, '35 cm', 'the sensor', X.S, 1.35);
  big(s, 10.48, 5.2, 2.25, '25 cm', 'after correcting', X.A, 1.35);

  s = D.slide(
    'Text left',
    'The error stops growing',
    [
      'The same cart, 16 rounds. The curve shows the calculated width: up while driving, down while looking.',
      'After four rounds a balance is reached. What is lost by driving is won back by looking.',
      'In rounds 9 to 12 the sensor is silent. The filter goes on and reports that it knows less: 56 cm, and 61 cm after the next move.',
      'Then one look brings it back to 30 cm. K is 0.75 in this round instead of 0.50: **after a long silence the filter listens more.**',
    ],
    `THE WIDTH OVER TIME (3 min)
After driving: 27.7, 33.1, 34.7, 35.1, 35.2 cm. After looking: 21.7, 24.1, 24.6, 24.8, 24.8 cm. The gain: 0.39, 0.47, 0.50, 0.50.
No measurement in rounds 9 to 12: 35, 43, 50, 56 cm. Round 13: driving makes 61 cm, then the first look gives K = 0.75 and 30 cm. After that 26 and 25 cm.

The width does not depend on the measured values at all. It can be calculated before the robot drives. For a simple system one can use the constant K = 0.5 from the beginning. Then the filter is one line, the smoothing filter from A3 with a prediction in front.

Without any sensor the error would grow for ever, with the square root of the number of rounds.

Ask: "What does a robot do when its sensor is silent for a minute?" It should drive more slowly, because the width says so. The width is there to be used.`,
  );
  {
    const L = J.rounds.line;
    lines(s, L.map((q) => q[0]), [['Calculated width (sigma)', L.map((q) => n(q[1])), 'a']], 5.7, 1.35, 7.03, 4.3, {
      title: 'Uncertainty of the place (cm)', xt: 'Round. Sensor silent in rounds 9 to 12', xu: 2, xf: '0', x0: 0, x1: 16, lo: 0, hi: 70, unit: 10,
      alt: 'Line chart: a saw between 25 and 35 cm, then a rise to 61 cm while the sensor is silent, then back to the saw',
    });
  }
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, 'Up: predict.  Down: correct.  **No measurement: only up.**', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text left',
    'A Kalman filter in eight lines',
    [
      'Two numbers describe everything: **x** is the guess, **P** is its squared width.',
      'Predict: add the step, add the uncertainty of the step.',
      'Then the gain K, the correction, and the new width.',
      'At the start P is large, so K is 0.92. Then P gets smaller, and K too.',
      'The measurement z changes x, but never P. **P comes only from the numbers that you typed in.**',
    ],
    `CODE (4 min)
The program was run, the output is real.

The first round by hand:
x = 0 + 1 = 1.0. P = 1.0 + 0.2^2 = 1.04.
K = 1.04 / (1.04 + 0.3^2) = 1.04 / 1.13 = 0.92.
x = 1.0 + 0.92 x (1.2 - 1.0) = 1.18.
P = (1 - 0.92) x 1.04 = 0.083, the width is 0.29.

Ask: "Where in this program does the filter use the measurement to find out how good it is?" Nowhere. P depends on the start value, on MOVE and SENSE, and on when a measurement arrives, but not on what it says. If the noise numbers are wrong, P is wrong, and the program does not notice. The slides on testing come back to this.

For the curious: change 0.3 to 3 and to 0.03 and look at K.

Compare with the list of places: there we needed ten numbers for ten places. Here two numbers for a line of any length.`,
  );
  D.code(
    s,
    `x, P = 0.0, 1.0            # guess, squared width
MOVE, SENSE = 0.2, 0.3     # noise: wheels, sensor

for step, z in [(1, 1.2), (1, 1.9), (1, 3.1)]:
    x, P = x + step, P + MOVE**2      # predict
    K = P / (P + SENSE**2)            # the gain
    x = x + K * (z - x)               # correct
    P = (1 - K) * P
    print(f"{x:.2f} +- {P**0.5:.2f}  K {K:.2f}")`,
    5.7, 1.35, 7.03, 3.0, 14.5,
  );
  D.table(
    s,
    [
      ['Round', 'Measured z', 'Guess x', 'Width', 'Gain K'],
      ['1', '1.2', '**1.18**', '± 0.29', '0.92'],
      ['2', '1.9', '**2.02**', '± 0.23', '0.58'],
      ['3', '3.1', '**3.06**', '± 0.21', '0.51'],
    ],
    { x: 5.7, y: 4.55, w: 7.03, colW: [1.2, 1.5, 1.5, 1.4, 1.43], fs: 16, rowH: [0.45, 0.5, 0.5, 0.5] },
  );

  s = D.slide(
    'Text left',
    'It finds a speed that no sensor measured',
    [
      'A sensor reports only the **place** of a cart, ten times per second, wrong by 5 cm. We want its **speed**.',
      'Simple way: difference of two places, divided by 0.1 s. Both places are wrong, and the division makes this error ten times larger: 0.7 m/s (grey).',
      'The Kalman filter keeps **two** numbers: place and speed. If the cart is again and again a little ahead of the prediction, the speed in the filter must be too small. So it corrects both.',
      'The error of the speed is five times smaller.',
    ],
    `HIDDEN QUANTITIES (4 min)
Simulated: 500 drives of a cart with changing speed. Error of the speed (root of the mean square): difference 0.70 m/s, Kalman filter 0.14 m/s. The chart shows one of the drives.
BY HAND: two places with 5 cm each give a difference with square root of 2 x 5 = 7.1 cm. Divided by 0.1 s: 0.71 m/s.
The speed has a sign: negative means backwards.

HOW CAN IT KNOW? The model says: place = old place + speed x time. Two unknowns that hang together. We look at this connection on the slide "Errors hang together".

DEMONSTRATION: close your eyes. Somebody moves your finger along a ruler and tells you the number every second. You feel the speed although nobody says it.

In control theory such a program is called an observer. The D part of the PID controller (A2) needs a clean speed. It can come from here.

LOOK AT THE RAMPS: the filter is a little late there. It assumes that the speed changes slowly.

In the same way a filter finds the wind that pushes a drone, or the constant error of a gyroscope (in a few slides).

LINK TO MACHINE LEARNING: finding a hidden state from a sequence of noisy observations is also the task of a hidden Markov model. The Kalman filter is the case with straight lines and bells.`,
  );
  {
    const v = J.speed.one;
    lines(s, v.t, [['Difference of two places', v.d, 'C3CBD2'], ['Kalman filter', v.kv, 'a'], ['Truth', v.v, 's']], 5.7, 1.35, 7.03, 3.95, {
      title: 'Speed of the cart (m/s)', xu: 1, xf: '0', x0: 0, x1: 10, lo: -1, hi: 2.5, unit: 0.5,
      alt: 'Line chart: the difference jumps wildly, the Kalman filter follows the true speed',
    });
  }
  big(s, 5.7, 5.45, 3.4, '0.70 m/s', 'error of the difference', X.G, 1.2);
  big(s, 9.33, 5.45, 3.4, '0.14 m/s', 'error of the Kalman filter', X.A, 1.2);

  s = D.slide(
    'Text left',
    'Smooth without being late',
    [
      'In A3.3 we smoothed a signal with an average. The result came too late, because an average looks into the past.',
      'The same here: the average of the last ten places is smooth, and it is **33 cm** behind the moving cart.',
      'The Kalman filter is wrong by only 3 cm. Before it uses an old value, it **moves it to the present**: place plus speed times time.',
      'It can do this because it has a model of the movement.',
    ],
    `A FILTER WITH A MODEL (3 min)
The same 500 simulated drives. Error of the place (root of the mean square):
raw sensor 5.0 cm,
average of the last 10 values (1 second) 33 cm,
Kalman filter 3.4 cm.

The average is late by about half of its window: 0.45 s times the speed.

Ask: "Then why does anybody still use an average?" If the thing does not move, or if nothing is known about its movement, the average is simple and good. For the temperature of a motor nobody needs a Kalman filter.

And: "Is 3.4 instead of 5.0 cm worth the effort?" For the place, not very much. For the speed it is a factor of five. And the filter goes on when a measurement is missing.

LINK TO A3: there the robot braked too late because of the delay of the filter.`,
  );
  {
    const v = J.speed.one,
      z = (a) => a.slice(20, 61);
    lines(s, z(v.t), [['Average of ten values', z(v.m), 't'], ['Kalman filter', z(v.kx), 'a'], ['Truth', z(v.x), 's']], 5.7, 1.35, 7.03, 3.95, {
      title: 'Place of the cart (m), a part of the drive', xu: 1, xf: '0', x0: 2, x1: 6, lo: 0, hi: 4, unit: 1,
      alt: 'Line chart: the average runs behind the truth, the Kalman filter lies on it',
    });
  }
  big(s, 5.7, 5.45, 2.25, '5 cm', 'raw sensor', X.G, 1.2);
  big(s, 8.09, 5.45, 2.25, '33 cm', 'average of ten', X.T, 1.2);
  big(s, 10.48, 5.45, 2.25, '3 cm', 'Kalman filter', X.A, 1.2);

  s = D.slide(
    'Title only',
    'Two noise numbers that you must choose',
    null,
    `THE TWO NUMBERS (4 min)
In the literature they are called R (squared noise of the sensor) and Q (squared noise of the movement: everything that the model does not know).

The three charts: the same drive, three values for "how much can the speed change". The number is the sigma of an unknown acceleration: 0.05, 1 and 30 m/s2. The program calculates the table Q from its square (C3.G12). In the right chart a quarter of the curve lies outside, it goes from -1.5 to 3.3 m/s.

LEFT: the filter holds on to its model "the speed never changes". It is smooth and late.
MIDDLE: it follows the ramps and stays calm.
RIGHT: every measurement pulls at it, almost like the raw difference.

Ask: "Which mistake is more dangerous?" The left one. The filter is late, and at the same time its calculated width is too small. With the number of the left chart the truth is inside the 95 percent range in only about one of ten moments.

If you make both noise numbers ten times larger (in sigma, and the width at the start too), the estimate stays exactly the same. Only the calculated width becomes ten times larger. So the estimate depends on the ratio, the width on both.`,
  );
  {
    const v = J.speed.one,
      t = J.speed.three;
    [
      ['0.05', 'Too small', 'It trusts its model. Smooth, but late', 't'],
      ['1.0', 'Good', 'It follows the ramps and stays calm', 'k'],
      ['30', 'Too large', 'It trusts every measurement and jumps around', 'a'],
    ].forEach((r, i) => {
      const x = 0.6 + i * 4.12;
      lines(s, v.t, [['filter', t[r[0]], r[3]], ['truth', v.v, 'C3CBD2']], x, 1.25, 3.89, 2.35, { bare: true, xu: 2, xf: '0', x0: 0, x1: 10, lo: -0.5, hi: 1.8, unit: 0.5, ls: 2.5, alt: 'Speed over 10 seconds, noise number: ' + r[1] });
      D.txt(s, ['**' + r[1] + '**', r[2]], { x: x + 0.1, y: 3.62, w: 3.7, h: 0.85, fontSize: 15, align: 'center', paraSpaceAfter: 1 });
    });
  }
  D.txt(s, 'Speed over ten seconds. Grey: the truth. The three filters differ only in the number “how much can the speed change?” The right curve is cut off.', { x: 0.6, y: 4.6, w: 12.13, h: 0.35, fontSize: 14, color: X.G, align: 'center' });
  rows(
    s,
    [
      ['How wrong is the sensor?', 'Easy to find: let the robot stand still, record 1,000 values, calculate sigma (A3). Engineers call its square **R**.', X.S],
      ['How much can the world surprise the model?', 'Difficult: a push, a slope, a wheel that slips. One has to try values. The square goes into **Q**.', X.T],
    ],
    0.6, 5.1, 12.13, 0.72, 0.1, 4.6, { f1: 17, f2: 16 },
  );

  s = D.slide(
    'Text left',
    'How exact must the noise numbers be?',
    [
      'We tried nine values for “how much can the speed change”, 200 drives each.',
      'The valley is wide. Between 1 and 3 there is almost no difference. **A factor of two does not matter, a factor of a hundred does.**',
      'How to find a good value: start with one that is too large. The curve jumps around. Divide the value by three until the curve begins to be late. Then go one step back.',
      'If you are in doubt, take the larger one.',
    ],
    `TUNING (3 min)
Error of the place in centimetres for 0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100: 27.8, 23.9, 13.0, 5.4, 3.4, 3.8, 4.4, 4.8, 4.9. The raw sensor has 5.0 cm. So a value that is far too large gives the raw sensor back. A value that is far too small makes everything worse than without a filter.

A second reason for the larger one: the calculated width. For 0.01 to 0.1 the truth lies inside the 95 percent range in 9 to 21 percent of the moments. From 1 upwards it is about 95 percent.

A PRACTICAL ROUTE
1. Measure the sensor noise while the robot stands still.
2. Start with a sigma for the movement that is too large (the program squares it for Q).
3. Divide this sigma by three until the filter is late.
4. Go one step back. Test with drives that were not used for the choice.

LINK TO MACHINE LEARNING: choosing Q is like choosing a hyperparameter. Today one can also learn Q and R from recorded drives.`,
  );
  bars(s, J.speed.tune.map((q) => q[0]), J.speed.tune.map((q) => n(100 * q[1])), 5.7, 1.35, 7.03, 4.2, { title: 'Error of the place (cm), 200 drives per value', xt: 'Noise number of the movement: sigma of an unknown acceleration (m/s²)', cols: J.speed.tune.map((q) => (q[0] === 1 || q[0] === 3 ? HX.k : HX.s)), hi: 32, fmt: '0.0', alt: 'Column chart: 27.8 cm for 0.01, falling to 3.4 cm at 1, rising slowly to 4.9 cm at 100' });
  D.card(s, 5.7, 5.7, 7.03, 0.9);
  D.txt(s, 'Too small is worse than too large: far left the filter is worse than the raw sensor (5 cm).', { x: 5.95, y: 5.7, w: 6.55, h: 0.9, fontSize: 17, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Errors hang together',
    [
      'A robot starts and does not know its direction exactly: ± 4°. It drives four metres.',
      'If it looked a little too far to the left at the start, it is now **too far to the left, and it still looks too far to the left**. The colours show it.',
      'So the two errors are **correlated**. The filter stores this too, in a table called the **covariance matrix P**.',
      'On its diagonal stand the squared widths, beside it how two errors hang together.',
    ],
    `COVARIANCE (4 min)
The picture: 500 simulated robots, each starts with its own small direction error (sigma 4 degrees) and drives 4 m. The colour shows the direction error.

The connection between the sideways error and the direction error is almost perfect here: correlation 0.99. (0 means no connection, 1 means one follows from the other.)

ELLIPSES: two errors that hang together give a tilted ellipse. The ellipses in the exercise and in RViz show the part of P that belongs to x and y.

Ask: "Which other pairs hang together?" Place and speed of the cart (three slides ago). Temperature and height of a drone: hardly.

The table is symmetric: "how sideways hangs together with direction" is the same as "how direction hangs together with sideways". That is why 3 unknowns need 6 numbers, not 9.`,
  );
  await fig(s, A + 'C3_part2_slide20_topic3_cov.png', 'Many robot paths spread from one start. Those that ended on the left also point to the left');
  D.table(
    s,
    [
      ['P', 'sideways', 'direction'],
      ['**sideways**', 'how wrong is the place', '[[a|how they hang together]]'],
      ['**direction**', '[[a|how they hang together]]', 'how wrong is the direction'],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [1.5, 2.75, 2.78], fs: 16, rowH: [0.45, 0.62, 0.62] },
  );

  s = D.slide(
    'Text left',
    'One look corrects the direction too',
    [
      'Now a beacon tells the robot its sideways **place**, wrong by 10 cm. It says nothing about the direction.',
      'But many of the 500 possible robots do not fit to this place any more. Those that fit (orange) also point in similar directions.',
      'So the direction becomes known much better: from ± 4.0° to ± 1.4°, **although no sensor measured it**.',
      'The same happened with the speed of the cart: the connection in the table P does it.',
    ],
    `WHAT THE CONNECTION IS GOOD FOR (4 min)
Calculated: before the measurement the direction is uncertain by 4.0 degrees. After one measurement of the sideways place with 10 cm noise: 1.4 degrees.
In words: 10 cm too far to the left means about 1.3 degrees too far to the left.

The picture draws the directions 2.2 times too steep, so that one can see them.

DEMONSTRATION: "I throw a piece of chalk at the bin and miss it by 30 cm on the left. What do you know about my hand?" You know something about the angle of my throw, although you only saw where it landed.

Without the numbers beside the diagonal the filter would only be a collection of separate averages.

LINK TO MACHINE LEARNING: this is a linear regression inside the filter. K is the slope of the line that predicts one error from the other.`,
  );
  await fig(s, A + 'C3_part2_topic3_direction.png', 'Five hundred arrows after four metres. A band marks the place that the beacon reports. The orange arrows inside the band point in similar directions');
  big(s, 5.7, 4.8, 3.4, '± 4.0°', 'direction before the look', X.T, 1.35);
  big(s, 9.33, 4.8, 3.4, '± 1.4°', 'direction after one look', X.A, 1.35);
  D.deeper(s, 'C3.G12', 'The filter with tables');

  s = D.slide(
    'Text left',
    'When a robot turns: the extended filter',
    [
      'A Kalman filter calculates with straight lines. A robot that turns moves on curves.',
      'The way out: replace the curve by its **tangent** at the present guess, and take a new tangent in the next step. This is the **extended Kalman filter (EKF)**.',
      'If the direction is known to 5°, the 95% ellipse of the filter holds 94% of the possible places.',
      'With 30° the possible places form a **banana**. The straight ellipse holds only 47% of them.',
    ],
    `THE EXTENDED KALMAN FILTER (4 min)
The picture: simulated robots drive 4 m straight ahead with an uncertain direction. Teal: where they arrive. Orange: the 95 percent ellipse of the EKF. Violet: the middle of all points.

Percent inside the ellipse: 5 degrees 94, 10 degrees 88, 15 degrees 76, 20 degrees 64, 30 degrees 47. On the right the middle of the points is at 3.5 m, the EKF says 4.0 m.

FOR PRACTICE: the EKF needs a good start and frequent corrections. As long as it is almost right, it stays right. If it is far away, the tangent is taken at the wrong place, and it can get worse and worse. Then we need the particle filter (C3.4).

Ask: "Where else did we replace a curve by its tangent?" The Jacobian of the robot arm in A2. Gradient descent does the same.

A relative without tangents is the unscented filter, see C3.G14.`,
  );
  await fig(s, A + 'C3_part2_topic3_banana.png', 'Left a compact cloud inside its ellipse, right a banana shaped cloud that does not fit into the straight ellipse', {
    cap: 'Teal: places after 4 m. Orange: 95% ellipse of the filter.',
    key: 'The tangent is good **as long as the guess is good**.',
  });
  D.deeper(s, 'C3.G14', 'Tangent or test points');

  s = D.slide(
    'Text top',
    'Wheels alone, and with four beacons',
    [
      'The program of this week’s exercise. The robot drives laps for one minute. The violet ellipse should contain the truth in 95% of the time. The four beacons in the corners tell only a distance, wrong by 10 cm. Ten times per second one of them reports.',
    ],
    `THE EKF AT WORK (5 min)
Ask after ten seconds: "Which of the two is the better filter?" Both are the same program. The left one has no beacons. It is wrong by up to 1.7 m, but its ellipse grows with the error and contains the truth.

Measured in Webots. (The animation is the same program without the 3D world, with a simpler wheel: 72 cm on average and 162 cm at the end with the wheels only.)
Wheels only: 75 cm on average, 172 cm at worst.
With beacons: 5 cm on average, 13 cm at worst. Each single beacon is wrong by 10 cm.

Look at the shape on the left: the ellipse is long across the direction of travel. A small error of the direction becomes a large sideways error.
Look on the right: the ellipse is never zero. Between two beacons it grows a little.

WHY ONLY 5 CM? Because more than 600 weak pieces of information come together in one minute, and the wheels connect them. (The two numbers are not of the same kind. 10 cm is the sigma of one distance, 5 cm is the average distance between guess and truth. One distance alone gives no place at all, only a circle.)

The first two seconds are not counted in the averages.

WHERE THE ERROR ON THE LEFT COMES FROM: the right wheel is half a percent larger than the program assumes. That is a constant error. The laps slowly turn.

A distance is a circle around the beacon, not a point. The filter handles this with a tangent, too.

Good moment for a break.`,
  );
  await D.fit(s, G + 'C3_part2_slide23_topic3_ekf.gif', 0.6, 2.35, 9.2, 4.15, 'Animation: two copies of a robot drive laps. On the left the ellipse grows to more than a metre, on the right it stays small');
  big(s, 10.1, 2.4, 2.63, '75 cm', 'average error, only wheels', X.A, 1.4);
  big(s, 10.1, 3.95, 2.63, '5 cm', 'average error with beacons', X.OK, 1.4);
  D.txt(s, 'Measured in Webots. In both cases the ellipse contains the truth. The left one **knows less, and shows it**.', { x: 10.1, y: 5.4, w: 2.63, h: 1.2, fontSize: 15 });
  src(s, 'Numbers: exercise of this week in Webots R2027a. Animation: the same program without Webots', 0.6, 6.6, 9.2);

  s = D.slide(
    'Text left',
    'Wheels and gyroscope help each other',
    [
      '[[p|Wheels]] slip in every turn. [[t|The gyroscope]] measures turns well, but it has a small constant error: it reports a slow turning even when the robot stands still.',
      'After one minute each of them alone is wrong by about 30°.',
      'The filter uses each one where it is good. On a straight line the wheels say “no turning”. What the gyroscope reports there is its constant error. The filter subtracts it from then on.',
      'In a turn it trusts the gyroscope.',
    ],
    `WHEELS + INERTIAL SENSOR (5 min)
Simulated 100 times: 60 seconds, six fast turns of 90 degrees (one of them in the other direction). Wheels: 8 percent too much in each turn, plus noise. Gyroscope: constant error of 0.5 degrees per second, plus noise.

At the end, on average over 100 runs: gyroscope alone 30 degrees, wheels alone 29 degrees, together 1.0 degree. The worst moment of all 100 runs was 3.6 degrees. The chart shows one of the runs.

THE STATE contains the direction AND the constant error of the gyroscope (the bias). No sensor measures the bias. The filter finds it, as it found the speed of the cart: 0.50 degrees per second.

THE NOISE NUMBER CHANGES: while the robot turns, the program tells the filter "the wheels are bad now". A filter may get other noise numbers in every moment.

Ask: "What if the robot turns all the time and never drives straight?" Then the filter cannot find the bias. Worse, it finds a wrong one: the wheels slip by the same 8 percent all the time, and the filter takes this for an error of the gyroscope. Own calculation, 100 runs, 56 degrees per second for one minute: it reports a bias of -1.8 degrees per second (the truth is +0.5) and becomes more sure of it (sigma from 1.0 to 0.74). At the end the direction is wrong by 139 degrees, with the gyroscope alone by 30. The large noise number for the turns makes the wheels weak, but it does not switch them off.

This is the example of A3 (wheels and inertial sensor), calculated by a filter. In phones and aircraft the satellite receiver takes the role of the wheels.`,
  );
  {
    const g = J.gyro.one;
    lines(s, g.t, [['Gyroscope alone', g.g, 't'], ['Wheels alone', g.w, 'p'], ['Filter', g.f, 'a']], 5.7, 1.35, 7.03, 3.95, {
      title: 'Error of the direction (degrees), one run', xu: 10, xf: '0', x0: 0, x1: 60, lo: -10, hi: 40, unit: 10,
      alt: 'Line chart: the gyroscope error grows steadily to 30 degrees, the wheel error jumps in every turn to about 30 degrees, the filter stays near zero',
    });
  }
  big(s, 5.7, 5.45, 2.25, '30°', 'gyroscope alone', X.T, 1.2);
  big(s, 8.09, 5.45, 2.25, '29°', 'wheels alone', 'B87B0F', 1.2);
  big(s, 10.48, 5.45, 2.25, '1°', 'together (100 runs)', X.A, 1.2);

  s = D.slide(
    'Text left',
    'In ROS 2 you fill in a table',
    [
      'The package **robot_localization** contains an extended Kalman filter. You tell it which sensor delivers which numbers.',
      'Why not the **place** from the wheels? It contains all old errors. The speed is fresh in every message.',
      'Never give the same information twice. It would count like two sensors.',
    ],
    `ROBOT_LOCALIZATION (4 min)
The table follows the setup guide of Nav2: from the wheels vx, vy and the turning speed, from the inertial sensor the turning speed. The configuration has 15 times true or false per sensor: place, direction, speed, turning speed, acceleration, three numbers each. C3.G16 shows the file.

WHY "SPEED SIDEWAYS: YES"? A robot with two wheels cannot drive sideways. The wheels report zero, and this zero is useful information.

THE SAME INFORMATION TWICE: we counted one measurement ten times in a simulation. The filter then calculates a width of 3.2 cm, the real error stays 10 cm, and the truth is inside the 95 percent range in only 46 percent of the cases.

The output is the transform odom -> base_link (C1). The correction from the map (AMCL, C3.4) comes on top as map -> odom.

Ask: "The robot has a compass too. Which row do you switch on?" Direction. "And what is the problem next to a motor?" Its magnetic field.`,
  );
  D.table(
    s,
    [
      ['Number', 'Wheels', 'Inertial sensor'],
      ['Place', 'no', 'no'],
      ['Direction', 'no', 'with a good compass'],
      ['**Speed forward**', '[[k|yes]]', 'no'],
      ['**Speed sideways**', '[[k|yes]]: it is zero', 'no'],
      ['**Turning speed**', '[[k|yes]]', '[[k|yes]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.95, 2.55, 2.53], fs: 16, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 5.15, 7.03, 1.2);
  D.txt(s, 'One measurement counted ten times: the filter reports ± 3 cm. The real error is **10 cm**.', { x: 5.95, y: 5.15, w: 6.55, h: 1.2, fontSize: 18, valign: 'middle' });
  src(s, `Table after ${cites('nav2_ekf')}. Package: ${cites('moore2016')}. Last line: own simulation`, 5.7, 6.55, 7.03);
  D.deeper(s, 'C3.G16', 'The settings file');

  s = D.slide(
    'Text left',
    'The noise numbers travel with the message',
    [
      'Many ROS 2 messages have a field **covariance**: how wrong can the values be? The driver writes it, the filter reads it.',
      'A zero has two meanings: in the **formula** a perfect sensor, in the **message** of an inertial sensor (Imu) “unknown”.',
      'Strange results? Look at this field first.',
    ],
    `MATHEMATICS AND AGREEMENT (4 min)
Two different things that students mix up:
1. The mathematics: with a variance of zero the formula gives K = 1. The other sources are ignored.
2. The agreement in the message definition. sensor_msgs/Imu says: all elements zero means "covariance unknown". The first element -1 means "I do not measure this value at all".

NOT EVERY MESSAGE HAS THIS RULE. MagneticField and Range say the same (zero: unknown). NavSatFix has a separate field for the type of covariance. The definition of Odometry says nothing about zeros.

WHAT DOES robot_localization DO? Its documentation asks you never to use a zero for a value that is fused. If it finds one in a correction, the program (read in December 2026) uses a very small number instead, a variance of 0.000000001. It mentions this in its diagnostics, and they are switched off by default. The very first message is even copied as it is. So a driver that writes zeros is treated as almost perfect, whatever it meant. Details in C3.G16.

WHAT TO DO: measure the noise while the robot stands still, and write the square of sigma into the driver or the configuration.

Details, all message types and a settings file: C3.G16.`,
  );
  D.table(
    s,
    [
      ['A zero for the noise', 'means'],
      ['In the formula', '“perfect sensor”: K = 1'],
      ['In an Imu message', '“noise unknown”'],
      ['In an Odometry message', 'no rule is written down'],
      ['For robot_localization', 'not allowed. It is treated as almost perfect'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.0, 4.03], fs: 17, rowH: [0.5, 0.65, 0.65, 0.65, 0.85] },
  );
  D.card(s, 5.7, 4.95, 7.03, 1.3);
  D.txt(s, '**Measure the noise and write it into the message.**', { x: 5.95, y: 4.95, w: 6.55, h: 1.3, fontSize: 19, valign: 'middle' });
  src(s, `Message definitions: ${cites('ros2_common_interfaces')}. Filter: ${cites('robot_localization_data')}. Read in December 2026`, 5.7, 6.5, 7.03);
  D.deeper(s, 'C3.G16', 'All message types');

  s = D.slide(
    'Text left',
    'When a sensor says something absurd',
    [
      'Back to the robot with four beacons. Now some radio signals take a detour over a wall. About one distance in eight gets 0.6 to 2 m extra, on top of the usual noise.',
      'Remember the 18 outliers in C3.2: the bell does not know them. A Kalman filter calculates only with bells.',
      'So it takes every value seriously and goes a part of the way. **One outlier is enough to pull it away.**',
      'Worse: its ellipse stays small. It reports a wrong place with a small uncertainty.',
    ],
    `OUTLIERS (3 min)
All numbers measured with the exercise in Webots. In this minute 67 of the 625 distances had a detour. With the usual noise of 10 cm they were 0.53 to 2.09 m too long.

Clean signals: 5 cm on average, 13 cm at worst, truth inside the 95 percent ellipse in 99 percent of the time.
With reflections: 19 cm on average, 80 cm at worst, inside only 31 percent of the time.

WHY DOES THE ELLIPSE STAY SMALL? Look at the program with eight lines: P does not depend on what the measurement says. The filter takes the wrong distance for a normal one and shrinks its width. (With tangents P depends a little on the guess, but the filter still does not notice that the value is absurd.)

Ask: "What would you do as a human if a friend says the bus stop is 3 km away, and you see it in front of you?" You ignore it. That is the next slide.`,
  );
  big(s, 5.7, 1.35, 3.4, '5 cm', 'average error with clean signals', X.OK, 1.6);
  big(s, 9.33, 1.35, 3.4, '19 cm', 'average error with reflections', X.A, 1.6);
  bars(s, ['Clean signals', 'With reflections'], [99, 31], 5.7, 3.2, 7.03, 3.35, { title: 'How often is the truth inside the 95% ellipse?', cols: [HX.k, HX.a], hi: 120, fmt: '0"%"', gap: 90, lf: 16, alt: 'Column chart: 99 percent with clean signals, 31 percent with reflections' });

  s = D.slide(
    'Text left',
    'The gate: first ask, then correct',
    [
      'Before each correction the filter compares: how large is the surprise, and how large may it be? **S** is its expected square: squared width of the guess + squared noise of the sensor.',
      'More than **three sigma** away from the expected value? Then ignore it. This check is called a **gate**.',
      'With the gate the filter is as good as without reflections: 5 cm.',
      '**The danger:** if the filter itself is wrong, it ignores the good measurements that could save it. So count the ignored ones. Too many? **Find out why.**',
    ],
    `GATING (4 min)
S is the expected squared size of the surprise: squared width of the guess plus squared noise of the sensor. "3 squared" means: a surprise of more than 3 sigma. With a pure bell this happens once in 370 times.

Measured: with reflections and gate 5 cm on average, 15 cm at worst, inside 98 percent.

HOW NARROW? With GATE = 0.5 and clean signals the filter throws away most of the good measurements. It is then wrong by 52 cm on average. Too narrow is as bad as no gate.

A RULE FOR PRACTICE: if, for example, 20 of the last 30 measurements are ignored, raise an alarm and find out why. Often the filter itself is wrong. A broken sensor, a wrong clock or a changed room can give the same picture.

AND THEN MAKE P LARGER? Only if the filter itself is wrong, for example because somebody pushed the robot. A larger P opens the gate for good and for bad measurements. Example: the guess is known to 5 cm, the sensor to 10 cm. The gate lies at 3 x 11.2 = 34 cm, and a detour of 60 cm stays outside. With 50 cm instead of 5 the gate lies at 153 cm, and the same detour comes in with K = 0.96. With a broken sensor this makes everything worse. A robot that does not know the reason should stop.

DEMONSTRATION: "Today it is 47 degrees below zero in Adana." You do not correct your idea of the weather a little. You ignore the message. "But if ten people say it?" Then you look out of the window.

Compare with RANSAC in part 1: there many candidates vote. Here the filter compares with its own expectation.`,
  );
  await fig(s, A + 'C3_part2_topic3_gate.png', 'A bell around the expected distance with two green borders at three sigma. Four points lie inside, one orange point lies far outside');
  eqc(s, 'gate', 5.7, 4.0, 7.03, 0.95, 20);
  D.code(
    s,
    `surprise = measured - expected
if surprise**2 > 3**2 * S:   # more than 3 sigma
    return x, P              # ignore it`,
    5.7, 5.1, 7.03, 1.3, 15.5,
  );
  D.deeper(s, 'C3.G18', 'A gate for two numbers');

  s = D.slide(
    'Title only',
    'Does the ellipse contain the truth?',
    null,
    `TEST NUMBER ONE (4 min) - the practical core of this topic
A filter has two outputs: a guess and an uncertainty. Everybody checks the first one. The second one is often forgotten.

THE TEST: the 95 percent ellipse should contain the truth in about 95 percent of the time. This needs a truth, for example from a simulation or from a precise measuring system in the laboratory.

Read the table together. Ask: "Which row is the most dangerous?" The largest error is in the first row, 75 cm. But the ellipse is large too, so the robot can react: stop, look for a landmark, or ask for help. (A reported error is still an error. Whether the robot may drive with 75 cm depends on the room.) The dangerous rows have 2 or 3 percent: the error is much larger than reported. A robot with such a filter drives at full speed into the door frame.

"RANGE_NOISE = 1.0" in the exercise gives the opposite: 100 percent inside, but the ellipse is far too large. Too careful is also not good. The robot then stops in front of a door that is wide enough.

IF YOUR FILTER REPORTS TOO LITTLE UNCERTAINTY, the usual reasons:
1. A constant error that is not in the model (wheel diameter, time delay, position of the sensor on the robot).
2. The same information used twice.
3. A noise number that is too small.

LINK TO MACHINE LEARNING: the same as the reliability diagram in part 1 (C3.G9).`,
  );
  D.table(
    s,
    [
      ['One minute of laps', 'Average error', 'Truth in the 95% ellipse', 'What it means'],
      ['Only wheels', '75 cm', '97%', '[[k|Large error, large ellipse]]'],
      ['Wheels and beacons', '5 cm', '99%', '[[k|Small error, small ellipse]]'],
      ['“My wheels are perfect”', '42 cm', '**2%**', '[[a|Dangerous: almost ignores the beacons]]'],
      ['“The beacons are perfect”', '10 cm', '**3%**', '[[a|Dangerous: it follows every error]]'],
      ['Only one beacon', '32 cm', '89%', 'Too little information'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.4, 1.9, 2.75, 4.08], fs: 17, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(
    s,
    ['**The most dangerous filter is the one that is wrong and reports a small uncertainty.**', 'Rows three and four: somebody typed a noise number that is far too small. The filter took it for granted.'],
    { x: 0.6, y: 5.1, w: 12.13, h: 1.2, fontSize: 19, paraSpaceAfter: 8 },
  );
  src(s, 'Measured with the exercise of this week in Webots R2027a');

  s = D.slide(
    'Title only',
    'One run proves little: 200 runs',
    null,
    `ONE RUN AND MANY RUNS (3 min)
The table of the last slide comes from one run for each setting. Is this enough? We repeated every experiment 200 times with the same program and other random noise, without the 3D world. Each dot is the average error of one run. The black line is the run in Webots.

READ TOGETHER
Row 2: 90 percent of the runs lie between 3.8 and 4.9 cm, all of them between 3.6 and 5.3. One run was enough here.
Row 5, one beacon: 90 percent lie between 15 and 33 cm, the best has 11 and the worst 36. The run in Webots, 32 cm, was an unlucky one. The average is 23 cm.
Right side: with noise numbers that are too small the truth is inside the ellipse in 4 to 5 percent of the time. This was no accident.

RULE: never judge a filter by one run, neither a good one nor a bad one. Show the number of runs and the spread.

WITH THE GATE: 98.5 percent on average, against 24 percent without.

Experiment 1 is not in the picture: its error comes from the wrong wheel, not from random noise. So all 200 runs are the same, 72 cm.

LINK TO MACHINE LEARNING: the same rule for training. One seed proves little.`,
  );
  await D.fit(s, A + 'C3_part2_topic3_many_runs.png', 0.6, 1.25, 12.13, 5.0, 'Seven rows of dots: the average error of 200 runs for every experiment. Six rows are narrow, the row with one beacon spreads from 11 to 36 cm. Bars on the right show how often the truth was inside the ellipse');
  D.txt(s, 'With one beacon the result depends on luck. **So repeat a test many times and show the spread.**', { x: 0.6, y: 6.35, w: 12.13, h: 0.4, fontSize: 17 });

  s = D.slide(
    'Text left',
    'A test without the truth',
    [
      'On a real robot you do not know the truth. But the filter knows how large its **surprises** should be.',
      'With good noise numbers a surprise is larger than two sigma in only about 5% of the cases. So count them while the robot drives.',
      '**Many more than 5%:** the filter reports too little uncertainty. **Almost none:** it is too careful.',
      'This test costs three lines of code. Every robot should run it all the time.',
    ],
    `LOOK AT THE SURPRISES (3 min)
Surprise = measured minus expected. Its expected size is the square root of S = squared width of the guess + squared noise of the sensor.

Own calculation: 200 runs for each setting of the exercise, all four beacons. Share of the surprises above two sigma:
right noise numbers 4.0 percent, a pure bell has 4.6;
RANGE_NOISE = 0.01 (beacons "perfect"): 79 percent;
WHEEL_NOISE = 0.001 (wheels "perfect"): 54 percent;
RANGE_NOISE = 1.0 (beacons "terrible"): 0 percent.

THE THREE LINES: calculate surprise squared / S, count how often it is above 4, print the share once per second.

Limits: the test sees wrong noise numbers and outliers. It does not see everything. If all sensors have the same constant error, the surprises stay small.

The complete tests with limits and tables: C3.G15.`,
  );
  bars(
    s,
    ['right numbers', 'beacons “perfect”', 'wheels “perfect”', 'beacons “terrible”'],
    [J.surprises['2'], J.surprises['3a'], J.surprises['4'], J.surprises['3b']].map((q) => Math.round(100 * q.over2)),
    5.7, 1.35, 7.03, 4.3,
    { title: 'Surprises larger than two sigma (should be about 5%)', cols: [HX.k, HX.a, HX.a, HX.p], hi: 95, fmt: '0"%"', lf: 14, alt: 'Column chart: 4 percent with right noise numbers, 79 percent if the beacons are called perfect, 54 percent if the wheels are called perfect, 0 percent if the beacons are called terrible' },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, 'The filter tests itself: **expected and real surprises must agree.**', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });
  D.deeper(s, 'C3.G15', 'Tests with limits');
};
