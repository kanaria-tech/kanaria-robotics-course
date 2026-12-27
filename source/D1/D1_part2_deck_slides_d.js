// D1, part 2: Go deeper, D1.G11 to D1.G20. Loaded by D1_part2_deck.js
module.exports = async (H, M, N) => {
  const { D, pres, X, A, G, src, lines, big, rows, fig, HX, cites } = H;
  const p0 = (v) => Math.round(100 * v);
  const p1 = (v) => +(100 * v).toFixed(1);
  const eq = (name, x, y, w, h, fs) => {
    D.card(s, x, y, w, h);
    D.eq(s, 'D1_part2_new_' + name, x + 0.15, y, { fs, w: w - 0.3, h });
  };
  let s;
  D.deepOpener(
    [
      ['D1.G11', 'Force closure as a calculation', 'Contacts as columns of a matrix, a linear program, six hands'],
      ['D1.G12', 'The quality of a grasp in one number', 'Epsilon, and what it does not say'],
      ['D1.G13', 'Point, soft pad, suction cup', 'The limit of a pad, and when a suction cup lets go'],
      ['D1.G14', 'Grasps that forgive errors', 'Many random errors, the best mean'],
      ['D1.G15', 'Scores for poses', 'ADD, ADD-S, MSSD, and the points of BOP'],
      ['D1.G16', 'How a grasp network is trained and tested', 'Loss, propose and judge, coverage, calibration'],
      ['D1.G17', 'Second tries and picks per hour', 'When trying again helps, and when it does not'],
      ['D1.G18', 'How to describe a towel or a cable', 'Points, nets, learned codes, and lists of crossings'],
      ['D1.G19', 'A small model of a cable', 'Bending against weight, in twenty lines'],
      ['D1.G20', 'Controlling a shape', 'A matrix that is corrected in every step'],
    ],
    `GO DEEPER (1 min if you show it)
Ten items for readers who want the formulas, the limits and the literature. They need vectors and matrices (A0). D1.G16 needs the training of networks (D0).

In class you can take one item as an extra: D1.G11 for engineers, D1.G16 for computer scientists, D1.G19 for mechanical engineers.

Every line is a link. A violet button on each slide leads back to the main slide. The numbering continues part 1.`,
  );

  // ──────────────── G11
  s = D.deep(
    'D1.G11',
    'Text left',
    'From a contact to a column',
    [
      'After these four slides you can test any flat grasp for **force closure** with a short program.',
      'Each edge of a friction cone is one force **f**. **n** points into the thing, **t** along its surface.',
      'The force also twists the thing about its centre of mass. Force and twist together are a **wrench**: three numbers in the plane.',
      'We divide the twist by a length **ρ** (here 50 mm, about the size of the thing). Then all three numbers have the same unit.',
    ],
    `CONTACTS AS COLUMNS
EXAMPLE in the picture: a box of 100 by 60 mm, contact at p = (20, 30) mm, n = (0, -1), μ = 0.5. The two edges are (0.5, -1) and (-0.5, -1).
Twist: p_x f_y - p_y f_x = 20·(-1) - 30·0.5 = -35, and 20·(-1) + 30·0.5 = -5. Divided by 50 mm: -0.7 and -0.1.

Every force inside the cone is a sum of the two edges with factors that are not negative. So two columns describe the whole contact.

IN SPACE a wrench has six numbers, three forces and three torques. The cone is round, and one replaces it by a pyramid with 4 to 16 edges. A pyramid inside the cone is a little too careful.

THE LENGTH RHO is a choice. The answer “closure or not” does not depend on it. The number in D1.G12 does.

This matrix W is the grasp matrix of B2.G22, multiplied by the edges of the cones.`,
  );
  await fig(s, A + 'D1_part2_G11_wrench.png', 'A contact on a box with the two edges of its friction cone, and the two columns: force x 0.5 and -0.5, force y -1 and -1, twist divided by 50 mm -0.7 and -0.1', {});
  eq('wrench', 5.7, 4.65, 7.03, 1.6, 21);
  src(s, 'Notation as in ' + cites('prattichizzo2016'), 5.7, 6.4, 7.03);

  s = D.deep(
    'D1.G11',
    'Text left',
    'Can the fingers answer every push?',
    [
      'A push from outside must be cancelled by a sum of columns with positive factors **k**. This is possible for **every** push if two things are true:',
      '- the columns can cancel **each other**, and every factor is larger than zero',
      '- they reach all three directions: the **rank** of W is 3',
      'In pictures: the zero lies strictly **inside** the shape that the columns span.',
      'For two soft fingers this gives the line rule of D1.2.',
    ],
    `WHY THIS IS ENOUGH
Let W k = 0 with all k > 0, and rank W = 3. For any push w there is some k0 with W k0 = -w, because the rank is full; k0 may have negative entries. Add s times k: W (k0 + s k) = -w, and for a large s all entries are positive. So the fingers can cancel the push.

The factor s means: squeeze harder. This is the internal force of B2.G22. It also shows the hidden assumption: the fingers can press as hard as they like.

FIRST-ORDER FORM CLOSURE is the same test with friction zero. “First-order” means: the test looks at the directions of the surfaces and not at their curvature. Curved surfaces can sometimes stop a small movement that this test calls free, for example three round fingers in three hollows of a thing. The numbers 4 and 7 below belong to the first-order test.

DOES EVERY GRASP NEED THIS? No. Two hard points can lift a can in space although it may swing around the line between them. Closure is asked for if pushes may come from every direction.

SMALLEST NUMBERS OF CONTACTS THAT CAN BE ENOUGH for bodies without rotational symmetry: without friction 4 in the plane and 7 in space; with friction 2 in the plane and 3 hard points in space; two soft pads in space (Markenscoff and others, 1990; Nguyen, 1988).
A round disc without friction can never be stopped from turning, with any number of fingers.`,
  );
  eq('closure', 5.7, 1.35, 7.03, 1.15, 24);
  D.table(
    s,
    [
      ['Contacts that can be enough', 'In the plane', 'In space'],
      ['**Without friction**', '4', '7'],
      ['**Hard points with friction**', '2', '3'],
      ['**Soft pads with friction**', '2', '2'],
    ],
    { x: 5.7, y: 2.75, w: 7.03, colW: [3.83, 1.6, 1.6], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62], align: ['left', 'center', 'center'] },
  );
  D.card(s, 5.7, 5.35, 7.03, 0.95);
  D.txt(s, 'Enough **if they are placed well**. The number alone does not decide.', { x: 5.95, y: 5.35, w: 6.55, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, 'Without friction: first-order form closure. ' + cites('markenscoff1990', 'nguyen1988'), 5.7, 6.45, 7.03);

  s = D.deep(
    'D1.G11',
    'Text right',
    'The test as a program',
    [
      '**wrenches** builds the matrix W, two columns for each finger.',
      '**closure** looks for factors that cancel the columns, with sum 1, and makes the smallest factor as large as possible. This is a **linear program**.',
      'If the smallest factor is above zero and the rank is 3, the grasp has force closure.',
      'The last line prints True: two opposite fingers. For two fingers at one corner the answer is False.',
    ],
    `THE PROGRAM
It runs as it stands with NumPy and SciPy. The same program with comments, and with normals of any length: source/D1/D1_part2_code_force_closure.py. Here every normal must have the length 1. The box is 100 by 60 mm with its middle at the origin.

THE EDGES: with n = (nx, ny) the direction along the surface is (-ny, nx). So the two edges are (nx - m ny, ny + m nx) with m = μ and m = -μ.

THE VARIABLES of the linear program are the factors k and the number t. linprog makes the last entry of c·x as small as possible, so we give it -t.
A_eq: W k = 0 (three lines) and sum k = 1. A_ub: t - k_i <= 0.

AT THE LIMITS: if both fingers lie exactly on the edge of the cone, t becomes zero up to rounding, so we ask for t > 1e-9. For a grasp in practice take a smaller friction in the program than the one that you measured.

IN SPACE: more edges for each cone, wrenches with six numbers, rank 6. Nothing else changes.

ANOTHER WAY: build the convex hull of the columns with scipy.spatial.ConvexHull and ask whether the zero is inside. This also gives the number of D1.G12.`,
  );
  D.code(
    s,
    `import numpy as np
from scipy.optimize import linprog

def wrenches(points, normals, μ, size):
    W = []
    for (px, py), (nx, ny) in zip(points, normals):
        for m in (mu, -mu):           # two edges
            fx, fy = nx - m * ny, ny + m * nx
            W.append([fx, fy, (px*fy - py*fx) / size])
    return np.array(W).T

def closure(W):
    n = W.shape[1]                    # unknown: k and t
    A = np.r_[np.c_[W, np.zeros(3)], [[1] * n + [0]]]
    r = linprog(np.r_[np.zeros(n), -1],
                A_eq=A, b_eq=[0, 0, 0, 1],
                A_ub=np.c_[-np.eye(n), np.ones(n)],
                b_ub=np.zeros(n), bounds=(None, None))
    return (r.success and -r.fun > 1e-9 and
            np.linalg.matrix_rank(W, tol=1e-9) == 3)

box = [(0, 30), (0, -30)], [(0, -1), (0, 1)]
print(closure(wrenches(*box, μ=0.5, size=50)))`,
    0.6, 1.2, 7.1, 5.65, 14,
  );
  src(s, 'linprog: ' + cites('virtanen2020'), 8.1, 6.72, 4.6);

  s = D.deep(
    'D1.G11',
    'Text left',
    'Six hands on the same box',
    [
      'The same program, a box of 100 × 60 mm, and three values of the friction.',
      'Two fingers that are not exactly opposite need more friction. If they are 28 mm apart, 0.5 is enough. If they are 40 mm apart, it is not.',
      'Four fingers hold the box **without** any friction, but only if they are shifted so that they can also stop a turn.',
      'Three fingers around the box still need friction.',
    ],
    `WHAT THE TABLE SHOWS
TWO FINGERS, SHIFTED: one finger at the top is moved to one side, the one at the bottom to the other side. The line between them is then crooked: 28 mm apart over 60 mm of height gives tan = 0.47, so friction 0.5 is enough. 40 mm apart gives 0.67: friction 0.5 is too small and 0.8 is enough. This is the line rule again.

FOUR FINGERS WITHOUT FRICTION: one on each side of the box. If all four point at the middle, they cannot stop a small turn. In the table they are shifted. The finger at the top is 20 mm to the right and the one at the bottom 20 mm to the left: this pair turns the box clockwise. The finger on the right is 12 mm up and the one on the left 12 mm down: this pair turns it anticlockwise. Together they can answer every turn.

IF THE FINGERS ON THE SIDES are shifted the other way, both pairs turn the box clockwise. Then the same four fingers need friction: 0.1 is too small, 0.5 is enough.

Two fingers at one corner fail for every friction up to 0.8, because both push away from the same corner.

A TASK: move the fingers in the program and find the friction at which “no” becomes “yes”.`,
  );
  {
    const c = N.closure,
      yn = (v) => ({ t: v ? '[[k|yes]]' : '[[a|no]]' });
    const L = [
      ['2, opposite', 'two_opposite'],
      ['2, 28 mm apart', 'two_shifted_more'],
      ['2, 40 mm apart', 'two_shifted'],
      ['2, at one corner', 'two_corner'],
      ['3, around the box', 'three_around'],
      ['4, shifted', 'four_shifted'],
    ];
    D.table(s, [['Fingers', 'μ = 0', 'μ = 0.5', 'μ = 0.8'], ...L.map((r) => ['**' + r[0] + '**', yn(c[r[1]]['0.0']), yn(c[r[1]]['0.5']), yn(c[r[1]]['0.8'])])], {
      x: 5.7, y: 1.35, w: 7.03, colW: [2.9, 1.3, 1.4, 1.43], fs: 18, rowH: [0.52, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68], align: ['left', 'center', 'center', 'center'],
    });
  }
  src(s, 'Own calculation: does the grasp have force closure?', 5.7, 6.2, 7.03);

  // ──────────────── G12
  s = D.deep(
    'D1.G12',
    'Text left',
    'The weakest direction',
    [
      '“Closure” is yes or no. These slides give a number for **how good**, and show what it hides.',
      'All wrenches that the fingers can make with a total push of 1 fill a shape. Its corners are the columns w of D1.G11, one per edge.',
      'The largest ball around zero that fits inside has the radius **ε**. It is the push that the grasp can cancel in its **weakest** direction.',
      'ε = 0: some push gets through.',
    ],
    `THE EPSILON QUALITY (Ferrari and Canny, 1992)
THE FORMULA: for every direction u ask how far the shape reaches. That is the largest u·w_i over all corners. Then take the direction where this is smallest. If the zero lies outside the shape, this number is negative, and epsilon is set to 0.

THE PICTURE is a cut through the wrench space at force y = 0: to the right the force along the surface, upwards the twist divided by 50 mm. At force y = 0 the two fingers push equally hard. The number under each picture is the ball in this cut. In all three directions the balls are a little smaller: 0.25 on the left and 0.13 on the right.

HOW IT IS CALCULATED: build the convex hull of the columns. Each face has a distance from zero. The smallest distance is epsilon.

UNITS: epsilon belongs to a total push of 1. With a sum of 30 N, epsilon = 0.1 means: any push up to 3 N can be cancelled, and any twist up to 3 N times rho. This assumes that the hand may share the 30 N freely between its fingers. If each finger is fixed to 15 N, it can be less.

TWO VERSIONS EXIST: the sum of all pushes is 1 (here), or each finger may push with 1. Say which one you use.

Overview of about 30 other measures: Roa and Suárez, 2015.`,
  );
  await fig(s, A + 'D1_part2_G12_ball.png', 'Two shapes of possible wrenches with the largest ball inside. Fingers in the middle: radius 0.26. Fingers 14 mm apart: radius 0.14', {});
  eq('eps', 5.7, 5.0, 7.03, 1.3, 24);
  src(s, cites('ferrari1992', 'roa2015'), 5.7, 6.42, 7.03);

  s = D.deep(
    'D1.G12',
    'Text left',
    'The length ρ can change the winner',
    [
      'A force and a twist have different units. ρ says how many millimetres of lever count like a force.',
      'We asked for the best of 400 grasps on the hammer with three values of ρ. With 20 and 50 mm the same grasp wins. With 100 mm it is another one.',
      'The number itself changes by a factor of four.',
      'So a value of ε means little without its ρ, its friction and its rule for the total push.',
    ],
    `A CHOICE THAT IS OFTEN HIDDEN
HOW THESE NUMBERS WERE MADE: in space, not in the plane. A wrench has six numbers there: three forces, and three torques divided by rho. Each soft pad gives ten columns: eight edges of the friction cone in the middle of the pad, and two for twisting, the straight push together with a torque of plus or minus μ times r̄ (4.2 mm) about its own axis. This is a little more careful than the ellipse of D1.G13. The program: soft_pair and radius in source/D1/D1_part2_numbers_deeper.py.

The table shows the winner for the hammer among the same 400 guesses.
rho 20 mm: epsilon 0.136, 0 degrees, arm 13 mm, room 13 mm.
rho 50 mm: 0.065, the same grasp.
rho 100 mm: 0.035, another grasp: 1 degree, arm 20 mm, room 8 mm.

WHY? With a large rho, twists count less, so the arm matters less.

COMMON CHOICES: the largest distance of a surface point from the centre of mass, or the length that makes force and twist equally important for a given task. If you know the real loads (weight, acceleration), a better question is: can the grasp cancel THESE loads, with which push of the fingers? This is again a linear program.

MODERN ROBOTICS (chapter 12) and the Handbook chapter by Prattichizzo and Trinkle treat the theory.`,
  );
  {
    const h = N.epsilon.things.hammer,
      f = (r) => [r.epsilon.toFixed(3), Math.round(r.angle) + '°', Math.round(r.arm) + ' mm'];
    D.table(s, [['ρ', 'best ε', 'crooked', 'arm'], ...[['20 mm', 'size20'], ['50 mm', 'size50'], ['100 mm', 'size100']].map((q) => ['**' + q[0] + '**', ...f(h[q[1]])])], {
      x: 5.7, y: 1.4, w: 7.03, colW: [1.7, 1.75, 1.75, 1.83], fs: 19, rowH: [0.55, 0.75, 0.75, 0.75], align: ['left', 'center', 'center', 'center'],
    });
  }
  D.card(s, 5.7, 4.6, 7.03, 1.5);
  D.txt(s, 'If the real load is known, ask instead: **which push do the fingers need for this load?**', { x: 5.95, y: 4.6, w: 6.55, h: 1.5, fontSize: 19, valign: 'middle' });
  src(s, 'Own calculation in space (six numbers per wrench): hammer of the exercise, 400 guesses, two soft pads, friction 0.5', 5.7, 6.3, 7.03);

  s = D.deep(
    'D1.G12',
    'Text left',
    'A high ε does not forgive errors',
    [
      'ε assumes that every finger arrives exactly. So we moved the winners by random errors of typically 7 mm.',
      'The grasp with the best ε survives in 87% of the cases. The rule of D1.2 with a mark for **room** reaches 96%.',
      'The angle iron is the worst case: 58% against 99%.',
      'ε also says nothing about soft things, about the speed of the arm, or whether the hand fits beside the thing.',
    ],
    `WHAT EPSILON DOES NOT SAY
Mean of the six things of the exercise, one set of 400 guesses for each. epsilon with rho = 50 mm: 86.6%. With rho = 20 mm 87.2%, with 100 mm 82.9%. The rule with angle and arm only: 87.2%. With room: 96.0%.

THE ANGLE IRON: the best epsilon has 1 degree, arm 2 mm, room 8 mm. This is grasp A of the main slides.

IN EXPERIMENTS on real robots, epsilon alone predicted success only weakly, when the pose of the thing was uncertain. Weisz and Allen (2012) therefore averaged it over many pose errors. Dex-Net 2.0 (2017) used such an average, the “robust epsilon quality”, to make its marks: a grasp is called good if the average is above a limit and the hand does not collide. The network then learned from these yes/no marks to predict the chance of “good”.

SO USE EPSILON as one mark among others, or average it over errors: D1.G14.`,
  );
  {
    const m = N.epsilon.mean_survive7,
      t = N.epsilon.things['angle iron'];
    s.addChart(
      pres.charts.BAR,
      [
        { name: 'best ε', labels: ['mean of six things', 'angle iron'], values: [p0(m.size50), p0(t.size50.survive7)] },
        { name: 'rule with room', labels: ['mean of six things', 'angle iron'], values: [p0(m.room), p0(t.room.survive7)] },
      ],
      {
        x: 5.7, y: 1.35, w: 7.03, h: 4.5, barDir: 'col', chartColors: [HX.a, HX.s], barGapWidthPct: 60, ...D.chartFonts, catAxisLabelFontSize: 16, valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 110,
        showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0"%"', dataLabelFontSize: 17, dataLabelFontBold: true, showLegend: true, legendPos: 'b', legendFontSize: 15, legendColor: X.INK,
        showTitle: true, title: 'Grasps that survive an error of typically 7 mm', titleFontSize: 15, titleColor: X.INK, objectName: 'Epsilon and errors',
        altText: 'Bar chart: the grasp with the best epsilon survives in 87 percent, for the angle iron in 58 percent; the rule with room in 96 and 99 percent',
      },
    );
  }
  src(s, 'Own calculation. Mean over errors: ' + cites('weisz2012', 'mahler2017'), 5.7, 6.1, 7.03);

  // ──────────────── G13
  s = D.deep(
    'D1.G13',
    'Text left',
    'How much can a soft pad hold?',
    [
      'You get two limits: one for a rubber pad, one for a suction cup.',
      'A pad uses its friction for two things: against sliding (force **f**) and against turning (twist **M**). What it uses for one is missing for the other.',
      'The limit is close to an **ellipse**. **r̄** is the mean distance of the points of the pad from its middle, here 8.5 mm.',
      'The hammer at 13 mm uses 84% of the limit, at 19 mm 112%, at 102 mm 552%.',
    ],
    `THE LIMIT CURVE OF A PAD
F is the push of one pad, f the force along the surface, M the twist about the axis between the fingers. A is the area of the pad.

ASSUMPTIONS: the same pressure everywhere, Coulomb friction at every point, a flat contact. We calculated the exact limit for a pad of 12 by 30 mm. If the force acts along the long side, as the weight of the hammer does here, the ellipse differs from it by less than 1% of the largest twist. If the force acts along the short side, the pad holds less than the ellipse says. The largest gap: with 87% of the largest force, the ellipse allows 50% of the largest twist, the pad only 31%. If force and twist grow together, the pad slides up to 11% earlier than the ellipse says. So for a load along the short side keep a reserve.

0.127 Nm, about 0.13 on the main slide, is the limit of both pads for a pure twist. While they carry the hammer, 0.11 Nm are left.

THE HAMMER: 6.87 N on two pads, 3.43 N each. With F = 15 N and μ = 0.5, one pad can hold 7.5 N: 46% are used by the weight. The twist per pad at 13 mm is 0.045 Nm of 0.064 Nm: 70%. Together the root of (0.46² + 0.70²) = 0.84.

THE SIMULATION IS STRONGER THAN THIS: Webots calculates a flat contact with a few points in the corners of the pad. Their distance from the middle is 16 mm instead of 8.5. So in the exercise a hammer at 19 mm stays level, although an even pad would be beyond its limit. If the pressure of a real pad is higher in the middle, it holds even less than our formula says.

SOURCE of the ellipse for sliding contacts: Howe and Cutkosky, 1996.`,
  );
  eq('pad', 5.7, 1.35, 7.03, 1.45, 19);
  {
    const L = N.pads.load;
    D.table(
      s,
      [
        ['Hammer, each pad 15 N', 'sliding', 'turning', 'together'],
        ...[['13 mm', '15N_13mm'], ['19 mm', '15N_19mm'], ['102 mm', '15N_102mm']].map((r) => {
          const v = L[r[1]];
          return ['**' + r[0] + '** from the middle', p0(v[0]) + '%', p0(v[1]) + '%', v[2] < 1 ? `[[k|${p0(v[2])}%]]` : `[[a|${p0(v[2])}%]]`];
        }),
      ],
      { x: 5.7, y: 3.0, w: 7.03, colW: [3.3, 1.2, 1.2, 1.33], fs: 16.5, rowH: [0.5, 0.62, 0.62, 0.62], align: ['left', 'center', 'center', 'center'] },
    );
  }
  D.card(s, 5.7, 5.55, 7.03, 0.75);
  D.txt(s, 'Above 100% the hammer turns in the hand.', { x: 5.95, y: 5.55, w: 6.55, h: 0.75, fontSize: 18, valign: 'middle' });
  src(s, 'Own calculation, pad 12 × 30 mm. Ellipse: ' + cites('howe1996'), 5.7, 6.42, 7.03);

  s = D.deep(
    'D1.G13',
    'Text left',
    'A longer arm needs much more force',
    [
      'How far from its heavy middle may we take the hammer? The curve shows the limit of two pads of 12 × 30 mm.',
      'With 15 N it is 16 mm. For every extra newton it grows by about 1.3 mm.',
      'For the grasp far out on the handle, 102 mm, each finger would have to push with 83 N.',
      'Our simulated pads hold this at 60 N, because their pressure sits in the corners. **Measure your own pads.**',
    ],
    `HOW TO READ THE CURVE
Longest arm, rounded down because it is a limit: 8 mm at 10 N, 16 at 15, 36 at 30, 73 at 60, 147 at 120 N. For large pushes the weight itself uses almost none of the friction, and the curve becomes a straight line: arm = 2 μ F r̄ / weight, about 1.24 mm for each newton. At the start it is a little steeper (1.3).

HOW TO MEASURE A PAD: take a light bar with a known mass and hold it with a known push, a few centimetres above a soft support. Test one place after the other, further and further out, until the bar turns. The arm lifts and sets down by itself, and nobody is within reach. The bar is changed only when the arm lies on a support, its power is disconnected, and this is checked. The first arm at which it turns gives you μ times r̄; for r̄ alone you need μ from another test.

A LARGER PAD helps in proportion to its size: twice as long and twice as wide gives twice the mean radius. A round pad with radius R has r̄ = 2R/3.

THE OTHER SOLUTION is a third contact beside the line, for example a palm or a second finger. Then the twist is carried by pushes, not by friction.`,
  );
  {
    const L = N.pads.longest_arm_mm;
    lines(s, Object.keys(L).map(Number).sort((a, b) => a - b), [['longest arm (mm)', Object.keys(L).map(Number).sort((a, b) => a - b).map((k) => Math.floor(10 * L[k]) / 10), 't']], 5.7, 1.35, 7.03, 4.7, {
      title: 'Longest arm for the hammer (mm)', xt: 'Push of each finger (N)', xu: 20, xf: '0', x0: 0, x1: 120, lo: 0, hi: 160, unit: 40,
      alt: 'Line chart: the longest arm grows from 8.9 mm at 10 N to 147.9 mm at 120 N',
    });
  }
  src(s, 'Own calculation: hammer 0.7 kg, friction 0.5, even pressure', 5.7, 6.2, 7.03);

  s = D.deep(
    'D1.G13',
    'Text left',
    'When does a suction cup let go?',
    [
      'The air presses with **Δp·A**. For a cup of 40 mm and 0.6 bar this is 75 N (A4.7). But 75 N of weight is **not** what it can carry.',
      'If the weight **T** hangs beside the middle by the distance **a**, the ring of the cup presses less on the side of the weight. When it presses with zero there, air comes in.',
      '1 kg may hang 66 mm beside the middle. If the arm speeds up upwards with 5 m/s², only 40 mm. For 3 kg it is 15 mm and 6 mm.',
    ],
    `THE MODEL OF A RING
The rim of the cup is a thin ring with the radius r. It presses on the thing with the force that is left: Δp·A - T. The weight wants to tilt the thing, and pulls it away from the cup on the side where it hangs. So the ring presses less there and more on the other side. The force per metre of the ring is q(φ) = (Δp·A - T)/(2πr) - M cos φ/(πr²), in N/m, with M = T·a. The angle φ is counted from the side of the weight. q becomes zero at φ = 0 when M = r (Δp·A - T)/2. This is the formula.

NUMBERS: r = 20 mm. 1 kg: T = 9.8 N, M ≤ 0.65 Nm, a ≤ 66 mm. 3 kg: T = 29.4 N, M ≤ 0.45 Nm, a ≤ 15 mm. All limits are rounded down. With an acceleration of 5 m/s² upwards T becomes 14.8 N and 44.4 N.

WHAT IS MISSING: a real cup is soft, its rim bends, and the thing swings when the arm moves. Air also leaks on rough surfaces. Makers therefore recommend a safety factor. Use the data sheet of the cup, not this slide, for a real machine. And nobody stands or reaches under the load: when the pump stops, no formula of this slide holds any more.

DEX-NET 3.0 (2018) uses a spring model of the cup to test the seal, and the same kind of limits for force and torque, to mark millions of places on things.`,
  );
  await fig(s, A + 'D1_part2_G13_ring.png', 'A suction cup on a wooden block, beside the heavy middle. Arrows show that the ring presses less on the side of the weight, and there air comes in', {});
  eq('ring', 5.7, 4.55, 7.03, 1.35, 22);
  src(s, 'Own calculation for a thin ring. Suction in grasp planning: ' + cites('mahler2018'), 5.7, 6.1, 7.03);

  // ──────────────── G14
  s = D.deep(
    'D1.G14',
    'Text left',
    'Test the grasp with a hundred errors',
    [
      'You get a mark that already contains the error of the hand, without a separate mark for room.',
      '**s** is 1 if a grasp works and 0 if not. **S** is the mean of s over **n** random errors **e**. Σ says how large they are.',
      'In the picture each dot is one error: to the side, and of the turn. Green: the grasp still works.',
      'A has a small green area on one side. 53 of 100 dots are green. At B it is 99.',
    ],
    `THE ROBUST MARK
The two grasps are A and B of the main slides, on the angle iron. The errors have a standard deviation of 7 mm to the side and 5 degrees of the turn. The same 100 errors are used for both grasps. With 10,000 errors the marks are 57% and 98%: a hundred errors already show the difference, but not the exact value.

THE EDGE OF THE GREEN AREA is what the “room” of D1.2 describes with one number. The map also shows the direction: A forgives errors to the left, not to the right. So a robot could aim a few millimetres to the left on purpose.

WHICH ERRORS BELONG INTO e? The pose, the friction, the shape (a camera sees only one side), the centre of mass. Dex-Net 2.0 varied the pose of the thing, the pose of the hand and the friction.

THE FORMULA is a Monte Carlo mean (A0). The error of S itself is about the root of S(1 - S)/n: with n = 100 and S = 0.9 it is 0.03. So 100 samples cannot show a difference of 1 or 2% between two grasps.`,
  );
  await fig(s, A + 'D1_part2_G14_maps.png', 'Two maps with the shift of the hand to the side and its turn. Grasp A: 53 of 100 random errors survive. Grasp B: 99 of 100', {});
  eq('mean', 5.7, 5.05, 7.03, 1.25, 20);
  src(s, 'Idea: ' + cites('weisz2012', 'mahler2017') + '. Own calculation', 5.7, 6.42, 7.03);

  s = D.deep(
    'D1.G14',
    'Text left',
    'How many errors are enough?',
    [
      'We took the 60 best grasps by angle and arm, tested each with n random errors, and kept the one with the best mean.',
      'With 1 error nothing is gained. With **10** errors the winner is nearly as good as the hand-made mark for room. With **30** it is better.',
      '100 errors come within half a point of the best grasp in the list.',
      'Use the **same** errors for all grasps. Then luck is the same for everybody.',
    ],
    `HOW MANY SAMPLES?
Mean over 20 sets of guesses and six things. Share of errors (typically 7 mm, only to the side) that the chosen grasp survives:
angle and arm only: 85.5%. With the mark for room: 96.2%.
n = 1: 86.8%, 3: 90.3, 10: 94.9, 30: 96.9, 100: 97.7. The best possible of the 60: 98.2%.

THE TRUE SHARE of every winner was calculated separately, with a dense grid of errors. Otherwise one would report the lucky number of the winner: the maximum of many noisy means is always too high.

THE COST: 60 grasps times 100 errors = 6,000 tests. In the plane this is a fraction of a second. In space, with thousands of candidates, it takes too long for a robot. Dex-Net 2.0 therefore did such tests before, on the computer, and trained a network with the results. The network then gives its mark from the picture at once.

THE SAME ERRORS FOR ALL is called common random numbers. It makes the comparison of two grasps sharper, although each mean is as noisy as before.`,
  );
  {
    const q = N.shifts,
      k = ['1', '3', '10', '30', '100'];
    s.addChart(
      pres.charts.LINE,
      [
        { name: 'winner with n errors', labels: k, values: k.map((v) => p1(q['n' + v].mean)) },
        { name: 'mark for room', labels: k, values: k.map(() => p1(q.room.mean)) },
        { name: 'best in the list', labels: k, values: k.map(() => p1(q.best.mean)) },
      ],
      {
        x: 5.7, y: 1.35, w: 7.03, h: 4.75, chartColors: [HX.t, HX.s, HX.g], lineSize: 3, lineDataSymbolSize: 7, ...D.chartFonts, catAxisLabelFontSize: 14, valAxisLabelFontSize: 13, valAxisMinVal: 80, valAxisMaxVal: 100, valAxisMajorUnit: 5,
        showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK, showCatAxisTitle: true, catAxisTitle: 'Number of random errors n', catAxisTitleFontSize: 13, catAxisTitleColor: X.G, showTitle: true,
        title: 'Errors that the chosen grasp survives, percent (axis starts at 80)', titleFontSize: 15, titleColor: X.INK, objectName: 'How many errors',
        altText: 'Line chart: 87 percent with one error, 90 with 3, 95 with 10, 97 with 30, 98 with 100; the mark for room reaches 96, the best grasp in the list 98',
      },
    );
  }
  src(s, 'Own calculation: six things, 20 sets of 400 guesses', 5.7, 6.25, 7.03);

  s = D.deep(
    'D1.G14',
    'Text right',
    'The robust choice as a program',
    [
      '**E** holds n random errors: millimetres to the side, and the turn. The same E is used for every grasp.',
      '**works** is your own test: do the fingers find room, and do they press inside their cones?',
      'The mark of a winner is too good: it won with these errors. So the last lines test it again with **new** errors.',
      'If the new mark is below 0.9, or if there is no grasp at all, the robot does not move.',
    ],
    `THE PROGRAM
works(grasp, error) returns True or False. source/D1/D1_part2_code_robust_choice.py runs the program with the six things of the exercise and the test P_side of our numbers (errors of 7 mm to the side and 5 degrees).

ITS RESULT: the slice of cake wins with 0.81, and the new test says 0.75. So it does not pass. The other five things pass with 0.97 to 1.00. The winner for the hammer has an arm of 34 mm: P_side does not know the weight. A complete test also asks whether the pads can hold the twist (D1.G13).

WHY NEW ERRORS? The largest of many noisy marks is usually a lucky one. New errors do not know who won.

HOW SURE IS THE NEW MARK? 90 of 100 means that the true share is probably between 83 and 94%. With 100 of 100 it can still be 97%: rule of three, 3/n, for 95% confidence (C2.G19). No number of random tests makes the limit certain. One can choose a level of confidence, for example 95%, and compare the lower limit of the true share with 0.9. For 90 of 100 this lower limit is 83%, for 96 of 100 it is 91%. With this rule at most 5 of 100 grasps that are really worse than 0.9 would pass. And all this is only true for errors like the ones that we drew.

WHY A LIMIT AT ALL? The best of 60 bad grasps is still bad. Then the robot should take a new picture from another side, push the thing, or ask for help. Which limit is right depends on what a drop costs.

NEXT STEP: make sigma depend on the situation. Near the edge of the picture or on shiny things the pose is worse, and part 1 (D1.G8) shows how to estimate the covariance of a pose. Then draw e from this covariance.`,
  );
  D.code(
    s,
    `import numpy as np

def robust_choice(grasps, works, sigma, n=100):
    """works(g, e): True or False for one error e"""
    if len(grasps) == 0:
        return None, 0.0
    rng = np.random.default_rng(0)
    draw = lambda: rng.normal(0, sigma, (n, len(sigma)))
    E = draw()                       # the same for all
    S = [np.mean([works(g, e) for e in E])
         for g in grasps]
    best = grasps[int(np.argmax(S))]
    mark = np.mean([works(best, e) for e in draw()])
    return best, mark

# 7 mm to the side, 5 degrees of turn
sigma = np.array([7.0, np.radians(5)])
g, mark = robust_choice(grasps, works, sigma)
if mark < 0.9:
    print("no good grasp: look from another side")`,
    0.6, 1.25, 7.1, 5.3, 14,
  );

  // ──────────────── G15
  s = D.deep(
    'D1.G15',
    'Text left',
    'A quarter turn, three things',
    [
      'How wrong is an estimated pose? The answer depends on the question.',
      '**ADD**: the mean distance between the same points of the model in the true and in the estimated pose.',
      '**ADD-S**: the mean distance to the **nearest** point. It was made for things with a symmetry.',
      'We turned three things by 90°. For the cup, ADD-S sees almost nothing: 3 mm. But the handle is on the wrong side.',
    ],
    `ADD AND ADD-S (Hinterstoisser and others, 2013)
T is the true pose, T̂ the estimated one, x runs over n points of the model.

THE TABLE: a turn of 90 degrees about the vertical axis, 4,000 points on each surface.
CUP: ADD 48 mm, ADD-S 3.4 mm.
CAN: ADD 43 mm, ADD-S 1.4 mm. The can looks the same after the turn, so 43 mm is unfair.
ORANGE: 40 and 1.0 mm.
The points are 1.4 mm apart, so ADD-S cannot become much smaller than this.

SO: ADD is wrong for symmetric things, and ADD-S is too kind to things that are nearly symmetric. For the cup, only the few points of the handle know about the turn, and their error disappears in the mean.

A CLASSIC RULE counts a pose as right if ADD is below 10% of the diameter of the thing. For the cup (130 mm) this is 13 mm: more than five times the free space beside our fingers.`,
  );
  await D.fit(s, A + 'D1_part2_G15_scores.jpg', 5.7, 1.35, 7.03, 1.95, 'A cup, a can and an orange, each in the true pose and turned by 90 degrees. Only the handle of the cup shows a clear difference');
  {
    const c = N.scores,
      f = (v) => (v < 0.05 ? '0' : v < 10 ? v.toFixed(1) : String(Math.round(v))) + ' mm';
    D.table(s, [['Turned by 90°', 'cup', 'can', 'orange'], ['**ADD**', ...['cup', 'can', 'orange'].map((k) => f(c[k].turn90.add))], ['**ADD-S**', ...['cup', 'can', 'orange'].map((k) => f(c[k].turn90.adds))]], {
      x: 5.7, y: 3.45, w: 7.03, colW: [2.2, 1.6, 1.6, 1.63], fs: 17, rowH: [0.46, 0.5, 0.5], align: ['left', 'center', 'center', 'center'],
    });
  }
  eq('add', 5.7, 5.15, 7.03, 1.15, 15);
  src(s, cites('hinterstoisser2013') + '. Own calculation, label of the can ignored', 5.7, 6.42, 7.03);

  s = D.deep(
    'D1.G15',
    'Text left',
    'The largest error, after the best symmetry',
    [
      'The benchmark BOP uses three other errors.',
      '**MSSD** is the **largest** distance of a point. Before that it tries all symmetries **S** of the thing and keeps the best one.',
      'Now the table says what we want: the cup is wrong by 114 mm, the can and the orange are right.',
      '**MSPD** measures the same in pixels of the picture. **VSD** compares only the surface that the camera can see.',
    ],
    `MSSD, MSPD, VSD (Hodaň and others, 2020)
MSSD: maximum symmetry-aware surface distance. It is the right question for a robot hand: how far is the worst point?
MSPD: maximum symmetry-aware projection distance. It is right for pictures, for example to draw a virtual cup over a real one. An error in the direction of the view hardly counts.
VSD: visible surface discrepancy. If the handle is hidden, all turns that keep it hidden look the same and get the same score. This is our case of 7 in 100 views. A wrong turn that would bring the handle into view changes the visible surface, and it is still counted as an error.

THE LIST OF SYMMETRIES must be written by hand or calculated for each model. For round things it is a whole circle. The benchmark uses many small steps.

SMALLER ERRORS of the cup: a shift of 5 mm gives ADD 5.0, ADD-S 2.7, MSSD 5.0 mm. A turn of 10 degrees gives ADD 5.9, ADD-S 2.0, MSSD 14 mm.

A HINT for your own project: report MSSD in millimetres. Everybody can compare this with the free space beside the fingers.`,
  );
  eq('mssd', 5.7, 1.35, 7.03, 1.15, 23);
  {
    const c = N.scores,
      f = (v) => (v < 0.05 ? '0' : v < 9.95 ? v.toFixed(1) : String(Math.round(v))) + ' mm';
    D.table(
      s,
      [
        ['Error of the cup', 'ADD', 'ADD-S', 'MSSD'],
        ...[['shifted by 5 mm', 'shift5'], ['turned by 10°', 'turn10'], ['turned by 90°', 'turn90']].map((r) => ['**' + r[0] + '**', f(c.cup[r[1]].add), f(c.cup[r[1]].adds), f(c.cup[r[1]].mssd)]),
        ['**can, turned by 90°**', f(c.can.turn90.add), f(c.can.turn90.adds), f(c.can.turn90.mssd)],
      ],
      { x: 5.7, y: 2.75, w: 7.03, colW: [2.95, 1.35, 1.35, 1.38], fs: 17.5, rowH: [0.5, 0.65, 0.65, 0.65, 0.65], align: ['left', 'center', 'center', 'center'] },
    );
  }
  src(s, 'Definitions: ' + cites('hodan2020', 'bop2019') + '. Own calculation', 5.7, 6.1, 7.03);

  s = D.deep(
    'D1.G15',
    'Text left',
    'From millimetres to points',
    [
      'BOP does not ask “right or wrong?” once. It asks ten times, with ten limits: 5%, 10%, … 50% of the diameter of the thing.',
      'The share of right answers, averaged over all limits and over the three errors, is the **average recall**.',
      'Our cup has a diameter of 130 mm. A turn of 10° (MSSD 14 mm) passes 8 of the 10 limits.',
      'The strictest limit is 6.5 mm. Our gripper has 2.5 mm. **Even a pose with full points can miss the cup.**',
    ],
    `HOW THE POINTS ARE MADE
MSSD: limits from 5% to 50% of the diameter in steps of 5%. For the cup: 6.5, 13, 20, 26, 33, 39, 46, 52, 59, 65 mm.
MSPD: limits from 5 to 50 pixels for a picture 640 pixels wide.
VSD: the same ten values, combined with limits for the distance.
Recall: right poses divided by all poses that should have been found. AR is the mean of the three recalls, then the mean over all data sets.

SO “82 of 100” does not mean that 82% of the poses are good enough for a hand. Some of the lost points come from things that were not found at all.

FOR A ROBOT ask another question: at which share of the pictures is the MSSD smaller than MY free space? Draw this share over the limit, and read the curve at your own number.

THE THREE BIG ROWS on the right show the cup.`,
  );
  rows(
    s,
    [
      ['shift of 5 mm', 'MSSD 5 mm: passes **10 of 10** limits', X.OK],
      ['turn of 10°', 'MSSD 14 mm: passes **8 of 10** limits', X.S],
      ['turn of 90°', 'MSSD 114 mm: passes **none**', X.A],
    ],
    5.7,
    1.4,
    7.03,
    0.95,
    0.16,
    2.3,
    { f1: 18, f2: 18 },
  );
  big(s, 5.7, 4.85, 3.43, '6.5 mm', 'strictest limit for the cup', X.T, 1.3);
  big(s, 9.3, 4.85, 3.43, '2.5 mm', 'free space beside each finger', X.A, 1.3);
  src(s, 'Limits: ' + cites('bop2019') + '. Own calculation for the cup of part 1', 5.7, 6.35, 7.03);

  // ──────────────── G16
  s = D.deep(
    'D1.G16',
    'Text left',
    'A small network, from input to loss',
    [
      'These slides open the small network of D1.3: what goes in, how it learns, and how to test it.',
      '**In:** 25 × 17 pixels around the hand, and 12 numbers for the width. **Out:** q, a number between 0 and 1.',
      'The **loss** compares q with the mark y (1 = good, 0 = bad). It is large if the network is sure and wrong.',
      'The picture is turned **with the hand**. So the network does not have to learn that a turned hammer is still a hammer.',
    ],
    `OUR SMALL NETWORK
INPUT: 425 pixels plus 12 numbers = 437. The width is given as a soft position on a scale from 8 to 84 mm.
THE MARK y is 1 if all three are true: less than 24 degrees crooked, arm below 25 mm, more than 5 mm of room. This yes/no rule is not the sum of D1.2 (minus angle minus arm plus 2 times room), so its order of the grasps can differ.
LAYERS: 437 to 64 to 64 to 1, with ReLU in between and a sigmoid at the end. Weights: 437·64 + 64 + 64·64 + 64 + 64 + 1 = 32,257.
TRAINING: Adam, step 0.0015, 128 examples in each step, a small penalty on large weights (3e-4), between 700 and 6,000 steps. Written in plain NumPy: source/D1/D1_part2_numbers_net.py. It needs less than a minute.

THE CROP TURNED WITH THE HAND is the most important idea. Dex-Net 2.0 does the same: the picture is moved and turned so that the grasp is always in the middle. This is a symmetry that is built in (compare D1.G3 in part 1).

THE SHARE OF GOOD MARKS in the training is 22%. Imagine that only 1% were good. A network that answers 0.01 for everything then has a loss of only 0.056, and it never calls a grasp good. One can show good examples more often or give them more weight. Then q is no longer the chance of “good” in the real mixture, and it must be corrected (calibration, last slide of this item).

REAL NETWORKS read point clouds with thousands of points; the overview of Newbury and others (2023) sorts them by input, output and training data.`,
  );
  eq('loss', 5.7, 1.35, 7.03, 1.1, 23);
  D.table(
    s,
    [
      ['q of the network', 'mark y', 'loss'],
      ['0.98', 'good (1)', '0.02'],
      ['0.60', 'good (1)', '0.51'],
      ['0.02', 'good (1)', '[[a|3.91]]'],
      ['0.02', 'bad (0)', '0.02'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [2.75, 2.2, 2.08], fs: 17.5, rowH: [0.5, 0.56, 0.56, 0.56, 0.56], align: ['center', 'center', 'center'] },
  );
  D.card(s, 5.7, 5.65, 7.03, 0.7);
  D.txt(s, '437 inputs, two layers of 64, 32,257 weights', { x: 5.95, y: 5.65, w: 6.55, h: 0.7, fontSize: 17, valign: 'middle' });
  src(s, 'Overview of real networks: ' + cites('newbury2023'), 5.7, 6.45, 7.03);

  s = D.deep(
    'D1.G16',
    'Text left',
    'One network proposes, one judges',
    [
      'Our small network only gives marks. The guesses come from a random program. In space most random guesses are bad.',
      'GraspGen uses **two** networks. The first one proposes grasps. It is a **diffusion model**: it starts with random poses and removes the “noise” step by step.',
      'The second one gives marks to the proposals.',
      'Its best training examples are the **mistakes of the first one**. The authors call this on-generator training.',
    ],
    `PROPOSE AND JUDGE
Statements of the authors (GraspGen 2025, GraspGen-X 2026, NVIDIA).

WHY DIFFUSION? For one cup there are many good grasps, at the rim, at the handle, around the body. A network that must give ONE answer would give the mean of them: somewhere in the air. A diffusion model can give a different good answer each time (D2 uses the same idea for movements).

WHY TRAIN THE JUDGE ON THE MISTAKES OF THE PROPOSER? If the judge sees only random bad grasps, they are easy to recognise. The proposer makes mistakes that look good. The judge has to learn exactly these.

THE MARKS come from the shaking test in Isaac Sim. GraspGen-X: the published model learned from more than 2 billion grasps with 32 made-up hands and more than 8,000 things.

THE HAND AS INPUT: the network sees the space that the fingers sweep when they close. So a new hand needs its drawing, not a new training. The authors tested several real hands that were not in the training.`,
  );
  {
    const L = [
      ['Random poses', 'around the thing', X.G],
      ['Proposer', 'removes the noise step by step', X.A],
      ['Judge', 'gives a mark to each proposal', X.T],
      ['The arm', 'takes the best one that it can reach', X.OK],
    ];
    L.forEach((r, i) => {
      const y = 1.4 + i * 1.2;
      D.card(s, 5.7, y, 7.03, 0.95);
      D.dot(s, 5.92, y + 0.165, 0.62, r[2], String(i + 1), { fs: 19 });
      D.txt(s, r[0], { x: 6.8, y, w: 2.0, h: 0.95, fontSize: 19, bold: true, valign: 'middle', color: r[2] });
      D.txt(s, r[1], { x: 8.8, y, w: 3.8, h: 0.95, fontSize: 17, valign: 'middle' });
      if (i < 3) D.line(s, 6.23, y + 0.95, 6.23, y + 1.2, { color: X.INK, w: 2.25, arrow: true });
    });
  }
  src(s, 'State of December 2026, statements of the authors: ' + cites('han2026', 'graspgenx_code'), 5.7, 6.3, 7.03);

  s = D.deep(
    'D1.G16',
    'Text left',
    'Take only what it is sure about',
    [
      'A robot at a full box does not need an answer for every thing. It can take the one with the highest mark.',
      'We sorted 300 new shapes by the best mark that the network gave. On the left of the chart: only the surest ones.',
      'With 40,000 examples: all shapes 80%, the surer half **93%**.',
      'So the same network can be “80%” or “93%”. Ask how much of the test was answered: the **coverage**.',
    ],
    `COVERAGE AND PRECISION
The horizontal axis is the coverage: the share of the shapes for which the robot dares to act. The vertical axis is the precision: how many of these choices were good.

NUMBERS (mean of five trainings), all, half, quarter:
40,000 examples: 80, 93, 98%. 3,000: 68, 79, 83%. 300: 57, 72, 78%.

The curve of a badly trained network is lower and flatter: its marks say less.

THE NAME in papers: precision-coverage curve. It is not the average precision (AP) of detectors: there the horizontal axis is the recall, the share of all good ones that were found. When two networks are compared, compare the whole curves on the same test. A network that is silent more often looks better.

IN BIN PICKING a high mark for one thing is enough (D1.7). If every single thing must be taken, for example the last one in the box, the right end of the curve counts.`,
  );
  {
    const c = N.coverage,
      x = Array.from({ length: 30 }, (_, i) => +((100 * (10 * (i + 1))) / 300).toFixed(1)),
      from = 2;
    lines(
      s,
      x.slice(from),
      [
        ['40,000 examples', c['40000'].curve.slice(from).map(p1), 't'],
        ['3,000', c['3000'].curve.slice(from).map(p1), 's'],
        ['300', c['300'].curve.slice(from).map(p1), 'a'],
      ],
      5.7, 1.35, 7.03, 4.7,
      { title: 'Good choices among the answered shapes, percent', xt: 'Answered shapes, percent (coverage)', xu: 20, xf: '0', x0: 0, x1: 100, lo: 50, hi: 100, unit: 10, alt: 'Three falling curves. With 40,000 examples from 98 percent at low coverage to 80 percent at full coverage; with 300 examples from 82 to 57 percent' },
    );
  }
  src(s, 'Own calculation: 300 new shapes, mean of five trainings', 5.7, 6.2, 7.03);

  s = D.deep(
    'D1.G16',
    'Text left',
    'A mark of 0.96 is not 96%',
    [
      'The output q looks like a chance. Is it one? We collected all grasps with a similar mark and counted the good ones.',
      'After 300 examples, grasps with a mark of about **0.96** were good in only **57%** of the cases.',
      'With 40,000 examples: 0.94 against 84%. Better, but still too sure.',
      'This is called **calibration**. It can be corrected afterwards with a small extra set of examples.',
    ],
    `CALIBRATION
THE TABLE: all marks between 0.8 and 1 were put into one group, and those between 0 and 0.2 into another. First number: the mean mark of the group. Second number: the share of grasps that were really good. One training for each row.

WHY TOO SURE? The training goes on lowering the loss of examples that are already right, by pushing q towards 0 and 1. On new shapes this certainty is not deserved.

HOW TO CORRECT IT: take shapes that were not used in the training, and find one number T, so that sigmoid(z / T) fits the counted shares (temperature scaling). The order of the grasps does not change, so the best grasp stays the same. But now “0.8” means something, and a robot can compare it with the cost of a drop.

A CORRECTED MARK is only right for things like those in the test. For a new kind of thing (round against straight-sided) it is wrong again.

Compare part 1: “a score is not a chance” for detectors.`,
  );
  {
    const c = N.coverage,
      f = (k, i) => [c[k].bins[i][0].toFixed(2), p0(c[k].bins[i][1]) + '%'];
    D.table(
      s,
      [
        ['Examples', 'high marks, mean', 'high marks, good', 'low marks, mean', 'low marks, good'],
        ...['300', '3000', '40000'].map((k) => ['**' + (+k).toLocaleString('en-US') + '**', f(k, 4)[0], '[[a|' + f(k, 4)[1] + ']]', f(k, 0)[0], f(k, 0)[1]]),
      ].map((r) => [r[0], r[1], r[2], r[4]]),
      { x: 5.7, y: 1.4, w: 7.03, colW: [1.45, 1.86, 1.86, 1.86], fs: 17, rowH: [0.8, 0.75, 0.75, 0.75], align: ['left', 'center', 'center', 'center'] },
    );
  }
  D.txt(s, 'High marks: 0.8 to 1. Low marks: below 0.2. “Good”: the share of these grasps that were good.', { x: 5.7, y: 4.6, w: 7.03, h: 0.7, fontSize: 15, color: X.G });
  D.card(s, 5.7, 5.4, 7.03, 0.85);
  D.txt(s, 'Marks are good for **sorting**. As a chance, they must be tested.', { x: 5.95, y: 5.4, w: 6.55, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, 'Own calculation: 300 new shapes, 60 grasps each', 5.7, 6.4, 7.03);

  // ──────────────── G17
  s = D.deep(
    'D1.G17',
    'Text left',
    'If some things can never be held',
    [
      'With this formula you can see whether a second try is worth the time.',
      '**h** is the share of things that this hand can never hold, **q** the chance of one try for all others, **P** the share that is held after k tries.',
      'Two robots, both 93.3% at the first try. If every failure is bad luck (h = 0), two tries give 99.6%.',
      'If 5% of the things are hopeless, two tries give 95.0%. More tries bring almost nothing.',
    ],
    `WHEN TRYING AGAIN HELPS
FOR h = 0.05 the chance q must be 0.933 / 0.95 = 0.982, so that both robots start with 93.3%.
After 2 tries: 0.95 · (1 - 0.018²) = 0.9497. After 5 tries: 0.9500.

HOW TO SEE THE DIFFERENCE IN A TEST: write down for every thing how many tries it needed. If the second try fails much more often than the first, some things are harder than others. With h = 0.05: of the 67 failures among 1,000 things, 50 fail again. With h = 0: only 4 or 5.

A HOPELESS SHARE IS ONE POSSIBLE EXPLANATION, and the simplest one. Things with different chances, some 99% and some 50%, give similar numbers. Two rates alone cannot tell which one is true. Look at the things that failed.

TIME: every second try costs as much time as a first one.

WHAT HELPS AGAINST h: another hand, a suction cup, a new view, a push. Not another try with the same hand and the same picture.

THIS IS THE REASON why success rates per ATTEMPT and per THING differ. AnyGrasp reports both: 93.3% per attempt and 99.8% per thing. Its hopeless share was small in that test.`,
  );
  {
    const w = N.picks.worlds,
      k = ['1', '2', '3', '4', '5'];
    s.addChart(
      pres.charts.LINE,
      [
        { name: 'every failure is bad luck', labels: k, values: w['0.0'].after.map((v) => +(100 * v).toFixed(2)) },
        { name: '5% can never be held', labels: k, values: w['0.05'].after.map((v) => +(100 * v).toFixed(2)) },
      ],
      {
        x: 5.7, y: 1.35, w: 7.03, h: 3.75, chartColors: [HX.k, HX.a], lineSize: 3, lineDataSymbolSize: 8, ...D.chartFonts, catAxisLabelFontSize: 14, valAxisLabelFontSize: 13, valAxisMinVal: 90, valAxisMaxVal: 100, valAxisMajorUnit: 2,
        showLegend: true, legendPos: 'b', legendFontSize: 14, legendColor: X.INK, showCatAxisTitle: true, catAxisTitle: 'Number of tries', catAxisTitleFontSize: 13, catAxisTitleColor: X.G, showTitle: true,
        title: 'Things that are held, percent (axis starts at 90)', titleFontSize: 15, titleColor: X.INK, objectName: 'Second tries', altText: 'Line chart: both start at 93.3 percent. One rises to 99.6 after two tries, the other stays at 95.0',
      },
    );
  }
  eq('retry', 5.7, 5.2, 7.03, 1.05, 22);
  src(s, 'Own calculation. Rates per attempt and per thing: ' + cites('fang2023'), 5.7, 6.38, 7.03);

  s = D.deep(
    'D1.G17',
    'Text left',
    'Fast or careful?',
    [
      'A company compares two robots. One is fast, one is careful.',
      'The **fast** one makes a grasp every 4 s, and 93.3% of them work. The **careful** one needs 5 s and has 98%.',
      'The fast one delivers 840 things per hour and the careful one 706. But the fast one drops 60 and the careful one 14.',
      'If a person needs 20 s for every drop, the fast robot costs 20 minutes of work per hour, the careful one 5.',
    ],
    `PICKS PER HOUR
FAST: 3,600 / 4 = 900 tries, times 0.933 = 840 things, 60 drops.
CAREFUL: 3,600 / 5 = 720 tries, times 0.98 = 706 things, 14 drops. The second robot is an invented example.

THE TIME OF A PERSON: 60 times 20 s = 20 minutes; 14 times 20 s = 4.8 minutes.

WHAT ELSE BELONGS INTO THE COMPARISON: damaged things; the time when the box is nearly empty, because then the last things in the corners need several tries; the time for changing boxes; and how often a person must come. Companies often count “human interventions per 1,000 picks”.

A WARNING ABOUT PICKS PER HOUR in papers: some count tries, some count successful tries, some calculate from the time of the arm alone without the camera. Read the definition first.

TESTS: how many tries does one need to show that 98% is really better than 93.3%? D2.G23 has the calculation. Its formula gives 292 tries for each robot, and Fisher's exact test needs about 320 (limit 5%, a chance of 80% to see the difference).`,
  );
  D.table(
    s,
    [
      ['In one hour', 'Fast', 'Careful'],
      ['**Tries**', '900', '720'],
      ['**Things delivered**', '[[k|840]]', '706'],
      ['**Drops**', '[[a|60]]', '14'],
      ['**Work of a person**', '[[a|20 min]]', '5 min'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.03, 2.0, 2.0], fs: 19, rowH: [0.55, 0.78, 0.78, 0.78, 0.78], align: ['left', 'center', 'center'] },
  );
  D.card(s, 5.7, 5.35, 7.03, 0.95);
  D.txt(s, 'Which one is better depends on the cost of a drop.', { x: 5.95, y: 5.35, w: 6.55, h: 0.95, fontSize: 19, valign: 'middle' });
  src(s, 'Example with own numbers. 900 per hour and 93.3%: ' + cites('fang2023'), 5.7, 6.42, 7.03);

  // ──────────────── G18
  s = D.deep(
    'D1.G18',
    'Text left',
    'Four ways to describe a towel',
    [
      'These slides show what a program can store instead of a pose.',
      '**Key points:** a few places that matter for the job, such as corners.',
      '**The points of the camera:** easy to get, but only the visible side.',
      '**A net of nodes:** complete, and one can calculate with it. But somebody must fit it to the picture, also where the cloth is hidden.',
      '**A learned code:** a network presses the picture into some hundred numbers. Their meaning is not known.',
    ],
    `STATES OF SOFT THINGS
A STATE is the set of numbers that one needs to say what happens next. For a stiff cup: 6 numbers (12 with the speeds). For cloth there is no small set in general. So one chooses a description for the job.

NUMBERS IN THE PICTURE: 4 corners times 3 = 12. The net has 26 times 26 nodes times 3 = 2,028. Our towel in the main part is this net.

THE HARD STEP is not to choose the description but to FIND it in a picture: fold a towel once, and half of its nodes are hidden. Programs use a simulated towel that follows the camera picture, or a network that has learned from simulated towels.

FOR CABLES one uses a line of points along the middle, or a curve with few parameters.

Overview with many references: Yin, Varava and Kragic, 2021.`,
  );
  await fig(s, A + 'D1_part2_G18_states.png', 'The same towel as four key points, as points of a camera, as a net of 26 by 26 nodes, and as a learned code', {
    key: 'Choose the smallest description that still answers the question of the job.',
    src: 'Overview: ' + cites('yin2021'),
  });

  s = D.deep(
    'D1.G18',
    'Text left',
    'A knot as a list of crossings',
    [
      'For tying a knot, the exact shape of the cable is not important. Important is **which part lies over which**.',
      'In one picture, walk along the cable from the black end. Give each crossing a number. Write + if you walk over it, and − if you walk under it.',
      'Bend the cable: the list stays the same as long as no crossing appears, disappears or changes its place in the order.',
      'A robot can plan with such lists: each step adds or removes a crossing.',
    ],
    `CABLE TOPOLOGY
THE LOOP: one crossing, first under, then over: 1- 1+. If one pulls at both ends, it opens.
THE OVERHAND KNOT: 1+ 2- 3+ 1- 2+ 3-. If one pulls at both ends, it becomes tight. Over and under alternate in both lists, so this alone does not show whether something is a knot. These lists were calculated from the drawn curves.

THE LIST BELONGS TO ONE VIEW. If the camera moves, crossings can appear or disappear, although the knot is the same. Three kinds of small changes (the Reidemeister moves) connect all pictures of the same knot: a loop is added or removed, one part slides over another one, or a part slides across a crossing. So two different lists can belong to the same knot. For a cable with two free ends one must also say that the ends stay outside: with a free end every knot can be opened.

ROBOTS: Takamatsu and others (2006) described knots by such crossings, listed which moves of the hand change the list, and let a robot tie an overhand knot that it had seen.

IN A FACTORY the question is often the opposite: is the cable of the machine free of loops? The list answers it.

The sign can also say from which side the crossing is passed. Then the list tells left-handed from right-handed knots.`,
  );
  await fig(s, A + 'D1_part2_G18_crossing.png', 'Left: a loop with one crossing, code 1 minus 1 plus. Right: an overhand knot with three crossings, code 1 plus 2 minus 3 plus 1 minus 2 plus 3 minus', {
    key: 'The list belongs to **one picture** of the knot. Another view can give another list.',
    src: 'Knots by robots: ' + cites('takamatsu2006') + '. Own drawing and code',
  });

  s = D.deep(
    'D1.G18',
    'Text top',
    'Which description for which job?',
    ['The same towel or cable needs different numbers in different jobs. A smaller description is easier to measure, and it forgets more.'],
    `CHOOSING A DESCRIPTION
FOLDING: two corners are enough to spread a towel. For the fold itself one needs the outline on the table.
SPREADING A SHIRT: SpeedFolding does not calculate any state. The network looks at the picture and says where the two hands should pull.
A CABLE THROUGH A HOLE: only the end matters, about 50 mm of it: place and direction.
A CABLE ALONG A WALL WITH CLIPS: a line of points, because the shape matters.
A KNOT: the crossings.
DOUGH: the outline and the thickness, or a height map.

WHAT IS FORGOTTEN: key points say nothing about a fold between them. A list of crossings says nothing about the length that is left at the end. So the last centimetres of a job often need another description than the beginning.

A GOOD TEST: write down two states that your description cannot distinguish. Does the job need to know the difference?`,
  );
  D.table(
    s,
    [
      ['The job', 'What to store', 'What is forgotten'],
      ['**Spread a towel**', 'two corners', 'the folds between them'],
      ['**Put a cable into a plug**', 'place and direction of its end', 'the rest of the cable'],
      ['**Lay a cable into clips**', 'a line of 10 to 50 points', 'twist about its own axis'],
      ['**Tie a knot**', 'the list of crossings', 'lengths and exact shape'],
      ['**Smooth out a shirt**', 'the picture itself, or a learned code', 'what lies hidden inside'],
    ],
    { x: 0.6, y: 2.1, w: 12.13, colW: [3.9, 4.4, 3.83], fs: 17.5, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  src(s, 'More examples: ' + cites('yin2021', 'avigal2022'));

  // ──────────────── G19
  s = D.deep(
    'D1.G19',
    'Text left',
    'Measure how stiff a cable is',
    [
      'You need a table, a ruler and a scale. Then a program can say how the cable will hang.',
      'Let 100 mm of the cable stand out over the edge. Ours hangs **10 mm** lower at its end. It weighs 40 g per metre.',
      'From this we get its stiffness **EI**, here 4.9 × 10⁻⁴ Nm². **q** is the weight of one metre, 0.39 N/m.',
      'The formula is for small bends only. At 200 mm it says 160 mm. The full model says 115.',
    ],
    `BENDING AGAINST WEIGHT
THE FORMULA is the one of a beam that is held at one end and bends under its own weight: δ = q L⁴ / (8 EI).
q = 0.040 kg/m · 9.81 = 0.392 N/m. EI = 0.392 · 0.1⁴ / (8 · 0.010) = 4.9e-4 Nm².

THE CABLE is an example with round numbers, not a product.

THE FULL MODEL (next slides) at 50, 100, 150, 200 mm: 0.6, 9.9, 47, 115 mm. The formula: 0.6, 10, 51, 160. So it is good as long as the end hangs lower by less than about a tenth of the length.

PEIRCE USED THE SAME TEST FOR CLOTH in 1930: a strip slides over an edge until its end reaches a line of 41.5 degrees. The method is still used for textiles today.

WHAT DISTURBS: a cable remembers its roll. Turn it by 180 degrees about its axis, measure again, and take the mean. Warm cables are softer.`,
  );
  await fig(s, A + 'D1_part2_G19_edge.png', 'A cable over the edge of a table, four lengths: 50 mm out hangs 0.6 mm lower, 100 mm 10, 150 mm 47, 200 mm 115 mm lower', {});
  eq('sag', 5.7, 4.65, 7.03, 1.35, 25);
  src(s, 'Test with an edge: ' + cites('peirce1930') + '. Own calculation', 5.7, 6.15, 7.03);

  s = D.deep(
    'D1.G19',
    'Text right',
    'The model in twenty lines',
    [
      'We cut the cable into n straight pieces of length h. **a** holds the angle of each piece.',
      'Bending costs energy, and so does height. The cable takes the shape with the **least energy**.',
      'In the formula θ is the angle, z the height of piece i. The spring at the table is only in the program.',
      'The program finds this shape and gives how much lower the end hangs: 9.9 mm for 100 mm.',
    ],
    `SHORT STIFF PIECES WITH SPRINGS
ENERGY: between two neighbouring pieces sits a spring with the stiffness EI/h. The first piece is held by the table, so its spring is twice as stiff (half a piece long). Each piece has the weight q·h at the height of its middle.

np.diff(a) is the difference of neighbouring angles, np.cumsum adds up the heights.

THE RESULT for L = 0.1 is 0.0099 m. With 30 pieces it differs from 60 pieces by less than 0.1 mm.

TESTS THAT YOU SHOULD DO with every such program: EI very large gives a straight piece (result near 0). EI very small gives a cable that hangs straight down (result near L). Both work here.

WHAT IS LEFT OUT: twist about the own axis, contact with the table and with itself, friction, memory of the roll. “Discrete elastic rods” (Bergou and others, 2008) is the same idea in space, with twist. Physics engines such as MuJoCo have ready elements for cables and cloth (C2).`,
  );
  D.code(
    s,
    `import numpy as np
from scipy.optimize import minimize

q, EI = 0.040 * 9.81, 4.9e-4     # N/m, N m^2

def energy(a, h):
    bend = EI / (2 * h) * np.sum(np.diff(a)**2)
    bend += EI / h * a[0]**2         # held by the table
    z = np.cumsum(h * np.sin(a)) - h * np.sin(a) / 2
    return bend + q * h * np.sum(z)

def hangs_lower(L, n=30):
    h = L / n
    scale = q * L * L                # numbers near 1
    r = minimize(lambda a: energy(a, h) / scale,
                 np.full(n, -0.1), method="BFGS",
                 options=dict(gtol=1e-7, maxiter=2000))
    return -np.sum(h * np.sin(r.x))

print(hangs_lower(0.1))              # 0.0099`,
    0.6, 1.15, 7.1, 4.85, 14,
  );
  D.card(s, 0.6, 6.08, 7.1, 0.78);
  D.eq(s, 'D1_part2_new_energy', 0.75, 6.08, { fs: 17, w: 6.8, h: 0.78 });
  src(s, 'In space, with twist: ' + cites('bergou2008'), 8.1, 6.4, 4.6);

  s = D.deep(
    'D1.G19',
    'Text left',
    'Stick or chain?',
    [
      'One length says how a cable behaves: the **bending length**. It comes from the stiffness **EI** and the weight **q**. For our cable it is 108 mm.',
      'Much **shorter** pieces stand out like a stick. The robot can push them into a hole.',
      'Much **longer** pieces hang like a chain. Then the stiffness hardly matters for the lowest point: 50 times softer or 20 times stiffer moves it by less than 2 mm.',
      'But the smallest bend radius, at the hands, changes a lot: 10, 48, 60 mm.',
    ],
    `THE BENDING LENGTH
It comes from comparing bending and weight: EI/ℓ² against q·ℓ gives ℓ_b = (EI/q)^(1/3). Peirce defined his number for cloth in almost the same way, with another factor.

THE PICTURE: 400 mm of cable between two hands that are 300 mm apart and hold the ends level. Lowest point: 118 mm for the softest, 118 for the cable, 117 for the stiffest. A chain without any stiffness: 118 mm. This is for level ends and a cable that is clearly longer than its bending length. With turned ends or a short cable the stiffness matters for the place too.

THE SMALLEST RADIUS is directly at the hand in all three cases: the hand holds the cable level, and the weight bends it down there.

WHY IS THIS USEFUL? To predict how low such a long cable hangs, a robot does not need to know its stiffness. To predict whether it will break or whether it fits around a corner, it does. Data sheets give a smallest allowed bend radius. Compare it with the radius at the hand.

RULE FOR PLUGGING IN: hold a cable close to its end, clearly closer than the bending length. Then it behaves like a stiff thing, and everything from D1.2 works again. For our cable: 20 to 30 mm behind the plug.`,
  );
  await fig(s, A + 'D1_part2_G19_hang.png', 'Three cables of different stiffness hang between two hands. The lowest points are almost the same, the bends near the hands differ', {});
  eq('length', 5.7, 4.9, 7.03, 1.2, 23);
  src(s, 'Own calculation with the model of the last slide', 5.7, 6.25, 7.03);

  // ──────────────── G20
  s = D.deep(
    'D1.G20',
    'Text left',
    'Move the hand, watch the shape',
    [
      'You can bring a cable into a wanted shape without knowing its stiffness.',
      'A camera sees ten marks on the cable, together **y**. The wanted places are **y***.',
      'First the hand makes three small test movements. They show how each mark moves: the matrix **J**.',
      'Then every step moves the hand so that the error becomes smaller. **λ** = 0.5: only half of the way.',
      'After 10 steps the error (root mean square of the ten distances) falls from 131 mm to below 1 mm.',
    ],
    `SHAPE CONTROL
The left end of the cable is held. The right hand moves in the plane: x, y and turn, so u has three numbers and J is 20 by 3. J⁺ is the pseudo-inverse (A2.3): the movement that makes the squared error smallest.

THE SAME LOOP AS VISUAL SERVOING (B2.7): there the camera watches a stiff thing, here a soft one.

THE ANIMATION keeps the matrix J that was measured at the start: 131 mm at step 0, 47 mm at step 4, 0.9 mm at step 10. The next slide corrects J on the way.

THREE NUMBERS FOR TWENTY: the hand can reach only shapes that belong to some pose of the hand. Our wanted shape was made with such a pose. For any other shape the error stops at a value above zero, and this is not a mistake of the controller.

THE ERROR: take the ten distances between marks and wanted places, square them, take the mean and the root. At the start this is 131 mm; the plain mean of the ten distances is 119 mm.

LIMITS: at most 3 cm in x, 3 cm in y and 17 degrees in one step. With larger steps the cable can jump into another shape, for example a loop, and J is worthless.

THE SIMULATION uses the model of D1.G19 without weight: a cable that lies on a smooth table, 500 mm long.

SAFETY: a cable under tension can whip back, and a pulled cable can tear things down. Stop the program when the force in the wrist passes a limit; this protects the cable, not a person. Nobody is within reach of the arm. Never try this with a cable that has power.`,
  );
  await fig(s, G + 'D1_part2_G20_shape.gif', 'Animation: a hand moves the right end of a cable until ten marks on it lie on the wanted violet shape. The error falls from 131 mm to below 1 mm', {});
  eq('step', 5.7, 5.1, 7.03, 1.1, 25);
  src(s, 'Own simulation. Shape control of this kind: ' + cites('navarro2013', 'berenson2013'), 5.7, 6.35, 7.03);

  s = D.deep(
    'D1.G20',
    'Text left',
    'Correct the matrix while you work',
    [
      'J was measured at the start. When the shape changes, J is not right any more.',
      '**Broyden** corrects it after every step: Δu is what the hand did, Δy is what the marks did. The part that J did not predict is added.',
      'In our example this saves about one step. The fixed matrix also arrives.',
      'If the camera has a noise of 1 mm in x and y, both end at an error of 1 to 2 mm. No matrix can remove this.',
    ],
    `LEARNING THE MATRIX IN EACH STEP
THE FORMULA changes J as little as possible so that it explains the last step exactly. “As little as possible” needs a common unit for metres and radians. So Δu is first divided by its largest step: 3 cm, 3 cm and 17 degrees. The columns of J are multiplied by the same numbers. Without this the turn counts too little or too much: with plain metres and radians our example needs 13 steps instead of 9.

THE RESULT without noise: the error is below 1 mm after 9 steps with the correction, after 10 without. So for this job the correction is not necessary. It becomes important when the start and the goal are farther apart, or when the cable slips in the hand.

WITH NOISE the correction can also harm: when the steps become very small, Δy is mostly noise and J learns nonsense. Our program therefore corrects J only if the step was larger than 2% of the largest step.

WHERE DO 1 TO 2 MM COME FROM? A noise of 1 mm in x and 1 mm in y gives an error of about 1.4 mm (root mean square), even if every mark lies exactly at its place.

LITERATURE: Navarro-Alarcón and others (2013) proved for elastic things that such a loop comes to rest, under assumptions. Berenson (2013) did not measure J at all but used a simple rule: points near the hand follow the hand more than points far away.

FOR CLOTH that is folded over itself, none of this is enough, because the marks are hidden. There, learned policies are used (D2).`,
  );
  {
    const e = N.shape.error_mm,
      k = Array.from({ length: 16 }, (_, i) => i);
    lines(s, k, [['corrected matrix', e.updated_0mm.slice(0, 16).map((v) => +v.toFixed(2)), 't'], ['fixed matrix', e.fixed_0mm.slice(0, 16).map((v) => +v.toFixed(2)), 'a'], ['corrected, noise 1 mm', e.updated_1mm.slice(0, 16).map((v) => +v.toFixed(2)), 'g']], 5.7, 1.35, 7.03, 3.75, {
      title: 'Error of the ten marks (mm)', xt: 'Step', xu: 5, xf: '0', x0: 0, x1: 15, lo: 0, hi: 140, unit: 35, alt: 'Line chart: three curves fall from 131 mm to about zero within ten steps; with noise the curve ends at about 2 mm',
    });
  }
  eq('broyden', 5.7, 5.2, 7.03, 1.1, 21);
  src(s, 'Own simulation. Stability for elastic things: ' + cites('navarro2013'), 5.7, 6.42, 7.03);
};
