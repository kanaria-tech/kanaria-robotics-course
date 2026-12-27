// The Go deeper part of lecture A0 (A0.G1 to A0.G10). Loaded by A0_deck.js.
// Numbers: A0_deep_numbers.py. Pictures: A0_figures_go_deeper.py.
module.exports = async (H, { key, E }) => {
  const { D, X, A, G, src } = H;
  let s;
  // formula cards in the left column: [[name, y, h, size], ...]
  const eqs = (s, list, x = 0.6, w = 4.75) =>
    list.forEach(([n, y, h, fs]) => {
      D.card(s, x, y, w, h);
      D.eq(s, E + n, x + 0.12, y, { fs: fs || 20, w: w - 0.24, h });
    });
  const wide = (s, n, y, h, fs = 24) => {
    D.card(s, 0.6, y, 12.13, h);
    D.eq(s, E + n, 0.8, y, { fs, w: 11.7, h });
  };
  // two or three cards side by side: [heading, [paragraphs], colour]
  const cards = (s, list, y, h, fs = 16.5) => {
    const w = (12.13 - 0.2 * (list.length - 1)) / list.length;
    list.forEach(([head, t, c], i) => {
      const x = 0.6 + i * (w + 0.2);
      D.card(s, x, y, w, h);
      D.txt(s, head, { x: x + 0.25, y: y + 0.12, w: w - 0.5, h: 0.42, fontSize: 18.5, bold: true, color: c, valign: 'middle' });
      D.txt(s, t.map((q) => ({ t: q })), { x: x + 0.25, y: y + 0.62, w: w - 0.5, h: h - 0.7, fontSize: fs, paraSpaceAfter: 6 });
    });
  };

  D.deepOpener(
    [
      ['A0.G1', 'Linear maps, other axes, determinant', 'What a matrix can do, and what it does to areas'],
      ['A0.G2', 'One answer, many, or none', 'Rank, inverse and pseudo-inverse'],
      ['A0.G3', 'Eigenvectors: do it again and again', 'What is left after many rounds'],
      ['A0.G4', 'Gradient, chain rule, Jacobian', 'All slopes at once, calculated and not tried'],
      ['A0.G5', 'Singular values: when small errors grow', 'Condition number, with the arm as example'],
      ['A0.G6', 'Least squares from the beginning', 'A right angle, and weights'],
      ['A0.G7', 'Bells, clouds, and how errors travel', 'Covariance, tested by simulation'],
      ['A0.G8', 'Numbers in a computer', 'Precision, time stamps, the best small step'],
      ['A0.G9', 'When does the improving loop arrive?', 'The limit of the step, and Newton’s method'],
      ['A0.G10', 'Powers, e and logarithms', 'And the one differential equation to know'],
    ],
    `GO DEEPER (for self-study, not part of the 200 minutes)
Written for readers who want the general statement behind the pictures, or who need it for the Go deeper parts of other lectures.
Rotations and poses are in A2.G2 and A2.G3, solvers for arms in A2.G5, the Jacobian of any arm in A2.G9, ellipses and damping in A2.G10, calibration in A3.G15, accuracy of time steps in C2.G1. They are not repeated here.
Bold letters are vectors, capital letters are matrices, T at the top right means: rows and columns swapped.`,
  );

  // ───────────────────────────── A0.G1
  s = D.deep(
    'A0.G1',
    'Title only',
    'Linear: the sum may be taken before or after',
    null,
    `LINEAR MAPS
Definition: A(a u + b v) = a A u + b A v for all numbers a, b and all vectors u, v. Consequence: if you know what A does to the axes, you know everything. The columns are the images of the axes.
Every matrix is a linear map, and every linear map between spaces of finite dimension is a matrix, once axes are chosen.
TEST with the arm: pencil(10, 20) = (32.69, 10.97), pencil(20, 40) = (26.29, 19.83). Twice the angles, but not twice the place. So the arm as a function of its angles is not linear, and no matrix can describe it for all angles. For small changes a matrix is good enough: the Jacobian, A0.G4.
A shift p + t is not linear either: zero goes to t. With one more number in the vector it becomes a matrix again, see A2.G3.`,
  );
  wide(s, 'linear', 1.35, 1.05, 28);
  cards(
    s,
    [
      ['Linear', ['Turn, stretch, mirror, lean, flatten.', 'Knowing where the axes go is enough: the images of the axes are the columns.', 'The origin stays where it is.'], X.S],
      ['Not linear', ['A shift by 5 cm: zero does not stay zero. A larger matrix repairs this, see A2.G3.', 'The arm: angles (10°, 20°) give (32.7, 11.0). Twice the angles give (26.3, 19.8), not (65.4, 22.0).'], X.A],
      ['Almost linear', ['Every smooth function, if you look at small changes only.', 'Then its matrix is the Jacobian, see A0.G4. Most methods in robotics are built on this.'], X.T],
    ],
    2.6,
    3.05,
  );
  key(s, 'A matrix is the complete description of a linear map, **once the axes are chosen**.', 5.85, 0.75);

  s = D.deep(
    'A0.G1',
    'Text left',
    'The same map, seen from other axes',
    [
      'The map stretches everything by 2 along the first link, at 37°. It makes the ellipse out of the circle.',
      'In the axes of the link its table is simple. In the axes of the paper the same map has four other numbers.',
      '**B** holds the new axes as columns. It takes new numbers and gives old ones.',
      'The same in both tables: determinant 2, sum of the diagonal 3, eigenvalues 2 and 1. They belong to the map.',
    ],
    `CHANGE OF BASIS
B has the new axes as columns, written in the old ones. B takes new numbers and gives old numbers. Read the product from the right: new numbers, to old numbers, do the map, back to new numbers.
EXAMPLE: stretch by 2 along the first link, which stands at 37 degrees (0.8, 0.6). In the axes of the link this is the table with 2 and 1 on the diagonal. In the axes of the table it is the matrix with 1.64, 0.48, 0.48, 1.36.
Check: it maps (16, 12) to (32, 24), twice as long, and leaves (-3, 4) as it is.
For a rotation the inverse of B is its transpose.
The determinant (2), the trace (3) and the eigenvalues (2 and 1) are the same in both tables. They belong to the map, not to the axes.
Used in the course: covariance from sensor axes to robot axes, inertia, stiffness of a hand.`,
  );
  eqs(s, [['basis', 5.6, 1.0, 16]]);
  await H.fig(s, A + 'A0_G1_two_axes.png', 'The same ellipse twice: a circle stretched by 2 along the first link; on straight axes the matrix is 1.64, 0.48, 0.48, 1.36, on the axes of the link it is 2, 0, 0, 1', {
    key: 'The four entries belong to **the map and the axes**.',
  });

  s = D.deep(
    'A0.G1',
    'Text left',
    'The determinant is the new area of one square',
    [
      'One square of the paper becomes a parallelogram. Its area is the **determinant**.',
      '**Minus** means that the picture is mirrored: the way from red to green now goes to the right.',
      '**Zero** means flattened. There is no way back.',
      'For a rotation it is always +1. A table that should be a rotation and has −1 contains a mirror, often because two axes were swapped.',
    ],
    `DETERMINANT
In space it is the volume of one cube.
det(AB) = det A det B: two machines multiply the areas. det(A inverse) = 1 / det A.
A small determinant does not mean "almost flat": 0.01 times the identity has the determinant 0.0001 and is perfectly easy to undo. The right measure is the condition number, A0.G5.
Practice: after estimating a rotation from points, the sign must be checked. The Kabsch method corrects it, see D1.`,
  );
  eqs(s, [['det', 5.6, 1.0, 17]]);
  await H.fig(s, A + 'A0_G1_area.png', 'Four maps of one square with their determinants: stretch 2, lean 1, mirror −1, flatten 0', {
    key: 'Size: how much the area grows. **Sign: mirrored or not.**',
  });

  // ───────────────────────────── A0.G2
  s = D.deep(
    'A0.G2',
    'Title only',
    'A x = b: how many answers are there?',
    null,
    `RANK
The rank is the number of independent columns, equally the number of independent rows.
THE EXACT RULE: write b as one more column beside A. If this raises the rank, the conditions contradict each other, and there is no answer. If not, there is exactly one answer when the rank equals the number of unknowns, and infinitely many when it is smaller.
Few conditions can contradict each other, too: x + y + z = 1 and x + y + z = 2.
Example 1: 2 x1 + x2 = 5 and x1 + 3 x2 = 10. Determinant 5, one answer: (1, 3).
Example 2: rows (1, 2) and (2, 4). The second condition repeats the first. Rank 1. For b = (5, 10) all points on a line are answers, for b = (5, 11) there is none.
In programs: do not calculate the inverse to solve a system. Use a solver (numpy.linalg.solve, for symmetric positive matrices Cholesky). It is faster and more exact.
Robotics: more motors than needed gives many answers (A2.G6). More measurements than unknowns usually contradict each other a little, because each one has an error. Then there is no exact answer, and we take the best one (A0.G6). If they fit exactly, there is one answer: the three points (0, 1), (1, 3), (2, 5) lie on the line y = 2x + 1.
THE FIRST ROW OF THE TABLE is about small movements, J d = e with the Jacobian J of A0.G4. The arm as a whole is not linear. Its pencil reaches (10, 20) with two postures: (22.4, 102.0) and (104.4, -102.0) degrees.`,
  );
  wide(s, 'solve', 1.35, 1.45, 23);
  D.table(
    s,
    [
      ['Does b fit? How large is the rank?', 'Answers', 'Where robots meet it'],
      ['b fits, rank = number of unknowns', 'exactly one', 'a small step of the hand, arm with a bend'],
      ['b fits, rank is smaller', 'infinitely many', 'seven joints for one pose of the hand'],
      ['The conditions contradict each other', 'none; take the best', 'a hundred measurements with errors, two unknowns'],
    ],
    { x: 0.6, y: 3.0, w: 12.13, colW: [4.5, 3.0, 4.63], fs: 17, rowH: 0.62 },
  );
  key(s, 'The **rank** counts the directions that survive. “b fits” means: some x reaches b without any error.', 5.85, 0.75);

  s = D.deep(
    'A0.G2',
    'Text left',
    'Too few conditions: take the shortest answer',
    [
      'Two motors move one slide: a + 2b = 10. Every point of the line is an answer.',
      'The **pseudo-inverse** A⁺ picks the one with the smallest sum of squares: (2, 4). It stands at a right angle to the line.',
      'The first form is for independent rows. The second one is for independent columns: it gives the answer with the smallest error, see A0.G6.',
    ],
    `PSEUDOINVERSE
A = (1 2): A A^T = 5, so A+ = (1/5, 2/5)^T and the answer is (2, 4). Sum of the squares 20. The point (0, 5) has 25, the point (10, 0) has 100.
First formula: rows independent (wide matrix). Second formula: columns independent (tall matrix). In both cases Penrose's four conditions hold: A A+ A = A, A+ A A+ = A+, and both products are symmetric. They define A+ for every matrix. In the general case it is calculated from the singular values (A0.G5).
WARNING: "smallest sum of squares" depends on the units. Mixing metres and radians gives an answer that changes when you change the unit. Use weights.
Close to a loss of rank the numbers explode. Damping: A2.G10.`,
  );
  eqs(s, [['pinvwide', 4.35, 0.7, 17], ['pinvtall', 5.12, 0.7, 17], ['pinvnum', 5.89, 0.8, 14]]);
  await H.fig(s, A + 'A0_G2_shortest.png', 'The line a + 2b = 10 with the points (0, 5), (2, 4) and (10, 0); the arrow to (2, 4) stands at a right angle on the line', {
    key: 'The shortest answer has no part that changes nothing.',
    src: `Four conditions of the pseudo-inverse: ${D.cite('penrose1955')}`,
  });

  // ───────────────────────────── A0.G3
  s = D.deep(
    'A0.G3',
    'Text left',
    'Use the same machine again and again',
    [
      'The machine has the columns (2, 1) and (1, 2). We use it on twelve arrows, again and again.',
      'All twelve turn towards the [[a|orange diagonal]].',
      'Along this diagonal an arrow keeps its direction and becomes **3 times** longer. Across it, along the [[s|other diagonal]], it keeps direction and length.',
      'Directions that a machine does not turn are its **eigenvectors**. The factors are the **eigenvalues**.',
    ],
    `EIGENVECTORS, THE PICTURE
Start (1, 0): after one round (2, 1), then (5, 4), (14, 13), (41, 40). Angles 0, 26.6, 38.7, 42.9, 44.3 degrees.
All arrows are drawn with the same length. In truth they grow, almost by a factor of 3 in every round.
THE CONDITIONS: one eigenvalue must be larger in size than all others, and the start must have a part along its eigenvector.
Only arrows exactly on the other diagonal, such as (1, -1), do not turn towards the first one. There is none among the twelve in the picture: they stand at multiples of 30 degrees.
An arrow and its opposite have the same direction line, so some go to the upper right, others to the lower left.
"Eigen" is German for "own".`,
  );
  await H.fig(s, G + 'A0_G3_again_and_again.gif', 'Animation: twelve arrows are transformed four times by the same matrix and all turn towards the diagonal', {
    key: 'After many rounds, the direction with the **largest eigenvalue** wins.',
  });

  s = D.deep(
    'A0.G3',
    'Title only',
    'Eigenvalues decide what happens in the end',
    null,
    `EIGENVALUES
For a 2 x 2 matrix: lambda squared - (trace) lambda + det = 0. Here lambda squared - 4 lambda + 3 = 0, so 3 and 1.
SYMMETRIC matrices have real eigenvalues and eigenvectors at right angles. Covariance, inertia and J J^T are symmetric. Then the eigenvectors are the axes of an ellipse.
A ROTATION in the plane (other than by 0 or 180 degrees) turns every arrow. It has no real eigenvector. In space every rotation keeps one direction: its axis, eigenvalue 1.
COMPLEX eigenvalues mean that the state turns while it grows or shrinks. A6 uses this for loops that swing.
Not every matrix has a full set of eigenvectors: the leaning map with the columns (1, 0), (1, 1) has only one direction. The formula with V then does not exist. And although its only eigenvalue is 1, it moves (0, 1) further to the right in every round, without a limit. So "it stays or goes round" at |lambda| = 1 needs a full set of eigenvectors, as every symmetric matrix and every rotation has.
A negative eigenvalue turns the arrow to the opposite side in every round.`,
  );
  wide(s, 'eig', 1.35, 0.85, 24);
  wide(s, 'eignum', 2.35, 1.2, 21);
  wide(s, 'power', 3.7, 0.9, 22);
  cards(
    s,
    [
      ['|λ| below 1', ['Every round makes it smaller. An error dies out.'], X.OK],
      ['|λ| = 1', ['It stays, jumps to and fro, or goes round.'], 'B9770E'],
      ['|λ| above 1', ['It grows without a limit. A loop with such a value is unstable.'], X.A],
    ],
    4.75,
    1.45,
    17,
  );
  D.txt(s, 'V: eigenvectors as columns, a full set is needed. Λ: eigenvalues. Used in D1.G1 (planes), C4.G17 (blind directions), E1.G1 (agreement), A6 (stability).', { x: 0.6, y: 6.32, w: 12.13, h: 0.35, fontSize: 14, color: X.G });

  s = D.deep(
    'A0.G3',
    'Title only',
    'Example: thirty robots in two rooms',
    null,
    `TWO ROOMS (a small Markov chain)
In every hour one tenth of the robots in the hall go to the store, and two tenths of those in the store go to the hall. Columns: from the hall (0.9 stay, 0.1 go), from the store (0.2 go, 0.8 stay). Each column adds up to 1, because no robot disappears.
Eigenvalue 1 belongs to the state that does not change: 20 and 10. Check: 0.9 x 20 + 0.2 x 10 = 20.
The other eigenvalue, 0.7, says how fast the start is forgotten: the 10 robots too many become 7, 4.9, 3.43, 2.4 ...
These are mean numbers. Real robots are whole.
The same mathematics: the prediction step of a grid filter (C3), robots that agree on a value (E1.G1), page ranking.`,
  );
  D.card(s, 0.6, 1.35, 5.3, 1.35);
  D.eq(s, E + 'rooms', 0.7, 1.35, { fs: 19, w: 5.1, h: 1.35 });
  D.txt(
    s,
    [
      { t: 'Every hour, 1 of 10 robots in the **hall** goes to the store, and 2 of 10 in the **store** go to the hall. At the start all 30 are in the hall.' },
      { t: '**Eigenvalue 1:** a state that stays. 20 in the hall, 10 in the store.' },
      { t: '**Eigenvalue 0.7:** the difference from this state shrinks by the factor 0.7 in every hour: 10, 7, 4.9, 3.4 …' },
      { t: 'After 12 hours the start is almost forgotten: 0.14 robots too many.' },
    ],
    { x: 0.6, y: 2.9, w: 5.3, h: 3.6, fontSize: 17, paraSpaceAfter: 8 },
  );
  const rooms = [[30, 0]];
  for (let n = 0; n < 12; n++) {
    const [a, b] = rooms[n];
    rooms.push([0.9 * a + 0.2 * b, 0.1 * a + 0.8 * b]);
  }
  H.lines(s, rooms.map((_, i) => String(i)), [['hall', rooms.map((r) => r[0]), 't'], ['store', rooms.map((r) => r[1]), 'a']], 6.15, 1.35, 6.58, 5.2, { xu: 2, xf: '0', lo: 0, hi: 30, unit: 10, xt: 'Time (hours)', title: 'Robots in each room (mean)' });

  // ───────────────────────────── A0.G4
  s = D.deep(
    'A0.G4',
    'Text left',
    'All slopes together: the gradient',
    [
      'The gap depends on two angles. The **partial derivative** ∂g/∂q₁ is the slope if only q₁ changes. These are the slopes that our loop measures.',
      'Both slopes as one vector are the **gradient** ∇g. It points where the gap grows fastest. We go against it.',
      'On the map it stands at a right angle to the lines of equal gap.',
    ],
    `GRADIENT
The map shows the gap for every pair of angles, target (10, 20). Our start: (0, 90). The gradient there is (-0.390, -0.234) cm per degree, its length 0.455.
First order: g(q + d) is about g(q) + gradient times d. For a given length of d this is smallest if d points against the gradient.
The path of the loop is not a straight line to the target: each step looks only at the slope of the present place.
CONVENTION: here the gradient is a column. Many books on control write derivatives as rows. Check before you multiply.
The direction depends on the units of the axes: with one angle in degrees and one length in metres, "steepest" changes if you change a unit.`,
  );
  eqs(s, [['grad', 5.3, 1.3, 18]]);
  await H.fig(s, A + 'A0_G4_gradient.png', 'Map of the gap over the two angles with lines of equal gap; the gradient at the start and the way of the loop to the minimum', {
    key: 'Gradient: **direction and size of the steepest rise**.',
    src: 'Own calculation, target (10, 20), step 3.',
  });

  s = D.deep(
    'A0.G4',
    'Title only',
    'Chain rule: slopes multiply along the way, ways add up',
    null,
    `CHAIN RULE
The gap g depends on x and y, and x and y depend on the angles. If q1 changes a little, x changes by dx/dq1 times as much, and g by dg/dx times that. The same over y. Both ways add.
In matrix form: the row (dg/dx, dg/dy) times the Jacobian J.
NUMBERS at (0, 90), pencil (20, 15), target (10, 20), e = (-10, 5), length 11.18, e/|e| = (-0.894, 0.447). J per degree: rows (-0.2618, -0.2618) and (0.3491, 0). Then dg/dq1 = -(-0.894 x -0.2618 + 0.447 x 0.3491) = -0.390. The loop measured -0.390 as well: exact -0.39027, with steps of one degree -0.39025.
A neural network is a chain with many links. Going through it from the back to the front and keeping the intermediate results is called backpropagation: one pass gives the slopes for all numbers in the network. D0 shows it.`,
  );
  wide(s, 'chain', 1.35, 1.2, 25);
  cards(
    s,
    [
      ['In words', ['The shoulder turns. That moves the pencil in x and in y, and both change the gap.', 'Multiply along each way: angle → x → gap. Then add the ways.'], X.T],
      ['With numbers, at (0°, 90°)', ['Over x: 0.894 × (−0.262) = −0.234', 'Over y: −0.447 × 0.349 = −0.156', 'Together **−0.390** cm per degree. The loop measured the same by trying.'], X.A],
      ['Why it matters', ['Trying needs two calculations for each number: two billion for a network with a billion.', 'The chain rule gives all slopes in one pass from back to front. See D0.'], X.S],
    ],
    2.75,
    2.9,
  );
  key(s, 'Try to **check** a formula, calculate to be **fast**: compare both at a few places before you trust a gradient.', 5.85, 0.75);

  s = D.deep(
    'A0.G4',
    'Title only',
    'The Jacobian of the pencil: small turns to small steps',
    null,
    `JACOBIAN
Here with angles in radians, (x, y) the pencil, (xe, ye) the elbow. Column 1: what the shoulder does, turning about the origin. Column 2: what the elbow does, turning about the elbow. Turning a vector (a, b) by a quarter to the left gives (-b, a): that is each column.
At (37, 53): pencil (15.97, 27.04), elbow (15.97, 12.04). In mm per degree: column 1 (-4.72, 2.79), length 5.48. Column 2 (-2.62, 0.00), length 2.62. These are the results of experiment 3.
The gradient of the gap is -J^T times the unit vector of the error. Our loop is therefore an approximation of the "Jacobian transpose" method of robotics (Buss 2009): it measures the slopes by trying. Far from the target there is no visible difference. Close to it there is one, see A0.G9.
At the target itself the gap has no slope: its map has a sharp point there, like a funnel. Half of the squared gap is smooth everywhere, and gap times slope is its slope.
PER DEGREE: one radian is 57.3 degrees. So divide the numbers per radian by 57.3. The first column at (37, 53) is (-27.04, 15.97) cm per radian, that is (-0.472, 0.279) cm or (-4.72, 2.79) mm per degree.
A2.G5 compares the method with better solvers.
General arms, twists, forces: A2.G9.`,
  );
  H.formula(s, E + 'jac', '**(x, y)** is the pencil, **(xₑ, yₑ)** the elbow. The angles are in radians. Per degree: divide by 57.3.', 0.6, 1.35, 12.13, 1.35, { fs: 24, split: 7.4, size: 17 });
  cards(
    s,
    [
      ['Column by column', ['First column: the way of the pencil if only the shoulder turns. It stands at a right angle to the line shoulder to pencil.', 'Second column: the same for the elbow.'], X.T],
      ['At (37°, 53°), per degree', ['Shoulder (−4.7, 2.8) mm: **5.5 mm** long.', 'Elbow (−2.6, 0.0) mm: **2.6 mm** long.', 'Experiment 3 of the exercise gives the same.'], X.A],
    ],
    2.9,
    2.0,
    17,
  );
  wide(s, 'gradj', 5.05, 1.05, 22);
  src(s, `The loop of A0.6 approximates the Jacobian transpose method: ${D.cite('buss2009')}`, 0.6, 6.3);

  // ───────────────────────────── A0.G5
  s = D.deep(
    'A0.G5',
    'Text left',
    'Singular values: the longest and the shortest answer',
    [
      'Turn the joints a little, in all mixtures with √(Δq₁² + Δq₂²) = 1°. The pencil draws an **ellipse**.',
      'Its half axes are the **singular values** of J: the largest and the smallest factor from input to output.',
      'Elbow at 53°: 5.9 and 1.2 mm. Elbow at 5°: 6.6 and only 0.12 mm.',
      'Every matrix has them. U and V turn, Σ stretches.',
    ],
    `SINGULAR VALUES
A = U Sigma V^T: first turn (V^T), then stretch along the axes (Sigma), then turn again (U). Rotations here may contain a mirror.
Singular values are the roots of the eigenvalues of A^T A. For a symmetric matrix they are the absolute values of the eigenvalues.
Rank = number of singular values that are not zero. In a program: larger than a small limit.
Pseudo-inverse: A+ = V Sigma+ U^T, where every sigma above the limit becomes 1/sigma and the others become 0.
At (37, 0) the smaller value is exactly 0: the arm is stretched, the pencil cannot move outwards. A2.G10 goes on: manipulability, forces, damping.`,
  );
  eqs(s, [['svd', 5.55, 1.05, 17]]);
  await H.fig(s, A + 'A0_G5_ellipse.png', 'Two ellipses of the pencil for joint movements of one degree: elbow at 53 degrees and at 5 degrees', {
    key: 'A thin ellipse: **in one direction the hand hardly moves**.',
    src: `Own calculation, millimetres per degree. Method: ${D.cite('trefethen1997')}`,
  });

  s = D.deep(
    'A0.G5',
    'Title only',
    'The condition number: how much a small error can grow',
    null,
    `CONDITION
kappa = largest singular value divided by the smallest one. The bound holds for a square matrix that has an inverse, if only b has an error and A is exact. It is reached for the worst directions.
For least squares with independent columns the pseudo-inverse takes the place of the inverse, and the size of the residual enters the bound, too.
ARM: elbow at 53 degrees kappa = 4.8; at 5 degrees 55; at 1 degree 277; stretched infinite.
LAST COLUMN: the turns that J^-1 gives for 0.1 mm outwards, and where the pencil really goes with them. At 5 degrees these are 0.33 and -0.77 degrees, together (root of the squares) 0.83 degrees. In the strong direction 0.015 degrees are enough.
Why it fails close to the stretched arm: at 5 degrees only 0.33 mm are left to the outside, at 1 degree only 0.013 mm. J does not know this, because it is only the slope. For a whole millimetre at 5 degrees it asks for 8.3 degrees, and the pencil moves by only 0.23 mm.
RULE OF THUMB: with kappa = 10^k you can lose up to k digits. A computer has 16 digits, a sensor has three.
UNITS: kappa changes with the units if the rows or columns have different ones. Scale first, then judge.
Normal equations square the condition number: kappa(A^T A) = kappa(A) squared, if the columns of A are independent. Therefore programs use QR or the SVD for least squares.`,
  );
  wide(s, 'cond', 1.35, 1.25, 25);
  D.table(
    s,
    [
      ['Elbow', 'Largest and smallest', 'Condition κ', '0.1 mm outwards: turn, and real movement'],
      ['53°', '5.95 and 1.23 mm', '4.8', '0.08°, and it moves 0.10 mm'],
      ['5°', '6.64 and 0.12 mm', '55', '0.8°, and it moves 0.09 mm'],
      ['1°', '6.65 and 0.024 mm', '277', '4.2°, and it moves 0.09 mm **inwards**'],
      ['0°', '6.65 and 0 mm', 'infinite', 'impossible'],
    ],
    { x: 0.6, y: 2.8, w: 12.13, colW: [1.4, 3.2, 2.2, 5.33], fs: 17, rowH: 0.52 },
  );
  key(s, 'δ marks an error. With κ = 1,000, up to **three digits** can be lost. Scale the units first, then judge κ.', 5.6, 0.75);
  src(s, `Values per degree of joint movement, own calculation. Error bound: ${D.cite('trefethen1997')}`, 0.6, 6.5);

  // ───────────────────────────── A0.G6
  s = D.deep(
    'A0.G6',
    'Text left',
    'Least squares: the best line through too many points',
    [
      'A line has two numbers, but we have three points: (0, 1), (1, 3), (2, 4). No line meets all of them.',
      'The **residual** of a point is what is left over: measured value minus value of the line. We choose the line with the smallest sum of the **squares** of the residuals.',
      'Result: slope 1.5, height 1.17 at x = 0.',
      'The residuals add up to zero. Multiplied by x they do so, too.',
    ],
    `THE LINE
y = 1.5 x + 1.1667. Values on the line: 1.17, 2.67, 4.17. Residuals -0.17, +0.33, -0.17, sum of squares 0.1667.
Why squares? 1. The solution is one linear system. 2. If the errors are independent and bell-shaped with the same sigma, it is the line for which our measurements are most probable (maximum likelihood). That is not the same as "the most probable line": for this you would need to know which lines were probable before (C3.G11). 3. For independent errors of the same size and mean zero, no other linear and unbiased method has a smaller variance (Gauss and Markov).
Weakness: a wild value counts with its square. Remedies: median, robust weights (C3.G19), RANSAC (D1.G1).
The mean is the special case with one unknown: the number with the smallest sum of squared distances.`,
  );
  eqs(s, [['lsqnum', 5.35, 1.25, 17]]);
  await H.fig(s, A + 'A0_G6_line.png', 'Three points and the best line; the residuals are −0.17, 0.33 and −0.17', {
    key: 'The mean is least squares, too: **the number with the smallest squares to all readings**.',
  });

  s = D.deep(
    'A0.G6',
    'Title only',
    'Why it works: the residual stands at a right angle',
    null,
    `NORMAL EQUATIONS
A has one row for each measurement (here x and 1) and one column for each unknown. A x runs through a plane in the space of the measurements. The point of the plane that is closest to y is the foot of the perpendicular. So the residual is perpendicular to every column of A: A^T (y - A x) = 0.
Example: columns (0, 1, 2) and (1, 1, 1). Residual (-1/6, 1/3, -1/6). Products with both columns: 0 and 0.
A^T A is invertible exactly if the columns are independent. If all points have the same x, no slope can be found.
WEIGHTS: if the errors are independent, divide each row by its sigma, then solve as before. In matrix form (A^T W A) x = A^T W y with W = inverse covariance. This form also holds if the errors depend on each other. This one formula stands behind calibration (A3.G15), pose graphs (C4.G4) and the update of the Kalman filter (C3.G12).
Example with weights: 160 +- 2 and 163 +- 1 give (160 x 0.25 + 163 x 1) / 1.25 = 162.4, sigma = 1 / root(1.25) = 0.89. The simple mean 161.5 has sigma 1.12.`,
  );
  wide(s, 'lsq', 1.35, 0.95, 21);
  cards(
    s,
    [
      ['The picture', ['A has one row (x, 1) for each point. All values that lines can give form a plane.', 'The closest point of a plane is the foot of the perpendicular. So the residual has a right angle to every column of A.'], X.T],
      ['Readings of different quality', ['For independent errors: weight = 1/σ². A reading with half the σ counts four times.', '160 ± 2 mm and 163 ± 1 mm give **162.4 ± 0.9 mm**. The simple mean would be 161.5 ± 1.1 mm.'], X.A],
    ],
    2.5,
    2.3,
    17,
  );
  wide(s, 'weights', 4.95, 1.1, 21);
  D.txt(s, 'Goes on in A3.G15 (calibration), C3.G12 (Kalman filter) and C4.G4 (pose graph). In programs use QR or SVD: AᵀA squares the condition number.', { x: 0.6, y: 6.2, w: 12.13, h: 0.45, fontSize: 14.5, color: X.G });

  // ───────────────────────────── A0.G7
  s = D.deep(
    'A0.G7',
    'Title only',
    'Bell curve, variance, and why people divide by N − 1',
    null,
    `NORMAL DISTRIBUTION
p(x) is a DENSITY: probability for each millimetre. With sigma = 2 mm its height in the middle is 0.20 per mm. A density may be larger than 1. Only areas are probabilities.
CENTRAL LIMIT THEOREM: take many independent errors from the same distribution with a finite sigma. Their sum, shifted to mean zero and divided by its own sigma, comes closer and closer to a bell. The more lopsided the single errors are, the more of them you need.
For errors from different distributions there is a theorem, too, but with a stricter condition (Lindeberg): the more errors are added, the smaller the part of the variance that comes from rare, large single errors. That no single error dominates is not enough. Example: n errors, each is 1 with the probability 1/n and otherwise 0. No one dominates, but the sum is exactly 0 in 37% of the cases, for every large n. That is no bell.
VARIANCE: sigma squared. For independent errors variances add. This is the right angle of A0.5.
N - 1: the mean of the sample lies a little too close to the sample's own values. Own test with 200,000 samples of five values, true variance 4: dividing by 5 gives 3.2 on average, dividing by 4 gives 4.0. This is about the variance. The root of it, the standard deviation, is still a little too small on average: 1.88 and not 2. For describing just these five values, divide by 5.
In NumPy: std() divides by N, std(ddof=1) by N - 1. In the statistics module of Python: pstdev and stdev.
Heavy tails: real sensors have more wild values than the bell says. Therefore gates, medians and robust weights.`,
  );
  wide(s, 'gauss', 1.35, 1.3, 25);
  cards(
    s,
    [
      ['A density', ['μ is the mean. p(x) is probability **per millimetre**: for σ = 2 mm it is 0.20 per mm in the middle.', 'Only an area is a probability: from μ − σ to μ + σ it is 0.683.'], X.T],
      ['Why so often a bell?', ['The sum of many independent errors from the same distribution, with a finite σ, comes close to a bell.', 'It fails when one error dominates, or when σ is not finite.'], X.S],
      ['N or N − 1?', ['Estimate the variance 4 from five values: dividing by 5 gives 3.2 on average, dividing by 4 gives 4.0.', 'The mean of the same five values lies too close to them.'], X.A],
    ],
    2.85,
    2.75,
  );
  key(s, 'For independent errors the **variances** σ² add. The σ do not.', 5.8, 0.75);
  src(s, 'Own simulation: 200,000 times five values.', 0.6, 6.62);

  s = D.deep(
    'A0.G7',
    'Title only',
    'Covariance: errors that belong together',
    null,
    `COVARIANCE
The cloud of the pencil is long from the upper left to the lower right. If x is too small, y is usually too large. The product of the two differences is then usually negative.
C is symmetric. Diagonal: variances. Beside it: covariances. rho is the correlation, from -1 to 1.
Pencil at (37, 53) with 1 degree in each joint: sigma x = 5.4 mm, sigma y = 2.8 mm, rho = -0.87.
Let d be the distance vector of a point from the mean. If the cloud is a two-dimensional normal distribution, the ellipse d^T C^-1 d = k^2 holds 39% of the points for k = 1, 86% for k = 2, 98.9% for k = 3 (the formula is 1 - e^(-k^2/2)). For the bent cloud on the next slide these numbers are not right. For 95% take k = 2.45. The numbers 68, 95, 99.7 are only for one dimension. This is a common mistake in plots.
Axes of the ellipse: eigenvectors of C. Half axes: roots of the eigenvalues, here 5.9 and 1.2 mm.
In the course covariance is often called P (filters) or Sigma. Here C, so that nobody mixes it up with the sum sign.`,
  );
  H.formula(s, E + 'cov', '**pᵢ** are the points, **p̄** is their mean. **σ** is the spread along each axis, **ρ** the correlation, from −1 to 1.', 0.6, 1.35, 12.13, 1.4, { fs: 20, split: 7.6, size: 16 });
  D.table(
    s,
    [
      ['Pencil at (37°, 53°), 1° in each joint', 'Value', 'Meaning'],
      ['σ of x and of y', '5.4 mm and 2.8 mm', 'the spread along each axis'],
      ['Correlation ρ', '−0.87', 'x too small goes with y too large'],
      ['Half axes of the ellipse', '5.9 mm and 1.2 mm', 'roots of the eigenvalues of C'],
    ],
    { x: 0.6, y: 2.95, w: 12.13, colW: [4.9, 3.2, 4.03], fs: 17, rowH: 0.52 },
  );
  D.card(s, 0.6, 5.25, 12.13, 1.3);
  D.txt(s, [{ t: '**Careful with plots:** for a normal distribution in two dimensions the ellipse of 1σ holds only 39% of the points, 2σ 86%, 3σ 98.9%. For 95% it needs 2.45σ.' }, { t: 'The well-known 68, 95 and 99.7% are only right along one line.' }], { x: 0.85, y: 5.25, w: 11.65, h: 1.3, fontSize: 17, valign: 'middle', paraSpaceAfter: 4 });

  s = D.deep(
    'A0.G7',
    'Text left',
    'How errors travel through a formula',
    [
      'The angles have errors. Which errors has the pencil? Close to one posture the arm is almost linear, with the matrix J. So:',
      'We tested it with 100,000 dots. For errors of 1° the simulated numbers are 29.0, −13.1 and 7.8 mm²: the formula is right.',
      'For errors of 10° the cloud is **bent**. The mean lies 7 mm from the point without errors, and an ellipse no longer describes it.',
    ],
    `ERROR PROPAGATION
C_angles = 1 degree squared times the identity, J in mm per degree. J J^T = (29.1, -13.2; -13.2, 7.8). Simulation with 100,000 dots: (29.0, -13.1; -13.1, 7.8).
Root of the trace: root(29.1 + 7.8) = 6.07 mm: the "usual distance" of the exercise.
10 degrees: formula 2,912 and 777, simulation 2,771 and 813 mm squared; the mean is at (157.2, 264.2) and not at (159.7, 270.4), 6.7 mm away.
Same formula in the extended Kalman filter (C3.G14) and in the growth of the error of a driving robot (B1.G4).
When it bends too much: send some chosen points through the formula (unscented transform) or many random ones (Monte Carlo, particle filter C3.4). The GUM, the guide of the metrologists, describes the linear way and its limits.
The orange curves are the ellipses for 1 sigma and 2 sigma.`,
  );
  eqs(s, [['prop', 5.55, 1.05, 14]]);
  await H.fig(s, A + 'A0_G7_cloud.png', 'Left the cloud for errors of one degree with ellipses that fit; right the cloud for ten degrees, bent like a banana', {
    key: 'The formula holds **where the arm is almost linear**.',
    src: `Own simulation; 1,500 dots are drawn. Guide for measurements: ${D.cite('jcgm100-2008')}`,
  });

  // ───────────────────────────── A0.G8
  s = D.deep(
    'A0.G8',
    'Title only',
    'A computer keeps about 16 digits',
    null,
    `FLOATING-POINT NUMBERS
A float in Python has 53 binary digits. 0.1 has no finite binary form, like 1/3 in decimals.
Spacing of the numbers around 1: 2.2e-16 with 64 bit, 1.2e-7 with 32 bit.
TIME STAMPS: seconds since 1970 are about 1.8 billion at the end of 2026. With 64 bit the spacing there is 0.24 microseconds. With 32 bit it is 128 seconds: a time stamp in a 32-bit float is useless. A clock that starts at zero and runs in 32 bit has steps of 8 ms after one day. ROS 2 keeps whole seconds and nanoseconds as integers.
ADDING UP: one million times 0.1 in 32 bit, one after the other, gives 100,958 in place of 100,000. In 64 bit the error is about a millionth.
The bound for one operation holds for 64 bit, rounding to the nearest number, as long as the result is neither too large (above 1.8e308) nor too small (below 2.2e-308) for the format.
Rule: do not compare calculated decimals with ==. Use abs(a - b) < limit or math.isclose. Near zero isclose needs abs_tol.
Cancellation: the difference of two almost equal numbers has few right digits.`,
  );
  H.formula(s, E + 'eps', '**fl( )** is what a 64-bit number stores, if the result is not extremely large or small. The circle: plus, minus, times or divided by.', 0.6, 1.35, 12.13, 0.95, { fs: 20, split: 7.0, size: 16 });
  D.code(s, `>>> 0.1 + 0.1 + 0.1 == 0.3\nFalse\n>>> 0.1 + 0.1 + 0.1\n0.30000000000000004\n>>> from math import isclose\n>>> isclose(0.1 + 0.1 + 0.1, 0.3)\nTrue`, 0.6, 2.45, 5.0, 2.7, 15);
  D.table(
    s,
    [
      ['Distance to the next number', '64 bit', '32 bit'],
      ['at 1', '0.0000000000000002', '0.0000001'],
      ['seconds of one day', '0.00000000001 s', '8 ms'],
      ['seconds since 1970', '0.24 µs', '**128 s**'],
    ],
    { x: 5.85, y: 2.45, w: 6.88, colW: [2.9, 2.28, 1.7], fs: 15, rowH: 0.65 },
  );
  key(s, 'Never store a time stamp in a **32-bit float**, and do not compare calculated decimals with ==.', 5.4, 0.8);
  src(s, `Own calculation with NumPy. Rounding: ${H.cites('goldberg1991', 'python_float')}`, 0.6, 6.4);

  s = D.deep(
    'A0.G8',
    'Text left',
    'The best small step is not the smallest one',
    [
      'A slope by trying needs a step h. If h is large, the curve bends in between. If it is tiny, the two values agree in almost all digits, and their difference is garbage.',
      '**One side** (upper formula): here best near h = 10⁻⁸. **Both sides** (lower formula): best near 10⁻⁵, and here about a thousand times more exact.',
    ],
    `NUMERICAL DERIVATIVE
Test: the slope of sin at x = 1, whose exact value is cos 1 = 0.5403.
The first part of the error comes from the bend of the curve, the second from the lost digits.
One side: error about h/2 |f''| + 2 eps |f| / h, best h about the root of eps = 1.5e-8.
Both sides: error about h^2/6 |f'''| + eps |f| / h, best h about the cube root of eps = 6e-6, if x, f and its derivatives are of size 1. For other sizes the best step is another one.
With half the step the first part becomes half as large for one side, and a quarter for both sides.
Measured errors with both sides: h = 1e-3: 9e-8; 1e-5: 1e-11; 1e-9: about 2e-8; 1e-13: about 1e-4.
Our loop uses h = 1 degree and both sides. At its start the slope of the shoulder is wrong only in the fifth digit: -0.39025 and not -0.39027. Close to the target this changes, because the tries jump past it: in round 8 the loop calculates -0.102, and the exact slope is -0.377. The turns are then too small, but their direction is still good, and the loop arrives.
MEASURED values: the noise takes the place of eps. A position with an error of 1 mm and h = 1 ms gives a speed with an error of about 1 m/s. Therefore: longer steps, filters (A3.G13), or a model.
Alternative without any step: automatic differentiation (D0).`,
  );
  eqs(s, [['hone', 4.0, 1.15, 17], ['htwo', 5.4, 1.15, 17]]);
  await H.fig(s, A + 'A0_G8_step.png', 'Error of a numerical slope over the size of the step, on scales in tens: it falls to a minimum near ten to the minus eight and ten to the minus five, then rises', {
    key: 'With measured data there is noise: **use larger steps**.',
    src: `Own calculation. Theory: ${D.cite('nocedal2006')}`,
  });

  // ───────────────────────────── A0.G9
  s = D.deep(
    'A0.G9',
    'Title only',
    'What the loop does, in one line',
    null,
    `ANALYSIS OF THE LOOP
THE EXACT METHOD: new angle = angle - step x gap x slope, with exact slopes. The slope is a part of the gradient of the gap. Gap times gradient of the gap is the gradient of half the squared gap. So this rule is gradient descent on 1/2 gap^2. This is why the steps shrink near the target. For arms it is known as the Jacobian transpose method (Buss 2009).
OUR LOOP is an approximation of it. It finds the slopes with tries of 1 degree. That is good while the gap is much larger than such a try moves the pencil. The next slide shows what changes near the target.
All that follows is calculated for the exact method.
With e = target - pencil: gradient of 1/2 |e|^2 = -J^T e. The step is alpha J^T e.
Near the target the pencil moves by J times the step: e_new = e - alpha J J^T e. In the axes of the ellipse of A0.G5 each part of the error is multiplied by 1 - alpha sigma_i^2.
All factors must lie between -1 and 1. The critical one belongs to the largest singular value: 0 < alpha < 2 / sigma_max^2. No singular value may be zero, otherwise a part of the error stays.
THE TIME: the slowest part is the one whose factor has the largest size |1 - alpha sigma^2|. With step 3 the factors are 0.863 and 0.474: the smaller singular value is the slow one. With step 11 they are 0.499 and -0.928: now the larger one is slow, and its part jumps from side to side. Both are equally fast at alpha = 2 / (0.0456 + 0.1753) = 9.06, with the size 0.587. That is the best step near this target.
Here alpha is the STEP of the exercise, in degrees squared per centimetre squared, because we count angles in degrees.
At the target: eigenvalues of J^T J 0.0456 and 0.1753 (cm per degree)^2, so the limit is 2 / 0.1753 = 11.41.`,
  );
  wide(s, 'improve', 1.35, 0.8, 21);
  wide(s, 'half', 2.27, 0.85, 22);
  wide(s, 'conv', 3.24, 0.95, 22);
  cards(
    s,
    [
      ['The exact method', ['Gradient descent on **½ gap²**. Our loop comes close to it: it finds the slopes by tries of 1°.'], X.T],
      ['Two factors', ['Near the target each round multiplies the two parts of the error by 1 − α σ². With step 3: 0.86 and 0.47.'], X.A],
      ['The slow part', ['It has the factor of the largest size. With step 3 that is 0.86, with step 11 it is −0.93.'], X.S],
    ],
    4.35,
    1.6,
    15.5,
  );
  key(s, 'The largest singular value sets the **limit** of the step. The factor of the largest size sets the **time**.', 6.07, 0.6, 17);

  s = D.deep(
    'A0.G9',
    'Text left',
    'The limit of the step, calculated and tried',
    [
      'Near the target σ²max = 0.1753 (cm per degree)², so the limit is 2 / 0.1753 = **11.4**.',
      'We tried 395 steps up to 20, with up to 400 rounds each. All up to **11.45** arrived, none from **11.5 to 15.75**.',
      'Above that some arrive **by luck**: a jump happens to end closer than 1 mm.',
      'Why 11.45 and not 11.4? Close to the target a try of 1° moves the pencil further than the gap. The calculated slope is then too small.',
      'The limit says whether small errors near this target shrink. Far away J is different.',
    ],
    `TEST OF THE THEORY
395 steps from 0.3 to 20, in jumps of 0.05. Target (10, 20), start (0, 90), "arrived" means: once closer than 1 mm. Between 3 and 9 it needs 7 to 9 rounds, close to the limit very many.
TWO DIFFERENT QUESTIONS. The theory asks: do small errors near the target shrink from round to round? The test asks: was the pencil once closer than 1 mm? Beyond the limit the answer to the first question is no, but a jump can still end at the target. From 15.8 to 20 this happened for 29 of 85 steps, for example 15.8 after 80 rounds, 16.5 after 10, 17.2 after 7. The picture shows those that need up to 160 rounds. A loop without the stop at 1 mm would jump away again.
With nearly exact slopes (tries of 0.0001 degrees) and up to 20,000 rounds, 11.40 arrives and 11.42 does not. The calculated limit is 11.411.
The size of the try also decides the end of the search. With step 3 and tries of 1 degree the loop is closer than 1 mm after 9 rounds, but closer than 0.1 mm only after 176. With tries of 0.01 degrees it needs 7 and 18 rounds. So the try must fit the accuracy that you want. A0.G8 says why it should not be too small.
Beyond the limit the loop does not explode here. It ends in a jump between points around the target, because the arm is not linear.
In machine learning the largest eigenvalue is unknown, and it changes during the training. People start with a small step, make it larger, and shrink it again (learning rate schedules, D0).
Line search: try the step, halve it if the gap grew. This reduces the risk that the calculation jumps over the target, without knowing sigma. It says nothing about the safety of a real arm: there the path, the limits and the people nearby must be checked, whatever the step.`,
  );
  await H.fig(s, A + 'A0_G9_rounds.png', 'Rounds until the gap is below one millimetre over the step size; it falls from 112 at step 0.3 to 9 at step 3 and rises to 143 at step 11.45; from 11.5 to 15.75 no step arrives within 400 rounds; above that some single steps arrive by luck', {
    key: 'Without theory: **if the gap grew, go back and halve the step**.',
    src: `Own calculation. Theory of gradient methods: ${D.cite('nocedal2006')}`,
  });

  s = D.deep(
    'A0.G9',
    'Title only',
    'Newton: ask for the whole way at once',
    null,
    `NEWTON'S METHOD
Assume that the arm is linear, solve J d = e, and go there. Then again with the new J. No step size.
Measured gaps from (0, 90) to (10, 20), in cm: 11.2, 3.3, 0.20, 0.0014, 0.00000005. In every round the number of right digits about doubles (quadratic convergence), once it is close.
The price: J must be square and invertible, and far away the first jump can go anywhere. At the stretched arm it divides by zero.
GAUSS-NEWTON: J+ in place of the inverse: for more measurements than unknowns. LEVENBERG-MARQUARDT: (J^T J + lambda I) d = J^T e. Large lambda: a small gradient step. Small lambda: Newton. This is what solvers for arms, calibration and maps use.
Local minimum: none of these methods leaves a wrong valley by itself. Start from several guesses.
A2.G5 compares solvers for arms, C4.G4 solves thousands of unknowns.`,
  );
  wide(s, 'newton', 1.35, 0.85, 26);
  D.table(
    s,
    [
      ['Round', 'Loop of A0.6, step 3', 'Newton'],
      ['0', '11.2 cm', '11.2 cm'],
      ['1', '4.4 cm', '3.3 cm'],
      ['2', '1.9 cm', '0.20 cm'],
      ['3', '0.88 cm', '0.0014 cm'],
      ['4', '0.42 cm', '0.00000005 cm'],
    ],
    { x: 0.6, y: 2.35, w: 12.13, colW: [2.13, 5.0, 5.0], fs: 16, rowH: 0.36 },
  );
  cards(
    s,
    [
      ['Strong', ['Near the answer the number of right digits about doubles in each round. No step size to choose.'], X.OK],
      ['Weak', ['Far away the first jump can go anywhere. At a stretched arm J has no inverse.'], X.A],
      ['In practice', ['**Levenberg–Marquardt** adds λ to the diagonal of JᵀJ. Large λ: a careful gradient step. Small λ: Newton.'], X.T],
    ],
    4.65,
    1.5,
    15,
  );
  D.txt(s, 'Solvers for arms: A2.G5. The same method with thousands of unknowns: C4.G4.', { x: 0.6, y: 6.2, w: 12.13, h: 0.3, fontSize: 14.5, color: X.G });
  src(s, `Own calculation, start (0°, 90°), target (10, 20). Methods: ${D.cite('nocedal2006')}`, 0.6, 6.5);

  // ───────────────────────────── A0.G10
  s = D.deep(
    'A0.G10',
    'Text left',
    'Something that shrinks the faster, the more there is',
    [
      'A warm motor cools the faster, the hotter it is. In signs: the slope of x is minus x divided by a time T. An equation for a slope is called a **differential equation**.',
      'Its solution is a curve with the number **e**. After one **time constant** T, 37% is left. After 3T it is 5%.',
      'The curve starts as if it would reach zero at T.',
    ],
    `THE ONE DIFFERENTIAL EQUATION TO KNOW
Check: the slope of x(0) e^(-t/T) is -1/T times the same expression.
With small steps: x_new = x - x dt / T = x (1 - dt/T). This is the same factor again and again, as in A0.4. It is an approximation (Euler's method). For dt = 0.1 T it gives the factor 0.9. The exact factor is e^(-0.1) = 0.905. The smaller dt, the smaller the difference.
Where e comes from: (1 + 1/n)^n is 2, 2.59, 2.70, 2.717 for n = 1, 10, 100, 1,000. The limit is e = 2.71828.
Half after T ln 2 = 0.69 T.
With small steps in a program: if dt is larger than T, the simulated value jumps from plus to minus in every step. If it is larger than 2T, it explodes. C2.G1 shows this limit.
Used in: low-pass filters (A3.G13), heating of motors (A4), balance and capture point (B1.G11), stiff contacts (C2).
A6 adds a second slope: then things can swing.`,
  );
  eqs(s, [['ode', 5.6, 1.0, 16]]);
  await H.fig(s, A + 'A0_G10_powers.png', 'The curve e to the minus t over T: 37 percent after T, 14 after 2T, 5 after 3T; one half after 0.69 T', {
    key: 'Slope proportional to the value: **always this curve**.',
  });

  s = D.deep(
    'A0.G10',
    'Title only',
    'Logarithms turn multiplying into adding',
    null,
    `LOGARITHMS
log to the base 10 counts tens. ln has the base e. ln x = 2.303 log10 x. In Python: math.log is ln, math.log10 the other one.
WHY PROGRAMS USE THEM: 1,000 independent measurements with probability 0.4 each. The product is 0.4^1000, about 10^-398. The smallest positive 64-bit number is about 10^-324, so the computer stores 0. The sum of the logarithms is -916.3, without any problem.
Maximising the product is the same as maximising the sum of the logs. For bell-shaped errors the log is minus half the squared distance divided by sigma squared, plus a constant. If the errors are independent and all have the same sigma, the largest likelihood is least squares (A0.G6). With different sigmas it is weighted least squares.
On a scale in tens on both axes, y = c x^k is a straight line with slope k. This is how the slopes in A0.G8 are read: 1 for one side, 2 for both sides.
LOG ODDS in maps (C4.G1) use the same idea: adding in place of multiplying.
Decibel: 20 log10 of a ratio of amplitudes. A factor of 10 is 20 dB, a factor of 2 about 6 dB.`,
  );
  wide(s, 'rules', 1.35, 0.95, 20);
  cards(
    s,
    [
      ['Very small numbers', ['1,000 measurements, each with probability 0.4. The product is about 10⁻³⁹⁸. A 64-bit number cannot hold it: the computer stores 0.', 'The sum of the logarithms is **−916.3**.'], X.T],
      ['From bells to squares', ['The logarithm of a bell is a constant minus the squared distance / 2σ².', 'So for independent normal errors with equal σ, “largest likelihood” and “least squares” are the same question.'], X.A],
      ['Straight lines', ['On scales in tens for both axes, y = c·xᵏ is a straight line with slope k.', 'In the chart of A0.G8 the slopes 1 and 2 are the order of the method.'], X.S],
    ],
    2.5,
    2.75,
  );
  wide(s, 'logprob', 5.4, 1.1, 21);
};
