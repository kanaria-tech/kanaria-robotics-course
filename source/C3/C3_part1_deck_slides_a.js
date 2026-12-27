// first part of deck C3_1: opening, C3.1, C3.6
// Running scene: a yellow cup on the table, seen by a camera with 640 x 480 pixels and 60 degrees (f = 554 pixels).
// The cup is at (0.05, -0.12, 0.74) m: right, down, forward. All numbers: C3/C3_part1_numbers.py
module.exports = async (H, J, P2) => {
  const { D, X, A, G, md, src, opener, big, rows, roadmap, fig, formula, cites, lines } = H;
  let s;
  D.section('Opening', '');

  D.slide(
    'Opening',
    'From pixels to positions',
    ['Introduction to Robotics, lecture C3, part 1', 'Depth, markers, moving pictures, detectors', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
On the left a flat picture from a camera. On the right the same picture, but every pixel has been moved out to its real distance. It is computed from one simulated camera with a depth picture.

Ask: "What are the dark holes on the wall and on the floor?" They have the shape of the chairs and of the plant. The camera did not see these places, because something stood in front.

HOW C3 IS DIVIDED
Part 1, this deck: from a picture to positions in metres. The order is C3.1, C3.6, C3.7, C3.5, so that each topic needs only the ones before it.
Part 2: "How sure are you?" Uncertainty, Kalman filter, particle filter, tracking people, following one thing, factor graphs.

TWO LAYERS
The main slides need school maths only. The slides "Go deeper" at the end (C3.G1 to C3.G10, and C3.G20) hold the formulas, the algorithms and the literature. A violet button at the bottom of a main slide jumps to them, and a button there jumps back.

The full lecture takes about 235 minutes with the questions at the end, that is more than five lessons of 45 minutes. SHORT VERSION (90 minutes): the opening; in C3.1 the ray, the lens, the way back and "every pixel becomes a point"; in C3.6 the known size, the longer edge and the accuracy; in C3.7 corners, the vote and visual odometry; in C3.5 the detector, the threshold, the box, "There is a cup" and "Where can I drive?"; the exercise.

The second half of C3.5 (masks for a robot, 35 minutes) can be a lesson of its own.

If you leave out C3.7, nothing in C3.5 is missing. C3.6 is needed for the exercise.`,
  );

  s = D.slide(
    'Title only',
    'Questions of today',
    null,
    `QUESTIONS (2 min)
Read the four questions with the class. Collect guesses for the first one: "How can a camera know how far away something is?" Do not correct them yet.

The thread of the lecture: a camera measures directions. Every method today adds one piece of knowledge that turns a direction into a place.

WHAT WE USE FROM BEFORE: frames and the camera axes (A2), stereo and the depth picture (A3). If the students do not remember them, nothing is lost: both are repeated in one sentence.`,
  );
  roadmap(s, [
    ['C3.1', 'How far away is that?', 'From a pixel to a place: known distance, the floor, two cameras, a trained network', '40 min', X.S],
    ['C3.6', 'What can a printed square tell a robot?', 'Markers: four corners give the place and the direction', '30 min', X.INK],
    ['C3.7', 'What moved, and how far?', 'Points worth following, optical flow, a camera that counts its own steps', '35 min', X.T],
    ['C3.5', 'What is it, and where?', 'Detectors and masks on a robot: names, mistakes, metres, and the free floor', '95 min', X.A],
  ]);
  D.txt(s, '**This week in simulation:** a robot finds its charging station with a camera and parks 30 cm in front of it.', { x: 0.6, y: 5.85, w: 12.1, h: 0.5, fontSize: 18 });

  s = D.slide(
    'Text left',
    'A picture is a table of numbers',
    [
      'A camera picture consists of small squares, the **pixels**. For each pixel the camera stores how bright it is, as a number from 0 (black) to 255 (white).',
      'Watch the animation. We go closer to the edge of the cup, until only 12 × 9 pixels are left.',
      'Where the wall is, all numbers are 252. Where the cup begins, they fall to about 110.',
      'This table is all that the computer receives. The word “cup” is not in it.',
    ],
    `NUMBERS (3 min)
Let the animation run twice. The first picture is the end of the zoom: 12 x 9 = 108 pixels, 108 numbers.

Ask: "Where in this table is the cup?" The students point to the numbers around 110 to 130. "How did you find it?" By looking for a change. The computer will do the same on the slide after the next one.

Every row and column has a number: rows are counted from the top, columns from the left, both from 0. We will use "column 357, row 150" for one pixel during the whole lecture.

One byte holds 256 different values, that is why the scale ends at 255.`,
  );
  await fig(s, G + 'C3_part1_topic1_numbers.gif', 'Animation: a zoom into the edge of a yellow cup until the numbers of the single pixels can be read: 252 on the wall, about 110 on the cup', {
    key: 'A picture is a **table of numbers**. Robot vision starts from this table.',
  });

  s = D.slide(
    'Text left',
    'Three tables make a colour picture',
    [
      'For a colour picture the camera stores three tables: how much **red**, how much **green** and how much **blue**.',
      'The cup is yellow because its pixels have much red, some green and little blue: 242, 168, 59.',
      'Our camera has 640 columns and 480 rows, and it takes 30 pictures per second.',
      'So one picture is a block of 640 × 480 × 3 numbers.',
    ],
    `COLOUR (2 min)
640 x 480 x 3 = 921,600. Times 30 = 27.6 million numbers per second.

The circle marks the same pixel of the cup in all three tables. Large numbers are bright.

Ask: "What do the three numbers of the white wall look like?" All three are near 255. "And black?" All near 0. "And the green plant?" The second number is the largest.

LINK TO MACHINE LEARNING: this block of numbers with the size 480 x 640 x 3 is what goes into a neural network. Many programs store the colours in the order blue, green, red (OpenCV does). A mixed-up order makes yellow cups blue and is a common mistake.`,
  );
  await fig(s, A + 'C3_part1_topic1_rgb.png', 'The same picture three times, as a red, a green and a blue table. One pixel of the cup has the numbers 242, 168 and 59', {
    cap: 'The circle marks the same pixel of the cup in all three tables.',
  });
  big(s, 5.7, 4.35, 3.4, '921,600', 'numbers in one picture', X.S, 1.5);
  big(s, 9.33, 4.35, 3.4, '28 million', 'numbers in one second', X.T, 1.5);

  s = D.slide(
    'Text left',
    'An edge is a jump in the numbers',
    [
      'Take one row of the picture and draw its numbers as a curve. On the wall the curve is flat, at about 250.',
      'At the left side of the cup it falls to about 110 within two pixels. Such a jump is called an **edge**.',
      'Things in a room usually differ in brightness from what is behind them. So jumps show where one thing ends and another begins.',
      'A flat part of the curve tells the computer little: every pixel looks like its neighbour.',
    ],
    `EDGES (3 min)
The curve is computed from row 130 of the picture. The dashed lines mark the places where the brightness changes by more than 25 from one pixel to the next: left side of the cup, right side of the cup, handle, leaves, wall.

Ask: "Why does the curve rise and fall slowly inside the cup?" The cup is round, so the light falls on it at different angles. This is a slow change, no edge.

Ask: "What would the curve look like if the cup were white like the wall?" Flat. The computer would have nothing to hold on to. We meet this problem again with stereo.

LINK TO MACHINE LEARNING: "right neighbour minus left neighbour" is a small filter. The first layer of a convolutional network learns filters of this kind by itself.`,
  );
  await fig(s, A + 'C3_part1_topic1_edge.png', 'One row of the picture as a curve: flat on the wall, sudden jumps at the borders of the cup, the handle and the plant', {
    key: 'Flat numbers: nothing to see. **A jump: here one thing ends and another begins.**',
  });
  D.deeper(s, 'C3.G2', 'Gradients and corners');

  s = D.slide(
    'Text left',
    'What the camera gives, what the robot needs',
    [
      'You say to the robot: “Bring me the cup.” It stands at the table and takes a picture.',
      'It needs four answers. **What** is there? How far to the **side**? How far **up**? How far **ahead**?',
      'In lecture A2 the camera reported these numbers: 0.05 m to the right, 0.12 m up, 0.74 m ahead. Today we see where they come from.',
      'Between the two lies robot vision. It keeps what is useful for the next action.',
    ],
    `THE JOB OF TODAY (3 min)
The orange lines show the field of view of the camera. The camera looks a little downwards, by 15 degrees.

The three numbers are the place of the middle of the cup, seen from the camera: right, up, ahead. In the camera frame of A2 they are (0.05, -0.12, 0.74), because y points down.

Ask: "Which of these numbers can be a little wrong without a problem, and which not?" If the name is wrong ("mug" instead of "cup"), little happens. If the distance is wrong by 5 cm, the hand closes in the air or pushes the cup off the table. For robots, the place is often more important than the name.

LINK TO MACHINE LEARNING: end-to-end learning goes directly from pixels to motor commands (D2 and D3). Even there it helps to have a list of numbers that a person can read when something goes wrong.`,
  );
  await fig(s, A + 'C3_part1_opening_scene.jpg', 'A robot with a camera stands at a table with a yellow cup. Orange lines show what the camera sees', {
    key: 'In: 921,600 numbers.  Out: **cup, 0.05 m right, 0.12 m up, 0.74 m ahead.**',
  });

  D.courseMap(
    'C3',
    `WHERE WE ARE (1 min)
C3 is the lecture about vision and about the question where the robot itself is. It uses frames (A2) and sensors (A3).

It is needed for maps and navigation (C4), for grasping (D1), and for every learning robot that has a camera (D2, D3). How networks are trained is the topic of D0.`,
  );

  // ════════════════ C3.1
  D.section('C3.1 Camera model, stereo and depth', 'C3.1');
  s = opener(
    'C3.1',
    'How far away is that?',
    ['A camera makes a room flat. We learn how to get the third dimension back, pixel by pixel.'],
    'About 40 minutes',
    `TRANSITION (1 min)
The animation shows a cloud of points. Each point is one pixel of a normal camera picture, moved out to its distance. From the front it looks like a photo. As soon as it turns, you see that it is a thin shell: the front sides of things.

Ask: "Where was the camera?" Follow the shadows backwards. They all point to one place.`,
  );
  await D.fit(s, G + 'C3_part1_slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a photo of a room turns out to be a cloud of coloured points');

  s = D.slide(
    'Text left',
    'A camera loses the distance',
    [
      'Every pixel looks along one straight line, a **ray**. Everything on this ray lands on the same pixel.',
      'A cup of 12 cm at 0.74 m, or a cup of 24 cm at 1.48 m: in the picture both are 90 pixels high. From this picture alone the computer cannot tell which one it is.',
      'So a pixel tells the robot a **direction**: “somewhere on this line”.',
      'To close its hand around the cup, the robot also needs the distance.',
    ],
    `THE RAY (3 min)
Let the animation run. The cup slides along the ray. Its size changes, its picture does not.

The numbers: height in the picture = 554 x height / distance. 554 x 0.12 / 0.74 = 90 pixels, and 554 x 0.24 / 1.48 = 90 pixels. Where the 554 comes from is on the next slide.

DEMONSTRATION without equipment: every student closes one eye and holds up a thumb, so that it covers the head of the lecturer. "Is my head as big as your thumb?" No, but in your eye it is. Then: "What do you know that the camera does not?" The usual size of a head and of a thumb. A network that guesses depth from one picture uses the same kind of knowledge.

Film makers use this effect to show giants and dwarfs.

The mathematical word for this loss: a projection from three dimensions to two. It has no inverse, only a whole line of possible answers.`,
  );
  await fig(s, G + 'C3_part1_topic1_ray.gif', 'Animation: a cup slides along the viewing cone of a camera and grows, its picture always is 90 pixels high', {
    key: '**A pixel is a direction.** The distance has to come from somewhere else.',
  });

  s = D.slide(
    'Text left',
    'One number describes the lens',
    [
      'Light from the top and the bottom of the cup goes through the lens and falls on the chip. This gives two triangles of the same shape.',
      'The **focal length** f says how strongly the lens enlarges. We measure it in pixels. Our camera has f = 554.',
      'The rule of the triangles: **pixels = f × size / distance**. For the cup: 554 × 0.12 / 0.74 = 90 pixels.',
      'Twice as far away means half as large in the picture.',
    ],
    `FOCAL LENGTH (3 min)
A simple way to remember f in pixels: it is how many pixels wide an object of 1 m appears at a distance of 1 m.

WHERE THE 554 COMES FROM: the picture is 640 pixels wide and the camera sees an angle of 60 degrees. Half of it: 320 pixels and 30 degrees. f = 320 / tan 30 degrees = 554. A camera with a wide view has a small f, a telephoto lens has a large f.

The 90 pixels are for a cup that is seen exactly from the side. Our camera looks down a little and also sees into the cup. We come back to this at the end of the lecture.

The same formula in another order gives the distance: distance = f x size / pixels. It is the most important formula of the exercise.

In the real camera the picture on the chip is upside down. The software turns it.

How f is measured with a checkerboard is the topic of A3.5. The complete model with lens errors is in C3.G1.`,
  );
  await fig(s, A + 'C3_part1_topic1_lens.png', 'Side view: light from a cup of 0.12 m, 0.74 m in front of the lens, falls on 90 pixels of the chip, 554 pixels behind the lens', {
    key: '**f = 554 pixels.** With this number we can calculate in both directions.',
  });
  D.deeper(s, 'C3.G1', 'Lens errors, calibration');

  s = D.slide(
    'Text left',
    'If you know the distance, the way back is easy',
    [
      'The middle of the cup is at column 357, row 150. The middle of the picture is at column 320, row 240. So the cup is 37 pixels to the right and 90 pixels up. This is its direction.',
      'Suppose we know that it is **Z** = 0.74 m ahead. Multiply the pixels by Z and divide by the focal length f. The result **X** is the place to the right in metres: 0.05 m.',
      'In the same way we get the height: 90 × 0.74 / 554 = 0.12 m up.',
    ],
    `BACK TO METRES (4 min)
Calculate on the board: 37 x 0.74 / 554 = 0.049 m. 90 x 0.74 / 554 = 0.120 m.

THE LETTERS: X is the place to the right, Y the place downwards, Z the distance ahead, all in metres and seen from the camera. f is the focal length in pixels. For any pixel: X = (column - 320) x Z / f, Y = (row - 240) x Z / f.

WHERE DOES Z COME FROM? Here we take it as known: 0.74 m is the distance of the middle of the cup. A depth camera sees the front of the cup, about 4 cm nearer. We come back to this at the end of the lecture.

Ask: "And if the same pixel shows something at 1.48 m?" 0.10 m and 0.24 m. The same direction, twice the distance.

SIGNS: in the camera frame of A2, x points right, y points down and z points ahead. So "up" is negative: (0.05, -0.12, 0.74). Forgetting this is a typical mistake: the hand then goes under the table.

A SECOND TYPICAL MISTAKE: Z is the distance along the viewing direction. It is shorter than the ray itself. A depth camera gives Z, a laser scanner gives the length of the ray. At the left or right edge of this picture the difference is 15 percent (1 / cos 30 degrees = 1.155).

THEN the place has to be converted from the camera to the body of the robot, with the frames of A2.

If a picture is made smaller for a network, f and the middle of the picture have to be made smaller too. This is a frequent bug.`,
  );
  D.img(s, A + 'C3_part1_topic1_back.jpg', 5.7, 1.35, 7.03, 3.96, 'The cup in the picture: its middle is 37 pixels to the right and 90 pixels above the middle of the picture');
  D.card(s, 5.7, 5.45, 7.03, 1.15);
  D.eq(s, 'C3_part1_eq_side', 5.85, 5.45, { fs: 21, w: 6.7, h: 1.15 });
  D.deeper(s, 'C3.G1', 'The complete formulas');

  s = D.slide(
    'Text top',
    'Five ways to find the distance',
    ['Each method adds **one thing that we know in advance**. If this knowledge is wrong, the distance is wrong, and the picture gives no warning.'],
    `OVERVIEW (3 min)
Read the second column aloud: this is the list of assumptions.

Two cameras: we know the distance between the lenses.
Floor: the object stands on the floor, the floor is flat, and we know the height of the camera.
Known size: somebody measured the object with a ruler. In the exercise you will type the wrong size, and the robot will stop in the wrong place.
Trained network: it has seen many rooms, and this scene is similar.
Movement: the same as two cameras, but one after the other. The world must stand still in the meantime.

There are also sensors that send out light and measure the time (A3). They do not need any of this, but they cost more and have their own weak points.

Ask: "Which ones do you use yourself when you close one eye?" All except the first. Demonstration: hold both arms out to the sides, close one eye, and bring the tips of your two index fingers together at arm's length, away from the face. Use fingers, no pencils.`,
  );
  D.table(
    s,
    [
      ['Method', 'What we must know in advance', 'When it goes wrong', 'Topic'],
      ['**Two cameras**', 'The distance between the lenses', 'White walls, repeated patterns', 'C3.1'],
      ['**The floor**', 'Height of the camera, flat floor', 'Stairs, objects on a table', 'C3.1'],
      ['**Known size**', 'The real size of the object', 'Wrong size typed in, half hidden', 'C3.6'],
      ['**Movement**', 'How far the camera moved', 'Other things move too', 'C3.7'],
      ['**Trained network**', 'The scene is like the training pictures', 'Unusual views, new objects', 'C3.1, C3.5'],
    ],
    { x: 0.6, y: 2.2, w: 12.13, colW: [2.5, 4.3, 3.9, 1.43], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '**A camera measures directions. The distance needs extra knowledge.**', { x: 0.6, y: 6.1, w: 12.1, h: 0.4, fontSize: 19 });

  s = D.slide(
    'Text left',
    'The floor is a ruler',
    [
      'The robot drives through the room. Its camera is 0.62 m above the floor and looks straight ahead. It sees a box that stands on the floor.',
      'Follow the ray to the foot of the box. It ends where it meets the floor, so the distance is fixed.',
      'The lower the foot is in the picture, the nearer is the box. Count the pixels between the **horizon** (the height of the camera) and the foot, and divide.',
    ],
    `GROUND PLANE (3 min)
THE ANIMATION starts at the example: row 360, 2.86 m. The height is drawn larger than the distance, so that you can see the angle.

The camera looks horizontally here. Then the horizon is the middle row, row 240. If the camera is tilted, the horizon moves, and the formula gets one more angle.

WORKED EXAMPLE: h = 0.62 m, f = 554 pixels, h x f = 343. The foot is in row 360, that is 120 pixels under the horizon: 343 / 120 = 2.86 m.

It is the formula of the lens again: the known size is now the height of the camera.

DEMONSTRATION: hold a pen horizontally at eye level and look at the feet of the students in the first and in the last row. The last row is almost at the horizon.

Ask: "Does this work for the cup?" No, it stands on the table. The program would think that it stands on the floor, far behind the table. It also fails for a person on a ladder, a bird and a hole.`,
  );
  await fig(s, G + 'C3_part1_slide08_topic1_floor.gif', 'Animation: the ray from a camera hits the floor nearer and farther, a small picture shows the row and the distance', {});
  formula(s, 'C3_part1_eq_floor', ['**h** height of the camera', '**f** focal length in pixels', 'Row 360: 0.62 × 554 / 120 = **2.86 m**'], 5.7, 5.15, 7.03, 1.45, { fs: 17, split: 4.1, size: 15 });

  s = D.slide(
    'Text left',
    'Far away the ruler gets coarse',
    [
      'Go one row up in the picture. How much farther away is the floor there?',
      'At 2.9 m one row is worth 2.4 cm. At 4.9 m it is already worth 7 cm.',
      'The robot brakes, and its camera nods by one degree. That moves the picture by 10 rows. A box at 4.9 m now seems to be at 4.3 m or at 5.7 m.',
      'So robots measure their tilt with an **inertial sensor** (A3) and correct the picture.',
    ],
    `LIMITS OF THE RULER (3 min)
Row 360, 120 pixels under the horizon: 343 / 120 = 2.86 m; one row higher 343 / 119 = 2.89 m. One row is worth 2.4 cm.
Row 310, 70 pixels under the horizon: 4.91 m. One row is worth 7 cm.

THE NOD: one degree is about 10 pixels (554 x tan 1 degree = 9.7). 343 / 80 = 4.3 m, or 343 / 60 = 5.7 m.

Ask: "What helps?" A higher camera, more pixels, the tilt from the inertial sensor, or waiting until the robot stands still.

The same growth of the error with the distance comes back with stereo (C3.G5) and with markers (C3.6).`,
  );
  await fig(s, G + 'C3_part1_slide08_topic1_floor.gif', 'The same animation of the ray and the floor as on the slide before', {});
  big(s, 5.7, 5.2, 2.25, '2.4 cm', 'one row at 2.9 m', X.S, 1.35);
  big(s, 8.09, 5.2, 2.25, '7 cm', 'one row at 4.9 m', X.A, 1.35);
  big(s, 10.48, 5.2, 2.25, '10 rows', 'a nod of one degree', X.INK, 1.35);

  s = D.slide(
    'Text left',
    'Two cameras search along one line',
    [
      'Two cameras stand side by side, 12 cm apart. This is called **stereo**. The cup appears at another column in the right picture. This shift tells the distance.',
      'But which pixel on the right belongs to which pixel on the left?',
      'Both cameras look in the same direction, with the same focal length and with their rows aligned. So both pixels lie **in the same row**. The computer takes a small window from the left picture and moves it along this row in the right picture. At every step it compares the numbers.',
    ],
    `STEREO MATCHING (4 min)
A3 showed that near things shift more than far things. It did not say how the computer finds the same point again. That is the hard part.

Let the animation run once without a comment. Then ask: "Where does the orange curve get small, and why?" At a shift of 91 pixels both windows show the same edge of the cup.

The curves are computed from the two pictures above, with a little noise. The window has 13 x 13 pixels. The curve is the average difference of the brightness.

Ask: "Why only along one row?" Three things are needed: the cameras stand side by side and look in the same direction, both have the same focal length in pixels, and the rows of both pictures lie on one line. "Parallel" alone is not enough: with two different focal lengths the same point lies in two different rows. A real pair never fits perfectly; calibration (C3.G1) corrects the pictures first.`,
  );
  await fig(s, G + 'C3_part1_topic1_search.gif', 'Animation: a window moves along one row of the right picture. For the edge of the cup the difference has one clear minimum at 91 pixels, for the white wall the curve is flat', {
    key: 'Low curve: the two windows look **the same**.',
  });

  s = D.slide(
    'Text left',
    'One best place, or none',
    [
      '[[a|Edge of the cup:]] the curve has one deep valley at a shift of 91 pixels. That gives 0.73 m. The true distance of this point is 0.72 m.',
      '[[s|White wall:]] the curve is flat. Every shift fits. The program still takes the smallest value: a shift of 8, while 22 would be right.',
      'So stereo needs places where the numbers change. A smooth white wall gives it nothing to compare.',
    ],
    `VALLEY OR NO VALLEY (3 min)
Check the example with the class: 554 x 0.12 / 91 = 0.73 m. Z is the distance ahead, f the focal length in pixels, b the distance between the lenses (the baseline), d the shift (the disparity). It is the lens formula again; the known size is now the distance between the two cameras.

THE POINT is at the left side of the cup, on its surface: 0.725 m ahead. The middle of the cup is at 0.74 m. The result, 0.731 m, is 6 mm too far. The shift is counted in whole pixels, and one pixel is worth 8 mm here.

WHITE WALL: the best shift is only noise. The true value is 21.7 pixels, which means 3.06 m. The program would say 554 x 0.12 / 8 = 8.3 m.

Ask: "What would the curve look like for a fence or a tiled wall?" Several valleys of the same depth. The program picks one of them, and the wall jumps towards the robot.

LINK TO MACHINE LEARNING: modern stereo networks compute this kind of curve for every pixel and let the network decide which valley is right, with the help of the neighbours (C3.G5).`,
  );
  await fig(s, G + 'C3_part1_topic1_search.gif', 'The same animation: one clear valley for the cup, a flat curve for the white wall', {});
  formula(s, 'C3_part1_eq_st', ['**Z** distance ahead, **f** focal length', '**b** distance of the lenses, **d** shift'], 5.7, 5.42, 7.03, 1.18, { fs: 17, split: 4.7, size: 15 });
  D.deeper(s, 'C3.G5', 'Error and matching');

  s = D.slide(
    'Text left',
    'Where stereo finds no answer',
    [
      'We gave two pictures of the whole room to a classical stereo program. Red is near, blue is far, dark means **no answer**.',
      'It finds the paintings, the edges and the pattern of the floor. It loses the white walls and the smooth sides of the boxes.',
      'More than half of the picture has no answer. And of the answers it gives, only **six out of ten** are right to within one pixel.',
    ],
    `HOW GOOD IS IT? (3 min)
Measured on our own simulated pair of pictures: 960 x 600 pixels, f = 643 pixels, lenses 12 cm apart, a little noise. Program: semi-global matching from OpenCV.
42 percent of the pixels get an answer. 61 percent of these are right to within 1 pixel. Together: a quarter of the picture is good.

The program compares a search from left to right with one from right to left. If they disagree, it gives no answer.

Our room is a hard case on purpose: painted walls without any texture. In a real room there are shadows and stains.

Ask: "What is better for a robot, no answer or a wrong answer?" No answer. A hole can be treated as "unknown, drive carefully". A wrong answer makes the robot brake for something that is not there, or drive into something that is.

Two ways out: depth cameras for indoors project their own pattern of dots on the wall (A3), and neural networks fill the holes with what they have learned about rooms.`,
  );
  await D.fit(s, A + 'C3_part1_slide10_topic1_st_d.jpg', 5.7, 1.35, 7.03, 3.8, 'Depth picture from stereo with large dark areas on the walls and boxes where no answer was found', { align: 'left' });
  big(s, 5.7, 5.3, 2.25, '42%', 'of the pixels get an answer', X.S, 1.3);
  big(s, 8.09, 5.3, 2.25, '61%', 'of the answers are right', X.OK, 1.3);
  big(s, 10.48, 5.3, 2.25, '25%', 'of the picture is usable', X.A, 1.3);
  src(s, `Method: ${cites('hirschmuller2008', 'opencv')}. Own calculation on simulated pictures.`, 5.7, 6.68, 7.03);

  s = D.slide(
    'Title only',
    'Every pixel becomes a point',
    null,
    `POINT CLOUDS (3 min)
Left: colour. Middle: depth, red is near, blue is far. Right: both together, seen from another place. The orange pyramid is the camera.

It is the calculation "pixels times distance divided by f", 172,800 times (480 x 360 pixels). C3.G1 shows it in five lines of code.

Ask: "Why does the robot need more than one view?" Look at the right picture: the back of the chair does not exist, and behind it there is a shadow without points.

DATA: a depth camera with 640 x 480 pixels and 30 pictures per second gives 9 million points per second. The first step is usually to throw most of them away, for example to keep one point per small cube of 1 or 2 cm (a voxel filter).`,
  );
  for (const [i, f, t, a] of [
    [0, 'C3_part1_slide03_opening_rgb.jpg', 'Colour', 'Colour picture of the room'],
    [1, 'C3_part1_slide11_topic1_dep.jpg', 'Depth: red is near, blue is far', 'Depth picture of the same room'],
    [2, 'C3_part1_slide11_topic1_cloud.jpg', 'Points in space, seen from the side', 'Point cloud of the room seen from the side with the camera as an orange pyramid'],
  ]) {
    const x = 0.6 + i * 4.12;
    await D.fit(s, A + f, x, 1.35, 3.89, 2.92, a);
    D.txt(s, t, { x, y: 4.38, w: 3.89, h: 0.34, fontSize: 16, bold: true, align: 'center' });
  }
  D.txt(
    s,
    [
      'If the distance is known for **every** pixel, the way back works for all of them. Each pixel becomes a point in space. All points together are a **point cloud**.',
      'The cloud shows only what the camera saw. Behind the chair there are no points, although there may be something.',
    ],
    { x: 0.6, y: 5.05, w: 12.13, h: 1.5, fontSize: 19, paraSpaceAfter: 9 },
  );
  D.deeper(s, 'C3.G1', 'The code');

  s = D.slide(
    'Text left',
    'What a robot does with a point cloud',
    [
      '**Obstacles:** every point that is higher than the floor and lower than the robot.',
      '**The table:** the largest flat surface above the floor.',
      '**Things to grasp:** the points that stand on the table. One of these groups is our cup.',
      '**Unknown:** the shadow behind the chair. Good software marks it as unknown and looks again from another side.',
    ],
    `USE (2 min)
Go through the four lines and let the students point at the places in the picture.

Ask: "The hand has to go behind the chair. What should the robot do first?" Look from another side. "No points" does not mean "nothing there".

Finding the largest flat surface is done with the vote that we meet in C3.7 (RANSAC). Grasping from a point cloud is the topic of D1.

LINK TO MACHINE LEARNING: networks can read point clouds directly. A point cloud has no fixed order and no grid, so ordinary convolutions do not fit. PointNet (2017) was a simple early answer.`,
  );
  await D.fit(s, A + 'C3_part1_slide11_topic1_cloud.jpg', 5.7, 1.35, 7.03, 4.75, 'Point cloud of the room: coloured points on the front sides of things, empty shadows behind them');
  D.txt(s, 'No points can mean: **not seen**.', { x: 5.7, y: 6.2, w: 7.03, h: 0.42, fontSize: 18, align: 'center' });
  src(s, `Networks on points: ${cites('qi2017')}`, 0.6, 6.68, 5);

  s = D.slide(
    'Text right',
    'How far is it, with one eye closed?',
    [
      'With one eye closed you still know that the shelf is behind the violet box. You use hints that you have learned:',
      '**1** What covers something else is nearer.',
      '**2** On the floor, higher in the picture means farther away.',
      '**3** A chair has a usual size. This one looks small, so it is far away.',
      '**4** The lines of the room run together in the distance.',
      '**5** The pattern of the floor gets finer.',
      'A **neural network** is a program that learns from examples (D0). It can learn the same hints from millions of pictures.',
    ],
    `HINTS (2 min)
Show the picture and let the students find the hints before you read them.

Ask: "Which of these hints fails for the cup on the table?" Number 2: the cup does not stand on the floor.

Painters use all five hints to make a flat canvas look deep.`,
  );
  {
    const f = await D.fit(s, A + 'C3_part1_slide03_opening_rgb.jpg', 0.6, 1.35, 7.0, 5.25, 'Room with numbered hints for distance');
    [
      [0.79, 0.43, '1'],
      [0.33, 0.74, '2'],
      [0.055, 0.3, '3'],
      [0.045, 0.6, '4'],
      [0.12, 0.93, '5'],
    ].forEach((q) => D.dot(s, f.x + q[0] * f.w - 0.2, f.y + q[1] * f.h - 0.2, 0.4, X.A, q[2], { fs: 16, line: X.W }));
  }

  s = D.slide(
    'Text left',
    'A network can guess the depth, but the scale is open',
    [
      'A small table near the camera, or one twice as large and twice as far away: both give the same picture. So many networks give only **relative** depth: what is nearer, what is farther.',
      'Other networks promise metres. They rely on the usual size of things.',
      'One known distance is enough to check them: a marker, the height of the camera, or one laser point.',
      'For the hand that grasps the cup, measure before you trust the metres.',
    ],
    `DEPTH FROM ONE PICTURE (3 min)
This is the ray from the beginning of the topic again: a photo of a doll's house and a photo of a real house can be identical.

How do you get metres from relative depth? Most of these networks leave two numbers open: a scale and a shift (C3.G10). To find both, you need at least two known distances, and they must be different. One known distance can check a result in metres. It gives the scale only if the shift is already known.

Open models in December 2026: for example Depth Anything 3, in versions for relative depth and for metres. The result is a complete depth picture, also on white walls. Where stereo leaves a hole, the network fills in what is usual.

Where it fails: a big poster of a landscape. The network sees a deep valley, but it is a wall.`,
  );
  await fig(s, A + 'C3_part1_topic1_scale.png', 'Side view: a small table with a cup near the camera and a table twice as large, twice as far away, cover the same angle', {
    key: 'Shape: often good. **Metres: check them with one real measurement.**',
    src: `Models: ${cites('lin2025', 'ranftl2022', 'bochkovskii2025')}`,
  });
  D.deeper(s, 'C3.G10', 'Relative and metric depth');

  // ════════════════ C3.6
  D.section('C3.6 Fiducial markers', 'C3.6');
  s = opener(
    'C3.6',
    'What can a printed square tell a robot?',
    ['Which number it carries, how far away it is, and how it is turned.'],
    'About 30 minutes',
    `TRANSITION (1 min)
The three arrows are computed from the picture: red is the x axis of the marker, green the y axis, blue points out of the paper. For every picture of this animation a program found the four corners and calculated the direction.

Ask: "Where have you seen such squares?" Warehouses, drone landing pads, laboratory videos of robots, games with augmented reality.`,
  );
  await D.fit(s, G + 'C3_part1_slide13_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a square marker turns, three coloured arrows computed from the picture turn with it');

  s = D.slide(
    'Text left',
    'Why robots use markers',
    [
      'Our robot has carried cups all day. Now it must find its charging station and stop in front of it to the centimetre.',
      'A **marker** is a printed square made for machines: strong contrast, straight edges, and a number inside.',
      'Its **size is known**. This ends the ray, so one ordinary camera is enough.',
      'Finding it needs no neural network. But somebody has to put it on the wall and keep it clean.',
    ],
    `WHY MARKERS (2 min)
Compare with the cup: cups have many shapes and colours, and the robot does not know the size of this one. For a marker we decide the shape, the colours and the size ourselves.

A NAME: such marks are called fiducials, from the Latin word for trust.

Ask: "Why not use a QR code?" A QR code stores a text, so its fields are small, and it must be large in the picture. A robot marker stores only a number. Its fields are big and can be read from farther away.`,
  );
  {
    const L = [
      ['Warehouse', 'Markers on the floor tell the robot its place', X.S, md.MdWarehouse],
      ['Docking', 'The last half metre to the charger', X.P, md.MdElectricBolt],
      ['Drone landing', 'A small marker inside a big one: for far and for near', X.A, md.MdFlight],
      ['Laboratory', 'A true position to compare other methods with', X.T, md.MdScience],
    ];
    for (const [i, r] of L.entries()) {
      const y = 1.35 + i * 1.32;
      D.card(s, 5.7, y, 7.03, 1.2);
      D.dot(s, 5.9, y + 0.22, 0.76, r[2], '');
      await D.icon(s, r[3], 6.03, y + 0.35, 0.5, r[2] === X.P ? '17212B' : 'FFFFFF', r[0]);
      D.txt(s, ['**' + r[0] + '**', r[1]], { x: 6.95, y, w: 5.6, h: 1.2, fontSize: 17, valign: 'middle', paraSpaceAfter: 2 });
    }
  }
  src(s, `Warehouse robots: ${cites('amazon_robots')}`, 5.7, 6.66, 7.03);

  s = D.slide(
    'Title only',
    'Five steps from a picture to a number',
    null,
    `HOW THE DETECTOR WORKS (3 min)
The pictures are real results of a marker detector on our simulated room.

1. Grey: colour is not needed.
2. Black and white: a pixel becomes black if it is darker than its neighbourhood. The word neighbourhood is important. With one single limit for the whole picture, a bright window spoils everything. In the exercise you will see this happen.
3. Outlines: follow all edges and keep only shapes with four straight sides. The plant and the shelf drop out.
4. Corners: find the four corners to a fraction of a pixel. The accuracy of the result depends on this step.
5. Bits: remove the perspective, look at the middle of each field, read black or white.

Ask: "The paintings also contain dark rectangles. Why are they not detected as markers?" Their fields do not give an allowed pattern.`,
  );
  await D.fit(s, A + 'C3_part1_slide15_topic6_pipe.png', 0.6, 1.35, 12.13, 2.33, 'Five pictures: grey, black and white, outlines, four corners, grid of bits');
  [
    ['1  Grey', 'Colour is not needed'],
    ['2  Black or white', 'Darker than its neighbourhood? Then black'],
    ['3  Outlines', 'Keep the shapes with four straight sides'],
    ['4  Corners', 'Find them to a fraction of a pixel'],
    ['5  Bits', 'Compare the pattern with a list: it is number 7'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 2.453;
    D.card(s, x, 3.85, 2.31, 1.45);
    D.txt(s, r[0], { x: x + 0.15, y: 3.95, w: 2.05, h: 0.38, fontSize: 17.5, bold: true, color: X.S });
    D.txt(s, r[1], { x: x + 0.15, y: 4.37, w: 2.05, h: 0.9, fontSize: 15.5 });
  });
  D.txt(s, 'Each step is ordinary code that you can read. In the exercise it is about 70 lines of Python.', { x: 0.6, y: 5.65, w: 12.13, h: 0.5, fontSize: 19 });
  src(s, `Methods: ${cites('garridojurado2014', 'olson2011', 'opencv_aruco')}`);

  s = D.slide(
    'Text left',
    'The number checks itself',
    [
      'Inside the black border there are 4 × 4 fields. Black is 0, white is 1. That makes 16 **bits**, and 65,536 possible patterns.',
      'Only **50** of them are allowed. They were chosen so that they differ in many fields, also when the marker is turned.',
      'If dirt changes one field, the pattern is no longer in the list. The program can still find the nearest allowed pattern, or refuse.',
      'So a painting on the wall is rarely taken for a marker.',
    ],
    `SELF-CHECK (2 min)
2 to the power of 16 = 65,536. The family on the slide is called DICT_4X4_50 in OpenCV: 4 x 4 fields, 50 numbers.

It is the same idea as in a radio message or on a CD: extra patterns that are not allowed show that something went wrong.

Ask: "Why not allow all 65,536 numbers?" Then every dirty field would give another valid number, and every dark rectangle would be a marker. Fewer numbers are safer. If you need only two markers, take a family with few numbers.

The program looks for the border of the black square. If a finger or a cable crosses this border, it usually finds no square: with the detector of OpenCV and 50 markers we got 0 of 50 with a finger and 1 of 50 with a thin cable. A hidden corner is more dangerous. 38 of 50 markers were still found, but this corner was typically 16 pixels beside its place (marker of 120 pixels), so the pose is wrong too. In the exercise, our own small detector still reads a marker for a short time when the edge of the picture cuts it off. Its measured height is then too small, so the calculated distance is too large.`,
  );
  {
    const M = [
      [1, 1, 0, 0],
      [0, 1, 0, 0],
      [1, 1, 1, 1],
      [0, 0, 1, 0],
    ];
    const k = 0.72,
      x0 = 6.1,
      y0 = 1.55;
    D.card(s, x0 - 0.25, y0 - 0.25, 6 * k + 0.5, 6 * k + 0.5, { fill: 'FFFFFF', line: X.G });
    s.addShape(D.pres.ShapeType.rect, { x: x0, y: y0, w: 6 * k, h: 6 * k, fill: { color: '111111' }, line: { type: 'none' }, objectName: 'Black border' });
    for (let r = 0; r < 6; r++)
      for (let c = 0; c < 6; c++) {
        if (r < 1 || r > 4 || c < 1 || c > 4) continue;
        const v = M[r - 1][c - 1];
        s.addText(String(v), {
          shape: D.pres.ShapeType.rect, x: x0 + c * k, y: y0 + r * k, w: k, h: k, fill: { color: v ? 'FFFFFF' : '111111' }, line: { color: X.A, width: 1.25 },
          color: v ? X.INK : 'FFFFFF', fontSize: 22, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: `Field ${r} ${c}`,
        });
      }
    big(s, 10.85, 1.35, 1.88, '7', 'the number of this marker', X.S, 1.45);
    big(s, 10.85, 2.95, 1.88, '16', 'fields to read', X.INK, 1.45);
    big(s, 10.85, 4.55, 1.88, '50', 'allowed patterns', X.A, 1.45);
  }

  s = D.slide(
    'Text left',
    'A known size is a ruler',
    [
      'We turn the formula of the lens around. Now the size is known, and the distance is the result.',
      'Our marker is 0.16 m wide and high. If it is 89 pixels high in the picture, it is 1 m away. If it is 44 pixels high, it is about 2 m away.',
      'Two numbers have to be right: the focal length f and the size.',
      'Type 0.32 instead of 0.16, and every distance is twice as large. The program runs on without any message.',
    ],
    `KNOWN SIZE (3 min)
This is the formula that the exercise uses: forward = F x TAG / height.

Calculate the right picture together: 554 x 0.16 / 44 = 2.01 m. The true distance is 2.00 m; the height is 44.3 pixels, and we rounded.

Ask: "f is typed in as 400 instead of 554. What does the robot think?" 400 / 554 = 0.72: everything seems nearer than it is, 0.72 m instead of 1 m. So it stops too early. This is experiment 1 of the exercise.

Ask: "Could we do the same with the cup?" Yes, if we know that it is 12 cm high and see it completely. We try it at the end of the lecture.`,
  );
  await fig(s, A + 'C3_part1_topic6_known.png', 'Two camera pictures of the same marker: 89 pixels high at 1 metre, 44 pixels high at 2 metres', {});
  formula(s, 'C3_part1_eq_size', ['**f** focal length in pixels: 554', '**size** real size in metres: 0.16', '**pixels** height in the picture'], 5.7, 4.75, 7.03, 1.6, { fs: 24, split: 3.6, size: 16 });

  s = D.slide(
    'Text left',
    'Four corners, six numbers',
    [
      'Each corner gives two numbers: its column and its row. Four corners give **eight numbers**.',
      'We look for **six**: three for the place (ahead, sideways, up) and three for the direction (three angles). Place and direction together are called the **pose** (A2).',
      'The question for the computer: where must a square of 16 cm be, so that the camera sees its corners exactly here?',
      'This is the **perspective-n-point** problem, PnP. The n stands for the number of points.',
    ],
    `POSE FROM FOUR POINTS (3 min)
The animation: on the left the picture of the camera, on the right the calculated place and angle. The noise in the picture is simulated.
Measured over this animation (marker 1.1 to 1.8 m away): average error of the place 5 mm, largest 18 mm. Average error of the angle 2 degrees, largest 13 degrees.

Ask: "Why are three corners not enough?" Three corners give six numbers for six unknowns. But the equations are not linear, and up to four different solutions fit. The fourth corner decides.

DEMONSTRATION: hold a sheet of paper with a square. Move it back, tilt it, turn it. Let the class say which side gets shorter.`,
  );
  await fig(s, G + 'C3_part1_slide16_topic6_pnp.gif', 'Animation: a marker moves in front of a camera, its place and angle are calculated from the four corners', {});
  big(s, 5.7, 4.75, 2.25, '5 mm', 'average error of the place', X.OK, 1.35);
  big(s, 8.09, 4.75, 2.25, '2°', 'average error of the angle', X.OK, 1.35);
  big(s, 10.48, 4.75, 2.25, '13°', 'largest error of the angle', X.A, 1.35);
  D.txt(s, 'Simulated camera, marker 1.1 to 1.8 m away, a little noise.', { x: 5.7, y: 6.2, w: 7.03, h: 0.3, fontSize: 14, color: X.G });
  D.deeper(s, 'C3.G6', 'Pose from points, code');

  s = D.slide(
    'Text left',
    'Guess, compare, move',
    [
      'How does the computer solve this puzzle? It starts with a rough guess of the pose.',
      'It calculates where the corners **would** appear in the picture and compares them with the corners it sees.',
      'Then it moves the guess a little, so that the difference gets smaller. After a few rounds the two squares lie on each other.',
      'The difference that is left, in pixels, is called the **reprojection error**.',
    ],
    `THE LOOP (3 min)
The animation is computed: ten guesses. The corners are off by 91 pixels at first, then 23, 9, 3, and after seven guesses by less than half a pixel. The guess of the distance goes from 0.95 m to the true 0.60 m.

LINK TO MACHINE LEARNING: training a network is the same loop. Guess, compare with the truth, move the numbers a little. Here there are six numbers to move, in a network millions.

A good first guess matters. With a bad one the loop can end in a wrong pose that fits almost as well. We meet this problem again two slides later.

The same loop builds maps from many pictures (C4). There it is called bundle adjustment.`,
  );
  await fig(s, G + 'C3_part1_topic6_poses.gif', 'Animation: the projected square of a guess moves in ten steps onto the four corners seen in the picture, the error falls from 91 pixels to zero', {
    key: 'Ten guesses: from **91 pixels** off to almost zero.',
  });

  s = D.slide(
    'Text left',
    'The longer edge is nearer',
    [
      'Is the marker turned? Compare its left and its right edge.',
      'Both edges are 16 cm long. The left one is 193 pixels high, the right one 164. So the left edge is nearer: 0.46 m against 0.54 m.',
      'The difference of 8 cm over a width of 16 cm means that the marker is turned by **30 degrees**.',
      'This works for a camera that looks level and a marker that hangs upright. In the exercise the robot uses it to arrive straight in front of its charging station.',
    ],
    `THE ANGLE FROM TWO EDGES (3 min)
Calculate: 554 x 0.16 / 193 = 0.46 m, 554 x 0.16 / 164 = 0.54 m. The difference is 0.08 m, half of 0.16 m. The angle whose sine is one half is 30 degrees. On a calculator: the inverse sine (arcsin or asin) of 0.5.

THE CONDITION: camera level, marker upright, turned only to the left or right. If the marker leans forwards or backwards, its left and right edges stay equally long, and this rule does not notice it. The general method with all four corners does (slide "Four corners, six numbers").

This is the function where_is() of the exercise: angle = asin((left_edge - right_edge) / TAG). In this formula the sign tells the direction: here it is negative, because the left edge is nearer.

Ask: "Why does this get difficult from far away?" At 0.5 m the edges differ by 29 pixels. At 4 m the marker is only 22 pixels high, and the edges differ by less than half a pixel. The next slides show the consequence.`,
  );
  await fig(s, A + 'C3_part1_topic6_edges.png', 'Left: a turned marker seen from above, its left edge is 0.46 metres away and its right edge 0.54. Right: in the picture the left edge is 193 pixels high and the right edge 164', {
    key: 'Longer edge: **nearer**. Same length: not turned to the left or right.',
  });

  s = D.slide(
    'Text left',
    'How exact is a marker?',
    [
      'We tested it: a marker of 16 cm, 60 simulated pictures for each distance.',
      'Near the camera the error is a few millimetres. At 5 m it is typically **12 cm**. The marker is then only 18 pixels wide, and a small error of one corner changes the result a lot.',
      'Sideways the typical error is below 1 cm, even at 5 m. A camera is good at directions.',
      'Our rule for the distance: keep the marker larger than **30 pixels**.',
    ],
    `ACCURACY (3 min)
Simulated pictures: camera 640 x 480 with 60 degrees, a little blur and noise, random turn up to 29 degrees. "Typical" means here: half of the pictures are better, half are worse (the median). Of the 600 markers one was not found; it is left out.

A TYPICAL ERROR IS NO LIMIT. At 5 m 9 of 10 pictures are better than 17 cm for the distance and 1.9 cm sideways. In 23 of the 60 pictures the error to the side was larger than 1 cm.

At 1 m the marker is 89 pixels wide, at 5 m only 18. A quarter of a pixel is 0.3 percent in the first case and 1.4 percent in the second.

The 30 pixels are read from our curve; at this size the typical error is 4.7 cm. Real cameras are usually a little worse than simulated ones.

Ask: "You need the distance at 10 m. What can you do?" A bigger marker, a lens with a longer focal length, more pixels, or several markers far apart from each other.`,
  );
  {
    const a = P2.acc;
    lines(
      s,
      a.map((r) => r[0]),
      [
        ['Distance', a.map((r) => r[3]), 'a'],
        ['Sideways', a.map((r) => r[4]), 's'],
      ],
      5.7, 1.3, 7.03, 3.75,
      { title: 'Error in cm: half of the pictures are better', xt: 'Distance to the marker (m)', xu: 1, xf: '0', x0: 0, x1: 5, lo: 0, hi: 15, unit: 5, alt: 'Line chart: the typical error of the distance grows from 0 to 12 cm at 5 m, the typical sideways error stays below 1 cm' },
    );
  }
  D.table(
    s,
    [
      ['Distance', '1 m', '2 m', '3 m', '5 m'],
      ['Width in pixels', '89', '44', '30', '18'],
      ['Typical error', '0.2 cm', '1.5 cm', '4.7 cm', '12 cm'],
    ],
    { x: 5.7, y: 5.2, w: 7.03, colW: [2.23, 1.2, 1.2, 1.2, 1.2], fs: 16, rowH: [0.45, 0.45, 0.45] },
  );

  s = D.slide(
    'Text left',
    'Far away the angle flips',
    [
      'Turn a square 25 degrees to the left, or 25 degrees to the right. At 0.5 m the two pictures are clearly different: a corner moves by up to 16 pixels.',
      'At 4 m it moves by only **0.25 pixels**. The noise of the camera decides which answer comes out.',
      'So the angle jumps between two values, from picture to picture. A robot that follows it swings left and right.',
      '**What helps:** use the angle only when the marker is near, and refuse an angle that jumps.',
    ],
    `TWO ANSWERS (3 min)
The drawing is computed: a square of 16 cm, turned by +25 and -25 degrees around the vertical axis. At 0.5 m the corners lie up to 16 pixels apart, at 4 m up to 0.25 pixels. Both are drawn at the same size.

DO NOT TAKE THE AVERAGE of the two answers: the average of +25 and -25 degrees is 0 degrees, and this is wrong for both. First decide for one answer, then smooth.

In our test the angle was good up to 2 m (9 of 10 pictures better than 4 degrees). At 3 m one picture in ten was wrong by more than 30 degrees. Rule from this test: for the angle, keep the marker larger than 45 pixels.

DEMONSTRATION: the Necker cube. Draw a cube with twelve lines on the board, without perspective. Look at it for a while. It turns inside out. The brain has the same two solutions and jumps between them.

Other help: take the answer that fits the last pictures or the wheels, or use two markers at some distance from each other. C3.G6 shows both answers as two valleys of the error.`,
  );
  await fig(s, A + 'C3_part1_slide19_topic6_flip.png', 'Two squares turned to the left and to the right: clearly different at 0.5 m, almost the same at 4 m', { cap: 'Orange: turned 25° to one side. Teal: 25° to the other side.' });
  big(s, 5.7, 4.85, 3.4, '16 pixels', 'difference at 0.5 m: easy to decide', X.OK, 1.45);
  big(s, 9.33, 4.85, 3.4, '0.25 pixels', 'difference at 4 m: the noise decides', X.A, 1.45);
  D.deeper(s, 'C3.G6', 'Why there are two answers');

  s = D.slide(
    'Title only',
    'Choose, print and place it well',
    null,
    `PRACTICE (4 min)
FAMILIES: ArUco markers are part of OpenCV. AprilTag (University of Michigan) is common in robotics. Both work in the same way.

SIZE: in the AprilTag 3 documentation the size is the edge between the white and the black border. In some new families the black border is not the outermost ring. Measure the wrong edge and all distances are wrong by the same factor. Experiment 4 of the exercise shows it.

THE RULE OF 30 PIXELS as a calculation: size = pixels x distance / f. For 5 m: 30 x 5 / 554 = 0.271 m. For the angle, 45 pixels: 0.406 m. A needed size is rounded up: 28 cm and 41 cm.

PLACEMENT, a problem for the class (2 minutes in pairs): "A mail robot must dock at a table with legs. Where do you put the marker?" Good answers: low enough that the camera sees it when the robot has docked, on something stiff, not behind glass, not on a door that opens. A frequent mistake: from near, the marker leaves the picture.

PRINTING: matt paper, because glossy paper reflects a lamp. White border around it, at least as wide as one field.

Ask: "What if somebody copies the marker and sticks it on another wall?" The robot follows it. Markers are no protection against attacks.`,
  );
  D.table(
    s,
    [
      ['Question', 'Good answer', 'Why'],
      ['**How big?**', '30 pixels in the picture, 45 for the angle', 'Our test. At 5 m: 28 cm and 41 cm'],
      ['**Which size do I type in?**', 'The black edge, measured with a ruler', 'Printers change the size'],
      ['**Which paper?**', 'Matt, on a flat board, with a white border', 'Reflections and bent corners'],
      ['**Where?**', 'Where the camera still sees it at the end', 'From near, it leaves the picture'],
      ['**One or two?**', 'Two, far apart, if the angle is important', 'A long line is easier to measure'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.9, 5.0, 4.23], fs: 17, rowH: [0.48, 0.72, 0.8, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'Common families: **ArUco** (in OpenCV) and **AprilTag**. Take one with few numbers.', { x: 0.6, y: 5.9, w: 12.13, h: 0.45, fontSize: 18 });
  src(s, `Families and definition of the size: ${cites('opencv_aruco', 'apriltag_github', 'krogius2019', 'wang2016')}`);
};
