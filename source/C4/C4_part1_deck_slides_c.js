// third part of deck C4_1: Go deeper, C4.G1 to C4.G10. Part 2 of the lecture (C4_2) continues with C4.G11.
// All numbers: C4/C4_part1_numbers.py, figures: C4/C4_part1_go_deeper.py
module.exports = async (H, J, M) => {
  const { D, X, A, src, big, fig, cites, lines } = H;
  let s;
  const eq = (name, x, y, w, h, fs) => {
    D.card(s, x, y, w, h);
    D.eq(s, 'C4_part1_eq_' + name, x + 0.15, y, { fs, w: w - 0.3, h });
  };

  D.deepOpener(
    [
      ['C4.G1', 'The grid map as a filter', 'Where the points come from, four assumptions, counting instead of adding'],
      ['C4.G2', 'Storing space', 'Block, hash table, tree: what each of them costs in the museum'],
      ['C4.G3', 'Scan matching', 'Point to line, one step of the calculation, how good the guess must be, search'],
      ['C4.G4', 'The pose graph as least squares', 'The error of a spring, the matrix, the fixed place, comparison with training'],
      ['C4.G5', 'Finding and refusing loops', 'Candidates, a test with limits, springs that can tear'],
      ['C4.G6', 'The particle filter on a map', 'The formula, weights from a table, 90 beams, drawing in code'],
      ['C4.G7', 'Frames and parameters', 'A correction that also turns, settings of slam_toolbox and AMCL'],
      ['C4.G8', 'Costmaps in detail', 'The formula in linear time, two circles, the angle, the order of the layers'],
      ['C4.G9', 'Three families of SLAM programs', 'Filter, particles, graph'],
      ['C4.G10', 'Enough and fresh guesses', 'A formula for the number, two memories that notice a carried robot'],
    ],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need vectors, matrices and derivatives (A0), and for C4.G6 and C4.G10 the particle filter of C3.4.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 2 of this lecture (C4_2) continues the numbers. Factor graphs, inertial sensors, three-dimensional scan matching and the smooth corridor are there.`,
  );

  // ──────────────── G1
  s = D.deep(
    'C4.G1',
    'Text left',
    'Where the points come from',
    [
      'Why adding is right, and what the numbers 0.85 and −0.40 mean.',
      'For one square m, Bayes’ rule is applied to m = wall and to m = free. The two results are divided. All terms that do not depend on m cancel.',
      'With the logarithm the product becomes a sum: old points plus the points of this scan, minus the points of the start.',
      'Bayes gives the **adding**. The two numbers are a choice: they say how far we trust one beam.',
    ],
    `DERIVATION
For one square with the state m (wall) or not m (free), given that the measurements are independent when m is known:

p(m | z1..t) = p(m | zt) p(zt) p(m | z1..t-1) / ( p(m) p(zt | z1..t-1) )

The same line for "not m", then divide the two lines. p(zt) and p(zt | z1..t-1) cancel:

odds_t = odds(m | zt) x odds_t-1 / odds(m)

The logarithm gives the sum on the slide. With p(m) = 0.5 the last term is 0. If you know that only 10 percent of the squares are walls, start with ln(0.1 / 0.9) = -2.2 instead. The points for a hit and a pass stay +0.85 and -0.40: they compare how well the scan fits to "wall" and to "free", and this does not depend on the start.

THE TWO NUMBERS are a description of the sensor, not a result of Bayes' rule. A better laser deserves more points. The values here are the ones of OctoMap.

p(m | zt) is called the inverse sensor model: from the measurement back to the world. 0.85 = ln(0.70 / 0.30). -0.40 = ln(0.40 / 0.60), rounded (exactly -0.405).

A finer model gives fewer points to beams that end far away, because a beam becomes wide and the angle error grows with the distance.`,
  );
  eq('g1bayes', 5.7, 1.35, 7.03, 1.9, 17);
  D.table(
    s,
    [
      ['One scan says', 'Probability of a wall', 'Points'],
      ['The beam ends here', '70%', 'ln(0.70 / 0.30) = **0.85**'],
      ['The beam passes', '40%', 'ln(0.40 / 0.60) = **−0.41**'],
      ['Nothing', '50%', '**0**'],
    ],
    { x: 5.7, y: 3.5, w: 7.03, colW: [2.2, 2.1, 2.73], fs: 16.5, rowH: [0.55, 0.55, 0.55, 0.55] },
  );
  D.txt(s, 'z: all scans up to now, L: points. The usual value for a pass is rounded to −0.40.', { x: 5.7, y: 5.85, w: 7.03, h: 0.6, fontSize: 15, color: X.G });
  src(s, `${cites('elfes1989', 'thrun2005', 'hornung2013')}`, 5.7, 6.6, 7.03);

  s = D.deep(
    'C4.G1',
    'Title only',
    'Four assumptions, and where they break',
    null,
    `ASSUMPTIONS
These four make the calculation simple. You should know them when a map looks strange.

1 SQUARES ARE INDEPENDENT. In reality walls are long. A beam that passes between two posts says something about both. Consequence: a beam that ends somewhere says "one of the squares near the end is a wall", but the program gives the points to one square. Programs that explain a whole scan at once avoid this (Thrun 2003), but they cost more.

2 THE WORLD STANDS STILL. The filter has no step "move" for the squares. A door that opens is treated as many wrong measurements. The limit of the points (main slides) is the practical repair.

3 THE POSE IS KNOWN. The filter puts the scan at one place. If the pose is wrong by more than one square, walls become thick. This is why SLAM corrects the poses first and draws the map at the end.

4 EVERY SCAN IS NEW INFORMATION. A robot that stands still for a minute counts the same information 300 times. Many programs therefore add a scan only after the robot has moved (slam_toolbox: 0.5 m or 0.5 rad).`,
  );
  D.table(
    s,
    [
      ['The calculation assumes', 'In reality', 'What you see', 'Repair'],
      ['Squares do not know each other', 'Walls are long', 'Holes in walls that are seen at a flat angle', 'Many scans, small angle steps'],
      ['The world stands still', 'Doors, chairs, people', 'Ghosts, or a door that stays closed', 'A limit for the points'],
      ['The pose is known', 'It has an error', 'Walls become thick or double', 'Correct the poses first (SLAM)'],
      ['Every scan is new information', 'A standing robot sees the same again', 'The map becomes too sure', 'Add a scan only after a movement'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 2.7, 3.4, 2.93], fs: 17, rowH: [0.5, 0.95, 0.95, 0.95, 0.95] },
  );
  D.txt(s, 'If a map looks strange, ask first: which of the four is not true here?', { x: 0.6, y: 5.95, w: 12.1, h: 0.6, fontSize: 19, valign: 'middle' });
  src(s, `${cites('thrun2005', 'thrun2003')}`);

  s = D.deep(
    'C4.G1',
    'Text left',
    'Counting instead of adding',
    [
      'Why a visitor becomes a wall in slam_toolbox.',
      'It keeps the scans. When it draws the map, it counts for every square the beams that ended and the beams that passed.',
      'If more than 10% ended there, the square is a wall. The order does not matter.',
      'A visitor stands on a square for 20 s of a 2-minute drive. That is 17% of the beams: **wall**. With our points 11 passing beams are enough to delete him.',
    ],
    `COUNTING
slam_toolbox uses the library Karto. Values in its parameter file (version 2.10): occupancy_threshold 0.1, min_pass_through 2.

THE FORMULA ON THE SLIDE IS A LITTLE SIMPLER THAN THE PROGRAM. In the code of Karto a beam that ends in a square is added to the hits once and to the passes twice. So the program tests hits / (passes + 2 x hits). For the visitor this is 100 / (500 + 200) = 14 percent instead of 17, still a wall. A square is drawn only if its counter of passes is above 2.

THE EXAMPLE: 5 scans per second for 120 s are 600 scans, all of which reach the square. 100 of them end on the visitor. 100 / 600 = 17 percent, more than 10. (In real drives slam_toolbox uses only scans after a movement of 0.5 m or 0.5 rad, so the numbers are smaller, but the share is what counts.)

COMPARISON: points forget the past, because of their limit. Counting remembers everything. It gives a map that does not depend on the order, and it can be drawn again after every correction of the poses.

This is one reason why the advice "come when it is empty" is good. Another way: remove the ghost afterwards in a paint program.

Ask: "What do you change if thin chair legs disappear?" A lower threshold keeps them, and it keeps more ghosts.`,
  );
  eq('g1count', 5.7, 1.35, 7.03, 1.35, 22);
  D.table(
    s,
    [
      ['Rule', 'Visitor, 20 s of 120 s', 'Remembers'],
      ['Points with a limit', '**free** after 11 beams', 'The last seconds'],
      ['Counting, more than 10%', '**wall**: 100 of 600 beams', 'Everything'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.5, 2.6, 1.93], fs: 16.5, rowH: [0.5, 0.75, 0.75] },
  );
  D.card(s, 5.7, 5.2, 7.03, 1.15);
  D.txt(s, 'Points are good for **driving**: they follow changes. Counting is good for a **saved map**: it does not depend on the order.', { x: 5.95, y: 5.2, w: 6.55, h: 1.15, fontSize: 17, valign: 'middle' });
  src(s, `Rule and values: ${cites('slam_toolbox_repo')}`, 5.7, 6.55, 7.03);

  // ──────────────── G2
  s = D.deep(
    'C4.G2',
    'Text left',
    'A tree of squares',
    [
      'How to store a large map with little memory, when large parts look the same.',
      'Take the whole square. If everything in it is the same (all free, all wall, all unknown), store one value. If not, divide it into four and repeat.',
      'The map of the museum in a block of 512 × 512 squares: **7,234** leaves instead of 262,144 values.',
      'In three dimensions a cube is divided into eight. This is an **octree**.',
    ],
    `QUADTREE AND OCTREE
The picture shows the leaves of the tree for our map. Large squares in the middle of the halls, small ones along the walls. 4,920 of the 7,234 leaves have the smallest size of 5 cm.

A leaf needs more memory than a value in a block, because the tree also stores where the children are. In this example the tree still wins clearly.

READING ONE SQUARE: go down from the root, one step for each division. 512 = 2^9, so at most 9 steps. A block needs one step. This is the disadvantage.

OCTOMAP is a well known library for robots. It stores the points of the main slides in every leaf. It has limits for them, too, but others: -2 and +3.5 by default. The -4 and +4 of the main slides are our own choice. The limits have a second use there: without them neighbours would almost never have exactly the same value, and nothing could be joined.

LINK TO COMPUTER SCIENCE: picture compression with quadtrees, collision tests in games.`,
  );
  await fig(s, A + 'C4_part1_G2_tree.png', 'The map of the museum divided into squares of different size: large ones in the free halls, small ones along the walls', {
    key: 'Fine near the walls, coarse where nothing changes.',
    src: `Octree for robots: ${cites('hornung2013')}. Own calculation`,
  });

  s = D.deep(
    'C4.G2',
    'Title only',
    'Block, hash table or tree',
    null,
    `THREE WAYS TO STORE
The numbers are for our museum with cubes of 5 cm, 16 x 10 x 2.6 m, seen by the simulated 3D laser.

BLOCK: 3,328,000 values, one after the other. The address is calculated from x, y, z. Nothing is faster. But the size must be known at the start, and most of it is empty.

HASH TABLE OF BLOCKS: small blocks of 8 x 8 x 8 cubes. Only blocks with something in them are stored. The key is the number of the block, calculated from x, y, z. 2,242 of 7,000 blocks are needed. The map can grow in every direction. Used in many programs for dense maps on graphics cards.

TREE: 192,267 nodes, if only the full cubes are stored. If free space is stored too, there are more nodes, but large free areas are joined.

WHAT DO YOU NEED? The question "is this cube full?" is answered by all three. "How far is the next wall?" needs a distance map on top, which is easier with blocks.

"Values" in the table are not bytes: a node of a tree needs several bytes for its links.`,
  );
  D.table(
    s,
    [
      ['', 'One block', 'Hash table of small blocks', 'Tree'],
      ['**Stored for the museum**', '3,328,000 values', '1.1 million values in about 2,200 blocks', 'about 190,000 nodes'],
      ['**Read one cube**', '1 step', '2 steps', 'up to 9 steps'],
      ['**Can grow**', 'no', 'yes, in all directions', 'yes, by a new root'],
      ['**Empty space**', 'costs as much as walls', 'costs nothing, if no beam passed', 'joined to large cubes'],
      ['**Good for**', 'Small, flat maps', 'Fast 3D maps on a graphics card', 'Large maps in little memory'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 2.7, 3.73, 3.0], fs: 17, rowH: [0.5, 0.82, 0.68, 0.68, 0.75, 0.75] },
  );
  D.txt(s, 'Flat maps of buildings usually stay a simple block. Three dimensions need one of the other two.', { x: 0.6, y: 5.85, w: 12.1, h: 0.6, fontSize: 19, valign: 'middle' });
  src(s, `Hash table: ${cites('niessner2013')}. Octree: ${cites('hornung2013')}. Numbers: own simulation, only touched cubes`);

  // ──────────────── G3
  s = D.deep(
    'C4.G3',
    'Text left',
    'Point to line',
    [
      'A better way to measure how well two scans fit. It needs fewer repetitions.',
      'The laser never hits the same point of a wall twice. If each point is pulled to its nearest neighbour, the scan is also pulled **along** the wall, to a wrong place.',
      'So measure only the distance **across** the wall: q is the neighbour, n the direction that stands on the wall.',
      'T is the unknown movement: shift and turn.',
    ],
    `POINT TO POINT AND POINT TO LINE
Point to point (Besl and McKay 1992): sum of the squared distances between the partners. The best movement for given partners has a closed solution (with an SVD).

Point to line (Chen and Medioni 1992 for surfaces, Censi 2008 for flat scans): only the part of the distance along n counts. For fixed partners Censi gives a closed solution for flat scans. We use a small step of least squares instead (next slide), because it is easier to program and works in three dimensions too. Near the solution, and if the partners no longer change, point to line converges quadratically, point to point only linearly.

THE DIRECTION n is calculated from the old scan: take the five nearest neighbours of q, their direction of smallest spread is n.

WHERE IT FAILS: in a long smooth corridor all n are parallel. Then no error tells how far the robot moved along the corridor. The sum J^T J of the next slide has an eigenvalue near zero. Part 2 (C4.6) measures it.

Our animations use point to line with a weight that ignores partners that are too far away.`,
  );
  await fig(s, A + 'C4_part1_G3_line.png', 'Two rows of points that show the same wall. Point to point pulls the new scan back along the wall, point to line only towards the wall', {});
  eq('g3cost', 5.7, 4.4, 7.03, 1.45, 24);
  src(s, `${cites('besl1992', 'chen1992', 'censi2008')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G3',
    'Text left',
    'One step of the calculation',
    [
      'What you program if you write your own scan matching: 3 unknowns, 3 equations.',
      'e is the distance of a point from the line of its partner. J says how e changes when the robot moves by (x, y) or turns.',
      'Add Jᵀ J and Jᵀ e over all pairs, solve for Δ, add Δ to the movement. Search new pairs, repeat.',
      'w is small for pairs that do not fit. A visitor who walked away then has little influence.',
    ],
    `GAUSS-NEWTON FOR SCANS
The unknown is the movement (tx, ty, theta). A point p of the new scan lands at R p + t. Its partner is q, with the direction n.

e = n . (R p + t - q)
de/dt = n
de/dtheta = n . (S R p), where S turns a vector by 90 degrees.

So J has three numbers per pair, J^T J is a 3 x 3 matrix, and the sum is solved in microseconds.

In the code: d are the points R p (turned, not shifted), n the directions. The weight is that of the Cauchy loss with c = 5 cm: at a distance of 5 cm it is 1/2, at 50 cm about 1/100.

STOP when the step is smaller than 0.01 mm and 0.001 degrees, or after 25 repetitions.

J^T J also tells how sure the result is. In the simplest case the covariance of the movement is its inverse, times the squared typical size of e. This needs four conditions: the partners are right, the errors e of the pairs are independent, all of them are equally large, and J^T J has an inverse. The third one is not exactly true: only the part of a laser error that points along n reaches e. A beam that hits the wall at 60 degrees to n gives e only half of its error, that is a quarter of the variance. The scan before has errors, too. If the errors are known, give every pair the weight 1 / variance. Then the covariance is the inverse of J^T W J, with these weights in W. Real errors are usually larger, so many programs multiply the result by a factor.

IN A CORRIDOR J^T J has almost no information about one direction, and its inverse is useless or does not exist. So look at the three eigenvalues first. The pose graph needs exactly this information (Omega in C4.G4).`,
  );
  eq('g3step', 5.7, 1.35, 7.03, 1.35, 18);
  D.code(
    s,
    `import numpy as np

def step(moved, turned, q, n, c=0.05):
    """moved = R p + t, turned = R p, all N x 2"""
    e = ((moved - q) * n).sum(1)
    side = np.stack([-turned[:, 1], turned[:, 0]], 1)
    J = np.column_stack([n, (n * side).sum(1)])
    w = 1 / (1 + (e / c) ** 2)
    A = (J * w[:, None]).T @ J
    b = (J * w[:, None]).T @ e
    return np.linalg.solve(A, -b)   # dx, dy, dtheta`,
    5.7, 2.9, 7.03, 3.45, 14,
  );
  src(s, 'Tested against the program of this lecture, C4_shared_slam_2d.py', 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G3',
    'Text left',
    'How good must the first guess be?',
    [
      'Before you trust a matcher, measure how far the guess may be away.',
      '200 pairs of scans from the museum, half a metre apart. We made the first guess wrong on purpose and counted how often the result was right.',
      'Up to 75 cm it works almost always. At 1.5 m only in 22%.',
      'The angle is more critical: 20° still work in 96%, 30° only in 52%.',
      'In a real step of our robot the wheels are wrong by about 1 cm and 1°. That is far inside.',
    ],
    `THE BASIN
"Right" means: result within 10 cm and 2 degrees of the truth. Good laser: 360 beams, 6 m, error 2 cm. Partners farther than 1 m away are ignored at the start, and this limit shrinks from step to step.

The region of guesses that lead to the right answer is called the basin of convergence. Its size depends on the building. Where walls are far apart it is large. Between shelves it is as small as half the distance between two shelves: beyond that the scan snaps onto the next shelf.

FOR THE LOOP the drift is the first guess. After a long way it can be larger than the basin. Then local matching fails, and the program must search (next slide).

HOW TO MEASURE IT for your own robot: record scans, take pairs with a known movement, disturb the guess, count. This costs one evening and tells you how fast the robot may drive.`,
  );
  lines(s, J.basin_m.map((v) => v[0]), [['Right results (%)', J.basin_m.map((v) => v[1]), 's']], 5.7, 1.3, 7.03, 2.55, { lo: 0, hi: 100, unit: 50, xu: 0.5, x1: 2, xt: 'First guess wrong by (m)', title: 'Right results (%), guess shifted', leg: false, alt: 'Right results against the shift of the first guess: 100 per cent up to half a metre, 88 at one metre, 22 at 1.5 metres, 2 at two metres' });
  lines(s, J.basin_deg.map((v) => v[0]), [['Right results (%)', J.basin_deg.map((v) => v[1]), 'a']], 5.7, 3.95, 7.03, 2.55, { lo: 0, hi: 100, unit: 50, xu: 10, xf: '0', x1: 60, xt: 'First guess turned by (degrees)', title: 'Right results (%), guess turned', leg: false, alt: 'Right results against the wrong angle of the first guess: 100 per cent up to 10 degrees, 96 at 20, 52 at 30, 16 at 40, 0 at 60' });
  src(s, 'Own simulation, 200 pairs of scans per point, laser with 360 beams, 6 m, error 2 cm', 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G3',
    'Text left',
    'Search instead of slide',
    [
      'For loops, when the first guess is bad: try all poses in an area and keep the best.',
      'For each pose, look up how far the beams end from the next wall. A table made beforehand gives this distance in one step (C4.G6).',
      '61 × 61 places with 31 angles are 115,351 poses. That is too slow for every scan, so programs search **coarsely first** and refine only the good regions.',
      'This is called correlative scan matching.',
    ],
    `CORRELATIVE SCAN MATCHING (Olson 2009)
The colour shows for each place the typical distance between the scan and the walls, with the best of 31 angles. Dark is good. The dark stripe to the left and right belongs to the walls of the hall that run in this direction: along them the scan fits almost as well.

COARSE TO FINE without missing the best: build a second table with larger squares in which every square holds the best value of the small ones. It can only be too optimistic. If a large square is already worse than the best pose found so far, all poses in it can be skipped. Branch and bound (Hess and others 2016, Cartographer) uses this for windows of several metres and is guaranteed to find the best pose of the grid.

slam_toolbox searches for a loop in a square of 8 x 8 m, first with steps of 10 cm (every second square of 5 cm), then finer around the best place. For normal steps it takes 0.5 x 0.5 m with steps of 2 cm, then 1 cm. After that ICP or least squares can polish the result.

THE PICTURE also shows how sure the result is: a small round spot is good, a long stripe means "unknown in this direction".`,
  );
  await fig(s, A + 'C4_part1_G3_search.png', 'A coloured square of three by three metres. The darkest spot in the middle is the pose where the scan fits best', {
    key: 'A spot: the place is clear. A stripe: **unknown along the stripe**.',
    src: `${cites('olson2009', 'hess2016')}. Own simulation`,
  });

  // ──────────────── G4
  s = D.deep(
    'C4.G4',
    'Text left',
    'The error of one spring',
    [
      'The formula behind the picture with the springs.',
      '**x** are the unknown poses, each with t (two numbers) and θ. The orange values were measured: shift and turn from place i to place j.',
      'e is the difference between what the poses say and what was measured, seen from place i.',
      '**Ω** is the stiffness: the inverse of the covariance of the measurement. 5 cm of expected error give 1/0.05² = 400.',
      'The angle must be wrapped to −180° … 180°. Forgetting this is a classic bug.',
    ],
    `ERROR OF AN EDGE
In the literature a spring is an edge or a constraint, a place is a node.

R_i^T turns the difference into the frame of place i, because the scan matcher measured it there.

In our example every step has Omega = diag(400, 400, 1111): expected errors 5 cm, 5 cm, 0.03 rad (1.7 degrees). The loop is four times stiffer (half the error). The "stretch" is the square root of e^T Omega e: errors in units of the expected error of the measurement. Use it after relaxing: the largest one of our 40 springs has 0.29, and the wrong loop would have 328. To test a NEW loop it is not enough, because the drift since the old place must be added (C4.G5): before relaxing, even the right loop has a stretch of 50.

WHERE OMEGA COMES FROM: from the scan matcher (J^T J of C4.G3), or fixed by hand. If it is far too optimistic, the graph believes bad steps.

ANOTHER FORM uses the logarithm of the matrix group SE(2). For small errors both are equal. In three dimensions angles as three numbers do not work well, and the logarithm is used (part 2, factor graphs).

WITHOUT WRAPPING: 179 degrees and -179 degrees differ by 2, not by 358. A spring that sees 358 degrees tears the map apart.`,
  );
  eq('g4err', 5.7, 1.35, 7.03, 1.6, 16);
  D.table(
    s,
    [
      ['Spring in the example', 'Expected error', 'Stiffness Ω'],
      ['One step of 80 cm', '5 cm, 5 cm, 1.7°', '400, 400, 1,111'],
      ['The loop', '2.5 cm, 2.5 cm, 0.9°', '1,600, 1,600, 4,444'],
    ],
    { x: 5.7, y: 3.25, w: 7.03, colW: [2.5, 2.3, 2.23], fs: 16.5, rowH: [0.5, 0.65, 0.65] },
  );
  D.card(s, 5.7, 5.35, 7.03, 1.05);
  D.txt(s, 'Stretch = √(eᵀ Ω e). After relaxing, the largest of our 40 springs has 0.29.', { x: 5.95, y: 5.35, w: 6.55, h: 1.05, fontSize: 18, valign: 'middle' });
  src(s, `Tutorial with all formulas: ${cites('grisetti2010')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G4',
    'Text left',
    'Relaxing all springs at once',
    [
      'How the program finds the best poses in a few steps.',
      'Near the present guess the error is almost linear: e(x + Δx) ≈ e + J Δx. Put this into the sum, and the minimum is the solution of one large linear system.',
      'The angles make it non-linear, so repeat. Our example needs three steps.',
      'Springs know only differences. So **one place must be fixed**, usually the first. Otherwise the matrix has no inverse.',
    ],
    `GAUSS-NEWTON ON THE GRAPH
Sum of the squared stretches in our example: 2,478 at the start, 1.40 after the first step, 1.28 after the second, then it stays. 40 places, 120 unknown numbers.

THE START comes from the odometry with scan matching. Gauss-Newton only finds the valley in which it starts. With a very bad start, above all in the angles, the map can stay folded. Remedies: solve the angles first (they are almost linear), or use Levenberg-Marquardt, which makes smaller steps when a step does not help.

THE FIXED PLACE: moving and turning all places together does not change any spring. The matrix H has three eigenvalues that are zero. Fixing the first pose removes them (here: a very large number on its diagonal). This freedom is called gauge freedom.

INCREMENTAL SOLVERS (iSAM2) do not start from zero when a new place comes. Part 2 explains them with factor graphs.

SAVE THE INVERSE? No. H is solved with a sparse Cholesky decomposition, never inverted as a whole.`,
  );
  eq('g4normal', 5.7, 1.35, 7.03, 1.6, 20);
  D.table(
    s,
    [
      ['Step', 'Sum of the squared stretches'],
      ['Start, from scan matching', '2,478'],
      ['After step 1', '1.40'],
      ['After step 2', '1.28'],
      ['After step 3', '1.28'],
    ],
    { x: 5.7, y: 3.2, w: 7.03, colW: [3.9, 3.13], fs: 17, rowH: [0.48, 0.5, 0.5, 0.5, 0.5] },
  );
  D.txt(s, 'J: derivatives of all errors, Ω: stiffness, Δx: change of all poses.', { x: 5.7, y: 5.9, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `${cites('grisetti2010', 'kummerle2011')}. Numbers: own simulation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G4',
    'Text left',
    'Most of the matrix is empty',
    [
      'Why a map with 10,000 places can still be solved quickly.',
      'H has 3 × 3 numbers for every pair of places. A block is filled only if a spring connects the two places.',
      'Our 40 places give 120 × 120 numbers. Only 120 of 1,600 blocks are filled.',
      'Each new place adds a few blocks. So the memory grows with the number of springs, **not with its square**.',
      'A full matrix for 10,000 places would need 7 GB.',
    ],
    `SPARSE MATRIX
40 blocks on the diagonal, 2 x 39 beside it, 2 for the loop: 120 blocks.

A FULL MATRIX: 10,000 places x 3 = 30,000 rows. 30,000 x 30,000 x 8 bytes = 7.2 GB. The sparse one with about 3 springs per place: 10,000 + 2 x 30,000 blocks x 72 bytes = 5 MB.

FILL-IN: while solving, zeros can turn into numbers. How many depends on the order of the unknowns. For a chain with one loop the last column fills up. Programs choose a good order automatically (for example COLAMD).

THE INVERSE OF H is full: the uncertainty of every place depends on every other one. An extended Kalman filter (C4.G9) carries such a full matrix, for its pose and all landmarks. That is why it becomes slow for large maps, and one reason why graphs replaced it.

Konolige and others (2010) solve graphs of building size in this way in milliseconds, in the program behind Karto.`,
  );
  await fig(s, A + 'C4_part1_G4_matrix.png', 'The matrix of the example: filled blocks only on the diagonal, beside it, and in two corners for the loop', {
    key: 'A spring = two blocks. **The loop fills the corners.**',
    src: `Sparse solution for maps: ${cites('konolige2010')}`,
  });

  s = D.deep(
    'C4.G4',
    'Title only',
    'Relaxing a map and training a network',
    null,
    `COMPARISON
For students of artificial intelligence this is a bridge.

UNKNOWNS: 40 places x 3 numbers here. Weights in a network: millions to billions.
DATA: nobody labels the springs. The robot makes them itself by comparing scans.
STEP: a network uses the first derivative on a part of the data, because its second derivative would be a huge full matrix. SLAM uses an approximation of the second derivative (J^T Omega J), because the matrix is almost empty and can be solved.
START: a network starts with random numbers. SLAM must start near the solution.
BAD DATA: wrong labels and wrong loops. The remedies are the same: robust losses.
AIM: a network should work on new data. A map should fit one building exactly.

BOTH MEET TODAY: networks that find the pairs, followed by a solver of this kind as the last layer, trained together from end to end. Part 2 shows such systems.`,
  );
  D.table(
    s,
    [
      ['', 'Training a network', 'Relaxing a map'],
      ['**Unknown**', 'Weights', 'Places of the robot'],
      ['**Data**', 'Examples, often with labels', 'Measured differences between places'],
      ['**What becomes small**', 'Sum of errors (loss)', 'Sum of squared stretches'],
      ['**A step uses**', 'First derivative, part of the data', 'About the second derivative, all the data'],
      ['**Start**', 'Random numbers', 'The odometry. A bad start folds the map'],
      ['**One wrong example**', 'Wrong label', 'Wrong loop'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 4.4, 4.83], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'A network should work on new data. A map should fit **exactly one building**.', { x: 0.6, y: 5.9, w: 12.1, h: 0.6, fontSize: 20, valign: 'middle' });

  // ──────────────── G5
  s = D.deep(
    'C4.G5',
    'Text left',
    'Where the candidates come from',
    [
      'Which old places does the program compare with the new scan?',
      'All places inside a search radius. It must be as large as the **possible drift**.',
      'slam_toolbox looks 3 m around, and it compares with a chain of at least 10 neighbouring scans, not with a single one.',
      'After a long way the drift can be larger. Then the loop is missed. A description of the place (part 2) does not need the position.',
    ],
    `CANDIDATES
The values are from the parameter file of slam_toolbox 2.10: loop_search_maximum_distance 3.0, loop_match_minimum_chain_size 10.

WHY A CHAIN? One scan of 3.5 m range contains few details. Ten scans in a row, joined to a small map, contain more. A wrong match becomes much less probable.

THE STEPS IN slam_toolbox: coarse search over 8 x 8 m with 10 cm steps. The match must have a response above 0.35 and a variance below 3 in both directions. Then a fine search, response at least 0.45. The response says how well the beams fit on the old scans, from 0 to 1.

HOW FAR DID THE ROBOT DRIFT? The covariance of the graph can answer it: the search area is an ellipse that grows with the way. Our example: before the loop the expected error of the last place relative to the first is about 0.7 m in one and 1.3 m in the other direction (one standard deviation), and it was wrong by 1.3 m. A radius of 3 m is enough here. In a building with ways of 500 m it is not.

If a loop is missed, drive the same way once more in the other direction, or raise the radius for this one map.`,
  );
  D.table(
    s,
    [
      ['Question', 'slam_toolbox', 'Value'],
      ['How far to search?', 'loop_search_maximum_distance', '3 m'],
      ['With how many scans?', 'loop_match_minimum_chain_size', '10'],
      ['First, coarse test', 'loop_match_minimum_response_coarse', '0.35'],
      ['Second, fine test', 'loop_match_minimum_response_fine', '0.45'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 3.98, 0.85], fs: 15, rowH: [0.48, 0.6, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 4.5, 7.03, 1.8);
  D.txt(s, ['**Expected drift in our example before the loop**', '0.7 m and 1.3 m in the two directions. The real error was 1.3 m. A radius of 3 m is enough here.'], { x: 5.95, y: 4.5, w: 6.55, h: 1.8, fontSize: 17, valign: 'middle', paraSpaceAfter: 4 });
  src(s, `Values: ${cites('slam_toolbox_repo')}. Drift: own calculation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G5',
    'Text left',
    'A test with a limit: chi-square',
    [
      'How large may the difference be before you refuse a loop?',
      'Compare the measurement with the prediction of the graph. J P Jᵀ is the uncertainty of the prediction, Ω⁻¹ that of the measurement.',
      'If the errors are independent and bell-shaped, χ² of three numbers stays below 7.8 in 95% of the cases, below 11.3 in 99%.',
      'Weak point: after a long way P is large, and wrong loops pass too. So never use this test alone.',
    ],
    `CHI-SQUARE TEST
e has three numbers (x, y, angle), so chi-square has 3 degrees of freedom. 95 percent limit: 7.8, 99 percent: 11.3. (The same test appears in C3 as gate for measurements.) The two percentages are nominal: the errors of a scan matcher are not exactly bell-shaped, and P comes from a linear approximation. Check the limit with recorded drives.

OUR EXAMPLE: the right loop has 1.3, although the robot is wrong by 1.3 m! The graph knows that this drift is possible. The wrong loop (south hall taken for north hall) has 3,638. The square roots, 1.1 and 60, are the numbers of the main slide. After the right loop has been added, the graph is surer, and the same wrong loop gets 4,634.

WHY SO LARGE? The two places are 6.4 m apart and look in opposite directions. The graph expects at most about 0.6 m and 8 degrees of error there.

WHEN IT FAILS: two equal floors, two equal corridors that lie 3 m apart, after a drift of 5 m. Then the wrong loop is as probable as the right one. Pairwise consistency (Mangelson and others 2018) helps: compare several new loops with each other. Right loops agree, wrong ones usually do not.

P is a part of the inverse of H, for the two places of the loop.`,
  );
  eq('g5chi', 5.7, 1.35, 7.03, 1.35, 22);
  D.table(
    s,
    [
      ['Loop', 'χ²', 'Limit 7.8'],
      ['Right loop, after 31 m of drift', '1.3', '[[k|accept]]'],
      ['South hall taken for north hall', '3,638', '[[a|refuse]]'],
      ['The same, after the right loop', '4,634', '[[a|refuse]]'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [3.9, 1.4, 1.73], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6] },
  );
  D.card(s, 5.7, 5.45, 7.03, 0.95);
  D.txt(s, 'The right loop passes: the graph **expects** a drift of about this size.', { x: 5.95, y: 5.45, w: 6.55, h: 0.95, fontSize: 17, valign: 'middle' });
  src(s, `Loops that agree with each other: ${cites('mangelson2018')}. Numbers: own simulation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G5',
    'Text left',
    'Springs that can tear, measured',
    [
      'The last safety net, if a wrong loop has passed all tests.',
      's is the stretch of a loop. The weight w falls when s grows.',
      '**Huber**: the pull stays constant. A wrong loop still bends the map.',
      '**Cauchy**: the pull falls again. The wrong loop gets a weight of 0.00001, the right one 0.99.',
      'The order matters: here the right loop was also there. A robust loss needs enough good springs. It cannot decide alone which loop is right.',
    ],
    `ROBUST LOSSES, MEASURED
The same graph with the right loop and one wrong loop, solved with 60 reweighted steps. Only the loops can be doubted, the steps between neighbours always count fully.

Typical error (root mean square): squared loss 2.55 m, Huber 0.68 m, Cauchy 0.16 m. Without any wrong loop 0.16 m.

RELATED METHODS: switchable constraints (Sünderhauf and Protzel 2012) add an unknown "switch" for each loop. Dynamic covariance scaling (Agarwal and others 2013) calculates the best switch directly. In our test it refused BOTH loops when it started from the bad odometry (0.60 m, as without loops), and worked well when it started from the good graph (0.16 m). So the start matters.

In the solver Ceres you choose a loss by name. slam_toolbox has the parameter ceres_loss_function, by default None.

A loss whose pull falls again makes several valleys. Therefore some programs begin with a soft loss and make it stricter step by step (graduated non-convexity).`,
  );
  await fig(s, A + 'C4_part1_G5_robust.png', 'Three maps from the same data with one wrong loop: with squared errors folded, with Huber bent, with Cauchy right', {});
  eq('g5rob', 5.7, 4.0, 7.03, 1.25, 20);
  D.table(
    s,
    [
      ['Weight of the', 'Squares', 'Huber', 'Cauchy'],
      ['right loop', '1', '1', '0.99'],
      ['wrong loop', '1', '0.004', '0.00001'],
    ],
    { x: 5.7, y: 5.35, w: 7.03, colW: [2.2, 1.5, 1.6, 1.73], fs: 15, rowH: [0.37, 0.37, 0.37] },
  );
  src(s, `${cites('sunderhauf2012', 'agarwal2013')}. Own simulation`, 5.7, 6.58, 7.03);

  // ──────────────── G6
  s = D.deep(
    'C4.G6',
    'Text left',
    'The three steps as a formula',
    [
      'A particle filter is a Bayes filter that stores its probability as a crowd of samples.',
      '[[t|Move]]: every guess draws its next pose from the motion model. This is the integral.',
      '[[a|Weigh]]: multiply with the probability of the scan.',
      '**Draw again**: turn weights back into a crowd.',
      'The motion model must be **wide enough**. If the true movement lies outside the crowd, no weight can bring it back.',
    ],
    `BAYES FILTER WITH SAMPLES
x is the pose, z the scan, u the movement from the wheels. The dot stands for all earlier measurements.

The Kalman filter (C3.3) calculates the same formula with a single bell curve. It cannot hold two places at the same time. The crowd can. This is why robots use it to find their place without a start.

IN OUR PROGRAM (steps of 30 cm): every guess moves as the wheels say, plus its own random error of 3 cm, 3 cm and 2.3 degrees. The wheels are wrong by 0.5 cm and 0.3 degrees per step. The crowd is wider than necessary on purpose: it also has to repair small errors of the map.

AMCL describes the error of the wheels with alpha1 to alpha4 (0.2 by default): turning error from turning, turning error from driving, and so on. alpha5 is only for robots that can also drive sideways.

WHEN TO DRAW: our program draws in every step, AMCL by default after every update (resample_interval 1). It tests x and y of the frame odom one by one, not the length of the way: 20 cm along x and 20 cm along y are not enough, although the robot is 28 cm away.

IF THE FILTER LOSES THE PLACE slowly in curves, the motion model is usually too narrow, or the wheels are worse than entered.`,
  );
  eq('g6bayes', 5.7, 1.35, 7.03, 1.5, 17);
  D.table(
    s,
    [
      ['Step', 'In our program', 'In AMCL'],
      ['Move', 'spread 3 cm, 3 cm, 2.3° for 30 cm', 'alpha1 to alpha4, 0.2 each'],
      ['Weigh', 'distance to the next wall, all beams', 'the same, about 60 beams'],
      ['Draw again', 'in every step', 'after every update'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [1.4, 3.13, 2.5], fs: 16, rowH: [0.48, 0.68, 0.68, 0.68] },
  );
  D.txt(s, 'AMCL waits for a movement: 25 cm along x or y, or 0.2 rad (11°).', { x: 5.7, y: 5.85, w: 7.03, h: 0.5, fontSize: 16, color: X.G });
  src(s, `${cites('dellaert1999', 'thrun2005')}. Values: ${cites('nav2_amcl')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G6',
    'Text left',
    'A weight from a table',
    [
      'How to weigh thousands of guesses in milliseconds.',
      'Calculate once for every square of the map how far the next wall is. This table is called the **likelihood field**.',
      'For a guess: put the end of each beam on the map, read d from the table, add the squares.',
      'Values above 0.8 m count as 0.8 m. So a visitor in front of a wall cannot spoil a good guess completely.',
      '0.2 m is wider than the error of the laser: the map has errors too.',
    ],
    `LIKELIHOOD FIELD
The picture: dark is a wall, white is 80 cm or more away. The orange points are the ends of the beams at the true pose. Nearly all of them lie in the dark area: 2.9 cm on average.

A GUESS INSIDE A WALL gets almost no weight, whatever the beams say: a robot cannot stand there.

THE TABLE is calculated with a distance transform. Its time grows only with the number of squares, not with the number of walls (C4.G8).

WHAT THIS MODEL IGNORES: a beam may go through a wall and end behind it on another wall. The model does not notice. The other model (ray casting, "beam" in AMCL) compares the measured with the expected length. It is slower and reacts very strongly to small changes of the pose, which makes it hard to find the peak.

AMCL: laser_model_type likelihood_field, sigma_hit 0.2, laser_likelihood_max_dist 2.0, z_hit 0.5, z_rand 0.5. The random part has the same purpose as our limit of 0.8 m.

BEAMS WITHOUT ANSWER are left out here. They also carry information ("nothing nearer than 3.5 m"), but on black or shiny things they would lie.`,
  );
  await D.fit(s, A + 'C4_part1_G6_field.png', 5.7, 1.35, 7.03, 3.85, 'The map as a field of distances: dark at the walls, lighter with the distance. The ends of the beams of the true pose lie in the dark area');
  eq('g6weight', 5.7, 5.35, 7.03, 1.1, 17);
  src(s, `${cites('thrun2005')}. Values of AMCL: ${cites('nav2_amcl')}`, 5.7, 6.58, 7.03);

  s = D.deep(
    'C4.G6',
    'Text left',
    'Ninety beams are not ninety witnesses',
    [
      'Why a filter with a perfect formula fails: it is too sure.',
      'If all beams were independent, their probabilities would be multiplied. A guess that is 3 cm better would then win against all others at once.',
      'But neighbouring beams hit the same wall, and an error of the map disturbs all of them.',
      'So we count each beam as **a = 0.1 beam**. The share of right places grows from 60% to 87%.',
      'With 0.05 it is even 95%, but it needs a longer way.',
    ],
    `TOO MUCH TRUST
Own simulation: 5,000 guesses, unknown start, 18 m, 200 drives for each value. Right with a = 0.05: 190. 0.1: 174. 0.3: 148. 1: 120.

THE LAST COLUMN: the way after which the calculated place stays within 50 cm of the TRUE place, to the end of the drive. Middle value, only of the drives that end right. It says nothing about when the guesses agree with each other. That can happen earlier, and at a wrong place.

AN EXAMPLE FROM THE MAIN SLIDES: guess A fits a little better than guess B at the twin place (typical distance 5.3 and 8.1 cm). With a = 0.1 the ratio of the weights is 1.4. With a = 1 it is 23. After two or three such scans B has disappeared, although one scan proves nothing. If B had been right, the robot would be lost.

HOW PROGRAMS DO IT: AMCL uses only about 60 of the beams (max_beams): it takes every n-th beam, so of our 90 beams it would use all. And it does not multiply the single probabilities: the weight is 1 plus the sum of their cubes. This is not derived from Bayes' rule, it is a remedy that works. Others take the root of the product, as we do.

THE SAME EFFECT exists in machine learning: naive Bayes with dependent features gives probabilities that are far too close to 0 or 1. The remedy there is called temperature scaling.`,
  );
  D.table(
    s,
    [
      ['One beam counts as', 'Right place', 'Way until right (median)'],
      ['0.05 beam', '95%', '0.6 m'],
      ['**0.1 beam**', '**87%**', '0.3 m'],
      ['0.3 beam', '74%', 'less than 0.3 m'],
      ['1 beam', '60%', 'less than 0.3 m'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 1.8, 2.83], fs: 17, rowH: [0.55, 0.6, 0.6, 0.6, 0.6] },
  );
  D.table(
    s,
    [
      ['A against B, the twin', 'a = 0.1', 'a = 1'],
      ['Weight of A / weight of B', '**1.4**', '**23**'],
    ],
    { x: 5.7, y: 4.65, w: 7.03, colW: [3.63, 1.7, 1.7], fs: 17, rowH: [0.48, 0.6] },
  );
  src(s, 'Own simulation, 5,000 guesses, 200 drives per line', 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G6',
    'Text left',
    'Drawing again in a few lines',
    [
      'When to draw, and how to draw without extra luck.',
      '**When**: the effective number says how many guesses really count. In our example with ten weights it is 5.3. Many programs draw only when it is small, for example below 60% of N, and carry the weights until then. Ours draws in every step.',
      '**How**: one random number for all. Walk along the sum of the weights with equal steps.',
      'A guess with weight 0.28 gets 2 or 3 copies of 10, never 0 and never 6.',
    ],
    `LOW-VARIANCE DRAWING
If you draw N times independently (like throwing dice), a guess with the weight 0.28 can get 0 copies by accident. The chance is 0.72^10 = 4 percent. With one random number and equal steps this cannot happen: it gets 2 or 3 copies.

The method is also called systematic resampling. Walking once along the sum needs time proportional to N. searchsorted in the code searches for every step anew, N log N, and is still faster in Python than a loop.

THE CODE was tested with weights of 0 at the beginning and at the end, with one single guess, and with a sum that is not exactly 1 because of rounding: searchsorted could then return N. The clip prevents the error.

AMCL draws independently and stops when enough different boxes of the building are filled (C4.G10).

N_EFF is N if all weights are equal, and 1 if one guess has all the weight. Check it in your own program first when a filter behaves strangely.

IF YOU DRAW LESS OFTEN, multiply the old weight of each guess with the new one. After drawing all weights are equal again. Forgetting one of the two is a common bug. We compared both ways with 300, 1,200 and 5,000 guesses. The results were equal within the limits of chance (for 1,200, with other starts than in the table: 101 and 99 of 200).`,
  );
  eq('g6neff', 5.7, 1.35, 7.03, 1.15, 24);
  D.code(
    s,
    `import numpy as np

def draw_again(guesses, w, rng):
    """guesses: N x 3, w: N weights"""
    n = len(w)
    steps = (rng.random() + np.arange(n)) / n
    total = np.cumsum(w) / np.sum(w)
    i = np.searchsorted(total, steps, "right")
    return guesses[np.minimum(i, n - 1)]`,
    5.7, 2.75, 7.03, 3.1, 16,
  );
  D.txt(s, 'After drawing, all guesses have the weight 1/N again.', { x: 5.7, y: 5.98, w: 7.03, h: 0.4, fontSize: 16, color: X.G });
  src(s, `${cites('thrun2005')}`, 5.7, 6.55, 7.03);

  // ──────────────── G7
  s = D.deep(
    'C4.G7',
    'Text left',
    'A correction that also turns',
    [
      'What the localisation sends out, and why adding is usually wrong.',
      'The wheels say (6.0, 2.0) with 0°. The laser finds (6.0, 2.5) with 10° on the map.',
      'Subtracting gives (0, 0.5). **Wrong.** odom is turned against map, so the long arrow is turned too.',
      'Right: multiply the pose on the map with the inverse of the pose in odom. The result is (0.44, −0.51), turned by 10°.',
      'The farther the robot is from its start, the larger the mistake of subtracting.',
    ],
    `MAP TO ODOM
T map->odom = T map->robot x inverse(T odom->robot).

By hand: odom is turned by 10 degrees against map. The arrow (6.0, 2.0) in odom is on the map (6.0 cos 10 - 2.0 sin 10, 6.0 sin 10 + 2.0 cos 10) = (5.56, 3.01). The robot is at (6.0, 2.5). So the corner of odom is at (6.0 - 5.56, 2.5 - 3.01) = (0.44, -0.51).

CHECK: odom at (0.44, -0.51), turned by 10 degrees, then the arrow (6.0, 2.0): gives (6.0, 2.5).

THE TIME: the laser is a little older than now. The localisation must use the odometry at the time of the scan, not the newest one. AMCL then stamps its answer a little into the future (transform_tolerance, 1.0 s in the documentation), so that others can use it until the next one comes.

WHO SENDS WHAT: base_link to laser from the robot description (fixed), odom to base_link from the wheel driver or a filter, map to odom from AMCL or slam_toolbox.`,
  );
  await fig(s, A + 'C4_part1_G7_turned.png', 'The frame odom lies below the corner of the map and is turned by ten degrees. A long arrow leads from there to the robot', {});
  eq('g7inv', 5.7, 5.05, 7.03, 1.25, 22);
  src(s, `Frames: ${cites('rep105')}. Numbers: own calculation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G7',
    'Title only',
    'slam_toolbox: seven settings',
    null,
    `SETTINGS OF SLAM_TOOLBOX
Read in the file mapper_params_online_async.yaml of version 2.10 for ROS 2 Lyrical, December 2026.

minimum_travel_distance / heading: a new place is added after 0.5 m or 0.5 rad (29 degrees). Smaller: more details, more computing. In narrow rooms 0.2 m is often better.

max_laser_range: beams beyond this distance are not drawn into the map. Enter the real range of your laser.

loop_search_maximum_distance: C4.G5.

occupancy_threshold: C4.G1.

map_update_interval: seconds between two pictures of the map.

resolution: 0.05 m.

mode: "mapping" or "localization". The authors recommend AMCL for beginners when the map is finished, and call the lifelong mapping mode highly experimental.

SAVING: besides the picture (map_saver) slam_toolbox can save its pose graph with all scans (service serialize_map). Only with this file can you continue the map later. The picture alone is not enough.

METHOD: change one value, use the same recorded drive (ros2 bag), compare the maps.`,
  );
  D.table(
    s,
    [
      ['Name', 'Value in the file', 'What it decides'],
      ['minimum_travel_distance, …_heading', '0.5 m, 0.5 rad', 'When a new place is added to the graph'],
      ['resolution', '0.05 m', 'Side of a square'],
      ['max_laser_range', '20 m', 'How far beams are drawn. Enter the range of **your** laser'],
      ['loop_search_maximum_distance', '3 m', 'How large a drift can be repaired'],
      ['occupancy_threshold', '0.1', 'Share of hits that makes a wall'],
      ['map_update_interval', '5 s', 'How often the picture of the map is new'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.6, 2.4, 5.13], fs: 17, rowH: [0.5, 0.65, 0.6, 0.65, 0.6, 0.6, 0.6] },
  );
  D.txt(s, 'Record one drive with **ros2 bag**. Then every setting can be tried with the same data.', { x: 0.6, y: 5.8, w: 12.1, h: 0.6, fontSize: 19, valign: 'middle' });
  src(s, `Version 2.10, December 2026: ${cites('slam_toolbox_repo', 'macenski2021')}`);

  s = D.deep(
    'C4.G7',
    'Title only',
    'AMCL: six settings',
    null,
    `SETTINGS OF AMCL
Default values from the documentation of Nav2, December 2026.

update_min_d, update_min_a: the filter waits for a movement of more than 0.25 m along x or along y of odom, or for a turn of more than 0.2 rad (11.5 degrees). A robot that stands still learns nothing new, and drawing again and again would make the crowd artificially small. A program can also ask for one update without a movement (service request_nomotion_update).

alpha1 to alpha4: expected error of the wheels (alpha5 only for robots that can drive sideways). Measure it: let the robot drive a square and compare. If the cloud is always much smaller than the real error, raise the values.

max_beams: about 60 beams, spread evenly over the scan. More beams make the filter surer, not better (C4.G6).

sigma_hit: larger means more tolerant. If the map is old or coarse, raise it.

recovery_alpha: C4.G10.

A TEST that costs nothing: put the robot at a known place, set the pose wrong by 0.5 m on purpose, drive 3 m, look whether it corrects itself.

set_initial_pose and initial_pose can put the start into the file. This is good for robots that always start at the charging station.`,
  );
  D.table(
    s,
    [
      ['Name', 'Default', 'Change it when'],
      ['min_particles, max_particles', '500, 2000', 'the start is unknown: more. But better: give the start'],
      ['update_min_d, update_min_a', '0.25 m, 0.2 rad', 'the robot drives slowly in narrow rooms: smaller'],
      ['alpha1 to alpha4', '0.2', 'the wheels slip: larger'],
      ['max_beams', '60', 'rarely. More beams make the filter too sure'],
      ['sigma_hit', '0.2 m', 'the map is old or coarse: larger'],
      ['recovery_alpha_slow, …_fast', '0.0, 0.0', 'the robot is pushed or carried: 0.001, 0.1'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 2.5, 5.43], fs: 17, rowH: [0.5, 0.65, 0.65, 0.6, 0.6, 0.6, 0.65] },
  );
  D.txt(s, 'The most useful setting is not a number: a **known start place**, for example the charging station.', { x: 0.6, y: 5.85, w: 12.1, h: 0.6, fontSize: 19, valign: 'middle' });
  src(s, `Default values: ${cites('nav2_amcl')}`);

  // ──────────────── G8
  s = D.deep(
    'C4.G8',
    'Text left',
    'The soft distance, calculated fast',
    [
      'How a map of a million squares gets its costs in milliseconds.',
      'First it needs the distance of every square to the next wall.',
      'The **distance transform** needs two passes: first all columns, then all rows. The time grows only with the number of squares.',
      'Then one look into a table: 252 · e^(−k(d − r)), 253 inside r, 0 beyond the inflation radius.',
      'At the edge the cost jumps: here from 59 to 0.',
    ],
    `DISTANCE TRANSFORM
The method of Felzenszwalb and Huttenlocher (2012): the squared distance in two dimensions can be split into columns and rows. In each row the smallest of many parabolas is searched, and this works in one pass.

NAV2 uses this method in the inflation layer (version for ROS 2 Lyrical). The documentation gives a benchmark for a map of 2,000 x 2,000 squares and an inflation radius of 2 m: 48.9 ms on one core, 9.1 ms with 16 cores.

r IS THE INSCRIBED RADIUS of the outline that the costmap uses (the inner circle of the next slide), not a free number. For a round robot it is nearly robot_radius, but not exactly: Nav2 draws the circle as a polygon with 16 corners and makes it larger by footprint_padding, 1 cm by default. With robot_radius 0.22 this gives r = 0.226, and the square at 50 cm gets 110 instead of 108. All our numbers use exactly r = 0.22.

HOW TO CHOOSE THE TWO NUMBERS: the tuning guide recommends a potential that covers the whole width of a corridor. For a corridor of 2 m the radius would be about 1 m. Then the cost has its minimum in the middle and the robot drives there. With a small radius there is a flat valley in the middle, and the path touches its edge.

THE JUMP at the edge: with 0.70 m and k = 3 the last value is 252 x e^(-3 x 0.48) = 59.7, stored as 59. With k = 10 it is 2. k has the unit 1 per metre. A smooth end needs k x (radius - r) of about 4 or more.`,
  );
  eq('cost', 5.7, 1.35, 7.03, 1.2, 26);
  D.table(
    s,
    [
      ['Setting', 'Value at the edge', 'Behaviour'],
      ['0.70 m, k = 3', '59', 'Keeps a distance. Middle of narrow doors'],
      ['0.55 m, k = 10', '9', 'Drives close to walls'],
      ['1.00 m, k = 3', '24', 'Prefers the middle of a corridor of 2 m'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [2.0, 1.75, 3.28], fs: 16.5, rowH: [0.55, 0.7, 0.6, 0.7] },
  );
  D.txt(s, 'r = 0.22 m is the radius of the inner circle (next slide).', { x: 5.7, y: 5.6, w: 7.03, h: 0.7, fontSize: 15.5, color: X.G });
  src(s, `${cites('felzenszwalb2012', 'nav2_inflation', 'nav2_tuning')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G8',
    'Text left',
    'Two circles for a long robot',
    [
      'How a planner tests a long robot without testing its outline everywhere.',
      '**Inside the inner circle** (0.30 m): a wall there always touches. Cost 253, no further test.',
      '**Outside the outer circle** (0.54 m): it can never touch. No test needed.',
      '**Between them** it depends on the angle. Only here the outline is laid on the map.',
      'The soft border must reach at least to the outer circle. Otherwise the planner cannot see from the cost alone that a place is safe.',
    ],
    `INSCRIBED AND CIRCUMSCRIBED CIRCLE
Outline 0.90 x 0.60 m, turning point in the middle: inscribed radius 0.30 m, circumscribed radius 0.541 m.

If the wheels are not in the middle, the circles are measured from the turning point (base_link). Then the inner circle becomes smaller.

IN NAV2: the inflation radius must be at least the circumscribed radius. If it is not, a planner with a full collision test (Smac) gives a warning and tests the whole outline everywhere. The result is still right, but slow.

HOW EXPENSIVE IS THE FULL TEST? For every square on the edge of the outline one look into the map: 3 m of outline / 0.05 m = 60 looks. The cheap test needs one. In most places of a building the cheap one is enough.

THE THIRD DIMENSION: a pose of a long robot has x, y and angle. The planner searches in this space, for example with 72 angles. Hybrid A* (C5.4) does it.`,
  );
  await fig(s, A + 'C4_part1_G8_circles.png', 'A long robot with its inner and its outer circle. A wall point inside the inner circle always touches the body, one between the circles only at some angles', {
    key: 'One look is enough for **most** places. The outline is tested only between the circles.',
  });

  s = D.deep(
    'C4.G8',
    'Title only',
    'The order of the layers',
    null,
    `ORDER AND FILTERS
Layers are applied in the order of the list "plugins" in the parameter file. Each one changes the result of the ones before it.

STATIC: the saved map. It arrives through a topic and fills the global costmap.
OBSTACLE / VOXEL: marks and clears. The voxel layer keeps a column of small cubes for every square. A beam at ankle height clears only cubes at ankle height, so a table top seen by a depth camera stays.
INFLATION: does not add information. It must come after everything that needs a soft border.
FILTERS (list "filters"): applied after the layers. A keep-out zone changes the costs. A speed zone does not: its limit goes directly to the controller.

THE COMBINATION: the obstacle layer writes the larger of the two costs by default (combination_method 1). With "overwrite" (0) it can also delete a wall of the saved map, for example a door that is open today but was closed on the map.

TWO COSTMAPS, two lists: the example file for ROS 2 Lyrical uses static, obstacle, inflation for the global one, and voxel, inflation for the local one. Both also have the keep-out filter in their list of filters. The local one has no static layer: it contains what the sensors have seen lately in its window, plus the painted zones.

SAFETY: Nav2 also has a collision monitor that looks directly at the sensor data and slows down or stops the robot, without a costmap. It is software too, and no replacement for a certified safety sensor.`,
  );
  D.table(
    s,
    [
      ['Order', 'Layer', 'What it does', 'If it is missing or at the wrong place'],
      ['1', 'Static', 'Writes the saved map', 'The planner does not know the building'],
      ['2', 'Obstacle, or voxel for 3D', 'Marks and clears with the sensors', 'Visitors are invisible'],
      ['3', 'Inflation', 'Soft border around everything before it', 'If it stands before 2: visitors get no border'],
      ['4', 'Filters', 'Painted zones: keep out, speed', 'Rules must be written into the map'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.9, 2.9, 3.93, 4.4], fs: 17.5, rowH: [0.5, 0.72, 0.78, 0.78, 0.72] },
  );
  D.card(s, 0.6, 5.2, 12.13, 1.2);
  D.txt(s, 'The local costmap of the example file has no saved map: only voxel layer, inflation and the keep-out filter. **Walls are in it only if the sensors have seen them lately.**', { x: 0.9, y: 5.2, w: 11.5, h: 1.2, fontSize: 19, valign: 'middle' });
  src(s, `${cites('lu2014', 'nav2_params', 'nav2_docs')}`);

  // ──────────────── G9
  s = D.deep(
    'C4.G9',
    'Title only',
    'Three families of SLAM programs',
    null,
    `THREE FAMILIES
The three did not follow each other neatly, they were used at the same time for years.

KALMAN FILTER (from about 1990): one large bell curve over the present pose of the robot and all landmarks. Every measurement changes the full covariance matrix of all of them, so the time grows with the square of the number of landmarks. Old poses are thrown away: an early wrong linearisation cannot be repaired.

PARTICLES (GMapping, 2007): every particle carries its own path and its own map. A particle that closes the loop well survives. This works well for a building floor. In a large building all particles share the same old path after some time (they all descend from one ancestor), and a loop can no longer choose between different pasts.

GRAPH (the usual way today; Lu and Milios described it for laser scans in 1997): places and springs, as in this lecture. The past stays correctable. The matrix is sparse. Karto and slam_toolbox, Cartographer (with submaps and branch and bound), and most camera systems of part 2 belong here.

NEITHER IS WRONG: filters are still the best choice for the fast fusion of wheels and inertial sensors (C3.3), and particles for finding the place on a finished map (C4.3).

The error of the filters through early linearisation, and the smoothing over a window as the compromise, are topics of part 2.`,
  );
  D.table(
    s,
    [
      ['', 'Kalman filter', 'Particles with maps', 'Graph'],
      ['**Remembers**', 'Present pose, landmarks', 'Many paths, each with its own map', 'All places and springs'],
      ['**Can correct the past**', 'no', 'only by choosing another particle', '**yes**'],
      ['**Cost of a new scan**', 'grows with landmarks²', 'grows with the number of particles', 'small, more at a loop'],
      ['**Weak point**', 'Large maps', 'Long loops: all particles share one past', 'A wrong loop'],
      ['**Example**', 'Early SLAM with landmarks', 'GMapping', 'slam_toolbox, Cartographer'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 2.9, 3.73, 2.9], fs: 17, rowH: [0.5, 0.8, 0.75, 0.75, 0.8, 0.75] },
  );
  D.txt(s, 'Most programs that draw a **map** use graphs today. For the **place** on a finished map particles are still a good choice.', { x: 0.6, y: 5.9, w: 12.1, h: 0.6, fontSize: 19, valign: 'middle' });
  src(s, `${cites('dissanayake2001', 'grisetti2007', 'grisetti2010', 'hess2016')}`);

  // ──────────────── G10
  s = D.deep(
    'C4.G10',
    'Text left',
    'How many guesses?',
    [
      'Many for searching, few for following.',
      'Divide the building into boxes of place and angle. Count in how many boxes k the crowd lies. The formula says about how many guesses N describe k boxes with an error ε.',
      'One tight cloud fills about 10 boxes: 217 guesses. Two clouds with 100 boxes: 1,347.',
      'For the first search this is not enough. At least one guess must lie **near the true pose**. Our museum has 1.15 million boxes of 10 cm and 5°.',
    ],
    `KLD SAMPLING (Fox 2002)
With about N guesses the difference (Kullback-Leibler distance) between the crowd and the true distribution is at most epsilon with probability 1 - delta. This is an approximation: it holds for a distribution over boxes and for many guesses, and it replaces the chi-square distribution by a simple formula. It needs k > 1. z is the quantile of the normal distribution, 2.326 for 99 percent. Results are rounded up.

k = 10: 217. k = 50: 750. k = 100: 1,347.

AMCL: pf_err 0.05, pf_z 0.99, between 500 and 2,000 guesses. CAREFUL: AMCL puts pf_z directly into the formula as z. So 0.99 does not mean 99 percent there, it means z = 0.99, which is 84 percent. With this value 100 boxes need 1,129 guesses.

WHY THE FIRST SEARCH NEEDS MORE: the formula says how well the crowd describes a distribution that it already covers. It does not say whether a guess was near the truth at the beginning.
16 x 10 m with boxes of 0.1 x 0.1 m and 5 degrees: 160 x 100 x 72 = 1,152,000. The weight reaches about 20 cm and 10 degrees, so far fewer guesses are enough. We measured: 5,000 guesses found the place in 87 percent, 20,000 in 99 percent of the drives.

FOR A LARGE BUILDING it does not work this way: a hall of 50 x 50 m would need about sixteen times as many. Give a first guess, use a marker, or search with the correlative method (C4.G3).`,
  );
  eq('g6kld', 5.7, 1.35, 7.03, 1.35, 20);
  D.table(
    s,
    [
      ['Situation', 'Guesses', 'Right place'],
      ['Start known', '300', '100%'],
      ['Start unknown', '1,200', '55%'],
      ['Start unknown', '5,000', '87%'],
      ['Start unknown', '20,000', '99%'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [3.03, 2.0, 2.0], fs: 17, rowH: [0.48, 0.55, 0.55, 0.55, 0.55] },
  );
  D.txt(s, 'k: boxes with guesses in them, ε = 0.05, z = 2.326 (99%).', { x: 5.7, y: 5.85, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `${cites('fox2002')}. Table: own simulation, 200 drives per line`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C4.G10',
    'Text left',
    'Fresh guesses only when needed',
    [
      'How to find a carried robot without disturbing a quiet drive.',
      'Watch how well the scan fits on average. Keep two memories of it, a slow and a fast one.',
      'If the fast one falls below the slow one, something has changed. Then replace the share **1 − fast / slow** of the crowd by random guesses.',
      'AMCL can do this, but it is off by default: both rates are 0. Suggested values: 0.001 and 0.1.',
      'A visitor in front of the laser can trigger it too.',
    ],
    `AUGMENTED MONTE CARLO LOCALISATION
w_avg is the mean weight of all guesses before scaling. slow += alpha_slow (w_avg - slow), fast += alpha_fast (w_avg - fast), with alpha_slow much smaller than alpha_fast.

IN AMCL: recovery_alpha_slow and recovery_alpha_fast. The default is 0.0 for both, that means: no fresh guesses at all. The documentation suggests 0.001 and 0.1.

OUR SIMULATION used the simpler rule, 5 percent in every step. Carried to the other side, 1,200 guesses, 200 drives: 0 found their place again without fresh guesses, 162 with them. Half of these needed at most 4.5 m.

UNKNOWN START, 33 m of driving: 110 of 200 right without fresh guesses, 183 with them.

WHY NOT 100 PERCENT? 38 drives ended at a wrong place, 32 of them at the twin place. Fresh guesses solve the kidnapping. They do not solve the symmetry of the building.

A BETTER WAY: draw the fresh guesses from the scan and not from the whole building, for example from places where a scan of this shape is expected (mixture Monte Carlo localisation), or from a place recognition with the camera (part 2).`,
  );
  D.table(
    s,
    [
      ['Fresh guesses', 'Carried away: found again', 'Unknown start: right'],
      ['none', '0%', '55%'],
      ['**5% in every step**', '**81%**', '**92%**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.33, 2.5, 2.2], fs: 17, rowH: [0.8, 0.62, 0.62] },
  );
  D.code(
    s,
    `slow += 0.001 * (w_mean - slow)
fast += 0.1   * (w_mean - fast)
share = max(0.0, 1.0 - fast / slow)`,
    5.7, 3.75, 7.03, 1.4, 17,
  );
  D.txt(s, '**w_mean**: mean weight of all guesses before scaling. Start both memories with the first value.', { x: 5.7, y: 5.35, w: 7.03, h: 0.9, fontSize: 16 });
  src(s, `${cites('thrun2001', 'thrun2005', 'nav2_amcl')}. Table: own simulation`, 5.7, 6.55, 7.03);
};
