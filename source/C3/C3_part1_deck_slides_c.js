// third part of deck C3_1: Go deeper, C3.G1 to C3.G10. Part 2 of the lecture (C3_2) continues with C3.G11.
// All numbers: C3/C3_part1_deeper.py, C3/C3_part1_numbers.py, C3/C3_part1_pnp_example.py
module.exports = async (H) => {
  const { D, X, A, src, big, fig, cites, lines } = H;
  let s;
  const eq = (name, x, y, w, h, fs) => {
    D.card(s, x, y, w, h);
    D.eq(s, 'C3_part1_eq_' + name, x + 0.15, y, { fs, w: w - 0.3, h });
  };

  D.deepOpener(
    [
      ['C3.G1', 'Camera model, distortion and calibration', 'From the world to the pixel and back, how f is measured, code'],
      ['C3.G2', 'Gradients, corners and tracking', 'Harris, Shi and Tomasi, Lucas and Kanade, pyramids'],
      ['C3.G3', 'Descriptors and matching', 'SIFT, ORB, learned descriptors, the ratio test'],
      ['C3.G4', 'Two pictures: epipolar geometry and homography', 'Essential matrix, five points, triangulation, planes'],
      ['C3.G5', 'Stereo: error and matching', 'Why the error grows with the square, from windows to networks'],
      ['C3.G6', 'Pose from points, and the second answer', 'PnP, two valleys, how many tries, code'],
      ['C3.G7', 'Motion field, time to contact, drift', 'The flow of a moving camera as a formula'],
      ['C3.G8', 'How detectors are trained', 'Which field learns what, the loss, invented pictures'],
      ['C3.G9', 'How detectors are measured', 'AP, mAP, small tests, scores as probabilities'],
      ['C3.G10', 'Networks for masks and depth, and licences', 'Mask R-CNN, SAM, relative depth, what you may sell'],
      ['C3.G20', 'Training a network for masks', 'Two losses for a rare name, a training in 23 lines, newer networks'],
    ],
    `GO DEEPER
Eleven items for readers who want the formulas, the limits and the literature. They need vectors, matrices and derivatives (A0), and for C3.G8 and C3.G20 the training of networks (D0).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 2 of this lecture continues with C3.G11. The number C3.G20 is out of order because this item was added later.`,
  );

  // ──────────────── G1
  s = D.deep(
    'C3.G1',
    'Text left',
    'From the world to the pixel, with lens errors',
    [
      'The complete camera model, to calculate where any point appears, also with a bent picture.',
      '**1** World to camera: turn with R, shift with t (A2). These are the **extrinsic** numbers.',
      '**2** Divide by Z: x = X/Z, y = Y/Z.',
      '**3** Bend the picture. r² = x² + y². k₁ and k₂ act along the radius, p₁ and p₂ also sideways.',
      '**4** Scale with f, shift by the middle c. These are the **intrinsic** numbers.',
      'Here k₁ = −0.30, k₂ = 0.09: 53 pixels in the corner, 8 half way.',
    ],
    `THE COMPLETE MODEL
Camera frame: x to the right, y down, z forward. A point Xw of the world has the coordinates X = R Xw + t in the camera frame.

The picture was made with the numbers of the slide: left the picture of the lens, right the same picture after the correction. Look at the edge of the table and at the frame of the painting.

Negative k1 gives a barrel shape, positive k1 a cushion.

BACK FROM THE PIXEL: step 3 has no simple inverse. Programs solve it by repetition (cv2.undistortPoints).

WIDE LENSES: from about 120 degrees on, this model fits badly, because x = X/Z goes to infinity at 90 degrees from the axis. Fisheye models work with the angle instead of X/Z.

Two focal lengths fx and fy: pixels need not be square, and resizing a picture can change the two differently. When a picture is made smaller, fx, fy, cx and cy change with the same factor. The k values stay.`,
  );
  await D.fit(s, A + 'C3_part1_G1_distortion.jpg', 5.7, 1.3, 7.03, 2.95, 'Left the table with bent edges, as the lens sees it, right the corrected picture with straight edges');
  eq('g1dist', 5.7, 4.4, 7.03, 1.15, 17);
  eq('g1proj', 5.7, 5.65, 7.03, 0.95, 18);
  src(s, `Model: ${cites('opencv_calib', 'hartley2004')}`, 5.7, 6.66, 7.03);

  s = D.deep(
    'C3.G1',
    'Text left',
    'Calibration: turn the board',
    [
      'How to get f, the middle and the lens errors, and how to notice a bad calibration.',
      'Show a checkerboard with known squares from many directions. The program looks for the numbers with the smallest squared difference between seen and calculated corners. π is the model of the last slide.',
      'If the board is almost parallel to the chip in all pictures, f is typically wrong by 136 pixels, with the same reprojection error. So a small error **does not prove** a good calibration.',
    ],
    `CALIBRATION (Zhang 2000)
Own simulation: board with 9 x 6 corners, squares of 25 mm, noise of 0.2 pixels on every corner, camera 640 x 480 with f = 554. Each line: 40 repetitions, typical error (root of the mean square). "Tilted": a random turn of up to 40 degrees around each of the two axes of the board. Both turns together tilt the board by typically 32 degrees, and by 56 at most. "Almost parallel": up to 2 degrees around each axis, together typically 1.6 and at most 2.7 degrees.

Why does a board that is parallel to the chip fail? Twice the distance and twice the focal length give the same picture. Only a tilted board separates the two.

PRACTICE: 15 to 30 pictures, board tilted by about 30 degrees in different directions, as in this simulation, also in the corners of the picture, focus fixed, a board that is really flat. Check with pictures that were not used.

STEREO: calibrate both cameras together. Then both pictures are transformed so that corresponding points lie in the same row (rectification).

With the 20 almost parallel pictures the corners fit as well as before, because the wrong f is balanced by a wrong distance of the board.`,
  );
  D.table(
    s,
    [
      ['Pictures of the board', 'Typical error of f', 'Reprojection error'],
      ['3, tilted', '11.4 pixels', '0.27 pixels'],
      ['5, tilted', '2.2 pixels', '0.27 pixels'],
      ['10, tilted', '1.4 pixels', '0.27 pixels'],
      ['20, tilted', '0.9 pixels', '0.27 pixels'],
      ['**20, almost parallel**', '**136 pixels**', '0.27 pixels'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.03, 2.0, 2.0], fs: 16, rowH: [0.48, 0.52, 0.52, 0.52, 0.52, 0.52] },
  );
  eq('g1cal', 5.7, 4.75, 7.03, 1.25, 20);
  D.txt(s, 'i: pictures, j: corners, K: f and middle, d: lens errors', { x: 5.7, y: 6.1, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `Method: ${cites('zhang2000')}. Table: own simulation`, 5.7, 6.66, 7.03);

  s = D.deep(
    'C3.G1',
    'Text left',
    'Depth picture to point cloud, in code',
    [
      'The way back for a whole picture at once. You can copy it for a depth camera.',
      'Turn the projection around: from the pixel (u, v) and the distance Z to X and Y.',
      'Correct the lens errors of the picture first. Remove pixels without an answer (Z = 0), otherwise they all land in the lens.',
      'Z is the distance along the axis. If your sensor gives the length of the ray, divide by √(x² + y² + 1) first.',
    ],
    `CODE
The program was run with a test picture. 640 x 480 pixels give 307,200 points.

cx = 319.5: the pixels have the numbers 0 to 639, so the middle lies between 319 and 320. Some programs count the pixel edges and use 320. The half pixel changes X by 0.5 x Z / 554, that is 1 mm at 1 m. On the main slides we use 320 and 240.

np.mgrid gives first the row, then the column. Swapped, the cloud lies on its side.

NEXT STEPS: voxel filter, plane of the floor with RANSAC, groups of points (clusters). Libraries: Open3D, PCL.

The result is in the camera frame (x right, y down, z forward). To the robot frame: points @ R.T + t.`,
  );
  eq('back', 5.7, 1.35, 7.03, 1.2, 22);
  D.code(
    s,
    `import numpy as np

f, cx, cy = 554.0, 319.5, 239.5
v, u = np.mgrid[0:480, 0:640]      # row, column

X = (u - cx) * Z / f               # Z in metres
Y = (v - cy) * Z / f
points = np.stack([X, Y, Z], axis=-1)
points = points[Z > 0]             # N x 3`,
    5.7, 2.75, 7.03, 3.3, 16,
  );
  D.txt(s, 'Camera frame: x right, y down, z forward.', { x: 5.7, y: 6.2, w: 7.03, h: 0.35, fontSize: 15, color: X.G });

  // ──────────────── G2
  s = D.deep(
    'C3.G2',
    'Text left',
    'How corners are measured',
    [
      'What the corner detectors calculate, and where Harris differs from Shi and Tomasi.',
      'The gradients I say how fast the brightness changes to the right (x) and down (y). Take the mean of their products over the n pixels of a small window: matrix **M**. Its eigenvalues λ₁ ≥ λ₂ say how strongly the window changes in its two main directions.',
      '**Harris** combines both in one number R (k ≈ 0.05), without calculating the eigenvalues.',
      '**Shi and Tomasi** take the smaller eigenvalue.',
      'For an edge λ₁ is large and λ₂ almost zero. Then R is negative.',
    ],
    `THE STRUCTURE MATRIX
The three points are the three patches of the main slide: flat (0.06, 0.06), edge (221, 0.4), corner (142, 123), in units of 0.0001 (brightness from 0 to 1, gradient per pixel, mean over a window of 23 x 23 pixels). Many books and programs take the sum instead of the mean. Then all eigenvalues are 529 times larger and R 529 x 529 times, and a limit has to be changed with them. The order of the points stays the same.

R for the edge is negative, for the corner clearly positive, for the flat wall almost zero.

The reason of Shi and Tomasi: a point can be tracked well if the equation of the next slide can be solved well, and this depends on the smaller eigenvalue. In OpenCV: cv2.goodFeaturesToTrack, with a switch for Harris.

Usual values for k: 0.04 to 0.06.

FAST, a much quicker detector, does not calculate gradients at all. It compares a pixel with a circle of 16 neighbours.

Corners are found again after a turn of the picture, but not after a strong change of the size. SIFT therefore searches in many sizes (C3.G3).`,
  );
  await D.fit(s, A + 'C3_part1_G2_corner.png', 5.7, 1.3, 7.03, 3.5, 'Diagram with the two eigenvalues as axes: flat and edge lie at the lower border, corner in the middle. The limit of Harris is a curve, the limit of Shi and Tomasi has a right angle');
  eq('g2m', 5.7, 4.95, 2.95, 1.15, 13);
  eq('g2r', 8.75, 4.95, 3.98, 1.15, 14);
  src(s, `${cites('harris1988', 'shi1994')}`, 5.7, 6.3, 7.03);

  s = D.deep(
    'C3.G2',
    'Text left',
    'Following a point: Lucas and Kanade',
    [
      'How a tracker finds the movement of a window without trying all places, and why it fails for fast movement.',
      'Assume that the brightness stays the same and the movement d is small. Then the change from one picture to the next (index t) follows from the gradients. All pixels of the window together give two equations for d.',
      '**M** is the matrix of the corners: if it has a small eigenvalue, d is uncertain in this direction.',
      'For larger movements start with a small version of the picture and refine: a **pyramid**.',
    ],
    `LUCAS AND KANADE (1981)
The brightness constraint: I_x dx + I_y dy + I_t = 0. One equation, two unknowns: this is the aperture problem. A window of many pixels gives a least squares problem, its solution is the equation on the slide. It is repeated a few times, because the assumption "small" is only roughly true.

THE CURVE: own measurement. 250 corners in the picture of our room, moved by a known number of pixels. A point counts as correct if it is found to within one pixel. Window 21 x 21 pixels.
One picture size: 42 percent at 16 pixels, 9 percent at 32.
Four sizes (each half as large as the one before): 100 percent at 16, 96 percent at 32, 56 percent at 64.

In OpenCV: cv2.calcOpticalFlowPyrLK, parameter maxLevel (3 means four sizes).

A check used in practice: track forward and back again. If the point does not return to its start, throw it away.

Networks for dense flow (RAFT, 2020) compare all pixels with all pixels in a coarse picture and refine the answer in many small steps.`,
  );
  await D.fit(s, A + 'C3_part1_G2_track.png', 5.7, 1.3, 7.03, 3.2, 'Curves: with one picture size tracking fails beyond about 8 pixels of movement, with four sizes it works up to about 30 pixels');
  eq('g2lk', 5.7, 4.7, 7.03, 1.6, 20);
  src(s, `Method: ${cites('lucas1981')}. Dense flow with a network: ${cites('teed2020')}`, 5.7, 6.5, 7.03);

  // ──────────────── G3
  s = D.deep(
    'C3.G3',
    'Title only',
    'Descriptors: three generations',
    null,
    `WHAT IS IN THE LIST OF NUMBERS?
SIFT (Lowe 2004): 4 x 4 fields around the point, in each field a histogram of the gradient directions with 8 bins: 4 x 4 x 8 = 128. The window is turned to the main direction and scaled to the size of the point. OpenCV stores the numbers as floating point values: 512 bytes.

ORB (Rublee and others 2011): 256 yes-or-no questions, "is this pixel brighter than that one?". Two lists are compared by counting the different bits, which a processor does very fast.

SUPERPOINT (DeTone and others 2018): one network gives the points and 256 numbers for each. It was trained on artificial shapes first and then on photos that were transformed by known homographies.

SUPERGLUE and LIGHTGLUE: a network looks at all points of both pictures together and decides which belong together. It has learned what usual pairs look like.

The times are ours: a grey picture of 800 x 560 pixels, at most 700 points, finding and describing together, one core of a laptop (Apple M5 Pro), median of 21 runs. Use them only to compare the two methods. We did not measure the learned methods.

Licences: the original weights of SuperPoint and SuperGlue are for research only. Check the licence before you use learned descriptors in a product.`,
  );
  D.txt(s, 'Which description to take, and what it costs.', { x: 0.6, y: 1.25, w: 12.1, h: 0.4, fontSize: 18 });
  D.table(
    s,
    [
      ['Method', 'What it writes down', 'Size', 'Good for'],
      ['**SIFT** 2004', 'Directions of the gradients in 4 × 4 fields, 8 directions each', '128 numbers, 512 bytes', 'Changes of size and light'],
      ['**ORB** 2011', '256 comparisons “is A brighter than B?”', '256 bits, 32 bytes', 'Small computers. Here 3.4 ms against 28 ms for SIFT'],
      ['**SuperPoint** 2018', 'What a network found useful', '256 numbers', 'Hard light, with a graphics card'],
      ['**SuperGlue** 2020, **LightGlue** 2023', 'A network that decides about pairs, not points', '–', 'Large changes of the view'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [2.9, 4.0, 2.33, 2.9], fs: 16, rowH: [0.48, 0.82, 0.82, 0.82, 0.82] },
  );
  D.txt(s, 'A description should stay the same when the light, the size or the direction changes, and still be different for every point. These two wishes work against each other.', { x: 0.6, y: 5.75, w: 12.1, h: 0.75, fontSize: 17 });
  src(s, cites('lowe2004', 'rublee2011', 'detone2018', 'sarlin2020', 'lindenberger2023'));

  s = D.deep(
    'C3.G3',
    'Text left',
    'The ratio test: refuse unclear pairs',
    [
      'A test from Lowe that throws away most wrong pairs before RANSAC starts.',
      'For each point find the nearest **and the second nearest** description. If both are about equally near, the pair is unclear: refuse it.',
      'The table shows our two pictures. A lower limit gives fewer pairs, and a larger share of them is right. But right pairs are lost too: with SIFT 54 are left at 0.8 and 42 at 0.6.',
      'In our room ORB does better than SIFT. Do not generalise from two pictures: test on your own.',
    ],
    `RATIO TEST
Accept a pair if distance to the nearest < limit x distance to the second nearest. Lowe recommends 0.8.

"Both ways" means: A is the best partner of B and B is the best partner of A (cross-check). This is what the main slide uses, and there 68 of 198 pairs are right.

A pair counts as right if it is within 4 pixels of the true place (known from the simulator).

The floor of our room has many equal stones. They are the reason for the many unclear pairs: the same white wall problem in another form.

Fewer wrong pairs make RANSAC faster: with 34 percent right pairs and 4 points per try, 343 tries are needed for 99 percent safety. With 85 percent right pairs 7 are enough (C3.G6).`,
  );
  D.table(
    s,
    [
      ['Limit', 'SIFT: pairs, right', 'ORB: pairs, right'],
      ['No limit, both ways', '198, 34%', '226, 62%'],
      ['0.8', '139, 39%', '151, 85%'],
      ['0.7', '91, 53%', '103, 94%'],
      ['0.6', '68, 62%', '73, 96%'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.63, 2.2, 2.2], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6, 0.6] },
  );
  D.code(
    s,
    `near = cv2.BFMatcher().knnMatch(list_a, list_b, k=2)
good = [a for a, b in near
        if a.distance < 0.8 * b.distance]`,
    5.7, 4.55, 7.03, 1.15, 15,
  );
  D.txt(s, 'For ORB: cv2.BFMatcher(cv2.NORM_HAMMING).', { x: 5.7, y: 5.8, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `Test: ${cites('lowe2004')}. Table: own calculation`, 5.7, 6.4, 7.03);

  // ──────────────── G4
  s = D.deep(
    'C3.G4',
    'Text left',
    'A point becomes a line in the other picture',
    [
      'Why the search for a partner is along a line when the two cameras stand at different places.',
      'A pixel in the left picture is a ray. The right camera sees this ray as a line, the **epipolar line**. The partner must lie on it.',
      'The second camera sees X′ = R X + t. The **essential matrix** E contains this movement. x̃ and x̃′ are the directions of both pixels, (x, y, 1).',
      'With pixels instead of directions it is called the **fundamental matrix** F.',
      'If the cameras stand side by side, look in the same direction and have the same f, all these lines are rows.',
    ],
    `EPIPOLAR GEOMETRY
Four points on the left (circles) and their lines on the right. Each true partner lies on its line. The lines are calculated from the true positions of the two cameras in the simulator. With the E that is estimated on the next slide, the partners lie 0.1 to 0.9 pixels beside their lines.

WHY: RX, X' and t, all three in the frame of the second camera, lie in one plane (the ray of the first camera, the ray of the second and the line between the cameras). So X' is perpendicular to t x RX: X'^T [t]x R X = 0. Dividing by the two depths changes nothing, so it also holds for the directions.

[t]x is the matrix that does the cross product with t.

All lines meet in one point, the epipole: the picture of the first camera in the second one. When a camera drives forward, the epipole is the focus of expansion (C3.7).

E has five free numbers: three for the rotation, two for the direction of t. The length of t is lost.

NO LINES WITHOUT MOVEMENT: if the camera only turns, its place stays the same, and t = 0. Then E is zero and there are no epipolar lines. Every pixel has exactly one partner, and a homography gives it (slide "Homography: a plane in two pictures").

ROWS: the lines are the same rows in both pictures only if the cameras look in the same direction, stand side by side, have the same focal length in pixels, and their rows are aligned. For two parallel cameras one above the other the lines are columns. Real pairs are brought into this position by calculation (rectification, C3.G1).`,
  );
  await D.fit(s, A + 'C3_part1_G4_epipolar.jpg', 5.7, 1.35, 7.03, 2.45, 'Two pictures of the room: four marked points on the left, on the right four lines on which their partners lie');
  eq('g4e', 5.7, 4.0, 7.03, 1.05, 24);
  eq('g4f', 5.7, 5.2, 7.03, 1.05, 22);
  src(s, `${cites('longuet1981', 'hartley2004')}`, 5.7, 6.5, 7.03);

  s = D.deep(
    'C3.G4',
    'Text left',
    'From pairs of points to the movement',
    [
      'The recipe behind visual odometry with one camera, and what it cannot give.',
      '**1** Take 5 pairs (Nistér) or 8 pairs (easier to program) and calculate E.',
      '**2** Let the other pairs vote with their distance to the lines (RANSAC).',
      '**3** E allows four pairs of R and t. Take the one with the most points in front of both cameras.',
      '**Not possible:** the length of t. If the camera only turns, t = 0 and E is zero. If all points lie on one plane, 8 points fail.',
    ],
    `MEASURED ON OUR TWO PICTURES
198 pairs, of which 34 percent are right. The five-point method with RANSAC and a limit of 1 pixel finds 82 pairs that agree. 78 of them lie in front of both cameras for the chosen R and t; the other 4 agree by accident. So "all points in front" is too strict for real data. True movement: 1.15 m and a turn of 14.9 degrees.
The error of the rotation is 0.6 degrees, the error of the direction of t is 2.6 degrees. t is the place of the first camera, seen from the second. The movement seen from the first camera, -R^T t, also contains the error of R. Here both errors partly cancel, and its direction is wrong by 2.1 degrees.

The main slide speaks of 76 pairs: there the program looked for the fundamental matrix F with another limit (1.5 pixels). This slide does not start with those 76, but again with all 198 pairs. 73 pairs are in both votes. The movement from the 76 pairs of the main slide is worse: 1.0 degrees for the turn, 5.9 degrees for the direction of t.

EIGHT POINTS: linear equations, but the pixels must be shifted and scaled first, otherwise the result is bad (Hartley 1997).

FIVE POINTS: a polynomial of degree 10. It needs fewer good points per try, so RANSAC needs far fewer tries. It also works for planes.

THE LENGTH OF t comes from outside: a second camera, a depth picture, the wheels, an inertial sensor, or an object of known size.

FRAMES: X' = R X + t. So t is the place of the first camera, seen from the second one. The second camera stands at -R^T t in the frame of the first.

In OpenCV: cv2.findEssentialMat, cv2.recoverPose. The first mask holds the 82 pairs, the second one the 78.`,
  );
  big(s, 5.7, 1.35, 3.4, '82 of 198', 'pairs agree with one movement', X.S, 1.6);
  big(s, 9.33, 1.35, 3.4, '1.15 m, 15°', 'true movement of the camera', X.INK, 1.6);
  big(s, 5.7, 3.15, 3.4, '0.6°', 'error of the turn', X.OK, 1.6);
  big(s, 9.33, 3.15, 3.4, '2.6°', 'error of the direction of t', X.OK, 1.6);
  D.code(
    s,
    `E, vote = cv2.findEssentialMat(a, b, K,
                 cv2.RANSAC, 0.999, 1.0)
n, R, t, front = cv2.recoverPose(E, a, b, K,
                 mask=vote.copy())   # |t| = 1`,
    5.7, 4.92, 7.03, 1.4, 15,
  );
  src(s, `Five points: ${cites('nister2004')}. Eight points: ${cites('hartley1997')}. Numbers: own calculation`, 5.7, 6.42, 7.03);

  s = D.deep(
    'C3.G4',
    'Text left',
    'Two rays give a point: triangulation',
    [
      'How a pair of pixels becomes a point in space, once R and t are known.',
      'x̃ is the direction in camera 1, x′ the first number of the direction in camera 2. r₁ and r₃ are the first and the third row of R.',
      '**Example:** pixel (343, 395) on the left, (394.4, 403.4) on the right. The formula gives Z = 3.05 m. The simulator says 3.05 m.',
      '**Check every point:** Z is positive for both cameras. The point falls on both pixels again. The angle between the rays is large enough.',
    ],
    `TRIANGULATION
WHERE THE FORMULA COMES FROM: X' = R X + t with X = Z x~. The first row divided by the third row is x'. Solve for Z.

THE EXAMPLE with f = 505, middle (399.5, 279.5):
x~ = (-0.112, 0.229, 1), x' = -0.0101. r1 = (0.966, 0, -0.257), r3 = (0.257, 0, 0.966), t = (1.090, -0.080, -0.343).
r1 x~ = -0.3652, r3 x~ = 0.9372. Z = (1.0900 - 0.0035) / (-0.0095 + 0.3652) = 3.05 m.
CHECKS: depth in camera 2: 0.9372 x 3.05 - 0.343 = 2.52 m, positive. The row was not used; it comes out as 403.4, as seen. Angle between the rays: 20 degrees.

r1 AND r3 ARE ROWS. A row times the column x~ is one number.

WHEN THE FORMULA FAILS: if the second camera stands exactly above the first one, x' does not depend on Z, and the fraction is 0 / 0. Then use the row of the pixel: Z = (ty - y' tz) / (y' r3 x~ - r2 x~). In our example this gives 3.09 m. The movement was mostly sideways, so the column is the better choice here.

The formula uses only the column of the second picture. With noise use all four numbers: a linear least squares solution (cv2.triangulatePoints) as a first guess, then the smallest reprojection error.

THE PAIRS of the last slide: 77 of the 78 (median angle 12 degrees). One pair is left out, because with the true R and t its point falls 1.3 pixels beside the seen pixel. The same 77 pairs with both poses: with the true R and t half of the depths are better than 1.4 cm. With the estimated R and t (and the true length of t) half are better than 12.3 cm. The error of the pose is more important here than the noise of the points. So programs improve poses and points together (bundle adjustment, C4).

SMALL ANGLE: for rays that are almost parallel a little noise moves the point by metres. Many programs refuse points below about 1 degree.`,
  );
  await D.fit(s, A + 'C3_part1_G4_triangle.png', 5.7, 1.3, 7.03, 3.1, 'Two cameras from above, 1.15 metres apart. Their rays meet in one point, with an angle of 20 degrees');
  eq('g4t', 5.7, 4.5, 3.4, 1.55, 24);
  big(s, 9.33, 4.5, 3.4, '1.4 → 12 cm', 'typical error of the depth: with the true pose, with the estimated pose', X.A, 1.55);
  src(s, `${cites('hartley2004')}. Numbers: own calculation`, 5.7, 6.3, 7.03);

  s = D.deep(
    'C3.G4',
    'Text left',
    'Homography: a plane in two pictures',
    [
      'A 3 × 3 matrix that turns a picture of a flat thing to the front, joins panoramas and finds markers.',
      'If all points lie on **one plane**, every pixel has one partner, not only a line. The matrix H gives it. Four points are enough, if no three of them lie on one line.',
      'n is the normal of the plane (length 1) and d its distance, both in the first camera: n·X = d.',
      'The same formula holds without a plane if the camera only turns: t = 0.',
      'Step 5 of the marker detector uses it to read the bits.',
    ],
    `HOMOGRAPHY
The painting on the wall, seen from the side. From its four corners the program calculates H and transforms the picture. The right side contains no new information, only the same pixels in another order.

x' ~ H x: multiply (u, v, 1) by H and divide by the third number.

DERIVATION: X' = R X + t. On the plane n.X / d = 1, so t = t (n.X) / d and X' = (R + t n^T / d) X. With the camera matrices: H = K' (R + t n^T / d) K^-1. Some books define the plane with the opposite sign of n or d; then a minus appears.

H has 8 free numbers (the scale does not matter), each point gives 2: four points.

USES: the floor seen from above for a mobile robot (bird's eye view), panoramas from a turning camera, calibration with a flat board (C3.G1), pose of a marker.

In OpenCV: cv2.getPerspectiveTransform for four points, cv2.findHomography with RANSAC for many.`,
  );
  await D.fit(s, A + 'C3_part1_G4_homography.jpg', 5.7, 1.35, 7.03, 2.75, 'Left a painting on the wall seen from the side with its four corners marked, right the same painting seen from the front');
  eq('g4h', 5.7, 4.35, 7.03, 1.6, 26);
  src(s, `${cites('hartley2004', 'szeliski2022')}`, 5.7, 6.2, 7.03);

  // ──────────────── G5
  s = D.deep(
    'C3.G5',
    'Text left',
    'The stereo error grows with the square',
    [
      'How to choose the distance between two cameras for the range that you need.',
      'Differentiate Z = f b / d. An error δd of the shift gives an error of the distance that grows with **Z²**. Twice as far: four times the error. If the shift is too large, the distance is too small.',
      'The orange points show 0.25 pixels of noise in each camera. They form a long thin ellipse along the viewing direction.',
      'A larger b makes the error smaller. But the cameras then lose near things: their shift gets larger than the search range.',
    ],
    `ERROR OF THE DISTANCE
The derivative is dZ/dd = -f b / d^2 = -Z^2 / (f b). The slide shows the sizes without the sign. With f = 554, b = 0.12 m and an error of the shift of 0.25 pixels:
0.74 m: 2 mm. 1 m: 4 mm. 2 m: 15 mm. 3 m: 34 mm. 4 m: 60 mm.

THE PICTURE: 0.25 pixels of noise in each of the two cameras, so the error of the shift is 0.25 x root 2 = 0.35 pixels. Spread (one standard deviation) from a simulation with random noise: 2 cm at 2 m, 9 cm at 4 m, and 2 cm at 4 m with cameras 50 cm apart. The formula gives the same.

THE SHAPE: sideways the error is only about 1 mm at 4 m. For the Kalman filter in part 2 use the full ellipse, not a ball (Matthies and Shafer 1987).

MINIMUM DISTANCE: with a search range of 128 pixels and b = 0.12 m: 554 x 0.12 / 128 = 0.52 m. With b = 0.5 m: 2.2 m.

A stereo depth of "2 percent error at 4 m" means 1.5 percent at 3 m and 1 percent at 2 m: the relative error grows with the distance.`,
  );
  await D.fit(s, A + 'C3_part1_G5_error.png', 5.7, 1.35, 7.03, 3.55, 'Three pairs of cameras from above: the spread of the distance is 2 cm at 2 m, 9 cm at 4 m, and 2 cm at 4 m when the cameras are 50 cm apart');
  eq('g5z', 5.7, 5.1, 3.0, 1.4, 22);
  D.txt(s, ['f = 554, b = 0.12 m, δd = 0.25 pixels:', '1 m: **4 mm**.   2 m: **15 mm**.   4 m: **60 mm**.'], { x: 8.9, y: 5.1, w: 3.83, h: 1.4, fontSize: 16, valign: 'middle', paraSpaceAfter: 5 });
  src(s, `Error model: ${cites('matthies1987')}. Numbers: own calculation`, 5.7, 6.62, 7.03);

  s = D.deep(
    'C3.G5',
    'Title only',
    'Stereo matching: from windows to networks',
    null,
    `FOUR STEPS (Scharstein and Szeliski 2002)
1. Cost: how different are two pixels or windows for each shift? 2. Sum up the cost over a neighbourhood. 3. Choose a shift for each pixel. 4. Refine and check.

SMOOTHNESS: semi-global matching (Hirschmüller 2008) adds a penalty when neighbours have different shifts, small for a difference of 1, larger for a jump. It adds the costs along several straight paths through the picture.

CHECKS: left-right check, uniqueness, small islands removed. They remove answers, and the rest is better.

OUR MEASUREMENT: the picture pair of the main slide, three times the same program (semi-global matching of OpenCV, windows of 5 x 5 pixels, colour). In the first row the penalties for different neighbours are almost zero, in the second they are switched on, in the third the checks are added (left-right, uniqueness, small islands). A trap in OpenCV: a limit of -1 for the left-right check does not switch it off, it is changed to 1. We used a limit of 1,000. A shift of 1 pixel or less, which would mean more than 77 m, counts as no answer. "Right" means within one pixel. We counted only columns from number 96 on, because at the left edge the right camera does not see the same part of the room. That is why the last line has 46, 61 and 28 percent instead of 42, 61 and 25 on the main slide.
"Usable" is the product of the two.

NETWORKS: GC-Net (Kendall and others 2017) builds a cost volume from learned features and reads the shift from it as a weighted average, which can be trained. RAFT-Stereo (2021) refines the shift step by step. FoundationStereo (2025) is trained on very large simulated data and is meant to work on new scenes without extra training. We did not measure them.`,
  );
  D.txt(s, 'What each step of a stereo program adds, measured on our room.', { x: 0.6, y: 1.25, w: 12.1, h: 0.4, fontSize: 18 });
  D.table(
    s,
    [
      ['Method', 'Pixels with an answer', 'Answers that are right', 'Usable'],
      ['**Windows only:** take the best shift for each pixel alone', '99%', '18%', '17%'],
      ['**+ smoothness:** neighbours should have similar shifts', '99%', '36%', '35%'],
      ['**+ checks:** both directions agree, best place is clear', '46%', '61%', '28%'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [6.4, 2.2, 2.3, 1.23], fs: 17, rowH: [0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(
    s,
    [
      '**Smoothness** carries the answer from edges into empty areas. **Checks** remove doubtful answers: fewer pixels, but you can trust them more.',
      '**Networks** do the same steps with learned parts. GC-Net (2017) reads the shift from a learned cost for every pixel and shift. RAFT-Stereo (2021) refines it in many small steps. FoundationStereo (2025) aims at new scenes without extra training.',
    ],
    { x: 0.6, y: 4.55, w: 12.13, h: 1.95, fontSize: 17, paraSpaceAfter: 8 },
  );
  src(s, cites('scharstein2002', 'hirschmuller2008', 'kendall2017', 'lipson2021', 'wen2025'));

  // ──────────────── G6
  s = D.deep(
    'C3.G6',
    'Text left',
    'Pose from points as least squares',
    [
      'The formula behind “guess, compare, move”, and how to get the first guess.',
      'P: known points on the object. u: pixels where they are seen. We look for the turn R and the place t with the smallest sum of squared differences.',
      'Solvers go step by step with the derivatives (Gauss-Newton, Levenberg-Marquardt). R changes by three small angles, so it stays a rotation (A2.G2).',
      'Direct methods give the **first guess**.',
    ],
    `PNP
The squared error assumes that all corners have the same small noise and that no pair is wrong. With wrong pairs: RANSAC first, then this formula with the good ones, often with a robust loss.

P3P: three points give up to four poses, a fourth point decides. It is the usual step inside RANSAC, because it needs few points.
EPNP: writes all points as weighted sums of four control points. The time grows only linearly with the number of points.
IPPE: for flat objects. It gives both possible answers, sorted by their error. IPPE_SQUARE in OpenCV is made for markers and wants the four corners in a fixed order.

HOW EXACT? The inverse of J^T J (J: derivatives of the pixels with respect to the six numbers), times the variance of the corners, gives the uncertainty of the pose near this answer. This is an approximation: it needs small independent errors and points that fix all six numbers, and it knows nothing about the second answer of the next slide. It is needed for the Kalman filter in part 2. For a far marker it is large for the distance and the turn, and small sideways, as our measurement on the main slide shows.`,
  );
  eq('g6min', 5.7, 1.35, 7.03, 1.4, 24);
  D.table(
    s,
    [
      ['First guess', 'Points', 'Use'],
      ['**P3P**', '3, and 1 to decide', 'Inside RANSAC'],
      ['**EPnP**', '4 or more', 'Many points, fast'],
      ['**IPPE**', '4 or more on a plane', 'Markers: gives **both** answers'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.2, 2.4, 2.43], fs: 16, rowH: [0.48, 0.62, 0.62, 0.78] },
  );
  D.txt(s, 'π divides by the depth Z.', { x: 5.7, y: 5.75, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `P3P: ${cites('gao2003')}. EPnP: ${cites('lepetit2009')}. IPPE: ${cites('collins2014')}`, 5.7, 6.3, 7.03);

  s = D.deep(
    'C3.G6',
    'Text left',
    'Two valleys: the second answer',
    [
      'Why the angle of a small marker flips, and three ways to deal with it.',
      'The curves show how badly the corners fit if we assume another angle. The true angle is 25°.',
      'At 4 m there is a second valley at −25° with an error of only 0.2 pixels. Noise of this size decides which valley is deeper.',
      '**Compare** the two errors: if they are similar, do not use the angle. **Choose** the answer that fits the last picture. **Add** knowledge: two markers, or a robot on a flat floor.',
    ],
    `TWO MINIMA (Schweighofer and Pinz 2006)
Calculated without noise: marker of 16 cm, f = 554, turned by 25 degrees around the vertical axis. For each assumed angle the place was fitted again. The error is the mean distance of the four corners from their right places. (OpenCV gives the root of the mean square of the eight coordinates. This number is smaller.)
4 m: second valley at -25 degrees, 0.19 pixels.
1 m: second valley at -18 degrees, 2.7 pixels: clearly worse, no danger.
0.5 m: the other answer is so bad that it plays no role.

WHY? Far away the perspective disappears: a square is seen as a parallelogram, and a parallelogram looks the same for a turn to the left and to the right. The information is in the small difference between the two vertical edges, and this difference falls with the square of the distance.

In OpenCV: cv2.solvePnPGeneric with SOLVEPNP_IPPE_SQUARE returns both answers and both errors (next slides).

A FILTER can get stuck in the wrong answer. Better keep both until one of them is clearly worse. The particle filter in part 2 can do this.`,
  );
  await D.fit(s, A + 'C3_part1_G6_two_valleys.png', 5.7, 1.35, 7.03, 3.35, 'Curves of the error against the assumed angle: at 0.5 m one deep valley at 25 degrees, at 1 m a shallow second one, at 4 m two valleys of almost the same depth');
  big(s, 5.7, 4.95, 3.4, '2.7 pixels', 'second valley at 1 m: no danger', X.OK, 1.45);
  big(s, 9.33, 4.95, 3.4, '0.2 pixels', 'second valley at 4 m: noise decides', X.A, 1.45);
  src(s, `${cites('schweighofer2006', 'collins2014')}. Curves: own calculation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C3.G6',
    'Text left',
    'How many tries does RANSAC need?',
    [
      'A formula that tells you when to stop, and why methods with few points are popular.',
      'w is the share of good pairs, n the number of points per try. A try is good with the chance wⁿ. After N tries at least one was good with the chance p.',
      'With half of the pairs good and p = 99%: 17 tries for a line (n = 2), 35 for P3P (n = 3), 1,177 for the eight-point method.',
      'The brackets mean: round up. In practice more is better: noise also spoils tries with only good points.',
    ],
    `NUMBER OF TRIES
(1 - w^n) is the chance that one try contains at least one bad point. All N tries fail with the chance (1 - w^n)^N. Set this to 1 - p and solve for N.

w^n IS AN APPROXIMATION for many pairs. In a small set the second point is drawn from what is left. The line of the main slide: 26/56 x 25/55 = 21.1 percent exactly, (26/56)^2 = 21.6 percent with the formula. 12 tries succeed with 94 percent.

w IS NOT KNOWN before. Programs start with a pessimistic value and calculate N again whenever they find a better answer. This is called adaptive RANSAC.

The numbers in the table are rounded up.

LIMITS OF THE FORMULA: it assumes that every try with only good points gives a good answer. With noise this is not true when the points are close together. And a wrong group that agrees with itself (a moving person) is not covered.

VARIANTS: MSAC counts how well a point fits and not only whether it fits. PROSAC tries the most similar pairs first. LO-RANSAC improves every new best answer with all its good points.`,
  );
  D.table(
    s,
    [
      ['Points per try', '70% good', '50% good', '30% good'],
      ['**2**  line', '7', '17', '49'],
      ['**3**  P3P', '11', '35', '169'],
      ['**5**  five-point method', '26', '146', '1,893'],
      ['**8**  eight-point method', '78', '1,177', '70,188'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.98, 1.35, 1.35, 1.35], fs: 16.5, rowH: [0.5, 0.5, 0.5, 0.5, 0.5] },
  );
  D.txt(s, 'Tries that are needed so that with a chance of 99% at least one contains only good points.', { x: 5.7, y: 4.0, w: 7.03, h: 0.6, fontSize: 15, color: X.G });
  eq('g6n', 5.7, 4.75, 7.03, 1.5, 26);
  src(s, `Method: ${cites('fischler1981')}`, 5.7, 6.5, 7.03);

  s = D.deep(
    'C3.G6',
    'Title only',
    'Pose of a marker in code',
    null,
    `CODE
The program for one picture (grey or colour). Above it you need: import cv2, numpy as np, and picture = cv2.imread("marker.jpg") or a picture from the webcam. The chapter shows the complete file. It was run on an empty picture, too, and on a test picture of a marker at (0.10, -0.05, 1.00) m, turned by 25 degrees around the vertical axis.

K: focal length and middle from the calibration (C3.G1). None: no lens errors, or the picture was corrected before.
square: the four corners in the order that IPPE_SQUARE needs: top left, top right, bottom right, bottom left, with y up.
CORNER_REFINE_SUBPIX is not the standard setting. Without it the corners are less exact.
solvePnPGeneric returns both answers, the better one first, and their errors in pixels: 0.03 and 1.63. Here the second one is clearly worse. If the two numbers are similar, do not trust the angle.

places: metres in the camera frame, x right, y down, z forward. turns: rotation vectors (A2).

If no marker is found, numbers is None. The line "if numbers is not None" is needed: without it the program stops with an error at the first empty picture. If no pose is found, k is 0.

IN ROS 2 there are ready packages, for example apriltag_ros and ros2_aruco. They publish the marker as a frame (tf).

The exercise of this week does all this without OpenCV, in 70 lines, with the simpler formula of the main slides.`,
  );
  D.txt(s, 'For your webcam and a printed marker. Before it: import cv2, numpy as np, and load a picture.', { x: 0.6, y: 1.25, w: 12.1, h: 0.4, fontSize: 18 });
  D.code(
    s,
    `K = np.array([[554, 0, 320], [0, 554, 240], [0, 0, 1.0]])    # from the calibration
S = 0.16                                                      # black edge, metres
square = np.float32([[-S, S, 0], [S, S, 0], [S, -S, 0], [-S, -S, 0]]) / 2

rules = cv2.aruco.DetectorParameters()
rules.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
finder = cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50), rules)

corners, numbers, _ = finder.detectMarkers(picture)
if numbers is not None:                                       # None: no marker in the picture
    for four, n in zip(corners, numbers.ravel()):
        k, turns, places, errors = cv2.solvePnPGeneric(square, four, K, None,
                                                       flags=cv2.SOLVEPNP_IPPE_SQUARE)
        if k > 0:                                             # k: number of answers
            print(n, places[0].ravel().round(3), errors.ravel().round(2))`,
    0.6, 1.65, 12.13, 3.75, 14,
  );
  D.card(s, 0.6, 5.5, 5.4, 1.05);
  D.txt(s, ['**Output:**  7 [ 0.1  -0.051  1.002] [0.03 1.63]', '**Truth:**  0.10, −0.05, 1.00 m'], { x: 0.85, y: 5.5, w: 5.0, h: 1.05, fontSize: 16, valign: 'middle', paraSpaceAfter: 4 });
  D.txt(s, 'Right, down, forward in metres. Then the errors of **both** answers in pixels: here the first one is clearly better.', { x: 6.3, y: 5.5, w: 6.43, h: 1.05, fontSize: 16, valign: 'middle' });
  src(s, `Library: ${cites('opencv_aruco')}`);

  // ──────────────── G7
  s = D.deep(
    'C3.G7',
    'Text left',
    'The motion field of a moving camera',
    [
      'One formula for all the arrows of the flow, and why a turn says nothing about distances.',
      'x = X/Z and y = Y/Z are directions, Z is the depth. The camera moves with v and turns with ω, both in its own frame (x right, y down, z forward). The world stands still.',
      '**Teal part:** the movement. It is divided by Z, so near points are faster.',
      '**Violet part:** the turn. No Z: it depends on the place in the picture, not on the distance.',
      'Subtract the turn, measured by a gyroscope (A3). If the direction of v is known, the rest shows the relative depth.',
    ],
    `MOTION FIELD (Longuet-Higgins and Prazdny 1980)
Derivation: a point at rest moves in the camera frame with dX/dt = -v - omega x X. Differentiate x = X/Z and y = Y/Z and insert. We checked the formula with small numerical movements.

Multiply by f to get pixels per second.

FOCUS OF EXPANSION: the place where the teal part is zero: x = vx / vz, y = vy / vz.

THE THREE PATTERNS of the picture: only vz; only omega_y (negative for a turn to the left, because y points down); only vx.

NEAR THE FOCUS OF EXPANSION the teal part is almost zero for all depths. There the flow says nothing about the distance, and this is where the robot is going. The things must also stand still.

SCALE: v and Z appear only as v / Z. Twice the speed in a room twice as large gives the same flow.

MOTION FIELD AND OPTICAL FLOW are not the same thing. The first is the true movement of the points in the picture, the second is the movement that the brightness suggests. A smooth turning ball has a motion field but no visible flow. A moving shadow is the opposite case.`,
  );
  await D.fit(s, A + 'C3_part1_slide27_topic7_pat.png', 5.7, 1.35, 7.03, 1.75, 'Three patterns of arrows: driving forward, turning left, sliding right');
  ['only v along z', 'only ω around y', 'only v along x'].forEach((t, i) => D.txt(s, t, { x: 5.7 + i * 2.39, y: 3.15, w: 2.25, h: 0.35, fontSize: 15, align: 'center', color: X.G }));
  eq('g7f', 5.7, 3.7, 7.03, 2.1, 22);
  src(s, `Formula: ${cites('longuet1980')}`, 5.7, 6.1, 7.03);

  s = D.deep(
    'C3.G7',
    'Text left',
    'Time to contact: where the metres go',
    [
      'The derivation of the time that is left, and when it is wrong.',
      'A flat thing of width W at the distance Z has the width w = f W / Z in the picture. The camera drives towards it with the speed v.',
      'Divide w by its growth: f, W and one factor Z cancel. What remains is **Z / v**, the time until the lens touches it.',
      'Subtract the distance from the lens to the bumper, divided by the speed. If the robot brakes, the true time is longer.',
    ],
    `TIME TO CONTACT
w = f W / Z. dw/dt = -f W / Z^2 x dZ/dt, and dZ/dt = -v. So dw/dt = f W v / Z^2 = w v / Z, and w / (dw/dt) = Z / v.

Check with the example of the main slide: w = 100 pixels, growth 20 pixels per second: 5 s.

THE NOISE: at Z = 3 m, v = 0.5 m/s and 30 pictures per second, a box of 0.6 m (f = 554: 111 pixels) grows by 0.6 pixels per picture. An error of 0.1 pixels in each of two pictures is about a quarter of this. Averaging over 10 pictures makes it much better, and the answer comes a third of a second later.

FROM FLOW, without knowing the object: for a flat surface straight ahead, the divergence of the flow is 2 v / Z. This is used for landing small drones.

A growing object that does not drift sideways in the picture is on collision course. Sailors know this rule as "constant bearing".`,
  );
  await D.fit(s, H.G + 'C3_part1_slide28_topic7_ttc.gif', 5.7, 1.35, 7.03, 3.2, 'Animation: a box grows in the picture while a curve shows the time that is left until contact');
  eq('g7tau', 5.7, 4.8, 7.03, 1.4, 24);
  src(s, `Use by birds: ${cites('lee1981')}`, 5.7, 6.45, 7.03);

  s = D.deep(
    'C3.G7',
    'Text left',
    'Drift: small angles are the worst',
    [
      'Which error of an odometry you should fight first.',
      'Each step has a small error of the length and of the angle. The errors are random, so they partly cancel.',
      'The error from the **lengths** grows with the square root of the way. The error to the side from the **angles** grows with the way to the power of 1.5: a wrong direction carries all later steps with it.',
      'So get the direction from somewhere else: a gyroscope, the sun, a long wall, or a known marker.',
    ],
    `DRIFT
Own simulation: 2,000 drives straight ahead in steps of 5 cm. Each step has a random error of 1 mm in the length and 0.1 degrees in the angle. The curves show the standard deviation.
10 m: 1.4 cm from the lengths, 14 cm from the angles. 100 m: 4.4 cm and 4.6 m.

If the error of the angle is always on the same side (a bias), the error to the side grows with the square of the way. This is common in practice, for example from a small calibration error.

WHAT PROGRAMS DO: they do not compare each picture only with the one before, but with a KEYFRAME, as long as enough points are still visible. Fewer steps, less drift. And they correct the last ten or twenty poses together (sliding window).

LOOP CLOSURE: when the robot recognises a place, the whole error becomes visible and can be distributed over the way. This is the pose graph in C4.

The Mars rovers take the direction from the sun from time to time.`,
  );
  lines(
    s,
    [5, 10, 20, 50, 100],
    [
      ['From the lengths', [1.0, 1.4, 1.9, 3.1, 4.4].map((v) => v / 100), 's'],
      ['To the side, from the angles', [5, 14, 41, 163, 462].map((v) => v / 100), 'a'],
    ],
    5.7, 1.35, 7.03, 4.0,
    { title: 'Typical error (m), own simulation', xt: 'Way driven (m)', xu: 20, xf: '0', x0: 0, x1: 100, lo: 0, hi: 5, unit: 1, alt: 'Line chart: the error from the lengths stays at 4 cm after 100 m, the error to the side grows to 4.6 m' },
  );
  D.card(s, 5.7, 5.5, 7.03, 0.9);
  D.txt(s, 'An error of 0.1° per step of 5 cm: after 100 m the robot is typically **4.6 m** beside its way.', { x: 5.95, y: 5.5, w: 6.55, h: 0.9, fontSize: 17, valign: 'middle' });
  src(s, `More: ${cites('scaramuzza2011')}`, 5.7, 6.55, 7.03);

  // ──────────────── G8
  s = D.deep(
    'C3.G8',
    'Text left',
    'What a detector learns: fields and loss',
    [
      'What the 8,400 guesses are compared with during training (example YOLOX).',
      'Each field gives **85 numbers**: 4 for the box, 1 for “something is here”, 80 for the names. The score is the product of the last two kinds.',
      '**Who is responsible?** For each marked thing, the few fields near it whose guesses fit best learn the box and the name. All other fields learn only “nothing here”.',
      'N is the number of responsible fields. The box counts five times. The “object” part runs over all 8,400 fields.',
    ],
    `TRAINING YOLOX (Ge and others 2021)
The loss on the slide is the one in the public code: IoU loss (1 - IoU^2) with the weight 5, binary cross-entropy for the names and for the object score, all divided by the number N of positive fields in the whole batch of pictures. If a batch contains no object, N would be 0, so the code divides by at least 1. From epoch 285 of 300 on (the last 16 epochs) an L1 loss for the box is added. The formula shows the loss before that.

ASSIGNMENT: SimOTA. For each true box it adds the IoU of the ten best guesses. The sum, cut to a whole number (2.8 becomes 2) and at least 1, is the number of fields that are responsible for it. They are the ones with the lowest cost (names and IoU). If two things want the same field, it goes to the one with the lower cost.

THE IMBALANCE: a picture has perhaps 10 things and 8,400 fields. Focal loss (Lin and others) solves this by giving a small weight to guesses that are already right.

OTHER FAMILIES: Faster R-CNN first proposes regions and then names them (two stages). DETR uses a transformer with a fixed set of queries. Each true box is matched to exactly one query (Hungarian algorithm), so no NMS is needed. YOLO26 also trains a part without NMS.

GIoU gives a useful gradient also when two boxes do not touch. Plain IoU is zero there and has no slope.`,
  );
  await D.fit(s, A + 'C3_part1_slide34_topic5_nms1.jpg', 5.7, 1.3, 7.03, 3.35, 'The room with 33 overlapping boxes, before the clean-up');
  eq('g8l', 5.7, 4.85, 7.03, 1.4, 20);
  src(s, `YOLOX: ${cites('ge2021')}. In the notes: ${cites('ren2017', 'carion2020', 'lin2020', 'rezatofighi2019')}`, 5.7, 6.4, 7.03);

  s = D.deep(
    'C3.G8',
    'Text left',
    'Invented pictures: augmentation',
    [
      'How to get more variety from the same photos, and what this has to do with the upside-down room.',
      'In every round the program changes the picture and the box together: mirrored, other colours, cut out, turned a little. YOLOX also puts four photos into one (**mosaic**) and lays two on top of each other (**mixup**).',
      'The standard settings of YOLOX turn a picture by at most 10°. This is a likely reason why our network found **0 of 150** things upside down.',
      'Rule: include every change that your robot will meet, and none that it cannot meet.',
    ],
    `AUGMENTATION
The four pictures were made from our picture of the cup. The orange box is the label. It has to be transformed too.

YOLOX, public standard settings: mosaic always, mixup always, mirrored with a chance of 50 percent, colours changed always, turned by up to 10 degrees, size from 0.1 to 2. From epoch 285 of 300 on (the last 16 epochs) mosaic and mixup are switched off, so that the network sees real pictures at the end. (The smallest networks use a milder setting.)

HARMFUL CASES: mirroring for traffic signs, for text and for "left hand, right hand". Changing the colours if the colour is the information (ripe tomatoes).

PRE-TRAINING: the first layers come from a network that was trained on a large collection. For a few hundred own pictures: train only the last layers first, then all with a small learning rate (D0).

IF THE CAMERA IS TURNED by a known angle, turning the picture back before the network is cheaper than training.

We name the turn as the likely reason for 0 of 150; we did not retrain the network to prove it.`,
  );
  await D.fit(s, A + 'C3_part1_G8_augment.jpg', 5.7, 1.3, 7.03, 5.2, 'The picture of the cup four times: original, mirrored, darker and bluer with noise, enlarged. The orange label moves with the cup');
  src(s, `Settings: ${cites('yolox_github', 'ge2021')}`, 5.7, 6.6, 7.03);

  // ──────────────── G9
  s = D.deep(
    'C3.G9',
    'Text left',
    'Precision and recall for all thresholds: AP',
    [
      'How two detectors are compared without choosing a threshold.',
      'Sort all boxes by their score and lower the threshold step by step. Each step gives one point (recall, precision). Good curves stay high and reach far to the right.',
      '**AP**, average precision, is the average height of the curve for one kind of thing. **mAP** is the mean over all kinds.',
      'AP50 counts a box as right from IoU 0.5 on. The COCO score averages over ten limits, 0.5 to 0.95.',
    ],
    `AVERAGE PRECISION
TP: found, FP: made up, FN: missed. Each real thing can be found only once. A second box on the same thing counts as FP.

The curve is made monotonic first: at each recall the best precision to the right of it counts (r* >= r). If the detector never reaches a recall, the value there is 0. Then COCO takes the mean over 101 recall values. We used all boxes with a score above 0.01.

OUR 40 PICTURES (chair, dining table, plant; the curves show all three together, the numbers in the legend are the mean over the three kinds):
s: AP50 = 81, AP(0.5 to 0.95) = 61. tiny: 71 and 50. nano: 70 and 45.
tiny and nano are almost equal in AP50, but tiny places its boxes better.

"PASCAL VOC" used AP50 (Everingham and others 2010). There the IoU had to be more than 0.5. The program of COCO, and our own test, accept 0.5 and more. COCO introduced the average over ten limits (0.5, 0.55, up to 0.95), which rewards exact boxes. This rule stands in the public evaluation program of COCO (cocoeval.py), not in the article of 2014, which leaves the measures for later.

READ IT CAREFULLY: AP does not know your threshold, your costs, nor your camera. A detector with a lower AP can be better at the point of the curve where you work.`,
  );
  await D.fit(s, A + 'C3_part1_G9_curves.png', 5.7, 1.3, 7.03, 3.4, 'Three curves of precision against recall: the largest network stays high longest');
  eq('g9p', 5.7, 4.85, 7.03, 0.8, 18);
  eq('g9ap', 5.7, 5.75, 7.03, 0.85, 14.5);
  src(s, `${cites('everingham2010', 'cocoapi_eval')}. Curves: own test`, 5.7, 6.68, 7.03);

  s = D.deep(
    'C3.G9',
    'Text left',
    'How much can you trust a small test?',
    [
      'Before you write “our network is 2% better”, calculate how much your number would change with other pictures.',
      'We found 107 of 150 things: recall 71%. Draw 40 pictures from our 40 at random, with repetitions, and calculate again, many times (**bootstrap**). 95% of the results lie between 64% and 78%.',
      'So a difference of 5 points between two networks can be chance. Compare them on the **same** pictures and look at the difference for each picture.',
      'Draw whole pictures, not single objects: things in one picture are not independent.',
    ],
    `UNCERTAINTY OF A TEST
Bootstrap over the pictures, 5,000 repetitions: 95 percent interval 64 to 78 percent. It holds for other views of this one room. Another room can give a completely different number.

TO COMPARE TWO NETWORKS: draw the same pictures for both, calculate the difference of the two recalls, and look at the interval of this difference.

WHAT ELSE TO REPORT: the number of pictures and objects, the threshold, the limit of the IoU, results per kind of thing and per size, the computer for the time, and how the pictures were split.

SMALL THINGS: detectors are much worse for things below 32 x 32 pixels (the "small" class of COCO). Our cup behind the chair is 28 pixels high and gets 9 percent. A camera nearer to the thing helps more than a larger network.

THE RIGHT NUMBER FOR THE ROBOT: how many stops per kilometre were wrong, how many cups were grasped, how many people were seen at least one second before the robot reached them. These numbers contain the detector, the camera, the tracking and the brakes together.`,
  );
  big(s, 5.7, 1.35, 7.03, '71%', 'recall in our test: 107 of 150 things in 40 pictures', X.S, 1.5);
  {
    const x0 = 6.1, w = 6.2, y = 3.9, f = (p) => x0 + ((p - 50) / 50) * w;
    D.line(s, x0, y, x0 + w, y, { w: 2, color: X.G });
    [50, 60, 70, 80, 90, 100].forEach((p) => {
      D.line(s, f(p), y - 0.07, f(p), y + 0.07, { w: 2, color: X.G });
      D.txt(s, p + '%', { x: f(p) - 0.4, y: y + 0.12, w: 0.8, h: 0.3, fontSize: 14, align: 'center', color: X.G });
    });
    D.line(s, f(64), y - 0.35, f(78), y - 0.35, { w: 9, color: X.A });
    D.dot(s, f(71.3) - 0.14, y - 0.49, 0.28, X.S, '', { line: X.W });
    D.txt(s, '95% of the repetitions: 64% to 78%', { x: 5.7, y: 3.0, w: 7.03, h: 0.35, fontSize: 16, bold: true, align: 'center', color: X.A });
  }
  D.card(s, 5.7, 4.75, 7.03, 1.7);
  D.txt(s, ['**Always report:** number of pictures and objects, threshold, limit of the IoU, and how the pictures were split.', '**Better for a robot:** cups grasped, wrong stops per kilometre.'], { x: 5.95, y: 4.75, w: 6.55, h: 1.7, fontSize: 17, valign: 'middle', paraSpaceAfter: 6 });

  s = D.deep(
    'C3.G9',
    'Text left',
    'Is the score a probability?',
    [
      'How to read a score, and a formula for the best threshold.',
      'In our test, boxes with a score around 0.42 were right in 74% of the cases: more often than the score says. Many networks for classification show the opposite.',
      'If p is a real probability, report a thing when p is larger than the limit in the formula. C are the costs.',
      'Mower: a missed hedgehog costs 100 times a false stop. Limit 1 / 101 = 1%. Tomatoes: a wrong cut costs 4 times a miss. Limit 4 / 5 = 80%.',
    ],
    `CALIBRATION OF SCORES
YOLOX-s on our 40 pictures (chairs, tables, plants). Boxes in groups of the score: number of boxes, share that is right, mean score.
0.1 to 0.3: 40 boxes, 30 percent, 0.18. 0.3 to 0.5: 27 boxes, 74 percent, 0.42. 0.5 to 0.7: 31 boxes, 97 percent, 0.61. 0.7 to 0.9: 43 boxes, 100 percent, 0.83. Above 0.9: 14 boxes, 100 percent, 0.91.
The four groups above 0.3 together: 115 boxes, 107 right, as on the main slide. The lower limit belongs to a group, the upper one does not.
The groups are small, so the shares are only rough. "100 percent" of 43 boxes does not mean that no error is possible.

TEMPERATURE SCALING (Guo and others 2017): divide the last values of the network by one number T before the softmax or sigmoid. T is fitted on extra pictures that are used neither for the training nor for the test. If one final score per box is changed by a function that only rises, the order of the boxes stays, and so does the AP. In YOLOX the score is a product of two values. If both are divided by T before the product, the order can change, and with it the clean-up and the AP. Measure again afterwards.

THE THRESHOLD: reporting costs C_false x (1 - p), not reporting costs C_miss x p. Report if the first is smaller. It gives p > C_false / (C_false + C_miss).

A limit of 1 percent is only sensible if scores of 1 percent mean something. Usually they do not. Then a second sensor is better than a very low threshold.

Part 2 uses the score as a probability: tracking, Bayes.`,
  );
  D.table(
    s,
    [
      ['Score', 'Boxes', 'Mean score', 'Really right'],
      ['0.1 to 0.3', '40', '0.18', '30%'],
      ['0.3 to 0.5', '27', '0.42', '74%'],
      ['0.5 to 0.7', '31', '0.61', '97%'],
      ['0.7 to 0.9', '43', '0.83', '100%'],
      ['above 0.9', '14', '0.91', '100%'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.9, 1.4, 1.83, 1.9], fs: 16.5, rowH: [0.48, 0.48, 0.48, 0.48, 0.48, 0.48] },
  );
  eq('g9c', 5.7, 4.5, 7.03, 1.45, 26);
  src(s, `Calibration of networks: ${cites('guo2017')}. Table: own test, YOLOX-s, 40 pictures`, 5.7, 6.2, 7.03);

  // ──────────────── G10
  s = D.deep(
    'C3.G10',
    'Title only',
    'Networks that give a name to every pixel',
    null,
    `MASKS
FCN (Long and others 2015): an ordinary network for classification without its last flat layers gives a coarse map of names. It is enlarged and combined with finer layers.
U-NET (Ronneberger and others 2015): one half makes the picture smaller, the other half makes it larger again. Direct connections between the halves carry the fine edges. It works with few training pictures and is still a good start for "floor or not floor".
MASK R-CNN (He and others 2017): first a box for each thing, then a small mask inside the box.
SEGMENT ANYTHING (Kirillov and others 2023): the input is the picture and a hint: a point, a box. The output is a mask without a name.
SAM 3 (2025): the hint can be a short phrase or an example. It returns all matching things and follows them in a video.

THE MEASURE: mean IoU of the masks for each name. For free floor it hides the important error: a missed thin table leg changes the IoU by almost nothing, and the robot hits it. Measure the error of the free distance too, as on the main slide.

FOR A ROBOT that has little computing power: ask the large network once, then follow the mask with a small tracker.

Repair of simple mistakes: remove small islands, close small holes (morphology).`,
  );
  D.txt(s, 'Four ideas, and when to take which.', { x: 0.6, y: 1.25, w: 12.1, h: 0.4, fontSize: 18 });
  D.table(
    s,
    [
      ['Network', 'Idea', 'Gives', 'Take it for'],
      ['**FCN, U-Net** 2015', 'Shrink the picture, then enlarge it again with exact edges', 'A name per pixel', 'Floor, road, grass'],
      ['**Mask R-CNN** 2017', 'First a box, then a small mask in it', 'One mask per thing', 'Grasping known things'],
      ['**Segment Anything** 2023', 'You give a point or a box', 'A mask without a name', 'Labelling, new things'],
      ['**SAM 3** 2025', 'You give words or an example', 'All masks that fit', 'Search by words'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [2.6, 4.2, 2.23, 3.1], fs: 16, rowH: [0.48, 0.82, 0.82, 0.82, 0.82] },
  );
  D.txt(s, 'A missed table leg changes the IoU of the floor very little. **For a robot, also measure the error of the free distance.**', { x: 0.6, y: 5.75, w: 12.1, h: 0.75, fontSize: 17 });
  src(s, cites('long2015', 'ronneberger2015', 'he2017', 'kirillov2023', 'carion2025'));

  s = D.deep(
    'C3.G10',
    'Text left',
    'From relative depth to metres',
    [
      'How to turn the picture of a depth network into metres with a few known points.',
      'Many networks give a value d that grows when things are nearer. The scale s and the shift t are unknown: 1/Z = s·d + t.',
      '**Example:** a marker at 1.0 m has d = 0.8, a wall at 4.0 m has d = 0.4. Then s = 1.875 and t = −0.5. A chair with d = 0.5 is at **2.3 m**.',
      'With more points use the formula, and RANSAC against wrong ones. Calculate s and t again for every picture.',
    ],
    `SCALE AND SHIFT
Two equations: 1/1.0 = 0.8 s + t and 1/4.0 = 0.4 s + t. The difference gives s = 0.75 / 0.4 = 1.875, then t = 1 - 1.5 = -0.5. For d = 0.5: 1/Z = 0.4375, Z = 2.29 m.

Two known points must have different values of d, otherwise s and t cannot be separated. One known distance alone is only a check at one place.

WHY INVERSE DEPTH? MiDaS (Ranftl and others) was trained on many collections with different scales, among them stereo films without known cameras. The shift of a stereo pair is proportional to 1/Z, and the zero point is often unknown. So the loss compares the pictures only after the best scale and shift.

METRIC NETWORKS (Depth Pro, the metric version of Depth Anything 3) give metres directly. Read in the documentation what their numbers mean: some have to be multiplied by f and divided by a fixed number first. They have to know or guess the focal length: the same picture with twice the f means twice the distance.

THE TRAPS: a small t error is large for far points, because 1/Z is almost zero there. Between two pictures the scale can jump, so a wall seems to breathe. Edges are smeared: points between the cup and the wall hang in the air.

First networks for depth from one picture: Eigen and others 2014.`,
  );
  await D.fit(s, A + 'C3_part1_topic1_scale.png', 5.7, 1.35, 7.03, 3.4, 'Side view: a small table near the camera and a table twice as large, twice as far away, cover the same angle');
  eq('g10s', 5.7, 4.95, 7.03, 1.45, 21);
  src(s, cites('ranftl2022', 'eigen2014', 'bochkovskii2025', 'lin2025', 'da3_github'), 5.7, 6.55, 7.03);

  s = D.deep(
    'C3.G10',
    'Title only',
    'Read the licence before you build a product',
    null,
    `LICENCES, checked in December 2026 on the pages of the projects. This is not legal advice. Licences can change with a new version, so read the file in the version that you use.

APACHE 2.0: you may use, change and sell it. If you pass it on: add the licence text, keep the notices, and mark the files that you changed.
AGPL-3.0: if you pass on a program that is based on AGPL software, you must offer its source code under the same licence. If you change the software and let others use it over a network, you must offer them the source code too (section 13). Which parts of a product belong to "the program" is a question for a lawyer. Ultralytics itself says that a project with its models must be opened completely, and it sells another licence for companies that do not want this.
CC BY-NC: not for commercial purposes. What counts is the purpose of the use. Selling a robot with this network is one.
OWN LICENCES (Meta, Apple): read them. They can forbid certain uses.

THREE LAYERS: the code, the weights, and the pictures of the training can have different licences.

The networks in this course: YOLOX (Apache 2.0). For the other models we only name the licence. We do not ship them.

FOR STUDENT PROJECTS all of them can normally be used. Name the model and its version in the report.`,
  );
  D.txt(s, 'What you may do with the models of this lecture. Code, weights and training pictures can have different licences.', { x: 0.6, y: 1.25, w: 12.1, h: 0.4, fontSize: 18 });
  D.table(
    s,
    [
      ['Model', 'Licence', 'What it means'],
      ['**YOLOX**, used in this course', 'Apache 2.0', 'Use, change and sell it. Pass on the licence and the notices'],
      ['**YOLO26** and others from Ultralytics', 'AGPL-3.0, or a paid licence', 'Its owner says: open your whole project under this licence, or pay'],
      ['**SAM 3**', 'Own licence of Meta', 'Read its conditions'],
      ['**Depth Anything 3**', 'Apache 2.0 (small, base, mono, metric) or CC BY-NC 4.0 (large, giant)', 'The largest versions are not for commercial use'],
      ['**Depth Pro**', 'Own licence of Apple', 'Read its conditions'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [3.6, 4.2, 4.33], fs: 16.5, rowH: [0.48, 0.62, 0.8, 0.55, 0.8, 0.55] },
  );
  D.txt(s, 'Checked in December 2026. Read the licence file of the version that you use.', { x: 0.6, y: 5.95, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  src(s, cites('yolox_github', 'ultralytics_license', 'sam3_github', 'da3_github', 'depthpro_license'));

  // ──────────────── G20
  await require('./C3_part1_deck_slides_masks_deeper.js')(H);
};
