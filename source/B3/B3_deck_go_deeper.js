// Lecture B3, Go deeper slides B3.G1 to B3.G24. Loaded by B3_deck.js.
module.exports = async (H) => {
  const { D, pres, X, A, G, S, W, src, cap, N, R, mean, AMB, key, secs } = H;
  let s;
  // symbols of a formula, on the left below the text
  const pic = async (s, f, alt, k, t) => H.fig(s, A + f, alt, { key: k, src: t });

  D.deepOpener(
    [
      ['B3.G1', 'All states of a contact'], ['B3.G2', 'A contact in formulas'], ['B3.G3', 'How far does a sticking thing jump?'], ['B3.G4', 'The dragged pin cuts the curve'],
      ['B3.G5', 'How exact is a touch?'], ['B3.G6', 'The limit surface'], ['B3.G7', 'How fast does a pushed block turn?'], ['B3.G8', 'Why the votes are right'],
      ['B3.G9', 'How tight a curve can two fingers push?'], ['B3.G10', 'The slipping ring in a formula'], ['B3.G11', 'Choosing the limit of an alarm'], ['B3.G12', 'The exact depth of the second contact'],
      ['B3.G13', 'The jamming diagram'], ['B3.G14', 'Wedged: when no direction helps'], ['B3.G15', 'The compliance centre'], ['B3.G16', 'Why one millimetre?'],
      ['B3.G17', 'How long does a search take?'], ['B3.G18', 'Too fast for the hole'], ['B3.G19', 'Where the torque points'], ['B3.G20', 'Look again, or stop?'],
      ['B3.G21', 'Rolling a pencil in the hand'], ['B3.G22', 'Planning with contacts'], ['B3.G23', 'Learning to put things in'], ['B3.G24', 'Is it physics or the simulator?'],
    ],
    `GO DEEPER
For readers who want formulas and limits, for a second course, and for the exercise of a laboratory. Each item stands alone.
A useful order for a mechanical engineer: G2, G6, G7, G12 to G16. For a computer scientist: G1, G11, G17, G20, G22, G23.`,
  );

  // G1
  s = D.deep('B3.G1', 'Text left', 'All states of a contact, counted', [
    'You see why planning through contact is hard: the number of combinations grows quickly.',
    'In the plane each contact point has one of four states: sticks, slides left, slides right, or separates. Two corners give 4 × 4 = 16 combinations.',
    'But the block is rigid. It cannot slide left at one corner and right at the other one while both stay on the floor. **10** of the 16 are possible.',
    'Four points give 4⁴ = 256 combinations. In space, sliding has all directions, and there are more.',
  ], `CONTACT MODES
We tested all combinations of moving up or down, left or right, and turning, and noted what the two corners do (B3_numbers.py, "deep"). The 10 possible ones are in the picture.
Impossible are, for example, "left corner sticks, right corner slides": a rigid block with both corners on the floor cannot stretch.
ROLLING: a corner cannot roll. For a round thing, rolling counts as sticking here: at the contact nothing slides.
In the literature such a combination is called a contact mode. A planner that tries all orders of modes for a movement with 10 steps would have 10^10 sequences here. B3.G22 shows how newer methods avoid this.`);
  await pic(s, 'B3_G1_modes.png', 'Ten drawings of a block with two corners: at rest, sliding left, sliding right, lifted, tipped about the left or right corner, and tipped while sliding', 'A movement is a **chain** of such states. Each change is an event.', 'Own calculation');

  // G2
  s = D.deep('B3.G2', 'Text left', 'A contact in formulas: one of the two is zero', [
    'You can write “touching or not” without an if.',
    'Neither the gap g nor the normal force N is negative, and at least one of them is zero: a **complementarity condition**.',
    'Friction has the same form. Below its limit the sliding speed s is zero. At its limit the thing can slide, and friction points against the movement.',
    'Simulators solve these conditions in every step (C2.G2). C2.G3 shows what happens if the cone is replaced by a square.',
  ], `COMPLEMENTARITY
Read the first line aloud: "The gap is not negative. The force is not negative. Their product is zero." So: gap and no force, or force and no gap. Both can be zero at the same time: two things that touch without pressing.
The second line: below the limit, s must be zero, because the bracket is positive. At the limit s can be positive.
The direction: during sliding F_t = −μ N × sign(v_t). The second line alone does not say this. In space the sign becomes a direction in the tangent plane.
REAL MATERIAL gives way a little. Then N grows with a very small overlap, and the condition is smoothed. Webots and MuJoCo both do that in their own way.
WHY IT IS HARD FOR OPTIMISERS: the product gN = 0 has a corner. The gradient tells nothing about a contact that does not exist yet.`);
  D.card(s, 5.7, 1.35, 7.03, 1.5);
  D.eq(s, 'B3_eq_comp', 5.85, 1.35, { fs: 24, w: 6.7, h: 1.5 });
  D.card(s, 5.7, 3.0, 7.03, 1.5);
  D.eq(s, 'B3_eq_slide', 5.85, 3.0, { fs: 22, w: 6.7, h: 1.5 });
  D.txt(s, ['[[s|g]]: gap between the two surfaces', '[[a|N]]: normal force, [[a|F t]]: friction force', '[[s|s]]: size of the sliding speed v t, μ: friction'], { x: 5.95, y: 4.65, w: 6.6, h: 1.2, fontSize: 16, paraSpaceAfter: 4 });
  src(s, 'Used by many simulators: ' + H.cites('stewart1996', 'anitescu1997'), 5.7, 6.2, 7.03);

  // G3
  s = D.deep('B3.G3', 'Text left', 'How far does a sticking thing jump?', [
    'You can predict the jumps of B3.1 and see how to avoid them.',
    'First part: the spring gets shorter, because friction falls when the thing moves. Second part: during the slip of the time T the pulling end moves on.',
    '1 kg, 60 N/m, 20 mm/s, 0.40 and 0.25: 49 mm + 8 mm = 57 mm. A step-by-step calculation gives 58 mm, one jump every 2.9 s.',
    'Small jumps: a **stiffer** spring, or equal friction values. A faster pull shortens the waiting.',
  ], `STICK-SLIP
DERIVATION. The slip starts at a stretch of x1 = μs m g / K. While sliding, the block swings about the stretch x0 = μk m g / K. It comes to rest at the other side of this swing, at x2 = 2 x0 − x1. The stretch has fallen by 2 (μs − μk) m g / K. In the time T of the slip the pulling end moves by v T.
THE TIME T: with a = (μs − μk) m g / K and ω = √(K/m) it is T = 2 (π − arctan(a ω / v)) / ω. For a slow pull this is half a swing, π / ω. For a fast one it comes near a whole swing.
NUMBERS: 2 × 0.15 × 9.81 / 60 = 0.049 m. Half a swing is 0.41 s, and 0.02 × 0.41 = 0.008 m. The exact T is 0.43 s, and then it is 0.009 m: together 58 mm, as in the step-by-step calculation.
WHAT IS LEFT OUT: damping, and the fact that static friction grows with the waiting time. The last effect makes real stick-slip disappear above a certain speed.
THE HAND OF OUR EXERCISE (5 kg, 5,000 N/m, 10 N, a difference of 0.05 in friction as an example): without damping the pin would jump by 4 mm, nearly all of it from v T. With the damping of the exercise a calculation shows no jumps: after the start the pin never stops again. So damping matters here, and the simple formula must not be used.`);
  D.img(s, A + 'B3_G3_stick_slip.png', 5.7, 1.35, 7.03, (7.03 * 700) / 1240, 'Two charts over time: the force of the spring is a saw-tooth between 1 and 3.9 newtons, the block moves in three steps of 58 mm while the end of the spring moves evenly');
  D.card(s, 5.7, 5.42, 7.03, 1.05);
  D.eq(s, 'B3_eq_jump', 5.85, 5.42, { fs: 20, w: 6.7, h: 1.05 });
  src(s, 'Own calculation. K: spring, m: mass, v: pulling speed', 5.7, 6.55, 7.03);

  // G4
  s = D.deep('B3.G4', 'Text left', 'The dragged pin runs on a smaller circle', [
    'You can correct the lag, because its size and its direction are known.',
    'The spring pulls the pin with the force μN. While the pin slides, the distance between goal and pin is ℓ = μN/k, and the pin moves along the line of the spring.',
    'If the goal runs on a circle with the radius r, the spring touches the smaller circle of the pin (right angle at the pin).',
    '5 mm with ℓ = 0.6 mm: 5.0 mm. With ℓ = 3.1 mm: 3.9 mm. So a soft hand loses the **outer** part of its search.',
  ], `TRACTRIX
A thing that is dragged on a string always moves along the string. Its path is called a tractrix. For a circle, the end state is a circle with the radius √(r² − ℓ²), by Pythagoras.
CHECK: a step-by-step calculation with a goal on 5 mm gives 4.96 mm and 3.92 mm, the same as the formula.
THE START: the pin waits in the middle until the goal is ℓ away. Then it follows, from the inside to the outside. The circle is only the end state.
CONSEQUENCE FOR THE SEARCH, calculated with our small model for 1,000 N/m: of the holes up to 1 mm from the start all are found, between 1 and 2 mm 91%, between 2 and 3 mm 49%, between 3 and 4 mm 3%, farther out none. With 5,000 N/m it is 100% up to 4 mm and 74% between 4 and 5 mm.
If the goal never gets ℓ away from the start, the pin does not move at all: 500 N/m, ℓ = 6.2 mm, plan up to 5 mm. This is the case with a friction that is equal in all directions, as in our small model. In Webots the start depends on the direction φ of the pull: 4.8 mm ÷ max(|cos φ|, |sin φ|), so 4.8 mm along an axis and 6.8 mm on a diagonal (B3.G24). The plan of 5 mm just reaches the first value at its end, so a few pins begin to slide.
IN THE EXERCISE the brake of the hand (damping) adds to the lag: at 5,000 N/m and 20 mm/s the pin is 1.6 mm behind, not 0.6 mm, and it reaches a radius of 4.7 mm, not 4.9 mm.
A CORRECTION: let the goal run ahead by ℓ in the direction of the movement and further outside. This needs the friction, and the hand measures it on the way: side force ÷ pressing force. (In Webots this ratio is a little larger than the 0.31 of our definition: 0.315 for the pin of B3.5, where the part against the movement is 0.28.)`);
  D.img(s, A + 'B3_G4_smaller_circle.png', 5.7, 1.35, 7.03, (7.03 * 560) / 1240, 'Goal circle with a radius of 5 mm and path of the pin: 5.0 mm with a stiffness of 5,000 newtons per metre, 3.9 mm with 1,000');
  H.formula(s, 'B3_eq_circle', ['r: radius of the goal', '[[t|ℓ]] = μN/k: stretch of the spring', '[[a|r tip]]: radius on which the pin runs'], 5.7, 4.75, 7.03, 1.5, { fs: 24, split: 3.4, size: 16 });

  // G5
  s = D.deep('B3.G5', 'Text left', 'How exact is a touch?', [
    'You can plan the error of a touch from two terms.',
    'The arm bends until the limit of the force is reached. And it moves on during the delay of the program.',
    'With 3 N, 20,000 N/m and 20 ms the table shows the sum. Slow is exact. Very slow brings nothing any more, because the bending stays.',
    'Both terms always have the same sign, so they can be measured once and subtracted. What remains is their spread.',
  ], `ERROR OF A TOUCH
e = F_s / k + v t_d.
Below 3 N the noise of a typical force sensor and the acceleration of the hand itself make false touches. The acceleration: a tool of 1 kg that brakes with 1 m/s² shows 1 N.
A SECOND TOUCH: many machines touch twice, first fast, then back by 1 mm and again slowly. They have the time of the fast one and the error of the slow one.
A TOUCH ON THREE SIDES gives a place in all directions, if the shape is known (B3.1).
NOT INCLUDED: errors of the arm itself (A2: joints, lengths), the radius of the finger tip that has to be subtracted, and a surface that gives way.`);
  H.formula(s, 'B3_eq_error', ['[[a|e]]: error of the height', 'F s: force at which it stops, [[t|k]]: stiffness', 'v: speed, t d: delay'], 5.7, 1.35, 7.03, 1.4, { fs: 24, split: 3.0, size: 16 });
  D.table(s, [['Speed', 'Bending', 'Delay', 'Sum'], ['5 mm/s', '0.15 mm', '0.10 mm', '0.25 mm'], ['20 mm/s', '0.15 mm', '0.40 mm', '0.55 mm'], ['100 mm/s', '0.15 mm', '2.00 mm', '2.15 mm']], { x: 5.7, y: 3.0, w: 7.03, colW: [1.9, 1.7, 1.7, 1.73], fs: 18, rowH: 0.6 });
  src(s, 'Own calculation', 5.7, 5.7, 7.03);

  // G6
  s = D.deep('B3.G6', 'Text left', 'The limit surface: all that friction can give', [
    'You get one drawing that holds everything the table can do to a flat thing.',
    'A flat thing can be held against a side force and against a turning moment, but not against both in full. All pairs at which it begins to slide form a closed surface, the **limit surface**.',
    'The curves are calculated for three pressures. An ellipse follows each of them: the distance to it is at most 3 to 5% of the radius.',
    'The direction in which the thing moves is at a right angle to this surface.',
  ], `LIMIT SURFACE
Goyal, Ruina and Papadopoulos (1991) described it for robotics, on the basis of plasticity theory. The three axes are force x, force y and moment.
r̄ is the largest moment divided by the largest force. For our block of 120 × 80 mm: 39 mm with even pressure, 68 mm if it rests on four points near its corners (57 and 37 mm beside the middle), 10 mm if it rests near its middle.
SIGNS: force and moment are those of the push on the thing, about its middle. The friction of the table on the thing is the opposite.
TWO PROPERTIES that hold for every pressure: the surface is convex, and the velocity (v x, v y, ω) is normal to it (principle of maximum dissipation). If a thing rests on a few points, the surface has corners and flat parts. At a corner several directions of movement are possible.
3 TO 5% is an error of the place of the curve. The direction of the normal differs more, and it decides the movement: B3.G7.
The ellipsoid was proposed as a simple model; Howe and Cutkosky (1996) tested it for soft fingers. D1.G13 uses it for the twist of a grip. Zhou and others (2016) fit a more general polynomial to measured pushes.
WHERE IT IS EXACT: with the true pressure. The true pressure is unknown, so r̄ is measured by a few pushes.`);
  D.img(s, A + 'B3_G6_limit_curves.png', 5.7, 1.35, 7.03, (7.03 * 700) / 1240, 'Three curves of moment against force for a block that presses at the corners, everywhere the same, or near the middle; dashed ellipses follow them closely');
  D.card(s, 5.7, 5.42, 7.03, 1.02);
  D.eq(s, 'B3_eq_ellipse', 5.85, 5.42, { fs: 19, w: 6.7, h: 1.02 });
  src(s, H.cites('goyal1991', 'howe1996', 'zhou2016') + '. Curves: own calculation', 5.7, 6.52, 7.03);

  // G7
  s = D.deep('B3.G7', 'Text left', 'How fast does a pushed block turn?', [
    'You get a first estimate of the angle, and you see how rough it is.',
    'The formula needs the ellipse of B3.G6, a finger that sticks, and a push at a right angle to the side.',
    'The table compares it with even pressure and with 500 random ones.',
    'So the formula is good for planning a short push. After it the robot has to look again.',
  ], `TURNING PER MILLIMETRE
DERIVATION. The limit surface as an ellipsoid with r̄ gives the velocity (v x, v y, ω) proportional to (f x, f y, m / r̄²). The finger at (x, −y) moves with v straight ahead and does not slide, so the block has the same velocity at this point. This gives ω / v = x / (r̄² + x² + y²).
NUMBERS: r̄ = 38.7 mm, x = 10 mm, y = 40 mm: 10 / (1,498 + 100 + 1,600) = 0.00313 rad per mm = 0.18° per mm.
WHY IS THE EVEN PRESSURE 0.25° AND NOT 0.18°? The ellipse is close to the true curve, but its normal direction differs more than its position, and the direction decides the movement.
A PUSH AT AN ANGLE: with the velocity (v x, v y) of the finger, measured along the sides of the block, ω = (x v y + y v x) / (r̄² + x² + y²).
WHY A PUSH IS UNSTABLE: a sticking finger stays at the same x on the side of the block. But when the block has turned a little, the push comes at an angle, v x is no longer zero, and the term y v x makes the turn faster.
LONG PUSHES are calculated in small steps. Our histogram on the main slide did that.`);
  H.formula(s, 'B3_eq_turn', ['[[a|ω]]: turning speed, v: speed of the push', 'x: distance beside the middle', 'y: from the side to the middle, 40 mm', 'r̄: from the pressure below, here 39 mm'], 5.7, 1.35, 7.03, 1.75, { fs: 24, split: 3.1, size: 15 });
  D.table(s, [['Push beside the middle', '5 mm', '10 mm'], ['Formula', '0.09°', '0.18°'], ['Even pressure, calculated', '0.13°', '0.25°'], ['500 random pressures', '0.09° to 0.18°', '0.16° to 0.34°']], { x: 5.7, y: 3.35, w: 7.03, colW: [3.2, 1.9, 1.93], fs: 17, rowH: 0.6 });
  src(s, 'Own calculation: turning for each millimetre of push', 5.7, 6.0, 7.03);

  // G8
  s = D.deep('B3.G8', 'Text left', 'Why the votes are right', [
    'You see why the hidden pressure does not matter for the side.',
    '**The line of the force decides.** Friction has no moment about the middle if the block slides straight, and it always brakes a turn. So only the push can drive a turn.',
    '**The finger can only push along lines inside its cone.** If both edges pass on one side, so does the force: two votes. If they disagree, the direction of the push decides, whether the finger sticks or slides.',
  ], `THE IDEA OF THE PROOF
STEP 1. The block moves slowly, so the push F and the friction of the table balance. Take moments about the middle (more exactly: about the centre of friction, the balance point of the friction forces). Sliding straight, the friction has no moment there. If the block also turns, each point gets the additional speed ω × r, and the friction force changes by a part that never points along this additional speed (the direction of a vector v/|v| is the slope of the convex function |v|). So the moment of the friction is always against the turn, for every pressure. It balances the moment of F, so F and the turn have the same sign. Mason (1986) gives the full proof.
STEP 2. The force of the finger lies in its friction cone. Both edges on the right: the force passes on the right, the block turns left. Both on the left: right turn. 
STEP 3. The middle lies between the edges, so they disagree.
(a) The finger sticks. The point of contact moves with the finger. The friction has no moment about the contact, and by the same argument as in step 1 the turn has the sign of the moment of the push direction. The third vote decides.
(b) The finger slides. Then the force lies on one edge, for example the right one, and the contact point of the block moves in a direction that also passes on the right (step 1, about the contact). The finger slides to this side, so its own direction lies even farther to the right. The right edge and the push direction vote together, 2 to 1.
CONDITIONS: slow movement, the same friction everywhere on the table, one contact point. If the friction of the table is different at different places, the centre of friction is no longer below the centre of mass.
OUR TEST: 4,000 random pushes, all right. In ${N['split votes'][0].toLocaleString('en-US')} of them the two edges disagreed, and in ${N['split votes'][1]} of these the finger slid.`);
  await pic(s, 'B3_G8_two_points.png', 'A block that rests on two points A and B; the push passes the middle on the right side; the block turns to the left', 'Side: from the **line** of the force. Angle: from the **pressure**.', H.cites('mason1986', 'mason2001'));

  // G9
  const d9 = [100, 120, 150, 200, 300, 400];
  s = D.deep('B3.G9', 'Text left', 'How tight a curve can two fingers push?', [
    'You know how far a block can be steered without losing it.',
    'The two fingers can only give forces inside their two friction cones. For a curve around a point, the table needs a certain force and moment. If the fingers can give it, the block stays.',
    'Our block, two fingers 80 mm apart, friction 0.3. The turning point lies on the line through the fingers. 200 mm beside their middle it worked with all 400 random pressures, at 150 mm with 90%, at 120 mm with 9%.',
    'So the pushed block drives like a car: forward, in curves, not sideways.',
  ], `STABLE PUSHING
THE TURNING POINT lies on the line through the two fingers, on the side of the block, not beside its centre of mass. That matters: with a turning point 120 mm beside the centre of mass ${N['G9 beside the middle'][0]} of 400 blocks stayed at the fingers.
THE TEST for each pressure: the wrench (force and moment) of the table friction for a turn about the point is calculated, and we ask whether it is a sum of forces in the four edges of the two cones with positive weights (a small linear problem, solved with non-negative least squares).
400 RANDOM PRESSURES are a sample. They show that 200 mm is wide enough in general, but they prove nothing for every possible pressure. A robot that must be right for every pressure uses only the turns that work for all of them. Lynch and Mason give a construction for this with the shape alone.
THE CAR: a car has a smallest turning circle as well (B1.1, Ackermann). Planners for cars can therefore plan pushes.
WHAT GIVES TIGHTER CURVES: more distance between the fingers, more friction at the fingers, a smaller block.`);
  H.lines(s, d9, [['Blocks that stay at both fingers (%)', d9.map((d) => 100 * N['G9 stable share'][String(d)]), 't']], 5.7, 1.35, 7.03, 4.5, { x0: 50, x1: 400, xu: 50, xf: '0', lo: 0, hi: 100, unit: 25, xt: 'Turning point: distance from the middle of the two fingers (mm)', title: 'Blocks that stay at both fingers (%)', alt: 'Line chart: 1 percent at 100 mm, 9 at 120, 90 at 150, 100 percent from 200 mm on' });
  src(s, 'Idea: ' + H.cites('lynch1996') + '. Own calculation, 400 random pressures', 5.7, 6.0, 7.03);

  // G10
  s = D.deep('B3.G10', 'Text left', 'The slipping ring in a formula', [
    'You can calculate the warning time of a soft pad.',
    'For a ball pressed on a plate the pressure is largest in the middle and zero at the edge. The theory of Cattaneo and Mindlin gives the part that still sticks.',
    'The pad moves sideways a little before it slides. At half the limit it has made 37% of this small way, at 90% it is 78%.',
    'So the last tenth of the force is the fastest: a sensor should give the alarm before it.',
  ], `CATTANEO AND MINDLIN
Hertz: pressure p = p0 √(1 − (r/a)²). The sticking zone is a circle with the radius c, c/a = (1 − T/(μN))^(1/3). Its share of the area is the square of it.
The movement before full sliding: δ/δ_max = 1 − (1 − T/(μN))^(2/3): 0.37 at one half and 0.78 at nine tenths.
Popov's textbook derives both.
CONDITIONS: elastic, small deformation, the same friction everywhere, a round contact. A flat pad has its largest pressure at the edge, and rubber creeps. For real pads the ring is measured, not calculated.
THE COMBINATION with a grip reflex: keep the sticking share above 40%, for example. Then the side force stays below 75% of the limit without any knowledge of μ.`);
  D.img(s, A + 'B3_G10_rings.png', 5.7, 1.35, 7.03, (7.03 * 420) / 1240, 'Five round pads: at 25 percent of the limit 83 percent of the area sticks, at 50 percent 63, at 75 percent 40, at 90 percent 22, at 100 percent the pad slides');
  H.formula(s, 'B3_eq_stick', ['A: area of the contact', '[[s|A stick]]: part that sticks', '[[a|F t]]: side force, μN: its limit'], 5.7, 3.95, 7.03, 1.6, { fs: 24, split: 3.7, size: 16 });
  src(s, H.cites('popov2017'), 5.7, 5.75, 7.03);

  // G11
  s = D.deep('B3.G11', 'Text left', 'Choosing the limit of an alarm', [
    'You can choose a limit from two numbers: how rare false alarms must be, and how small a slip must be found.',
    'The table: 100 values per second, a slip lifts the signal by 5 σ (σ: standard deviation of the noise).',
    '“Found” means with the first value, or the first three. The values must be independent; those of a vibration are not.',
  ], `DETECTION
p for 3 σ: 0.00135, one-sided. 4 σ: 3.2 × 10⁻⁵. 5 σ: 2.9 × 10⁻⁷.
False alarms: 1 / (100 × 0.00135) = 7.4 s. 1 / (100 × 0.00135³) = 4.07 × 10⁶ s = 47 days (approximation for rare events; the exact mean waiting time for three in a row differs by less than 1%).
Found: this is the chance for the first value after the start of the slip, or for the first three. A slip that lasts has more chances. Single value above 3 σ with a shift of 5 σ: Φ(2) = 97.7%. Three in a row: 93.3%. Single value above 5 σ: 50%.
THE COST of three in a row: 20 ms. A smaller slip of 3 σ is found by three in a row in only 12% of the first three values. Then an average over more values is better: the noise of the mean of n values falls with √n. The classical method for a sudden small change is the cumulative sum (CUSUM).
REAL SIGNALS: first remove what the motors cause (a filter for their frequency), then choose the limit from a record without slip.`);
  H.formula(s, 'B3_eq_alarm', ['[[a|T]]: time between two false alarms', 'f: values per second, n: how many in a row', 'p: chance that noise is above the limit'], 5.7, 1.35, 7.03, 1.4, { fs: 24, split: 2.6, size: 16 });
  D.table(s, [['Rule', 'False alarm', '5 σ found at once'], ['above 3 σ, once', 'every 7.4 s', '97.7%'], ['above 4 σ, once', 'every 5 min', '84.1%'], ['above 5 σ, once', 'every 10 h', '50%'], ['above 3 σ, three in a row', 'every 47 days', '93.3%']], { x: 5.7, y: 3.0, w: 7.03, colW: [3.0, 2.0, 2.03], fs: 17, rowH: 0.56 });
  src(s, 'Own calculation for noise with a bell curve', 5.7, 6.0, 7.03);

  // G12
  s = D.deep('B3.G12', 'Text left', 'The exact depth of the second contact', [
    'You can calculate where a crooked pin meets the second wall, with a rounded tip.',
    'The rounded edge of the tip touches one wall. The side of the pin touches the rim on the other side. x is then the place of the middle of the tip.',
    '4°: 9.5 mm. The short formula play/tan θ gives 8.6 mm: it leaves out the rounding.',
    'The simulator gave 10.2 mm. With 0.66 mm of play instead of 0.60 the formula gives the same: its round hole is made of 24 flat walls.',
  ], `GEOMETRY
r = 10 mm: radius of the pin, R = 10.3 mm: radius of the hole, ρ = 1 mm: rounding, θ: tilt. The pin leans to the right.
The rounding touches the left wall: its lowest left point is at x = −R. This gives x. The right side of the pin passes through the rim at (R, 0). This gives d.
VALUES 1° to 6°: 35.4, 18.2, 12.4, 9.5, 7.8, 6.6 mm. Webots: (bottom), 20.1, 13.4, 10.2, 8.3, 7.1 mm. With R = 10.33 mm: 38.8, 19.9, 13.6, 10.4, 8.5, 7.2 mm.
With 32 rods and 48 walls in the simulator, the stopping depth at 4° was again 10 mm.
TURN IT ROUND: the depth at which the pin stops tells its tilt: tan θ is about play ÷ (d − 1 mm). In this way a stuck pin measures itself.`);
  D.card(s, 5.7, 1.35, 7.03, 1.45);
  D.eq(s, 'B3_eq_two', 5.85, 1.35, { fs: 24, w: 6.7, h: 1.45 });
  D.card(s, 5.7, 2.92, 7.03, 0.95);
  D.eq(s, 'B3_eq_twox', 5.85, 2.92, { fs: 20, w: 6.7, h: 0.95 });
  D.table(s, [['Tilt θ', '2°', '4°', '6°'], ['Formula', '18.2 mm', '9.5 mm', '6.6 mm'], ['Webots', '20.1 mm', '10.2 mm', '7.1 mm'], ['Formula, play 0.66 mm', '19.9 mm', '10.4 mm', '7.2 mm']], { x: 5.7, y: 4.05, w: 7.03, colW: [2.7, 1.45, 1.44, 1.44], fs: 16, rowH: 0.5 });
  src(s, 'R, r: radii of hole and pin, ρ: rounding. Own calculation and simulation', 5.7, 6.25, 7.03);

  // G13
  s = D.deep('B3.G13', 'Text left', 'The jamming diagram', [
    'You can read which pushes bring a pin in and which ones jam it.',
    'Whitney described the push with two numbers: side force and moment, both divided by the force along the pin. Inside the green field the pin moves.',
    '**First check**: is wedging impossible? Our pin needs l > 2rμ = 6.2 mm (λ > 1). In a smaller depth the walls can hold it against every push, also in the green field.',
    'λ grows with the depth l. A deep pin is hard to jam.',
  ], `WHITNEY'S DIAGRAM
F z: force along the pin, F x: side force, M: moment about the tip of the pin, r: radius, l: depth, μ: friction.
The vertical borders are at F x / F z = ±1/μ: the pin slides along one wall. The sloping borders belong to two-point contact. They cut the vertical axis at ±λ.
OUR EXAMPLE: μ = 0.31, r = 10 mm, l = 15 mm: λ = 15 / (2 × 10 × 0.31) = 2.42.
THE DRAWER is a special case: no side force, a moment M = F a. It jams if M / (r F z) > λ, so a / r > l / (2 r μ), or l < 2 μ a. This is the formula of the main slide.
ASSUMPTIONS: slow movement, rigid parts, a tilt that is small, contact forces at the limit of friction.
THE CONDITION λ > 1: at a small depth the line between the two contacts can lie in both friction cones (B3.G14). Then the contacts squeeze the pin, and this can balance any push.
OUR TEST: for 1,353 pushes we asked directly whether the walls can hold the push in balance, with contacts at the rim and at the tip. At depths of 6.3, 8, 10, 15 and 25 mm the answer agreed with the diagram every time. At 3, 5 and 6 mm the walls can hold all pushes, also the 97, 161 and 193 pushes in the green field. Example at 5 mm: a push of 1 N straight down through the middle. Forces of 10 N from both walls can hold it, with 3 N of friction up at one contact and 2 N down at the other one.
A LONG LEVER, as with a pin that is held high above the hole, makes a large moment. A push at the tip makes none.
Source: Whitney (1982), of which we read only the abstract; his lecture notes with the same analysis are free (MIT OpenCourseWare, 2004).`);
  D.img(s, A + 'B3_G13_jamming_diagram.png', 5.7, 1.35, 7.03, (7.03 * 700) / 1240, 'A green parallelogram in a diagram of moment against side force, for a depth of 15 mm: pushes inside it move the pin in, pushes above and below jam it');
  D.card(s, 5.7, 5.42, 7.03, 1.02);
  D.eq(s, 'B3_eq_jam', 5.85, 5.42, { fs: 18, w: 6.7, h: 1.02 });
  src(s, H.cites('whitney1982', 'whitney2004') + '. Drawn with our own numbers', 5.7, 6.52, 7.03);

  // G14
  s = D.deep('B3.G14', 'Text left', 'Wedged: when no direction helps', [
    'You can tell from the tilt whether a pin can wedge at all.',
    'It can wedge if the line between the two contacts lies inside both friction cones. Then the contacts can push at each other without help from outside.',
    'This needs a tilt of more than c/μ at the moment of the second contact. c is the play as a share of the diameter.',
    'More play makes wedging rarer, more friction makes it easier. Our pins with up to 6° lie below the limit.',
  ], `WEDGING
c = (D − d) / D = 0.6 / 20.6 = 0.029. θ_w = c / μ. 0.029 / 0.24 = 0.121 rad = 7.0°. 0.029 / 0.31 = 5.4°. 0.029 / 0.5 = 3.3°.
POSSIBLE, NOT CERTAIN: the formula says when the walls can squeeze the pin without a push. Whether they do depends on how the pin was pushed in and how much the parts give way. The formula is for small tilts, θ in radians.
WHY: at two-point contact the depth is l ≈ c D / θ. The line between the contacts has the slope l / D. It lies in both cones if l / D < μ. So c / θ < μ.
WHICH FRICTION? In our simulator the friction at the walls is 0.24 along the pin, so 6° is below the border. With the mean value of 0.31 it would be just above. To be safe a planner takes the largest friction that is possible.
IN THE SIMULATION a pin that stopped at 6° came out with a pull of 8 N at most. That fits, but it proves little: a wedged pin also comes out if one pulls hard enough. A real test: take the push away and look whether the walls still press.
A ROBOT can do two things: enter with a small tilt (so that the second contact comes late), and never push hard when the depth is still small.`);
  H.formula(s, 'B3_eq_wedge', ['[[a|θ]]: tilt at the second contact', 'c: play as a share of the diameter D', 'μ: friction, d: diameter of the pin'], 5.7, 1.35, 7.03, 1.5, { fs: 24, split: 3.5, size: 16 });
  D.table(s, [['Friction', 'Limit, play 0.6 mm', 'Play 0.1 mm'], ['0.1', '16.7°', '2.9°'], ['0.24 (our walls)', '7.0°', '1.2°'], ['0.5', '3.3°', '0.6°']], { x: 5.7, y: 3.1, w: 7.03, colW: [2.2, 3.0, 1.83], fs: 17, rowH: 0.62 });
  src(s, H.cites('whitney1982', 'whitney2004') + '. Numbers: own calculation', 5.7, 5.8, 7.03);

  // G15
  s = D.deep('B3.G15', 'Text left', 'The compliance centre', [
    'How soft is the tip when the wrist can turn?',
    'A side force at the tip moves the hand by F/k. If the wrist turns about a point h above the tip, the tip also swings: by F h²/κ.',
    'Our soft wrist, κ = 2 Nm/rad, h = 100 mm: 192 N/m at the tip.',
    'With h = 0 the second term is zero: a push at the tip does not turn the pin. A push at the rim makes it straight.',
  ], `CENTRE OF COMPLIANCE
k = 5,000 N/m sideways, κ (kappa) = 2.0 Nm/rad, h = 0.10 m: 1/k = 0.0002, h²/κ = 0.005; sum 0.0052 m/N, so 192 N/m.
10 N at the tip: the hand gives way by 2 mm, the pin turns by 10 × 0.1 / 2 = 0.5 rad = 29°, and the tip moves by 52 mm in this linear estimate. In reality the pin hits something before.
AS A MATRIX: about the compliance centre the stiffness matrix is diagonal. Moved by h it gets terms k h outside the diagonal: a side force also turns the pin. The transformation is the one of A2 for forces and velocities.
THE REMOTE CENTRE COMPLIANCE makes it with rubber and metal: the centre lies in front of the device. An arm with impedance control writes the same matrix into the program, for any point (B2.3).
WHAT TURNS THE PIN STRAIGHT? Not the push of the wall at the tip: with h = 0 it has no lever. It is the push of the rim, at the depth l above the tip: 10 N × 10 mm = 0.10 Nm, and 0.10 ÷ 2.0 = 0.05 rad = 2.9°. With h = 0 stiffness against pushing and stiffness against turning are decoupled, so the tip stays at its place while the pin turns.
THE CENTRE A LITTLE ABOVE THE TIP is possible, too: Whitney's notes say near the tip.`);
  H.formula(s, 'B3_eq_centre', ['[[a|k tip]]: stiffness felt at the tip', '[[t|k]]: sideways, [[s|κ]]: against turning', 'h: compliance centre above the tip'], 5.7, 1.35, 7.03, 1.5, { fs: 24, split: 3.2, size: 16 });
  D.table(s, [['Compliance centre', 'Tip stiffness', 'Straight pins in', '4° crooked'], ['stiff wrist', '5,000 N/m', mean('spiral').toFixed(1), mean('tilt 4 stiff').toFixed(0)], ['100 mm above', '192 N/m', mean('tilt 0 hand').toFixed(1), mean('tilt 4 hand').toFixed(0)], ['at the tip', '5,000 N/m', mean('tilt 0 tip').toFixed(1), mean('tilt 4 tip').toFixed(1)]], { x: 5.7, y: 3.1, w: 7.03, colW: [1.9, 1.9, 1.75, 1.48], fs: 16, rowH: 0.62 });
  src(s, H.cites('whitney2004') + '. Own simulation: pins of 20, mean of ten sets', 5.7, 5.8, 7.03);

  // G16
  s = D.deep('B3.G16', 'Text left', 'Why one millimetre?', [
    'You can design the edge of a part so that a search finds it.',
    'The rim of the hole touches the rounding where its slope is β. The pin slides in if tan β is larger than the friction.',
    'Measured from the middle this gives the **capture radius** of a pin that stands still: half the play plus a part of the rounding.',
    'μ = 0.31, ρ = 1 mm: 0.3 + 1 × (1 − 0.30) = 1.0 mm. A sloped edge of 2 mm at 45° would give 2.3 mm, if the friction is below 1 and the hand can give way.',
  ], `CAPTURE RADIUS
The centre of the rounding lies r − ρ from the axis of the pin. It is ρ sin β inside the rim. So e_max = R − (r − ρ) − ρ sin β = c + ρ (1 − sin β), with c = R − r = 0.3 mm (half the play).
β = arctan 0.31 = 17.2°, sin β = 0.296. e_max = 0.3 + 0.704 = 1.00 mm. Webots gave about 1.0 mm for a pin that was moved in small steps.
NOT A SHARP BORDER: the model has a round pin at rest and one friction value. In Webots the pin arrives with some speed, and the friction depends on the direction. In 100 sets without a search 250 of 2,000 places lay inside 1.004 mm, and 270 pins went in (11.8% calculated, 12.5% by counting the places, 13.5% measured).
A STRAIGHT SLOPE (chamfer) of the width w at an angle steeper than the friction angle: every touch on it slides in: e_max = c + w. For w = 2 mm: 2.3 mm. The angle must be steeper than the friction angle: at 45° the friction must be below 1. And the hand must give way by up to 2 mm: with 5,000 N/m that is 10 N, as much as the whole pressing force. So the search has to follow, or the hand must be softer.
WHAT IT CHANGES: the target area grows with the square. The time of a spiral search falls with the possible distance of the lines, so in proportion to e_max (B3.G17).
The formula assumes that the hand can follow sideways. A stiff hand holds the pin back with k times the way; with 5,000 N/m and 0.7 mm this is 3.5 N, enough to stop the slide on a gentle slope.`);
  D.img(s, A + 'B3_G16_corner.png', 5.7, 1.35, 7.03, (7.03 * 640) / 1240, 'The rounded corner of the pin on the rim of the hole. The line from the centre of the rounding to the contact makes the angle beta with the vertical line');
  H.formula(s, 'B3_eq_capture', ['c: half the play, 0.3 mm', 'ρ: rounding, β: friction angle'], 5.7, 5.12, 7.03, 1.25, { fs: 19, split: 4.35, size: 15 });

  // G17
  s = D.deep('B3.G17', 'Text left', 'How long does a search take?', [
    'You can estimate the time before you program it.',
    'In an ideal search without gaps the searched area grows evenly. With a bell curve for the camera the chance to find the hole in the next second is then always the same.',
    'σ = 2 mm, 1.5 mm between the lines, 20 mm/s: 0.84 s on average. With σ = 4 mm: 3.35 s.',
    'So with half the camera error the search takes **a quarter** of the time. The real spiral loses some holes, so this is an estimate.',
  ], `A SEARCH WITHOUT MEMORY
The searched area grows evenly: d × v per second. After the area A = π r² the chance of success is 1 − exp(−r² / 2σ²) = 1 − exp(−A / (2πσ²)). So the time to success has an exponential distribution with the mean 2πσ² / (d v).
WHY A SPIRAL IS GOOD: the best order visits the places in the order of their probability. For a bell curve these are circles around the reported place, and a narrow spiral comes close to them.
IN THIS IDEAL CASE stopping early and looking again gains nothing, because the search has no memory.
LIMITS: the formula counts the searched area as a full circle. The real search ends at 5 mm, begins with a target of 1 mm radius that is searched at once (12% of the holes), has an incomplete last turn, and misses some holes that it crosses. It also needs errors that are a bell curve. A camera that sometimes reports a wrong thing altogether is not such a curve. For it a limit makes sense (B3.G20).
WHICH DISTANCE IS BEST? That depends on what one wants. For the shortest mean time in the ideal case: the largest d without gaps. For the most pins: narrow lines, 0.5 mm found 19.5 of 20.
EXPERIMENT 8 compares complete plans, and they differ in two things. Three looks may search for 3 × 2.6 = 7.9 s, one search up to 10 mm for 10.5 s. And each new look costs the way up and down. In the ideal case three looks find 90% and the long search 96%. Measured: three looks ${mean('camera 4 looks 3').toFixed(1)} of 20 in ${secs('camera 4 looks 3')} s for each pin, the long search ${mean('camera 4 radius 10').toFixed(1)} in ${secs('camera 4 radius 10')} s.
THE SAME LONGEST WAY: one search up to 8.5 mm is 151 mm long, three searches up to 5 mm are 157 mm. In the ideal case both find 90%. Measured: ${mean('camera 4 radius 8.5').toFixed(1)} of 20 in ${secs('camera 4 radius 8.5')} s for one search up to 8.5 mm. So here we see the price of going up and down.`);
  H.formula(s, 'B3_eq_mean', ['[[a|T]]: mean time until the hole is found', '[[s|σ]]: error of the camera in one direction', '[[t|d]]: distance of the lines, v: speed'], 5.7, 1.35, 7.03, 1.5, { fs: 24, split: 2.9, size: 16 });
  {
    const t = Array.from({ length: 41 }, (_, i) => i * 0.2);
    H.lines(s, t, [['Camera error 2 mm', t.map((q) => 100 * (1 - Math.exp(-q / 0.838))), 'k'], ['Camera error 4 mm', t.map((q) => 100 * (1 - Math.exp(-q / 3.351))), 'a']], 5.7, 3.0, 7.03, 3.4, { x1: 8, xu: 2, xf: '0', lo: 0, hi: 100, unit: 25, xt: 'Time of the search (s)', title: 'Chance that the hole is found (%)', alt: 'Line chart: with a camera error of 2 mm 90 percent are found after 2 seconds, with 4 mm after 8 seconds' });
  }
  src(s, 'Own calculation', 5.7, 6.5, 7.03);

  // G18
  s = D.deep('B3.G18', 'Text left', 'Too fast for the hole', [
    'You can find the speed limit of a search from the mass of the hand.',
    'The pin falls with the acceleration F/m, not with that of gravity, because the arm carries its own weight.',
    'The first formula leaves the brake of the hand out, the second one has it. At 60 mm/s: 1.2 mm and 1.0 mm. At 20 mm/s: 11 mm and 6 mm.',
    'Without the brake, a fingertip of 0.2 kg would allow almost five times the speed.',
  ], `SPEED LIMIT
z = ½ (F/m) t². For a pin that must sink by z_min: v_max = w √(F / (2 m z_min)). It grows with the root of F and falls with the root of m. From 4.6 kg to 0.2 kg: √23 = 4.8 times.
WITH DAMPING the brake force b × speed works against the fall: z = (F/b) [t − (m/b) (1 − e^(−b t/m))]. With b = 100 Ns/m, as in the exercise: 6.0 mm at 20 mm/s, 2.0 mm at 40, 1.0 mm at 60, 0.6 mm at 80, 0.3 mm at 120. For slow searches the damping matters most: without it the pin would sink 11 mm at 20 mm/s.
HOW FAR MUST IT SINK? At least as far as the rounding of the edge reaches: with 0.3 mm the other rim lifts the pin out again; with 1 mm it is caught in some cases. In the simulation half of the holes are still found at 60 mm/s: the brake of the hand makes the pin cut the curves, so it is slower than its plan. Without this effect our second program finds ${N['lag with brake 60 mm/s'][5]} of 20.
w is not always 2 mm. If the path crosses the hole beside its middle, the way over it is shorter: w = 2 √(e_max² − q²) for a line at the distance q.
MORE FORCE helps the falling, but it also increases the lag and the friction. In the exercise 20 N at 40 mm/s is a good point.`);
  H.formula(s, 'B3_eq_sink', ['[[a|z]]: how far the pin sinks', 'F: pressing force, m: moved mass', 'w: width of the target, v: speed'], 5.7, 1.35, 7.03, 1.3, { fs: 21, split: 3.6, size: 16 });
  D.card(s, 5.7, 2.75, 7.03, 0.95);
  D.eq(s, 'B3_eq_sinkb', 5.85, 2.75, { fs: 19, w: 4.75, h: 0.95 });
  D.txt(s, 'b: brake of the hand', { x: 10.65, y: 2.75, w: 2.0, h: 0.95, fontSize: 16, valign: 'middle' });
  {
    const v = [10, 20, 40, 60, 80, 120];
    H.lines(s, v, [['Sinks (mm), with the brake', v.map((q) => N[`over the hole ${q}`][1]), 'a']], 5.7, 3.8, 7.03, 2.6, { x0: 0, x1: 130, xu: 20, xf: '0', lo: 0, hi: 16, unit: 4, xt: 'Speed of the search (mm/s)', title: 'How far the pin sinks while it is over the hole (mm)', alt: 'Line chart: 15.5 mm at 10 mm per second, 6 mm at 20, 2 mm at 40, 1 mm at 60, 0.3 mm at 120' });
  }
  src(s, 'Own calculation: through the middle, 10 N, 4.6 kg, b = 100 Ns/m, target 2 mm wide', 5.7, 6.45, 7.03);

  // G19
  s = D.deep('B3.G19', 'Text left', 'Where the torque points', [
    'You can find the direction to the hole without a search pattern.',
    'When the flat face of the pin covers a part of the hole, the block supports it only on the other side. The middle of the support moves away from the axis.',
    'With 10 N and 6.2 mm beside the axis this is a torque of 0.06 Nm. It says: the hole is on the opposite side.',
    'Far away it says nothing. Newman and others report a search nearly ten times as fast as a blind one with such signals.',
  ], `READING THE TORQUE
CALCULATED for a flat face of 20 mm and a hole of 20.6 mm, with even pressure on the supported part: distance 15 mm: 1.4 mm; 10 mm: 3.4 mm; 6 mm: 5.2 mm; 4 mm: 6.2 mm; 2 mm: 7.3 mm.
A pin that stands exactly upright on the block never has such an even pressure. The smallest tilt puts the force on one edge, and then the torque shows the tilt and not the hole. So people tilt the pin on purpose, or they turn it during the measurement and take the mean.
Newman, Zhao and Pao (2001) write that the measurements are ambiguous in much of the search space and precise in a small region, and they use the history of the values.
CHHATPAR AND BRANICKY use a tilted pin: its edge falls into the hole earlier, and the depth changes sooner.
A wrist sensor that resolves 0.01 Nm is needed. At the same time the friction (3 N at 50 mm = 0.15 Nm) is larger than the signal and has to be subtracted.`);
  await pic(s, 'B3_G19_support.png', 'A pin from below at 20, 10 and 4 mm from the hole. The middle of its support moves from the axis to 3.4 and 6.2 mm beside it', 'The support moves **away** from the hole. So the torque shows where the hole is.', H.cites('newman2001', 'chhatpar2001') + '. Own calculation');

  // G20
  s = D.deep('B3.G20', 'Text left', 'Look again, or stop?', [
    'You can calculate how much hope is left after n failures.',
    'p is the share of jobs that are possible at all, q the chance that a try fails although the job is possible. Bayes’ rule gives the chance that it is still possible.',
    'p = 95% and q = 20%: 79%, 43%, 13%. With q = 50% (a weak search) it is 90%, 83%, 70%.',
    'So a **good** searcher should stop early, and a weak one should try more often.',
  ], `STOPPING
The rule for one more try: the gain of a success times its chance, P_n (1 − q), must be larger than the cost of a try.
EXAMPLE: a try costs 4 s, asking a person costs 60 s. After n failures one more try is worth it if P_n × 0.8 × 60 s > 4 s, so P_n > 8%. With the values above: after 3 failures 13%, one more try is worth it. After 4 failures 3%: stop.
INDEPENDENT? The tries must be different enough. If the same picture is used again, q is not 20% in the second try but nearly 100%.
D1.G17 has the same calculation for a hand that picks from a box, and it also uses things that are impossible to grip. B2.4 calculated two tries with 85% each: 98%.
A SECOND KIND OF NEWS: the kind of failure. "Jammed at 10 mm" proves that there is a hole. Then the chance of a hole jumps to 100%, whatever n is.`);
  H.formula(s, 'B3_eq_belief', ['[[t|P n]]: possible after n failures', 'p: possible at the start', 'q: a try fails by bad luck'], 5.7, 1.35, 7.03, 1.5, { fs: 24, split: 3.4, size: 16 });
  D.table(s, [['Failures', 'Good search, q = 20%', 'Weak search, q = 50%'], ['0', '95%', '95%'], ['1', '79%', '90%'], ['2', '43%', '83%'], ['3', '13%', '70%'], ['4', '3%', '54%']], { x: 5.7, y: 3.1, w: 7.03, colW: [1.5, 2.75, 2.78], fs: 17, rowH: 0.5 });
  src(s, 'Own calculation with p = 95%', 5.7, 6.3, 7.03);

  // G21
  s = D.deep('B3.G21', 'Text left', 'Rolling a pencil between two fingers', [
    'You see how a hand can turn a thing without letting it go.',
    'Two fingertips move against each other by 5 mm each. The pencil rolls between them and turns by 5 mm ÷ 4 mm = 1.25 rad = **72°**. Then the fingers must take a new hold.',
    'Rolling, controlled sliding and turning with the help of the table are the basic moves of **in-hand manipulation**.',
    'Simple grippers do it with help from outside: gravity, a table edge, a fast stop.',
  ], `IN-HAND MANIPULATION
Do it with a pencil between thumb and first finger, and count how often you take a new hold for one full turn. People need about four to six.
THE FORMULA: angle = way ÷ radius for each finger, while the axis stays in place.
A flat pad on a round pencil makes a line contact that wanders by 5 mm. The pad must be at least that long.
LET IT TURN ON PURPOSE: hold a pin loosely, press its tip against the table and move the hand. The pin turns in the grip, about the line between the pads. This uses the effect that disturbed us in B3.3.
Dafle and others (2014) showed twelve hand-written regrasp actions with a simple gripper, all without looking, in more than 1,200 trials.
Hands with many joints can do more. How robots learn by trying is a topic of D2.`);
  await H.fig(s, G + 'B3_G21_pencil.gif', 'Animation: a pencil seen from its end rolls between two fingertips that move in opposite directions; it turns by 72 degrees and back', { key: 'Rolling needs friction, but it loses **no** hold.', src: 'External help: ' + H.cites('dafle2014') + '. Own calculation' });

  // G22
  s = D.deep('B3.G22', 'Title only', 'Planning with contacts', null, `PLANNING THROUGH CONTACT
A planner for free space (B2.2) forbids every contact. Here the contact is the tool.
1984: Lozano-Pérez, Mason and Taylor asked which soft movements reach the goal from every possible start, in spite of errors of the sensor and the control ("fine-motion strategies"). The set of all starts from which it works is called a preimage. The spiral of B3.5 and the wall of B3.2 are examples.
2014: Posa, Cantu and Tedrake put the complementarity condition of B3.G2 into the optimiser. The order of the contacts need not be chosen before.
2020: Hogan and Rodriguez control a push with one or two fingers in real time. The program chooses between stick and slide in each step; a learned part proposes the order, so that it is fast enough.
2023: Pang and others smooth the contact, so that the planner feels a force already a little before the touch. Then a random search tree finds plans for hands with many contacts.
OPEN: plans that are good in spite of an unknown friction, and plans that use the measured force on the way. D2 shows the other way: learning by trying in simulation.`);
  D.table(
    s,
    [
      ['Idea', 'What is new', 'Limit'],
      ['Moves that are safe in spite of errors (1984)', 'Uses walls and softness to remove errors', 'Calculation explodes with the number of parts'],
      ['Contact condition inside the optimiser (2014)', 'No fixed order of contacts', 'Finds one good solution near the start value'],
      ['Feedback while pushing (2020)', 'Chooses stick or slide in every step', 'One flat thing, model known'],
      ['Smoothed contact and random trees (2023)', 'Plans for whole hands and arms', 'Simulated friction and shapes must be right'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [4.4, 3.8, 3.93], fs: 17, rowH: 0.78 },
  );
  key(s, 'Planners for free space avoid contact. These planners **look for it**.', 5.65, 0.8);
  src(s, H.cites('lozano1984', 'posa2014', 'hogan2020', 'pang2023'));

  // G23
  s = D.deep('B3.G23', 'Title only', 'Learning to put things in', null, `LEARNED INSERTION
WHAT THE NETWORK GETS in the work of Lee and others: a colour picture, the last 32 values of the force sensor, and position and speed of the hand. From this it first learns, without any reward, to predict what comes next: will there be contact, how will the picture move? This prediction gives a compact description. Only then it learns the movement by trying.
The commands go to a soft controller (impedance, B2.3), not to the motors directly. So the lessons of B2 and B3 are still inside.
RESULTS, four separate experiments:
1 Simulation, square peg: nearly 80%. Without pictures or without force below 5%.
2 Real robot, trained again on the robot for each of three shapes (300 tries, about five hours): triangle 92%, round 73%, half round 71%, each tested 100 times.
3 The program for the triangle, used with two new shapes without more training: 62% and 62%.
4 The same two shapes, with the description of the senses kept and only the movement trained again: 81% (six sides) and 92% (square).
LUO AND OTHERS (2025) let a person correct the robot while it learns by trying on the real machine. How this works, and with which results, is a topic of D2 (D2.3).
WHAT THE SPIRAL HAS that a network does not have: we know in advance what it will do, and it works after ten minutes of programming. What the network has: it does not need a round pin or a known hole.`);
  D.table(
    s,
    [
      ['', 'Program with a spiral', 'Learned with camera and force'],
      ['Needs', 'the shapes, a camera place, 5 numbers', 'many tries, about 5 hours for each shape'],
      ['Works for', 'this pin and similar ones', 'shapes that it was trained for, others less well'],
      ['Success', `${H.SPIRAL} of 20, own simulation, round pin`, 'nearly 80% in simulation; robot: 71 to 92% trained, 62% new shapes'],
      ['If it fails', 'the curve shows where it stopped', 'hard to say why'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [1.9, 4.9, 5.33], fs: 18, rowH: 0.78 },
  );
  key(s, 'The two columns are **different tasks**. The numbers must not be compared one to one.', 5.65, 0.8);
  src(s, H.cites('lee2019touch', 'luo2025') + '. Learning methods: lecture D2');

  // G24
  const chk = (w, n) => (R[`${w}, ${n}`] ? mean(`${w}, ${n}`).toFixed(1) : '?');
  const five = (k) => (R[k].slice(0, 5).reduce((a, r) => a + r[0], 0) / 5).toFixed(1); // the delivered world with the same five sets
  const md = (k) => N[`model ${k}`][0].toFixed(1);
  const cols = ['none', 'stiffness 500', 'spiral'];
  s = D.deep('B3.G24', 'Title only', 'Is it physics or the simulator?', null, `WHAT WE CHECKED
Each line changes one setting of the simulator and repeats six experiments with five sets of 20 pins. The table shows three of them. The first line is the delivered world with the same five sets. At 60 mm/s the lines give ${five('speed 60')}, ${chk('time step 1 ms', 'speed 60')}, ${chk('contact ten times softer', 'speed 60')}, ${chk('friction 0.12', 'speed 60')} and ${chk('friction 0.36', 'speed 60')} pins, and ${N['model speed 60'][0].toFixed(1)} in the second program. A finer shape (32 rods and 48 walls) gives ${chk('32 rods and 48 walls', 'none')}, ${chk('32 rods and 48 walls', 'stiffness 500')}, ${chk('32 rods and 48 walls', 'speed 60')} and ${chk('32 rods and 48 walls', 'spiral')}.
WHAT STAYS THE SAME IN ALL TESTS: no search is worst, then the soft hand, then 60 mm/s, and the spiral is best. A pin that is 4° crooked never goes in with a stiff wrist, and nearly always with a wrist that turns about the tip.
WHAT CHANGES: the size of the effects. With half the friction the soft hand finds three times as many pins, because its spring needs only half the stretch. And two results that are close to each other can change places: 3 N and 60 mm/s give ${mean('press 3').toFixed(1)} and ${mean('speed 60').toFixed(1)} in Webots, but ${N['model press 3'][0].toFixed(1)} and ${N['model speed 60'][0].toFixed(1)} in the second program.
THE SECOND PROGRAM (B3_model.py) has no simulator inside: Newton's law, a spring, a friction that is equal in all directions (it holds the pin until 0.31 of the pressing force is reached), a round pin and a round hole; 2,000 pins for each value. It ends when the pin is 2 mm deep. In these experiments with straight pins every pin that got so far in Webots also reached the bottom, so the numbers can be compared. Its numbers: none ${md('none')}, spiral ${md('spiral')}, 60 mm/s ${md('speed 60')}, 3 N ${md('press 3')}, 50 N ${md('press 50')}, 500 N/m ${md('stiffness 500')}, 20,000 N/m ${md('stiffness 20000')}.
KNOWN ARTEFACTS, which we therefore do not teach
1 The friction of Webots is a square and not a cone (C2.G3): it limits the force along x and along y separately, each to 0.24 of the normal force. The part of the friction that works against the movement is then 0.24 (|cos φ| + |sin φ|) for the direction φ: 0.24 along the axes, 0.34 on the diagonals, 0.31 as the mean over all directions.
2 The peak of the first touch depends on the time step. We calculate it instead (B3.1).
3 The hole consists of flat walls, so that the pin gets stuck a little deeper (B3.G12).
4 With the usual softness of its contacts the pin would sink into the block by 0.2 mm. We made them harder.`);
  D.table(
    s,
    [
      ['Changed', 'No search', 'Soft hand, 500 N/m', 'Spiral'],
      ['Nothing (same five sets)', ...cols.map(five)],
      ['Time step 1 ms (not 2 ms)', ...cols.map((k) => chk('time step 1 ms', k))],
      ['Contact ten times softer', ...cols.map((k) => chk('contact ten times softer', k))],
      ['Friction × 0.5', ...cols.map((k) => chk('friction 0.12', k))],
      ['Friction × 1.5', ...cols.map((k) => chk('friction 0.36', k))],
      ['Second program, no Webots', ...cols.map(md)],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.9, 2.3, 2.3, 2.63], fs: 18, rowH: 0.58, align: ['left', 'center', 'center', 'center'] },
  );
  key(s, 'The **order** of these three stays the same in every line. The **numbers** do not: with half the friction the soft hand finds three times as many pins.', 5.75, 0.8);
  src(s, 'Own simulation and own calculation, pins of 20');
};
