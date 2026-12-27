// second part of deck C3_2: C3.4, C3.8, C3.9, exercise, closing
module.exports = async (H, J) => {
  const { D, X, A, G, src, opener, big, box, rows, fig, cites, lines, bars, eqc, takeaway, HX, T } = H;
  let s;
  const pc = (v) => Math.round(100 * v);

  // ════════════════ C3.4
  D.section('C3.4 Particle filters', 'C3.4');
  s = opener(
    'C3.4',
    'A thousand guesses',
    ['One hill cannot say “here or there”. So we take many guesses. Each one stands for a possible place, and the bad ones disappear.'],
    `About ${T['C3.4']} minutes`,
    `TRANSITION (1 min)
The orange arrows are guesses. Each one is a possible place and direction of the robot. At the beginning they are everywhere. After a few measurements two groups are left, then one.

Ask: "Why two groups?" Look at the two rooms on the left. They have the same walls and the same cupboards.`,
  );
  await D.fit(s, G + 'C3_part2_slide28_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: orange arrows spread over a floor plan gather into two groups and then into one');

  s = D.slide(
    'Text left',
    'When one hill is not enough',
    [
      'The robot is switched on somewhere in the building. It has a map and a laser, but no idea where it is. One hill cannot describe this.',
      'So the program puts **3,000 guesses** on the map. Each guess, a **particle**, is a place and a direction.',
      'When the robot moves, all guesses move in the same way.',
      'When it measures, the program compares: what would the laser see from there? Guesses that fit stay. The others disappear.',
    ],
    `FINDING THE PLACE WITHOUT A START (5 min)
Let the animation run once without words. Then again, and stop at the interesting moments:
Start: guesses everywhere, in all directions.
After 2 metres: two groups. The two rooms on the left have the same walls and the same cupboards. After 1.8 m 15 of the 16 beams would measure the same in both. Only the beam through the open door differs: from the upper room it goes on into the hall and finds nothing within 5 m, in the lower room it would meet the wall of the corridor after 2.3 m. Our program ignores beams without an echo, so it does not use this difference. (A better program would: "no echo" is information too, see C3.G11.)
In the corridor: now the two places differ, because the ends of the corridor are at different distances. One group disappears.

The numbers: 3,000 guesses, 16 laser beams with noise, 18 m of driving. At the end the error is a few centimetres.

Ask: "How would you behave if you woke up in an unknown hotel corridor?" You walk until you see something special. Movement gives information.

The method is called a particle filter, or Monte Carlo localisation, after the casino: it works with random numbers.

LINK TO MACHINE LEARNING: a population, a measure of quality, selection, small random changes. That is close to an evolutionary algorithm.`,
  );
  await fig(s, G + 'C3_part2_slide29_topic4_pf.gif', 'Animation: a robot drives through a building, three thousand guesses gather around it', {
    key: 'Where many **good** guesses stand, the robot is likely to be.',
  });

  s = D.slide(
    'Title only',
    'Here, or there?',
    null,
    `THREE MOMENTS (3 min)
Three pictures: before the first measurement, after 1.80 m and after 4.30 m.

Middle: the program should not choose now. The violet cross is the average of all guesses. It lies between the two groups, a place where hardly any guess stands. (The lower group is the heavier one at this moment, 70 to 30 percent, although the robot is in the upper room.) Write on the board: the average of two good answers can be a bad answer.

What should a program report in such a moment? The middle of the largest group, together with a warning "two groups". Some robots then drive on purpose to a place where the two groups will see different things. This is called active localisation.

Ask: "What would a Kalman filter do in the middle picture?" It has one hill. It would sit in one of the rooms (if it started there) or between them.

LINK TO MACHINE LEARNING: the same problem as in part 1 with the marker whose angle flips. And in imitation learning: if half of the teachers go left around a tree and half go right, the average drives into the tree (D2).`,
  );
  await D.fit(s, A + 'C3_part2_slide30_topic4_pf3.png', 0.6, 1.35, 12.13, 2.85, 'Three floor plans: guesses everywhere, two groups in two rooms with the same walls, one group in the corridor');
  [
    ['At the start', '“Anywhere.”', 'All places fit equally well.'],
    ['After 1.8 metres', '“Here or there.”', 'Both rooms fit to the measurements almost equally well.'],
    ['In the corridor', '“Here.”', 'The two ends have different distances. One group fits.'],
  ].forEach((r, i) => {
    D.txt(s, ['**' + r[0] + '**', '[[a|' + r[1] + ']]', r[2]], { x: 0.65 + i * 4.12, y: 4.35, w: 3.75, h: 1.45, fontSize: 17, paraSpaceAfter: 3 });
  });
  D.txt(s, 'The violet cross is the average of all guesses. **Hardly any guess is near it.** The average of two good answers can be a bad answer.', { x: 0.6, y: 5.95, w: 12.13, h: 0.75, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Move, weigh, draw again',
    null,
    `THE THREE STEPS (3 min)
The same two steps as always. "Look" now has two parts: weigh and draw.

MOVE: every guess gets the movement of the wheels plus its own small random error. The cloud gets wider.
WEIGH: each guess gets a number: how likely are the measured distances, if the robot stands there? This number is the weight. The program compares the 16 measured distances with the map.
DRAW AGAIN: a new crowd of the same size. A guess with a large weight is drawn several times, one with a small weight often not at all. The technical word is resampling.

THE BELIEF IS THE SUM OF THE WEIGHTS. Add the weights of all guesses near a place: this is the probability of the place. Directly after drawing all weights are equal, and then you can count. Between two drawings counting alone is wrong: our program draws only when it is necessary, 24 times in 249 steps (C3.G17).

DRAWING BRINGS NO NEW INFORMATION. It turns weights into copies. The measurement makes the belief narrower, and that happens in step 2. If all weights are equal, the drawing changes nothing but chance.

Ask: "What do we lose compared with the list of all places?" Places without a guess get the number zero, and we know from C3.2 that a zero is dangerous. We come back to this when somebody carries the robot away.

C4.3 uses the same three steps for the place on a map.`,
  );
  [
    ['Move', 'Every guess drives like the robot, with its own small random error.', 'The cloud gets wider', X.T],
    ['Weigh', 'How well do the measured distances fit to this place on the map? That number is the weight.', 'Good places get heavy', X.S],
    ['Draw again', 'Choose a new crowd at random. Heavy guesses are chosen several times, light ones often never.', 'Weights become copies', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.45, 3.89, 3.35);
    D.dot(s, x + 0.25, 1.7, 0.7, r[3], String(i + 1), { fs: 24 });
    D.txt(s, r[0], { x: x + 1.1, y: 1.7, w: 2.7, h: 0.7, fontSize: 22, bold: true, color: r[3], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.6, w: 3.4, h: 1.5, fontSize: 17 });
    D.txt(s, r[2], { x: x + 0.25, y: 4.2, w: 3.4, h: 0.45, fontSize: 16, bold: true, color: r[3] });
    if (i < 2) D.line(s, x + 3.9, 3.1, x + 4.1, 3.1, { w: 3, arrow: true });
  });
  D.txt(
    s,
    ['**The weights near a place, added up, show how likely it is.** After drawing all weights are equal, so you can count guesses.', 'Every shape is possible: three hills, a banana or a ring.'],
    { x: 0.6, y: 5.1, w: 12.13, h: 1.4, fontSize: 18.5, paraSpaceAfter: 8 },
  );
  D.deeper(s, 'C3.G11', 'How a beam gets its weight');

  s = D.slide(
    'Text left',
    'How the crowd is drawn again',
    [
      'Imagine a wheel of fortune. Each guess has one field. A heavy guess has a large field.',
      'The wheel has eight arms at **equal distances**. One turn chooses all eight new guesses.',
      'Guess 4 has 30% of the wheel and is chosen three times. Guesses 1, 3, 5 and 7 are gone.',
      'The copies stand at the same place. The random error of the next move separates them. **Without it the crowd would soon be one single guess.**',
    ],
    `DRAWING AGAIN (3 min)
Eight guesses with the weights 6, 22, 3, 30, 9, 18, 4 and 8 percent. Field 4 has 30 percent, so we expect 8 x 0.3 = 2.4 arms. It gets three in this turn. Field 2 gets two, field 6 two, field 8 one.

This is called systematic or low-variance resampling. If a wheel with ONE arm were turned eight times, the best guess (30 percent) would be lost completely in 0.7 to the power of 8 = 6 percent of the cases.

WHEN TO DRAW? Not after every measurement. Each drawing loses variety. A common rule with a number is in C3.G17.

DEMONSTRATION: eight students stand up, each shows some fingers for the own weight. Go along the row and count: every tenth finger may "send a copy". Who was not hit sits down.

Ask: "What happens if the random error of the movement is set to zero?" After a few rounds all guesses are copies of one. If this one is not exactly right, the filter cannot come closer any more. This is called particle deprivation.`,
  );
  await fig(s, G + 'C3_part2_slide31_topic4_wheel.gif', 'Animation: a wheel with eight fields of different size and eight arms turns. The arms choose the guesses that stay', {
    cap: 'Size of a field = weight of a guess. Eight arms choose eight new guesses.',
    key: '**The number of guesses stays the same.**',
  });
  D.deeper(s, 'C3.G17', 'When to draw again');

  s = D.slide(
    'Text left',
    'A particle filter as a short program',
    [
      'The corridor with three doors again, now without cells: x is a list of **1,000 places**.',
      '**move** adds the step, and for each guess its own random error of 10 cm.',
      '**look** weighs each guess and draws a new crowd. The function //choice// is the wheel of fortune.',
      'After “door, 1.5 m, door”: how many guesses are near the right door? 55%. The list of all places gives 57%. **Two very different programs, almost the same belief.**',
    ],
    `CODE (3 min)
Run and checked. The doors are at 2.0, 3.5 and 8.0 m. "Near a door" means less than 30 cm from its middle. The last line counts the guesses within 40 cm of the door at 3.5 m.

THE RESULT DEPENDS ON CHANCE: with the number 0 for the random generator it is 54.6 percent. With 1,000 other numbers: 56.6 percent on average, with a sigma of 4.3. A list with cells of 1 cm, calculated with the same rules, gives 57.0. With only 100 guesses the sigma is 14, with 10,000 guesses the average is 57.1.
Both programs let the robot leave the corridor at the right end. (On the slide "Three doors, one robot" the corridor has an end.)

(The 55 percent on the slide "Three doors, one robot" belong to a sensor and a drive with other noise numbers. Do not compare them.)

Ask: "What do we have to change for a real robot in a building?" The list x becomes three lists (x, y, direction). move uses the wheels. look compares the laser with the map. The structure stays the same.

The lines of the functions need no loop. numpy handles all guesses at once. This also runs on a graphics card.`,
  );
  D.code(
    s,
    `import numpy as np
r = np.random.default_rng(0)
doors = np.array([2.0, 3.5, 8.0])
x = r.uniform(0, 10, 1000)         # 1000 guesses

def move(x, d):
    return x + d + r.normal(0, 0.1, 1000)

def look(x, door):
    near = np.abs(x[:, None] - doors).min(1) < 0.3
    p = np.where(near, 0.8, 0.1)       # ring?
    w = p if door else 1 - p           # weigh
    return r.choice(x, 1000, p=w / w.sum())  # draw

x = look(x, True)
x = move(x, 1.5)
x = look(x, True)
print(np.mean(np.abs(x - 3.5) < 0.4))   # 0.546`,
    5.7, 1.35, 7.03, 4.6, 14,
  );
  D.txt(s, 'Share of the belief within 40 cm of the right door:  **55%** with guesses,  **57%** with a list of all places.', { x: 5.7, y: 6.05, w: 7.03, h: 0.65, fontSize: 15.5, color: X.INK });

  s = D.slide(
    'Text left',
    'How many guesses do you need?',
    [
      'We started the robot 200 times with each number of guesses. How often did it find itself?',
      'With few guesses, none of them stands near the robot at the start. Then nothing good can be drawn.',
      'With 2,000 it works in 83% of the cases, with 5,000 in 99%.',
      'Once the robot knows its place, a few hundred are enough. Good programs **change the number while driving**: many when the guesses are spread, few when they stand together.',
    ],
    `NUMBER OF PARTICLES (3 min)
Own simulation in the building of the last slides (12 x 8 m), 200 runs for each number, 18 m of driving. "Found" means: over the last 8 steps (70 cm of driving) the average error is below 30 cm.

HOW EXACT ARE THESE PERCENTAGES? The rule is sigma = square root of p (1 - p) / 200. Two sigma are 7 points in the middle of the scale, 5 points at 15 or 83 percent, and 1.4 points at 99 percent. So 15 percent for 50 guesses and 13 percent for 100 are the same within chance. An earlier test with 30 runs showed 93 percent for 2,000 and for 5,000 and suggested that more guesses do not help. That was chance: with 30 runs two sigma are up to 18 points. An experiment has an uncertainty too.

The remaining failures: the filter chose the wrong one of the two similar rooms and lost the right group before the corridor.

THE ADAPTIVE METHOD is called KLD sampling (Fox). AMCL, the program in Nav2, has the A for adaptive in its name.

Ask: "The building gets ten times larger. How many guesses for the start?" About ten times as many. C3.G17 calculates how many guesses are needed to have at least one near the robot.`,
  );
  bars(s, J.guesses.found.map((q) => q[0].toLocaleString('en-US')), J.guesses.found.map((q) => pc(q[1])), 5.7, 1.35, 7.03, 4.25, {
    title: 'How often the robot found itself (200 runs each)', xt: 'Number of guesses', col: HX.a, hi: 118, fmt: '0"%"',
    alt: 'Column chart: 15 percent for 50 guesses, 13 for 100, 20 for 200, 52 for 500, 61 for 1,000, 83 for 2,000, 99 percent for 5,000',
  });
  D.card(s, 5.7, 5.75, 7.03, 0.85);
  D.txt(s, 'With 200 runs each percentage can be wrong by up to **7 points** (two sigma).', { x: 5.95, y: 5.75, w: 6.55, h: 0.85, fontSize: 17, valign: 'middle' });
  D.deeper(s, 'C3.G17', 'Guesses that do the work');

  s = D.slide(
    'Text left',
    'Somebody carries the robot away',
    [
      'The robot knows its place. Then somebody lifts it and puts it down in another room. All guesses are now at the wrong place. No guess is near the truth, so **none can be drawn**.',
      'This test is called the **kidnapped robot**.',
      'The way out: in every round 5% of the guesses are put on the map at random. Most of them disappear at once. If the crowd is wrong, one of them is the start of a new crowd.',
      'You know the rule from C3.2: never write a zero.',
    ],
    `KIDNAPPING (3 min)
Own simulation: 200 runs with 1,500 guesses. The robot starts with a known place, drives in the hall and is put into the upper left room at step 30. The curves show the middle (median) of the error over all runs. "Found again" is measured as on the last slide: an average error below 30 cm over the last 8 steps.
Without random guesses: 0 of 200. This does not prove "never": with 0 of 200 the real share can still be up to about 1.5 percent (95 percent range). With 5 percent random guesses: 157 of 200, that is 78.5 percent, with an uncertainty of 6 points (two sigma).

The orange curve jumps higher at first. The new room has a twin, and for a while the filter tests wrong places all over the building.
The violet curve stays low for some time by chance: the wrong place happens to be only a few metres away.

Ask: "What do the 5 percent cost?" The estimate gets a little noisier. Better programs add random guesses only when the measurements suddenly fit badly. In AMCL these are the two recovery_alpha settings. They are switched off by default.

LINK TO MACHINE LEARNING: this is exploration. A learning agent that only uses what it knows never finds something better (D2).`,
  );
  {
    const k = J.kidnapped,
      m = k['0.0'].median;
    lines(s, m.map((_, i) => i + 1), [['No random guesses', m, 't'], ['5% random guesses', k['0.05'].median, 'a']], 5.7, 1.35, 7.03, 3.95, {
      title: 'Error of the place in metres (middle of 200 runs)', xt: 'Step (at step 30 the robot is carried away)', xu: 20, xf: '0', x0: 0, x1: 140, lo: 0, hi: 10, unit: 2,
      alt: 'Line chart: at step 30 both errors jump. Only the filter with random guesses returns to almost zero, at about step 60',
    });
  }
  big(s, 5.7, 5.45, 3.4, '0 of 200', 'found the place again', X.T, 1.2);
  big(s, 9.33, 5.45, 3.4, '157 of 200', 'with 5% random guesses', X.A, 1.2);

  s = D.slide(
    'Title only',
    'Ready to use in ROS 2: AMCL',
    null,
    `AMCL IN NAV2 (3 min)
AMCL = adaptive Monte Carlo localisation. It needs a finished map (C4), a laser scanner and wheel odometry. Its output is the transform map -> odom (C1): how wrong is the wheel odometry on the map?

THE LINES ONE BY ONE
min_particles and max_particles: the number that changes while driving.
update_min_d = 0.25 m and update_min_a = 0.2 rad (11.5 degrees). AMCL looks when the robot has moved more than 25 cm in x or in y, or has turned more than 0.2 rad. 20 cm in x and 20 cm in y are 28 cm together, and it still waits. (The very first scan is always used, and a service can ask for a look.) Why not all the time? A robot that stands still gets almost the same measurement again and again. The random noise is new each time, but the same chair is missing on the map each time. If the filter weighed every scan as independent news, it would report too little uncertainty.
laser_model_type "likelihood_field": for each beam end point one looks up how far the nearest wall is. One look into a prepared table for each beam.
Start: normally a person clicks on the map in RViz. The search over the whole map, as in the animation, must be started separately.

The values are the defaults in the Nav2 documentation, read in December 2026.

Ask: "Which of these settings would you change for a robot that is often carried around?" recovery_alpha_slow and recovery_alpha_fast. Both are 0.0 by default, that means no random guesses.`,
  );
  D.table(
    s,
    [
      ['Question', 'Default setting', 'Why'],
      ['How many guesses?', '500 to 2,000', 'Few when they stand together, many when spread'],
      ['When does it look?', 'after 25 cm in x or y, or 0.2 rad (11°)', 'A robot at rest learns little'],
      ['How does it weigh?', '“likelihood field”', 'Is there a wall on the map where the beam ended?'],
      ['Where does it start?', 'a person clicks on the map', 'Searching everywhere needs time and driving'],
      ['Random guesses?', 'switched off', 'For a robot that is carried around, switch them on'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 3.1, 6.13], fs: 18, rowH: [0.52, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'AMCL = adaptive Monte Carlo localisation. It needs a map (C4), a laser scanner and the wheels.', { x: 0.6, y: 5.85, w: 12.13, h: 0.45, fontSize: 18 });
  src(s, `Default values: ${cites('nav2_amcl')}, read in December 2026`);

  s = D.slide(
    'Title only',
    'Where it gets difficult for the crowd',
    null,
    `DIFFICULT PLACES (3 min)
Go through the four cases and let the class explain each one before you read it.

LONG CORRIDOR: the two side walls look the same everywhere. The crowd stretches along the corridor. This is the same as three equal hills in C3.2.
GLASS: the laser goes through and measures the wall behind it. The map says "wall here", the laser says "wall there".
OLD MAP: the right place gets a small weight, because the shelves have moved.
CROWD OF PEOPLE: most beams end at legs. A good beam model has a part for "somebody stands in front" (C3.G11).

THE CHEAP HELP: a printed marker (C3.6) tells place and direction at once. A few of them at difficult places are enough.

Ask: "Which of the four cases do you have in our building?" Walk around and make a list. It is a good small project.`,
  );
  [
    ['A long corridor without doors', 'Every place along it looks the same. The crowd stretches out.', X.T],
    ['Glass walls', 'The laser goes through. It measures the wall behind the glass.', X.S],
    ['An old map', 'The shelves have been moved. The right place no longer fits.', 'B87B0F'],
    ['Many people around the robot', 'Most beams end at legs. The walls are hidden.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = 1.4 + Math.floor(i / 2) * 1.7;
    D.card(s, x, y, 5.95, 1.55);
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.15, w: 5.45, h: 0.45, fontSize: 19, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: y + 0.68, w: 5.45, h: 0.8, fontSize: 17 });
  });
  D.txt(s, ['**A cheap help for all four:** a few printed markers (C3.6) at the difficult places. One look gives place and direction.', '**Every unknown needs more guesses.** For x, y and direction a few thousand are enough. For 15 unknowns take a Kalman filter.'], {
    x: 0.6, y: 5.0, w: 12.13, h: 1.6, fontSize: 18, paraSpaceAfter: 8,
  });
  D.deeper(s, 'C3.G17', 'Why unknowns are costly');

  // ════════════════ C3.8
  D.section('C3.8 Tracking people and objects', 'C3.8');
  s = opener(
    'C3.8',
    'Who is who?',
    ['The detector finds five people, many times per second, and forgets them each time. The robot needs a memory.'],
    `About ${T['C3.8']} minutes`,
    `TRANSITION (1 min)
Until now the robot asked: where am I? Now it asks: where are the others? The mathematics is the same. Every person gets a small Kalman filter.

Look at the numbers in the animation. They stay with the persons, also when two of them cross, and when one goes behind the pillar.

Ask: "Which of the five would you watch most closely if you were the robot?" The one who comes towards you. For this you need the speed, and the speed needs a memory.`,
  );
  await D.fit(s, G + 'C3_part2_slide36_topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: five numbered points move through a room and draw coloured trails');

  s = D.slide(
    'Text top',
    'A detector has no memory',
    [
      'Five simulated people walk through a room with a pillar. The detector misses about one in four, mostly because somebody stands in front. Left: every detection gets the number of the nearest old position. Right: a Kalman filter for each person.',
    ],
    `WHY TRACKING (4 min)
The animation is simulated: 16 seconds, five people, camera at the lower edge of the room, position noise 8 cm, 10 percent missed by chance, more missed behind the pillar and behind each other, some false detections.

LEFT: 18 numbers for 5 people after 16 seconds.
RIGHT: 5 numbers for 5 people.

THIS RUN IS A GOOD ONE. We calculated 40 different scenes. The method on the right gave exactly 5 numbers in 10 of them, the middle was 6 to 7, the worst 10. The method on the left gave 10 to 19, the middle was 14. The slide "How good is a tracker?" shows averages.

WHAT DOES 18 MEAN? Not 18 people at the same time: at every moment the left list has at most five entries. The same person gets a new number again and again. (The left method has a small memory too: it keeps an old position for three missed pictures.)

Ask: "A program counts visitors with the left list. What does it report?" 18 instead of 5. And everything that needs "the same person as before" goes wrong: the speed, the direction, "I let this person pass first".

WHERE IS THIS USED? Cars, delivery robots in corridors, counting people, cells under a microscope, conveyor belts.

PRIVACY: a position with a number can be personal data when it can be connected with a person. The tracker needs only points, no faces. Good design deletes the picture on the robot as soon as the point is calculated. This is a good start and not enough: the path of a person with a number can be personal data too. Then the law asks for a reason, a purpose, a time limit and information for the people. Law in Türkiye: KVKK, in the EU: GDPR. Ask the data protection office of your university before you record people. More in E3.`,
  );
  await D.fit(s, G + 'C3_part2_slide37_topic8_track.gif', 0.6, 2.4, 12.13, 3.75, 'Animation: the same five people twice. On the left the numbers change all the time, on the right each person keeps one number');
  D.txt(s, '**Privacy:** the tracker needs points, no faces. Delete the picture as soon as the point is calculated. The path of a person can still be personal data: ask for the rules before you record people (E3).', { x: 0.6, y: 6.2, w: 12.13, h: 0.6, fontSize: 16 });
  src(s, `Law: ${cites('kvkk6698', 'eu2016-679')}`, 0.6, 6.76, 7);

  s = D.slide(
    'Title only',
    'Four steps, ten times per second',
    null,
    `THE TRACKING LOOP (3 min)
This is the structure of most trackers, for example of SORT from 2016.

1. PREDICT: every person is moved to where he or she should be now. State: place and speed. The same filter as for the cart.
2. ASSIGN: which detection belongs to whom? The next two slides.
3. CORRECT: the assigned detection corrects the filter of this person.
4. BIRTH AND DEATH: a detection without a person may be a new person, or a false detection. A person without a detection may be hidden, or gone.

Ask: "Which of the four steps are new, compared with the cart?" Only 2 and 4. The cart was alone on its rail.

Every person has an own small filter with 4 numbers. For 20 people this is very little work for a computer.`,
  );
  [
    ['Predict', 'Where should each person be now? The place moves with the speed. The circle around it gets larger.', X.T],
    ['Assign', 'Which detection belongs to which person? Look for the best solution for all together.', X.INK],
    ['Correct', 'The detection pulls the guess to the right place. The circle gets smaller.', X.A],
    ['Birth and death', 'Somebody new? Somebody gone? Or was it a false detection?', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 1.45, 2.86, 3.1);
    D.dot(s, x + 0.2, 1.65, 0.6, r[2], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: x + 0.92, y: 1.65, w: 1.9, h: 0.6, fontSize: 18, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.2, y: 2.45, w: 2.5, h: 2.0, fontSize: 17 });
    if (i < 3) D.line(s, x + 2.88, 2.9, x + 3.07, 2.9, { w: 3, arrow: true });
  });
  D.txt(s, ['Steps 1 and 3 are the Kalman filter of the cart, once for every person: “place and speed”.', 'Steps 2 and 4 are new. The next slides explain them.'], { x: 0.6, y: 4.9, w: 12.13, h: 1.2, fontSize: 19, paraSpaceAfter: 8 });
  src(s, `This loop: ${cites('bewley2016')}`);

  s = D.slide(
    'Title only',
    'The life of a number',
    null,
    `BIRTH AND DEATH (3 min)
A diagram of this kind is called a state machine: boxes are states, arrows are reasons for a change. We meet it again in C6 (behaviour of robots).

CANDIDATE: a new detection does not get a number at once. A false detection usually appears only once.
CONFIRMED: after three detections the person gets a number. Plans use confirmed persons: follow, count, let pass. THE SAFETY STOP IS DIFFERENT: it reacts to every obstacle, confirmed or not, with a number or without one. It must not wait for a tracker.
LOST: no detection fits. The filter goes on predicting without correction, and the circle grows. If a detection appears inside the circle, the person keeps the number.
DELETED: after 2 seconds (our setting) the number is given up. If the person comes back later, he or she gets a new number.

Ask: "What happens if the robot keeps lost people for a long time?" The list contains places where nobody stands any more: the person turned round behind the pillar, or left the room. The table on the slide "How good is a tracker?" shows this for five people who all stay in the room.

Ask: "And for a car? Is it a good idea to react only after three detections?" At 30 pictures per second three detections are 0.1 seconds. That is acceptable for the number. A careful car brakes earlier.`,
  );
  box(s, 'Candidate', 'seen for the first time', 0.6, 1.9, 2.9, 1.15, X.G, { fs: 20, fs2: 15 });
  box(s, 'Confirmed', 'has a number', 5.2, 1.9, 2.9, 1.15, X.OK, { fs: 20, fs2: 15 });
  box(s, 'Lost', 'the filter goes on alone', 9.83, 1.9, 2.9, 1.15, X.A, { fs: 20, fs2: 15 });
  D.line(s, 3.6, 2.47, 5.1, 2.47, { w: 3, arrow: true });
  D.txt(s, 'seen 3 times', { x: 3.5, y: 2.05, w: 1.7, h: 0.35, fontSize: 15, align: 'center', color: X.G });
  D.line(s, 8.2, 2.25, 9.73, 2.25, { w: 3, arrow: true });
  D.txt(s, 'not seen', { x: 8.15, y: 1.85, w: 1.65, h: 0.35, fontSize: 15, align: 'center', color: X.G });
  D.line(s, 9.73, 2.72, 8.2, 2.72, { w: 3, arrow: true });
  D.txt(s, 'seen again', { x: 8.15, y: 2.8, w: 1.65, h: 0.35, fontSize: 15, align: 'center', color: X.G });
  D.line(s, 2.05, 3.12, 2.05, 3.85, { w: 3, arrow: true });
  D.txt(s, ['not seen again:', '**it was a false detection**'], { x: 0.6, y: 3.95, w: 3.4, h: 0.75, fontSize: 16, paraSpaceAfter: 2 });
  D.line(s, 11.28, 3.12, 11.28, 3.85, { w: 3, arrow: true });
  D.txt(s, ['lost for more than 2 seconds:', '**the number is deleted**'], { x: 9.0, y: 3.95, w: 3.73, h: 0.75, fontSize: 16, align: 'right', paraSpaceAfter: 2 });
  D.txt(
    s,
    ['Three detections before a number is given: this removes most false detections.', 'Two seconds of patience: a person may walk behind a pillar and come out again **with the same number**.'],
    { x: 0.6, y: 5.2, w: 12.13, h: 1.2, fontSize: 19, paraSpaceAfter: 8 },
  );

  s = D.slide(
    'Text left',
    'The nearest is not always the right one',
    [
      'Two people, A and B, walk to the right, one behind the other. Until the next picture each of them moves about a metre. Which circle belongs to whom?',
      '[[a|Nearest first:]] the left circle is 10 cm beside B, so B gets it. Then A has to jump over B. Two names are exchanged.',
      '[[k|Best together:]] try all combinations and take the smallest total. Now everybody walks one step.',
      'With five people there are 120 combinations.',
    ],
    `WHO BELONGS TO WHOM? (4 min)
The table is called a cost matrix: rows are the known persons, columns the new detections, the number is the distance.
Nearest first: the smallest number is 0.1 (B with circle 1). What remains is A with circle 2: 2.1. Total 2.2.
Best together: 0.9 + 1.1 = 2.0.

DEMONSTRATION: put two students A and B in front of the class. The class closes its eyes, both take one step to the right. Eyes open: "Who is who?"

For 5 persons there are 5 x 4 x 3 x 2 x 1 = 120 combinations. For 20 persons more than 2 million million million. Nobody tries them all, see the next slide.

Ask: "What would help here besides the distance?" The colour of the clothes. The direction in which both walked before. The second one is the next slide.`,
  );
  await fig(s, A + 'C3_part2_slide39_topic8_assoc.png', 'Two persons A and B and two circles. Nearest first crosses the arrows, best together moves each one step');
  D.table(
    s,
    [
      ['Distance (m)', 'left circle', 'right circle'],
      ['**Person A**', '[[k|0.9]]', '[[a|2.1]]'],
      ['**Person B**', '[[a|0.1]]', '[[k|1.1]]'],
    ],
    { x: 5.7, y: 3.65, w: 7.03, colW: [2.43, 2.3, 2.3], fs: 18, rowH: [0.5, 0.6, 0.6] },
  );
  D.txt(s, ['[[a|Nearest first: 0.1 + 2.1 = 2.2 m]]', '[[k|Best together: 0.9 + 1.1 = 2.0 m]]'], { x: 5.7, y: 5.6, w: 7.03, h: 0.95, fontSize: 19, paraSpaceAfter: 6 });

  s = D.slide(
    'Text left',
    'The prediction makes the puzzle easy',
    [
      'The filters know the speed of each person. So the robot compares with the **predicted** places, no longer with the old ones.',
      'Now every circle lies 10 cm beside the right person. Even “nearest first” finds the right answer.',
      'For many people, a function of SciPy finds the smallest total without trying all combinations.',
      'Pairs that are too far apart are forbidden. This is a gate again.',
    ],
    `PREDICT FIRST, THEN ASSIGN (3 min)
Both people walk one metre to the right per picture. The prediction puts A to 1.0 m and B to 2.0 m. The detections are at 0.9 and 2.1 m.

THE FUNCTION: linear_sum_assignment(distance) gets the table with the distances and returns the best pairs. The best known method for this problem is the Hungarian method, published by Harold Kuhn in 1955. SciPy uses another one, a modified Jonker-Volgenant algorithm (Crouse, 2016). Both find the same best total.

The three lines of code were run: they return A with the first and B with the second circle.

Ask: "When does the prediction fail?" When people stop or turn suddenly, or after a long time behind a pillar. Then the total for all together helps again.

LINK TO MACHINE LEARNING: instead of the distance one can use the similarity of the appearance. And the detector DETR is trained with the same kind of assignment (part 1).`,
  );
  await fig(s, A + 'C3_part2_topic8_predicted.png', 'Above: persons A and B at their old places, the left circle is nearest to B. Below: at their predicted places each one is next to the right circle');
  D.code(
    s,
    `from scipy.optimize import linear_sum_assignment

distance = [[0.9, 2.1],     # person A
            [0.1, 1.1]]     # person B
person, circle = linear_sum_assignment(distance)
# circle = [0, 1]: A gets the left, B the right one`,
    5.7, 3.75, 7.03, 2.15, 14.5,
  );
  src(s, `Methods: ${cites('kuhn1955', 'crouse2016', 'scipy_lsa')}`, 5.7, 6.15, 7.03);
  D.deeper(s, 'C3.G18', 'Gates and assignment');

  s = D.slide(
    'Text left',
    'Gone behind the cupboard',
    [
      'The person disappears, and the detector finds nothing. The filter goes on predicting: same speed, same direction.',
      'The violet circle should contain the person in 95% of the cases. It grows, because nothing corrects the filter. After 1.9 seconds its radius is almost **one metre**.',
      'Then a person appears inside the circle and keeps the number 7. The circle is small again.',
      'If the person turned around in there, the prediction would be wrong. **But the large circle warns the robot.**',
    ],
    `HIDDEN PEOPLE (3 min)
Simulated: walking speed 1.15 m/s. At the end of the hidden part the prediction is wrong by 15 cm. The 95 percent circle has a radius of 98 cm.

Many simple robots have no such memory: they brake for a pedestrian, the pedestrian walks behind a parked car, and the program says "free".

Ask: "How should a car behave when a child disappears behind a parked car?" The circle grows. It reaches the lane after about a second. So: slow down now, before anything is seen. This is a strong argument for calculating with uncertainty.

The size of the circle comes from the noise number "how much can a person change the speed?". Here it is the sigma of an unknown acceleration, 0.6 m/s2, drawn anew ten times per second. After one second the speed can then differ by 0.6 x 0.1 x square root of 10 = 0.19 m/s (one sigma). For a running child it should be larger.

Technical word: occlusion.`,
  );
  await fig(s, G + 'C3_part2_slide40_topic8_occ.gif', 'Animation: a person walks behind a cupboard, the circle of the filter grows until the person appears again');
  big(s, 5.7, 4.25, 2.25, '1.9 s', 'not seen', X.INK, 1.35);
  big(s, 8.09, 4.25, 2.25, '98 cm', 'radius of the 95% circle', X.T, 1.35);
  big(s, 10.48, 4.25, 2.25, '15 cm', 'error of the prediction', X.A, 1.35);
  D.txt(s, 'Orange: the guess. Violet: 95% circle. Grey ring: the real person.', { x: 5.7, y: 5.8, w: 7.03, h: 0.35, fontSize: 14.5, color: X.G });

  s = D.slide(
    'Title only',
    'How good is a tracker?',
    null,
    `MEASURING TRACKERS (4 min)
Own simulation: 30 different minutes with 5 people each. All numbers are averages per minute. The detector alone misses 27 percent, mostly because of the pillar and because people cover each other. Our room is a hard case: the camera stands at the height of the people.

COLUMN BY COLUMN
Numbers given: five would be right.
Exchanged: how often a person gets another number.
Ghosts: tracks that get no person of their own, on average over all pictures. In most cases nobody stands within 50 cm (0.87 of the 0.91 in the last row): the person was hidden and walked elsewhere. The rest are second tracks for a person who already has one.
The rule for counting is the usual one (CLEAR): a pair of the last picture stays together as long as it is closer than 50 cm, the rest is assigned anew.

NOT IN THE TABLE: the part of the time in which a person has no track. From top to bottom 17, 14, 8 and 8 percent. The filter bridges short gaps: the 27 percent of the detector become 8.

COMPARE 0.5, 2 AND 6 SECONDS of memory. Longer memory: fewer numbers, but more ghosts. With 6 seconds there are 0.9 ghosts on average. This does not mean one ghost all the time: 63 percent of the pictures have at least one, with 2 seconds 27 percent. All five people stay in the room for the whole minute, so the table says nothing about people who left.

Ask: "Which setting for counting visitors, which for a robot that lets people pass?" The long one and the short one.

SAFETY: a short memory forgets a person who is hidden. A person who disappears behind a cupboard is still there. So the safety stop must never depend on this list. It uses the distance sensors directly, and the robot drives slowly where somebody can step out.

14 exchanges per minute are still too many. What helps: a camera under the ceiling, a second camera, or the appearance of the clothes in addition to the position.

ByteTrack (2022) uses the boxes with a low score too: a person who is half hidden gets a low score. The usual measures MOTA, IDF1 and HOTA are in C3.G18.`,
  );
  {
    const m = J.tracker,
      f = (k, name) => [name, String(Math.round(m[k].n)), String(Math.round(m[k].switch)), m[k].ghost.toFixed(m[k].ghost < 0.1 ? 2 : 1)];
    D.table(
      s,
      [['One minute, 5 people', 'Numbers given', 'Numbers exchanged', 'Ghosts (average)'], f('last', 'Nearest old place, no filter'), f('kf5', 'Kalman filter, memory 0.5 s'), f('kf20', '**Kalman filter, memory 2 s**'), f('kf60', 'Kalman filter, memory 6 s')],
      { x: 0.6, y: 1.4, w: 12.13, colW: [4.6, 2.3, 2.6, 2.63], fs: 18, rowH: [0.55, 0.65, 0.65, 0.65, 0.65] },
    );
  }
  D.txt(
    s,
    ['Five numbers would be perfect. **Exchanged:** a person gets another number. A **ghost** is a reported person without a real one: the filter went on in a wrong direction, or one person has two numbers.', '**A long memory gives ghosts, a short memory gives new numbers.** Counting visitors: the long one. Letting people pass: the short one. **The safety stop never depends on this list.**'],
    { x: 0.6, y: 4.95, w: 12.13, h: 1.5, fontSize: 18.5, paraSpaceAfter: 8 },
  );
  src(s, 'Own simulation, average of 30 minutes');
  D.deeper(s, 'C3.G18', 'How trackers are scored');

  s = D.slide(
    'Text left',
    'Where will you be in two seconds?',
    [
      'A robot in a corridor must decide now where to drive. It needs the place of the person **in the future**.',
      'The simplest prediction: everybody goes on in the same way. After one second it is wrong by 35 cm, after two by 93 cm.',
      'That is better than “everybody stands still”. After four seconds it is **worse**. People have goals: doors, friends, coffee machines.',
      'So robots predict only a short time, and they do it again ten times per second.',
    ],
    `PREDICTION OF PEOPLE (3 min)
Own simulation: 30 minutes, 5 people who walk from goal to goal and choose a new one again and again. The curves show the median error. At time 0 it is 6 cm, because the filter does not know the present place exactly either.
Going on: 0.5 s: 18 cm, 1 s: 35 cm, 2 s: 93 cm, 3 s: 1.8 m, 4 s: 2.9 m.
Standing still: 1 s: 90 cm, 2 s: 1.7 m, 3 s: 2.3 m, 4 s: 2.7 m.
The crossing lies between 3 and 4 seconds. These are simulated people. Real people in a long corridor are easier to predict, in a cafeteria they are more difficult.

Ask: "What information would make the prediction better?" The map (people do not walk through walls), the direction of the head, other people, the time of day. Networks learn this from recorded paths. For short times the straight line is a strong opponent: in a study of 2020 it was as good as several networks.

MORE in C5 (planning around moving obstacles) and E2 (robots and people).`,
  );
  {
    const p = J.prediction;
    lines(s, p.h, [['“Everybody goes on”', p.moving, 'a'], ['“Everybody stands still”', p.still, 't']], 5.7, 1.35, 7.03, 3.95, {
      title: 'Error of the prediction in metres (median)', xt: 'How far into the future (s)', xu: 0.5, xf: '0.0', x0: 0, x1: 4, lo: 0, hi: 3, unit: 0.5,
      alt: 'Line chart: the prediction with constant speed is better up to 3 seconds and worse at 4 seconds',
    });
  }
  eqc(s, 'cv', 5.7, 5.45, 7.03, 0.95, 21);
  src(s, `Own simulation. A strong simple method on real data: ${cites('scholler2020')}`, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Too much caution stops the robot',
    [
      'A person comes towards the robot. The circles hold nine of ten possible places of this person after 1, 2 and 3 seconds.',
      'After two seconds the circle is wider than the corridor. A robot that avoids every possible place finds no free way. It stands still. This is called the **freezing robot problem**.',
      'What helps: plan only a short time ahead, and remember that **people make room too**. A robot that slowly moves to one side is understood.',
    ],
    `THE FREEZING ROBOT (3 min)
The radii come from the simulation of the last slide: 90 percent of the errors are below 1.0 m after one second, 2.5 m after two, 4.2 m after three.

The circle is large because it contains all possibilities: the person could stop, turn or enter a room.

DEMONSTRATION: two students walk towards each other in a narrow aisle. Watch how early they decide on a side, and how they show it. People solve the problem together. This is called cooperation, and it is missing in the simple calculation.

Trautman and Krause described the problem in 2010 and showed that a model in which people also give way finds a path.

Ask: "What could a robot do to show its side early?" Drive a little to one side, turn the front, use a light (E2).

THE NEXT TOPIC follows one single thing, by its look and without a detector.`,
  );
  await fig(s, A + 'C3_part2_topic8_future.png', 'A corridor of three metres from above. A robot on the left, a person on the right. Three growing circles show where the person can be after one, two and three seconds. The third almost reaches the robot', {
    key: 'If every possible place is forbidden, **there is no way left**.',
  });
  src(s, `The problem and a solution: ${cites('trautman2010')}. Circles: own simulation`, 5.7, 6.7, 7.03);

  // ════════════════ C3.10
  await require('./C3_part2_deck_slides_one_thing.js')(H);

  // ════════════════ C3.9
  D.section('C3.9 Factor graphs', 'C3.9');
  s = opener(
    'C3.9',
    'Can you change the past?',
    ['A filter keeps only the present. A graph keeps the whole drive. When it learns something new, it corrects all of it.'],
    `About ${T['C3.9']} minutes`,
    `TRANSITION (1 min)
The animation: 72 places of a drive around a block. White points: places. Teal: measurements of the wheels between neighbours. Orange springs: the robot recognised a place where it had been before. The springs pull, and the whole path moves until everything fits as well as possible.

Ask: "Which part of the path was moved by the orange springs?" All of it, also the places on the other side of the block, where nothing was recognised.

This topic prepares C4: many modern map programs work in this way.`,
  );
  await D.fit(s, G + 'C3_part2_slide43_topic9_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a crooked chain of points is pulled into a clean rectangle by springs');

  s = D.slide(
    'Text top',
    'A filter jumps, a graph bends',
    [
      'A robot drives around a block with its wheels only. After one lap of 26 metres it recognises the place where it started. Both programs get this information at the same moment. They do something different with it.',
    ],
    `FILTER AND GRAPH (5 min)
Let it run and stop at the moment when the robot recognises the start.

LEFT, THE FILTER: it keeps only the present. It learns "you are over there" and jumps by 2.2 m. The present is right now. But the path behind it, and the walls that were drawn on the way (grey points), stay crooked. The measurements of the past are gone.
RIGHT, THE GRAPH: it kept all measurements. It asks: "How must the whole path look, so that ALL measurements fit as well as possible?" The 2.2 m are spread over the whole drive, a few centimetres for each step. The walls move along.

NUMBERS: average error of the 64 places before: 1.2 m. After: 8 cm. (The jump on the left is drawn as the simplest possible filter: the last place is set to what the loop says.)

Ask: "When is a filter enough?" When only the present matters: balancing, flying, docking. "When do you need the past?" When you build something from it: a map, a 3D model.

The technical words: filtering uses the past to estimate the present. Smoothing uses all measurements to estimate the whole path.

Everyday example: a detective story. On the last page you learn who did it. A filter closes the book and knows the murderer. A smoother goes back through all chapters: "So that is why he had wet shoes on page 20."`,
  );
  await D.fit(s, G + 'C3_part2_slide44_topic9_smooth.gif', 0.6, 2.25, 9.6, 4.35, 'Animation: two copies of a crooked drive. On the left only the last point jumps, on the right the whole path becomes a clean rectangle');
  big(s, 10.45, 2.3, 2.28, '1.2 m', 'average error of the path before', X.A, 1.5);
  big(s, 10.45, 3.95, 2.28, '8 cm', 'after, with the graph', X.OK, 1.5);
  D.txt(s, 'Grey points: walls that the robot drew on its map.', { x: 10.45, y: 5.65, w: 2.28, h: 0.95, fontSize: 14.5, color: X.G });

  s = D.slide(
    'Text left',
    'Every measurement is a spring',
    [
      'Three places on a line. The wheels say: 1.0 m from the first to the second, and 1.0 m to the third. A camera says: the third is **2.3 m** from the first.',
      'This does not fit together. Something is wrong, but the robot cannot know what.',
      'Imagine springs. Each measurement is a spring with its own length. Let go, and they pull until there is balance.',
      'The missing 30 cm are shared: 10 cm for each spring. The second place moves too, although the camera never saw it.',
    ],
    `THE SPRING MODEL (5 min)
Do it on the board with numbers. Unknown: x1 and x2 (x0 is fixed at 0).
Tension = (x1 - 1.0)^2 + (x2 - x1 - 1.0)^2 + (x2 - 2.3)^2.
At the start (x1 = 1.0, x2 = 2.0): 0 + 0 + 0.09 = 0.09.
At the end (x1 = 1.1, x2 = 2.2): 0.01 + 0.01 + 0.01 = 0.03. It cannot become zero, because the measurements contradict each other.

DEMONSTRATION with rubber bands: three students in a row, connected with rubber bands of equal length, another band directly from the first to the third. Pull the first and the third apart. The one in the middle moves too.

NAMES: the unknown places are the variables, the springs are the factors. Together: a factor graph. Every kind of measurement can be a spring: wheels, inertial sensor, satellites, marker, laser. A new sensor means a new kind of spring. The rest of the program stays the same.`,
  );
  await fig(s, G + 'C3_part2_slide45_topic9_spring.gif', 'Animation: three points connected by springs move until the tension is shared');
  eqc(s, 'spr', 5.7, 4.75, 7.03, 0.9, 17);
  D.txt(s, 'Tension at the start: **0.09**. In balance: **0.03**. It does not become zero, because the measurements contradict each other.', { x: 5.7, y: 5.8, w: 7.03, h: 0.8, fontSize: 16 });

  s = D.slide(
    'Text left',
    'Exact measurements are stiff springs',
    [
      'Not all measurements are equally good. An exact one gets a **stiff** spring, a poor one a **soft** spring.',
      'If camera and wheels are equally exact, the third place is at 2.20 m. If the camera is ten times as exact, the wheels have to give way: 2.30 m.',
      'The stiffness is 1 divided by sigma squared. You know this from the wall: **twice as exact counts four times**.',
      'A Kalman filter with the same numbers gives the same 2.20 m.',
    ],
    `STIFFNESS (3 min)
Calculated, camera compared with the wheels:
half as exact: x2 = 2.10 m,
equally exact: 2.20 m,
twice as exact: 2.27 m,
ten times as exact: 2.30 m.

THE SAME AS A KALMAN FILTER: the wheels alone give 2.0 m for the third place with a variance of 1 + 1 = 2. The camera says 2.3 with a variance of 1. K = 2 / (2 + 1) = 2/3. Result: 2.0 + 2/3 x 0.3 = 2.2 m. For straight problems both methods give the same present. The graph also gives the better second place, 1.1 m.

Ask: "Where does the number for the stiffness come from?" From the same place as in the Kalman filter: measure the noise of the sensor.

So the graph has the same weak point: if you say that a bad measurement is exact, everything is bent to fit it.`,
  );
  await fig(s, A + 'C3_part2_topic9_stiff.png', 'Three rows of springs. With a soft camera spring the third place is at 2.10 metres, with an equal one at 2.20, with a very stiff one at 2.30', {
    key: 'More exact means stiffer. **The others have to give way.**',
  });

  s = D.slide(
    'Text left',
    'You know this calculation from learning',
    [
      'For every measurement k take the difference between measured and expected, square it, divide by sigma squared. Add everything up.',
      'This is a **loss function**, as in the training of a neural network. The unknowns x are places instead of weights.',
      'But this problem is much easier. Near the solution the loss has almost the shape of a bowl. The program can calculate where the bottom of the bowl is and jump there.',
      'For our 72 places **three steps** are enough.',
    ],
    `LEAST SQUARES (3 min)
The drive goes on for a little more than one lap: 72 places, nine of them recognised. The loss: 13,716 at the start, 211 after one step, 37.0 after two, 36.5 after three. Then nothing changes any more. It does not reach zero, because every wheel measurement has a small error.

IN THE FORMULA: x stands for all unknown places together, k counts the measurements. Division by sigma squared is the stiffness of the spring.

WHY SO FAST? Gradient descent knows only the direction downhill. The method here (Gauss-Newton) also knows the curvature and jumps to the bottom of the bowl. The bowl is almost right, because the equations are only slightly curved.

Ask: "Why do we not train networks in this way?" The table with the curvature would have (number of weights) squared entries. For millions of weights this is impossible. For a robot's path the table is almost empty, see the next slide.

The method step by step is in C4.G4.`,
  );
  eqc(s, 'ls', 5.7, 1.35, 7.03, 1.35, 21);
  bars(s, ['start', 'step 1', 'step 2', 'step 3'], [13716, 211, 37, 36.5], 5.7, 2.9, 7.03, 3.0, { title: 'Loss of the drive with 72 places', col: HX.a, hi: 16500, fmt: '#,##0', lf: 16, gap: 60, alt: 'Column chart: 13,716 at the start, then 211, 37 and 36.5' });
  D.txt(s, 'After step 3 the value does not change any more. The rest, 36.5, are the small errors of all measurements.', { x: 5.7, y: 6.0, w: 7.03, h: 0.6, fontSize: 15.5 });

  s = D.slide(
    'Text left',
    'Why it is fast: the table is almost empty',
    [
      'To jump to the bottom of the bowl, the program solves a table with one row and one column for each place.',
      'A field has a value only if a measurement connects the two places. The wheels connect [[s|neighbours]]. Recognised places connect [[a|the end with the start]].',
      '95% of the fields are empty. A good program skips the empty fields.',
      'This is why a robot can correct a path with thousands of places on a normal computer.',
    ],
    `AN ALMOST EMPTY TABLE (2 min)
The picture: 72 places, so 72 x 72 = 5,184 fields. 232 of them have a value: 4.5 percent. Teal: the diagonal and the neighbours, connected by the wheels. Orange: nine recognised places.

Each field is in truth a small table of 3 x 3 numbers, because a place has x, y and a direction.

If a robot drives ten times as far, a full table would have 100 times as many fields. The filled ones grow only ten times.

Such tables are called sparse. The order in which the unknowns are solved decides how many empty fields get filled on the way.

Newer programs do not start again after each new measurement. They change only the part of the solution that is affected (iSAM2, Kaess and others, 2012).

C4.2 shows how a robot recognises places and builds its map with such a graph.`,
  );
  await D.fit(s, A + 'C3_part2_slide46_topic9_sparse.png', 5.7, 1.35, 4.6, 4.6, 'Table with 72 rows and columns. Only the diagonal and two corners are filled');
  big(s, 10.5, 1.35, 2.23, '5,184', 'fields', X.INK, 1.35);
  big(s, 10.5, 2.85, 2.23, '232', 'have a value', X.S, 1.35);
  D.txt(s, ['[[s|Teal:]] neighbours, connected by the wheels', '[[a|Orange:]] recognised again'], { x: 10.5, y: 4.4, w: 2.23, h: 1.6, fontSize: 15, paraSpaceAfter: 6 });
  src(s, `Correcting a path while the robot drives: ${cites('kaess2012')}`, 5.7, 6.2, 7.03);

  s = D.slide(
    'Text left',
    'A closed loop repairs the shape, not the size',
    [
      'A robot drives a square. Its wheels report four sides of 2.05 m and corners that are 1.7° too large. The end point lies 17 cm beside the start.',
      'Then the camera says: “I am back at the start.” One more spring.',
      'The graph closes the square, and all corners become right angles.',
      'But the sides are still 2.05 m long. In truth they are 2.00 m. A square of 2.05 m closes just as well. **No measurement contradicts it.**',
    ],
    `WHAT A LOOP CAN AND CANNOT DO (3 min)
Calculated with the free library GTSAM. The wheels say after each side: 2.05 m and a turn of 1.60 rad (91.7 degrees). A right angle is 1.571 rad.

BEFORE: the last point is at (0.12, -0.11) instead of (0, 0): 17 cm away.
AFTER: it is at (0.00, 0.00), and the corners have 90.0 to 90.1 degrees.

Ask: "Why did the graph not repair the length of the sides?" Because nothing contradicts it. All four sides are wrong by the same factor. A closed loop tells nothing about the scale.

"What would repair it?" A measurement that knows the true size: a marker with a known size, two beacons with a known distance, a satellite receiver.

This sentence is important for C4: recognising a place repairs the shape of a map.

The program with 13 lines is in C3.G19.`,
  );
  await fig(s, A + 'C3_part2_topic9_square.png', 'Left: four sides that do not close, the end is 17 cm beside the start. Right: a closed square with right angles. In both pictures the side is 2.05 metres', {
    cap: 'Left: only the wheels. Right: with the spring “back at the start”.',
    key: 'A constant error of the wheels stays hidden. **Calibration (C3.2) is still necessary.**',
  });
  D.deeper(s, 'C3.G19', 'The program with GTSAM');

  s = D.slide(
    'Text left',
    'One wrong memory bends the whole map',
    [
      'The program reports: “I know this place.” But it is another one that looks the same: a **wrong spring**.',
      'The graph pulls the path together until the two places almost touch. The average error rises from 10 cm to **4.6 m**.',
      'The help: springs that **give up**. A spring that is stretched much too far loses its force. This is called a robust loss.',
      'With it the error is 10 cm again, although the wrong spring is still there.',
    ],
    `WRONG LOOPS (3 min)
Own calculation: the drive of the last slides with 72 places. One false connection was added: "place 20 and place 52 are the same". In truth they are far apart.
Only true loops: average error 10 cm. With one wrong loop and normal springs: 458 cm. The two places are 9.6 m apart in truth and 85 cm apart in the wrong result. With springs that give up (Cauchy loss): 10 cm. All three start from the path of the wheels and run until the loss does not fall any more.

200 OTHER DRIVES: true loops 13 cm, one wrong loop 4.5 m, robust 13 cm (medians).

In a filter a wrong measurement disturbs the present. In a graph it disturbs the whole path.

Ask: "Where do such wrong memories come from?" Hotels, offices, tunnels, warehouses. The technical term is perceptual aliasing.

LIMIT: a robust loss can also switch off RIGHT springs, if the start is bad. In our 200 drives this did not happen, so with such a start it is rare (at most about 1.5 percent, 95 percent range), but not impossible. In practice one first checks each new loop strictly. C4.G5 continues here.

LINK TO MACHINE LEARNING: the Huber loss in regression is the same tool, against wrong labels.`,
  );
  await fig(s, A + 'C3_part2_slide48_topic9_robust.png', 'Three maps: clean, completely twisted by one wrong connection, and clean again with robust springs');
  big(s, 5.7, 4.1, 2.25, '10 cm', 'only right springs', X.OK, 1.35);
  big(s, 8.09, 4.1, 2.25, '4.6 m', 'one wrong spring', X.A, 1.35);
  big(s, 10.48, 4.1, 2.25, '10 cm', 'wrong spring that gives up', X.OK, 1.35);
  D.txt(s, 'Average error of the path. The wrong spring says “place 20 is place 52”.', { x: 5.7, y: 5.65, w: 7.03, h: 0.4, fontSize: 15, color: X.G });

  s = D.slide(
    'Title only',
    'Three ways to handle outliers',
    null,
    `THE SAME ENEMY THREE TIMES (2 min)
An outlier is a measurement that has nothing to do with the truth. In part 1 and today we met it in three places. Let the class explain each row with an example.

RANSAC (C3.7): many corner points at once, half of them wrong. Try a few, let the others vote. The wrong ones do not agree with each other.
GATE (C3.3): one measurement after the other. Compare with the expectation before it enters.
ROBUST LOSS (C3.9): all measurements stay in, but the ones that do not fit lose their force.

Ask: "What do the three have in common?" All of them compare a measurement with the others, or with what is already known. A single measurement without any comparison cannot be checked.

"And which one fails if most measurements are wrong?" All of them, if the wrong ones agree with each other.`,
  );
  D.table(
    s,
    [
      ['Situation', 'What the program does', 'Name', 'Topic'],
      ['Many candidates at once, perhaps half of them wrong', 'Let them vote. The largest group that agrees wins', '**RANSAC**', 'C3.7'],
      ['One measurement after the other, in a filter', 'Compare with the expectation before using it', '**Gate**', 'C3.3'],
      ['All measurements together, in a graph', 'Take away the force of those that do not fit', '**Robust loss**', 'C3.9'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.3, 4.63, 2.0, 1.2], fs: 19, rowH: [0.55, 0.95, 0.95, 0.95] },
  );
  D.txt(s, ['All three need something to compare with: other measurements, or what the robot already knows.', '**A single measurement alone cannot be checked.**'], { x: 0.6, y: 5.2, w: 12.13, h: 1.2, fontSize: 20, paraSpaceAfter: 8 });

  s = D.slide(
    'Title only',
    'Which one do you take?',
    null,
    `COMPARISON (4 min)
Hide the last row and let the class decide for each robot:

A vacuum cleaner that has to know its room after somebody moved it: particle filter.
A drone that must know its tilt 500 times per second: Kalman filter.
A car that builds a map of a city from recorded data: graph.
A robot that follows a person: Kalman filter, one for each person.

ROW BY ROW
"Here or there": the Kalman filter and the usual graph have one best answer.
"Corrects the past": only the graph keeps the old measurements. (There are smoothers for the Kalman filter too, C3.G19.)
"How many unknowns": a list explodes after three. A crowd of guesses becomes thin after about six. The numbers are rules of thumb.

THE COMMON CORE: movements, measurements, and a number for the own uncertainty. The first three predict and correct in turn. The graph collects everything and solves it together.

LINK TO MACHINE LEARNING: networks can also estimate a state. Where a good model exists (movement, geometry), the filter needs no training data and reports its uncertainty. Where no model exists (what does this picture show?) the network wins. Many good systems combine them: the network makes the measurement, the filter combines the measurements.`,
  );
  D.table(
    s,
    [
      ['', 'List of places', 'Kalman filter', 'Particle filter', 'Factor graph'],
      ['**The belief is**', 'a number for each place', 'one hill', 'many guesses', 'the whole path'],
      ['**“Here or there”?**', '[[k|yes]]', 'no', '[[k|yes]]', 'no'],
      ['**Corrects the past?**', 'no', 'no', 'no', '[[k|yes]]'],
      ['**How many unknowns?**', '1 to 3', 'dozens', 'about 3 to 6', 'thousands'],
      ['**Typical job**', 'small worlds, grid maps (C4)', 'wheels and gyroscope, tracking people', 'finding the place on a map', 'building a map (C4)'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.55, 2.35, 2.6, 2.4, 2.23], fs: 17.5, rowH: [0.52, 0.68, 0.68, 0.68, 0.68, 1.15] },
  );
  D.txt(s, 'All use movements and looks: the first three **step by step**, the graph **all at once**.', { x: 0.6, y: 6.05, w: 12.13, h: 0.45, fontSize: 19 });

  s = D.slide(
    'Title only',
    'One robot, three methods',
    null,
    `ALL TOGETHER (2 min)
A typical robot that drives through a building uses three of the methods at once. This is the structure of Nav2 with slam_toolbox (C4).

BEFORE THE FIRST DAY: a graph calculates the map from one drive through the building. Minutes, once.
SEVERAL TIMES PER METRE (after 25 cm in x or in y, or after a turn of 0.2 rad): AMCL (particles) compares the laser with the map. It answers "where on the map?". It can jump when it corrects itself.
FIFTY TIMES PER SECOND: a Kalman filter combines wheels and gyroscope. It answers "how did I move in the last moment?". It is smooth and drifts slowly.

In ROS 2 the two answers are two transforms: map -> odom (jumps, does not drift) and odom -> base_link (drifts, does not jump), see C1.

Ask: "Why not one method for everything?" The control of the wheels needs a smooth and fast answer. The way to the kitchen needs a right one.`,
  );
  [
    ['Once, before the work starts', 'Factor graph', 'Calculates the **map** from one drive through the building', 'crooked paths become straight', X.OK],
    ['After about 25 cm', 'Particle filter', 'Finds the **place on the map** with the laser', 'does not drift, but can jump', X.INK],
    ['50 times per second', 'Kalman filter', 'Combines wheels and gyroscope to the **movement** of the last moment', 'smooth, but drifts slowly', X.A],
  ].forEach((r, i) => {
    const y = 1.45 + i * 1.5;
    D.card(s, 0.6, y, 12.13, 1.35);
    D.txt(s, r[0], { x: 0.9, y, w: 2.7, h: 1.35, fontSize: 17, valign: 'middle', color: X.G });
    D.txt(s, r[1], { x: 3.7, y, w: 2.5, h: 1.35, fontSize: 21, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, r[2], { x: 6.3, y, w: 3.6, h: 1.35, fontSize: 17.5, valign: 'middle' });
    D.txt(s, r[3], { x: 10.1, y, w: 2.45, h: 1.35, fontSize: 16, valign: 'middle', color: X.G });
  });
  D.txt(s, 'A mobile robot in a building often uses all three at the same time.', { x: 0.6, y: 6.05, w: 12.13, h: 0.45, fontSize: 19 });

  // ════════════════ exercise
  D.section('This week in simulation', '');
  s = D.slide(
    'Text left',
    'This week: how sure are you?',
    [
      'A robot drives laps for one minute. You get the Kalman filter in 40 lines of Python. At the start it only counts the turns of the wheels.',
      'Four radio beacons in the corners each tell a distance, wrong by about 10 cm.',
      'You switch them on. Then you give the filter **wrong noise numbers** and watch the ellipse.',
      '**Guess first:** with the wheels only, does the ellipse grow or shrink? Then open //how_sure.wbt// in Webots. The first run starts by itself.',
    ],
    `THE EXERCISE (2 min)
ASK FOR THE GUESS NOW, before anybody opens the world: the first run (experiment 1, only the wheels) starts by itself, and after a minute the answer is on the screen.

Show the recording: experiment 2, with beacons. Seen from above. Teal is the truth, orange the estimate, violet the 95 percent ellipse, drawn every few seconds.

The robot does not steer with the estimate. It drives its laps without looking. So all experiments have the same path and can be compared.

The program is the extended Kalman filter from this lecture with plain Python lists instead of numpy, so nothing has to be installed.

A beacon tells only a distance. One distance is a circle, not a point. The filter needs no special code for this. The list H in the program says how the distance changes when x or y changes.

At the end the panel and the console show the average error, the worst error, how often the truth was inside the ellipse, and one word: "fits", "too sure" or "too careful".

The noise of the beacons is the same sequence in every run. So you get the same numbers as on the slides. Another value of SEED gives another sequence.

Nothing is graded. The README explains each step.`,
  );
  await fig(s, G + 'C3_part2_exercise_how_sure.gif', 'Recording from above: a robot drives laps between four beacons. The true path and the estimated path lie on each other, small violet ellipses appear on the way', {
    cap: 'Experiment 2. Teal: the truth. Orange: the estimate.',
    key: 'At the end you see two numbers: **the average error**, and **how often the truth was inside the ellipse**.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'The settings and the correction in the program',
    [
      'You change only the settings at the top.',
      'You know the function below them. **S** is the expected squared size of the surprise.',
      'The two lines with **GATE** ignore a measurement that is too far away. With GATE = 0 they do nothing.',
      '**K** has three numbers: for x, for y, for the direction.',
    ],
    `THE CODE (3 min)
Read it with the class. The names are the names in the file estimate.py. Some lines are left out here (three dots): they calculate the expected distance and PH.

PH[i] says how the error of number i hangs together with the error of the distance. It comes from the table P (slide "Errors hang together"). So one distance corrects x, y and the direction.

K here is not between 0 and 1. A distance is another kind of number than a direction. K[2] translates "metres too far" into "radians too far".

LISTEN_TO = [0] means: only beacon number 0 is used.

The file has one more setting, SEED = 4: another number gives other random errors of the beacons.

FIRST TASK, together: "Which two lines would you change to tell the filter that the beacons are twice as bad?" One is enough: RANGE_NOISE = 0.20.

FOR FAST STUDENTS (README): start the filter one metre beside the robot. Does it find the truth? And with GATE = 3?`,
  );
  D.code(
    s,
    `USE_BEACONS = False   # False: only the wheels
WHEEL_NOISE = 0.05    # 5 cm after 1 m
RANGE_NOISE = 0.10    # metres, one distance
GATE = 0              # 3 = ignore beyond 3 sigma
LISTEN_TO = [0, 1, 2, 3]
REFLECTIONS = False   # True: some distances too long

def update(state, P, beacon, measured):
    ...
    surprise = measured - expected
    if GATE and surprise ** 2 > GATE ** 2 * S:
        return state, P
    K = [PH[i] / S for i in range(3)]
    ...`,
    5.7, 1.35, 7.03, 4.2, 15,
  );
  D.card(s, 5.7, 5.7, 7.03, 0.9);
  D.txt(s, 'RANGE_NOISE does not change the beacons. It changes only **what the filter assumes** about them.', { x: 5.95, y: 5.7, w: 6.55, h: 0.9, fontSize: 17, valign: 'middle' });

  // pictures: C3_shared_panel_pictures.py C3_2
  s = D.slide(
    'Text left wide',
    'The control panel: seven values',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the values for you.',
      'You see the laps from above. Below them: the real error, and half of the length of the ellipse.',
      'Under **Your own values** you can change them yourself. They also stand at the top of **estimate.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run. "Fast" at the top runs the minute in a few seconds. Every finished run becomes a line in the table at the bottom of the page.

THE TWO CURVES: orange is the real error, violet is half of the length of the ellipse. When orange is above violet, the truth is outside of the ellipse. It can also be outside when orange is lower, because an ellipse is not as wide as it is long. The third number above the map says it exactly.

THE WORD AT THE END. The program asks two questions, in this order:
1. Was the truth inside in less than 85 percent of the time (rounded to whole percent)? Then "too sure".
2. Would an ellipse of half the size still contain the truth in more than 95 percent of the time? Then "too careful".
Otherwise "fits". These limits are ours. For one run of a minute they are a first hint, no proof.

THE PROGRAM: controllers/estimate/estimate.py. Whoever prefers the program changes the values there, saves the file, and resets the simulation. The panel never changes the file.

If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.`,
  );
  D.table(
    s,
    [
      ['In estimate.py', 'Start value', 'What it is'],
      ['**USE_BEACONS**', 'False', 'Listen to the beacons'],
      ['**WHEEL_NOISE**', '0.05', 'Error expected of the wheels'],
      ['**RANGE_NOISE**', '0.10 m', 'Error expected of one distance'],
      ['**GATE**', '0', '3: ignore beyond three sigma'],
      ['**LISTEN_TO**', '0, 1, 2, 3', 'The beacons that are used'],
      ['**REFLECTIONS**', 'False', 'Some distances are too long'],
      ['**SEED**', '4', 'Other random errors'],
    ],
    { x: 0.6, y: 3.45, w: 6.1, colW: [2.0, 1.3, 2.8], fs: 14, rowH: 0.39 },
  );
  await D.fit(s, A + 'C3_part2_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1 is open. It asks whether the ellipse grows or shrinks, offers three answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Seven experiments: predict first',
    null,
    `PREDICT (3 min)
Let the students write down one prediction for each experiment before they open the world. The run of experiment 1 starts by itself.

In the control panel: choose the number of the experiment. It sets everything that it needs. In the program: change the line, save the file, reset the simulation.

The complete settings of number 7: USE_BEACONS = True, REFLECTIONS = True, GATE = 3. Everything else as delivered.

Some results were already shown in C3.3. That is no problem: the task is to say WHY, and to see it happen.

Experiments 3 to 7 start with USE_BEACONS = True. In the program, set the other values back after each experiment, except in number 7: it keeps the reflections of number 6. The panel does this by itself.

Experiment 5 has three buttons: the same setting with three different sequences of random errors (SEED = 4, 3 and 6).

HINTS, only if somebody asks
1: The right wheel is half a percent larger than the program assumes. What does this do in a minute of laps?
3: Which way does K move in each of the two cases?
4: What happens to the width of the guess, and to K?
5: One distance is a circle. But the robot moves.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Line in estimate.py', 'Think first'],
      ['**1**  As delivered', 'nothing', 'Does the ellipse grow or shrink?'],
      ['**2**  Listen to the beacons', 'USE_BEACONS = True', 'Distances: ± 10 cm. And the place?'],
      ['**3**  Too much trust, too little trust', 'RANGE_NOISE = 0.01, then 1.0', 'Which of the two is worse?'],
      ['**4**  “My wheels are perfect”', 'WHEEL_NOISE = 0.001', 'Does the filter still listen to the beacons?'],
      ['**5**  Only one beacon', 'LISTEN_TO = [0], SEED = 4, 3, 6', 'One distance is a circle. Is that enough?'],
      ['**6**  Reflections', 'REFLECTIONS = True', 'Can the filter live with a few outliers?'],
      ['**7**  Reflections and a gate', 'and GATE = 3', 'What do these two lines change?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 3.6, 4.53], fs: 16.5, rowH: [0.48, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  D.txt(s, 'Write down your answers first. For results that you have seen: **why?** Experiments 3 to 7 need the beacons.', { x: 0.6, y: 5.95, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Seven experiments: what we measured',
    null,
    `RESULTS (4 min). Show this slide only after the experiments.
All values measured in Webots R2027a, again in December 2026. Worst error in brackets.

1. 75 cm (172). The ellipse grows with the error.
2. 5 cm (13). One distance is wrong by 10 cm and gives only a circle. Together they give a place.
3. RANGE_NOISE 0.01: 10 cm (27). The filter follows every error of the beacons and reports an uncertainty of about one centimetre. RANGE_NOISE 1.0: 14 cm (22). It hardly listens, but the truth is always inside its large ellipse.
4. 42 cm (76). The calculated width is nearly zero, so K is nearly zero, and the filter almost ignores the beacons.
5. 32 cm (103). Every distance is a circle around the same beacon. The wheels say how the robot moved from one circle to the next, and only few places fit to both. So it works for some time. In 200 other runs without Webots it was 23 cm on average, and 90 percent of them were between 15 and 33: this one is an unlucky run. The two other buttons give 24 cm (SEED = 3) and 17 cm (SEED = 6). Ask: "Which of the three would you show to a customer? Which one should you show?"
6. 19 cm (80). The program gives a detour to a distance with the probability 0.12. In this run there were 67 of 625.
7. 5 cm (15).

"INSIDE" SHOULD BE ABOUT 95 PERCENT. Much less: the filter is too sure. 100 percent with a large ellipse: too careful.

The first two seconds (20 steps) are not counted. One step has 0.096 s, so there are 625 distances in a minute.

EXTRA: experiment 2 with GATE = 0.5, so without reflections, gives 52 cm and 33 percent. A gate that is too narrow throws away good measurements.

Ask at the start of the next lecture: "Which result differed from your prediction?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Average error', 'Truth inside the ellipse', 'What happened'],
      ['**1**  Only wheels', '75 cm', '97%', 'The ellipse grows together with the error'],
      ['**2**  USE_BEACONS = True', '**5 cm**', '99%', 'Many poor distances make a good place'],
      ['**3**  RANGE_NOISE = 0.01 / 1.0', '10 cm / 14 cm', '[[a|3%]] / 100%', 'Follows every error / hardly listens'],
      ['**4**  WHEEL_NOISE = 0.001', '42 cm', '[[a|2%]]', 'Almost ignores the beacons'],
      ['**5**  LISTEN_TO = [0]', '32 cm', '89%', 'Depends on luck: 24 and 17 cm in two other runs'],
      ['**6**  REFLECTIONS = True', '19 cm', '[[a|31%]]', 'Outliers pull it away'],
      ['**7**  and GATE = 3', '**5 cm**', '98%', 'Two lines repair it'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 1.95, 2.45, 4.13], fs: 16.5, rowH: [0.48, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  D.txt(s, '**A filter needs two things: measurements, and the right numbers for how good they are.**', { x: 0.6, y: 5.85, w: 12.1, h: 0.8, fontSize: 18.5 });

  // ════════════════ closing
  D.section('Closing', '');
  s = D.slide(
    'Title only',
    'Six sentences to take home',
    null,
    `SUMMARY (2 min)
Cover the text, show only the numbers of the topics, and ask six students for one sentence each.

THE ANSWER TO THE QUESTION OF THE DAY: a robot knows where it is by moving, looking and weighing again and again, and by calculating how wrong it can be.

NEXT, C4: until now somebody gave us the map. Next time the robot draws it, while it does not know exactly where it is. All tools of today come back: a small Bayes filter in every cell of the map, the particle filter, and above all the graph.`,
  );
  takeaway(
    s,
    [
      ['C3.2', 'Moving makes less sure, looking usually makes more sure. Multiply, divide by the sum, and never write a zero.', X.S],
      ['C3.3', 'A Kalman filter weighs a guess against a measurement. Its answer is only as good as its model and your noise numbers.', X.A],
      ['C3.4', 'Many guesses can say “here or there”. Keep a few random ones, in case somebody carries the robot away.', X.INK],
      ['C3.8', 'A detector finds, a tracker remembers. Predict, assign for all together, correct.', X.T],
      ['C3.10', 'One small picture, one search window, one best place. A good tracker also says when it has lost the thing.', X.P],
      ['C3.9', 'Every measurement is a spring. A graph corrects the whole path, and one wrong spring can bend it.', X.OK],
    ],
    0.8, 0.89,
  );

  H.quiz(
    [
      {
        name: 'noise, Bayes, Kalman',
        ask: [
          'A robot takes 400 steps, each wrong by 0.5 cm at random. How wrong is it at the end? And if every step is 0.5 cm too long?',
          '10% of the places are doors. The sensor finds 90% of them and also rings at 30% of the walls. It rings. How likely is a door?',
          'The wheels say 5.0 m ± 30 cm, a beacon says 5.4 m ± 10 cm. Where is the robot, and how sure is it?',
          'Your filter is very smooth, but it reacts too late. Which noise number is probably too small?',
        ],
      },
      {
        name: 'crowds, trackers, springs',
        ask: [
          'Filter A is wrong by 1 m and reports ± 2 m. Filter B is wrong by 10 cm and reports ± 1 cm. Which one is dangerous?',
          'Why can a Kalman filter not say: “I stand in front of one of these three doors”?',
          'Your robot is carried to another room and does not find itself again. What do you add to the particle filter?',
          'A tracker renews its small picture in every frame. The score is always above 0.9. Is the parcel still in the box?',
          'Three places in a row. The wheels say 2.0 m and 2.0 m, the camera says 4.6 m from the first to the third. Equal springs: where are the places?',
        ],
      },
    ],
    [
      'Random: √400 × 0.5 cm = **10 cm**. Always too long: 400 × 0.5 cm = **2 m**.',
      'Of 100 places 9 doors ring and 27 walls ring: 9 / 36 = **25%**.',
      'K = 900 / (900 + 100) = 0.9. Place 5.0 + 0.9 × 0.4 = **5.36 m**, width √(0.1 × 900) = **9.5 cm**.',
      '**The noise of the movement (Q).** The filter trusts its model too much.',
      '**Filter B.** Its error is ten times what it reports. Filter A tells the robot to be careful.',
      'It has only **one hill**. “One of three” needs three. A list of places or a crowd of guesses can do it.',
      '**A few percent of random guesses** in every round, so that one of them can be near the truth.',
      '**The score cannot tell.** After sliding, the floor fits the floor. Compare with the first small picture, or ask a detector.',
      'The missing 0.6 m are shared by three springs, 0.2 m each: **2.2 m and 4.4 m**.',
    ],
    `ANSWERS (4 min)
1. Random: square root of 400 = 20, times 0.5 cm = 10 cm. Constant: 400 x 0.5 cm = 200 cm.
2. 0.9 x 0.1 / (0.9 x 0.1 + 0.3 x 0.9) = 0.09 / 0.36 = 25 percent. Or count 100 places: 9 true alarms, 27 false ones.
3. K = 30^2 / (30^2 + 10^2) = 900 / 1000 = 0.9. Place = 5.0 + 0.9 x 0.4 = 5.36 m. Width = square root of ((1 - 0.9) x 900) = square root of 90 = 9.5 cm.
4. Q, the noise of the movement, is too small (or R too large): the filter trusts its model too much.
5. B. Its error is ten sigma. A is within one sigma, so the robot can react. Whether it may drive with 2 m is another question: in a hall perhaps, in a corridor not.
6. It stores only a middle and a width. "Here or there" needs more than one hill.
7. All guesses are at the wrong place and no new one is near the truth.
8. The box may have slid to the background in many small steps. Each new small picture fits the last one, so the score stays high (C3.10). Keep the first small picture as a check, or let a detector look from time to time.
9. 4.6 - 4.0 = 0.6 m. Three equal springs: 0.2 m each. x1 = 2.2, x2 = 4.4.`,
  );

  D.terms(
    [
      ['Noise', 'Small random errors that differ from one measurement to the next.', 'C3.2'],
      ['Sigma (σ), ±', 'The width of the bell. About two thirds of the values lie within one sigma. Its square is the variance.', 'C3.2'],
      ['Belief', 'A technical word: how likely each possible place is. It can be stored as a list, a hill or a crowd of guesses.', 'C3.2'],
      ['Bayes’ rule', 'How a new observation changes a probability. It needs the quality of the sensor and what was known before.', 'C3.2'],
      ['Filter', 'A program that repeats two steps: move (predict) and look (correct).', 'C3.2'],
      ['Histogram filter', 'A filter that stores one number for every place in a list.', 'C3.2'],
      ['Kalman filter', 'A filter that describes the belief by one hill: a middle and a width.', 'C3.3'],
      ['Gain K', 'Which part of the way from the guess to the measurement the filter goes. It follows from the two uncertainties.', 'C3.3'],
      ['Surprise', 'Measured minus expected value. The technical word is innovation.', 'C3.3'],
      ['Covariance matrix P', 'A table with the squared widths of all unknowns and with how their errors hang together (are correlated).', 'C3.3'],
      ['Q and R', 'The two noise numbers of a filter, squared: Q for the movement, R for the sensor.', 'C3.3'],
      ['Extended Kalman filter', 'A Kalman filter for curves. It replaces the curve by its tangent at the present guess.', 'C3.3'],
      ['95% ellipse', 'A region that should contain the truth in 95% of the cases.', 'C3.3'],
      ['Gate', 'A check before the correction: a measurement that is too far from the expectation is ignored.', 'C3.3'],
      ['Particle', 'One guess of a particle filter: a possible place and direction of the robot.', 'C3.4'],
      ['Weight', 'How well a guess fits to the measurements. The weights near a place, added up, are its probability.', 'C3.4'],
      ['Drawing again (resampling)', 'A new crowd is chosen at random. Guesses with a large weight are chosen several times.', 'C3.4'],
      ['Kidnapped robot', 'A test: the robot is carried to another place without being told.', 'C3.4'],
      ['Track', 'One person with a number, a place and a speed, followed over many pictures.', 'C3.8'],
      ['Assignment', 'The decision which detection belongs to which person.', 'C3.8'],
      ['Occlusion', 'Somebody is hidden behind something else.', 'C3.8'],
      ['Template', 'A small picture of one thing, cut out once. The tracker searches for it in the next pictures.', 'C3.10'],
      ['Search window', 'The part of the picture in which a tracker looks. The filter chooses its place and its size.', 'C3.10'],
      ['Normalised correlation', 'A score for two small pictures: 1 is the same pattern, also in brighter light, −1 the opposite. 0: they do not rise and fall together.', 'C3.10'],
      ['Drift', 'An error that grows, because every step is built on the one before. The box slides to the background.', 'C3.10'],
      ['Factor graph', 'Unknown places connected by measurements. Each measurement acts like a spring.', 'C3.9'],
      ['Loop closure', 'The robot recognises a place where it was before. In the graph this is a spring between two far apart times.', 'C3.9'],
      ['Robust loss', 'A way of calculating in which measurements that do not fit lose their influence.', 'C3.9'],
    ],
    `WORDS OF THIS LECTURE
For reading at home, or as a quiz: one student reads the explanation, the others say the word.

The same words with the same explanations are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Books and courses', ids: [['thrun2005', 'The book for this lecture'], ['labbe2015', 'Free, with programs in the browser'], ['dellaert2017', 'Free PDF'], ['stachniss_teaching', 'Free videos'], 'barshalom2001'] },
      { head: 'Kalman filters', ids: ['kalman1960', ['mcgee1985', 'How the filter came to the Apollo project'], 'julier2004', 'julier1997', 'rauch1965'] },
      { head: 'Particle filters', ids: ['gordon1993', 'dellaert1999', 'thrun2001', 'fox2002', 'kong1994', 'arulampalam2002'] },
      { head: 'Tracking and people', ids: ['kuhn1955', 'crouse2016', 'bewley2016', 'zhang2022', 'bernardin2008', 'ristani2016', 'luiten2021', 'scholler2020', 'trautman2010', 'kvkk6698', 'eu2016-679'] },
      { head: 'Following one thing', ids: [['bolme2010', 'Short and clear, read it first'], ['matthews2004', 'Keep or renew the small picture'], 'lewis1995', 'henriques2015', 'lukezic2018', 'kalal2011', 'bertinetto2016', 'ye2022', 'vittrack', 'ravi2025', 'sam2_code', 'sam21_card', 'videnovic2025', 'carion2025', 'sam3_github', 'jung2026', 'tapnet_code', 'wen2024', 'foundationpose_code', 'lin2026', 'huang2021', 'fan2019', 'lukezic2018long', ['votchallenge2026', 'The yearly comparison']] },
      { head: 'Software', ids: ['opencv', 'nav2_ekf', 'nav2_amcl', 'nav2_amcl_source', 'moore2016', 'robot_localization_data', 'ros2_common_interfaces', 'gtsam_github', 'scipy_lsa', 'virtanen2020', 'material_icons'] },
      { head: 'Factor graphs', ids: ['kschischang2001', 'kaess2012'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures and animations were drawn, simulated or rendered by us. The people are simulated points, no real person is shown',
          'The programs of all calculations are in the folder source/C3',
          'The films with the trolley are simulated. The trackers KCF, CSRT and VitTrack come from OpenCV and its Zoo (Apache License 2.0), unchanged',
          'The numbers of the exercise were measured in Webots R2027a',
          'The two rooms on the left of the floor plan have the same walls on purpose',
        ],
      },
    ],
    `SOURCES
Figures and animations not listed here were drawn, simulated or rendered for this course.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).

The calculations can be repeated: C3_part2_numbers.py prints the numbers of the slides. The measurements of C3.10 have their own programs: C3_part2_one_thing_films.py makes the films, C3_part2_one_thing_trackers.py follows the trolley and counts, and C3_part2_one_thing_numbers.json has the result of every single film.`,
  );
};
