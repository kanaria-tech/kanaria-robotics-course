// third part of deck C4_2: Go deeper, C4.G11 to C4.G25 (part 1 has C4.G1 to C4.G10)
module.exports = async (H, M) => {
  const { D, X, A, src, big, rows, fig, cites, lines, bars, last, HX } = H;
  let s;
  const P = A + 'C4_part2_';
  const eq = (name, x, y, w, h, fs) => {
    D.card(s, x, y, w, h);
    D.eq(s, 'C4_part2_eq_' + name, x + 0.15, y, { fs, w: w - 0.3, h });
  };
  const small = (t, y, h = 0.6) => D.txt(s, t, { x: 5.7, y, w: 7.03, h, fontSize: 15, color: X.G });

  D.deepOpener(
    [
      ['C4.G11', 'Bundle adjustment: the matrix with the empty places'],
      ['C4.G12', 'Recognising a place: weights and trained descriptions'],
      ['C4.G13', 'One graph for eyes and inner ear'],
      ['C4.G14', 'The filter for the small error'],
      ['C4.G15', 'What cannot be observed, and how to start'],
      ['C4.G16', 'Points, lines, planes: better pairs for ICP'],
      ['C4.G17', 'In which direction is the laser blind?'],
      ['C4.G18', 'Inside FAST-LIO2'],
      ['C4.G19', 'Distance cubes: weights and the limit'],
      ['C4.G20', 'The formulas of the blobs, and SLAM with them'],
      ['C4.G21', 'How words and pictures meet'],
      ['C4.G22', 'Measuring a search'],
      ['C4.G23', 'The best fit, and errors in per cent'],
      ['C4.G24', 'Doubt in ROS messages: order and frames'],
      ['C4.G25', 'Programs, data and licences'],
    ],
    `GO DEEPER
Fifteen items for readers who want the formulas, the limits and the literature. They need vectors, matrices and derivatives (A0). C4.G13 to C4.G15 also need the Kalman filter and the factor graphs of C3 (C3.G12, C3.G14, C3.G19).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

The numbers continue part 1 (C4.G1 to C4.G10). Scan matching in the plane is C4.G3, the pose graph C4.G4, checking a loop C4.G5.`,
  );

  // ──────────────── G11
  s = D.deep(
    'C4.G11',
    'Text left',
    'What bundle adjustment adds up',
    [
      'One term for every ray: camera i has seen point k at the pixel z. The function π projects the point into the picture (C3.G1).',
      'ρ is a robust function, for example the one of Huber (C4.G5). It keeps wrong pairs from pulling too hard.',
      'The sum has **free directions**: shift, turn and, with one camera, stretch the whole world, and no ray changes. Together 3 + 3 + 1 = 7 numbers.',
      'They are fixed by hand: first camera at zero, distance to the second one = 1.',
    ],
    `THE COST FUNCTION
T_i: pose of camera i (6 numbers). X_k: point k (3 numbers). z_ik: measured pixel. sigma: error of a pixel, about 1.

It is solved by Gauss-Newton or Levenberg-Marquardt: linearise, solve, step, repeat. The step in the rotation is taken in the tangent space (three small angles), as in C4.G4.

LEVENBERG-MARQUARDT adds a small multiple of the diagonal to the matrix. If a step makes the sum larger, the multiple grows and the steps become shorter. Our animation uses it.

THE SEVEN FREE NUMBERS are called gauge freedom. With two cameras or a depth camera the size is known, and six are left. In our calculation in the plane there are four: two for the place, one for the direction, one for the size. The first two cameras are fixed there, which is a little more than necessary.

POINTS NEARLY AT INFINITY make trouble as x, y, z. Programs often store the direction from the first camera and one divided by the distance.`,
  );
  eq('g11cost', 5.7, 1.35, 7.03, 1.6, 21);
  D.table(
    s,
    [
      ['Example', 'Number', 'Unknowns'],
      ['Cameras', '20', '20 × 6 = 120'],
      ['Points', '1,500', '1,500 × 3 = 4,500'],
      ['Rays (each point in 8 pictures)', '12,000', '24,000 equations'],
      ['**Together**', '', '**4,620 unknowns**'],
    ],
    { x: 5.7, y: 3.25, w: 7.03, colW: [3.3, 1.4, 2.33], fs: 17, rowH: [0.5, 0.55, 0.55, 0.55, 0.55] },
  );
  src(s, cites('triggs2000'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G11',
    'Text left',
    'Take the points out first',
    [
      'A ray connects one camera with one point, never two points. So most places of the matrix are empty (light grey).',
      'The violet part consists of small blocks. Each block can be inverted alone.',
      'So first the points are taken out (Schur complement). A small system with the cameras only is left. Afterwards each point is calculated alone.',
      'Our test with 4,620 unknowns: 381 ms for the whole matrix, **5.9 ms** in this way. The result is the same.',
    ],
    `THE STRUCTURE
The left picture belongs to the animation in C4.5: 6 cameras and 12 points. One orange square means: this camera has seen this point.

B: cameras, C: points, E: rays between them. From the second row: delta_pt = C^-1 (b2 - E^T delta_cam). Put it into the first row and you get the small system. C^-1 costs almost nothing, because C consists of blocks of 3 x 3.

THE PRICE: the small matrix is full where two cameras see a common point. In a long drive most pairs of cameras share nothing, and the small matrix becomes sparse again.

TEST: 20 cameras, 1,500 points, each seen by 8 cameras, random numbers in the blocks. 2.1 percent of the large matrix are filled. Both solutions agree to 14 digits. Script: C4_part2_numbers.py, "solver". The times depend on the computer.

The same trick removes old poses from a graph (C3.G19). There it is called marginalisation.`,
  );
  await D.fit(s, P + 'G11_matrix.png', 5.7, 1.35, 7.03, 3.63, 'Left: a matrix of 6 cameras and 12 points with small blocks on the diagonal and squares where a camera sees a point. Right: the small full matrix of the six cameras');
  eq('g11schur', 5.7, 5.15, 7.03, 1.25, 15);
  src(s, cites('triggs2000'), 5.7, 6.55, 7.03);

  // ──────────────── G12
  s = D.deep(
    'C4.G12',
    'Text left',
    'Rare words count more',
    [
      'The weight of a word has two parts. How often is it in **this** picture? And in how many of **all** pictures is it?',
      'A word that is in half of all pictures says little. A word that is in 2 of 80 pictures says almost everything.',
      'The formula comes from searching in texts: tf-idf.',
      'To find a picture fast, the program keeps a list for each word: in which pictures does it occur? Then it looks only at pictures that share rare words.',
    ],
    `WEIGHTS
n_i: how often word i is in the picture. n: number of all words in the picture. N: number of all pictures. N_i: number of pictures that contain word i.

v and w are the lists of two pictures. The similarity is the cosine of C4.8. Other programs use one minus half of the L1 distance of the normalised lists (Galvez-Lopez and Tardos); it is a little more robust.

THE DICTIONARY is made once, before the drive. Large dictionaries are trees: split all patterns into 10 groups, each group again into 10, and so on. With 6 levels there are a million words, but only 60 comparisons for each pattern.

THE LIST FOR EACH WORD is called an inverted index. Computer engineers know it from search engines.

OUR TEST: 220 words, found by k-means in 6,000 ORB patterns, compared bit by bit.`,
  );
  eq('g12tfidf', 5.7, 1.35, 7.03, 1.6, 21);
  D.table(
    s,
    [
      ['Word', 'In how many pictures', 'Weight'],
      ['corner of a frame', '40 of 80', 'ln(80 / 40) = **0.69**'],
      ['eye of the dinosaur', '2 of 80', 'ln(80 / 2) = **3.69**'],
      ['in every picture', '80 of 80', 'ln(1) = **0**'],
    ],
    { x: 5.7, y: 3.3, w: 7.03, colW: [2.6, 2.1, 2.33], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62] },
  );
  src(s, cites('sivic2003', 'galvezlopez2012'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G12',
    'Title only',
    'How high should the limit be?',
    null,
    `PRECISION AND RECALL
Precision: how many of the accepted loops are right? Recall: how many of the possible loops were found? A SLAM program wants a precision of 100 percent and takes the recall that is left. One wrong loop bends the whole map, a missed one can be found a minute later.

THE NUMBERS come from our own test (80 pictures, ten dictionaries). For each picture of the second round we take the best partner that is more than 2 m away. 0.80 is the similarity that this best WRONG partner exceeds in 5 of 100 cases. This does not mean that 5 of 100 loops are wrong: normally the right place is more similar than the wrong one and wins.

WITH THIS LIMIT the easy case still works: 97 of 100. The robot that drives 60 cm beside its old way gets the right place in only 42 of 100 cases, and at a quarter of the light in 7 of 100. "Right" means less than 1 m away. A place more than 2 m away was accepted in fewer than 1 of 100 cases. Between the two lies a grey zone: at 60 cm to the side another 11 of 100 take a place that is 1 to 2 m away.

IF THE RIGHT PLACE IS NOT IN THE MEMORY, nothing wins against the wrong one. Then 5 of 100 pictures of the easy round pass the limit, because the limit was chosen like this. In another building it can be more or fewer. Nobody knows without a test there.

So a limit alone does not solve it. Better descriptions move the two groups apart. NetVLAD (2016, 2018) trained a network with street photos of the same places from different years. Newer ones use features of large vision networks.

THE LAST TEST stays the same for all: do the corners or the points of both pictures fit to one movement? (C3.G4, C4.G5) And: do several loops agree with each other?`,
  );
  D.table(
    s,
    [
      ['Second round', 'Similarity to the right place', 'Right place, and above the limit 0.80'],
      ['the same way', '0.90', '[[k|97 of 100]]'],
      ['30 cm to the side', '0.83', '76 of 100'],
      ['60 cm to the side', '0.77', '42 of 100'],
      ['a quarter of the light', '0.67', '[[a|7 of 100]]'],
      ['the best **wrong** place', 'above 0.80 in 5 of 100 cases', 'this is where the limit comes from'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.6, 4.2, 4.33], fs: 18, rowH: [0.55, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, ['**Better descriptions:** a network that was trained with photos of the same street by day, by night and years later (NetVLAD and its successors).', '**The last test is always geometry:** do the corners fit to one movement?'], { x: 0.6, y: 5.2, w: 12.1, h: 1.35, fontSize: 18, paraSpaceAfter: 6 });
  src(s, `Own test, middle values. Trained descriptions: ${cites('arandjelovic2018')}`);

  // ──────────────── G13
  s = D.deep(
    'C4.G13',
    'Text left',
    'One graph for eyes and inner ear',
    [
      'C3.G19 introduced the factor graph: circles are unknowns, squares are measurements. Here is the graph of a camera with an inertial sensor.',
      '**1 to 5:** pose and speed at a keyframe. **b:** the constant errors of the inertial sensor, which change slowly.',
      'Only the last keyframes stay in the graph. What older pictures said is kept in one square on the left.',
      'Everything is solved together. This is the tight way of C4.5.',
    ],
    `THE SLIDING WINDOW
Unknowns for each keyframe: rotation (3), position (3), speed (3), two constant errors (3 + 3) = 15. And the corners, as in C4.G11.

r_0: the prior. It is made by marginalisation (Schur complement, C4.G11): the oldest keyframe is removed, and its information is moved to its neighbours.
r_i,i+1: the inertial sensor between two keyframes, as one sum (next slide), and the slow change of the constant errors.
The sign ||r||² with a small Sigma means r^T Sigma^-1 r: a gap counts more if its measurement is exact.
r_ik: a corner k in keyframe i, with a robust function.

THE PROBLEM OF THE PRIOR: it was linearised at the old values. If the new values move away, the prior is slightly wrong, and it cannot be corrected any more. The filter has the same problem at every step (C4.G15).

EXAMPLES: VINS-Mono keeps a window and closes loops with a separate small graph. ORB-SLAM3 keeps the keyframes and connects local calculations with the whole map.

With GTSAM (C3.G19) this graph can be written in some dozen lines.`,
  );
  await D.fit(s, P + 'G13_graph.png', 5.7, 1.35, 7.03, 3.2, 'A factor graph with five keyframes, corners above them, the constant errors of the inertial sensor below, and one square for older pictures');
  eq('g13cost', 5.7, 4.75, 7.03, 1.6, 17);
  src(s, cites('dellaert2017', 'qin2018', 'campos2021'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G13',
    'Title only',
    'Add up once, correct later',
    null,
    `PREINTEGRATION (Forster and others, 2017)
Between two keyframes there are 100 to 1,000 readings. Put them all into the graph? Then every reading needs its own pose and speed: too many unknowns. Add them up to one movement? Then the sum depends on the pose and speed at the start and on the constant errors, and these change in every round of the solver.

THE IDEA: add up in the frame of the first keyframe. Then the sum does not depend on the pose or the speed at the start. Gravity is added later, when the direction of the first keyframe is known.

THE GAP IN THE GRAPH. The sum is compared with the two keyframes i and j. For the way:
r_p = R_i^T (p_j - p_i - v_i t - 1/2 g t²) - Delta p.
Here the speed at the start v_i and the gravity g come back. t is the time between the keyframes. The gaps for the speed and for the turn are built in the same way: r_v = R_i^T (v_j - v_i - g t) - Delta v, and r_R = Log(Delta R^T R_i^T R_j). The sums start with Delta R = 1, Delta v = 0, Delta p = 0.

omega_k and a_k: readings of gyroscope and accelerometer. b_g and b_a: constant errors. dt: time between two readings. Exp: turns three small angles into a rotation.

THE CONSTANT ERRORS are still in the sum. If the solver changes them a little, the sum is corrected with its derivative instead of adding again.

TEST: 0.5 s with 200 readings per second, 300 random movements. The constant errors change by 0.005 rad/s and 0.05 m/s² (one standard deviation). Without correction the position is wrong by 9.5 mm, with it by 0.008 mm. Script: C4_part2_numbers.py, "preint".

The covariance of the sum is added up at the same time. It becomes the weight in the graph.`,
  );
  eq('g13pre', 0.6, 1.35, 12.13, 1.45, 20);
  D.txt(s, 'Three sums between two keyframes: turn, speed, way. They are made in the frame of the first keyframe. So they stay valid when the solver moves that keyframe.', { x: 0.6, y: 2.95, w: 12.1, h: 0.85, fontSize: 18 });
  eq('g13bias', 0.6, 3.9, 6.0, 1.25, 22);
  D.txt(s, 'If the solver changes the constant errors b by δb, the sum is corrected with its derivative. The 100 readings are not touched again.', { x: 6.9, y: 3.9, w: 5.83, h: 1.25, fontSize: 18, valign: 'middle' });
  big(s, 0.6, 5.3, 3.9, '100', 'readings in half a second', X.G, 1.2);
  big(s, 4.72, 5.3, 3.9, '9.5 mm', 'error of the way without the correction', X.A, 1.2);
  big(s, 8.84, 5.3, 3.89, '0.008 mm', 'with the correction', X.OK, 1.2);
  src(s, `${cites('forster2017')}. Numbers: own test with 300 random movements.`);

  // ──────────────── G14
  s = D.deep(
    'C4.G14',
    'Title only',
    'A filter for the small error',
    null,
    `ERROR-STATE KALMAN FILTER
Based on the Kalman filter (C3.G12) and its version for curved functions (C3.G14).

THE PROBLEM: a rotation cannot be added like a number. As a quaternion it has four numbers with one condition, as a matrix nine with six conditions. A filter with four numbers has a covariance with a direction that has no meaning.

THE IDEA: split the state. The large part (nominal state) is moved by the readings of the inertial sensor with exact formulas, without any doubt. The filter only estimates the small error of it. Small errors of a rotation are three angles, and they add up like numbers.

GOOD PROPERTIES: the error is small, as long as the filter works well, so the linear formulas are accurate. It never comes near a singular position of the angles. The error changes slowly, so the matrix P can be updated less often than the state.

WHAT IS ZERO? The filter keeps an estimate of the error and its doubt P. After the reset the estimate is zero. The true error is not zero, it is unknown, and P says how large it may be.

THE RESET: after the correction the estimate is moved into the state and set to zero. Strictly, the covariance then has to be changed too: P = G P G^T, with G = I - 1/2 [delta theta]x in the block of the angles and the identity elsewhere (Solà 2017, section 6.3). Many programs leave this out because the angles are small.

15 numbers: position, speed, angle, two constant errors, three each. With gravity 18, with the mounting of a camera 21 or more.`,
  );
  eq('g14state', 0.6, 1.35, 12.13, 1.45, 19);
  D.table(
    s,
    [
      ['Step', 'What happens to the state', 'What happens to the small error'],
      ['**Move** (200 per second)', 'Add up the readings of the inertial sensor', 'its estimate stays 0, its doubt P grows'],
      ['**Correct** (every picture)', 'nothing', 'gets a value δx from the picture'],
      ['**Put in**', 'State and δx are joined', 'its estimate goes back to 0'],
    ],
    { x: 0.6, y: 3.05, w: 12.13, colW: [3.3, 4.6, 4.23], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65] },
  );
  D.txt(s, 'Place, speed and constant errors are added. A **turn** is multiplied: this is why the small error has three angles and not four numbers of a quaternion.', { x: 0.6, y: 5.65, w: 12.1, h: 0.9, fontSize: 18, valign: 'middle' });
  src(s, cites('sola2017', 'barfoot2017'));

  s = D.deep(
    'C4.G14',
    'Title only',
    'Filter or graph?',
    null,
    `FILTER OR GRAPH
F: how the small error grows in one step. Q: noise of the inertial sensor. H: derivative of the measurement h with respect to the small error. V: noise of the measurement.

MSCKF (multi-state constraint Kalman filter, 2007): the filter keeps the last 10 to 30 camera poses in its state, but no points. When a corner disappears, all rays to it are used at once. The unknown point is taken out by multiplying with the left null space of its derivative, so the cost grows only with the number of points, not with its cube. MSCKF also works with the small error of the last slide. The columns of the table differ in what they keep, not in this.

GRAPH WITH A WINDOW: linearises all poses of the window again in each round. More accurate when the angles are large or the first guess is bad. Needs more computing time.

IN PRACTICE both reach similar accuracy in ordinary drives. Filters are popular on very small computers, graphs where loops and maps are needed.

The equations are the ones of C3.G12. New is only that the state is the small error.`,
  );
  eq('g14kf', 0.6, 1.35, 12.13, 1.3, 19);
  D.table(
    s,
    [
      ['', 'Filter that keeps points', 'Filter that keeps poses (MSCKF)', 'Graph with a window'],
      ['**Unknowns**', 'the pose of now, points', 'the last poses, no points', 'the last poses and points'],
      ['**Linearised**', 'once', 'once, but with whole tracks', 'again in every round'],
      ['**Old errors**', 'stay in the state', 'stay in the state', 'repaired inside the window'],
      ['**Work**', 'square of the state and more', 'grows with the number of corners', 'usually highest'],
    ],
    { x: 0.6, y: 2.9, w: 12.13, colW: [2.1, 3.1, 3.7, 3.23], fs: 17.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'Small computers often run a filter. Programs with maps and loops use a graph.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, cites('mourikis2007', 'sola2017', 'qin2018'));

  // ──────────────── G15
  s = D.deep(
    'C4.G15',
    'Title only',
    'What no measurement can tell',
    null,
    `OBSERVABILITY
A direction of the state is not observable if you can change it without changing any measurement.

ONE CAMERA: shift, turn or stretch everything. 7.
TWO CAMERAS OR 3D LASER: 6. The size is fixed.
CAMERA WITH INERTIAL SENSOR: gravity fixes two angles. The place (3) and the turn around the vertical (1) stay free. 4. (Hesch and others; Martinelli)
THE SAME WITHOUT A CHANGE OF THE PUSH: one more, the size. Wu and others show it for robots on wheels: with constant acceleration (measured in the frame of the robot) the size cannot be observed. If the robot also does not turn, all three angles are free, too.

IN PRACTICE the free directions are fixed by the start: "here is zero, and I look along x".

THE TRAP FOR FILTERS: a filter linearises the same point at different estimates. By this it seems to get information about the turn around the vertical, although no sensor gives it. The result is a filter that is too sure. What helps: use the first estimate for all derivatives, or project the derivatives (Hesch and others, 2014).

CALIBRATION is observable only with turns around at least two axes (Kelly and Sukhatme, 2011). That is why one waves the sensor by hand before the start, with the motors off.`,
  );
  D.table(
    s,
    [
      ['Sensors', 'Free: no sensor can measure it', 'Numbers'],
      ['One camera', 'place, direction, size', '7'],
      ['Two cameras, depth camera, 3D laser', 'place, direction', '6'],
      ['One camera and inertial sensor', 'place, turn around the vertical', '**4**'],
      ['The same, always the same push', 'place, turn around the vertical, **size**', '**5**'],
      ['Flat laser in the plane', 'place, direction', '3'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.0, 5.6, 1.53], fs: 19, rowH: [0.55, 0.65, 0.65, 0.65, 0.65, 0.65], align: ['left', 'left', 'center'] },
  );
  D.txt(s, 'These directions are fixed by hand at the start: “here is zero”. A filter that seems to measure them becomes **too sure**.', { x: 0.6, y: 5.45, w: 12.1, h: 1.0, fontSize: 19, valign: 'middle' });
  src(s, cites('hesch2014', 'martinelli2012', 'wu2017', 'kelly2011'));

  s = D.deep(
    'C4.G15',
    'Text left',
    'Why a constant push is not enough',
    [
      'The camera gives the acceleration in its own units. The sensor gives it in m/s², plus an unknown constant error b.',
      'Two unknowns: the size **s** and the error **b**.',
      'At constant push both accelerations are constant. This is **one** equation for two unknowns. Every size fits, with its own error b.',
      'Take two moments with different pushes and subtract: b disappears, and s is left.',
      'So the difference of the pushes decides, not the push itself.',
    ],
    `THE CALCULATION
One direction only, gravity already removed. a_camera: second derivative of the way in map units. s: metres per unit.

With constant speed on a straight line a_camera = 0: then a_sensor = b, and s does not appear at all.
With constant push: s x a_camera + b = a_sensor. For every s there is a b that fits.
With two different pushes: the second formula.

EXAMPLE: standing: sensor 0.05, camera 0. Pushed: sensor 0.55, camera 2 units/s². s = (0.55 - 0.05) / (2 - 0) = 0.25 m per unit. The constant error is 0.05.

HOW EXACT? The error of s is roughly the noise of the sensor (after averaging) divided by the change of a_camera. So a strong, short change is better than a weak, long one.

MEASURED (1,000 drives of 10 s): right within 10 percent: constant speed 3.4 percent, constant push 3.4, stop and go 100. The first two are equal not only roughly: with the same noise the equations are the same.

IN THREE DIMENSIONS the direction of gravity is unknown too, and the sensor turns. The answer stays the same: the change of the push decides (hailu2026: the information about the size disappears when the acceleration disappears).`,
  );
  eq('g15push', 5.7, 1.35, 7.03, 1.15, 25);
  eq('g15two', 5.7, 2.65, 7.03, 1.45, 23);
  D.table(
    s,
    [
      ['Way of driving, 10 s', 'Right within 10%'],
      ['straight on, constant speed', '3 of 100'],
      ['constant push, b unknown', '3 of 100'],
      ['constant push, b ignored', '18 of 100'],
      ['constant push, b measured before', '**100 of 100**'],
      ['stop and go, b unknown', '**100 of 100**'],
    ],
    { x: 5.7, y: 4.25, w: 7.03, colW: [4.4, 2.63], fs: 16, rowH: [0.36, 0.37, 0.37, 0.37, 0.37, 0.37] },
  );
  src(s, `${cites('wu2017', 'hailu2026')}. Table: own simulation, 1,000 drives each.`, 5.7, 6.62, 7.03);

  s = D.deep(
    'C4.G15',
    'Text left',
    'How a program starts',
    [
      'At the start nothing is known: no size, no speed, no direction of down, no constant errors.',
      'ORB-SLAM3 solves it in three steps instead of one large one. First only the pictures, then only the inertial sensor, then both.',
      'Its authors report: the size is wrong by 5% after 2 seconds, and by 1% after 15 seconds.',
      'If the robot does not move enough, a good program **waits** instead of guessing.',
    ],
    `INITIALISATION
STEP 1, pictures only: about 2 seconds with four keyframes per second. Bundle adjustment gives the shape of the way without a size.
STEP 2, inertial sensor only: the shape of the way is kept fixed. Unknown are the size, the direction of gravity (two angles), the speeds and the constant errors. A small problem that is solved quickly. The constant errors get a prior: they are not large.
STEP 3, both: everything is adjusted together. Repeated later, when the robot has moved more.

VINS-Mono works in a similar way: first the shape from pictures, then the constant error of the gyroscope, then speed, gravity and size in one linear system, at last a refinement with the known length of gravity.

WHAT YOU SHOULD DO WITH A REAL DEVICE: move it by hand, not with its motors. The motors are switched off; on a drone the propellers are taken off first. Nobody stands in the way. Then hold it still for a second, move it in all directions with some speed, and turn it around two axes.

WHEN TO WAIT: look at the spread of the size in the result (its variance). If it is large, the movement was not good enough. Programs on phones ask the user to move the device then.

CLOCKS: an offset of 10 ms at 180 degrees per second is 1.8 degrees, that is 19 pixels at f = 600. Some programs estimate the offset together with the pose (A3.G18).`,
  );
  [
    ['1', 'Pictures only', '2 s: the shape of the way, without a size', X.S],
    ['2', 'Inertial sensor only', 'size, down, speeds, constant errors', X.A],
    ['3', 'Both together', 'adjust everything, again and again', X.T],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.2;
    D.card(s, 5.7, y, 7.03, 1.05);
    D.dot(s, 5.9, y + 0.2, 0.65, r[3], r[0], { fs: 22 });
    D.txt(s, r[1], { x: 6.75, y: y + 0.1, w: 5.8, h: 0.42, fontSize: 19, bold: true, color: r[3] });
    D.txt(s, r[2], { x: 6.75, y: y + 0.55, w: 5.8, h: 0.4, fontSize: 17 });
  });
  big(s, 5.7, 5.05, 3.4, '5%', 'error of the size after 2 s', X.A, 1.3);
  big(s, 9.33, 5.05, 3.4, '1%', 'after 15 s', X.OK, 1.3);
  src(s, `${cites('campos2021', 'qin2018')}. Numbers: authors of ORB-SLAM3.`, 5.7, 6.55, 7.03);

  // ──────────────── G16
  s = D.deep(
    'C4.G16',
    'Title only',
    'Three ways to measure a pair',
    null,
    `THREE COST FUNCTIONS FOR ICP
T: the movement that we look for. p: a point of the new scan, q: its partner. n: direction at right angles to the wall at q. d = T p - q. C: a small covariance for the neighbourhood of a point.

POINT TO POINT (Besl and McKay, 1992): exact solution in each round with a singular value decomposition. But two scans never hit the same places of a wall. So every pair also pulls along the wall, towards a partner that is not the right one. Many rounds.

POINT TO PLANE (Chen and Medioni, 1992): the point may slide along the wall. No exact solution, but one linear system per round. In the plane it is point to line, C4.G3.

GENERALISED ICP (Segal and others, 2009): every point gets a flat pancake of doubt that lies in its wall. Thin across the wall, wide along it. Point to point and point to plane are special cases.

THE NORMAL n is calculated from the 5 to 20 nearest points: the direction in which they spread least (principal components).

KISS-ICP stays with point to point and does everything else carefully. FAST-LIO2 uses planes from five neighbours in the map.`,
  );
  [
    ['Point to point', 'g16pp', 'The distance to the partner. The scan is also pulled **along** the wall.', X.S],
    ['Point to plane', 'g16pl', 'Only the distance to the wall counts. The point may **slide** along it.', X.T],
    ['Generalised ICP', 'g16gi', 'Each point has a flat doubt C: small across the wall, large along it.', X.A],
  ].forEach((r, i) => {
    const y = 1.35 + i * 1.55;
    D.card(s, 0.6, y, 12.13, 1.4);
    D.txt(s, r[0], { x: 0.85, y, w: 2.4, h: 1.4, fontSize: 20, bold: true, color: r[3], valign: 'middle' });
    D.eq(s, 'C4_part2_eq_' + r[1], 3.3, y, { fs: 20, w: 4.3, h: 1.4 });
    D.txt(s, r[2], { x: 7.85, y, w: 4.7, h: 1.4, fontSize: 18, valign: 'middle' });
  });
  D.txt(s, 'n: direction at right angles to the wall, d = Tp − q', { x: 0.6, y: 6.1, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  src(s, cites('besl1992', 'chen1992', 'segal2009'));

  s = D.deep(
    'C4.G16',
    'Text left',
    'Measured: how many rounds?',
    [
      '100 pairs of 3D scans of a simulated room, 1,500 points each. The first guess is wrong by 20 cm and 5°.',
      '**Point to plane** is at 2 cm after one round and finished after two.',
      '**Point to point** needs more than ten rounds. It creeps along the walls.',
      'At the end point to plane is also better: 0.5 cm against 1.4 cm.',
      'But it needs the direction of the walls. With few points or in a wood this direction is uncertain.',
    ],
    `ROUNDS
A room of 8 x 6 x 3 m with two boxes, noise 2 cm, pairs up to 80 cm at first. Shown is the error of the place after every round, middle of 100 pairs. Script: C4_part2_numbers.py, "planes".

At the end, 90 of 100 pairs: point to plane 0.2 to 1.1 cm, point to point 0.6 to 2.6 cm.

WHY IS POINT TO POINT NOT EXACT AT THE END? The partners are different points of the same wall. With denser scans the error becomes smaller. A search in a map of many scans helps, too: this is one reason why KISS-ICP compares with a map.

SPEED PER ROUND: the search for the neighbours costs most, and it is the same for both. So fewer rounds mean less time.

WHERE POINT TO PLANE FAILS: in a smooth corridor it slides away along the wall as easily as before (C4.G17). Point to point would stand still there, which is just as wrong.`,
  );
  {
    const a = M.planes['point to point'].curve.slice(0, 16),
      b = M.planes['point to plane'].curve.slice(0, 16);
    lines(s, a.map((_, i) => i), [['Point to point', a, 's'], ['Point to plane', b, 't']], 5.7, 1.35, 7.03, 4.9, { title: 'Error of the place after every round (cm)', xt: 'Rounds', xu: 5, xf: '0', x1: 15, lo: 0, hi: 20, unit: 5, alt: 'Line chart: point to point falls slowly from 20 to 1.5 cm in ten rounds, point to plane reaches 0.5 cm after two rounds' });
  }
  src(s, 'Own simulation: 100 pairs of scans, middle values.', 5.7, 6.55, 7.03);

  // ──────────────── G17
  s = D.deep(
    'C4.G17',
    'Text left',
    'The matrix that counts the walls',
    [
      'Point to plane adds up one small matrix from all directions n of the walls. This is the matrix of its linear system.',
      'The eigenvectors are the best and the worst direction. The eigenvalues **count the beams** that hold the scan in this direction.',
      'The doubt is the noise of one beam, divided by the root of this count.',
      'In the corridor only 3 beams are left along the walls, and they come from noise.',
      'In space the matrix is 6 × 6, and turning is a part of it.',
    ],
    `THE MATRIX
A = sum of n n^T. Each n has the length 1, so the two eigenvalues add up to the number of pairs. sigma = 2 cm.

With turning, each row of the system is (n^T, (p x n)^T), and A is 6 x 6 (3 x 3 in the plane). Metres and radians are mixed then, so the eigenvalues of the two parts should be compared separately, or the turning part is scaled with a typical distance.

HALL: 91 and 139 of 240 beams: 0.21 and 0.17 cm.
CORRIDOR: 3.2 and 200: 1.1 and 0.14 cm. (37 beams have no answer.)
WITH PILLARS: 11.6 and 191: 0.6 and 0.14 cm.

THE NOISE TRICK: the 3.2 beams along the corridor come from walls that seem a little rough because of the noise in n. In a perfectly smooth corridor with perfect n the value would be 0. The next slide shows what this does.

This is the Hessian of the cost (Gauss-Newton), or the Fisher information if it is divided by sigma squared. Its inverse is the best possible covariance.`,
  );
  eq('g17mat', 5.7, 1.35, 7.03, 1.5, 18);
  D.table(
    s,
    [
      ['Place (240 beams)', 'Weak direction', 'Strong direction', 'Weak: doubt'],
      ['Hall', '91', '139', '0.2 cm'],
      ['Smooth corridor', '**3**', '200', '**1.1 cm**'],
      ['Corridor with pillars', '12', '191', '0.6 cm'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [2.4, 1.5, 1.6, 1.53], fs: 17, rowH: [0.75, 0.6, 0.6, 0.6], align: ['left', 'center', 'center', 'center'] },
  );
  small('σ = 2 cm: noise of one beam', 5.85, 0.4);
  src(s, `${cites('zhang2016')}. Numbers: own simulation, 300 scans in each place.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G17',
    'Text left',
    'The matrix is too optimistic',
    [
      'Every orange point is one result of ICP. The black ellipse is what the matrix promises (two standard deviations).',
      'In the hall the promise is almost right (this picture is enlarged).',
      'In the corridor it says ± 2 cm, but the results spread over ± 35 cm.',
      'Reason: the matrix takes the pairs as right. But along the corridor ICP chooses new pairs in each round, and every choice fits.',
      'So use the eigenvalue as an **alarm**. Do not use it as the true doubt.',
    ],
    `PROMISE AND TRUTH
300 pairs in each place. The robot moves 30 cm, the first guess is wrong by up to 30 cm along x. Measured: two standard deviations of the error of ICP.

Hall 0.4 against 0.6 cm. Corridor 2.2 against 35 cm. Corridor with pillars 1.2 against 4.7 cm. Each promise is the middle of the 300 pairs. It is calculated for the place alone, as if the direction were known.

THE COVARIANCE THAT ICP PROGRAMS PUBLISH is often made from this matrix. If a filter (robot_localization, C3.G16) believes it, the filter follows the laser along the corridor and ignores the wheels. This is one of the most frequent errors when people join wheels and laser.

BETTER ESTIMATES:
- start ICP several times with slightly different guesses, and look at the spread of the results
- add the doubt of the first guess in the weak direction
- take a formula that contains the search for the pairs (Censi, 2007)

THE LIMIT for the alarm is chosen from experience: record scans in good and bad places, and look at the smallest eigenvalue.`,
  );
  await fig(s, P + 'G17_ellipses.png', 'Three clouds of ICP results: small in the hall, 70 cm long in the smooth corridor, short with outliers in the corridor with pillars; the black ellipses are much smaller than the clouds in the corridors', {
    key: 'A small matrix is no proof. **Test the doubt**, too.',
    src: `Own simulation: 300 pairs in each place. Better estimates: ${cites('censi2007')}`,
  });

  s = D.deep(
    'C4.G17',
    'Text left',
    'Take the laser only where it sees',
    [
      'Split the result of ICP into its directions. Where the count is above a limit, take the laser, otherwise the wheels.',
      'Our test in the smooth corridor: the wheels alone are wrong by 0.8 cm along and 1.3 cm across.',
      'ICP starts at this value. If it may correct all directions, the way along becomes worse, the way across much better.',
      'If it may correct only where it sees, each sensor does what it can.',
      'This is what the cart of the exercise is missing.',
    ],
    `PROJECTION (Zhang, Kaess and Singh, 2016: "solution remapping")
v_j: eigenvectors, lambda_j: eigenvalues of A. v_j v_j^T projects onto the direction j. So the step of the laser is used only in the good directions.

TEST: corridor of 2.4 m, one step of 30 cm, first guess from wheels with small errors, 300 repetitions. Middle values. ICP in all directions, along the corridor: 2.6 cm in the middle, but more than 11 cm in 5 of 100 cases.

THERE IS NO "LASER ALONE" IN THIS TABLE. All rows start with the value of the wheels. With the same scans but the first guess "I did not move" the error along the corridor is 30 cm: the whole step is missing. Script: C4_part2_numbers.py, "blind".

The limit is a tenth of the beams that have an answer, here about 20. The wheels are wrong by 1.2 cm along, 2 cm across and 0.02 rad (one standard deviation).

IN A GRAPH the same is done with the information matrix (C4.G4): give the spring of the laser almost no strength in the weak direction.

A PROJECT: change the exercise in this way. The function best_move gets a second version with point to line, the matrix, and the projection. Two things are needed that the program does not have yet: the direction of the wall at every point q, from its neighbours in the reference, and the correction as seen from the cart, not from the origin of the building: relative(guess, new), as in the last task of the README. With the wheels as the first guess the corridor should then be as long as with the wheels alone, and the error across as small as with the laser.`,
  );
  eq('g17proj', 5.7, 1.35, 7.03, 1.5, 18);
  D.table(
    s,
    [
      ['Smooth corridor, one step', 'Error along', 'Error across'],
      ['Wheels alone', '0.8 cm', '1.3 cm'],
      ['Wheels, then ICP in all directions', '[[a|2.6 cm]]', '0.1 cm'],
      ['Wheels, then ICP only where it sees', '[[k|0.8 cm]]', '[[k|0.1 cm]]'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [4.15, 1.4, 1.48], fs: 18, rowH: [0.55, 0.7, 0.7, 0.7], align: ['left', 'center', 'center'] },
  );
  src(s, `${cites('zhang2016')}. Numbers: own simulation, middle of 300 cases.`, 5.7, 6.55, 7.03);

  // ──────────────── G18
  s = D.deep(
    'C4.G18',
    'Title only',
    'A thousand points, but a small matrix',
    null,
    `THE FILTER OF FAST-LIO2
An iterated Kalman filter on the small error (C4.G14).

STATE, 24 numbers: rotation and position of the inertial sensor (6), speed (3), two constant errors (6), gravity (3), and the mounting between laser and inertial sensor (6). This is the count of the paper. Newer versions of the code store gravity as a direction with two numbers, because its length is known.

ITERATED: after a correction the points are moved, new pairs are searched, the derivatives are calculated again, and the correction is repeated until it is small. It is ICP inside a filter. The prediction of the inertial sensor stays in the sum as one more spring.

THE NEW FORMULA FOR THE GAIN: with 1,000 points the usual formula inverts a matrix of 1,000 x 1,000. The second form gives the same K and inverts only 24 x 24. It follows from the matrix inversion lemma. The work then grows only linearly with the number of points, because R is diagonal.

R: noise of the points, a diagonal matrix. H: one row for each point, n^T and its derivative with respect to the angles.

DESKEWING: the readings of the inertial sensor are added up forwards during the scan. Then every point is taken from its own time to the end of the scan (backward propagation).

NUMBERS of the authors: up to 100 Hz, turns up to 1,000 degrees per second, 19 public sequences.`,
  );
  eq('g18gain', 0.6, 1.35, 12.13, 1.75, 20);
  D.txt(s, 'P: doubt of the state, H: one row for each laser point, R: noise of the points. Both sides give the same result.', { x: 0.6, y: 3.2, w: 12.1, h: 0.45, fontSize: 16, color: X.G });
  D.table(
    s,
    [
      ['With 1,000 laser points', 'Left side', 'Right side'],
      ['Matrix that must be inverted', '1,000 × 1,000', '**24 × 24**'],
      ['Work when the points double', '8 times as much', '**twice as much**'],
    ],
    { x: 0.6, y: 3.8, w: 12.13, colW: [5.2, 3.4, 3.53], fs: 19, rowH: [0.5, 0.6, 0.6], align: ['left', 'center', 'center'] },
  );
  last(s, 'After each correction the pairs are searched again: this is ICP **inside** a Kalman filter.', 5.7);
  src(s, cites('xu2022'));

  s = D.deep(
    'C4.G18',
    'Title only',
    'A search tree that grows during the flight',
    null,
    `IKD-TREE
A k-d tree cuts space in halves, again and again: left or right in x, then in y, then in z. A search for the nearest point then needs about log2(n) steps: 20 for a million points.

THE USUAL TREE is built once. If new points are added at the edges, some branches become long, and the search becomes slow. Building it new for each scan costs too much.

THE IKD-TREE
- adds points one by one, at most one per small cube (the thinning out happens in the tree)
- deletes a whole box at once, by a mark. The box is the part of the map that is far behind the robot
- watches each branch: if one side is much heavier than the other, or if too many points are marked as deleted, only this branch is built again
- builds large branches in a second thread, so that the main loop does not wait

COMPARE: hash tables of cubes (KISS-ICP, C4.G2) need no balancing. They are simpler, and the search looks at the 27 neighbouring cubes.

LAW OF THE FIELD: whoever makes the neighbour search faster can use more points. The authors report 6 to 10 times less computing time than three comparable programs.`,
  );
  D.table(
    s,
    [
      ['What the map needs', 'Usual k-d tree', 'Growing tree (ikd-Tree)', 'Hash table of cubes'],
      ['**Find the nearest point**', 'fast', 'fast', 'fast, looks into 27 cubes'],
      ['**Add 1,000 points**', '[[a|build everything again]]', '[[k|change some branches]]', '[[k|write into the cubes]]'],
      ['**Delete what is far behind**', '[[a|build everything again]]', '[[k|mark a whole box]]', '[[k|delete cubes]]'],
      ['**Stays balanced**', 'only when it is new', 'repairs heavy branches', 'not necessary'],
      ['**Used by**', 'older programs', 'FAST-LIO2', 'KISS-ICP'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.3, 2.8, 3.0, 3.03], fs: 18, rowH: [0.55, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  last(s, 'A better data structure lets the robot use more points in the same time.', 5.7);
  src(s, cites('xu2022', 'vizzo2023'));

  // ──────────────── G19
  s = D.deep(
    'C4.G19',
    'Text left',
    'Weights, and a limit for the memory',
    [
      'D is the stored distance, W the counter. A new value d comes with a weight w.',
      'The weight can be 1. Better: smaller for far points, because a depth camera is worse there (A3.2).',
      'The counter gets a limit. Without it the map becomes too slow to change.',
      'Example: a door was open for a long time and is now closed. The cubes still say “free”.',
      'One cube, 5 cm behind the door: with the limit 64 it reaches zero after 104 pictures, about 3.5 seconds.',
    ],
    `WEIGHTS AND LIMIT
With w = 1 and without a limit this is the average of C4.7. With a limit it becomes an exponential average: the newest pictures count more.

THE EXAMPLE is one cube. It stores +20 cm (free), but now it lies 5 cm behind the front of the closed door: -5 cm. With W fixed at 64 the difference shrinks by the factor 64/65 with each picture. The sign changes when 25 x (64/65)^n = 5, that is n = ln 5 / ln(65/64) = 104. At 30 pictures per second: 3.5 s. With W = 1,000 and no limit: 1,000 x 20 / 5 = 4,000 pictures, more than two minutes. In the other direction, when a closed door opens (stored -5 cm, new +20 cm), it is faster: 15 and 250 pictures.

WHEN DOES THE DOOR APPEAR ON THE MAP? Earlier, but at first at a wrong place. Cubes deeper behind the door change sooner: 10 cm behind it after 71 pictures (2,000 without the limit), 15 cm behind it after 55 (1,334). So the surface appears first 10 to 15 cm too far behind and then moves to the front. When the robot brakes depends also on the rule that reads the map. And people are never protected by such a map, but by the safety scanner (E3.1).

It is the same thought as the limit of the points in the grid map (part 1).

WEIGHT FOR FAR POINTS: the noise of a depth camera with two lenses grows with z squared, so w = 1 / z^4 would be the best statistical choice. Many programs take 1 / z^2.

BEHIND THE WALL the weight falls to zero before the end of the band. Otherwise a thin wall is destroyed from the other side.

STORAGE: blocks of 8 x 8 x 8 cubes in a hash table (Voxel hashing, C4.G2). Only blocks near a surface exist.`,
  );
  eq('g19w', 5.7, 1.35, 7.03, 1.45, 21);
  D.table(
    s,
    [
      ['One cube, 5 cm behind the door', 'Pictures until it reaches zero', 'Time'],
      ['counter at most 64', '104', '**3.5 s**'],
      ['counter at 1,000, no limit', '4,000', '**133 s**'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [3.0, 2.6, 1.43], fs: 17, rowH: [0.75, 0.65, 0.65], align: ['left', 'center', 'center'] },
  );
  small('Stored +20 cm, new −5 cm, 30 pictures per second', 5.35, 0.4);
  src(s, cites('curless1996', 'newcombe2011', 'niessner2013'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G19',
    'Text left',
    'How wide should the band be?',
    [
      'The cubes store distances only up to a limit on both sides of the wall. What is a good limit?',
      '**Too small** (5 cm, as large as one cube): the noise of the camera throws many values out of the band.',
      '**Too large** (40 cm): the inside of corners and thin things is spoiled from the other side.',
      'In our test 20 cm is best, four cubes on each side.',
      'A rule of thumb: three to five cubes, and more than the noise of the sensor.',
    ],
    `THE BAND
100 simulated walks each, cubes of 5 cm, 36 pictures, depth noise 2.2 percent (at 3 m about 7 cm, one standard deviation). Error: average distance between the found points of the wall and the true wall. Script: C4_part2_numbers.py, "band".

5 cm: 2.5 to 2.9 cm in 90 of 100 walks. 10 cm: 1.5 to 2.0. 20 cm: 1.3 to 1.6. 40 cm: 1.6 to 2.0.

FROM THE CUBES TO TRIANGLES: marching cubes (Lorensen and Cline, 1987). Eight corners with plus or minus make 256 cases, 15 of them really different. The exact place on each edge comes from the linear interpolation of the main slide.

FROM TSDF TO ESDF: start at the cubes near the wall and spread the distance outwards, or use the transform of Felzenszwalb and Huttenlocher: one pass for each axis, linear time, exact. For a map that changes, Voxblox and nvblox update only the changed part.

THE DISTANCE ALONG THE RAY is not the distance to the wall. At a flat angle it is too large. This is a systematic error that does not average out. It is one reason why 1.4 cm are left.`,
  );
  bars(s, ['5 cm', '10 cm', '20 cm', '40 cm'], [2.68, 1.78, 1.42, 1.82], 5.7, 1.35, 7.03, 4.4, {
    title: 'Error of the wall for different limits (cm)',
    cols: [HX.a, HX.s, HX.k, HX.s],
    hi: 3.2,
    fmt: '0.0" cm"',
    lf: 18,
    alt: 'Bar chart: limit 5 cm gives 2.7 cm error, 10 cm gives 1.8, 20 cm gives 1.4, 40 cm gives 1.8',
  });
  src(s, `Own simulation, 100 walks. ${cites('lorensen1987', 'felzenszwalb2012', 'oleynikova2017')}`, 5.7, 6.55, 7.03);

  // ──────────────── G20
  s = D.deep(
    'C4.G20',
    'Title only',
    'One blob in numbers',
    null,
    `THE PARAMETERS OF A SPLAT
Sigma: covariance of the blob in space, an ellipsoid. R: rotation from a quaternion. S: diagonal matrix with the three sizes. Written in this way Sigma always stays a valid covariance, whatever the training does with the numbers. A free 3 x 3 matrix would not.

W: rotation part of the camera pose. J: derivative of the projection at the middle of the blob. The projection of a blob is again a blob (approximately, because the perspective is replaced by its tangent, as in the extended Kalman filter, C3.G14).

COLOUR: 16 spherical harmonics up to degree 3, for red, green and blue: 48 numbers. So a shining floor can look different from each side. Many programs for robots keep only the 3 basic colours: then a blob has 14 numbers.

SIZE is stored as a logarithm, opacity as a logit (the points of part 1), so that both stay in their range.

THE PLANE VERSION of our animation has 9 numbers per blob: place 2, size 2, angle 1, colour 3, opacity 1.`,
  );
  eq('g20sig', 0.6, 1.35, 12.13, 1.3, 23);
  D.table(
    s,
    [
      ['What', 'Numbers', 'Remark'],
      ['Place', '3', 'middle of the blob'],
      ['Size and direction', '3 + 4', 'three half axes and a quaternion: Σ = R S Sᵀ Rᵀ'],
      ['Opacity', '1', 'between 0 and 1'],
      ['Colour', '48', 'depends on the side from which you look'],
      ['**Together**', '**59**', '236 bytes with 4 bytes each'],
    ],
    { x: 0.6, y: 2.9, w: 12.13, colW: [3.4, 2.0, 6.73], fs: 18, rowH: [0.5, 0.52, 0.52, 0.52, 0.52, 0.52], align: ['left', 'center', 'left'] },
  );
  D.txt(s, 'W and J: turn into the frame of the camera, and derivative of the projection. A blob in space becomes a blob in the picture.', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 16, color: X.G });
  src(s, cites('kerbl2023'));

  s = D.deep(
    'C4.G20',
    'Title only',
    'Training the blobs',
    null,
    `RENDERING AND LOSS
C: colour of a pixel. c_i, alpha_i: colour of blob i, and its opacity times the value of its bell shape at this pixel. The product is the share that all blobs in front let through. The same sum is used by NeRF, there with samples along the ray.

LOSS: L1 is the average absolute difference of the colours. D-SSIM compares the structure of small windows (contrast, edges). 0.2 is the value of the original paper.

DENSIFICATION: every 100 steps the program looks at the blobs whose place still has a large gradient. A small one is copied, a large one is split into two. Blobs that are almost transparent are deleted. From time to time all opacities are set back, which removes floating rubbish near the cameras.

START: the points of a visual SLAM or of a program for photos (structure from motion). So bundle adjustment comes first here, too.

DRAWING: the picture is divided into tiles of 16 x 16 pixels. For each tile the blobs are sorted by depth, once for the whole tile. This is the reason for the speed. It is also a small error: at the borders the order can be wrong.

WHAT THE TRAINING DOES NOT KNOW: surfaces. If all photos look good, it does not matter where along the ray the blob is. For robots a depth term is added.`,
  );
  eq('g20c', 0.6, 1.35, 12.13, 1.45, 23);
  [
    ['Draw', 'Project all blobs, sort them by depth, mix the colours from front to back.', X.S],
    ['Compare', 'L₁: difference of the colours. D-SSIM: difference of small windows.', X.A],
    ['Change', 'The derivative tells each of the 59 numbers its direction. Small step.', X.T],
    ['Copy, split, delete', 'Where the picture is still wrong, blobs are added. Transparent ones go.', X.G],
  ].forEach((r, i) => {
    const y = 3.0 + i * 0.86;
    D.card(s, 0.6, y, 12.13, 0.74);
    D.txt(s, r[0], { x: 0.85, y, w: 2.6, h: 0.74, fontSize: 19, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: 3.5, y, w: 9.0, h: 0.74, fontSize: 18, valign: 'middle' });
  });
  src(s, cites('kerbl2023', 'mildenhall2020'));

  s = D.deep(
    'C4.G20',
    'Title only',
    'SLAM with blobs',
    null,
    `HOW IT WORKS
TRACKING: keep the blobs fixed, draw the map from the guessed pose, compare with the picture, and move the camera along the derivative. Repeat dozens of times for each picture.
MAPPING: keep the poses fixed (or a window of them free), and train the blobs.

THE NUMBERS
MonoGS, table 2 of the paper: colour and depth, average of eight computed rooms of Replica: 0.58 cm. With one real camera without depth, average of three TUM recordings: 3.96 cm (table for TUM).
SplaTAM: colour and depth, average of the same eight rooms: 0.36 cm. Measured by its own authors.
MEMORY: 254 MB for one Replica room with SplaTAM and 14 GB of memory on the graphics card at the peak. This was measured by the authors of a survey (Pangaliman and others, 2026), on a large server card.

SO: millimetres with perfect depth in computed rooms, centimetres with real cameras. Do not compare the two columns.

IN A CLASSICAL PROGRAM tracking needs some tens of milliseconds for a picture, because it moves only the camera and some hundred points.

WHEN IS IT USEFUL? When the photo-like map itself is wanted: a virtual visit, a simulation, documentation.`,
  );
  D.table(
    s,
    [
      ['Program', 'Test', 'Error of the path', 'Who measured'],
      ['MonoGS (2024)', 'Replica, computed rooms, with depth', '0.58 cm', 'its authors'],
      ['MonoGS (2024)', 'TUM, a real camera, no depth', '**4.0 cm**', 'its authors'],
      ['SplaTAM (2024)', 'Replica, computed rooms, with depth', '0.36 cm', 'its authors'],
      ['SplaTAM (2024)', 'memory for one Replica room', '254 MB', 'another group, 2026'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 4.6, 2.3, 2.53], fs: 18, rowH: [0.55, 0.65, 0.65, 0.65, 0.65] },
  );
  D.txt(s, ['**Find the pose:** draw the map from the guessed place, compare with the camera picture, move the camera, repeat.', '**Draw the map:** train the blobs with the newest pictures.', 'Computed rooms with perfect depth give millimetres. Real cameras give centimetres.'], { x: 0.6, y: 4.75, w: 12.1, h: 1.75, fontSize: 18, paraSpaceAfter: 6 });
  src(s, `${cites('matsuki2024', 'keetha2024', 'pangaliman2026', 'straub2019')}. ATE after the best fit.`);

  // ──────────────── G21
  s = D.deep(
    'C4.G21',
    'Text left',
    'From a similarity to a share',
    [
      'A similarity of 0.31 says little by itself. In real models right and wrong answers lie close together.',
      'So compare a thing (arrow **a**) with several sentences (arrows **b**): the question, and some neutral ones such as “a thing” and “a wall”. All arrows are first brought to **length 1**. Then **a · b** is the similarity.',
      'Then calculate the **share** of the question. All shares together are 100%.',
      'The number τ makes the comparison sharp. The network learned it in its training. For CLIP it was not allowed below 0.01.',
      'Now the bench and the pyramid are far apart.',
    ],
    `SHARES INSTEAD OF SIMILARITIES
The formula is the softmax that many classifiers use at their end (lecture D0). It is also a part of the training of CLIP: there the wrong sentences are the captions of the other photos. D1.G9 shows the complete loss and a small network of our own. Attention (D3.G1) uses the same formula.

LENGTH 1 IS NECESSARY: divide each arrow by its length. Without this step (3, 4) and (6, 8) would give 50 instead of 1, and a long arrow would win. CLIP does the same before it calculates its shares.

THE EXAMPLE (values chosen by hand):
Bench: 0.31 against 0.24 and 0.22. With tau = 0.01 the powers differ by 7 and 9: 1 / (1 + e^-7 + e^-9) = 0.999.
Pyramid: 0.24 against 0.25 and 0.21: 1 / (1 + e^1 + e^-3) = 0.27.
With tau = 0.1 the shares would be 53 and 35 percent: hardly a difference.

NEUTRAL SENTENCES are used by the program LERF (2023), for example "object", "things", "stuff" and "texture". A place counts as found only if the question beats all of them.

WHAT IT DOES NOT SOLVE: the limit for the share must still be measured with real questions, also with questions that have no answer (C4.8). And the model does not know what it has never seen.`,
  );
  eq('g21share', 5.7, 1.35, 7.03, 1.75, 21);
  D.table(
    s,
    [
      ['Thing', '“something to sit on”', 'Neutral sentences', 'Share, τ = 0.01'],
      ['bench', '0.31', '0.24 and 0.22', '[[k|99.9%]]'],
      ['pyramid', '0.24', '0.25 and 0.21', '[[a|27%]]'],
      ['wall', '0.21', '0.22 and 0.29', '[[a|0%]]'],
    ],
    { x: 5.7, y: 3.4, w: 7.03, colW: [1.3, 2.2, 1.9, 1.63], fs: 16.5, rowH: [0.8, 0.55, 0.55, 0.55], align: ['left', 'center', 'center', 'center'] },
  );
  small('The similarities are an example.', 5.95, 0.4);
  src(s, `${cites('kerr2023', 'radford2021')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G21',
    'Title only',
    'Where should the arrows live?',
    null,
    `THREE PLACES FOR EMBEDDINGS
IN SQUARES OR CUBES (VLMaps, 2023): every pixel of a picture gets an arrow from a network that keeps the place, and the arrows are averaged in the squares of a map. You can ask "between the sofa and the television". Expensive.

ON THINGS (ConceptGraphs, 2024): pieces of the picture without a name are followed over many pictures. Each thing gets one arrow, and relations such as "on" or "beside" are added by a language model. Small, and easy to turn into text for a language model.

ON KEYFRAMES (VGGT-SLAM 2.0, 2026): each keyframe has one arrow. The question finds the picture first, then a second network marks the thing in it. Very small. It fails if the thing is small in every picture.

A TREE of building, floor, room, place, thing is built by Hydra while the robot drives.

MEMORY for our museum, 1 kB per arrow: 142,000 cubes with a surface 145 MB; 100 things 100 kB; 39 keyframes 39 kB.

WHICH ONE? For a service robot with a language model usually the second. The text list of things is what the model reads.`,
  );
  D.table(
    s,
    [
      ['The arrows belong to', 'Arrows for our museum', 'Good for', 'Weak for'],
      ['**Cubes or squares** (VLMaps)', '142,000 arrows, 145 MB', 'places between things', 'memory, speed'],
      ['**Things** (ConceptGraphs)', 'about 100 arrows, 100 kB', 'lists for a language model', 'things that were cut wrongly'],
      ['**Keyframes** (VGGT-SLAM 2.0)', '39 arrows, 39 kB', 'fast search, small', 'small things in the picture'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.5, 2.9, 2.8, 2.93], fs: 17.5, rowH: [0.55, 0.95, 0.95, 0.95] },
  );
  last(s, 'For a robot with a language model, a list of **things** is the most practical form.', 5.2, 0.85);
  src(s, `${cites('huang2023', 'gu2024', 'maggio2026', 'hughes2022')}. Memory: own calculation with 1 kB for each arrow.`);

  // ──────────────── G22
  s = D.deep(
    'C4.G22',
    'Text left',
    'Success, weighted by the way',
    [
      'A robot that finds the sofa after a detour of 100 m is not as good as one that drives straight to it.',
      'SPL gives each run a mark between 0 and 1: **0** if it failed, otherwise the shortest possible way divided by the driven way.',
      'Then the average over all runs.',
      'VLFM on Gibson: 84% success, SPL 0.52. So its successful runs have a mark of 0.62 on average.',
      'Our 400 homes: SPL 0.28 with the simple rule, 0.26 with the hints.',
    ],
    `SPL (Anderson and others, 2018)
S_i: 1 for success, 0 for failure. l_i: shortest possible way. p_i: driven way.

EXAMPLE in the table: 0.5 + 1 + 0 = 1.5, divided by 3 = 0.5.

0.522 / 0.84 = 0.62: average mark of the successful runs. This is not the same as "1 / 0.62 = 1.6 times as long", because the average of quotients is not the quotient of the averages.

OUR HOMES: the average way with the hints was a little shorter (36 against 37 m), but the SPL is a little lower. Both are right. SPL gives homes with a short way the same weight as the others, and there a detour costs most. So always give more than one number.

WEAK POINTS OF SPL: a robot that turns on the spot for a minute loses nothing. Time, bumps and scared people are not counted. And a mark of 1 is almost impossible in an unknown home, because the shortest way assumes that the place is known.`,
  );
  eq('g22spl', 5.7, 1.35, 7.03, 1.6, 24);
  D.table(
    s,
    [
      ['Shortest way', 'Driven way', 'Found?', 'Mark'],
      ['6 m', '12 m', 'yes', '0.5'],
      ['6 m', '6 m', 'yes', '1'],
      ['6 m', '40 m', 'no', '0'],
      ['', '', '**SPL**', '**0.5**'],
    ],
    { x: 5.7, y: 3.25, w: 7.03, colW: [2.0, 1.9, 1.6, 1.53], fs: 17, rowH: [0.5, 0.52, 0.52, 0.52, 0.52], align: ['center', 'center', 'center', 'center'] },
  );
  src(s, cites('anderson2018', 'yokoyama2024'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G22',
    'Text left',
    'How many runs are enough?',
    [
      'A robot succeeds in 5 of 10 runs. Its true rate can still be anything between 24% and 76%.',
      'After 50 of 100 it lies between 40% and 60%. After 500 of 1,000 it is still ± 3%. For ± 2% you need about 2,400 runs.',
      'To **compare** two programs, let both start at the same places. Then count: in how many homes was A better, in how many B?',
      'Our homes: 162 against 187. By pure chance such a difference happens in 20 of 100 tests. So our test does **not** show that one is better.',
    ],
    `HOW SURE IS A RATE?
The formula is good for large n and rates that are not close to 0 or 1. p-hat: measured rate. The table uses the better formula of Wilson, which also works for small numbers.

HOW MANY FOR ± 2 PERCENT? n = 1.96² p (1 - p) / 0.02². At 50 percent: 2,400 runs. At 84 percent: about 1,300.

A RULE OF THUMB: plus or minus 1 / root(n). 100 runs: 10 percent. 1,000 runs: 3 percent. 10,000 runs: 1 percent.

NO FAILURE IN n RUNS? Then the true failure rate is below 3 / n with 95 percent confidence. After 300 good runs: below 1 percent. E3 uses this rule for safety.

THE SIGN TEST for pairs: if both programs are equally good, each of the 349 homes with a difference is a coin toss. Expected 174.5 with a standard deviation of root(349)/2 = 9.3. Our 162 is 1.3 standard deviations away. This happens by chance in about 20 of 100 cases.

SAME STARTS for both programs remove the largest source of spread: large and small homes.

LINK TO MACHINE LEARNING: the same is true for test sets. An improvement from 90.0 to 90.5 percent on 1,000 pictures is no result.`,
  );
  eq('g22ci', 5.7, 1.35, 7.03, 1.35, 24);
  D.table(
    s,
    [
      ['Successes', 'Measured', 'True rate (95%, Wilson)'],
      ['5 of 10', '50%', '24% to 76%'],
      ['50 of 100', '50%', '40% to 60%'],
      ['840 of 1,000', '84%', '82% to 86%'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.3, 1.9, 2.83], fs: 18, rowH: [0.55, 0.6, 0.6, 0.6], align: ['left', 'center', 'center'] },
  );
  D.card(s, 5.7, 5.55, 7.03, 0.95);
  D.txt(s, 'Compare two programs on **the same starts**.', { x: 5.95, y: 5.55, w: 6.55, h: 0.95, fontSize: 20, valign: 'middle' });

  // ──────────────── G23
  s = D.deep(
    'C4.G23',
    'Title only',
    'Which best fit is fair?',
    null,
    `THE BEST FIT (Horn 1987; Arun and others 1987; Umeyama 1991)
p_i: true place, p-hat_i: estimated place at the same time. R, t, s: rotation, shift, size.

SOLUTION WITHOUT ROUNDS: take away the middle of both paths. M = sum of p_i' p-hat_i'^T. Singular value decomposition M = U D V^T. R = U diag(1, 1, det(U V^T)) V^T. The determinant avoids a mirror image. s = trace(D diag(...)) / sum |p-hat_i'|^2. t from the two middles.

WHICH NUMBERS MAY BE FITTED? Exactly those that the sensors cannot observe (C4.G15). A camera with inertial sensor knows down. If the fit is allowed to tilt the path, it hides a wrong direction of gravity. For a drone that would be a serious error.

STILL COMMON: papers fit all six numbers for visual-inertial systems. The difference is small if the path is long, but it should be written down.

SHORT PATHS fit too well: with a path of three places and seven free numbers almost everything fits.

THE FIRST POSE ONLY: some papers lay only the first poses on each other. Then a small error of the first angle spoils the whole path, and the value is much larger (our 60 cm against 36 cm).`,
  );
  eq('g23fit', 0.6, 1.35, 12.13, 1.35, 20);
  D.table(
    s,
    [
      ['Sensors', 'The fit may change', 'Numbers'],
      ['One camera', 'place, direction **and size**', '7'],
      ['Two cameras, depth camera, 3D laser', 'place and direction', '6'],
      ['Camera or laser with inertial sensor', 'place and the turn around the vertical', '4'],
    ],
    { x: 0.6, y: 3.0, w: 12.13, colW: [5.2, 5.2, 1.73], fs: 19, rowH: [0.55, 0.65, 0.65, 0.65], align: ['left', 'left', 'center'] },
  );
  last(s, 'Fit only what the sensors **cannot measure**. Everything else is an error and must stay visible.', 5.7);
  src(s, cites('umeyama1991', 'horn1987', 'zhang2018traj'));

  s = D.deep(
    'C4.G23',
    'Text left',
    'Relative errors, and errors in per cent',
    [
      'Q is the true pose, P the estimated one. For every start i compare the movement over Δ in both paths. E is the difference.',
      'E has a place and a turn. Both should be reported.',
      'Δ can be one picture, one second or a length. The value depends on it, so write it down.',
      'KITTI takes all pieces of 100, 200, … 800 m, divides each error by its length, and takes the average.',
      '0.50% then means: 50 cm for every 100 m.',
    ],
    `RELATIVE POSE ERROR
E_i = (Q_i^-1 Q_i+D)^-1 (P_i^-1 P_i+D). No best fit is necessary, because only movements are compared. m = n - D: number of pieces.

THE CHOICE OF D: small D measures the noise, large D the drift. For a random error of each step the relative error grows with the root of the length, for a constant wrong turn faster than the length.

OUR ROBOT OF PART 1, steps of 80 cm: scan matching 4.5 cm, wheels 1.3 cm. Over the whole round after the best fit: 36 cm and 78 cm. Middle of 200 drives: per step 5.3 and 1.3 cm, whole round 15 and 79 cm.

THE KITTI VALUE is not the ATE divided by the length. Two programs with the same ATE can have different KITTI values. The turn is given in degrees per metre.

DIFFERENT PROGRAMS, DIFFERENT DEFINITIONS: evo gives metres, our exercise per cent. Whether the pieces are cut on the true or on the estimated path matters when the path is much too short, as in our corridor.`,
  );
  eq('g23rpe', 5.7, 1.35, 7.03, 1.75, 16);
  D.table(
    s,
    [
      ['Robot of part 1, 200 drives', 'Per step of 80 cm', 'Whole round'],
      ['Wheels', '**1.3 cm**', '79 cm'],
      ['Scan matching', '5.3 cm', '**15 cm**'],
    ],
    { x: 5.7, y: 3.45, w: 7.03, colW: [3.1, 2.1, 1.83], fs: 17, rowH: [0.7, 0.65, 0.65], align: ['left', 'center', 'center'] },
  );
  D.card(s, 5.7, 5.7, 7.03, 0.75);
  D.txt(s, 'Good in short steps, good in the long run: two different things.', { x: 5.95, y: 5.7, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });
  src(s, `${cites('sturm2012', 'geiger2012')}. Table: own simulation, middle values.`, 5.7, 6.55, 7.03);

  // ──────────────── G24
  s = D.deep(
    'C4.G24',
    'Title only',
    'Doubt in ROS messages: which order, which frame?',
    null,
    `COVARIANCES IN ROS 2
C3.G16 showed what zeros and minus one mean. Here are the order and the frame.

ORDER, written in the comment of the message PoseWithCovariance: 36 numbers, row by row, "x, y, z, rotation about X axis, rotation about Y axis, rotation about Z axis". The rotations are small turns around fixed axes, not roll, pitch, yaw of a large turn.

FRAME. In nav_msgs/Odometry the pose is given in header.frame_id (usually odom), the twist in child_frame_id (usually base_link). So the speed "0.5 m/s forwards" has a covariance in the frame of the robot, and the pose a covariance in the frame of the map.

THE UNIT is the square of the unit of the field. Pose: m² for the places, rad² for the turns, m·rad where a place and a turn meet. Twist: (m/s)² and (rad/s)². Imu: rad² for the direction, (rad/s)² for turning, (m/s²)² for the acceleration. Example: (0.2 m)² = 0.04. A frequent error is to write the standard deviation.

OTHER PROGRAMS HAVE ANOTHER ORDER. GTSAM puts the rotation first for a pose in space, and takes the small error in the frame of the robot (T = T0 Exp(delta)). Before you copy a matrix from one program into another one, check both.

ANGLES in radians: (1 degree)² = 0.0003.

A TEST: publish a pose with a long thin ellipse, open RViz, and look at the direction of the ellipse.`,
  );
  D.table(
    s,
    [
      ['Message', 'Field', 'Frame', 'Order of the numbers'],
      ['**Odometry**, pose', 'pose.covariance', 'header.frame_id (odom)', 'x, y, z, turn about X, Y, Z'],
      ['**Odometry**, speed', 'twist.covariance', 'child_frame_id (base_link)', 'the same: vx, vy, vz, turning about X, Y, Z'],
      ['**PoseWithCovarianceStamped**', 'pose.covariance', 'header.frame_id (map)', 'x, y, z, turn about X, Y, Z'],
      ['**Imu**', 'three matrices of 3 × 3', 'header.frame_id (the sensor)', 'X, Y, Z'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.4, 2.5, 2.9, 3.33], fs: 17, rowH: [0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, ['Units: the square of the field, here m² and rad². For speeds (m/s)² and (rad/s)². An error of 20 cm is **0.04**, an error of 1° is 0.0003.', 'In a list of 36 numbers, counted from 0: x is number 0, y number 7, the turn about Z number 35.'], { x: 0.6, y: 5.0, w: 12.1, h: 1.2, fontSize: 18, paraSpaceAfter: 6 });
  src(s, cites('ros2_common_interfaces', 'rep103', 'rep105'));

  s = D.deep(
    'C4.G24',
    'Text left',
    'The same doubt in two frames',
    [
      'A robot is unsure by 20 cm along its way and 5 cm to the side. In its own frame x is forwards.',
      'It looks along the y axis of the map. So on the map the large doubt belongs to **y**.',
      'A covariance is turned with the rotation of the robot, from both sides.',
      'If this step is forgotten, the filter believes the wrong sensor in the wrong direction. In a corridor that is the worst possible error.',
    ],
    `TURNING A COVARIANCE
0.04 = 0.2 squared, 0.0025 = 0.05 squared. R for 90 degrees.

GENERAL: if y = R x, then cov(y) = R cov(x) R^T.

ANOTHER POINT is another question. If you ask for the place of a second point that is fixed to the robot or seen by it, an error of the angle becomes an error of the place. Example: the robot is unsure by 2 degrees and sees a door 5 m away. The door is unsure by 5 x 0.035 = 17 cm to the side, although the robot knows its own place perfectly.

FOR A WHOLE POSE with six numbers, a change between "small error seen from the robot" and "small error seen from the map" needs the adjoint matrix (6 x 6). It mixes place and angle. Which one you need depends on how the program defines its small error.

HOW TO CHECK YOUR OWN CODE
1. Robot looks along x: both matrices must be equal.
2. Robot looks along y: the two numbers must change places.
3. 45 degrees: outside of the diagonal there must be (0.04 - 0.0025) / 2 = 0.019.

This is a good test for a unit test. It needs five lines.`,
  );
  await D.fit(s, P + 'G24_frames.png', 5.7, 1.35, 7.03, 3.2, 'The same long ellipse of doubt around a robot, once with the axes of the robot, once with the axes of the map; the numbers for x and y change places');
  eq('g24rot', 5.7, 4.65, 2.3, 1.6, 17);
  eq('g24num', 8.1, 4.65, 4.63, 1.6, 13);
  src(s, `${cites('barfoot2017')}. m²: 0.2² = 0.04 and 0.05² = 0.0025.`, 5.7, 6.55, 7.03);

  // ──────────────── G25
  s = D.deep(
    'C4.G25',
    'Title only',
    'Programs of this lecture and their licences',
    null,
    `PROGRAMS, STATE OF DECEMBER 2026
We read the licence files in the public repositories in December 2026. This is no legal advice. Read the licence of the version that you use.

GPL (ORB-SLAM3, FAST-LIO, evo): you may use and sell it. Who passes on a program that contains it must also pass on the source code under the same licence. The authors of ORB-SLAM3 offer another licence for companies. A program that you only use as a tool, such as evo for your report, does not change the licence of your robot.

MIT, BSD, APACHE (KISS-ICP, nvblox): free use, also in closed products. Keep the notes about the authors. Apache-2.0 also contains a permission for patents.

cuVSLAM: a licence of its own (NVIDIA Community License). It allows the use only on systems with processors or graphics cards of NVIDIA.

THE ORIGINAL GAUSSIAN SPLATTING: only for research and testing, not for business. There are other implementations with free licences, for example gsplat (Apache-2.0).

LEARNED PROGRAMS often have two licences: one for the program and one for the trained numbers. Check both.

D3.G10 follows the licences of robot models along the whole chain.`,
  );
  D.table(
    s,
    [
      ['Program', 'For', 'Licence', 'In short'],
      ['**ORB-SLAM3**', 'cameras', 'GPL-3.0', 'pass on your code too, or ask the authors'],
      ['**cuVSLAM**', 'cameras', 'NVIDIA Community License', 'only on systems with NVIDIA processors'],
      ['**KISS-ICP**', '3D lasers', 'MIT', 'free, keep the note about the authors'],
      ['**FAST-LIO2**', 'laser, inertial sensor', 'GPL-2.0', 'pass on your code too'],
      ['**nvblox**', 'dense maps', 'Apache-2.0', 'free, needs a graphics card of NVIDIA'],
      ['**Gaussian splatting** (original)', 'dense maps', 'own licence', 'research only, not for business'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 2.4, 2.8, 3.43], fs: 17, rowH: [0.5, 0.64, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  D.txt(s, 'State of December 2026, no legal advice. Read the licence file of the version that you use.', { x: 0.6, y: 5.95, w: 12.1, h: 0.45, fontSize: 17 });
  src(s, cites('orbslam3_code', 'cuvslam_code', 'kissicp_code', 'fastlio_code', 'nvblox_code', 'gsplat_code'));

  s = D.deep(
    'C4.G25',
    'Title only',
    'Recordings have licences too',
    null,
    `RECORDINGS AND TRAINED NUMBERS, STATE OF DECEMBER 2026
Read on the pages of the collections. No legal advice.

NON-COMMERCIAL means: not mainly for money or for an advantage in business. Whether your own use counts as non-commercial depends on the text of the licence and on what you do. Read it, also for a thesis with a company. SHARE-ALIKE means: if you pass on changed data, you must use the same licence. Nobody has to pass them on.

TUM RGB-D: CC BY 4.0. Commercial use is allowed as well. If you pass the data on, name the authors, give a link to the licence, and say what you have changed.

REPLICA: only for research or education that is non-commercial or not for profit.

EuRoC: we could not check its terms. Read them on the page of ETH Zurich before you use it.

THE HIDDEN CHAIN: a network that was trained with data for research only may carry this limit in its own licence. MASt3R-SLAM is CC BY-NC-SA 4.0, the original SuperPoint is for non-commercial research only. LightGlue is Apache-2.0.

WHAT TO WRITE IN A REPORT: name of the collection, the recordings that you used, the version, the paper, the licence.

PEOPLE IN THE PICTURES: recordings of streets show faces and number plates. If you make your own recordings: D2.5 (collecting examples) and E2.6 (your own study) say what you need before you start.`,
  );
  D.table(
    s,
    [
      ['Collection', 'Licence', 'Commercial use'],
      ['**KITTI**', 'CC BY-NC-SA 3.0', '[[a|not allowed]]'],
      ['**Hilti-Oxford**', 'CC BY-NC-SA 3.0', '[[a|not allowed]]'],
      ['**TUM RGB-D**', 'CC BY 4.0', '[[k|allowed: name authors, licence, changes]]'],
      ['**Replica**', 'own terms', '[[a|not allowed: research and teaching only]]'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 3.9, 4.63], fs: 19, rowH: [0.55, 0.7, 0.7, 0.7, 0.7] },
  );
  D.txt(s, 'Trained networks have licences as well: the original SuperPoint and MASt3R-SLAM are for non-commercial use, LightGlue is free (Apache-2.0).', { x: 0.6, y: 5.0, w: 12.1, h: 0.85, fontSize: 18 });
  D.txt(s, 'State of December 2026, no legal advice.', { x: 0.6, y: 5.95, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  src(s, cites('geiger2012', 'zhang2023hilti', 'sturm2012', 'straub2019', 'murai2025', 'detone2018', 'lindenberger2023'));
};
