// D1, part 1: exercise, summary, words, sources, and the Go deeper part. Loaded by D1_part1_deck.js
module.exports = async (H, J, M, W) => {
  const { D, pres, X, A, G, S, md, src, opener, cap, lines, big, box, rows, fig, formula, takeaway, HX, cites } = H;
  const f1 = (x) => +x.toFixed(1);
  let s;
  // ════════════════════════════════════════════════ EXERCISE
  D.section('Exercise and summary', '');
  s = D.slide(
    'Text left',
    'This week in simulation: clear the table',
    [
      'A depth camera takes one picture of a table with seven things. Your program finds the groups. A suction arm comes down once for each group and carries what it holds into a box.',
      '**1. Guess first,** because the first run starts by itself. The program closes gaps narrower than about 15 mm. How many of the seven things get into the box?',
      '**2.** Open **worlds/clear_the_table.wbt** in Webots. Look at the display: which things have the same colour?',
      '**3.** A **control panel** opens in your browser. Change the distances there and run again. Can you get 7 of 7?',
    ],
    `THE EXERCISE (3 min)
Folder: D1_1_clear_the_table. Simulator: Webots R2027a, free. The program is controllers/find/find.py and needs only Python itself. If the panel does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is the first run of experiment 1. So write the guesses of the class on the board, 0 to 7, before anybody opens the world. Do not tell the result: it stands on the slide "What we measured". To open it, unzip D1_1_clear_the_table.zip first.

The recording does not show the first run. It shows a solution with other values and all seven groups. At the top of the window: the depth picture, the groups in the picture, and the same points from above. A small cross marks each place that is touched.

WHAT IS GIVEN: RANSAC, the search for groups, the arm. All of it can be read in plain Python, about 70 lines.

LIMITS OF THE MODEL: the noise is 1.5 mm at 1 m. There are no holes and no flying points. The suction cup holds a thing if its middle is at least 10 mm inside the edge of the thing. The ball is stricter: at most 12 mm beside its middle. The height must be right within 12 mm. The program reads from the sensors of the arm where the suction cup really is, and a thing counts only after the arm has put it down in the box. Nothing slips and nothing falls over.

Not collected, not graded.`,
  );
  await fig(s, G + 'D1_part1_slide39_simulation_ex.gif', 'Recording of the exercise: a suction arm picks things from a table and puts them into a box', {
    key: 'One picture, three distances, seven things.',
    src: 'Recorded in Webots R2027a, with good values',
  });

  // picture: D1_shared_panel_pictures.py D1_1
  s = D.slide(
    'Text left wide',
    'The control panel: three distances and more',
    [
      'Open an experiment, choose what you expect, and press **Run**.',
      'After the run a map shows where the things really are (grey), the **groups** (coloured dots), and where the arm came down (crosses).',
      'The same settings stand at the top of **find.py**. Lengths are in **metres**: 0.008 is 8 mm.',
    ],
    `THE PANEL (3 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. The slide shows no result, so that everybody can still guess. After the first run look at the two cubes on the map: they have one colour, and the arm came down between them.

THREE DISTANCES: GAP (how wide is a gap between two things; exactly: the side of the small cubes into which the program cuts space), TOLERANCE (how flat is the table), TOP (how high is the top of a thing). TOP = None means: the arm touches the mean of all points of a group. TOP = 0.006 means: the mean of its highest 6 mm.

TILT_ERROR is in degrees. The camera looks down by 47 degrees; with TILT_ERROR = 1 the program calculates with 48. SEED starts the random numbers of the guesses. The panel has one more slider, SMALLEST: groups with fewer than 25 points are thrown away.

THE PROGRAM: controllers/find/find.py. Whoever prefers the program changes the values there, saves the file and reloads the world. The panel never changes the file.`,
  );
  D.table(
    s,
    [
      ['In find.py', 'Start value', 'What it is'],
      ['**GAP**', '0.015 m', 'A narrower gap joins two things'],
      ['**TOLERANCE**', '0.010 m', 'Closer to the plane is table'],
      ['**TOP**', 'None', '0.006: only the top 6 mm count'],
      ['**TRIES**', '50', 'Guesses for the table'],
      ['**TILT_ERROR**', '0°', 'Error in the camera angle'],
      ['**SEED**', '1', 'Another number: other guesses'],
    ],
    { x: 0.6, y: 3.7, w: 6.1, colW: [1.75, 1.2, 3.15], fs: 14, rowH: 0.4 },
  );
  await D.fit(s, A + 'D1_part1_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser, before a run: experiment 1 asks with which gap the two cubes come apart, with four answers, and below are four buttons to run it.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers 1 to 6 are the numbers in the panel. Choose or write the prediction before you press Run. The results are on the next slides. If students work alone, tell them to stop here first.

IN THE PROGRAM the experiments build on each other: keep GAP = 0.008 after experiment 1, TOLERANCE = 0.003 after experiment 2 and TOP = 0.006 after experiment 3. Before experiment 5, set TRIES back to 50 and SEED back to 1. Otherwise you see the effect of a bad guess and call it tilt. The panel does this by itself.

FOR 3: the camera looks from the front, so it sees many points on the front sides. With TOP = 0.006 only the highest 6 mm of each group count.

FOR 4: SEED starts the random numbers. With only one value you see one lucky or unlucky case.

FOR 6 students write code: the second step of D1.1, a plane through all points that agreed. Two lines at the end of find_table are enough, because the function plane_near in tools.py makes the plane. The README explains it.`,
  );
  D.table(
    s,
    [
      ['Experiment in the panel', 'The same in find.py', 'Your prediction'],
      ['**1  The gap**', 'GAP = 0.015, 0.008, 0.005, 0.030', 'When do the two cubes come apart?'],
      ['**2  The tolerance**', 'GAP = 0.008, TOLERANCE = 0.003, then 0.001', 'The bank card is 4 mm thick. Which one brings more things?'],
      ['**3  Where to touch**', 'GAP = 0.008, TOLERANCE = 0.003, TOP = 0.006', 'Which thing is saved by this?'],
      ['**4  Few guesses**', 'TRIES = 3, then 1, each with SEED = 1, 2, 3', 'How often does it go well?'],
      ['**5  A wrong camera angle**', 'TILT_ERROR = 0.5, 1, 2, 3', 'How many degrees can you afford?'],
      ['**6  The second step**', 'SEED = 6, then also TRIES = 200', 'The card is lost. Do more guesses help?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 4.7, 3.93], fs: 16.5, rowH: [0.46, 0.5, 0.74, 0.5, 0.74, 0.74, 0.74] },
  );
  D.txt(s, 'In the program, 2 and 3 **build on** 1, and 4, 5 and 6 begin with the settings of 3. In 6 you also write two lines of code.', { x: 0.6, y: 6.0, w: 12.1, h: 0.6, fontSize: 17 });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min), better in the week after the exercise
All runs were repeated in December 2026 in Webots R2027a.

AS DELIVERED: the cubes stand 12 mm apart, and they become one group. The arm comes down between them. The ball is touched 19 mm beside its middle, because the camera sees the front of the ball and the mean lies too far in front. The bank card is 4 mm thick, and the table swallows 10 mm.

HOW THE GAP WORKS IN THE PROGRAM: space is cut into cubes with the side GAP, and neighbouring cubes belong together, also over an edge or a corner. So two points can end up in one group if they are less than 2 × GAP apart along one axis, and up to about 3.5 × GAP across a corner. This is why the two cubes, 12 mm apart, come apart only with 10 mm or less.

GAP 5 MM is too small: the can falls into its top and its front.
TOLERANCE 1 MM is too small: the noise of the table is now "above the table" and glues the cubes together.
With other noise of the camera and other guesses, 1 mm brings between 2 and 6 things: a lottery. With 2 mm it is 6 of 7 in 199 of 200 repetitions.
THE TOP: all seven, touched 2 to 7 mm from the middle.

Ask: "Which of the three changes was the most important?" None alone. With TOP = 0.006 only, 4 of 7 arrive.`,
  );
  D.table(
    s,
    [
      ['Settings', 'Groups', 'In the box', 'Why'],
      ['As delivered: gap 15 mm, tolerance 10 mm', '5', '**3 of 7**', 'Cubes are one group, ball touched beside its middle, card lost in the table'],
      ['Gap 8 mm', '6', '**5 of 7**', 'The two cubes come apart'],
      ['Gap 5 mm', '7', '**5 of 7**', 'Now the can falls into two groups'],
      ['Gap 8 mm, tolerance 3 mm', '7', '**6 of 7**', 'The bank card appears'],
      ['Gap 8 mm, tolerance 1 mm', '6', '**4 of 7**', 'Noise of the table glues the cubes together'],
      ['8 mm, 3 mm, only the highest 6 mm', '7', '[[k|**7 of 7**]]'.replace(/\*\*/g, ''), 'Touched 2 to 7 mm from the middle'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.5, 1.05, 1.5, 5.08], fs: 16.5, rowH: [0.46, 0.76, 0.62, 0.62, 0.62, 0.62, 0.62], align: ['left', 'center', 'center', 'left'] },
  );
  D.txt(s, 'Each number is a decision about the world: how flat is the table, how wide is a gap, how high is the top?', { x: 0.6, y: 5.95, w: 12.1, h: 0.6, fontSize: 18 });

  s = D.slide(
    'Text left',
    'Every group right, every place wrong',
    [
      '**Experiment 5.** The settings of experiment 3, but the program believes a wrong angle of the camera.',
      'With SEED = 1 there are seven groups at every angle, and they look right. But at 2° only 4 of 7 things arrive, and at 3° none.',
      'At 1° the arm touches each thing 11 to 14 mm beside its middle. This is the rule of D1.4: about 1 cm for each degree.',
    ],
    `A WRONG CAMERA ANGLE (2 min)
0.5 degrees 7 of 7, 1 and 1.5 degrees 6 of 7, 2 degrees 4, 3 degrees 0. The camera hangs 70 to 80 cm away from the things. These are runs with one set of guesses (SEED = 1).

WITH 20 SETS OF GUESSES, all seven arrive in 15 runs at 0.5 degrees and in none at 1 degree. To the other side it is less strict: 15 of 20 at -1 degree, 5 or 6 things at -2, 2 things at -3. Not every one of these runs has seven groups: at 0.5, 1, 2 and 3 degrees there were only six in 5, 4, 4 and 8 of 20 runs, because the bank card was missing. This also happens with the right angle (4 of 20). It comes from the guesses for the table, see the next slide.

This is the message of D1.4: nothing on the screen looks wrong. In the panel the map shows the mistake, because it knows where the things really are: the coloured dots lie beside the grey things. A real robot has no such map.`,
  );
  lines(s, [0, 0.5, 1, 1.5, 2, 3], [['things in the box', [7, 7, 6, 6, 4, 0], 'a']], 5.7, 1.35, 7.03, 4.9, {
    title: 'Things in the box, of seven', xt: 'Error of the camera angle in degrees', xu: 0.5, xf: '0.0', x0: 0, x1: 3, lo: 0, hi: 8, unit: 2,
    alt: 'Line chart: 7 of 7 things up to half a degree, 6 at 1 and 1.5 degrees, 4 at 2 degrees, none at 3 degrees',
  });
  src(s, 'Measured in Webots R2027a, December 2026, SEED = 1', 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'One lucky run proves nothing',
    [
      '**Experiment 4.** With SEED = 1, one single guess brings all 7 things. With SEED = 2 it brings none.',
      'So we repeated it with 1,000 other sets of guesses. One guess clears the table in 36% of the runs, ten in 92%.',
      '**Experiment 6.** With 50 guesses it is only 74%. A plane that is tilted a little also collects votes of the thin bank card, and wins.',
      'The **second step** of D1.1 repairs this.',
    ],
    `LUCK (3 min)
THE CHART: the program of the exercise, repeated 1,000 times for each number of guesses with other random numbers, with the settings of experiment 3 and always the same picture. With the second step and ten guesses, 998 of 1,000 runs bring all seven. For these repetitions we calculated without the moving arm. 50 of them were also run in Webots, with the same results.

WHY ARE MORE GUESSES WORSE? The vote only counts. The card is 4 mm thick and the tolerance is 3 mm. A plane that is a little too high or tilted collects some points of the card in addition. The more guesses there are, the more surely such a plane is found. Then the card belongs to the table.

TWO REPAIRS: a least squares fit through all points that agreed (the second step of D1.1, experiment 6), or a tolerance that is not so close to the thickness of the card. With 2 mm, all 1,000 runs with 50 guesses bring seven things.

THE SOLUTION OF EXPERIMENT 6, at the end of find_table instead of "return best", with plane_near imported from tools. All points are tested, not only every 20th that voted:
    agreed = [p for p in points if abs(best(p)) < TOLERANCE]
    return plane_near(agreed)`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'only the vote', labels: ['1', '3', '10', '50', '200'], values: [36.2, 68.8, 91.6, 74.4, 58.3] }, { name: 'with the second step', labels: ['1', '3', '10', '50', '200'], values: [54.3, 86.8, 99.8, 100, 100] }], {
    x: 5.7, y: 1.35, w: 7.03, h: 4.9, barDir: 'col', barGrouping: 'clustered', chartColors: [HX.a, HX.t], barGapWidthPct: 45, ...D.chartFonts, catAxisLabelFontSize: 14, showCatAxisTitle: true,
    catAxisTitle: 'Guesses for the table', catAxisTitleFontSize: 14, catAxisTitleColor: X.G, valAxisMinVal: 0, valAxisMaxVal: 100, valAxisMajorUnit: 25, valAxisLabelFontSize: 13, showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK,
    showValue: true, dataLabelFontSize: 13, dataLabelColor: X.INK, dataLabelPosition: 'outEnd', dataLabelFormatCode: '[=100]0;0.0', showTitle: true, title: 'Runs with all seven things in the box, in percent', titleFontSize: 15, titleColor: X.INK,
    altText: 'Bar chart. Only the vote: 36 percent with 1 guess, 69 with 3, 92 with 10, 74 with 50 and 58 with 200. With the second step: 54, 87, 99.8, 100 and 100 percent', objectName: 'Luck',
  });
  src(s, 'Own calculation with the program of the exercise: 1,000 repetitions for each number', 5.7, 6.4, 7.03);
  D.deeper(s, 'D1.G1', 'From guess to plane');

  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Let four students read the sentences, and ask for one example each.

WHERE IT COMES BACK: finding the way by laying one laser picture onto the next: C4.2. The map of words and pictures: C6 and D3, where the movement of the robot is added. How a network learns: D0.

NEXT: part 2, "Where do I hold it?"`,
  );
  takeaway(
    s,
    [
      ['D1.1', 'Find the table and take it away. What remains are islands, and one distance decides what is one thing.', X.S],
      ['D1.4', 'The picture can be perfect and the hand still misses. One degree to the side is nine millimetres at half a metre.', X.A],
      ['D1.5', 'ICP finds partners, moves and repeats. It needs a good start, and it cannot know what the camera did not see.', X.T],
      ['D1.6', 'Words and pictures share one map, so a robot can find things by name. Its answer comes with a score, and it can be wrong.', X.G],
    ],
    1.12,
    1.26,
  );

  H.quiz(
    [
      {
        name: 'points and places',
        ask: [
          'A pixel is in column 400. The middle is column 320, f = 600 pixels, the distance Z is 1.2 m. How far to the right is the point?',
          '60% of all points are table. How likely is it that three random points are all from the table?',
          'Two cups become one group. Name two reasons, and what you would change.',
          'The camera is turned 2° more to the side than the program thinks. The cup is 80 cm away, in the middle of the picture. How far does the hand miss?',
          'The wrist never turns. Why do even 100 pictures of the board not show where the camera sits?',
        ],
      },
      {
        name: 'models and words',
        ask: [
          'ICP says that it is finished, but the spanner lies the wrong way round. How can the program notice this?',
          'A camera sees a can without a label. How is the can turned?',
          'A network has seen violet balls and red cups, never a violet cup. Why can it still find one?',
          'You ask for scissors. There are none, and the robot brings a fork. Whose mistake is it?',
          'The mask of a cup is a little too large. Why is the place of the cup then clearly wrong?',
        ],
      },
    ],
    [
      '(400 − 320) × 1.2 / 600 = 0.16 m.',
      '0.6 × 0.6 × 0.6 = 0.216, about 1 in 5.',
      'The step is too big, they touch, or flying points connect them: smaller step, remove lonely points, use the colour picture.',
      '800 mm × tan 2° = 28 mm.',
      'If the hand only shifts, the camera makes the same shift wherever it sits. Only turns show the difference.',
      'By the remaining distance: it is much larger than the noise. Then start from other directions.',
      'About its long axis: unknown, every turn looks the same (symmetry). Its tilt can be measured.',
      'It has learned violet and cup separately, and the common map puts both together.',
      'The program’s: it needs a line for the score. The network always gives a best answer.',
      'The extra pixels see the table far behind the cup, and these points pull the middle away.',
    ],
    `ANSWERS, with the way to them
1. The pixel is 80 columns to the right. 80/600 = 0.133 metres to the side for every metre, times 1.2 m = 0.16 m.
2. After 10 guesses the chance that at least one had three table points is 1 - 0.784 to the power of 10 = 91%.
3. Also possible: the noise is large. If the cups touch, no step is right.
4. Rule of thumb: 1 degree is about 9 mm at half a metre, so 2 degrees at 80 cm are about 2 × 9 × 1.6 = 29 mm. The thing is probably missed.
5. More pictures help only against noise. Turns about at least two different axes are needed. How the camera is TURNED can be found from shifts, where it SITS cannot.
6. In our example 7.1 mm instead of 0.8 mm.
7. Only the turn about the long axis is unknown. Place and tilt can be measured. If the can has a label, the colour picture can tell this turn too.
8. Only if the training was varied enough. With few examples it depends on luck (D1.G9).
9. A second check helps: is the thing as long and as thin as scissors?
10. In our example the mean moved by 11 mm with two pixels too many. Make the mask smaller first.`,
  );

  D.terms(
    [
      ['Point cloud', 'Many points in space, each with x, y and z. A depth camera makes one from every picture.', 'D1.1'],
      ['Voxel', 'A small cube of space, like a pixel with a third direction. Used to thin out a cloud.', 'D1.1'],
      ['RANSAC', 'Guess a shape from as few points as possible, let all points vote, repeat, keep the best.', 'D1.1'],
      ['Least squares', 'The best fit to many points: the sum of the squared distances is as small as possible.', 'D1.1'],
      ['Clustering', 'Sorting points into groups. Here: all points that you can reach in small steps.', 'D1.1'],
      ['Mask', 'The list of all pixels that belong to one thing.', 'D1.1'],
      ['Neural network', 'A calculation with many adjustable numbers. In the training, a computer finds them from examples (D0).', 'D1.1'],
      ['Outlier', 'A measurement that does not belong to the thing that you are looking for.', 'D1.1'],
      ['Score', 'A number with which a network says how well an answer fits. It is not the chance to be right.', 'D1.1'],
      ['Hand-eye calibration', 'Measuring how a camera is mounted on the hand, or how it stands beside the robot.', 'D1.4'],
      ['Pose', 'Position and turn together: six numbers for a thing in space.', 'D1.5'],
      ['ICP', 'Iterative closest point: find the nearest partner for each point, move, and repeat.', 'D1.5'],
      ['Local minimum', 'A place where every small step makes it worse. There may be deeper valleys farther away.', 'D1.5'],
      ['Symmetry', 'A thing looks the same after a turn. Then this turn cannot be measured.', 'D1.5'],
      ['Detector', 'A network that marks things in a picture and names them, each with a score.', 'D1.6'],
      ['Open vocabulary', 'The detector has no fixed list of names. It looks for the words that you type.', 'D1.6'],
      ['Embedding', 'A picture or a word as a point on a map. Similar meaning: near to each other.', 'D1.6'],
      ['Threshold', 'A line for the score. Only answers above it are accepted.', 'D1.6'],
    ],
    `WORDS OF THIS LECTURE
For readers who look something up. In class, let the students explain a word before you show the slide.

Turkish terms: nokta bulutu (point cloud), aykırı değer (outlier), en küçük kareler (least squares), kümeleme (clustering), maske (mask), sinir ağı (neural network), el-göz kalibrasyonu (hand-eye calibration), poz (pose), yerel minimum (local minimum), simetri (symmetry), eşik (threshold), gömme vektörü (embedding).`,
  );

  D.sources(
    [
      { head: 'Facts on the main slides', ids: ['fischler1981', 'ester1996', 'open3d', 'tsai1989', 'park1994', 'opencv_handeye', 'besl1992', 'chen1992', 'wen2024', 'radford2021', 'lin2014', 'ge2021', 'minderer2023', 'ravi2025', 'carion2025', 'ultralytics_license', 'robotiq_manual'] },
      { head: 'Go deeper', ids: ['hoppe1992', 'qi2017', 'qi2017b', 'arun1987', 'kabsch1976', 'horn1987', 'umeyama1991', 'rusinkiewicz2001', 'segal2009', 'censi2007', 'minderer2022', 'cheng2024', 'park2025', 'osha1910_147'] },
      { head: 'Models and pictures by others', ids: [['owlv2_card', 'words to boxes, Apache 2.0'], ['sam21_card', 'boxes to masks, Apache 2.0'], ['yolox_github', 'fixed list and its 80 names, Apache 2.0'], ['menagerie', 'UR5e arm, BSD 3-Clause'], ['material_icons', 'icons, Apache 2.0']] },
      { head: 'Programs', ids: [['todorov2012', 'MuJoCo, pictures and depth'], ['webots_github', 'exercise']] },
      { head: 'Licences read on GitHub, 26 December 2026', lines: ['NVIDIA-AI-IOT/nanoowl, mit-han-lab/efficientvit, AILab-CVC/YOLO-World, facebookresearch/sam3'] },
      { head: 'Made for this course', lines: ['All pictures, animations and charts. The breakfast table is our own model. Noise of the depth camera: 1.5 mm at 1 m. Networks tested on 26 December 2026'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or on the website of the maker.

HOW THE NUMBERS WERE MADE: D1_part1_numbers.py repeats every experiment many times and writes D1_part1_measured.json. The charts of this deck read this file. The network test is D1_part1_open_words_model.py. The runs of the exercise are in D1_part1_webots_measurements.json, its 1,000 repetitions in D1_part1_webots_luck.json.

Our program for the hand-eye calibration was compared with OpenCV 5.1.0 on five data sets: the results agree within 0.25 mm. The course environment has version 5.0.0, in which this function is missing.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  const eq = (name, x, y, w, h, fs) => {
    D.card(s, x, y, w, h);
    D.eq(s, 'D1_part1_new_' + name, x + 0.15, y, { fs, w: w - 0.3, h });
  };
  D.deepOpener(
    [
      ['D1.G1', 'How many guesses, and then the exact plane', 'What the formula forgets, the smallest eigenvalue, code'],
      ['D1.G2', 'Normals, groups and boxes', 'Which way does a surface look? Code for two steps of D1.1'],
      ['D1.G3', 'A network that reads points', 'Why the order must not matter: PointNet'],
      ['D1.G4', 'The equation AX = XB', 'First the turn, then the shift, and why two axes are needed'],
      ['D1.G5', 'How exact can a calibration be?', 'Noise, errors that stay, and a recipe for the laboratory'],
      ['D1.G6', 'One step of ICP as a formula', 'The best turn from a singular value decomposition, code'],
      ['D1.G7', 'To the surface, not to the point', 'Why points should slide, and other versions of ICP'],
      ['D1.G8', 'How sure is a pose?', 'The covariance, and what it does not see'],
      ['D1.G9', 'One map for words and pictures', 'Contrastive training, the unseen violet cup, detectors, two lines'],
      ['D1.G10', 'Open models, December 2026', 'Names, speeds, computers and licences'],
    ],
    `GO DEEPER (1 min if you show it)
Ten items for readers who want the formulas, the limits and the literature. They need vectors and matrices (A0), and D1.G9 needs the training of networks (D0).

In class you can take one item as an extra: D1.G4 for engineers, D1.G9 for computer scientists.

Every line is a link. A violet button on each slide leads back to the main slide. Part 2 of this lecture continues the numbering.`,
  );

  // ──────────────── G1
  s = D.deep(
    'D1.G1',
    'Text left',
    'What the formula forgets',
    [
      'w is the share of table points, P the wanted chance of success. The formula gives the number of guesses n.',
      'For P = 99%: n = 7 for w = 79%, 35 for 50%, 169 for 30%.',
      'It assumes that three table points always give a good plane. We checked: only 6 of 10 do. If the points lie close together, the noise tilts the plane.',
      'Replace w³ by 0.6·w³. For w = 50% this gives 60 guesses, close to what we counted.',
    ],
    `THE NUMBER OF GUESSES
Derivation: one guess is good with chance w³. All n guesses are bad with (1 - w³)^n. This must be smaller than 1 - P. The logarithm gives the formula.

COUNTED: 20,000 guesses for each w, then 5,000 searches for every n. A guess is good if at least 90% of the true table points lie within 6 mm of its plane. Of the guesses with three table points, 64%, 65% and 60% were good for w = 79%, 50% and 30%.

n = log(0.01) / log(1 - 0.6 · 0.125) = 59.1, so 60 guesses. In the experiment, 50 guesses failed in 1.1% of the searches.

The share 0.6 depends on the noise, on the tolerance and on the size of the table. Measure it for your own camera.

FEWER POINTS PER GUESS HELP MOST: if the direction of the plane is known, one point is enough, and w³ becomes w. C3.G6 uses the same formula for the pose of a camera.`,
  );
  {
    const n = [1, 3, 5, 10, 15, 20, 30, 50, 100], q = M.ransac['0.5'];
    lines(s, n, [['counted', n.map((k) => f1(q['fail_' + k])), 'a'], ['formula', n.map((k) => f1(q['formula_fail_' + k])), 's']], 5.7, 1.35, 7.03, 4.0, {
      title: 'Failed searches in percent, table fills 50% of the cloud', xt: 'Number of guesses', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 100, unit: 25,
      alt: 'Line chart: the counted share of failures lies above the formula, for example 28 percent instead of 13 with 15 guesses',
    });
  }
  eq('tries', 5.7, 5.5, 7.03, 1.05, 22);
  src(s, cites('fischler1981') + '. Own simulation', 5.7, 6.65, 5);

  s = D.deep(
    'D1.G1',
    'Text left',
    'The exact plane: the smallest eigenvalue',
    [
      'After the vote, we fit a plane to all points that agreed with the best guess (its **inliers**), by least squares.',
      'The best plane goes through the middle p̄ of the points. This follows from setting the derivative with respect to d to zero.',
      'S collects how far the points spread in each direction. In a table they spread along two directions, and hardly in the third.',
      'The normal n is the eigenvector of S with the **smallest** eigenvalue. The eigenvalue is the sum of the squared distances.',
    ],
    `LEAST SQUARES FOR A PLANE
Minimise the sum of (n·pᵢ - d)² with |n| = 1.
Derivative with respect to d: d = n · mean(p). Put this in: the sum becomes nᵀ S n, with S as on the slide. With the condition |n| = 1 (Lagrange), the solution fulfils S n = λ n, and the value of the sum is λ. So take the smallest λ.

This measures the distance at a right angle to the plane. The fit z = ax + by + c measures the distance along z and fails for walls.

RESULT on our table, 300 searches with 50 guesses: worst error at the four corners 3.7 mm for the best guess (9 of 10 below 5.2 mm), and 0.24 mm after this step (9 of 10 below 0.33 mm).

WHY SO GOOD? About 142,000 inliers. Their noise is averaged. In a real camera, errors of the lens remain, which are the same in each picture (A3.3).`,
  );
  eq('height', 5.7, 1.35, 7.03, 0.95, 24);
  eq('refit', 5.7, 2.42, 7.03, 1.25, 24);
  eq('scatter', 5.7, 3.8, 7.03, 1.25, 19);
  [['3.7 mm', 'best guess', X.A], ['0.24 mm', 'after least squares', X.OK]].forEach((r, i) => big(s, 5.7 + i * 3.6, 5.2, 3.43, r[0], r[1], r[2], 1.25));
  src(s, 'Own simulation, typical error at the corners of the table', 5.7, 6.55, 7.03);

  s = D.deep(
    'D1.G1',
    'Text right',
    'Guess, vote, refine: the program',
    [
      'The number of guesses is not fixed. Each time a better plane is found, w is known better, and the formula gives a new n.',
      '- **0.6** corrects the formula',
      '- **most** stops the search when there is no plane',
      '- the last lines are the exact fit. n looks up, d and the inliers are calculated again',
      'For a table, test the result: is the third number of n close to 1? The front of a box is a plane too.',
    ],
    `THE PROGRAM
Tested with our breakfast cloud (179,873 points): the found plane is less than 0.4 mm wrong at the corners in each of 20 runs, after 20 guesses.

Tested at its limits: with 3 points it returns their plane. If all points lie on one line, no guess is valid and the program stops with an error message. It does not return a wrong plane in silence.

SPEED: each guess looks at all points. In practice one counts on a sample of some thousand points, as the exercise does with points[::20].

OTHER RULES FOR THE VOTE exist: a point close to the plane can count more than a point at the edge of the tolerance.`,
  );
  D.code(
    s,
    `import numpy as np

def find_plane(P, tol=0.006, sure=0.999, most=2000):
    rng = np.random.default_rng()
    best, count, need = None, 0, most
    for n in range(1, most + 1):
        a, b, c = P[rng.integers(len(P), size=3)]
        v = np.cross(b - a, c - a)
        if np.linalg.norm(v) < 1e-9: continue   # a line
        v = v / np.linalg.norm(v)
        ok = np.abs((P - a) @ v) < tol
        if ok.sum() > count:
            best, count = ok, ok.sum()
            good = 0.6 * (count / len(P))**3
            need = np.log(1 - sure) / np.log(1 - good)
        if n >= need: break
    if best is None: raise ValueError("no plane found")
    Q, m = P[best], P[best].mean(0)
    v = np.linalg.eigh((Q - m).T @ (Q - m))[1][:, 0]
    v = v if v[2] > 0 else -v            # upwards
    d = v @ m
    return v, d, np.abs(P @ v - d) < tol`,
    0.6, 1.25, 7.1, 5.55, 14,
  );

  // ──────────────── G2
  s = D.deep(
    'D1.G2',
    'Text left',
    'Which way does a surface look?',
    [
      'The **normal** is the direction in which a surface looks. Fit a small plane to the nearest neighbours of a point (D1.G1). Its n is the normal.',
      'The sign is free. Turn n so that it points to the camera.',
      '**How many neighbours?** With 10, the normals of our flat table are typically 12° wrong. With 40 it is 3°, with 160 only 0.7°.',
      'But many neighbours reach around edges, and round the corners.',
    ],
    `NORMALS
The colours show the direction: blue looks up, purple to the camera, red to the right.

THE NUMBERS are typical errors on the table of our cloud, whose true normal is known: 10 neighbours 11.7 degrees (9 of 10 below 27), 40 neighbours 2.8 (5.4), 160 neighbours 0.7 (1.5). The points are 1 to 2 mm apart and the noise is about 1.5 mm. So a patch of 10 points is as thick as it is wide.

WHAT NORMALS ARE GOOD FOR: ICP with surfaces (D1.G7), two flat sides of a box that touch at an edge, a place for a suction cup, a grasp with two opposite sides (part 2).

GROUPING WITH NORMALS: let a group grow only while the direction changes slowly. Then two boxes that touch each other can come apart at the edge. On round things it needs a softer rule.`,
  );
  await fig(s, A + 'D1_part1_G2_normals.jpg', 'The breakfast cloud, coloured by the direction of the surface: the table looks up, the front of the cereal box looks to the camera', {
    key: 'Few neighbours: noisy. Many neighbours: edges are lost.',
    src: 'Method: ' + cites('hoppe1992') + '. Own simulation',
  });

  s = D.deep(
    'D1.G2',
    'Text right',
    'Normals and groups in a few lines',
    [
      'Comparing all pairs of 13,000 points would need 90 million distances. A **k-d tree** sorts the points in space first, so that neighbours are found quickly.',
      '**groups:** each pair that is closer than the step becomes a line in a graph. The connected parts are the groups.',
      'DBSCAN adds one rule: a point needs enough neighbours to pass the group on. Then a thin bridge of flying points does not connect two things.',
    ],
    `THE PROGRAM
Tested with our breakfast cloud (4 mm voxels): seven groups with a step of 9 mm and the size limit, six with 70 mm. The normals of the table are 3 degrees wrong in the typical case.

LIMITS: normals needs at least k points. groups with a very large step makes very many pairs, and the memory is full. Thin out first.

eigh returns the eigenvalues in rising order, so column 0 belongs to the smallest one.

The search for groups needs one number, the step. The right value depends on the distance between the points, and this grows with the distance to the camera: 1.5 mm at 90 cm with our camera, twice as much at 1.8 m. So either thin out with voxels first, or let the step grow with Z.`,
  );
  D.code(
    s,
    `import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix, csgraph

def normals(P, camera, k=40):
    near = cKDTree(P).query(P, k)[1]     # N x k
    Q = P[near] - P[near].mean(1, keepdims=True)
    S = Q.transpose(0, 2, 1) @ Q         # N x 3 x 3
    n = np.linalg.eigh(S)[1][:, :, 0]
    away = ((camera - P) * n).sum(1) < 0
    n[away] *= -1
    return n

def groups(P, step, smallest=60):
    tree = cKDTree(P)
    pair = tree.query_pairs(step, output_type="ndarray")
    one = np.ones(len(pair))
    graph = coo_matrix((one, pair.T), (len(P), len(P)))
    part = csgraph.connected_components(graph)[1]
    size = np.bincount(part)
    return [np.flatnonzero(part == g)
            for g in np.flatnonzero(size >= smallest)]`,
    0.6, 1.25, 7.1, 5.55, 14,
  );

  s = D.deep(
    'D1.G2',
    'Text top',
    'How good is a box from one view?',
    ['Direction of the box: look from above, take the eigenvector of the points with the **largest** eigenvalue. Then measure length, width and height along these directions. On 100 random tables:'],
    `BOXES, MEASURED
Errors in millimetres on random tables with visible things (at least 1,200 points). Each box gets exactly the points of its thing, as the simulator knows them. Typical = middle value of 70 to 100 cases, with the sign: plus means too large. The last column is the largest error that occurred.

THE CEREAL BOX: the camera sees the front and one short side. The eigenvector is turned a little towards the diagonal, so the box becomes too large. The smallest rectangle around the points is better for things with corners.

THE ORANGE: only the front half is seen. The width is about 20 mm too small. If the height is known, one can assume that a round thing is as wide as it is high.

THE CUP: the length is typically 15 mm too small, because a part of the handle or the far side is hidden. In 15 of 93 cases the handle was not seen at all: then the length is 41 to 44 mm too small. The largest error of the width, 42 mm, comes from a table on which another thing covers half of the cup.

THE HEIGHT is good for all of them, because the camera looks from above and the table is known.

FOR A GRIPPER the width across the fingers is the important number. Add some millimetres on each side, and close until the fingers feel the thing.`,
  );
  {
    const r = M.boxes.random, sg = (v) => (Math.abs(v) < 0.5 ? '0' : (v > 0 ? '+' : '−') + Math.abs(v).toFixed(0));
    D.table(
      s,
      [
        ['Thing: length × width × height', 'Typical error in mm (length / width / height)', 'Largest error'],
        ...[['cereal', 'Cereal box, 160 × 56 × 250'], ['can', 'Can, 67 × 67 × 120'], ['orange', 'Orange, 72 × 72 × 72'], ['mug', 'Red cup with handle, 121 × 80 × 90']].map(([k, n]) => [n, r[k].median.slice(0, 3).map(sg).join('  /  '), String(Math.round(Math.max(...r[k].worst.slice(0, 3)))) + ' mm']),
      ],
      { x: 0.6, y: 2.65, w: 12.13, colW: [4.9, 5.1, 2.13], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6], align: ['left', 'center', 'center'] },
    );
  }
  D.txt(s, 'The **height** can be trusted. Length and width depend on the side that the camera sees.', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 19 });
  src(s, 'Own simulation: 70 to 100 visible cases for each thing');

  // ──────────────── G3
  s = D.deep(
    'D1.G3',
    'Text left',
    'The order of the points must not matter',
    [
      'A cloud is a list, but its order means nothing. If two rows change places, it is still the same cup.',
      '**PointNet** (2017) works in three steps:',
      '**1** The same small network h describes each point with many numbers.',
      '**2** Of each column, only the **largest** number is kept.',
      '**3** A second network g gives the answer.',
      'Change the order of the rows: the largest numbers stay the same. Point 1 has none of them, so without it the answer is the same too.',
    ],
    `POINTNET (Qi and others 2017)
Before it, point clouds were turned into pictures or into voxel grids. PointNet reads the list directly.

WHY THE MAXIMUM? It does not depend on the order. Sum and mean have the same property. In the experiments of the paper the maximum worked best.

A CONSEQUENCE: only the points that win in some column have an influence, the "critical points". They look like a skeleton of the thing. If other points are missing, the answer stays exactly the same. In the table, point 1 wins in no column: without it the result is the same.

FOR A MASK (which point belongs to the cup?) the description of the whole cloud is attached to each point again, and a third network decides point by point.

The numbers in the table are an example, not from a trained network. The real network has 1,024 columns.`,
  );
  D.table(
    s,
    [
      ['', 'flat?', 'round?', 'edge?'],
      ['point 1', '0.1', '0.8', '0.2'],
      ['point 2', { t: '**0.7**', color: X.A }, '0.1', '0.3'],
      ['point 3', '0.2', { t: '**0.9**', color: X.A }, { t: '**0.6**', color: X.A }],
      [{ t: '**largest**', fill: 'FCE9E3' }, { t: '**0.7**', fill: 'FCE9E3' }, { t: '**0.9**', fill: 'FCE9E3' }, { t: '**0.6**', fill: 'FCE9E3' }],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.93, 1.7, 1.7, 1.7], fs: 18, rowH: [0.55, 0.55, 0.55, 0.55, 0.6], align: ['left', 'center', 'center', 'center'] },
  );
  D.txt(s, 'An example with invented numbers. A real network has 1,024 columns, and they have no names.', { x: 5.7, y: 4.3, w: 7.03, h: 0.6, fontSize: 15, color: X.G });
  eq('pointnet', 5.7, 5.05, 7.03, 1.4, 28);
  src(s, cites('qi2017'), 5.7, 6.6, 7.03);

  s = D.deep(
    'D1.G3',
    'Text top',
    'Picture or points: what should the network read?',
    ['PointNet looks at all points at once and sees no small details. **PointNet++** repeats it: small groups first, then groups of groups, as a picture network does with patches.'],
    `WHAT TO READ
POINTNET++ (Qi and others 2017): choose centres that are far apart, collect the neighbours within a radius, run a small PointNet on each group, and repeat with the results. Because the density changes with the distance, several radii are used.

FOR A TABLE WITH THINGS, the mask from the colour picture is the usual way: the large networks for pictures were trained with far more data, and the depth camera gives the points of the mask at once.

POINTS ARE BETTER when there is no colour picture (LiDAR), when the light is bad, when things have no texture, or when the shape itself is the question: where can I hold it? Part 2 of this lecture has a network that reads points and answers with grasps.

FROM THE SIMULATION TO THE REAL WORLD: depth pictures from a simulator resemble real ones more than colour pictures do. So networks that read points can often be trained in simulation (C2.5).`,
  );
  D.table(
    s,
    [
      ['Input', 'Good', 'Bad'],
      ['**Colour picture**, then depth', 'Very large networks, names and words, things may touch', 'Needs light. Printed cups are cups'],
      ['**Points** (PointNet, PointNet++)', 'Shape, works in the dark, can learn from simulation', 'Holes and glass, fewer labelled examples'],
      ['**Voxels**', 'A regular grid, neighbours are known', 'Small cubes need much memory'],
    ],
    { x: 0.6, y: 2.75, w: 12.13, colW: [3.7, 4.6, 3.83], fs: 17, rowH: [0.48, 0.85, 0.85, 0.85] },
  );
  src(s, 'PointNet: ' + cites('qi2017') + '. PointNet++: ' + cites('qi2017b'));

  // ──────────────── G4
  s = D.deep(
    'D1.G4',
    'Text left',
    'From many chains to AX = XB',
    [
      'The place of the board is unknown, but it is the same for the pictures i and j. So the two chains are equal, and the board disappears.',
      'Bring the known matrices of the arm to the left, those of the camera to the right.',
      '[[k|A]] is the movement of the hand between the two pictures, [[s|B]] the movement of the camera.',
      'Read: “first move the hand, then go to the camera” is the same as “first go to the camera, then move the camera”.',
    ],
    `THE EQUATION
Hᵢ is the hand seen from the base (from the joint angles). X is the camera seen from the hand. Cᵢ is the board seen from the camera.

Multiply Hᵢ X Cᵢ = Hⱼ X Cⱼ from the left with Hⱼ⁻¹ and from the right with Cᵢ⁻¹. A2.G3 has shown the same equation in the lecture about frames.

n pictures give n(n - 1)/2 pairs. They are not independent, but using all of them averages the noise better.

A HAS THE SAME ANGLE AS B: from A = X B X⁻¹ follows that both turn by the same angle, if there is no noise. This gives a quick check of the data. It is a warning and not a proof, because noise makes small differences too. In our simulation with 12 pictures and correct pairs, the largest of the 66 differences was typically 0.25 degrees and at most 0.5 (200 data sets). With two pictures exchanged it was typically 39 degrees, and at least 5. So find out first how large the differences are with your own noise. If one is much larger, look for the reason: a picture and a pose of the arm that do not belong together, a wrong unit, or an arm that was still moving.

THE SECOND CASE, camera beside the robot, board in the hand: same form, other matrices (last slide of this item).`,
  );
  eq('two', 5.7, 1.4, 7.03, 1.2, 30);
  eq('axxb', 5.7, 2.8, 7.03, 2.0, 30);
  D.card(s, 5.7, 5.0, 7.03, 1.4);
  D.txt(s, '**A quick check:** without noise, A and B turn by the same angle. A difference far above your noise is a warning: do picture and arm pose belong together?', { x: 5.95, y: 5.0, w: 6.55, h: 1.4, fontSize: 17, valign: 'middle' });
  src(s, cites('tsai1989', 'park1994'), 5.7, 6.55, 7.03);

  s = D.deep(
    'D1.G4',
    'Text left',
    'First the turn, then the shift',
    [
      'A turn can be written as one arrow: its direction is the axis, its length is the angle (A2.G2). α belongs to A, β to B.',
      '**The turn** of X must bring each arrow β onto its arrow α. This is the same problem as in ICP, and it has the same solution (D1.G6).',
      '**The shift.** Now only the shift of X is unknown. Each pair gives three linear equations.',
      'Write all of them below each other and solve by least squares.',
    ],
    `THE METHOD OF PARK AND MARTIN (1994)
THE TURN: the rotation part of AX = XB is R_A R_X = R_X R_B. With the turn vectors α = log(R_A), β = log(R_B) this is α = R_X β. Collect W = Σ β αᵀ, decompose W = U Σ Vᵀ, and R_X = V diag(1, 1, det(V Uᵀ)) Uᵀ.

THE SHIFT: from the translation part R_A t_X + t_A = R_X t_B + t_X.

ONE WEAKNESS: an error in the turn goes into the shift. Other methods solve both together, for example with dual quaternions. After any of them, one can improve the result by minimising the distance in pixels between seen and calculated corners.

Tsai and Lenz (1989) used the same two steps with another description of the turn. They also gave rules for good data: large angles between the axes, large turns, short distance to the board.`,
  );
  eq('rot', 5.7, 1.4, 7.03, 1.35, 25);
  eq('trans', 5.7, 2.95, 7.03, 1.35, 26);
  rows(s, [['2 pairs', 'are the minimum, with axes that are not parallel', X.A], ['12 pictures', 'give 66 pairs, so 198 equations for the shift', X.S]], 5.7, 4.55, 7.03, 0.85, 0.15, 1.75, { f1: 18, f2: 16 });
  src(s, cites('park1994', 'tsai1989'), 5.7, 6.55, 7.03);

  s = D.deep(
    'D1.G4',
    'Text left',
    'Why one axis is not enough',
    [
      'Along the axis of a turn nothing moves. In this direction the matrix in front of the unknown shift is **zero**, and the shift can take any value.',
      'In the picture: a camera high on the hand and one low on the hand draw the same circle. A tilt about a second axis shows the difference.',
      'A good program checks the **smallest singular value** of the stacked matrix. Near zero means: not enough different turns.',
    ],
    `THE WARNING THAT IS OFTEN MISSING
Left: only turns about the upright axis. Right: a tilt about a lying axis. Then the way of the camera depends on its height on the hand.

THE NUMBERS are middle values of 200 simulations with 12 pictures each, divided by the square root of the number of pairs. All three singular values:
only shifts 0.0007, 0.0006, 0.0005 (only noise)
one axis 0.91, 0.91, 0.0005 (one direction is missing)
many axes 0.81, 0.76, 0.52

The noise of the arm, 0.02 degrees, makes the zero a small number. So the program finds a solution. It is noise divided by nearly zero: 52 metres with only shifts, 20 metres along the axis with one axis.

With one axis, sideways the error was 23 mm, also bad. Our method takes the turn of X only from the arrows, and a turn about its own axis does not change an arrow. So the turn of X about this axis is lost, and the error goes into the shift. Methods that use the shifts of the hand as well can find this turn. The height along the axis remains unknown for every method.

WITH ONLY SHIFTS the equation becomes t_A = R_X t_B. This is again the problem of D1.G6, now with the arrows of the shifts. If they point in different directions, it gives the turn: 0.4 degrees wrong in the typical case with 12 pictures. The program on the next slide does not do this. It takes the turn from the turn arrows, which are only noise here, and its turn was typically 126 degrees wrong. The shift of X falls out of the equation completely.`,
  );
  await fig(s, A + 'D1_part1_G4_axes.png', 'Left: with a turn about the upright axis a high and a low camera move on the same circle. Right: with a tilt they move differently', { src: 'Own drawing. Numbers: own simulation, 200 repetitions' });
  D.table(
    s,
    [['Smallest singular value', 'shifts', 'one axis', 'many axes'], ['typical, 12 pictures', '0.0005', '0.0005', { t: '**0.52**', color: X.OK }]],
    { x: 5.7, y: 4.75, w: 7.03, colW: [2.8, 1.35, 1.4, 1.48], fs: 16, rowH: [0.5, 0.6], align: ['left', 'center', 'center', 'center'] },
  );

  s = D.deep(
    'D1.G4',
    'Text right',
    'The program, and the camera beside the robot',
    [
      'H: poses of the hand from the arm. C: poses of the board from the pictures.',
      'The program returns X and the warning number.',
      '**Camera on the hand:** give it H and C as they are.',
      '**Camera beside the robot, board in the hand:** give it the **inverse** of each H. Then X is the camera seen from the base.',
      'OpenCV 5.1 has the same method: calibrateHandEye with CALIB_HAND_EYE_PARK.',
    ],
    `THE PROGRAM
Tested with 12 simulated pictures: error of the mounting 0.6 mm and 0.09 degrees in the typical case, the same as OpenCV 5.1.0 within 0.25 mm on five data sets. (Version 5.0.0 does not contain this function.) With data without noise the error is zero up to rounding.

At its limits: with one picture there is no pair, and the program stops with an error. With shifts only, the warning number is 0.0005. Reject the result below about 0.05.

A TURN OF 180 DEGREES between two pictures is a problem: the arrow can point both ways. Leave such pairs out.

CAMERA BESIDE THE ROBOT: the board is fixed on the hand, with the arm down on a support, power disconnected, checked (D1.G5). Its mounting there is unknown but constant. Hᵢ⁻¹ X Cᵢ is the same for all i, where X is now the camera seen from the base. This is the old equation with H replaced by its inverse.

THE FORMAT IN OPENCV, camera on the hand: it wants gripper2base and target2cam, so exactly H and C, and it returns cam2gripper, our X. For a camera beside the robot, give it base2gripper (the inverse of H) in the place of gripper2base. The result is then cam2base. Many wrong results come from mixing these two cases.`,
  );
  D.code(
    s,
    `import numpy as np
from scipy.spatial.transform import Rotation as Rot
inv = np.linalg.inv
arrow = lambda T: Rot.from_matrix(T[:3, :3]).as_rotvec()

def hand_eye(H, C):               # 4 x 4 matrices
    AB = [(inv(H[j]) @ H[i], C[j] @ inv(C[i]))
          for i in range(len(H)) for j in range(i)]
    if len(AB) < 2:
        raise ValueError("at least 3 pictures")
    W = sum(np.outer(arrow(B), arrow(A)) for A, B in AB)
    U, _, Vt = np.linalg.svd(W)
    D = np.diag([1, 1, np.linalg.det(Vt.T @ U.T)])
    R = Vt.T @ D @ U.T
    L = np.vstack([A[:3, :3] - np.eye(3) for A, B in AB])
    r = [R @ B[:3, 3] - A[:3, 3] for A, B in AB]
    t = np.linalg.lstsq(L, np.hstack(r), rcond=None)[0]
    X = np.eye(4)
    X[:3, :3], X[:3, 3] = R, t
    smallest = np.linalg.svd(L, compute_uv=False)[-1]
    return X, smallest / np.sqrt(len(AB))`,
    0.6, 1.3, 7.1, 5.35, 14,
  );
  src(s, cites('opencv_handeye'));

  // ──────────────── G5
  s = D.deep(
    'D1.G5',
    'Text left',
    'Errors that no number of pictures removes',
    [
      'One wrong thing in each row, 40 pictures. The noise alone leaves 0.3 mm.',
      'A board that is 1% too large, or a focal length that is 1% wrong, changes each measured distance by about 1%. At 36 cm this is 3.6 mm.',
      'A joint that reads 0.2° wrong turns the arm behind it.',
      'All three give a **steady** error, and the calculation shows no warning. Only a test with new places finds it.',
    ],
    `ERRORS THAT STAY
Typical values of 60 repetitions each. The same views as before: distance to the board 30 to 42 cm, tilt up to 35 degrees.

With 5, 10, 20 and 40 pictures, in millimetres:
only noise 0.92, 0.58, 0.41, 0.29
board printed 1% too large 3.5, 3.6, 3.5, 3.6
focal length 1% wrong 4.2, 4.2, 4.1, 4.2
one joint (the elbow) reads 0.2 degrees wrong 1.1, 0.88, 0.78, 0.72

THE TURN OF THE MOUNTING stays good in all cases, 0.04 degrees with 40 pictures. Only the shift is wrong. With the wrong focal length, the wrong shift even hides the error at the distance of the calibration, about 36 cm. Nearer and farther it shows. So test at more than one distance.

WHERE THE LIMIT IS: the noise falls with the square root of the number of pictures. The steady errors do not fall. From some number of pictures on, only the steady part is left. More pictures then make the result only more PRECISE, not right on average (A3.5 shows the difference with targets).

A WAY OUT for the focal length and the joints: let the calculation correct them together with X. This is the least squares problem of A3.G15, with more unknowns and with the corners in pixels as measurements. Then many different views are even more important, because more unknowns have to be separated.`,
  );
  {
    const nm = [['noise only', 'only noise'], ['board printed 1% too large', 'board 1% too large'], ['focal length 1% wrong', 'focal length 1% wrong'], ['one joint reads 0.2 degrees wrong', 'one joint 0.2° wrong']];
    D.table(
      s,
      [['Error in mm', '5 pictures', '40 pictures'], ...nm.map(([k, n]) => [n, M.hesys[k]['5'][0].toFixed(1), { t: '**' + M.hesys[k]['40'][0].toFixed(1) + '**', color: k === 'noise only' ? X.OK : X.A }])],
      { x: 5.7, y: 1.4, w: 7.03, colW: [3.43, 1.8, 1.8], fs: 18, rowH: [0.55, 0.7, 0.7, 0.7, 0.7], align: ['left', 'center', 'center'] },
    );
  }
  D.card(s, 5.7, 5.0, 7.03, 1.35);
  D.txt(s, 'More pictures make the result more **repeatable**. They do not make it **correct**.', { x: 5.95, y: 5.0, w: 6.55, h: 1.35, fontSize: 19, valign: 'middle' });
  src(s, 'Own simulation: 60 repetitions each', 5.7, 6.5, 7.03);

  s = D.deep(
    'D1.G5',
    'Text top',
    'A recipe for the laboratory',
    ['The numbers come from our simulation and from the rules of Tsai and Lenz.'],
    `THE RECIPE
SAFETY FIRST. Before a person fixes or touches the camera, the board on the hand or a cable: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).
Then the arm moves by itself between the poses. Run the program once slowly with a hand at the emergency stop, keep people out of the reach, and look at the cable of the camera: a turn of the wrist can wind it up.

1 BOARD: 9 by 6 inner corners, squares of 20 to 30 mm. Measure over ten squares with a caliper or a steel ruler.
2 VIEWS: the board should fill a third to a half of the picture, also in the corners of the picture.
3 STANDSTILL: wait until the arm does not shake any more, then take the picture. Otherwise the pose of the arm and the picture belong to different moments (A3.G17: how late is one of them?).
4 CALCULATE, then look at the warning number (D1.G4) and at the error in pixels.
5 TEST at new places, also near the edge of the working area. Compare the error with what your job allows.

IF THE TEST FAILS: the error grows with the distance: a turn, or the focal length. The error is the same everywhere: the shift, or the tip of the pointing tool. The error changes with the pose of the arm: the joints.`,
  );
  rows(
    s,
    [
      ['1  Board', 'Stiff and flat. Measure ten squares and use the measured size.', X.S],
      ['2  Views', '15 to 20 pictures. Tilt to different sides, up to 35°, and turn the wrist too.', X.S],
      ['3  Stand still', 'Wait until the arm is quiet. Then take picture and joint angles together.', X.S],
      ['4  Calculate', 'Look at the warning number (D1.G4) and at the error in pixels.', X.T],
      ['5  Test', 'Stop 5 cm above five new places and look. Then touch them slowly.', X.A],
    ],
    0.6, 2.05, 12.13, 0.7, 0.08, 2.6, { f1: 18, f2: 17 },
  );
  D.card(s, 0.6, 5.98, 12.13, 0.66, { fill: 'FCE9E3' });
  D.txt(s, '**Safety:** before you touch the camera: arm down on a support, power disconnected, checked. An emergency stop is not enough. Then: move slowly, no person in reach, one hand at the emergency stop.', { x: 0.85, y: 5.98, w: 11.7, h: 0.66, fontSize: 15.5, valign: 'middle' });
  src(s, 'Rules for the views: ' + cites('tsai1989') + '. Safe repair: ' + cites('osha1910_147'));

  // ──────────────── G6
  s = D.deep(
    'D1.G6',
    'Text left',
    'The best move for known partners',
    [
      '[[s|p]] is a measured point, [[t|q]] its partner on the model. We look for the turn [[a|R]] and the shift [[a|t]] with the smallest sum of squared distances.',
      '**The shift:** the best move brings the middle of all p onto the middle of all q. So subtract both middles first.',
      '**The turn:** what remains is to make the sum of q · R p as large as possible.',
      'W collects, for all pairs, which direction of p goes with which direction of q.',
    ],
    `DERIVATION
Derivative with respect to t: t = q̄ - R p̄. Put it in, and write p' = p - p̄, q' = q - q̄.

|R p' - q'|² = |p'|² + |q'|² - 2 q'·R p'. The first two do not depend on R. So maximise Σ q'·R p' = trace(R W) with W = Σ p' q'ᵀ.

With W = U Σ Vᵀ: trace(R U Σ Vᵀ) = trace(Vᵀ R U Σ). Z = Vᵀ R U is a rotation or a mirror. Its diagonal entries are at most 1, so the sum is largest for Z = I, and R = V Uᵀ. This is allowed if V Uᵀ is a rotation.

THE MIRROR: if det(V Uᵀ) = -1, then V Uᵀ itself is a mirror image. No robot can turn a left hand into a right hand, so Z = I is not allowed. The best allowed choice gives up as little as possible: the entry of the smallest singular value becomes -1, Z = diag(1, 1, -1). Both cases together: R = V diag(1, 1, det(V Uᵀ)) Uᵀ, the last formula on the slide.

HISTORY: found several times independently: Kabsch 1976 for molecules, Arun, Huang and Blostein 1987 and Horn 1987 for computer vision. Umeyama 1991 gave the complete case with the determinant.`,
  );
  eq('icp', 5.7, 1.35, 7.03, 1.2, 25);
  eq('svd', 5.7, 2.65, 7.03, 1.1, 20);
  eq('best', 5.7, 3.85, 7.03, 1.35, 18);
  D.card(s, 5.7, 5.3, 7.03, 1.15);
  D.txt(s, ['**Read W = U Σ Vᵀ as:** turn, stretch, turn.', 'Throw the stretch away, keep the two turns. The determinant prevents a mirror image.'], { x: 5.95, y: 5.3, w: 6.55, h: 1.15, fontSize: 16.5, valign: 'middle', paraSpaceAfter: 3 });
  src(s, cites('arun1987', 'kabsch1976', 'horn1987', 'umeyama1991'), 5.7, 6.6, 7.03);

  s = D.deep(
    'D1.G6',
    'Text right',
    'ICP in twenty lines',
    [
      'The matrix D prevents a **mirror image**. Without it, a flat or noisy cloud can give one.',
      'What never grows is the mean of the **squared** distances. When it stops falling, the program is finished. It returns its root: compare it with the noise.',
      '**At least three pairs** are needed, not on one line. So three pairs can also be a guess for RANSAC, and this gives a start for ICP.',
      'The same formula finds the turn in the hand-eye calibration (D1.G4).',
    ],
    `THE PROGRAM
The distance is measured once more after the last move, so the returned number belongs to the returned R and t.

Tested with 600 of 3,000 random points in a box of 10 × 6 × 3 cm, turned by 20 degrees and shifted by 1 cm: they come back with an error at the level of rounding. This is no rule. ICP can stop with wrong partners, also without noise and with the same points in both clouds: with 12 random points in a cube of 2 cm and the same turn and shift, it came back exactly in 155 of 200 tests. Only best_move is exact every time, if the partners are right and the points are not on one line. With points on a plane, and without D, about 4 of 10 results are mirror images. With D none.

At its limits: fewer than three points raise an error. Points on one line give an answer, but the turn about this line is free, and the program does not say so. D1.G8 shows how to notice it.

PARTNERS THAT ARE TOO FAR AWAY: in practice, pairs with a distance above a limit are left out, because a part of the measured cloud may not belong to the model at all. Reduce this limit from round to round.

THE MODEL needs enough points: if they are 2 mm apart, the partner is up to 1 mm beside the true place.

SPEED: finding the partners is the slow part. The k-d tree is built once.`,
  );
  D.code(
    s,
    `import numpy as np
from scipy.spatial import cKDTree

def best_move(P, Q):             # P[i] goes to Q[i]
    if len(P) < 3:
        raise ValueError("at least three pairs")
    p, q = P.mean(0), Q.mean(0)
    U, _, Vt = np.linalg.svd((P - p).T @ (Q - q))
    D = np.diag([1, 1, np.linalg.det(Vt.T @ U.T)])
    R = Vt.T @ D @ U.T
    return R, q - R @ p

def icp(points, model, R, t, rounds=60):  # in metres
    tree, before = cKDTree(model), np.inf
    for k in range(rounds + 1):
        dist, i = tree.query(points @ R.T + t)
        now = (dist**2).mean()       # this never grows
        if k == rounds or before - now < 1e-12:
            break
        before = now
        R, t = best_move(points, model[i])
    return R, t, np.sqrt(now)        # fits this R and t`,
    0.6, 1.3, 7.1, 5.35, 14,
  );
  src(s, cites('besl1992', 'umeyama1991'));

  // ──────────────── G7
  s = D.deep(
    'D1.G7',
    'Text left',
    'Let the points slide',
    [
      'The simple version pulls each point to one partner. On a smooth surface this holds the points back.',
      'Better: measure only the distance **to the surface**, along its normal [[t|n]]. A point may slide along the surface for free.',
      'For small turns, R p ≈ p + ω × p. Then each pair gives **one linear equation** for six unknowns: the turn ω and the shift t.',
      'Solve by least squares, move, and look for new partners.',
    ],
    `POINT TO PLANE (Chen and Medioni 1992)
From (p + ω × p + t - q) · n = 0 and (ω × p) · n = ω · (p × n) follows the equation on the slide.

THE CHART: the cup in space, 100 runs. The start was turned by 15 degrees and 15 mm beside the true place. The value is the mean distance of the model from its TRUE place, not from the nearest points. Typical values: 16.7 mm at the start. To the surface: 5.6 after one round, 4.1 after two. To the point: 5.0 after ten rounds.

BOTH STOP AT ABOUT 4 MM. This is a neighbouring valley: the cup is a little tilted, and its wall is only some millimetres thick, so inner points find partners on the outer side. The remaining distance (root of the mean squared distance) is 1.2 mm instead of 0.7. From this start, 40 to 50 of 100 runs of the better version end in the right valley, 15 to 20 of the simple one.

IN OPEN3D: TransformationEstimationPointToPlane().

A LIMIT: on a single flat wall the six equations do not fix everything. The cloud can slide along the wall for ever (D1.G8).`,
  );
  {
    const n = [...Array(21).keys()];
    lines(s, n, [['to the nearest point', M.icp3.course.point.slice(0, 21).map(f1), 'a'], ['to the surface', M.icp3.course.plane.slice(0, 21).map(f1), 's']], 5.7, 1.35, 7.03, 4.0, {
      title: 'Distance of the cup from its true place in mm, typical of 100 runs', xt: 'Round', xu: 5, xf: '0', x0: 0, x1: 20, lo: 0, hi: 20, unit: 5,
      alt: 'Line chart: with the distance to the surface the error falls from 17 to 4 millimetres in two rounds, with the nearest point it needs more than 15 rounds',
    });
  }
  eq('small', 5.7, 5.5, 7.03, 0.95, 21);
  src(s, cites('chen1992') + '. Own simulation', 5.7, 6.57, 7.03);

  s = D.deep(
    'D1.G7',
    'Text top',
    'Versions of ICP, and what they repair',
    ['All of them keep the same circle: partners, move, repeat. They differ in who may be a partner, and in how the distance is measured.'],
    `VERSIONS
Rusinkiewicz and Levoy (2001) compared many versions of each step on the same clouds: which points are chosen, how partners are found, which pairs are thrown away, how the error is measured. The distance to the surface was the most important improvement for smooth shapes.

FAR PAIRS OUT: necessary whenever the clouds overlap only partly. Example: two views of a room.

LARGE ERRORS COUNT LESS (robust weights): the square of the distance gives a wrong pair too much power. A loss that grows more slowly limits its influence. The same idea as in A3.G15.

UNCERTAIN SURFACES, Generalized-ICP (Segal and others 2009): each point has its own small uncertainty, flat like a coin along the surface. The simple version and the version with surfaces are special cases of it.

COLOUR as an additional coordinate helps where the shape says nothing: a flat wall with a poster, a can with a label.

C4.2 and C4.G3 use ICP for laser pictures of a moving robot.`,
  );
  D.table(
    s,
    [
      ['Version', 'What changes', 'Helps when'],
      ['**To the surface**', 'Distance along the normal', 'Surfaces are smooth. A good first choice'],
      ['**Far pairs out**', 'Pairs above a limit do not count', 'The clouds overlap only partly'],
      ['**Large errors count less**', 'Loss grows more slowly than the square', 'Some pairs are always wrong'],
      ['**Uncertain surfaces** (GICP)', 'Each point has a flat uncertainty', 'Both clouds are measured and noisy'],
      ['**With colour**', 'Colour is compared as well', 'Shape alone can slide, as on a flat wall'],
    ],
    { x: 0.6, y: 2.35, w: 12.13, colW: [3.6, 4.2, 4.33], fs: 17, rowH: [0.48, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  src(s, cites('rusinkiewicz2001', 'segal2009', 'chen1992'));

  // ──────────────── G8
  s = D.deep(
    'D1.G8',
    'Text left',
    'How much can the model be moved?',
    [
      'After ICP: move the model a little, and see how much the fit gets worse. If it gets much worse, the pose is **sure**. If nothing changes, it is **unknown**.',
      'Each pair gives one row J of six numbers (D1.G7). JᵀJ collects all of them.',
      'σ is the noise of one point. The formula gives the **covariance**: how far the pose would scatter if we measured again (A3.G15).',
      'A small eigenvalue of JᵀJ means: in this direction the model can move freely.',
    ],
    `THE COVARIANCE OF A POSE
It is the ordinary result of linear least squares. JᵀJ is also half of the second derivative of the sum of squares.

THE TEST: 200 simulated pictures from the same place. Each has the same 900 points of the cup, with new noise. We started ICP at the true pose and looked at the scatter of the turn about the upright axis. So everything that differs from picture to picture is the noise. The prediction uses the same 900 points, and the same directions of the surface as ICP.

THE NOISE of our depth camera acts along the line of sight, and it is different for each point. So the prediction uses for each point the part that acts along the normal, σᵢ = noise(Z) · |n · ray|, and passes it through the least squares solution. With one σ for all points this becomes the formula on the slide.

HANDLE SEEN: predicted 0.09 degrees, measured 0.09. The smallest eigenvalue is 32.
HANDLE HIDDEN: predicted 1.5 degrees, measured 7.1. The smallest eigenvalue is 0.29. The prediction says "much less sure", but the number itself is almost 5 times too small. The reason: the round body of our model is made of 96 flat faces, each 3.75 degrees wide. The formula treats each face as if it went on for ever, so a turn seems to cost something. In truth a point slides over to the next face after a small turn. The formula is only true for small movements.

For the eigenvalues, a turn has to be compared with a shift. We measure the turn as a way at a distance of 40 mm from the axis, about the radius of the cup.

THE FORMULA IS TOO OPTIMISTIC in general: it assumes that all partners are right and that the noise of neighbouring points is independent (Censi 2007).`,
  );
  eq('cov', 5.7, 1.4, 7.03, 1.35, 21);
  D.table(
    s,
    [
      ['Turn of the cup', 'Handle seen', 'Handle hidden'],
      ['Smallest eigenvalue', '32', { t: '**0.29**', color: X.A }],
      ['Predicted scatter', '0.09°', { t: '**1.5°**', color: X.A }],
      ['Measured, 200 pictures', '0.09°', { t: '**7.1°**', color: X.A }],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.83, 2.0, 2.2], fs: 18, rowH: [0.55, 0.65, 0.65, 0.65], align: ['left', 'center', 'center'] },
  );
  D.txt(s, 'The prediction for the hidden handle is too small, but it warns: 17 times less sure than with the handle.', { x: 5.7, y: 5.7, w: 7.03, h: 0.65, fontSize: 16.5 });
  src(s, cites('censi2007') + '. Own simulation', 5.7, 6.55, 7.03);

  s = D.deep(
    'D1.G8',
    'Text left',
    'What the covariance does not see',
    [
      'The covariance describes **one valley**. It does not know that there are others.',
      'So start from many directions and compare the ends that fit equally well.',
      '**Handle seen:** in this scan 17 of 60 random starts reach the best fit, and all 17 name the same direction, the right one.',
      '**Handle hidden:** all 60 fit equally well, but they name many different directions. So the program can report: turn unknown.',
    ],
    `MANY STARTS AS A TEST
Each line is the end of one ICP run from a random turn. All 60 runs of one picture use the SAME scan. Green: the remaining distance (root of the mean squared distance) is at most 0.1 mm larger than that of the best run. Grey: stopped in a worse valley.

REPEATED with 20 scans, each with new noise and 60 starts. Handle seen: 6 to 23 of the 60 starts reached the best fit, and each time all of them were within 3 degrees of the truth. Handle hidden: all 60 of 60 in every scan, and only 10 of these 1,200 ends were within 3 degrees of the truth.

This answers the question "is there another pose that explains the measurement as well?". A covariance cannot answer it.

WHAT TO DO WITH THE ANSWER
All good ends agree: use the pose.
They form a circle: a symmetry. Use only what they have in common (the axis and the height of the cup), and choose a grasp that does not need the turn.
Two or three different ends: look again from another side, from which the ends would look different.

The same picture with particles instead of starts was used for the place of a robot in a building (C4.1): many guesses, and the measurements remove the wrong ones.`,
  );
  await fig(s, A + 'D1_part1_G8_spread.png', 'Ends of 60 ICP runs. With a visible handle 17 good ends point in one direction. With a hidden handle all 60 are equally good and point in nearly all directions', {
    key: 'Do the good answers agree with each other?',
    src: 'Own simulation: one scan each, 60 random starts. Green: at most 0.1 mm worse than the best one',
  });

  // ──────────────── G9
  s = D.deep(
    'D1.G9',
    'Text left',
    'Contrastive training',
    [
      'A batch has N pictures and their N sentences. Two networks turn them into arrows [[s|a]] and [[t|b]] of length 1.',
      'The number s compares picture i with sentence j. The temperature τ makes differences larger or smaller. It is learned too.',
      'Read the first term as a question: which of the N sentences belongs to picture i? The second one asks the other way round.',
      'The loss is small when each picture chooses its own sentence, and each sentence its own picture.',
    ],
    `THE LOSS OF CLIP (Radford and others 2021)
It is the ordinary cross-entropy for "which of N?" (D0), once along the rows and once along the columns of the N × N table, then the mean.

CONTRASTIVE: the other N - 1 pairs of the batch are the wrong answers. Wrong examples need not be written down. CLIP used batches of 32,768 pairs and 400 million pairs from the internet.

A CONSEQUENCE: only what separates the pairs of a batch is learned. If two captions say nothing about left and right, the map has no reason to store left and right.

OUR SMALL NETWORK on the main slide uses the same idea with differences: it compares with the negative squared distance on a flat map instead of the product of arrows, so that the map can be drawn, and the place of a sentence is the sum of the places of its words. One hidden layer, 48 units. The map in the animation has 2 directions, the one in the test with 12 trainings has 8.

ZERO-SHOT: to name a picture, compare it with the sentences "a photo of a cup", "a photo of a can" and so on, and take the best one.`,
  );
  eq('score', 5.7, 1.4, 2.3, 1.35, 24);
  D.card(s, 8.2, 1.4, 4.53, 1.35);
  D.txt(s, 'One number for each pair of picture and sentence: a table with N × N entries.', { x: 8.4, y: 1.4, w: 4.2, h: 1.35, fontSize: 16, valign: 'middle' });
  eq('loss', 5.7, 2.95, 7.03, 1.55, 20);
  D.table(
    s,
    [
      ['', '“red cup”', '“can”', '“orange”'],
      ['picture of a red cup', { t: '**high**', color: X.OK }, 'low', 'low'],
      ['picture of a can', 'low', { t: '**high**', color: X.OK }, 'low'],
      ['picture of an orange', 'low', 'low', { t: '**high**', color: X.OK }],
    ],
    { x: 5.7, y: 4.7, w: 7.03, colW: [2.8, 1.45, 1.35, 1.43], fs: 15, rowH: [0.42, 0.42, 0.42, 0.42], align: ['left', 'center', 'center', 'center'] },
  );
  src(s, cites('radford2021'), 5.7, 6.55, 7.03);

  s = D.deep(
    'D1.G9',
    'Text left',
    'The violet cup that was never shown',
    [
      'We trained our small network 12 times and asked it for 150 violet cups. It knew violet things, and it knew cups.',
      'With **8 sentences** in the training it is luck: between 1% and 95% right, 47% on average.',
      'With **29 sentences** (six colours, five shapes) it is 92% on average, and 83% in the worst case.',
      'In this experiment more **variety** helped the network to separate colour and shape. The usual test, with pairs that were in the training, showed 98% and 96%, and no problem.',
    ],
    `WHAT WE CHANGED: from 8 to 29 sentences, and with them from 2,400 to 8,700 pictures. So a part of the gain can come from the larger number of pictures. The experiment does not separate the two.

THE CHART
Every pair of bars is one training with another random start, sorted. All other pairs of colour and shape were in the training, 300 pictures of each. Violet cups never.

With 8 sentences: 1, 3, 5, 25, 47, 51, 55, 59, 61, 73, 86, 95 percent. With 29 sentences there are 30 possible answers instead of 9, so the task is harder, and the result is still better.

FOR EVERY PROJECT WITH A NETWORK: test with combinations that were not in the training. If you collect data, collect variety. D2 comes back to this.

ONE THING WAS BUILT IN by us: the place of a sentence is the sum of the places of its two words. Large models use a network for the language, which has to learn this.

LIMIT: this is a very small experiment with drawn pictures. Large models have problems with combinations too: on our table "the cup to the left of the can" marked the can.`,
  );
  {
    const so = (k) => J[k].map((q) => +(100 * q[0]).toFixed(0)).sort((a, b) => a - b), lab = so('gen0').map((_, i) => String(i + 1));
    s.addChart(pres.charts.BAR, [{ name: '8 sentences', labels: lab, values: so('gen0') }, { name: '29 sentences', labels: lab, values: so('gen1') }], {
      x: 5.7, y: 1.35, w: 7.03, h: 4.1, barDir: 'col', barGrouping: 'clustered', chartColors: [HX.a, HX.t], barGapWidthPct: 45, ...D.chartFonts, catAxisLabelFontSize: 13, showCatAxisTitle: true,
      catAxisTitle: 'Twelve trainings, sorted by result', catAxisTitleFontSize: 13, catAxisTitleColor: X.G, valAxisMinVal: 0, valAxisMaxVal: 100, valAxisMajorUnit: 25, valAxisLabelFontSize: 13, showLegend: true, legendPos: 'b',
      legendFontSize: 14, legendColor: X.INK, showTitle: true, title: 'Violet cups that were recognised, in percent', titleFontSize: 15, titleColor: X.INK, altText: 'Bar chart: with 8 sentences the results vary between 1 and 95 percent, with 29 sentences between 83 and 99 percent', objectName: 'Violet cups',
    });
  }
  big(s, 5.7, 5.5, 3.4, '47%', 'average with 8 sentences', X.A, 1.05);
  big(s, 9.33, 5.5, 3.4, '92%', 'average with 29 sentences', X.T, 1.05);
  src(s, 'Own experiment with 24 × 24 pixel drawings', 5.7, 6.62, 7.03);

  s = D.deep(
    'D1.G9',
    'Text left',
    'From one picture to many boxes',
    [
      'CLIP describes a whole picture. A robot needs the **place**.',
      '**OWLv2** cuts the picture into patches of 16 × 16 pixels. Each patch gives its own arrow a, and a box.',
      'Each arrow is compared with the arrow b of your words. The result goes through a curve that gives a number between 0 and 1: the score.',
      'The scores of all words need not add up to 1.',
    ],
    `FROM CLIP TO A DETECTOR (Minderer and others 2022, 2023)
OWL-ViT starts from a network that was trained like CLIP. The last step, which mixes all patches into one description, is removed. Two small heads are added: one for the class arrow, one for the box. Then it is trained on pictures with boxes. For OWLv2, an older detector labelled about ten billion pictures from the internet (the data set WebLI). The new one was trained with those that got a label with a good score, about two billion.

OUR TEST: our picture has 1280 × 960 pixels. The program first adds an empty strip below it, so that it becomes a square of 1280 × 1280, and then makes it smaller, to 960 × 960. That is 60 × 60 = 3,600 patches, so 3,600 boxes with scores. A quarter of them lie on the empty strip. We keep the best ones and remove boxes that overlap (non-maximum suppression, C3.5).

k AND c in the formula come from the network too, for each patch. This is one reason why the scores of different words cannot be compared directly.

YOLO-WORLD calculates the arrows of the words once and stores them. Then it is as fast as a detector with a fixed list. If the words change, only the small step for the words is repeated.

SAM 3 (Carion and others) takes a short noun phrase or an example box, and returns masks for all things that fit. A separate part decides first whether the thing is in the picture at all.`,
  );
  eq('sig', 5.7, 1.4, 7.03, 1.5, 28);
  {
    const L = [['1', 'Patches', '3,600 pieces of the picture, each with an arrow a and a box', X.S], ['2', 'Words', 'one arrow b for “a red cup”, calculated once', X.T], ['3', 'Compare', 'a score for each patch, keep the best boxes', X.A], ['4', 'Cut out', 'a second network (SAM 2.1) turns the box into a mask', X.OK]];
    L.forEach((r, i) => {
      const y = 3.1 + i * 0.84;
      D.card(s, 5.7, y, 7.03, 0.74);
      D.dot(s, 5.85, y + 0.12, 0.5, r[3], r[0], { fs: 17 });
      D.txt(s, r[1], { x: 6.55, y, w: 1.35, h: 0.74, fontSize: 17, bold: true, valign: 'middle' });
      D.txt(s, r[2], { x: 7.9, y, w: 4.7, h: 0.74, fontSize: 15, valign: 'middle' });
    });
  }
  src(s, cites('minderer2022', 'minderer2023', 'cheng2024', 'ravi2025'), 5.7, 6.55, 7.03);

  s = D.deep(
    'D1.G9',
    'Text left',
    'When no line is perfect',
    [
      'Two questions for a threshold. How many of the visible things are found? This is the **recall**. How many of the marks are right? This is the **precision**.',
      'For “a red cup” one line was perfect. Here are seven phrases with the **same** line for all.',
      'At 0.10, 87% are found, but only 54% of the marks are right. At 0.40, 94% are right, but only 60% are found.',
      'So use **two lines**: from 0.40 on the robot acts, below 0.10 it looks from another side. Between them it asks.',
    ],
    `PRECISION AND RECALL (first used in C3.5)
The data: the 40 random tables of D1.6 and seven phrases: a cup, a red cup, a white cup, an orange, a banana, a can, a cereal box. 311 times a fitting thing can be seen. A mark is right if it covers the right thing with IoU above 0.5.

At 0.10: 270 of 311 found, 228 wrong marks. At 0.20: 248 found, 177 wrong. At 0.40: 187 found, 12 wrong. At 0.46: 175 found, none wrong.

WHERE DO THE MANY WRONG MARKS COME FROM? The same line serves words with very different scores. The can gets a mark for "a cup", and the white cup one for "a red cup".

BETTER THAN ONE LINE FOR ALL: one line for each phrase, chosen with your own pictures.

HOW TO CHOOSE THE TWO LINES: decide first how often a wrong action is allowed. This fixes the high line. Then decide how many things may be missed. This fixes the low one. Between them the robot needs another plan: another view, a question to a person, a second test with depth.

ATTENTION: these numbers come from the same 40 tables with which we looked for the lines. A test on new tables is needed before you trust them (D0).`,
  );
  {
    const q = M.ask.thresholds, k = Object.keys(q).sort((a, b) => a - b);
    lines(s, k, [['precision: marks that are right', k.map((h) => +((100 * q[h].found) / (q[h].found + q[h].wrong)).toFixed(1)), 'a'], ['recall: visible things that are found', k.map((h) => +((100 * q[h].found) / q[h].of).toFixed(1)), 's']], 5.7, 1.35, 7.03, 4.0, {
      title: 'Seven phrases, one line for all, in percent', xt: 'The line: from this score on we accept it', xu: 0.1, xf: '0.0', x0: 0, x1: 0.7, lo: 0, hi: 100, unit: 25,
      alt: 'Line chart: with a higher line the precision rises from 20 to 100 percent and the recall falls from 99 to 3 percent; they cross near 0.3',
    });
  }
  eq('prec', 5.7, 5.5, 7.03, 0.95, 20);
  src(s, 'Own test with OWLv2 on 40 rendered tables, December 2026', 5.7, 6.57, 7.03);

  // ──────────────── G10
  s = D.deep(
    'D1.G10',
    'Text top',
    'Open words: speed on a robot computer',
    ['State of **December 2026**. Names and speeds will be old soon. The questions stay: which words, what comes back, how fast **on your computer**?'],
    `SPEEDS
JETSON AGX ORIN is a common computer for robots with a graphics unit. The first three rows were measured by an independent study (Park and others 2025) with the 64 GB version, each network with its best setting (the column "best" of Table 1).

NANOOWL is a fast version of OWL-ViT by NVIDIA. The same network exists in three sizes, with patches of 32, 16 or 14 pixels: 10, 37 and 199 ms. Smaller patches see smaller things.

NANOOWL WITH EFFICIENTVIT-SAM: words to boxes to masks. The study gives a rate, 47.5 pictures per second, not the delay of one picture. The other rows are times for one picture. The largest OWL-ViT needs 199 ms, so not every network is fast enough for a moving picture.

SAM 3: the 30 ms are a statement of the maker, on an H200, a card for data centres. A robot does not carry such a card.

OUR OWN RUN: OWLv2 base with patches of 16 pixels on the processor of a laptop, without the graphics unit, while other programs were running. 1.6 seconds for the boxes of 32 phrases and 0.6 seconds for one mask, without the time for loading. It is slow, but it needs no special computer.

Ask: "Your arm picks one thing every five seconds. Which speed do you need?" All of them are fast enough. For a drone the answer is different.`,
  );
  D.table(
    s,
    [
      ['Network', 'Gives', 'Speed', 'Computer, source'],
      ['**NanoOWL**, three sizes', 'boxes', '10, 37 or 199 ms per picture', 'Jetson AGX Orin, study 2025'],
      ['**YOLO-World**, small to large', 'boxes', '26 to 46 ms per picture', 'Jetson AGX Orin, study 2025'],
      ['**NanoOWL + EfficientViT-SAM**', 'masks', '47.5 pictures per second', 'Jetson AGX Orin, study 2025'],
      ['**SAM 3**', 'masks', '30 ms per picture, says the maker', 'H200, a data centre card'],
      ['**OWLv2 + SAM 2.1**', 'masks', 'about 2.2 s for one mask', 'laptop, processor only, our run'],
    ],
    { x: 0.6, y: 2.4, w: 12.13, colW: [3.7, 1.3, 3.2, 3.93], fs: 17, rowH: [0.48, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  src(s, cites('park2025', 'carion2025') + '. Own run: 26 December 2026');

  s = D.deep(
    'D1.G10',
    'Text top',
    'Open words: what may you do with it?',
    ['The code and the weights of a network come with a **licence**. Read it before you build a product. State of 26 December 2026:'],
    `LICENCES, a short overview, no legal advice
APACHE 2.0: you may use, change and sell it. Keep the licence text and the notices, and say what you changed.

GPL-3.0: if you give a program to others that contains this code, you must also give them the complete source code under the same licence.

AGPL-3.0: the same. In addition, if you CHANGE the program and let others use it over a network, you must offer them the source code of your version. Ultralytics (YOLO26, YOLO11 and others) offers this licence, or a paid one for companies.

SAM LICENSE (19 November 2025): an own licence of Meta. Use and passing on are allowed under its conditions. Some uses are excluded, among them weapons and other military uses.

THREE QUESTIONS for every model: the licence of the code, the licence of the weights, and what the training data allow. They can differ.

C3.G10 has the same question for detectors, masks and depth networks.

If a robot is sold with such software inside, ask a lawyer.`,
  );
  D.table(
    s,
    [
      ['Network', 'Licence', 'In plain words'],
      ['**OWLv2, NanoOWL, SAM 2.1, EfficientViT-SAM**', 'Apache 2.0', 'Use it in products. Keep the licence text and notices'],
      ['**YOLO-World**', 'GPL-3.0', 'If you pass the program on, pass its source code on as well'],
      ['**YOLO26** and other Ultralytics models', 'AGPL-3.0, or paid', 'The same, also if others use your changed version over a network. Or pay'],
      ['**SAM 3**', 'SAM License', 'Allowed under conditions, some uses are excluded'],
    ],
    { x: 0.6, y: 2.25, w: 12.13, colW: [4.7, 2.2, 5.23], fs: 17, rowH: [0.48, 0.75, 0.75, 0.75, 0.75] },
  );
  D.txt(s, 'This is a summary and not legal advice.', { x: 0.6, y: 5.95, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  src(s, cites('owlv2_card', 'nanoowl_github', 'sam21_card', 'efficientvit_github', 'yoloworld_github', 'ultralytics_license', 'sam3_github'));
};
