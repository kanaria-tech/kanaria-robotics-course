// D1, part 1: D1.5 (ICP), D1.6 (finding things by words). Loaded by D1_part1_deck.js
module.exports = async (H, J, M) => {
  const { D, pres, X, A, G, S, md, src, opener, cap, lines, big, box, rows, fig, formula, HX, cites } = H;
  const f1 = (x) => +x.toFixed(1);
  let s;
  // ════════════════════════════════════════════════ D1.5
  D.section('D1.5 Fitting a known shape with ICP', 'D1.5');
  s = opener(
    'D1.5',
    'Lay the model on it',
    ['If we know the shape of the cup, a part of it is enough. We push the model onto the measured points until it fits. Then we also know the parts that the camera did not see.'],
    'About 25 minutes',
    `TOPIC OPENER (1 min)
Orange: the points that the camera measured. Teal: the complete model of the cup, as the designer drew it. The model starts at a wrong place and turned the wrong way, and it moves until both lie on top of each other.

The method is called ICP, iterative closest point. It was published in 1992 (Besl and McKay, and at the same time Chen and Medioni), and it is still used in robots, cars and scanners.

This is one good run of our own program. It started 5 cm away and turned by about 30 degrees. From other starts the same program ends in a wrong position. Three slides later we count how often.`,
  );
  await D.fit(s, G + 'D1_part1_slide24_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: the teal model of a cup moves onto the orange points that were measured');

  s = D.slide(
    'Text left',
    'What a model adds',
    [
      'A box around the points tells where the cup is, and how big it is.',
      'A **model** tells more: how the cup is **turned**, where the handle begins, and how thick the wall is at the back.',
      'The model can come from the drawing of the designer, or from a scan of the thing from all sides.',
      'Position and turn together are called the **pose** (A2.1). A grasp that was planned once for the model can then be used wherever the cup stands.',
    ],
    `WHY A MODEL (2 min)
Left: the measured points from the place of the camera. Middle: the same points from behind, where a large part is missing. Right: the model in teal laid onto the measured points.

In a factory the shape of every part is known, so a model is common there. In a kitchen it is not. Then the box, the highest points or a trained network must be enough. Part 2 continues there.

Ask: "Where would you place your fingers in the middle picture?" Many point at the hole in the wall. The model says that there is a wall.`,
  );
  await fig(s, A + 'D1_part1_topic5_model.jpg', 'Three pictures of a cup: the measured points from the camera, the same points from behind with a large hole, and the model laid onto them', {
    key: 'The camera saw the front. The model knows the back.',
    src: 'Own simulation (MuJoCo)',
  });

  s = D.slide(
    'Text left',
    'Find a partner, move, repeat',
    [
      'Two things are unknown: which measured point belongs to which place on the model, and how to move. Each would be easy if we knew the other.',
      '**ICP** guesses the first one: the partner of each point is the **nearest** place on the model.',
      'Then it calculates the best common move for all points, and moves.',
      'Most partners were wrong. But the move goes in the right direction. So we look for new partners, and repeat.',
    ],
    `ICP (4 min)
A flat example, because one can see more. Teal is the model of a spanner. The orange points were "measured": 70 points with noise. Violet lines connect the partners.

Watch the first round: nearly all the violet lines are wrong. Still, the first move brings the points much closer.

WHY DOES IT WORK? If I know the partners, the best move is a formula (D1.G6). If I know the move, the partners are easy to find. ICP takes turns. Students who know k-means have seen this pattern.

WHAT NEVER GROWS from one round to the next is the mean of the SQUARED distances: the best move makes this sum as small as possible, and new partners can only be nearer. So the method always comes to an end. (The plain mean, which the animation shows, can grow a little for a moment.) The end is not always the right place.

Demonstration: two students stretch out both hands and close their eyes. Each one reaches for the nearest hand of the other. After two corrections they have the right one.`,
  );
  await fig(s, G + 'D1_part1_slide25_topic5_icp.gif', 'Animation: measured points of a spanner find their nearest partners on the model and move, round after round', {
    key: 'ICP: iterative closest point. Again and again: the **closest point**.',
    src: cites('besl1992') + '. Own simulation in the plane',
  });
  D.deeper(s, 'D1.G6', 'One step as a formula');

  s = D.slide(
    'Text left',
    'One run is not enough',
    [
      'The animation showed one run. We made 200 more with new noise. Each start was turned by 48° to one of the two sides and 30 mm away.',
      'The first round does most of the work: from 55 mm to 18 mm.',
      'Then it creeps. The typical run is at 1 mm after 18 rounds. One in ten needs more than 25.',
      'At the end 0.8 mm remain. This is the noise of the measured points, and more rounds do not remove it.',
    ],
    `200 RUNS (3 min)
The lower curve is the typical run (the middle of 200). The upper curve: 9 of 10 runs are better.

The run in the animation was below 1 mm for the first time after 13 rounds (after ten rounds it was at 1.15 mm). This was a fast one: only 33 of the 200 runs were at least as fast. 5 of the 200 were still above 1 mm after 40 rounds.

Ask: "When should the program stop?" Good programs stop when the last round changed nearly nothing, not after a fixed number.

THE CREEPING has a reason: the partner of each point is the nearest one, so it hardly pulls along the long straight sides of the spanner. The model can slide there only in small steps. D1.G7 shows the usual improvement: measure the distance to the surface, not to one point. With our cup this needs 2 rounds for what the simple version does in more than 10.`,
  );
  {
    const n = [...Array(31).keys()];
    lines(s, n, [['9 of 10 runs are better than this', M.icp2.course.p90.map(f1), 'a'], ['typical run', M.icp2.course.median.map(f1), 's']], 5.7, 1.35, 7.03, 4.1, {
      title: 'Mean distance to the model in millimetres, 200 runs', xt: 'Round', xu: 5, xf: '0', x0: 0, x1: 30, lo: 0, hi: 60, unit: 20,
      alt: 'Line chart: the mean distance falls from 55 to 18 millimetres in the first round, then slowly to 0.8 millimetres',
    });
  }
  [['18 mm', 'after 1 round', 'B87503'], ['8 mm', 'after 10 rounds', X.S], ['0.9 mm', 'after 20 rounds', X.OK]].forEach((r, i) => big(s, 5.7 + i * 2.4, 5.5, 2.23, r[0], r[1], r[2], 1.1));
  src(s, 'Own simulation. Large numbers: typical run', 5.7, 6.65, 7.03);
  D.deeper(s, 'D1.G7', 'To the surface');

  s = D.slide(
    'Text left',
    'It walks downhill, and stops in a valley',
    [
      'ICP is like walking downhill in fog. You stop where every small step leads up again. This is called a **local minimum**: a valley, but perhaps not the deepest one.',
      'Started 60° away, the spanner is found.',
      'Started 120° away, it ends the **wrong way round**. ICP reports that it is finished.',
      'A look at the remaining distance helps: 7.1 mm is far more than the noise.',
    ],
    `THE WRONG VALLEY (3 min)
Grey is the start, orange the end. On the right the points of the big head lie on the small ring.

A program that knows the noise of its camera can notice this: 7 mm instead of 0.8. So look at the final distance, never only at "converged".

But it does not always help. With the cup in 3D there are neighbouring valleys that are 4 mm wrong and have a remaining distance of 1.2 mm instead of 0.7 (root of the mean squared distance, the number that the program of D1.G6 returns). This is hard to tell apart.

LINK TO LEARNING: gradient descent, the method that trains networks (D0), also walks downhill, and there too the start matters.`,
  );
  await fig(s, A + 'D1_part1_slide27_topic5_icpbad.jpg', 'Two results of ICP: from 60 degrees the spanner is found and ends at 0.8 millimetres, from 120 degrees it lies the wrong way round and ends at 7.1 millimetres', {
    key: 'So ICP is the **last** step. Something else has to bring the model near.',
    src: 'Own simulation in the plane',
  });

  s = D.slide(
    'Text left',
    'How close must the start be?',
    [
      'We started 200 times for each angle and counted how often the spanner ends in the right position.',
      'If the camera saw **both** long sides, at least 199 of 200 starts work at each angle up to 75°. At 90° and more, none does.',
      'If it saw only **one** side, even 15° is too much in 3 of 4 cases.',
      'The start can come from the box of D1.1, from a network, or from the **last picture**: a moment ago the thing was nearly at the same place.',
    ],
    `THE START (2 min)
The curves are typical for ICP: it works, and then suddenly it does not work at all.

WE TESTED every 15 degrees. Right means: at the end the turn is wrong by less than 3 degrees, and the points are on average less than 1.6 mm from the model. Between 75 and 90 degrees the limit is not known more exactly.

ONLY ONE SIDE SEEN: the measured line slides onto the wrong side of the handle of the spanner. What the camera has seen matters as much as the start.

FOLLOWING A THING from picture to picture is called tracking. With 30 pictures per second, the start is always good, and ICP is at its best.

In 3D it is harder. With our cup, from a start that is turned by 20 degrees and 15 mm away, only 28 of 100 runs ended within 3 degrees and 3 mm.`,
  );
  {
    const a = [0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180];
    lines(s, a, [['both long sides seen', a.map((q) => M.icp2.start.both_sides[q][0]), 's'], ['only one long side seen', a.map((q) => M.icp2.start.one_side[q][0]), 'a']], 5.7, 1.35, 7.03, 4.3, {
      title: 'Spanner found, in percent of 200 starts for each angle', xt: 'Start: turned by how many degrees', xu: 30, xf: '0', x0: 0, x1: 180, lo: 0, hi: 100, unit: 25,
      alt: 'Line chart: with both sides seen all starts up to 75 degrees succeed and none from 90 degrees; with one side seen the success falls to 23 percent at 15 degrees and to zero at 30',
    });
  }
  D.card(s, 5.7, 5.8, 7.03, 0.75);
  D.txt(s, 'It does not get slowly worse. It works, or it does not.', { x: 5.95, y: 5.8, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation in the plane', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'Start several times, keep the best',
    [
      'If the turn is unknown, start from several directions. Keep the end with the **smallest distance**.',
      'For the flat spanner with both sides seen, 4 starts are enough: 39% correct with one random start, 100% with four.',
      'The cup in space is harder, because it can also tilt and slide.',
      'With 24 starts, 90 of 100 runs end correctly. 10 do not, and the program must be prepared for this.',
    ],
    `SEVERAL STARTS (3 min)
The picture: four starts, each turned by 90 degrees from the last one. Two of them end correctly, at 0.8 mm. The other two end the wrong way round, at 7 mm. The smallest distance wins.

IF ONLY ONE SIDE OF THE SPANNER WAS SEEN, 4 starts give 35% and 8 starts 60%.

THE CUP: 100 runs for each number of starts. The turn about the upright axis was unknown. The start was up to 15 mm beside the true place in x and in y. Height and tilt were right at the start. Correct means at the end: turn within 3 degrees, tilt within 3 degrees, middle within 3 mm.

FoundationPose, a trained network for poses, does the same with 504 starts and lets a network choose the best one (part 2).

Ask: "What does it cost?" 24 starts take 24 times as long. But they can run side by side on a graphics card.`,
  );
  await D.fit(s, A + 'D1_part1_topic5_starts.jpg', 5.7, 1.35, 7.03, 3.2, 'Four starts of the spanner: two end the wrong way round at 7 millimetres, two end correctly at 0.8 millimetres');
  D.txt(s, 'The cup in space, unknown turn: correct results of 100', { x: 5.7, y: 4.65, w: 7.03, h: 0.35, fontSize: 16, bold: true });
  [['11', '1 start', X.A], ['54', '6 starts', 'B87503'], ['79', '12 starts', X.S], ['90', '24 starts', X.OK]].forEach((r, i) => big(s, 5.7 + i * 1.8, 5.08, 1.63, r[0], r[1], r[2], 1.25));
  src(s, 'Own simulation. Spanner: 200 runs. Cup: 100 runs each. 504 starts: ' + cites('wen2024'), 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'When every turn fits',
    [
      'Left, the camera sees the handle. Right, the handle is hidden behind the cup.',
      'How is the cup on the right turned? You know only that the handle is somewhere **behind** it. The cup can turn by 25° to each side, and the picture stays the same.',
      'A plate or a can without a label looks the same after **every** turn about its axis, even if we see all of it. This is called **symmetry**.',
      'If the turn does not matter for the job, forget it. If it matters, look from another side.',
    ],
    `SYMMETRY (2 min)
Let the class answer the question about the right cup before you read the text.

TWO DIFFERENT CASES. The hidden handle: something is known, because a handle in front or at the side would be seen. We turned the cup in the simulator: within about 25 degrees to each side, fewer than 20 pixels of the depth picture change by more than 5 mm. From 36 degrees on, some hundred pixels change. The can: nothing is known about this one turn. The other two turns (the tilt) and the place are known.

WHAT DOES THE JOB NEED? To put the cup into the cupboard, the turn does not matter. To give the cup to a person with the handle first, it matters. A robot should ask the job what is worth knowing.

LOOKING AGAIN is called active perception. The camera on the hand makes it easy: move the arm by 40 cm and look again.

In data sets for poses, each object has a list of its symmetries. Without it, a perfect answer for a can would be counted as wrong.`,
  );
  await fig(s, A + 'D1_part1_slide29_topic5_sym.jpg', 'The same cup seen twice: with a visible handle, and with the handle hidden behind it', {
    key: 'A good program reports “turn unknown”. It does not return an invented number.',
    src: 'Own simulation (MuJoCo)',
  });

  s = D.slide(
    'Text left',
    'A flat line: these points cannot tell',
    [
      'We turn the model once around the upright axis and measure how well it fits.',
      '**Handle seen:** there is one clear valley, at the truth.',
      '**Handle hidden:** the line is flat. The measured points fit equally well after each turn.',
      'ICP compares only points that **were** measured. It does not ask why no point of a handle was seen. This clue has to be checked in another way.',
      'The valley is narrow, about 35° to each side. Outside of it nothing tells ICP where to go.',
    ],
    `READ THE CURVE (3 min)
Both curves are calculated from our own simulated measurements. Handle seen: 3.6 mm nearly everywhere, and 0.7 mm at zero. Handle hidden: 0.7 mm everywhere. It is the mean distance of the measured points to the model, as in the charts of the spanner. It is only 3.6 mm because most points lie on the round body and fit after every turn; the points of the handle are up to some centimetres away.

TWO THINGS TO SEE. First: a flat line is an answer. A program that returns only "turned by 37 degrees" hides it. We started 60 times at random with the hidden handle: all 60 ends fit equally well, and they point in nearly all directions. D1.G8 shows this picture, and a calculation that warns before.
Second: the valley explains why the start matters. Outside of 35 degrees there is no slope.

THE MISSING CLUE: for a turn that would bring the handle to the front, the camera should have measured points there. It did not. A program can use this: draw the model as the camera would see it, and compare the two depth pictures, also where nothing was measured. This is slower, but it removes most of the wrong turns. About 25 degrees to each side remain open.`,
  );
  {
    const v = M.icp3.turn_curve, a = v.visible.map((_, i) => -180 + 5 * i);
    const fonts = D.chartFonts;
    D.chartFonts = { ...fonts, catAxisCrossesAt: -180 }; // the axis with the numbers at the left side: in the middle the valley would hide them
    lines(s, a, [['handle visible', v.visible.map((q) => +q.toFixed(2)), 's'], ['handle hidden', v.hidden.map((q) => +q.toFixed(2)), 'a']], 5.7, 1.35, 7.03, 4.5, {
      title: 'Mean distance in millimetres when the model is turned', xt: 'Turn of the model in degrees, 0 = truth', xu: 60, xf: '0', x0: -180, x1: 180, lo: 0, hi: 4, unit: 1,
      alt: 'Line chart: with a visible handle the mean distance is 3.6 millimetres and falls to 0.7 at the true turn; with a hidden handle it is 0.7 millimetres for every turn',
    });
    D.chartFonts = fonts;
  }
  D.card(s, 5.7, 6.0, 7.03, 0.62);
  D.txt(s, 'To find the turn, look from another side.', { x: 5.95, y: 6.0, w: 6.55, h: 0.62, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulation', 5.7, 6.66, 3);
  D.deeper(s, 'D1.G8', 'How sure is a pose?');

  s = D.slide(
    'Text top',
    'You meet ICP everywhere',
    ['Whenever something is measured twice, a program has to find out how the two measurements fit together. Fitting a cup is one example of many.'],
    `WHERE IT IS USED (2 min)
THE MOVING ROBOT: C4.2 lays the current laser scan onto the last one. The move that fits is the movement of the robot. The start is always very good. C4.G3 has the program.

THE SCANNER: every new picture is laid onto the model that has grown so far.

QUALITY CONTROL: here the distance that remains is the result, not a nuisance.

THE LAST MILLIMETRES: a network says "the cup is about here, turned about like this". ICP makes it more exact with the depth picture.

Ask: "In which case is a wrong valley not noticed at once?" The moving robot: one wrong step, and the map is bent from there on.`,
  );
  {
    const L = [
      ['The moving robot', 'The current laser scan is laid onto the last one: this shows how the robot has moved', 'C4.2', X.S, md.MdDirectionsCar],
      ['The 3D scanner', 'Hundreds of views become one model of a statue or a tooth', '', X.T, md.Md3dRotation],
      ['Quality control', 'A cast part against its drawing: what remains is the error of the part', '', X.A, md.MdFactCheck],
      ['The last millimetres', 'A network finds the rough pose, ICP makes it more exact', 'Part 2', X.OK, md.MdCenterFocusStrong],
    ];
    for (const [i, r] of L.entries()) {
      const x = 0.6 + (i % 2) * 6.18, y = 2.4 + Math.floor(i / 2) * 2.1;
      D.card(s, x, y, 5.95, 1.9);
      D.dot(s, x + 0.28, y + 0.5, 0.9, r[3], '');
      await D.icon(s, r[4], x + 0.445, y + 0.665, 0.57, 'FFFFFF', r[0]);
      D.txt(s, r[0], { x: x + 1.45, y: y + 0.25, w: 3.4, h: 0.42, fontSize: 19, bold: true });
      D.txt(s, r[1], { x: x + 1.45, y: y + 0.72, w: 4.3, h: 0.95, fontSize: 16, color: X.G });
      if (r[2]) D.txt(s, r[2], { x: x + 4.7, y: y + 0.25, w: 1.05, h: 0.42, fontSize: 14, bold: true, color: r[3], align: 'right' });
    }
  }

  // ════════════════════════════════════════════════ D1.6
  D.section('D1.6 Finding things by words', 'D1.6');
  s = opener(
    'D1.6',
    'Find it by its name',
    ['Geometry finds a thing, but it does not know its name. Now we type words, and a trained network marks the thing that fits.'],
    'About 35 minutes',
    `TOPIC OPENER (1 min)
This animation is a REAL RESULT, not a drawing: a free network (OWLv2 with SAM 2.1, December 2026) got our rendered picture and the words, and it ran on an ordinary laptop. The numbers are its scores.

Look at "a cup": both cups are marked, and the can as well, with 0.39. Such mistakes are a part of this topic.

Ask: "Which words would you type to find your own cup at home?" The blue one, the one with the crack, mine. "Blue cup" works. "With the crack" sometimes. "Mine" never: the answer is not in the picture.`,
  );
  await D.fit(s, G + 'D1_part1_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: words are typed, and a trained network marks the things on the breakfast table that fit, with a score');
  D.txt(s, 'Real answers of a network to our simulated picture', { x: 7.2, y: 6.68, w: 5.7, h: 0.3, fontSize: 13, color: X.LT, align: 'center' });

  s = D.slide(
    'Text left',
    'A fixed list, or any words',
    [
      'A **detector** marks things in a picture and names them (C3.5). A classic one has a fixed list. Ours knows 80 names.',
      'The can and the two boxes are not on its list. It calls the can a **cup**, and it does not mark the boxes at all.',
      'An **open-vocabulary** detector has no list. It gets the picture **and** your words, and says how well they fit.',
      'So the person who uses the robot decides what it can find, not the person who trained it.',
    ],
    `FIXED OR OPEN (3 min)
Both pictures are real results on the same rendered table. Left the detector of C3.5 (YOLOX-S, 80 names of the data set COCO). Right the open detector (OWLv2).

On 40 other tables the fixed one called the can a cup 31 times.

A FIXED DETECTOR IS NOT WORSE. For the cups, the banana and the orange its scores are higher. If your robot always needs the same ten things, a small detector that you train with your own pictures is often faster and more reliable. Many people use the open model to label the training pictures for the small one: the big one is the teacher, the small one the student. OWLv2 itself was trained in this way: an older detector labelled its training pictures.

THE 80 NAMES are the list of COCO, as it stands in the program of YOLOX.

Ask: "Your robot sorts screws M4 and M5. Open or fixed?" Fixed. The names never change, and an open model was never taught the difference.
Ask: "Your robot tidies up a children's room." Open. You cannot write the list.`,
  );
  await fig(s, A + 'D1_part1_topic6_lists.jpg', 'The same table twice. Left: fixed list, two cups, orange and banana are named, the can is called a cup, the boxes get no name. Right: open words, each of the six names was typed in and marked', {
    key: 'New name on a fixed list: train again. With open words: type it.',
    src: 'Own test, December 2026. Networks: ' + cites('ge2021', 'minderer2023') + '. 80 names: ' + cites('lin2014', 'yolox_github'),
  });

  s = D.slide(
    'Text left',
    'Words and pictures on one map',
    [
      'How can a word be compared with a picture? Two networks learn together. One turns **pictures** into points on a map, the other turns **words** into points on the **same map**.',
      'The training shows only pairs: this picture, this sentence. Pairs move together, the others move apart.',
      'A point on such a map is called an **embedding**. Near means: similar meaning.',
      '“Violet cup” was never shown. But the map knows violet things, and it knows cups.',
    ],
    `THE SHARED MAP (5 min)
This is the central slide of the topic. The animation is a real training of a very small network of our own, with drawn pictures of 24 by 24 pixels: 2,400 pictures and eight sentences. It shows the BEST of 26 trainings, so that the order on the map can be seen well.

WATCH: at the beginning the pictures are anywhere. Then they gather around their words. In the end one direction of the map has become colour, the other one shape. We gave it only pairs of picture and sentence. But we built one thing in: the place of a sentence is the sum of the places of its two words.

THE BIG VERSION is CLIP (Radford and others, 2021): 400 million pictures with texts from the internet, and a map with hundreds of directions instead of two. The method is called contrastive learning. D1.G9 has the formula, and shows how often the violet cup really works: with eight sentences it depends on luck.

FOR A ROBOT: the point of a word is calculated once. Comparing it with the parts of a picture is then only multiplying and adding.`,
  );
  await fig(s, G + 'D1_part1_slide33_topic6_words.gif', 'Animation: during the training, small pictures of cups, balls and boxes gather around their words on a common map', {
    key: 'Our own very small network, the best of 26 trainings. It shows the idea.',
    fs: 16,
    src: 'Idea: ' + cites('radford2021'),
  });
  D.deeper(s, 'D1.G9', 'One map: the formula');

  s = D.slide(
    'Text left',
    'We asked a real network',
    [
      'The network got our picture and 32 short phrases. We show its best answer for six of them.',
      'All six things are found. The network was not trained with our table.',
      'The coloured edge is the **mask**, made by a second network from the box of the first one.',
      'But look at the **scores**. The cereal box is found with 0.08. Is this a good answer?',
    ],
    `A REAL TEST (3 min)
OWLv2 finds the box, SAM 2.1 cuts out the mask. Both are free (Apache 2.0) and ran on an ordinary laptop, without a graphics card: about 1.6 seconds for the boxes of all 32 phrases in one picture and 0.6 seconds for a mask, without the time for loading, and while other programs were running. All phrases go in together, in one calculation: eight like these, eight things that are not on the table, six Turkish words and ten others. Each phrase gets its own scores. A robot computer with a graphics unit is much faster, see D1.G10.

The masks are good: on 38 tables, the mask of the red cup agreed with the true pixels by 98% in the typical case (common pixels divided by all marked pixels, called IoU in C3.5).

The seventh thing on the table is the violet sugar box behind the red cup. We did not ask for it by its name. But one of the other phrases was "a box", and its best answer is this sugar box, with 0.26.

Ask: "Is 0.08 bad?" Collect answers. The next slide shows what the numbers are worth.`,
  );
  await fig(s, A + 'D1_part1_topic6_table.jpg', 'Six things on the breakfast table with masks and scores: red cup 0.57, white cup 0.60, banana 0.57, orange 0.32, can 0.20, cereal box 0.08', {
    key: 'Words in, mask and score out.',
    src: 'Own test on a rendered picture, 26 December 2026: ' + cites('minderer2023', 'ravi2025'),
  });

  s = D.slide(
    'Text left',
    'Low score, right answer',
    [
      'One table proves little. So we asked again on **40 random tables**.',
      'We count how often the best answer is on the right thing, if it can be seen.',
      'The cereal box gets a very low score, 0.05, and still 37 of 40 answers are right.',
      'So a score is **not** the chance to be right. And scores of different words cannot be compared: 0.2 is much for “a can” and little for “a cup”.',
    ],
    `FORTY TABLES (3 min)
The things stand at random places, and the camera looks from random directions. A thing counts as visible from 400 pixels on. "Typical" is the middle value.

WHY ARE THE SCORES SO DIFFERENT? The network compares the words with what it has seen in the training. Our cereal box is a plain blue box with a yellow stripe. It does not look much like the cereal boxes on photographs. The banana does look like a banana.

"Something to eat" is a harder question, because the network has to know what is food. 31 of 40 answers are on a banana, an orange or the cereal box.

LIMIT OF THIS TEST: clean simulated pictures with seven things. A real kitchen has more things, and the results will be worse.`,
  );
  D.table(
    s,
    [
      ['You type', 'Right thing marked', 'Typical score'],
      ['“a banana”', '40 of 40', '0.61'],
      ['“a red cup”', '38 of 38', '0.58'],
      ['“an orange”', '39 of 39', '0.30'],
      ['“a can”', '40 of 40', '0.20'],
      ['“a cereal box”', '37 of 40', '0.05'],
      ['“something to eat”', '31 of 40', '0.03'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.9, 2.35, 1.78], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'Counted only when the thing can be seen in the picture.', { x: 5.7, y: 5.85, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, 'Own test with OWLv2 on 40 rendered tables, December 2026', 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'Ask for a cup that is not there',
    [
      'On two of the 40 tables the red cup was hidden behind the cereal box.',
      'The network still has a **best** answer. It marks the white cup, with 0.28 on one table and 0.33 on the other.',
      'A visible red cup always had at least 0.52. So here a line between 0.34 and 0.52 separates the two cases.',
      'A robot without such a line brings you the wrong cup, and does not notice it.',
    ],
    `NOTHING THERE (3 min)
Left: the red cup is visible, 0.64. Right: it stands behind the cereal box.

The network answers the question "where does it fit best?", not the question "is there one?".

Other things that were never on the table: the highest score on 41 pictures was 0.22 for a teapot, 0.15 for a book, 0.04 for an elephant and 0.03 for a pair of scissors.

Ask: "What should the robot do when the best score is low?" Look from another side, ask a person, or say "I cannot see it". This is a decision of the programmer, not of the network.`,
  );
  await fig(s, A + 'D1_part1_topic6_hidden.jpg', 'Left: the red cup is on the table and marked with 0.64. Right: the red cup is hidden behind the cereal box, and the white cup is marked with 0.28', {
    key: 'The best answer can still be a wrong answer.',
    src: 'Own test with OWLv2, December 2026',
  });

  s = D.slide(
    'Text left',
    'How sure is sure enough?',
    [
      'You draw a line, called the **threshold**: from which score on does the robot accept an answer?',
      'A low line finds each red cup, and marks many other things as well. A high line misses cups.',
      'For “a red cup” everything between 0.34 and 0.52 is perfect on our tables. For “a cereal box” this line would find nothing.',
      'So choose the line for **your** words, with **your** pictures. Then test it on new ones.',
    ],
    `THE THRESHOLD (3 min)
The question is always "a red cup", on 40 tables, 38 of them with a visible red cup. Teal: how many of the 38 are found. Orange: how many wrong things are marked.

At 0.1: 38 found, 80 wrong marks. At 0.2: 38 and 59. At 0.4: 38 and none. At 0.6: 12 found, none wrong.

THE COSTS ARE DIFFERENT. Missed: the robot says "I cannot find the cup", and you move the cup a little. Wrong: the robot puts your phone into the dishwasher.

TWO LINES are often better than one. Above the high one: do it. Below the low one: nothing there. Between them: ask, or look from another side. D1.G9 has the numbers for all words together, where no single line is perfect.

COMPETING WORDS help too. Do not ask only for "a cup", ask for "a cup, a can, a glass" and take the best word for each thing. On our breakfast table the can gets 0.39 for "a cup", but only 0.20 for "a can". So here even this does not help. Test it.`,
  );
  {
    const k = Object.keys(M.ask.thresholds).filter((q) => +q >= 0.1).sort((a, b) => a - b);
    lines(s, k, [['red cups found (of 38)', k.map((q) => M.ask.thresholds[q].red_found), 's'], ['wrong things marked', k.map((q) => M.ask.thresholds[q].red_wrong), 'a']], 5.7, 1.35, 7.03, 4.4, {
      title: 'Asking for “a red cup” on 40 tables', xt: 'The line: from this score on we accept it', xu: 0.1, xf: '0.0', x0: 0.1, x1: 0.7, lo: 0, hi: 80, unit: 20,
      alt: 'Line chart: with a line of 0.1 all 38 red cups are found and 80 wrong things are marked; from 0.34 no wrong thing is marked; above 0.52 cups are missed',
    });
  }
  D.card(s, 5.7, 5.9, 7.03, 0.7);
  D.txt(s, 'There is no line that is good for all words.', { x: 5.95, y: 5.9, w: 6.55, h: 0.7, fontSize: 18, valign: 'middle' });
  src(s, 'Own test with OWLv2, December 2026', 5.7, 6.66, 5);
  D.deeper(s, 'D1.G9', 'When no line is perfect');

  s = D.slide(
    'Text left',
    'The same table, asked in Turkish',
    [
      'Most texts in the training of such networks were **English**.',
      '“Kupa” works on all 40 tables. “Fincan” marks the **can** 39 times, perhaps because the two words look alike to the network.',
      '“Bardak”, “portakal” and “muz” fail nearly always.',
      'So a robot that speaks Turkish needs a translation before the network, or a network that was trained in many languages. **Test with your own words.**',
    ],
    `YOUR OWN LANGUAGE (2 min)
Let the class guess first: which of the six words will work?

COUNTED AS RIGHT: for "kupa" and "fincan" one of the two cups, for "kutu" the cereal box or the sugar box. There is no glass on the table. For "bardak" we counted a cup, because many people use the word for both.

The reason for "fincan" is only our guess: the network reads words in pieces of letters, and "fincan" ends with "can". We did not test this further.

A SMALL PROJECT for students: take ten things from your kitchen, ask for each in English and in Turkish, and make a table. Try "tea glass" and "çay bardağı" with a picture of a real tea glass.

A SIMPLE WAY OUT: let a language model translate the wish of the user into short English words first (C6).`,
  );
  s.addChart(
    pres.charts.BAR,
    [{ name: 'right', labels: ['kupa (mug)', 'kutu (box)', 'muz (banana)', 'fincan (cup)', 'bardak (glass)', 'portakal (orange)'], values: [40, 28, 2, 0, 0, 0] }],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 4.3, barDir: 'bar', chartColors: [HX.s], barGapWidthPct: 45, ...D.chartFonts, catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, catAxisOrientation: 'maxMin',
      valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 44, showValue: true, dataLabelPosition: 'outEnd', dataLabelFontSize: 16, dataLabelFontBold: true, dataLabelColor: X.INK, dataLabelFormatCode: '0',
      showTitle: true, title: 'Right thing marked, on 40 tables', titleFontSize: 15, titleColor: X.INK, showLegend: false,
      altText: 'Bar chart: kupa 40, kutu 28, muz 2, fincan 0, bardak 0, portakal 0 of 40 tables', objectName: 'Turkish words',
    },
  );
  D.card(s, 5.7, 5.8, 7.03, 0.75);
  D.txt(s, 'In English: “a cup” 40, “a banana” 40, “an orange” 39 of 39.', { x: 5.95, y: 5.8, w: 6.55, h: 0.75, fontSize: 17, valign: 'middle' });
  src(s, 'Own test with OWLv2, December 2026. “Portakal”: visible on 39 tables', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'A printed cup is also a cup',
    [
      'We put a cereal box with a **printed** cup on the table and asked for “a mug”.',
      'The printed cup gets 0.48. This is more than the real white cup, 0.46.',
      'The network looks at the colours only. It does not know that a hand can hold one and not the other.',
      'The **depth** knows it. The points of the printed cup lie on a flat plane. The points of a real cup do not.',
    ],
    `PICTURES OF THINGS (2 min)
The same happens with a photograph on the wall, a mirror and a television.

THE TEST WITH DEPTH: search a plane through the points of the mask (RANSAC, D1.1). We did it with the masks that the network made for “a cup”. Of the printed cup, 100% of the points are closer than 5 mm to the best plane. Of the red cup it is 43%, of the white cup 45%. So a line at 80% separates them.

THREE OTHER THINGS that a name does not tell. We tried them with the same network:
RELATIONS: "the cup to the left of the can", asked on 11 tables with one cup on that side. It marked the can every time. Better: find cup and can, and compare the two places in the program.
PARTS: "the handle of the red cup" marked the whole cup. A robot needs the parts.
WHOSE: "my cup". This is not in the picture.

Larger models that also talk handle relations better. D3 comes back to them.`,
  );
  await fig(s, A + 'D1_part1_topic6_printed.jpg', 'Three things are marked as a mug: the red cup with 0.57, the white cup with 0.46, and a green cup that is printed on the cereal box with 0.48', {
    src: 'Own test with OWLv2, December 2026',
  });
  D.card(s, 5.7, 5.5, 7.03, 0.95);
  D.txt(s, 'Colour says **what** it looks like. Depth says **whether it is there**.', { x: 5.95, y: 5.5, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Text top',
    'From a word to a place',
    ['Now the parts of this lecture come together. Words go in, and a place in front of the robot comes out. Only step 2 is learned, the rest is geometry.'],
    `THE WHOLE LINE (4 min)
This slide is a summary of the lecture. Go through it slowly.

1 WORDS: from a person, or from a language model that has made a plan (C6).
2 MASK: a network finds the box, a second one cuts out the pixels.
3 POINTS: the depth of these pixels, after making the mask a little smaller (D1.1).
4 PLACE: through the mounting of the camera and the arm into the frame of the base (D1.4). If a model of the thing exists, ICP adds the turn (D1.5).
5 CHECK: is it as high and as wide as a cup? Can the arm reach it?

THE PROGRAM returns a place, or None. None means: do not move the arm. It returns None when something is wrong: the score is too low, too few points are left on the thing or at its top, the thing has the wrong height or radius, or the arm cannot reach it. A program that only prints a warning and goes on is dangerous.

find, shrink, to_points, circle and can_reach are functions that you have to write or take from a library. T_base_hand and X are 4 x 4 matrices, the points have a 1 as fourth number (A2.G3). table is the height of the table, found by RANSAC. Lengths are in metres.

THE TOP: the 99th percentile is the height that 99% of the points do not pass. Points above it are left out. So one flying point high above the cup can neither decide about the top nor pull the circle to the side.
WHAT STAYS OPEN: one wrong point at the height of the rim still moves the smallest circle. In our simulation there are no such points. With a real camera, find the circle by voting (RANSAC with three points, D1.1).

TESTED with our 40 tables: on the 38 tables where the red cup can be seen, the program returned its place. On the two others it returned None, because the score was too low. In this test the height of the table and the place of the camera were exactly known, and can_reach always said yes: we had no arm.

WHY THE RIM? The next slide shows it.

WHERE DOES IT BREAK? Ask the students. Step 2: the printed cup. Step 3: a glass has no depth. Step 4: the camera was bumped.

This way of building is called a modular pipeline. In D2 and D3 we meet the other way: one network from the picture to the motor.`,
  );
  {
    const L = [
      ['Words', '“a red cup”', X.G],
      ['Mask', 'which pixels? Score above the line?', X.T],
      ['Points', 'depth of these pixels, edge removed', X.S],
      ['Place', 'seen from the base, in metres', X.A],
      ['Check', 'height, size, within reach?', X.OK],
    ];
    L.forEach((r, i) => {
      const x = 0.6 + i * 2.49;
      D.card(s, x, 2.0, 2.17, 1.5);
      D.dot(s, x + 0.16, 2.12, 0.52, r[2], String(i + 1), { fs: 17 });
      D.txt(s, r[0], { x: x + 0.78, y: 2.12, w: 1.35, h: 0.52, fontSize: 19, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: x + 0.18, y: 2.68, w: 1.85, h: 0.75, fontSize: 14.5, color: X.G });
      if (i < 4) D.line(s, x + 2.19, 2.75, x + 2.47, 2.75, { color: X.INK, w: 2.25, arrow: true });
    });
  }
  D.code(
    s,
    `def place_of_cup(words):                          # None means: do not move
    mask, score = find(picture, words)            # 2  the only learned step
    if score < 0.40: return None
    P = T_base_hand @ X @ to_points(depth, shrink(mask, 2))      # 3, 4
    P = P[:, P[2] > table + 0.006]                #    only what is above the table
    if P.shape[1] < 300: return None              #    too few points
    top = np.percentile(P[2], 99)                 #    single points above it do not count
    rim = P[:2, (P[2] > top - 0.006) & (P[2] <= top)]            # the highest 6 mm
    if rim.shape[1] < 30: return None
    x, y, r = circle(rim)
    good = 0.05 < top - table < 0.15 and 0.03 < r < 0.06         # 5
    return (x, y, top) if good and can_reach(x, y, top) else None`,
    0.6, 3.65, 12.13, 3.1, 14,
  );

  s = D.slide(
    'Text left',
    'How exact is the place?',
    [
      'We tested the whole line: words, mask, points, middle of the cup. On 38 of our 40 tables the red cup can be seen, and it was found on all 38.',
      'The simple way takes the middle value of all points. It is **23 mm** wrong, because the camera sees more of the front.',
      'A **circle around the rim** is only **2 mm** wrong. The rim is the part that the camera sees best from above.',
      'The learned step was good on each of them. The geometry after it decided about the millimetres.',
    ],
    `THE WHOLE LINE, MEASURED (3 min)
Left: the mask that the network made from the words "a red cup". Right: its points from above. The black dot is the true middle.

THE NUMBERS on 38 tables: middle value of all points: typically 23 mm, at most 31 mm beside the axis of the cup. Circle around the rim (the highest 6 mm): typically 2.0 mm, 9 of 10 below 3.0 mm, at most 3.4 mm. All of these are measured sideways, seen from above. The calculation is the program of the slide before.

WHAT IS NOT IN THESE NUMBERS: we assumed that the place of the camera and the height of the table are known exactly. A real robot adds the errors of the calibration (D1.4), of the table and of the arm (B2.1). And we did not test whether an arm can reach the place.

THIS IS THE SAME IDEA AS IN THE EXERCISE: take the points near the top.

Part 2 asks the next question: we know where the cup is. Where do we hold it?`,
  );
  await fig(s, A + 'D1_part1_topic6_place.jpg', 'Left: the mask of the red cup made from the words. Right: its points from above with the true middle, the median of all points 26 millimetres away, and a circle around the rim whose middle is 2 millimetres away', {
    key: 'On this table 26 mm with all points, 2 mm with the rim.',
    src: 'Own test with OWLv2 and SAM 2.1, rendered pictures. Places of camera and table known exactly',
  });

  s = D.slide(
    'Text top',
    'Which way of seeing fits the job?',
    ['Names of networks change every year. The question stays: what do you know, and what must the robot find out?'],
    `CHOOSE A TOOL (3 min)
Read a job, let the class choose the row, and ask for the reason.
"Take the parts that lie apart on a clean table." Row 1.
"Put this metal part into the milling machine, always the same way round." Row 2.
"Sort bottles, cans and paper, ten per second." Row 3.
"Bring me my green water bottle." Row 4.
"Take the cup next to the plate, but not the one with coffee in it." Row 5.

Rows can be combined, and most real systems do so.

THE LICENCE: free to download does not mean free for every use. Some licences (Apache 2.0, MIT) ask for little more than keeping the licence text and the notices. The licence of YOLO26 and other Ultralytics models, AGPL-3.0, asks for more: if you give a program with this code to others, or let them use a changed version over a network, you must offer them its source code under the same licence. If you do not want this, you can buy a licence. This is a summary and not legal advice.

D1.G10 has a table with the names, speeds and licences of December 2026.`,
  );
  D.table(
    s,
    [
      ['What you know', 'What fits', 'Topic'],
      ['Things lie apart, names do not matter', '**Geometry:** groups and boxes', 'D1.1'],
      ['The shape is known, the turn matters', '**A model** and ICP, good start', 'D1.5'],
      ['Always the same few names, high speed', '**A detector with a fixed list**', 'C3.5'],
      ['New names every day', '**A detector for open words**, tested threshold', 'D1.6'],
      ['Whole sentences: “next to the plate”', '**A large model that understands language**', 'D3, C6'],
    ],
    { x: 0.6, y: 2.35, w: 12.13, colW: [5.3, 5.5, 1.33], fs: 17, rowH: [0.45, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, '**Read the licence before you build a product.** Some ask you to open your own source code, or to pay.', { x: 0.6, y: 6.0, w: 12.1, h: 0.65, fontSize: 16.5 });
  src(s, 'AGPL-3.0 or paid licence, for example YOLO26: ' + cites('ultralytics_license'));
  D.deeper(s, 'D1.G10', 'Open models, 2026');
};
