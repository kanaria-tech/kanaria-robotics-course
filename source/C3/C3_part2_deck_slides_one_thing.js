// topic C3.10 of deck C3_2: following one thing. Called by C3_part2_deck_slides_b.js, after C3.8.
// Numbers: C3/C3_part2_one_thing_trackers.py -> C3_part2_one_thing_numbers.json (films: C3_part2_one_thing_films.py)
// Pictures: C3/C3_part2_one_thing_figures.py
const R = require('./C3_part2_one_thing_numbers.json');

module.exports = async (H) => {
  const { D, pres, X, HX, A, G, S, src, opener, big, fig, cites, T } = H;
  const t = R.table,
    pc = (v) => `${Math.round(100 * v)}%`;
  let s;

  D.section('C3.10 Following one thing', 'C3.10');
  s = opener(
    'C3.10',
    'Where did it go?',
    ['The robot looks at one thing and does not want to lose it. No detector has a name for it.'],
    `About ${T['C3.10']} minutes`,
    `TRANSITION (1 min)
Show the animation without a word. Then ask: "What did the program know about the trolley before the film began?" Nothing. Somebody drew one box in the first picture, and that was all.

Follow the violet window. When the trolley goes behind the boxes, the program says LOST and looks in a larger and larger window. Then it finds the trolley again.

Ask: "Which of the two is more important for a robot: to find it again, or to say LOST?" Keep the answers for the end of the topic.

This is our own simulation, like all films of this topic.`,
  );
  await D.fit(s, G + 'C3_part2_topic10_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a small trolley with a box drives through a room, an orange box follows it. Behind two boxes the program says lost, then it finds the trolley again');

  s = D.slide(
    'Title only',
    'Another question than “Who is who?”',
    null,
    `FIVE KINDS OF FOLLOWING (3 min)
Go through the rows and ask each time: "What does somebody have to give the program at the start?" This column separates the methods.

ROW 1: corners and spots are chosen by the computer. They tell how the camera moves (C3.7).
ROW 2: the detector searches for all people in every picture. The program assigns its boxes to the people that it knows, and it has to live with missing boxes and with false ones (C3.8).
ROW 3 is new. Somebody or something points at one thing, once: a person with a finger on a screen, a detector, a large model. From then on the robot has a small picture and searches for it. It does not need a name for the thing.
ROW 4 and 5 give more than a box: the exact shape, or place and direction. They need more computing, and the pose needs a model of the thing. C3.G21 says more, and D1 shows how poses are used for grasping.

Ask: "A robot carries a cup and watches it on the way. Which row?" Row 3 or 4. "It wants to hang the cup on a hook?" Row 5: it needs the direction of the handle.

Technical words: single-object tracking for row 3, multi-object tracking for row 2.`,
  );
  D.table(
    s,
    [
      ['What is followed', 'Given at the start', 'Good for', 'Where'],
      ['Corners and spots', 'nothing', 'the movement of the camera', 'C3.7'],
      ['All boxes of a detector', 'a name: “person”', 'counting, letting people pass', 'C3.8'],
      ['**One thing, by its look**', '**one box, once**', '**staying with this one thing**', '**now**'],
      ['Its mask', 'a point, a box or words', 'things that change their shape', 'C3.G21'],
      ['Its pose: place and direction', 'a 3D model or some pictures', 'putting a plug into a socket', 'C3.G21'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 3.4, 3.83, 1.3], fs: 17.5, rowH: [0.48, 0.6, 0.6, 0.7, 0.6, 0.6] },
  );
  D.txt(s, 'In C3.8 a detector searches for all people in every picture, and the program decides who is who. Here the robot has only **one small picture of one thing**, and it searches for it. The thing needs no name.', { x: 0.6, y: 5.4, w: 12.13, h: 0.95, fontSize: 19 });

  s = D.slide(
    'Text left',
    'The simplest tracker: four steps',
    [
      '[[s|1  Cut out]] the thing once, from the first box. This small picture is called a **template**.',
      '[[t|2  Predict]] where the thing should be now. The Kalman filter (C3.3) knows its place and speed in the picture.',
      '**3**  **Compare** the template with every place in a **search window** around the prediction.',
      '[[a|4  Move the box]] to the best place. This place corrects the filter. Go back to step 2.',
      'If the filter is unsure, the window is larger. A small window means less work and fewer mix-ups.',
    ],
    `FOUR STEPS (4 min)
Show the animation twice. The first time only the list on the right, the second time the picture on the left.

STEP 3: the colours show the score of every place in the window. Strong orange means "fits well". The darkest spot is the middle of the new box.

COMPARE WITH C3.8: predict and correct are the same two steps. The detector and the puzzle of the names are replaced by the search with the template.

HOW MUCH WORK? The window here has 33 x 33 places, about 1,000 comparisons for each picture. The whole picture would have more than 130,000 places. So the prediction saves most of the work. Our program needs 2 ms for each picture on a laptop.

DEMONSTRATION: hold a pen in front of the class and move it slowly, then fast. All eyes follow. Then ask one person to close the eyes while you move the pen one metre: "Open! Where do you look first?" At the old place, and then around it.

OUR PROGRAM has two additions: it also tries the template 5 percent larger and smaller, because things come nearer and go away. And it says "lost" when the score is too low.

Ask: "What happens to a very fast thing?" It is outside the window. More pictures per second help.`,
  );
  await fig(s, G + 'C3_part2_topic10_steps.gif', 'Animation in four steps: a trolley is cut out, a dashed search window is predicted, every place in it gets a colour for its score, and the orange box moves to the best place', {
    key: 'One small picture, one window, one best place. **Then again, for every new picture.**',
  });
  D.deeper(s, 'C3.G21', 'A tracker in 22 lines');

  s = D.slide(
    'Text left wide',
    'Compare two small pictures by hand',
    [
      'The template is a row of three pixels: **2  8  5**. The new picture is a row of eight, and the lamp is brighter now.',
      '**1**  Put the template on each place and add up the differences. The right place is hardly better than place 1.',
      '**2**  Subtract the average from both rows. The template becomes −3  3  0. A brighter lamp changes nothing any more.',
      '**3**  Multiply number by number, and add up.',
      '**4**  Divide by the lengths of the two rows. This is the **score**: 1 is the same pattern, −1 the opposite. 0: they do not rise and fall together.',
    ],
    `ON PAPER (5 min)
The class calculates places 1 and 3 on paper, in pairs. Three minutes. All averages are whole numbers. Fast pairs also do place 4.

PLACE 3, piece 4 10 7:
1. Differences: |4-2| + |10-8| + |7-5| = 2 + 2 + 2 = 6.
2. The average of the piece is 7, so it becomes -3, 3, 0. The average of the template is 5, so it becomes -3, 3, 0 as well. The same pattern.
3. Multiply number by number and add: 9 + 9 + 0 = 18.
4. The length of a row is the root of the sum of its squares: root of (9 + 9 + 0) for both. 18 / (root 18 x root 18) = 1.

PLACE 1, piece 7 7 4:
1. Differences: 5 + 1 + 1 = 7. Almost as good as the right place! The brighter lamp has hidden the answer.
2. Average 6: 1, 1, -2.
3. (-3)(1) + (3)(1) + (0)(-2) = 0.
4. Zero stays zero, whatever the lengths are. Now the two places are easy to tell apart.

PLACE 4, piece 10 7 4: average 7, so 3, 0, -3. Products -9 + 0 + 0 = -9. Both lengths are root 18, so the score is -9 / 18 = -0.5.

THE SCORE is called normalised correlation. It is the same number as the correlation in statistics. Zero means: when one row rises, the other one does not rise or fall with it. Two rows can still be connected in another way.

A real template has thousands of pixels in place of three. The calculation is the same.

Ask: "What if the picture is a white wall?" Then every number is equal to the average, the length is zero, and one would divide by zero. There is no pattern to compare. Compare "Which points are worth following?" in part 1.

WHAT THE SCORE CANNOT DO: a thing that turns shows another pattern, and the score falls although the thing is there.`,
  );
  D.table(
    s,
    [
      ['Place', 'Piece', 'Difference', 'Minus average', 'Products, sum', 'Score'],
      ['1', '7  7  4', '7', '1  1  −2', '0', '0.00'],
      ['2', '7  4  10', '14', '0  −3  3', '−9', '−0.50'],
      ['**3**', '**4  10  7**', '**6**', '**−3  3  0**', '**18**', '[[k|1.00]]'],
      ['4', '10  7  4', '10', '3  0  −3', '−9', '−0.50'],
      ['5', '7  4  4', '10', '2  −1  −1', '−9', '−0.87'],
      ['6', '4  4  1', '10', '1  1  −2', '0', '0.00'],
    ],
    { x: 6.75, y: 2.35, w: 5.98, colW: [0.72, 1.1, 1.18, 1.16, 1.06, 0.76], fs: 15, rowH: [0.62, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5], align: ['center', 'center', 'center', 'center', 'center', 'center'] },
  );
  {
    const row = [7, 7, 4, 10, 7, 4, 4, 1],
      grey = { 1: '2F3A45', 4: '56616C', 7: '9AA4AD', 10: 'E8ECEF' };
    row.forEach((v, i) => {
      const hit = i >= 2 && i <= 4;
      s.addText(String(v), { shape: S.rect, x: 6.75 + i * 0.62, y: 1.35, w: 0.56, h: 0.56, align: 'center', valign: 'middle', fontSize: 18, bold: hit, color: v > 6 ? X.INK : X.W, fill: { color: grey[v] }, line: { color: hit ? X.OK : 'FFFFFF', width: hit ? 3 : 1 }, margin: 0, objectName: 'Pixel' });
    });
    D.txt(s, 'new picture', { x: 11.75, y: 1.38, w: 1.1, h: 0.5, fontSize: 14, color: X.G, valign: 'middle' });
  }

  s = D.slide(
    'Text left',
    'Guess first: keep the first picture, or renew it?',
    [
      'The trolley does not always look the same. What should the tracker compare with?',
      '**A**  Always with the **first** template.',
      '**B**  With a template that it **renews** in every picture.',
      '**C**  With an **album**: the first template stays, and a new one is added only when the old ones fit badly.',
      'Write down for each row on the right: which of the three stays on the trolley, and which one loses it?',
    ],
    `A QUESTION BEFORE THE RESULT (3 min)
Three rows, three difficulties. Everybody fills a small table with three rows and three columns: stays or loses.

Collect one argument for A and one against it. Typical answers: "A cannot know the other sides of the trolley." "B always knows how it looks now." "B also learns a mistake."

THE ALBUM in our program: a new template is added only when the best score is below 0.9 and still above 0.75, and when the score does not fall fast. A fast fall can mean that something moves in front, that the thing turns, or that the picture is blurred. The program does not know which, so it is careful and adds nothing. At most six templates.

ONLY THE TEMPLATE IS DIFFERENT: all three follow the size of the box in the same way.

THE FILMS: 90 films of 8 seconds, 30 of each kind, 20 pictures per second, in the living room of the lecture. The paths, the turning and the light are different in each film. The camera sways a little, as on a robot that turns slowly. The settings were chosen with 24 other films.`,
  );
  await fig(s, A + 'C3_part2_topic10_views.png', 'Three rows of pictures of a trolley with printed sides: it turns and shows other sides, it goes behind two boxes, and an equal trolley comes in front of it');

  s = D.slide(
    'Text left',
    'Renewed every time: the box slides away',
    [
      `Look at the small picture in the animation. At the end it shows the floor, and the score is still **${R.slide.score_at_the_end.toFixed(2)}**.`,
      'In every picture the new template is cut out a little beside the old one. The small errors add up. This is **drift**, as with the wheels.',
      'The score cannot warn: a picture of the floor fits the floor very well.',
      `Renewing in all 90 films: **${t['renew/all'].lost} losses, none of them noticed**.`,
    ],
    `DRIFT (3 min)
Stop the animation at three places and look only at the small picture: first the trolley, then half trolley and half floor, then almost only floor.

WHY? The template is cut out where the best place was found, to a whole pixel. The trolley turns, so its edge moves inside the box. Every time a strip of floor comes in, and nothing ever takes it out again.

A LOSS in our measurement: in at least five pictures in a row (a quarter of a second) at least half of the trolley can be seen, and the box that the program reports is somewhere else (overlap below 0.2). It is noticed if the program says "lost" before the box is back on the trolley. The program with renewing never did: its score stayed high.

COMPARE with C3.7, small errors add up, and with the wheels in C3.2. It is the same problem: every step is built on the one before.

THE DILEMMA was described in 2004 (Matthews, Ishikawa and Baker): never renew, and the template gets out of date. Always renew, and the box slides away. Their answer: renew, and check again with the first one.

Ask: "What would you store to notice the sliding?" The first template. Or an answer from somewhere else: a detector.`,
  );
  await fig(s, G + 'C3_part2_topic10_slide.gif', 'Animation: a trolley turns, and the orange box slides from the trolley to the floor. The small picture shows more and more floor, the score stays near one', {
    key: 'It learns from itself, **so it also learns its own mistakes**.',
  });
  src(s, `The dilemma: ${cites('matthews2004')}`, 5.7, 6.75, 7.03);

  s = D.slide(
    'Title only',
    'Keep, renew or collect: what we measured',
    null,
    `THE RESULT (4 min)
Compare with the guesses of the class, row by row.

RIGHT BOX: take the pictures in which at least half of the trolley can be seen. In which share of them does the program report a box, and the box has an overlap (IoU) of 0.5 or more with the true one? We count this for each film and take the average of the 30 films. The first picture does not count, because its box was given.
SURE, BUT WRONG: share of all pictures in which the program reports a box and this box is somewhere else (overlap below 0.2).
RIGHT AT THE END: right box in at least 8 of the last 10 pictures. A loss in the middle of the film is allowed.

TURNING: the first template has the right box in ${pc(t['keep/turns'].good)} of the pictures, and all of them are at the start. After a quarter turn it had not one right box in ${t['keep/turns'].quarter[1].toLocaleString('en-US')} pictures. Renewing gives ${pc(t['renew/turns'].good)}, the album ${pc(t['sure/turns'].good)}. None of them is good.
BEHIND THE BOXES: the album is best with ${pc(t['sure/behind'].good)}.
THE DOUBLE: about half for all. When the double drives in front, all three often go on with the double.

RIGHT AT THE END: first template ${t['keep/all'].end} of 90 films, renewed ${t['renew/all'].end}, album ${t['sure/all'].end}. The two numbers ${t['keep/all'].end} and ${t['sure/all'].end} show no difference between the first template and the album: ${R.tests['keep / sure'].only_first} films ended well only with the first, ${R.tests['keep / sure'].only_second} only with the album. Renewing is worse than the first template: ${R.tests['keep / renew'].only_first} films against ${R.tests['keep / renew'].only_second}. If both were equally good, such a result would be as rare as 18 heads in 19 throws of a coin: p = 0.0001 (this is the exact McNemar test, compare C2.G19).

SURE, BUT WRONG is a number for a robot: ${pc(t['keep/all'].sure_but_wrong)}, ${pc(t['renew/all'].sure_but_wrong)}, ${pc(t['sure/all'].sure_but_wrong)}. The first template loses the trolley most often, but it says so: it reports no box in ${pc(t['keep/all'].no_box)} of the pictures in which the trolley can be seen.

WHAT THIS DOES NOT PROVE: one trolley, one room, a simulated camera. With other things and other settings the order can change. The limit of the score was chosen with 24 other films, before this test. The question stays the same.`,
  );
  {
    const K = [['keep', 'First template'], ['renew', 'Renewed every time'], ['sure', 'Album']];
    s.addChart(
      pres.charts.BAR,
      K.map(([k, n]) => ({ name: n, labels: ['It turns', 'It goes behind the boxes', 'A double comes near'], values: ['turns', 'behind', 'double'].map((q) => Math.round(100 * t[`${k}/${q}`].good)) })),
      {
        x: 0.6, y: 1.25, w: 7.6, h: 3.95, barDir: 'col', barGrouping: 'clustered', barGapWidthPct: 60, chartColors: [HX.s, HX.a, HX.t], ...D.chartFonts, catAxisLabelFontSize: 15, catAxisLabelColor: X.INK,
        valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 100, valGridLine: { style: 'none' }, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0"%"', dataLabelFontSize: 15, dataLabelFontBold: true,
        showLegend: true, legendPos: 'b', legendFontSize: 15, legendColor: X.INK, showTitle: true, title: 'Right box, average of 30 films', titleFontSize: 15, titleColor: X.INK,
        altText: 'Bar chart of the share of pictures with the right box for three ways to treat the template and three kinds of films', objectName: 'Right box',
      },
    );
  }
  D.table(
    s,
    [
      ['All 90 films', 'Sure, but wrong', 'Right at the end'],
      ['[[s|First template]]', pc(t['keep/all'].sure_but_wrong), `${t['keep/all'].end} films`],
      ['[[a|Renewed]]', pc(t['renew/all'].sure_but_wrong), `${t['renew/all'].end} film`],
      ['[[t|Album]]', pc(t['sure/all'].sure_but_wrong), `${t['sure/all'].end} films`],
    ],
    { x: 8.45, y: 1.3, w: 4.28, colW: [1.7, 1.24, 1.34], fs: 16, rowH: [0.66, 0.5, 0.5, 0.5] },
  );
  D.txt(s, ['**Sure, but wrong:** share of the pictures in which it reports a box that is somewhere else.', '**Right at the end:** right box in at least 8 of the last 10 pictures.'], { x: 8.45, y: 3.72, w: 4.28, h: 1.6, fontSize: 15, paraSpaceAfter: 4 });
  D.txt(
    s,
    ['**Right box:** of the pictures in which at least half of the trolley can be seen, the share with an overlap (IoU) of 0.5 or more.', 'The album is best when something stands in front. Turning is hard for all three. The first template loses the trolley often, **but it says so**.'],
    { x: 0.6, y: 5.35, w: 12.13, h: 1.25, fontSize: 17, paraSpaceAfter: 5 },
  );
  src(s, 'Own simulation, 30 films of each kind');

  s = D.slide(
    'Text left',
    'Lost, and knowing it',
    [
      'The trolley goes behind the boxes. The score falls below the dashed line at **0.6**: the program says LOST.',
      'Now it no longer trusts the best place. It follows the prediction, and the filter gets less sure. So the **window grows**, up to almost the whole picture.',
      'When the score rises above the line again, the trolley is found.',
      'Without the line, the program would put its box on the boxes, the plant or the chair. There is always a best place, also when nothing fits.',
    ],
    `LOST (3 min)
The first template is used here. It is lost from 3.4 to 6.2 seconds.

FOUR REASONS for a loss: something in front (occlusion). A double. The thing leaves the picture. The picture is blurred or too dark. Ask the class for examples for each one before you name them.

WHERE DOES THE LINE COME FROM? We tried 0.5, 0.6 and 0.7 on 24 other films. A high line: often lost, seldom wrong. A low line: the other way round. On these films 0.6 was best for the first template, and 0.7 would have been a little better for the album. This is the choice of a threshold from C3.5 again: which mistake is worse?

THE WINDOW GROWS because the filter predicts without a correction, like the circle of the hidden person in C3.8. A larger window costs time and makes mix-ups with other things more likely.

A TRACKER THAT ALWAYS GIVES AN ANSWER IS THE DANGEROUS ONE. Read in the description of a tracker whether it gives a score, and test it. Use recorded pictures, or a camera that stands still while the motors of the robot are switched off. Put a piece of cardboard in front of the thing. Never put a hand near a robot that can move.

ALSO POSSIBLE: look at the shape of the scores. One sharp peak is good. Many places that fit equally well are a warning (C3.G21).`,
  );
  await fig(s, G + 'C3_part2_topic10_lost.gif', 'Animation: a trolley drives behind two boxes, the score falls below a dashed line, the program says lost and its search window grows until it finds the trolley again', {
    key: 'A best place always exists. **The score says whether to believe it.**',
  });
  D.deeper(s, 'C3.G21', 'One sharp peak, or many');

  s = D.slide(
    'Title only',
    'What does the robot do when it is lost?',
    null,
    `FOUR REACTIONS (3 min)
Give the class a robot that drives behind a trolley. "The program says LOST. What should the robot do in the next second? And in the next ten seconds?" Collect answers, then show the cards.

THE ORDER: wait, look around, ask, stop. The first three cost only time. While the robot is lost, it must not go on as before: it would drive to a place where nothing is.

SPEED: slow down at once, also while waiting. If the trolley stood still behind the boxes, the prediction runs on without it.

A DOUBLE is worse than a gap: the program does not notice it. In our films with a double it was "sure, but wrong" in ${pc(t['sure/double'].sure_but_wrong)} of the pictures (album). What helps: a second sign, for example a number on the trolley, a marker (C3.6), or the distance.

HOW TO TEST: first with recorded pictures, or with a camera that stands still and motors that are switched off. Somebody puts a piece of cardboard in front of the thing. When the program reacts correctly, test the drive slowly, with nobody within reach of the robot.

SAFETY: none of these reactions protects a person. The distance to people is the job of a separate, tested safety function (E3), and it works without the tracker.

Ask: "Which reaction fits an arm that takes parcels from a moving belt?" Stop is easy there: let this parcel pass and take the next one.`,
  );
  [
    ['Wait', 'For about a second. Drive more slowly, follow the prediction, look in a larger window.', X.T],
    ['Look around', 'Move the camera a little to the side, to look past the thing in front.', X.S],
    ['Ask', 'Let a detector or a large model search the whole picture. Compare with the first template.', X.P],
    ['Stop and say so', 'After a few seconds stand still and call a person.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 1.45, 2.86, 3.1);
    D.dot(s, x + 0.2, 1.65, 0.6, r[2], String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: x + 0.92, y: 1.65, w: 1.9, h: 0.6, fontSize: 18, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.2, y: 2.45, w: 2.5, h: 2.0, fontSize: 17 });
    if (i < 3) D.line(s, x + 2.88, 2.9, x + 3.07, 2.9, { w: 3, arrow: true });
  });
  D.txt(
    s,
    ['A tracker without a reaction to LOST is not finished. Decide the reaction **before the first drive**. Test it with recorded pictures first, while the motors are switched off.', 'Keeping a distance to people is the job of a separate, tested safety function (E3). It works without any tracker.'],
    { x: 0.6, y: 4.95, w: 12.13, h: 1.5, fontSize: 19, paraSpaceAfter: 8 },
  );

  s = D.slide(
    'Text left',
    'Detector and tracker together',
    [
      'The detector is [[s|slow and starts fresh]] every time. The tracker is [[a|fast and drifts]]. Together they repair each other.',
      'The answer of the detector is **old** when it arrives. So compare it with the box of that time, and add the way since then.',
      `With our pretend detector, once per second, the right box rises from ${pc(t['sure/turns'].good)} to ${pc(t['detector/turns'].good)} when the trolley turns.`,
      '**The double stays a problem.** For the detector both trolleys have the same name.',
    ],
    `SLOW AND FAST (3 min)
THE AGE OF THE ANSWER: the detector looks at a picture and needs 0.2 seconds. In this time the tracker has seen four more pictures. A trolley with 0.5 m/s has moved 10 cm. If the robot takes the answer as "now", it corrects to the wrong side. Give every picture a time stamp and keep the boxes of the last second (A3).

OUR DETECTOR IS A PRETEND ONE: the simulator gives the true box with an error of about 2 pixels, it misses 15 of 100, and the answer comes 0.2 seconds late. It never sees a trolley where none is. A real detector makes such false alarms, and its other mistakes are different too. So the numbers show what the idea can bring, and a real detector may bring less.

NUMBERS, right box: turning ${pc(t['sure/turns'].good)} to ${pc(t['detector/turns'].good)}, behind the boxes ${pc(t['sure/behind'].good)} to ${pc(t['detector/behind'].good)}, double ${pc(t['sure/double'].good)} to ${pc(t['detector/double'].good)}.
Right at the end (at least 8 of the last 10 pictures): ${t['sure/all'].end} of 90 films with the album, ${t['detector/all'].end} with the detector. ${R.tests['sure / detector'].only_second} films only with it, ${R.tests['sure / detector'].only_first} only without it (McNemar test, p below 0.0001). Of the 30 films with turning, ${t['detector/turns'].end} ended well. So turning is much easier now, and not solved.

THE DOUBLE: both trolleys have the same name for the detector. It hands the wrong one back to the tracker. What could help? The size, the path, a number on the trolley.

THE SAME IDEA with a large model: ask it once per second or once per minute, on a strong computer, and let the small tracker run on the robot (D4). Kalal called it tracking, learning, detection (2011).

Ask: "Where have we seen slow and sure, fast and forgetful before?" Radio beacons and wheels in C3.3.`,
  );
  await D.fit(s, A + 'C3_part2_topic10_time.png', 5.7, 1.35, 7.03, 2.44, 'Time line: the detector looks at a picture once per second and answers 0.2 seconds later, the tracker works in all 20 pictures per second and knows the way since then');
  D.table(
    s,
    [
      ['Right box, average of 30 films', 'Album', 'With detector'],
      ['It turns', pc(t['sure/turns'].good), `[[k|${pc(t['detector/turns'].good)}]]`],
      ['It goes behind the boxes', pc(t['sure/behind'].good), `[[k|${pc(t['detector/behind'].good)}]]`],
      ['A double comes near', pc(t['sure/double'].good), `[[a|${pc(t['detector/double'].good)}]]`],
    ],
    { x: 5.7, y: 4.0, w: 7.03, colW: [3.63, 1.4, 2.0], fs: 17, rowH: [0.46, 0.46, 0.46, 0.46] },
  );
  D.txt(s, 'Slow and sure, fast and forgetful: **as with the beacons and the wheels**.', { x: 5.7, y: 6.0, w: 7.03, h: 0.5, fontSize: 17.5 });
  src(s, `The idea: ${cites('kalal2011')}. Numbers: own simulation with a pretend detector`, 5.7, 6.75, 7.03);

  s = D.slide(
    'Title only',
    'What is it good for on a robot?',
    null,
    `SIX USES (3 min)
Ask for each card: "What does the robot do with the box?" and "What does it do when it is lost?"

ARM: the camera sits at the gripper. The box has to stay in the middle of the picture while the hand comes nearer. This loop is called visual servoing (B2.7).
BELT: the speed is almost constant, so the prediction is very good.
TROLLEY: height of the box and floor as ruler give the distance (C3.1).
DRONE: the camera turns so that the thing stays in the middle. The drone also moves, so the filter must know its own turning.
HAND: a thing turns between the fingers. A box is not enough, the robot needs the pose (C3.G21).
PERSON: a robot that carries bags behind its owner. The box follows one person by clothes and shape.

PEOPLE: only with consent. The person must know that the robot follows, and must be able to stop it. A picture of a person and the path are personal data. The law asks for a reason, a purpose, a time limit and information. In Türkiye: KVKK. In the EU: GDPR (C3.8, E3). Delete the template when the job is done.

THE DISTANCE to this person is not the job of the tracker. A separate, tested safety function keeps it (E3), also when the box sits on somebody else.

Ask: "The robot follows its owner through a crowd. Somebody with the same jacket crosses." This is the double. In our films no tracker was good at it.`,
  );
  [
    ['Arm with a camera', 'Keep the cup in the middle of the picture while the hand comes nearer (B2.7).', X.A],
    ['Moving belt', 'Follow one parcel until the gripper is there.', X.S],
    ['Driving behind', 'Stay two metres behind a trolley.', X.T],
    ['Camera drone', 'Turn the camera so that the roof stays in the picture.', X.S],
    ['Thing in the hand', 'See how a screw turns between the fingers. A box is not enough: pose.', X.A],
    ['Person', '**Only with consent.** The picture and the path are personal data (C3.8).', X.P],
  ].forEach((r, i) => {
    const x = 0.6 + (i % 3) * 4.12,
      y = 1.35 + Math.floor(i / 3) * 2.05;
    D.card(s, x, y, 3.89, 1.85);
    s.addShape(S.rect, { x, y, w: 0.09, h: 1.85, fill: { color: r[2] }, line: { color: r[2], width: 0 }, objectName: 'Colour bar' });
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.12, w: 3.5, h: 0.42, fontSize: 19, bold: true });
    D.txt(s, r[1], { x: x + 0.25, y: y + 0.58, w: 3.5, h: 1.2, fontSize: 17 });
  });
  D.txt(s, 'The tracker says where the thing is in the picture. **It does not keep the distance to a person.** That is the job of a separate, tested safety function (E3), also when the box sits on the wrong person.', { x: 0.6, y: 5.6, w: 12.13, h: 0.9, fontSize: 18 });

  s = D.slide(
    'Title only',
    'How good is a tracker for one thing?',
    null,
    `MEASURING (4 min)
Four columns, and each one can give another winner. Ask: "Which column is the most important one for a robot that drives behind a trolley?" The losses that are not noticed: then it drives after something else, and nothing stops it. This column counts events. "Sure, but wrong" on the slide before counts pictures.

ALL COLUMNS count only what a tracker reports.
RIGHT BOX as before: average of the films, pictures in which at least half of the trolley can be seen, overlap (IoU) of 0.5 or more. The success rate in the literature is almost the same: the test GOT-10k takes all visible pictures of all films together and an IoU above 0.5.
NO BOX: of the same pictures, the share in which the program says "lost" although the trolley can be seen. This costs time. It is a mistake that the robot knows about.
LOSSES: in at least five pictures in a row (a quarter of a second) the trolley can be seen and the reported box is somewhere else (overlap below 0.2). Noticed: the program says "lost" before its box is back on the trolley. A warning counts only for its own loss.
ERROR ON THE FLOOR: the lower edge of the box, with the floor as ruler (C3.1), only for pictures with a box that is not wrong. Middle value of the films. It compares with the true box, seen by the same camera.

READ THE TABLE IN PAIRS: first template and KCF say "lost" early. They report no box in more than a third of the pictures, and they have few losses. CSRT never says "lost": it always has a box, and it has the most losses. VitTrack gives a score, but the limit of its makers (0.2) noticed only ${t['VitTrack/all'].lost - t['VitTrack/all'].not_noticed} of ${t['VitTrack/all'].lost} losses.
VitTrack is the best one without a detector when the trolley turns: right box in ${pc(t['VitTrack/turns'].good)}.

KCF and CSRT are correlation filters from OpenCV, VitTrack is a small network (model of September 2023). All three with the settings of their makers.

TESTS, right box at the end of the film: album ${t['sure/all'].end} and VitTrack ${t['VitTrack/all'].end} of 90 show no clear difference (${R.tests['sure / VitTrack'].only_first} only with the first, ${R.tests['sure / VitTrack'].only_second} only with the second, p = ${R.tests['sure / VitTrack'].p.toFixed(2)}). The detector makes a clear one.

TIME for each picture on a laptop: KCF ${R.ms.KCF.toFixed(1)} ms, album ${R.ms.sure.toFixed(1)} ms, VitTrack ${R.ms.VitTrack.toFixed(1)} ms, CSRT ${R.ms.CSRT.toFixed(1)} ms. For "album and detector" we measured only the tracker, ${R.ms.detector.toFixed(1)} ms. The time of a real detector comes on top.

DO NOT READ THIS AS A CHAMPIONSHIP. One trolley, one room, 90 simulated films. Test with films from your own robot.`,
  );
  {
    const row = (k, n) => [n, pc(t[`${k}/all`].good), pc(t[`${k}/all`].no_box), `${t[`${k}/all`].lost} / ${t[`${k}/all`].not_noticed}`, `${t[`${k}/all`].cm.toFixed(0)} cm`];
    D.table(
      s,
      [['90 films of 8 seconds', 'Right box', 'No box', 'Losses / not noticed', 'Error on the floor'], row('keep', 'First template'), row('KCF', 'KCF (OpenCV)'), row('sure', 'Album'), row('VitTrack', 'VitTrack, a small network'), row('CSRT', 'CSRT (OpenCV)'), row('detector', '**Album and detector**')],
      { x: 0.6, y: 1.3, w: 12.13, colW: [3.9, 1.7, 1.5, 2.63, 2.4], fs: 18, rowH: [0.5, 0.49, 0.49, 0.49, 0.49, 0.49, 0.49] },
    );
  }
  D.txt(
    s,
    ['**No box:** it says “lost” although the thing can be seen. **Loss:** for a quarter of a second or longer the reported box is somewhere else.', 'A tracker that says “lost” early is seldom wrong for long, and it can be helped. **When the box sat on something else, our trackers hardly ever noticed it.**'],
    { x: 0.6, y: 4.95, w: 12.13, h: 1.45, fontSize: 18, paraSpaceAfter: 6 },
  );
  src(s, `Own simulation. A similar measure: ${cites('huang2021')}. Trackers: ${cites('henriques2015', 'lukezic2018', 'vittrack')}`);
  D.deeper(s, 'C3.G21', 'Scores, methods, licences');

  s = D.slide(
    'Title only',
    'State of the art, December 2026',
    null,
    `FROM FILTERS TO MODELS (4 min)
Read the first column from top to bottom: it is the history of the field in five steps. What changed is the question "How do I compare?"

1. CORRELATION FILTER: a template that is improved with every picture, calculated so that all places are compared at once (C3.G21).
2. A NETWORK COMPARES: SiamFC learned from thousands of films which differences do not matter: turning, light, size. OSTrack looks at template and search window together, in one transformer. VitTrack is a small one that runs on a robot.
3. MASKS WITH A MEMORY: SAM 2 keeps the last pictures and their masks and compares with all of them. This is our album, learned. DAM4SAM keeps doubles apart in this memory. SAM 3 also takes words.
4. ANY POINT: the program follows chosen points of a thing, also through short occlusions.
5. POSE: place and direction in space. It needs a model or some pictures of the thing, and a depth camera.

SPEEDS belong to the computer of the paper. An H100 is a graphics unit for a data centre and does not fit on a robot. Compare a number only with numbers from the same computer. The speeds of SAM 2.1 are from its own page. For SAM 3 we found no measured speed for films: the 30 ms in its paper are for one single picture.

THE YEARLY COMPARISON is the VOT challenge. In 2026 it had four parts: masks, things that change, points, and things described by words. The winner of the main part combined a model for language with DAM4SAM.

STILL OPEN: doubles, long absence, small computers, and knowing that one is lost.

READ NEXT: Bolme 2010 (short and clear), then the paper on SAM 2.`,
  );
  D.table(
    s,
    [
      ['Idea', 'Example', 'Needs at the start', 'Published speed'],
      ['A template that learns quickly', 'MOSSE 2010, KCF, CSRT', 'a box', '669/s, one processor'],
      ['A network compares two pictures', 'SiamFC 2016, OSTrack 2022', 'a box', '86 and 105/s, graphics card'],
      ['Masks with a memory', 'SAM 2 2024, SAM 3 2025', 'point, box, words', '39 to 91/s, A100 (SAM 2.1)'],
      ['Any chosen point', 'TAPNext++ 2026', 'points', '191/s, H100'],
      ['Place and direction', 'FoundationPose 2024', '3D model or pictures', '32/s, RTX 3090'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.65, 3.35, 2.3, 2.83], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'From top to bottom the program knows more about things, and it needs a stronger computer. First try the simple one. Two problems stay hard for all: **doubles**, and **noticing the loss**.', { x: 0.6, y: 5.2, w: 12.13, h: 0.95, fontSize: 18.5 });
  src(s, cites('bolme2010', 'bertinetto2016', 'ye2022', 'ravi2025', 'sam2_code', 'carion2025', 'jung2026', 'wen2024', 'votchallenge2026'));
  D.deeper(s, 'C3.G21', 'Methods and licences');
};
