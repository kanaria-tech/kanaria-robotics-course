// third part of deck C3_2: Go deeper, C3.G11 to C3.G19 and C3.G21. Part 1 of the lecture has C3.G1 to C3.G10 and C3.G20.
// Numbers: C3/C3_part2_numbers.py. The programs on the slides are run by C3/C3_part2_check_code_on_slides.py
module.exports = async (H, J) => {
  const { D, X, A, src, big, fig, cites, lines, bars, eqc, HX } = H;
  let s;

  D.deepOpener(
    [
      ['C3.G11', 'The Bayes filter as formulas', 'Two lines for all filters, models for wheels and for a laser beam'],
      ['C3.G12', 'Where the Kalman filter comes from', 'Two bells multiplied, the form with matrices, a program'],
      ['C3.G13', 'The information form', 'Add certainties instead of uncertainties'],
      ['C3.G14', 'Curved worlds: extended and unscented filter', 'Tangent or test points, with a program'],
      ['C3.G15', 'Testing a filter: NEES and NIS', 'With and without the truth, limits, a program'],
      ['C3.G16', 'Noise numbers in ROS 2', 'What zero and −1 mean, the settings file, sources that share an error'],
      ['C3.G17', 'Particle filter: which guesses do the work?', 'Effective number, when to draw, why many unknowns are costly'],
      ['C3.G18', 'Tracking: gates, assignment, scores', 'Distances in sigmas, MOTA, IDF1, HOTA'],
      ['C3.G19', 'Factor graphs: names, program, smoothing', 'A program with GTSAM, filter and smoother compared'],
      ['C3.G21', 'Following one thing: scores, filters, methods', 'A tracker in 22 lines, correlation filters, licences'],
    ],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need vectors, matrices and derivatives (A0) and the normal distribution.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 1 of this lecture has the items C3.G1 to C3.G10 and C3.G20.`,
  );

  // ──────────────── G11
  s = D.deep(
    'C3.G11',
    'Text left',
    'Two lines for all filters',
    [
      'Every filter of this lecture calculates the same two lines.',
      '**bel(x)** is the belief, with a bar before the measurement. u is the movement, z the measurement.',
      '[[t|Predict.]] For every new place, add up all old places from which the robot could have come.',
      '[[a|Correct.]] Multiply by the probability of the measurement at this place. η makes the total 1 again.',
      'Assumption: the state x contains everything that matters for the future (Markov).',
    ],
    `THE BAYES FILTER
In the program with ten places the integral is a sum over three neighbours, and eta is the division by the sum.

WHERE THE TWO LINES COME FROM
Predict: theorem of total probability over the last state.
Correct: Bayes' rule, p(x | z) = p(z | x) p(x) / p(z). The number p(z) does not depend on x, so it is hidden in eta.

THE MARKOV ASSUMPTION is often broken in practice: people that are not in the map, a constant error of a sensor, a painting that fools the door sensor every time. Then measurements are not independent if x is known, and the filter becomes too sure. One way out is a larger state: put the constant error into x (the bias of the gyroscope).

HOW THE METHODS DIFFER: histogram: sums over cells. Kalman: bells and straight models, both integrals can be solved on paper. Particle filter: samples. Factor graph: keep all x instead of integrating over the old ones.`,
  );
  eqc(s, 'g11pred', 5.7, 1.35, 7.03, 1.15, 19);
  eqc(s, 'g11corr', 5.7, 2.65, 7.03, 1.05, 20);
  D.table(
    s,
    [
      ['Method', 'How the belief is stored', 'How the first line is solved'],
      ['List of places', 'one number per cell', 'sum over cells'],
      ['Kalman filter', 'middle and covariance', 'on paper: bells stay bells'],
      ['Particle filter', 'samples', 'move every sample at random'],
    ],
    { x: 5.7, y: 3.95, w: 7.03, colW: [1.8, 2.5, 2.73], fs: 15.5, rowH: [0.45, 0.55, 0.55, 0.55] },
  );
  src(s, `Notation: ${cites('thrun2005')}, chapter 2`, 5.7, 6.4, 7.03);

  s = D.deep(
    'C3.G11',
    'Text left',
    'A model for the wheels',
    [
      'How a guess moves in a particle filter for a robot with two driven wheels.',
      'The movement is split into three parts: turn by δ₁, drive d, turn by δ₂. The wheels report all three. The hats mean: with a random error for this guess.',
      'Sigma of a turn grows with the angle and with the way, sigma of the way grows with both, too. Four numbers, α₁ to α₄, describe the robot.',
      'The same drive gives very different clouds.',
    ],
    `THE ODOMETRY MODEL
A SIMPLE FORM for this course: the parts of the SIGMA are added.
first turn: alpha1 |delta1| + alpha2 d
way: alpha3 d + alpha4 (|delta1| + |delta2|)
second turn: alpha1 |delta2| + alpha2 d

THE BOOK Probabilistic Robotics (table 5.6, corrected version) adds parts of the VARIANCE:
first turn: alpha1 delta1^2 + alpha2 d^2
way: alpha3 d^2 + alpha4 (delta1^2 + delta2^2)
second turn: alpha1 delta2^2 + alpha2 d^2

AMCL (program read in December 2026) uses the form of the book for a robot with two driven wheels, with two additions: a turn near 180 degrees counts as a small one, because the robot drove backwards, and for ways below 1 cm the first turn is set to zero. Only alpha1 to alpha4 are used. alpha5 belongs to robots that can drive sideways.

So the alphas of two programs cannot be compared directly. Example: 0.2 for alpha1 means 20 percent of the angle in our form, but the square root of 0.2 = 45 percent in the other one.

THE PICTURE is simplified: a fixed sigma for each turn (left 8 degrees, right 1.5 degrees, divided between the two turns) and a relative sigma for the way (2 and 12 percent). 400 guesses, three moves of 1.6 m.

HOW TO FIND THE NUMBERS: drive a square 10 times, measure the end points with a tape, compare with the wheels.

RULE FOR PRACTICE: take the numbers somewhat too large. A cloud that is too narrow loses the truth, one that is too wide only needs more guesses.`,
  );
  await fig(s, A + 'C3_part2_G11_motion.png', 'Two clouds of guesses after each of three moves. With bad turns the cloud is a wide arc, with bad lengths it is stretched along the way');
  eqc(s, 'g11mot', 5.7, 4.7, 7.03, 1.6, 18);
  src(s, `Model: ${cites('thrun2005')}, chapter 5. AMCL: ${cites('nav2_amcl_source')}. Clouds: own simulation`, 5.7, 6.45, 7.03);

  s = D.deep(
    'C3.G11',
    'Text left',
    'A model for one laser beam',
    [
      'How a guess gets its weight. The map says: from this guess the wall is 3 m away. How likely is a measured distance z?',
      '**1** The wall, with noise: a bell. **2** Somebody stands in front: shorter values. **3** No echo: the largest value. **4** Anything.',
      'Without parts 2 to 4 one person in front of the robot would make the right guess impossible: a weight of 10⁻⁸⁷. With them it is 0.08.',
      'For many beams the probabilities are multiplied.',
    ],
    `THE BEAM MODEL
The picture: w = 0.70, 0.15, 0.05, 0.10, sigma 10 cm, largest range 5 m, part 2 falls with exp(-z).
Probability density at z = 1.0 m: 0.078 with the mixture, 5.5e-87 with the bell alone. At z = 3.0 m: 2.8 and 4.0.

This is the rule "never write a zero" for a sensor.

THE LIKELIHOOD FIELD (AMCL default) does not follow the beam at all. It takes the end point of the beam and looks up the distance to the nearest wall in a prepared table. Fast and smooth, but it can look through walls.

MANY BEAMS ARE NOT INDEPENDENT. Neighbouring beams hit the same wrong chair. Multiplying 360 of them makes the filter far too sure. Programs use only some beams (AMCL: 60 by default, December 2026) or take the product to a power below 1.

In the program use the sum of logarithms, otherwise the product becomes 0 in the computer.`,
  );
  await fig(s, A + 'C3_part2_G11_beam.png', 'Curve of the probability over the measured distance: a low slope at the left, a high bell at 3 metres, a column at the largest range of 5 metres');
  eqc(s, 'g11beam', 5.7, 4.75, 7.03, 1.3, 16);
  src(s, `Model: ${cites('thrun2005')}, chapter 6. AMCL settings: ${cites('nav2_amcl')}, December 2026`, 5.7, 6.3, 7.03);

  // ──────────────── G12
  s = D.deep(
    'C3.G12',
    'Text left',
    'Two bells multiplied give a bell',
    [
      'Where the rule for the gain comes from, with one number.',
      'The guess is a bell with middle a and variance A. The sensor gives a bell with middle z and variance R. Bayes says: multiply.',
      'In the exponent stand two parabolas (times −½). Their sum is a parabola again, so the product is a bell again.',
      'Compare the factors of x² and of x. The result is the second line: certainties are added, and K = A / (A + R) appears by itself.',
    ],
    `COMPLETE THE SQUARE
The exponent of a bell is -1/2 times (x - a)^2 / A. The factor -1/2 is the same everywhere, so we leave it out:
(x - a)^2 / A + (x - z)^2 / R = x^2 (1/A + 1/R) - 2x (a/A + z/R) + rest.
It must be equal to (x - m)^2 / P + rest = x^2 / P - 2 x m / P + rest.

Factor of x^2: 1/P = 1/A + 1/R, so P = A R / (A + R) = (1 - K) A.
Factor of x: m / P = a/A + z/R, so m = (a R + z A) / (A + R) = a + A / (A + R) (z - a).

CHECK with the wall: a = 2.00, A = 0.01, z = 2.12, R = 0.0025: 1/P = 100 + 400 = 500, P = 0.002, sigma = 0.0447 m, m = 2.096.

THE OTHER WAY to the same result: look for the K for which the variance of a + K (z - a) is smallest. For independent errors with the mean zero this variance is (1 - K)^2 A + K^2 R, with its minimum at K = A / (A + R). This way needs no bells: the Kalman filter is then the best LINEAR estimator for any noise with known variances. With bells it is the best of all. (If the two errors are correlated, the term 2 K (1 - K) times their covariance is added, and the best K is another one.)`,
  );
  eqc(s, 'g12prod', 5.7, 1.35, 7.03, 1.2, 23);
  eqc(s, 'g12res', 5.7, 2.75, 7.03, 1.25, 19);
  D.table(
    s,
    [
      ['The wall of C3.3', 'Variance', '1 / variance'],
      ['Guess: 2.00 m ± 10 cm', 'A = 0.0100 m²', '100'],
      ['Sensor: 2.12 m ± 5 cm', 'R = 0.0025 m²', '400'],
      ['**Result: 2.096 m ± 4.5 cm**', '**P = 0.0020 m²**', '**500**'],
    ],
    { x: 5.7, y: 4.25, w: 7.03, colW: [3.13, 2.2, 1.7], fs: 16.5, rowH: [0.48, 0.55, 0.55, 0.55] },
  );

  s = D.deep(
    'C3.G12',
    'Title only',
    'The same filter with several numbers',
    null,
    `THE MATRIX FORM
This is the form in books and libraries. It is the program with eight lines: the numbers became tables.

x = x + step becomes x = F x (plus the known command B u, if there is one).
P = P + MOVE^2 becomes P = F P F^T + Q: the table is moved along and grows.
K = P / (P + SENSE^2) becomes K = P H^T (H P H^T + R)^-1. The -1 is the division for tables.
x = x + K (z - x) becomes x = x + K (z - H x).

H translates the state into what the sensor would show. State = (place, speed), the sensor reports only the place: H = (1, 0). H is a small simulator of the sensor.

UNITS: K translates units of the measurement into units of the state. For the speed of the cart K has the unit 1/s, for a sensor in centimetres and a state in metres K is about 0.01. "Between 0 and 1" is true only for K H, and only in simple cases.

HOW EXPENSIVE? robot_localization has 15 numbers in the state: tables of 15 x 15. A small computer does this hundreds of times per second.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 0.9);
  D.txt(s, 'Predict', { x: 0.85, y: 1.35, w: 1.3, h: 0.9, fontSize: 18, bold: true, color: X.T, valign: 'middle' });
  D.eq(s, 'C3_part2_eq_kfp', 2.2, 1.35, { fs: 20, w: 10.3, h: 0.9 });
  D.card(s, 0.6, 2.37, 12.13, 0.9);
  D.txt(s, 'Correct', { x: 0.85, y: 2.37, w: 1.3, h: 0.9, fontSize: 18, bold: true, color: X.A, valign: 'middle' });
  D.eq(s, 'C3_part2_eq_kfu', 2.2, 2.37, { fs: 20, w: 10.3, h: 0.9 });
  D.table(
    s,
    [
      ['Letter', 'Plain words', 'For the cart', 'Where it comes from'],
      ['**x**', 'the state: all unknown numbers', 'place and speed', 'the filter'],
      ['**P**', 'squared widths, and how the errors are correlated', 'a table of 2 × 2', 'the filter'],
      ['**F**', 'what happens by itself in one step', 'place grows by speed × time', 'physics'],
      ['**H**', 'what the sensor would show if x were true', 'only the place', 'the kind of sensor'],
      ['**Q**', 'how much the world can surprise the model', 'somebody pushes the cart', 'trying (C3.3)'],
      ['**R**', 'how noisy the sensor is', '5 cm, squared', 'measuring'],
    ],
    { x: 0.6, y: 3.45, w: 12.13, colW: [1.0, 5.2, 3.3, 2.63], fs: 15.5, rowH: [0.42, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46] },
  );

  s = D.deep(
    'C3.G12',
    'Text left',
    'Where the formulas for P and K come from',
    [
      'The covariance matrix is the average of error times error, for errors with the mean zero. Everything follows from this sentence.',
      '**Predict:** the error is moved by F and gets a new random part w with covariance Q.',
      '**Correct:** for any K the new covariance is the sum in the second card.',
      '**Choose K** so that the sum of the squared widths, the trace of P, is smallest. Set the derivative to zero: this is the Kalman gain.',
      'With this K the long form shortens to (I − KH)P.',
    ],
    `DERIVATION
Error before: e = x_true - x. After the correction: e+ = x_true - x - K (z - H x), with z = H x_true + v. So e+ = (I - K H) e - K v.
e and v are independent, so P+ = (I - K H) P (I - K H)^T + K R K^T. This is Joseph's form. It holds for every K.

Derivative of the trace: -2 P H^T + 2 K (H P H^T + R) = 0, which gives K = P H^T S^-1.

WHY JOSEPH'S FORM IN PROGRAMS? It is a sum of two terms that cannot become negative, and it holds also when K is not the best one. In exact arithmetic the result is never negative. With the rounding of a computer there is no guarantee, but it is less sensitive than the short form, which can lose symmetry and positive widths after many steps. Other ways: square root filters, or P = (P + P^T) / 2 after each step.

No bells were needed, only variances. With bells the same formulas give the complete posterior distribution.

CONDITIONS: the model is linear, w and v have the mean zero and are independent from step to step. A constant error breaks the condition.`,
  );
  eqc(s, 'g12moveP', 5.7, 1.35, 7.03, 1.6, 19);
  eqc(s, 'g12joseph', 5.7, 3.1, 7.03, 1.15, 19);
  eqc(s, 'g12opt', 5.7, 4.4, 7.03, 1.35, 19);
  src(s, `Original paper: ${cites('kalman1960')}. Derivations with examples: ${cites('labbe2015')}`, 5.7, 6.0, 7.03);

  s = D.deep(
    'C3.G12',
    'Text left',
    'The program for place and speed',
    [
      'The filter that found the speed of the cart. You can use it for any linear problem: change only the tables.',
      'G says how an unknown acceleration changes place and speed within one step. Q = G Gᵀ q² follows from it.',
      'Start with a large P if you know nothing: here ± 1 m and ± 1 m/s.',
      'The second number of the state is the speed. No line of the program measures it. It gets its value through K, and K gets it from the off-diagonal numbers of P.',
    ],
    `CODE
The program was run with the simulated cart of C3.3: dt = 0.1 s, sensor 5 cm. It gives the numbers of the main slides (speed error 0.14 m/s on average over 500 drives).

THE THREE LINES TO CHANGE for another problem: F, H and the noise numbers.

FOR A PERSON IN A ROOM: state (x, y, vx, vy), F and Q as blocks for x and y, H picks x and y. That is the filter in C3.8.

WHEN dt CHANGES from step to step (it does on a real robot), F, G and Q must be calculated again in every step. A forgotten dt is a common mistake.

A MISSING MEASUREMENT: only do the predict line.

np.linalg.inv is fine for small tables. For larger ones use np.linalg.solve.`,
  );
  D.code(
    s,
    `import numpy as np

dt, q, r = 0.1, 1.0, 0.05       # s, m/s2, m
F = np.array([[1, dt], [0, 1]])
G = np.array([[dt**2 / 2], [dt]])
Q = G @ G.T * q**2
H = np.array([[1.0, 0.0]])      # only the place
R = np.array([[r**2]])
x, P = np.zeros(2), np.eye(2)

def step(x, P, z):
    x, P = F @ x, F @ P @ F.T + Q      # predict
    S = H @ P @ H.T + R
    K = P @ H.T @ np.linalg.inv(S)
    x = x + K @ (z - H @ x)            # correct
    return x, (np.eye(2) - K @ H) @ P

for z in measured:              # list of places
    x, P = step(x, P, np.array([z]))`,
    5.7, 1.35, 7.03, 5.2, 14.5,
  );

  // ──────────────── G13
  s = D.deep(
    'C3.G13',
    'Text left',
    'Add certainties instead of uncertainties',
    [
      'A second way to write the same filter. It is short when many sensors report at once.',
      'The inverse of P is called the **information matrix Y**. Large numbers mean: well known.',
      'A measurement only **adds**: a small table to Y and a small vector to y. The order does not matter.',
      'At the wall: 100 + 400 = 500.',
      '“I know nothing” is Y = 0. In the usual form P would be infinite.',
      'The factor graph adds up exactly such tables.',
    ],
    `THE INFORMATION FILTER
y = Y x is called the information vector. To get the state back, solve Y x = y.

EXAMPLE with one number: Y = 1/0.10^2 = 100, y = 100 x 2.00 = 200. The laser adds 400 and 400 x 2.12 = 848. Together Y = 500, y = 1048, x = 1048/500 = 2.096, sigma = 1/sqrt(500) = 4.47 cm.

THE CONDITION is as always: the measurements are independent. If two robots exchange their estimates, the common past would be added twice. Covariance intersection (C3.G16) is the careful answer.

THE PRICE: the prediction is now expensive, because it needs an inversion. And one does not see the state directly.

CONNECTION TO C3.9: each spring adds J^T Sigma^-1 J to the large table. If the past is not removed, the table stays almost empty. If old places are removed (marginalised), it gets filled.`,
  );
  eqc(s, 'g13def', 5.7, 1.35, 7.03, 0.95, 21);
  eqc(s, 'g13upd', 5.7, 2.42, 7.03, 1.05, 20);
  eqc(s, 'g13num', 5.7, 3.6, 7.03, 1.0, 17);
  D.table(
    s,
    [
      ['', 'Kalman filter (x, P)', 'Information form (y, Y)'],
      ['Predict', '[[k|easy]]', 'needs an inversion'],
      ['Correct', 'needs an inversion', '[[k|easy: add]]'],
      ['Know nothing', 'P very large', '[[k|Y = 0]]'],
    ],
    { x: 5.7, y: 4.8, w: 7.03, colW: [1.7, 2.6, 2.73], fs: 15.5, rowH: [0.42, 0.42, 0.42, 0.42] },
  );
  src(s, `More: ${cites('thrun2005')}, chapter 3`, 5.7, 6.6, 7.03);

  // ──────────────── G14
  s = D.deep(
    'C3.G14',
    'Text left',
    'The extended filter for a robot with beacons',
    [
      'The formulas behind the exercise.',
      'The guess goes through the true curve f. Only P uses the **tangent**: F is the table of all derivatives (the Jacobian of A2).',
      'The robot drives d and turns. θₘ is the direction in the middle of the step. F says: a direction error moves the place sideways.',
      'H says how the distance r to the beacon at place b changes. The zero means: turning on the spot does not change it.',
      'Take new tangents in every step.',
    ],
    `EKF FOR THE EXERCISE
State (x, y, theta). f: x + d cos(theta_m), y + d sin(theta_m), theta + turn, with theta_m = theta + turn / 2.
Derivative of x' with respect to theta: -d sin(theta_m) = -dy. This is the -dy in F of estimate.py.
h: r = sqrt((x - bx)^2 + (y - by)^2). Derivative with respect to x: (x - bx) / r.

ANGLES: the difference of two angles must be brought into the range -180 to +180 degrees before the correction. A forgotten wrap is a classic mistake: 359 degrees minus 1 degree is -2, not 358.

WHEN IT FAILS: large direction errors (the banana), a beacon very near (H changes quickly, and at the distance zero H divides by zero: skip the measurement), a wrong start.

ITERATED EKF: take a new tangent at the corrected place and calculate the SAME correction again: x(i+1) = x_pred + K_i (z - h(x_i) - H_i (x_pred - x_i)). x_pred and P_pred stay those of the prediction, and P is calculated once at the end. (Whoever repeats the usual correction with the new x and the new P counts one measurement several times.) Each round is a Gauss-Newton step, the bridge to C3.9.

ERROR-STATE FILTERS for drones and legged robots store the error in a small vector and the rotation as a quaternion or a matrix (A2). That keeps the tangent good.`,
  );
  eqc(s, 'g14ekf', 5.7, 1.35, 7.03, 1.25, 19);
  eqc(s, 'g14F', 5.7, 2.8, 7.03, 1.75, 17);
  D.table(
    s,
    [
      ['Direction known to', 'Points inside the 95% ellipse'],
      ['± 5°', '94%'],
      ['± 15°', '76%'],
      ['± 30°', '47%'],
    ],
    { x: 5.7, y: 4.8, w: 7.03, colW: [3.0, 4.03], fs: 16, rowH: [0.42, 0.42, 0.42, 0.42] },
  );

  s = D.deep(
    'C3.G14',
    'Text left',
    'Test points instead of a tangent',
    [
      'The **unscented** filter needs no derivatives.',
      'Take a few test points that have the same middle and covariance as the guess: for n unknowns 2n + 1 points.',
      'Send each one through the true curve f. Calculate the middle and the covariance of the results.',
      'At ± 30° this gives the right middle, 3.49 m, and the ellipse contains 93% of the points. The tangent gives 4.00 m and 47%.',
      'But the result is still one hill. The banana itself is not described.',
    ],
    `THE UNSCENTED TRANSFORM (Julier and Uhlmann)
Points: the middle and, for each column of the root of P, one step in both directions. The root is a Cholesky factor. kappa is a free number. Here n = 2 (distance and direction) and n + kappa = 3, so the points lie 1.73 sigma away.

The picture: distance 4 m with sigma 10 cm, direction 0 with sigma 30 degrees. The result is a place (x, y).
Inside the ellipse for 5, 10, 15, 20, 30 degrees: tangent 94, 88, 76, 64, 47 percent. Test points 95, 94, 94, 93, 93 percent.

THE COMPLETE FILTER in five steps:
1. Test points of x and P, send them through f. Middle and covariance, plus Q: this is the prediction.
2. New test points X_i of the prediction, send them through h: Z_i.
3. z_exp = sum w_i Z_i. S = sum w_i (Z_i - z_exp)(Z_i - z_exp)^T + R.
4. C = sum w_i (X_i - x)(Z_i - z_exp)^T. K = C S^-1.
5. x = x + K (z - z_exp). P = P - K S K^T.
The book prints them as formulas.

COST: about the same order as the EKF. For n = 15 there are 31 points per step.

For n larger than 3, kappa = 3 - n is negative and the covariance can lose its meaning. Libraries use the scaled version with alpha, beta and kappa.`,
  );
  await fig(s, A + 'C3_part2_G14_unscented.png', 'Left: the narrow ellipse of the tangent misses the arc of points. Right: five black test points on the arc give a wide ellipse around the points');
  eqc(s, 'g14ukf', 5.7, 5.5, 7.03, 0.95, 15);
  src(s, `Method: ${cites('julier2004')}. Points: own simulation`, 5.7, 6.6, 7.03);

  s = D.deep(
    'C3.G14',
    'Text left',
    'The unscented transform as a program',
    [
      'A short function that sends a middle and a covariance through any curve. You can use it to check an extended filter.',
      'L is a root of (n + κ)P. Each column is the way from the middle to one test point.',
      'The points become the rows of a table. Y holds the points after the curve.',
      'The example is the picture before: distance 4 m ± 10 cm, direction ± 30°.',
      'For a complete filter use it twice: for the movement f and for the sensor h.',
    ],
    `CODE
The program was run: middle (3.488, 0.000), sigmas 0.73 and 1.82 m. The values from 400,000 random points are 3.488, 0.69 and 1.84.

THE LINE WITH reshape makes Y a table with one row for each point, also if the curve returns a single number (a sensor that measures one distance). Without it the program gives five numbers near 0 instead of one variance, and no error message. Checked with f(p) = p[0]: middle 4.0, variance 0.01.

np.linalg.cholesky gives a lower triangular L with L L^T = (n + kappa) P. The columns are the steps, so the rows of L.T are used.

If P is not positive any more (rounding errors), cholesky stops with an error. Make P symmetric first: P = (P + P.T) / 2.

ANGLES in the state or in the result need care: the middle of 359 and 1 degree is 0, not 180. Average the sine and the cosine.

COMPARE: the particle filter also sends points through the true curve, thousands at random. Here a few well chosen ones are enough, because only the middle and the covariance are wanted.`,
  );
  D.code(
    s,
    `import numpy as np

def unscented(f, x, P, kappa):
    n = len(x)
    L = np.linalg.cholesky((n + kappa) * P)
    X = np.vstack([x, x + L.T, x - L.T])
    w = np.full(2 * n + 1, 0.5 / (n + kappa))
    w[0] = kappa / (n + kappa)
    Y = np.array([f(p) for p in X]).reshape(len(X), -1)
    m = w @ Y
    return m, (w[:, None] * (Y - m)).T @ (Y - m)

def place(p):                 # distance, direction
    return p[0] * np.cos(p[1]), p[0] * np.sin(p[1])

x = np.array([4.0, 0.0])
P = np.diag([0.10, np.radians(30)]) ** 2
m, C = unscented(place, x, P, 1.0)
print(m, np.sqrt(np.diag(C)))   # 3.49 0.00  0.73 1.82`,
    5.7, 1.35, 7.03, 5.25, 14,
  );

  // ──────────────── G15
  s = D.deep(
    'C3.G15',
    'Text left',
    'Two numbers that test a filter',
    [
      'How to find out whether P fits to the real errors. The technical word is **consistency**.',
      '**NEES** needs the truth: squared error, measured in the sigmas of P. Expected value: the number of unknowns n.',
      '**NIS** needs only the measurements: squared surprise, measured in the sigmas of S. Expected value: the number of measured values m.',
      'Larger than expected: the filter reports too little uncertainty. Smaller: too much.',
      'One single value says little. Take averages over many steps and runs.',
    ],
    `NEES AND NIS
NEES: normalised estimation error squared. NIS: normalised innovation squared.
CONDITIONS: the errors form bells with the mean zero, the model is right, and the noise is independent from step to step. Then NEES follows a chi-square distribution with n degrees of freedom, NIS one with m. For other noise the expected values n and m still hold, but the limits do not.

ONE VALUE SAYS LITTLE: for n = 2 a single NEES lies between 0.10 and 5.99 in 90 percent of the cases.

AVERAGES: the average over M independent runs, times M, follows chi-square with M n degrees of freedom. For M = 50 and n = 2 the 95 percent range of the average is 1.48 to 2.59. NIS of one run with 100 steps and m = 1: 0.74 to 1.30.

The NIS values of one run are independent from step to step if the filter is right, so an average over time is allowed. The NEES values of one run are not independent. Average them over runs.

THE THIRD TEST: the surprises should have the mean zero and no connection from one step to the next. A constant error or a wrong model shows here first.`,
  );
  eqc(s, 'g15nees', 5.7, 1.35, 7.03, 1.0, 20);
  eqc(s, 'g15nis', 5.7, 2.5, 7.03, 1.0, 19);
  D.table(
    s,
    [
      ['Test', 'Needs the truth?', 'Expected', '95% range in our test'],
      ['NEES, 2 unknowns, 50 runs', 'yes', '2', '1.48 to 2.59'],
      ['NIS, 1 value, 100 steps', 'no', '1', '0.74 to 1.30'],
    ],
    { x: 5.7, y: 3.8, w: 7.03, colW: [2.8, 1.5, 1.05, 1.68], fs: 15.5, rowH: [0.6, 0.62, 0.62] },
  );
  D.txt(s, 'The ranges come from the chi-square table.', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `Tests: ${cites('barshalom2001')}`, 5.7, 6.3, 7.03);

  s = D.deep(
    'C3.G15',
    'Text left',
    'What the tests show for wrong noise numbers',
    [
      'The cart with place and speed. This time the simulation follows exactly the model of the filter, so the right numbers are known.',
      'Right numbers: NEES stays in its range in 99 of 100 steps.',
      'Sensor sigma three times too small: NEES and NIS are five to seven times too large.',
      'Three times too large: both are too small.',
      'NIS needs no truth. One run found these large mistakes in 97 to 100% of the cases. Small ones need more data.',
    ],
    `THE EXPERIMENT
1,000 runs of 100 steps for each row. The curve shows the average NEES of 50 runs for each step.

One run is enough for NIS: with the right numbers it leaves its 95 percent range in 5.1 percent of the runs, as expected. With the four wrong settings in 96.8 to 100 percent. These mistakes are large: a factor of three in sigma for the sensor, ten for the movement. A mistake of 10 percent would need far more steps.

READ THE LAST COLUMN of the table: the error of the place itself grows only from 3.4 to between 3.8 and 9.3 cm. Whoever looks only at the error does not see that the calculated width is wrong.

A LIMIT: a NIS that is too large says "something is wrong", but not what. Too small R, too small Q, outliers, a wrong model or a constant error all look similar. Look at the mean of the surprises and at their connection in time.

This is also a way to tune a filter: change Q until NIS is about right. Use other drives for the final test.`,
  );
  {
    const c = J.consistency,
      t = Array.from({ length: 100 }, (_, i) => i + 1);
    lines(s, t, [['right numbers', c.right.curve, 'k'], ['sensor “3 times as exact”', c.r_small.curve, 'a'], ['sensor “3 times as bad”', c.r_large.curve, 't'], ['lower limit', t.map(() => c.nees_bounds[0]), '8A949E'], ['upper limit', t.map(() => c.nees_bounds[1]), '8A949E']], 5.7, 1.3, 7.03, 2.55, {
      title: 'NEES, average of 50 runs (expected: 2)', leg: false, xt: 'Step', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 16, unit: 4, ls: 2.5,
      alt: 'Line chart: with right numbers the value stays near 2, with a too exact sensor it is about 11, with a too bad sensor about 1',
    });
    D.txt(s, '[[a|Sensor σ too small]]    [[k|right]]    [[t|sensor σ too large]]    grey: 95% range', { x: 5.7, y: 3.86, w: 7.03, h: 0.35, fontSize: 14, align: 'center' });
    const f = (n, k) => [n, c[k].nees.toFixed(1), c[k].nis.toFixed(2), (100 * c[k].rms).toFixed(1) + ' cm'];
    D.table(s, [['Noise numbers in the filter', 'NEES', 'NIS', 'Error'], f('right', 'right'), f('sensor 3 times too small', 'r_small'), f('sensor 3 times too large', 'r_large'), f('movement 10 times too small', 'q_small'), f('movement 10 times too large', 'q_large')], {
      x: 5.7, y: 4.35, w: 7.03, colW: [3.4, 1.15, 1.15, 1.33], fs: 14.5, rowH: [0.37, 0.37, 0.37, 0.37, 0.37, 0.37],
    });
  }

  s = D.deep(
    'C3.G15',
    'Text left',
    'The test as a program',
    [
      'A few lines that belong into every filter. They run on the real robot, because they need no truth.',
      'Collect NIS after each prediction, before the correction.',
      'After n steps compare the average with its 95% range.',
      'If the average is too large: look for outliers, then for a constant error, then for noise numbers that are too small.',
      'With a gate, store all NIS values **before** the gate, and count the ignored measurements.',
    ],
    `CODE
The program was run with the cart of C3.G12. Right numbers: 5 percent of the runs leave the range. With the assumed sensor noise divided by three: all runs.

chi2.ppf gives the limits. The degrees of freedom are n times the number of values in one measurement.

THE GATE CUTS THE TAIL: calculate the average from the values before the gate. If only the accepted ones are used and everything beyond 3 sigma is missing, the average of the rest is slightly below 1 (0.97 for one value). A narrow gate of 2 sigma gives 0.77. Then the usual limits are wrong.

ON A ROBOT use a window of the last 100 values instead of the whole drive. Send the value as a message and plot it together with the number of ignored measurements. Neighbouring windows share 99 values, and whoever tests again and again gets a false alarm now and then, about 5 percent of the time with these limits. So take wider limits for an alarm. What the robot does then is a decision of its designers: slow down, stop, or call a person.`,
  );
  D.code(
    s,
    `from scipy.stats import chi2

nis = []
for z in measured:
    x, P = F @ x, F @ P @ F.T + Q      # predict
    v = np.array([z]) - H @ x          # surprise
    S = H @ P @ H.T + R
    nis.append(v @ np.linalg.solve(S, v))
    K = P @ H.T @ np.linalg.inv(S)     # correct
    x, P = x + K @ v, (np.eye(2) - K @ H) @ P

n, m = len(nis), len(v)
low, high = chi2.ppf([0.025, 0.975], n * m) / n
if not low < np.mean(nis) < high:
    print("P does not fit to the surprises")`,
    5.7, 1.35, 7.03, 4.4, 14.5,
  );
  D.card(s, 5.7, 5.9, 7.03, 0.75);
  D.txt(s, 'F, H, Q, R, x and P are the tables of C3.G12.', { x: 5.95, y: 5.9, w: 6.55, h: 0.75, fontSize: 16.5, valign: 'middle' });

  // ──────────────── G16
  s = D.deep(
    'C3.G16',
    'Title only',
    'What a zero means in each message',
    null,
    `CONVENTIONS OF THE MESSAGES (common_interfaces, branch rolling, read in December 2026)
sensor_msgs/Imu: "If you know the covariance ... fill it in. A covariance matrix of all zeros will be interpreted as covariance unknown". And: if there is no estimate for one of the data elements (e.g. your IMU does not produce an orientation estimate), set element 0 of the associated covariance matrix to -1.
sensor_msgs/MagneticField: all zeros = unknown.
sensor_msgs/Range: the field variance, 0 is interpreted as unknown.
sensor_msgs/NavSatFix: position_covariance_type: 0 unknown, 1 approximated, 2 diagonal known, 3 known.
nav_msgs/Odometry with PoseWithCovariance and TwistWithCovariance: 6 x 6 numbers, nothing is said about zeros.

THE RECEIVER DECIDES. robot_localization checks the first element of the Imu covariances for -1 and ignores this part of the message. For the values that it fuses in a correction, a variance below 1e-9 is replaced by 1e-9 (in ekf.cpp and ukf.cpp). The very first measurement does not go through this line: it is copied into the state and into P as it is, also with a zero (filter_base.cpp). A note appears in the diagnostics if print_diagnostics is switched on; it is off by default. So "unknown" becomes "almost perfect". Its documentation says that the values must not be zero, and that a small number, 1e-6, is added to a zero. The program that we read does it with 1e-9. In such a case believe the program.

Messages change slowly, programs faster. Check both for your version.`,
  );
  D.table(
    s,
    [
      ['Message', 'How the noise is written', 'All zeros mean', 'Other rule'],
      ['Imu', 'three tables of 3 × 3', '**unknown**', 'first number −1: this value is not measured'],
      ['MagneticField', 'one table of 3 × 3', '**unknown**', ''],
      ['Range', 'one variance', '**unknown**', ''],
      ['NavSatFix (satellites)', 'one table of 3 × 3', 'see the extra field', 'a field says: unknown, approximated, known'],
      ['Odometry', 'two tables of 6 × 6', 'nothing is written', 'ask the author of the driver'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.8, 3.0, 2.4, 3.93], fs: 17, rowH: [0.5, 0.62, 0.5, 0.5, 0.62, 0.62] },
  );
  D.txt(
    s,
    ['**In the formula, zero is a perfect sensor. In most of these messages, zero is an agreement: “I do not know.”** The receiving program has to translate.', 'The filter node of robot_localization corrects with a tiny number instead of a zero. So an unknown noise is treated as an almost perfect sensor. Fill in measured values.'],
    { x: 0.6, y: 5.0, w: 12.13, h: 1.5, fontSize: 18, paraSpaceAfter: 7 },
  );
  src(s, `Read in December 2026: ${cites('ros2_common_interfaces', 'robot_localization_data')}`);

  s = D.deep(
    'C3.G16',
    'Text left',
    'The settings file of the filter node',
    [
      'A complete example for a robot with wheels and an inertial sensor. You can copy it.',
      'Each sensor has 15 switches, in five rows of three.',
      '**two_d_mode** keeps height, roll and pitch at zero.',
      '**world_frame: odom** means: this node gives a smooth answer that may drift. The place on the map comes from AMCL.',
      'The names odom0 and imu0 are fixed, the topic names after them are yours.',
    ],
    `THE FILE
The choice of switches follows the setup guide of Nav2: wheels vx, vy, turning speed; inertial sensor turning speed.

ORDER OF THE 15 SWITCHES: x, y, z; roll, pitch, yaw; vx, vy, vz; turning speeds about x, y, z; accelerations ax, ay, az.

RULES FROM THE DOCUMENTATION
If the wheels report both place and speed from the same counters, use the speed.
Do not blow up a covariance to switch a value off. Use the switch.
Two sources for the same absolute value, for example two directions: this works if both use the same zero direction and have good covariances. If they drift apart, the estimate jumps between the two. Then use the differential mode for the poorer one: only its changes are used.

FIRST TESTS, on free ground, nobody near the robot, one person at the emergency stop:
1. The robot stands still: the estimate must stay.
2. Turn the robot slowly to the left by 90 degrees with the remote control. Does the estimate turn by about +90 degrees? Do not turn it by hand: a hand does not belong to a wheel whose motor is switched on.
3. Drive a square, also with the remote control. Does it close better than with the wheels alone?

THE NOISE OF THE MOVEMENT is the parameter process_noise_covariance, a table of 15 x 15. Tune it as in C3.3.`,
  );
  D.code(
    s,
    `ekf_filter_node:
  ros__parameters:
    frequency: 30.0
    two_d_mode: true
    odom_frame: odom
    base_link_frame: base_link
    world_frame: odom
    odom0: wheel_odometry
    odom0_config: [false, false, false,  # x y z
                   false, false, false,  # directions
                   true,  true,  false,  # vx vy vz
                   false, false, true,   # turning
                   false, false, false]  # accelerations
    imu0: imu/data
    imu0_config:  [false, false, false,
                   false, false, false,
                   false, false, false,
                   false, false, true,
                   false, false, false]`,
    5.7, 1.35, 7.03, 5.05, 14,
  );
  src(s, `Setup guide: ${cites('nav2_ekf')}. Documentation: ${cites('robot_localization_data')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C3.G16',
    'Text left',
    'Two sources that share an error',
    [
      'What to do if two estimates are not independent, for example two nodes that both use the wheels.',
      'We simulated two estimates with ± 10 cm each. A large part of the error is common to both.',
      'The usual fusion reports ± 7.1 cm. The real error is 9.0 cm.',
      '**Covariance intersection** is a careful rule for unknown connections. ω between 0 and 1 is chosen so that the result is as narrow as possible.',
      'Best of all: fuse the raw sensors once, in one filter.',
    ],
    `SHARED ERRORS
The simulation, 200,000 cases: common error 8 cm, own errors 6 cm, together 10 cm for each source. Average of both: 9.0 cm. The usual formula for independent sources: 10 / sqrt(2) = 7.1 cm. The truth is inside the reported 95 percent range in 88 percent of the cases.

Covariance intersection with two equal covariances gives the same covariance again: 10 cm. It does not claim any gain. The truth is inside in 97 percent of the cases. It is never too optimistic, whatever the connection is, as long as each source alone is right.

With unequal ellipses it does help: one source knows x well, the other one y.

CHOICE OF OMEGA: minimise the trace or the determinant of P. One number, a simple search.

WHERE IT IS NEEDED: robots that exchange estimates (E1). A gets news from B, which came from A two steps before. Without care the robots talk each other into certainty.`,
  );
  bars(s, ['each source', 'usual: reported', 'usual: real', 'careful rule'], [10, 7.1, 9.0, 10], 5.7, 1.35, 7.03, 3.6, { title: 'Sigma in cm: two sources with a common error', cols: [HX.g, HX.a, HX.i, HX.k], hi: 12.5, fmt: '0.0', lf: 15, alt: 'Column chart: each source 10 cm, reported by the usual fusion 7.1 cm, real error 9.0 cm, covariance intersection 10 cm' });
  eqc(s, 'g16ci', 5.7, 5.15, 7.03, 1.0, 15);
  src(s, `Method: ${cites('julier1997')}. Numbers: own simulation`, 5.7, 6.35, 7.03);

  // ──────────────── G17
  s = D.deep(
    'C3.G17',
    'Text left',
    'How many guesses do the work?',
    [
      'A number that says when to draw a new crowd.',
      'After weighing, a few heavy guesses can carry almost the whole weight. The **effective number** counts how many equal guesses would be worth the same.',
      'All N weights equal: it is N. One guess has all the weight: it is 1. The wheel of C3.4 with eight guesses: 5.2.',
      'Common rule: draw again only when it is below **half** of N. In our building this was necessary in 24 of 249 steps.',
    ],
    `EFFECTIVE NUMBER
N_eff = 1 / sum of the squared weights, for weights with the sum 1. It is an estimate from Kong, Liu and Wong (1994).

The wheel: 6, 22, 3, 30, 9, 18, 4, 8 percent: sum of squares 0.1914, N_eff 5.2.

THE CHART: the drive of C3.4 with 3,000 guesses. Every time the curve falls below 1,500 the crowd is drawn again and the value jumps back to 3,000. At the start this happens often: most guesses are at wrong places.

WHY NOT DRAW ALWAYS? Each drawing removes different guesses and makes copies. If the robot stands still and the filter draws in every step, the crowd becomes one single guess without any new information.

If nothing is drawn, the weights must be kept and multiplied in the next step (first part of the formula).

N_eff CAN FOOL YOU: if all guesses are at equally wrong places, all weights are equal and N_eff = N. It measures how the weight is divided among the guesses, not whether the filter is right. For the kidnapped robot look at the average weight.`,
  );
  {
    const v = J.drawing.neff,
      t = v.map((_, i) => i + 1);
    lines(s, t, [['effective number', v, 'a'], ['half of 3,000', t.map(() => 1500), 'g']], 5.7, 1.35, 7.03, 3.9, { title: 'Effective number of guesses during the drive (3,000 guesses)', xt: 'Step', xu: 50, xf: '0', x0: 0, x1: 250, lo: 0, hi: 3000, unit: 500, fmt: '#,##0', ls: 2, alt: 'Line chart: the effective number falls again and again below 1,500 and jumps back after each drawing, more often at the start' });
  }
  eqc(s, 'g17w', 5.7, 5.4, 7.03, 0.95, 18);
  src(s, `Effective number: ${cites('kong1994')}. Rule: ${cites('arulampalam2002')}. Drive: own simulation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C3.G17',
    'Text left',
    'Drawing with equal distances, as a program',
    [
      'The wheel with many arms in five lines. It works for any number of guesses.',
      '**cumsum** puts the fields of the wheel side by side on a line from 0 to 1.',
      'The arms have equal distances. Only one random number is needed.',
      'With equal weights every guess survives. If each guess were drawn independently, only 63% of them would.',
      'The last line protects against rounding: the sum of the weights can be 0.9999.',
    ],
    `CODE
The program was run. With 1,000 equal weights: 1,000 different guesses. With independent drawing (r.choice): 63 percent, that is 1 - 1/e.
With the wheel of C3.4 every guess is drawn either floor(8 w) or ceil(8 w) times.

In the short program of C3.4 we used r.choice, because it is one line. For a real filter use this function.

THE COST is proportional to N. np.searchsorted needs N log N, a simple loop only N.

AFTER THE DRAWING all weights are equal again. Then the next move spreads the copies.

LINK TO C4.G10: the number of guesses can be calculated from the spread of the crowd (KLD sampling, Fox). It counts how many cells of the map contain guesses. Many cells: many guesses.

HOW MANY FOR THE START? This is another question: at least one guess must stand near the robot. If one random guess in 1,000 falls near enough, N guesses miss it with the probability 0.999^N. For 95 percent success: N = ln 0.05 / ln 0.999 = 2,995. In the building of C3.4 2,000 guesses found the robot in 83 percent of the runs and 5,000 in 99 percent. (Success also needs the right choice between the two rooms.)`,
  );
  D.code(
    s,
    `import numpy as np

def draw(w, r):                # weights with sum 1
    n = len(w)
    arms = (r.random() + np.arange(n)) / n
    k = np.searchsorted(np.cumsum(w), arms)
    return np.minimum(k, n - 1)

r = np.random.default_rng(0)
x = r.uniform(0, 10, 1000)     # guesses
w = np.exp(-0.5 * ((x - 4) / 0.5) ** 2)
w = w / w.sum()                # weigh
if 1 / np.sum(w**2) < len(w) / 2:
    x = x[draw(w, r)]          # draw again
    w = np.full(len(x), 1 / len(x))`,
    5.7, 1.35, 7.03, 4.35, 15,
  );
  D.card(s, 5.7, 5.85, 7.03, 0.8);
  D.txt(s, 'Heavy guess with weight w: it gets n·w copies, rounded up or down.', { x: 5.95, y: 5.85, w: 6.55, h: 0.8, fontSize: 16.5, valign: 'middle' });
  src(s, `First particle filter with drawing: ${cites('gordon1993')}`, 5.7, 6.7, 7.03);

  s = D.deep(
    'C3.G17',
    'Text left',
    'Why many unknowns are costly',
    [
      'The reason why drones do not use a crowd for all their unknowns.',
      'An experiment: 1,000 guesses, then one measurement that is five times as exact as the spread of the guesses.',
      'With one unknown, 222 guesses do the work. With three only 7, with five only 1.4.',
      'The second and the third unknown each divide the number by almost six. To keep it, the crowd must grow by about this factor **for each new unknown**.',
      'Way out: guesses only for the difficult unknowns, a Kalman filter for the rest.',
    ],
    `THE CURSE OF DIMENSIONALITY AGAIN
Own calculation: guesses from a bell with sigma 1 for each unknown, measurement with sigma 0.2 for each unknown, median of 400 cases. N_eff: 222, 40, 7.0, 2.6, 1.4, 1.1, 1.1, 1.0.

READ THE NUMBERS WITH CARE. From row to row they are divided by 5.6, 5.7, 2.7, 1.9, 1.2 and 1.05. The first two steps show the real price, five to six. After that the number comes close to 1, and it cannot fall below 1, so it hides the rest. It also does not say whether the one heavy guess is good. We looked: with one unknown every crowd of 1,000 had a guess within two sigma of the truth, with five unknowns about one crowd in three, with six one in ten, with eight almost none (400 crowds each).

THE MIXED METHOD is called Rao-Blackwellised particle filter. FastSLAM: guesses for the path of the robot, and for each guess small Kalman filters for the landmarks. GMapping (C4) uses one grid map per guess.

A BETTER PROPOSAL also helps: move the guesses with the measurement in mind, not only with the wheels.

A PARADOX: a sensor that is too exact is bad for a particle filter. If the laser has a sigma of 1 cm and the nearest guess is 5 cm away, all weights are almost zero. Programs therefore make the laser artificially worse (sigma 10 to 20 cm).`,
  );
  bars(s, J.unknowns.one_look.map((q) => q[0]), J.unknowns.one_look.map((q) => +q[1].toFixed(q[1] < 20 ? 1 : 0)), 5.7, 1.35, 7.03, 4.3, { title: 'Guesses that do the work, out of 1,000', xt: 'Number of unknowns', col: HX.a, hi: 260, fmt: 'General', alt: 'Column chart: 222 guesses for one unknown, 40 for two, 7 for three, 2.6 for four, then almost 1' });
  D.card(s, 5.7, 5.8, 7.03, 0.8);
  D.txt(s, 'x, y and direction: thousands of guesses. **15 unknowns: hopeless.**', { x: 5.95, y: 5.8, w: 6.55, h: 0.8, fontSize: 17, valign: 'middle' });

  // ──────────────── G18
  s = D.deep(
    'C3.G18',
    'Text left',
    'A gate that has the shape of the uncertainty',
    [
      'The gate for two or more numbers at once. You need it for people, beacons and landmarks.',
      'A person walks to the right. After a second without a detection the speed error makes the ellipse long.',
      'A is 120 cm away and possible. B is only 52 cm away and very unlikely.',
      'So measure the distance **in sigmas**. d² is called the squared Mahalanobis distance, the same calculation as NIS.',
      'For two numbers the limit for 99% is 9.21, for one number 6.63.',
    ],
    `MAHALANOBIS DISTANCE
nu is the surprise (detection minus prediction), S its expected covariance. In the picture the sigmas are 60 cm along the way and 15 cm across.
A: (1.2 / 0.6)^2 = 4.0. B: (0.52 / 0.15)^2 = 12.0.

LIMITS from the chi-square table for 95 and 99 percent:
1 number: 3.84 and 6.63
2 numbers: 5.99 and 9.21
3 numbers: 7.81 and 11.34

The rule "3 sigma" for one number is d^2 < 9, that is 99.7 percent.

FOR THE ASSIGNMENT with several people use d^2 plus the logarithm of the determinant of S as cost. The second part matters when a track may also stay without a detection, or when the tracks compete for one detection: a very uncertain track finds every distance small and would win too often. The sum of the second parts is constant only if every track gets exactly one detection AND all detections of a track have the same noise, so that S depends only on the track. If the detections differ (a near person is measured better than a far one), S is different for every pair. Example with two tables: S = diag(4, 100) has the determinant 400, S = diag(101, 101) has 10,201. The logarithms are 5.99 and 9.23. The difference of 3.24 can decide.

In a program: set the cost of forbidden pairs to a large number, and remove these pairs after the assignment.`,
  );
  await fig(s, A + 'C3_part2_G18_mahalanobis.png', 'A long flat ellipse around the expected place. Point A lies 120 cm ahead inside it, point B only 52 cm to the side outside of it');
  eqc(s, 'g18maha', 5.7, 4.25, 7.03, 1.05, 24);
  D.txt(s, 'ν: detection minus prediction. S: its expected covariance.', { x: 5.7, y: 5.45, w: 7.03, h: 0.4, fontSize: 15.5, color: X.G });
  src(s, `More: ${cites('barshalom2001')}`, 5.7, 6.1, 7.03);

  s = D.deep(
    'C3.G18',
    'Text left',
    'The assignment for real pictures',
    [
      'What changes when people appear, disappear or are missed.',
      'The number of tracks and of detections differ. Then the table is not square. The function gives as many pairs as fit.',
      'A forbidden pair gets a very large cost. After the assignment such pairs are thrown away.',
      'What remains: detections without a track (candidates) and tracks without a detection (lost).',
      '**ByteTrack** does this twice: first with the good boxes, then the remaining tracks with the boxes of low score.',
    ],
    `CODE
The program was run with the example: track 1 gets detection 0, track 0 stays without a detection (it is 3 m from the nearest free one), detection 1 starts a candidate.

THE ALGORITHM: SciPy uses a modified Jonker-Volgenant algorithm without initialisation. The work grows with the third power of the size in the worst case. For 100 people this is milliseconds.
The Hungarian method of Kuhn (1955) solves the same problem.

BIG INSTEAD OF INFINITE: SciPy accepts inf, but if no complete assignment without inf exists, it stops with an error. A large number like 1e6 avoids this.

OTHER WAYS: JPDA does not decide, but uses all detections in the gate, weighted by probability. Multiple hypothesis tracking keeps several decisions open for a while, like a crowd of guesses.

APPEARANCE: DeepSORT-like trackers add the difference of two embedding vectors to the cost.`,
  );
  D.code(
    s,
    `import numpy as np
from scipy.optimize import linear_sum_assignment

tracks = np.array([[0.0, 0.0], [2.0, 1.0]])  # tracks
found  = np.array([[2.1, 1.1], [0.0, 3.0]])  # found
GATE = 1.0                                   # metres

d = np.linalg.norm(tracks[:, None] - found, axis=2)
cost = np.where(d < GATE, d, 1e6)
pairs = [(int(i), int(j))
         for i, j in zip(*linear_sum_assignment(cost))
         if d[i, j] < GATE]
print(pairs)        # [(1, 0)]: track 1, detection 0`,
    5.7, 1.35, 7.03, 3.75, 14,
  );
  D.table(
    s,
    [
      ['Left over', 'What the tracker does'],
      ['detection without a track', 'new candidate'],
      ['track without a detection', 'only predict, count the missing pictures'],
    ],
    { x: 5.7, y: 5.25, w: 7.03, colW: [3.0, 4.03], fs: 15.5, rowH: [0.38, 0.4, 0.4] },
  );
  src(s, `Algorithm: ${cites('crouse2016', 'scipy_lsa')}. Second round: ${cites('zhang2022')}`, 5.7, 6.62, 7.03);

  s = D.deep(
    'C3.G18',
    'Title only',
    'One number for a tracker: MOTA, IDF1, HOTA',
    null,
    `SCORES
The table uses the simulation of the main part: 30 minutes, 5 people.

MOTA counts mistakes per picture: missed, ghosts, exchanges. There are 3,000 person-pictures per minute and only 45 exchanges, so exchanges hardly count. The method without a filter gets 0.81 and looks almost as good as the best one.
IDF1 looks for the best fixed pairing between people and numbers over the whole minute and asks: in which part of the time was it the right number? Here the method without a filter falls to 0.28.
HOTA combines both: the geometric mean of detection quality and association quality, averaged over several limits for "at the right place". We did not calculate it.

MEMORY OF 6 SECONDS: MOTA falls because of the ghosts, IDF1 even rises a little. The two scores rank the methods differently. Before you compare trackers, decide what a mistake costs in your application.

Our values follow the definitions with a limit of 50 cm between track and person. Public benchmarks use boxes in the picture. Do not compare the numbers with them.`,
  );
  eqc(s, 'g18mota', 0.6, 1.35, 5.95, 1.15, 17);
  eqc(s, 'g18idf', 6.78, 1.35, 5.95, 1.15, 17);
  {
    const f = (k, n) => [n, String(Math.round(J.tracker[k].n)), J.tracker[k].mota.toFixed(2), J.tracker[k].idf1.toFixed(2)];
    D.table(s, [['Method (one minute, 5 people)', 'Numbers given', 'MOTA', 'IDF1'], f('last', 'Nearest old place, no filter'), f('kf5', 'Kalman filter, memory 0.5 s'), f('kf20', 'Kalman filter, memory 2 s'), f('kf60', 'Kalman filter, memory 6 s')], {
      x: 0.6, y: 2.75, w: 12.13, colW: [5.0, 2.6, 2.3, 2.23], fs: 17, rowH: [0.45, 0.5, 0.5, 0.5, 0.5],
    });
  }
  D.txt(
    s,
    [
      '**MOTA** counts mistakes per picture. 45 exchanged numbers per minute hardly change it. **IDF1** asks whether a person keeps the same number. Here the first method falls to 0.28.',
      '**HOTA** (2021) combines both questions. Report at least two scores, and say what a mistake costs in your application.',
    ],
    { x: 0.6, y: 5.4, w: 12.13, h: 1.25, fontSize: 17, paraSpaceAfter: 5 },
  );
  src(s, `Definitions: ${cites('bernardin2008', 'ristani2016', 'luiten2021')}`);

  // ──────────────── G19
  s = D.deep(
    'C3.G19',
    'Text left',
    'The drawing of a factor graph',
    [
      'The names that you find in papers and programs, and the formula behind the springs.',
      '**Circles** are variables: unknown places. **Squares** are factors: one for each measurement.',
      'A factor touches only the variables in its measurement: wheels two neighbours, satellites one, a loop two distant ones. The start factor holds the graph in place.',
      'hₖ is the expected measurement. The norm with Σ is the squared error in sigmas.',
      'Solved step by step with the second line (C4.G4).',
    ],
    `NAMES
A factor graph describes a product: the probability of all variables is proportional to the product of all factors. With bells, minus the logarithm of the product is a sum of squares. The largest probability is the smallest sum. This is called the MAP estimate (maximum a posteriori).

WHAT HOLDS THE GRAPH IN PLACE? With wheels and loops only, the whole graph can be shifted and turned without changing any spring: three free directions, and the table J^T W J cannot be inverted. This is a common error message for beginners ("indeterminant linear system"). A start factor removes all three. One satellite place, as at x2 in the drawing, removes only the shift: the graph can still turn around this point. Two satellite places far apart are enough again.

GAUSS-NEWTON: r all residuals, J their derivatives, W = Sigma^-1 the stiffness. For rotations the step is added on the manifold (A2). Levenberg-Marquardt adds a little to the diagonal and takes smaller steps when the start is bad.

THE FILTER IS A SPECIAL CASE: remove (marginalise) all old variables after each step, and the graph gives the Kalman filter. iSAM2 keeps them and updates only the affected part.

C4.G4 calculates the same for a small map, C4.G5 the robust version.`,
  );
  await fig(s, A + 'C3_part2_G19_names.png', 'Five circles x0 to x4 in a row, connected by small squares for the wheels. A square for the start, one for satellites at x2, and one that connects x4 with x0');
  eqc(s, 'g19map', 5.7, 3.95, 7.03, 1.15, 16);
  eqc(s, 'g19gn', 5.7, 5.2, 7.03, 0.95, 18);
  src(s, `Drawing: ${cites('kschischang2001')}. For robots: ${cites('dellaert2017')}`, 5.7, 6.35, 7.03);

  s = D.deep(
    'C3.G19',
    'Title only',
    'The square with GTSAM',
    null,
    `CODE
The program was run with GTSAM 4.3.0 (free, BSD licence). Install: pip install gtsam. On some systems pip has no ready package. Then use conda or build it.

THE STORY: a robot drives a square. Its wheels report after each side 2.05 m and a turn of 1.60 rad (91.7 degrees). At the end the camera says: "I am back at the start."

BEFORE: the last point is at (0.12, -0.11). AFTER: (0.00, 0.00). The four turns were corrected by about 1.7 degrees each. Error of the graph: 51.9 before, 0.66 after.

The sides are still 2.05 m: nothing contradicts them.

THE LAST ARGUMENT of each factor is its noise model: sigmas for x, y and the angle.

UNCERTAINTY: gtsam.Marginals(graph, result).marginalCovariance(2) gives the covariance of corner 2: here 9 cm, 8 cm and 2.3 degrees.

Other libraries: Ceres (inside slam_toolbox), g2o. In ROS 2 the package fuse builds graphs from sensor messages.`,
  );
  D.code(
    s,
    `import gtsam
from gtsam import Pose2, BetweenFactorPose2, PriorFactorPose2
sigmas = gtsam.noiseModel.Diagonal.Sigmas
wheels = sigmas([0.05, 0.05, 0.05])          # x, y, angle
camera = sigmas([0.02, 0.02, 0.02])
graph, guess = gtsam.NonlinearFactorGraph(), gtsam.Values()

graph.add(PriorFactorPose2(0, Pose2(0, 0, 0), camera))   # start
guess.insert(0, Pose2(0, 0, 0))
side = Pose2(2.05, 0, 1.60)                  # from the wheels
for i in range(1, 5):
    graph.add(BetweenFactorPose2(i - 1, i, side, wheels))
    guess.insert(i, guess.atPose2(i - 1).compose(side))
back = BetweenFactorPose2(4, 0, Pose2(0, 0, 0), camera)
graph.add(back)                              # the camera

solver = gtsam.LevenbergMarquardtOptimizer(graph, guess)
result = solver.optimize()`,
    0.6, 1.3, 8.3, 5.2, 14.5,
  );
  D.table(
    s,
    [
      ['Corner', 'Wheels', 'Graph'],
      ['1', '2.05, 0.00', '2.05, 0.00'],
      ['2', '1.99, 2.05', '2.05, 2.05'],
      ['3', '−0.06, 1.93', '0.00, 2.05'],
      ['4', '[[a|0.12, −0.11]]', '[[k|0.00, 0.00]]'],
    ],
    { x: 9.15, y: 1.3, w: 3.58, colW: [0.88, 1.4, 1.3], fs: 14.5, rowH: [0.42, 0.46, 0.46, 0.46, 0.46] },
  );
  D.txt(s, ['You can copy this program for your own graph.', 'Each **graph.add** is one spring. Each **guess.insert** is one unknown place with a start value.'], { x: 9.15, y: 3.85, w: 3.58, h: 2.5, fontSize: 16, paraSpaceAfter: 7 });
  src(s, `Library: ${cites('gtsam_github')}`, 0.6, 6.62, 8);

  s = D.deep(
    'C3.G19',
    'Text left',
    'Between filter and graph: the smoother',
    [
      'A way to correct the past also with a Kalman filter.',
      'First run the filter forwards and store all results. Then go **backwards** and correct each place with what came later. This is the Rauch-Tung-Striebel smoother of 1965.',
      'For the cart the error of the place becomes half as large, the error of the speed a third.',
      'It needs the whole drive, so it is good for recorded data.',
      'For straight models it gives the same result as a factor graph.',
    ],
    `SMOOTHER
300 simulated drives of the cart. Filter: place 3.4 cm, speed 0.145 m/s. Smoother: 1.7 cm and 0.048 m/s. The first and the last second were not counted.

WHY SO MUCH BETTER? The filter knows only the past. At a ramp it needs some time. The smoother also sees what comes after the ramp.

ONE STEP BACK: C = P_k F^T (predicted P)^-1, then x_k = x_k + C (x_smooth(k+1) - x_predicted(k+1)).

FIXED LAG: a robot can also wait half a second and give a smoothed answer for this moment. Many camera and inertial systems do this with a graph of the last 5 to 20 pictures (sliding window).

THE CHOICE
only the present, fast: filter
present and a short past: sliding window
whole path, recorded data: smoother or graph
wheels closing loops: graph, because a loop connects distant times. The backward pass cannot use it.

USE IT to make a reference: the smoothed result of a recorded drive is a good "truth" for testing the filter.`,
  );
  {
    const q = J.smoother;
    bars(s, ['filter', 'smoother'], [100 * q.place_filter, 100 * q.place_smoother].map((v) => +v.toFixed(1)), 5.7, 1.35, 3.4, 3.7, { title: 'Error of the place (cm)', cols: [HX.a, HX.k], hi: 4.4, fmt: '0.0', alt: 'Column chart: filter 3.4 cm, smoother 1.7 cm' });
    bars(s, ['filter', 'smoother'], [100 * q.speed_filter, 100 * q.speed_smoother].map((v) => +v.toFixed(0)), 9.33, 1.35, 3.4, 3.7, { title: 'Error of the speed (cm/s)', cols: [HX.a, HX.k], hi: 18, fmt: '0', alt: 'Column chart: filter 14 cm per second, smoother 5 cm per second' });
  }
  D.table(
    s,
    [
      ['You want', 'Take'],
      ['only the present, fast', 'a filter'],
      ['the whole path of a recorded drive', 'a smoother or a graph'],
      ['to use recognised places', 'a graph'],
    ],
    { x: 5.7, y: 5.2, w: 7.03, colW: [4.2, 2.83], fs: 15, rowH: [0.34, 0.34, 0.34, 0.34] },
  );
  src(s, `Method: ${cites('rauch1965')}. Numbers: own simulation, 300 drives`, 5.7, 6.66, 7.03);

  // ──────────────── G21 (C3.G20 is in part 1)
  await require('./C3_part2_deck_slides_one_thing_deeper.js')(H);
};
