// Lecture A2, part 2: Making it move
// Main part for newcomers, "Go deeper" (A2.G11 to A2.G19) at the end. Every number is computed in A2/A2_part2_numbers.py,
// in A2/A2_part2_chart_data.py or in the script of the picture. The arm of today is A2/A2_part2_arm.py.
const fs = require('fs'),
  path = require('path');
const NAME = 'Making it move';
const H = require('../lib/head.js')('A2', NAME, 2, 'A2_part2_title_picture.jpg');
const { D, pres, X, A, G, S, W, src, cap, opener, lines, cites } = H;
const rd = (f) => fs.readFileSync(path.join(__dirname, f), 'utf8');
const J = JSON.parse(rd('A2_part2_chart_data.json'));
const AMBER = 'B9770E'; // amber text on white
const E = 'A2_part2_eq_';
const ar = (s, a, b, c, d, col = X.INK, o = {}) => D.line(s, a, b, c, d, { arrow: true, w: 2.5, color: col, ...o });
// chart in the right column, with one key sentence below
const chart = (s, x, series, o) => lines(s, x, series, 5.7, 1.3, 7.03, o.h || 4.2, o);
const key = (s, t, y, h, o = {}) => {
  D.card(s, o.x ?? 5.7, y, o.w || 7.03, h);
  D.txt(s, t, { x: (o.x ?? 5.7) + 0.25, y, w: (o.w || 7.03) - 0.5, h, fontSize: o.fs || 18, valign: 'middle' });
};

// Every curve of a chart gets its own line style, so that the charts can also be read without colours (pptxgenjs has one style for all).
const dashes = async (file) => {
  const Z = require('module').createRequire(require.resolve('pptxgenjs'))('jszip'),
    z = await Z.loadAsync(fs.readFileSync(file)),
    style = ['solid', 'dash', 'sysDot', 'lgDashDot'];
  for (const k of Object.keys(z.files).filter((k) => /^ppt\/charts\/chart\d+\.xml$/.test(k))) {
    let x = await z.file(k).async('string'),
      i = 0;
    if (!x.includes('<c:scatterChart>')) continue;
    x = x.replace(/<c:ser>[\s\S]*?<\/c:ser>/g, (q) => q.replace(/<a:prstDash val="solid"\/>/, `<a:prstDash val="${style[i++ % 4]}"/>`));
    z.file(k, x);
  }
  fs.writeFileSync(file, await z.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
};

(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture A2, part 2', 'Mass, gravity, motors and feedback', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
Part 1 found out where the hand is and which joint angles bring it to the cup. In part 2 the arm gets a mass. It can sag, swing, shoot past the target, or arrive softly.

HOW A2 IS DIVIDED
Part 1: geometry, topics A2.1, A2.2, A2.3, A2.7, A2.8.
Part 2, this deck: motion, topics A2.4, A2.10, A2.5, A2.6, A2.9, in this order.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (A2.G11 to A2.G19) are for readers who want the derivations, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 220 minutes. The five topics need 45 + 25 + 70 + 25 + 15 = 180 minutes, the first slides 10, the exercise and the questions at the end 30. The minutes in the notes are for speaking and add up to about 185. The rest is for questions, for work with a pencil and for animations that are shown twice.

Suggested split over two sessions: first A2.4 and A2.10, then A2.5, A2.6 and A2.9.

SHORT VERSION (2 hours): the arm of today; from A2.4 the lever, inertia, the balance and gravity compensation; from A2.10 path and trajectory, and the trapezoid; A2.5 completely; from A2.6 the two slides on tracking. The exercise needs A2.5 and one slide of A2.6 (what the program knows about the weight).

Two later lectures continue here: A6 (feedback and stability) and C7 (optimal motion). A2.9 only shows what they are about.

WHAT THEY NEED: force, mass and speed from school. Torque was used in A2.8 and is repeated on the next slide.`,
  );
  H.roadmap(s, [
    ['A2.4', 'What does it take to move a mass?', 'Gravity, inertia, friction, and a simulator in three steps', '45 min', X.INK],
    ['A2.10', 'How do we get there without spilling?', 'Speed profiles, several points, straight lines and curves', '25 min', X.T],
    ['A2.5', 'How does the arm correct its mistakes?', 'Feedback: what P, I and D each do, shown on one arm', '70 min', X.A],
    ['A2.6', 'Why wait for the error?', 'Use what you know in advance, and put fast loops inside slow ones', '25 min', X.S],
    ['A2.9', 'What if one motor has two jobs?', 'A short look at controllers that weigh wishes and plan ahead', '15 min', AMBER],
  ]);

  // FIGURE A2_part2_opening_arm_of_today.png | A2/A2_part2_animations_arm.py today
  s = D.slide(
    'Text left',
    'The arm of today: one joint, one motor, one weight',
    [
      'This small arm goes through the whole lecture, and you will control it in the exercise.',
      'It has one joint. Its mass of 1.2 kg pulls at the **centre of mass**, the balance point of the arm, 0.30 m from the joint.',
      'The arm hangs down. **The task:** lift it to the horizontal line and hold it there.',
      'The motor does not accept an angle. It accepts a **torque**, a turning force. One newton metre (Nm) is about the weight of a 100 g chocolate bar at the end of a one-metre stick.',
    ],
    `THE ARM OF TODAY (3 min)
All curves about "the arm" in this lecture are computed with this one arm, and the Webots exercise uses the same one. That is why the numbers on the slides can be checked in the exercise.

Data: mass 1.2 kg, centre of mass 0.30 m from the joint, inertia about the joint 0.128 kg m², friction in the joint 0.1 Nm for each radian per second, motor limit 12 Nm. The controller runs every 2 milliseconds. Angle 0 is horizontal, −90° is hanging.

The chocolate bar: 0.100 kg × 9.81 m/s² = 0.98 N, times 1 m = 0.98 Nm. Pass a metre stick with a bar of chocolate taped to its end through the class. They feel one newton metre in their wrist.

Ask: "What would you tell the motor to do?" Collect answers. Most of them are a controller in words.`,
  );
  await H.fig(s, A + 'A2_part2_opening_arm_of_today.png', 'Drawing of the arm: joint with motor of at most 12 Nm, mass 1.2 kg with its centre 0.30 m from the joint, start hanging at −90 degrees, target horizontal at 0 degrees', {
    key: '**0° is the horizontal line.** Angles below it are negative.',
  });

  s = D.slide(
    'Text top',
    'From a wish to a turning motor',
    ['The upper row makes a **plan**. The lower row makes sure that the arm follows it: measure, compare, correct, many hundred times per second.'],
    `THE CONTROL LOOP (3 min)
This picture is the whole lecture. Come back to it at the start of every topic and point at the box.

Go through it with the cup: target = hand above the cup. Inverse kinematics gives the joint angles (part 1). The trajectory spreads the way over time. The controller compares plan and measurement and orders a torque. The motor delivers it, up to its limit. The arm moves as physics says. The sensors report what happened.

Ask: "Which boxes are programs, and which are things you can touch?" Violet and orange are programs. Motor and arm are things.

Two arrows go into the controller: what we want, and what we have. A2.5 is about the difference between them. In A2.6 a third arrow is added.`,
  );
  H.box(s, 'Task', 'hand above the cup', 0.9, 2.5, 2.6, 1.05, X.G, { fs: 19, fs2: 15 });
  H.box(s, 'Inverse kinematics', 'which joint angles? Part 1', 4.6, 2.5, 3.4, 1.05, X.T, { fs: 19, fs2: 15 });
  H.box(s, 'Trajectory', 'when to be where? A2.10', 9.1, 2.5, 3.3, 1.05, X.T, { fs: 19, fs2: 15 });
  H.box(s, 'Controller', 'compare and correct. A2.5', 0.9, 4.8, 3.3, 1.05, X.A, { fs: 19, fs2: 15 });
  H.box(s, 'Motor', 'makes the torque', 5.45, 4.8, 2.5, 1.05, X.P, { fs: 19, fs2: 15 });
  H.box(s, 'Arm', 'has mass. A2.4', 9.1, 4.8, 3.3, 1.05, X.DK, { fs: 19, fs2: 15 });
  ar(s, 3.53, 3.02, 4.57, 3.02);
  ar(s, 8.03, 3.02, 9.07, 3.02);
  D.line(s, 10.75, 3.58, 10.75, 4.15, { w: 2.5, color: X.INK });
  D.line(s, 10.75, 4.15, 2.55, 4.15, { w: 2.5, color: X.INK });
  ar(s, 2.55, 4.15, 2.55, 4.77);
  ar(s, 4.23, 5.32, 5.42, 5.32);
  ar(s, 7.98, 5.32, 9.07, 5.32);
  D.line(s, 10.75, 5.88, 10.75, 6.4, { w: 2.5, color: X.S });
  D.line(s, 10.75, 6.4, 2.55, 6.4, { w: 2.5, color: X.S });
  ar(s, 2.55, 6.4, 2.55, 5.88, X.S);
  D.txt(s, 'what we want', { x: 2.75, y: 3.79, w: 3, h: 0.3, fontSize: 16, bold: true });
  D.txt(s, 'what we have (sensors)', { x: 2.75, y: 6.04, w: 4, h: 0.3, fontSize: 16, bold: true, color: X.S });

  D.courseMap(
    'A2',
    `COURSE MAP (1 min)
Feedback returns in almost every lecture: motors (A4), wheels and drones (B1), touch (B3), walking (B4). The two direct continuations are A6 (feedback and stability) and C7 (optimal motion). Simulation has its own lecture, C2.

Moving an arm around obstacles is a different question, and it belongs to C5. Today the way is free, and we only decide how fast to go along it.`,
  );

  // ════════════════ A2.4
  D.section('A2.4 Dynamics, the intuition', 'A2.4');

  // FIGURE A2_part2_slide04_topic4_opener.gif | A2/A2_part2_animations_2d.py d1
  s = opener(
    'A2.4',
    'What does it take to move a mass?',
    ['Part 1 was about places and angles. From now on the arm has weight.', 'We ask in both directions: how much torque does a motion need, and which motion does a torque cause?'],
    'About 45 minutes',
    `Transition slide (1 min).
The animation is a double pendulum: two rods, no motor, only gravity. It follows the same laws as a robot arm whose motors are switched off.

Ask: "Can you guess where it will be in two seconds?" Hardly. A computer can, step by step, and on the simulator slides you will see how.`,
  );
  await D.fit(s, G + 'A2_part2_slide04_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a double pendulum swings and draws its path');

  // FIGURE A2_part2_slide05_topic4_g_*.png | A2/A2_part2_animations_3d.py
  s = D.slide(
    'Text top',
    'The same arm needs 0, 25 or 54 Nm to stand still',
    ['A UR5e arm holds three postures and does not move. Its shoulder motor still gives torque, although nothing happens that you could see. Straight up it is 0.1 Nm, rounded to 0.'],
    `STANDING STILL COSTS TORQUE (3 min)
Let a student hold a full water bottle: close to the chest, then with a stretched arm. Wait 60 seconds. The bottle did not get heavier.

The numbers come from the UR5e model in MuJoCo. The part of the arm that the shoulder motor carries has a mass of 13.3 kg in this model. The model gives the shoulder motor a limit of 150 Nm. With 5 kg in the hand the torques are 5, 54 and 99 Nm.

Ask: "What is different, if the weight is the same?" The answer is on the next slide.

A remark for students who know physics: work is force times way, and nothing moves, so no work is done on the arm. The motor still needs current for the torque, and the current heats it (A4). Some robots therefore have brakes that hold the joints when they rest.`,
  );
  for (const [i, p] of [
    ['up', 'Straight up', '0 Nm', 'With 5 kg in the hand: 5 Nm'],
    ['work', 'Working posture', '25 Nm', 'With 5 kg in the hand: 54 Nm'],
    ['out', 'Stretched out', '54 Nm', 'With 5 kg in the hand: 99 Nm'],
  ].entries()) {
    const x = 0.6 + i * 4.11,
      w = 3.91;
    D.card(s, x, 2.2, w, 4.0);
    await D.fit(s, A + `A2_part2_slide05_topic4_g_${p[0]}.png`, x + 0.2, 2.3, w - 0.4, 2.25, 'UR5e arm, posture: ' + p[1]);
    D.txt(s, p[1], { x: x + 0.25, y: 4.6, w: w - 0.5, h: 0.38, fontSize: 18, bold: true });
    D.txt(s, p[2], { x: x + 0.25, y: 4.98, w: w - 0.5, h: 0.62, fontSize: 34, bold: true, color: X.A, valign: 'middle' });
    D.txt(s, p[3], { x: x + 0.25, y: 5.68, w: w - 0.5, h: 0.36, fontSize: 16, color: X.G });
  }
  src(s, `Own calculation with the UR5e model in MuJoCo (${cites('menagerie')}). Torque of the shoulder motor, rounded.`);

  // FIGURE A2_part2_topic4_lever.gif | A2/A2_part2_animations_arm.py lever
  s = D.slide(
    'Text left',
    'Weight times horizontal distance',
    [
      'Gravity pulls straight down at the centre of mass. The torque at the joint is the weight times the **horizontal** distance between the axis of the joint and the centre of mass.',
      'Our arm weighs 11.77 N. Held out horizontally it needs 11.77 N × 0.30 m = 3.53 Nm.',
      'At 60° below the line the distance is only 0.15 m. The torque is half as large.',
      'Hanging down, the distance is zero, and so is the torque.',
    ],
    `THE LEVER (3 min)
Play the animation once without words. The dark line at the top is the horizontal distance. Watch the bar follow it.

Then go back to the three UR5e postures. Take the distance from the AXIS, a line, and not from a point in the joint. Straight up the centre of mass is 23 mm beside the middle of the joint, but only 1 mm from the axis: 13.3 kg × 9.81 m/s² × 0.0011 m = 0.14 Nm, which the last slide rounded to 0. Stretched out it is 41 cm: 13.3 × 9.81 × 0.412 = 53.8 Nm.

WEIGHT: 1.2 kg × 9.81 m/s² = 11.77 N. The horizontal distance is 0.30 m × cos(angle). At −60° the cosine is 0.5.

SAFETY: an arm without motor torque falls into the hanging posture if no brake holds it. Many real arms have brakes for this reason, but not every joint of every arm. Before anybody touches an arm: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).`,
  );
  await H.fig(s, G + 'A2_part2_topic4_lever.gif', 'Animation: the arm turns from hanging to horizontal; the horizontal distance and the torque of the weight grow together', {
    key: '**The posture decides.** Try it with a full bottle: close to your body, then with a stretched arm.',
  });

  // FIGURE A2_part2_slide06_topic4_inertia.gif | A2/A2_part2_animations_2d.py inertia
  s = D.slide(
    'Text left',
    'Inertia: the same push, a different answer',
    [
      'Weight is one reason why a motor needs torque. The second one is getting the mass to move, and to stop again.',
      'How strongly a body resists a change of its turning speed is called its **inertia**. The amount of mass counts, and even more its place: **twice as far from the joint, four times the inertia**.',
      'In the animation both arms have the same parts and get the same torque of 1.5 Nm. Gravity is switched off.',
    ],
    `INERTIA (3 min)
Swivel chair test: a student sits with stretched arms and a bottle in each hand. Turn the chair gently. Then the student pulls the bottles to the chest, and the chair turns faster.

THE NUMBERS: two links of 0.40 and 0.30 m, 2.0 and 1.2 kg, and 0.8 kg in the hand. Stretched, the shoulder feels an inertia of 0.87 kg m². Folded (elbow at 150°) it feels 0.24 kg m². After 1.5 seconds with 1.5 Nm the arms have turned 111° and 397°.

UNIT: kilogram times metre squared. The square is the "twice as far, four times" of the slide.

School knowledge: force = mass × acceleration. For turning: torque = inertia × turning acceleration. The next slides use this sentence.`,
  );
  await H.fig(s, G + 'A2_part2_slide06_topic4_inertia.gif', 'Animation: with the same torque a folded arm turns much further than a stretched arm', {
    key: 'After 1.5 s the stretched arm has turned by **111°** and the folded one by **397°**, more than one full turn.',
  });
  D.deeper(s, 'A2.G12', 'The inertia matrix');

  s = D.slide(
    'Text left',
    'A robot changes while it moves',
    [
      'The inertia at the shoulder depends on the elbow. Between stretched and folded it changes by a factor of more than four.',
      'So the same torque gives a slow start in one posture and a jump in another.',
      'A load in the hand changes the arm as well, and it counts a lot because it is far from the joint.',
      '**For engineers:** put heavy parts close to the base, and test a robot in its most difficult posture.',
    ],
    `INERTIA CHANGES (2 min)
Same two-link arm as before, with 0.8 kg in the hand. Values: 0.87, 0.83, 0.70, 0.53, 0.37, 0.24 and 0.20 kg m² for 0° to 180°. 0.87 / 0.20 = 4.3.

Ask: "Where would you mount the motor for the elbow?" Many arms drive distal joints with belts, so that the motors can sit near the base. The price is a longer drive train.

This slide explains a symptom at the end of A2.5: a controller that works in one posture and shakes in another.`,
  );
  s.addChart(pres.charts.BAR, [{ name: 'Inertia', labels: J.ib, values: J.iv }], {
    x: 5.7,
    y: 1.3,
    w: 7.03,
    h: 4.35,
    chartColors: ['5B51B8'],
    barGapWidthPct: 45,
    ...D.chartFonts,
    catAxisLabelFontSize: 14,
    valAxisHidden: true,
    valGridLine: { style: 'none' },
    showValue: true,
    dataLabelFormatCode: '0.00',
    dataLabelFontSize: 15,
    dataLabelPosition: 'outEnd',
    showTitle: true,
    title: 'Inertia felt by the shoulder (kg m²), for each elbow angle',
    titleFontSize: 15,
    titleColor: X.INK,
    showLegend: false,
    altText: 'Bar chart: the inertia at the shoulder falls from 0.87 kg m² with a stretched elbow to 0.20 with a folded one',
    objectName: 'Inertia at the shoulder',
  });
  key(s, '0° is stretched, 180° is folded. Two-link arm of part 1 with **0.8 kg in the hand**.', 5.8, 0.85, { fs: 16 });

  // FIGURE A2_part2_slide07_topic4_couple.gif | A2/A2_part2_animations_2d.py couple
  s = D.slide(
    'Text left',
    'Move one joint, and the others feel it',
    [
      'Stretch out your arm, keep the forearm loose and swing the upper arm. The forearm swings too, although you did not move your elbow.',
      'The same happens in a robot. In the animation only the shoulder is ordered to swing. On the left the elbow motor is off, and the forearm goes its own way.',
      'On the right the elbow keeps its angle. Its motor has to work for this in every swing.',
      'We say that the joints are **coupled**.',
    ],
    `COUPLING (2 min)
Do the arm test with the whole class first, then play the animation.

The shoulder swings 38° to each side, once every two seconds. The elbow motor needs up to 1.8 Nm to keep its angle. Gravity is switched off in this example, so all of it comes from the motion of the shoulder. The 1.8 Nm appear at the turning points. There the shoulder stands still for an instant, and its acceleration is largest.

TWO KINDS OF COUPLING: one comes from the acceleration of the other joint, the other one from speed. The first exists also at the moment when an arm starts from rest. In slow, gentle motions both are small.

WHY IT MATTERS: a controller for one joint sees these torques as a disturbance that it did not expect. A2.6 shows how a program can calculate them in advance.`,
  );
  await H.fig(s, G + 'A2_part2_slide07_topic4_couple.gif', 'Animation: the shoulder swings; on the left the free forearm swings by itself, on the right the elbow motor needs 1.8 Nm to keep the arm straight', {
    key: 'Standing still can be work: the elbow motor needs up to **1.8 Nm** only because the shoulder moves.',
  });
  D.deeper(s, 'A2.G11', 'The torques between joints');

  // FIGURE A2_part2_topic4_stickslip.gif | A2/A2_part2_animations_arm.py stick
  s = D.slide(
    'Text left',
    'Friction holds, then lets go',
    [
      '**Friction** works against every motion. Two parts that rest on each other hold more strongly than two parts that already slide.',
      'A block that is pulled slowly with a spring sticks, the spring gets longer, then the block jumps. This is **stick-slip**. You know the sound from doors and chalk.',
      'In a robot joint the controller acts like the spring: it pushes harder until the joint jumps. This makes very small motions difficult.',
    ],
    `FRICTION (3 min)
Bring chalk: hold it at a right angle to the board and push. The dotted line you get is stick-slip.

THE EXAMPLE: a block of 1 kg, a spring of 40 N/m, pulled with 4 cm per second. Friction coefficient 0.5 at rest and 0.3 while sliding. The block jumps about 12 cm every 3 seconds.

FRICTION IS THE LEAST KNOWN PART OF THE MODEL. It depends on temperature, load, grease and age, and it is different for each copy of the same robot. A good survey is Armstrong-Hélouvry, Dupont and Canudas de Wit (1994).

Friction also has a good side: it holds the cup in the gripper and the wheel on the road.`,
  );
  await H.fig(s, G + 'A2_part2_topic4_stickslip.gif', 'Animation: a block on a table is pulled slowly with a spring; it sticks, then jumps, again and again', {
    key: 'The green end moves evenly. The block jumps about **every 3 seconds**.',
    src: `Friction in machines, a survey: ${cites('armstrong1994')}. The example is our own calculation.`,
  });
  D.deeper(s, 'A2.G13', 'A model of friction');

  s = D.slide(
    'Text top',
    'Where does the torque of the motor go?',
    ['At every moment five parts together decide which torque a motor must give. This sum holds for each joint of an arm. Often some of the five are zero.'],
    `THE EQUATION OF MOTION IN WORDS (4 min)
Read it like a bill with five lines. The motor has to deliver the total.

1 Speeding up: inertia × acceleration.
2 Joints that push each other: when another joint speeds up, slows down or turns quickly.
3 Weight: weight × horizontal distance.
4 Pushing on something: the force that the HAND exerts on its surroundings, turned into a torque by the Jacobian of A2.8. If somebody pushes the hand instead, this part changes its sign.
5 Friction.

Any part can also be negative. When the arm comes down slowly, the weight helps the motor.

Ask: "A robot stands still with a stretched arm. Which boxes are not zero?" Weight, and perhaps friction, which can carry a part of it.

TWO DIRECTIONS
Inverse dynamics: motion given, torque wanted. For choosing motors and for control.
Forward dynamics: torque given, motion wanted. For simulation.`,
  );
  H.box(s, 'Torque of the motor', null, 0.6, 2.35, 12.13, 0.62, X.A, { fs: 20 });
  D.txt(s, '=', { x: 0.6, y: 2.97, w: 12.13, h: 0.45, fontSize: 26, bold: true, align: 'center', valign: 'middle' });
  [
    ['Speed up', 'inertia × acceleration', X.T],
    ['Coupling', 'other joints that move or speed up', X.S],
    ['Weight', 'weight × horizontal distance', X.OK],
    ['Pushing', 'the hand presses on something', X.P],
    ['Friction', 'against every motion', X.G],
  ].forEach((b, i) => {
    const x = 0.6 + i * 2.476;
    H.box(s, b[0], b[1], x, 3.45, 2.226, 1.35, b[2], { fs: 19, fs2: 15 });
    if (i < 4) D.txt(s, '+', { x: x + 2.226, y: 3.45, w: 0.25, h: 1.35, fontSize: 22, bold: true, align: 'center', valign: 'middle' });
  });
  [
    ['Motion known, torque wanted', '**Inverse dynamics.** Which motor do I need? What should the controller send?'],
    ['Torque known, motion wanted', '**Forward dynamics.** What will the arm do? Every simulator answers this question.'],
  ].forEach((b, i) => {
    const x = 0.6 + i * 6.18;
    D.card(s, x, 5.15, 5.95, 1.45);
    D.txt(s, b[0], { x: x + 0.25, y: 5.24, w: 5.45, h: 0.38, fontSize: 17, bold: true, color: X.T });
    D.txt(s, b[1], { x: x + 0.25, y: 5.64, w: 5.45, h: 0.85, fontSize: 16.5 });
  });
  D.deeper(s, 'A2.G11', 'The equation in symbols');

  s = D.slide(
    'Text left',
    'The same sum with the numbers of our arm',
    [
      'The arm is horizontal. **Holding** it costs 3.53 Nm for the weight.',
      'Now it also has to speed up by 20 rad/s²: in each second the turning speed would grow by 20 radians per second.',
      'Inertia × acceleration: 0.128 × 20 = 2.56 Nm.',
      '**Upwards** the two add up: 6.09 Nm. **Downwards** the weight helps, and only 0.97 Nm are left for the motor.',
      'The rest up to 12 Nm is the reserve for corrections.',
    ],
    `THE SUM WITH NUMBERS (3 min)
Let the class calculate the second bar before you show it.

3.53 + 2.56 = 6.09 Nm. That is 51% of what the motor can give. Downwards: 3.53 − 2.56 = 0.97 Nm.

With all 12 Nm the arm could speed up by (12 − 3.53) / 0.128 = 66 rad/s² upwards. Friction is left out, because the arm has just started and is still slow.

INERTIA: 0.128 kg m² for this arm, about its joint. It comes from the world file of the exercise.

Motor choice in practice looks like this: take the worst posture, the heaviest load and the largest acceleration, add them, and keep a reserve. Lecture A4 does it with a real data sheet.`,
  );
  {
    const x0 = 5.95,
      k = 6.45 / 12;
    D.txt(s, 'Torque of the motor at the horizontal line', { x: x0, y: 1.35, w: 6.6, h: 0.35, fontSize: 16, bold: true });
    [
      ['Hold still', [[3.53, X.G, 'weight 3.53']], '3.53 Nm'],
      ['Speed up, upwards', [[3.53, X.G, 'weight 3.53'], [2.56, X.T, 'speed up 2.56']], '6.09 Nm'],
      ['Speed up, downwards', [[0.97, X.G, '']], '0.97 Nm'],
    ].forEach((b, i) => {
      const y = 1.95 + i * 1.32;
      D.txt(s, `**${b[0]}:** ${b[2]}`, { x: x0, y, w: 6.4, h: 0.36, fontSize: 17 });
      s.addShape(S.rect, { x: x0, y: y + 0.42, w: 6.45, h: 0.55, fill: { color: X.LT }, line: { type: 'none' }, objectName: 'Motor limit 12 Nm' });
      let x = x0;
      b[1].forEach((q) => {
        s.addText(q[2], { shape: S.rect, x, y: y + 0.42, w: q[0] * k, h: 0.55, fill: { color: q[1] }, color: X.W, fontSize: 14, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: q[2] || 'rest of the weight' });
        x += q[0] * k;
      });
    });
    D.line(s, x0 + 6.45, 2.2, x0 + 6.45, 5.7, { w: 2.5, color: X.A });
    D.txt(s, 'limit of the motor: 12 Nm', { x: x0 + 3.2, y: 5.78, w: 3.3, h: 0.35, fontSize: 16, bold: true, color: X.A, align: 'right' });
  }

  s = D.slide(
    'Text left',
    'A simulator repeats three small steps',
    [
      'A simulator turns the question round: the torques are known, the motion is wanted.',
      'It cuts time into short pieces, the **time steps**, for example 0.002 s. In each piece it does the three things on the right.',
      'Webots and MuJoCo work in this way, with many bodies at once. They also calculate what happens when things touch.',
    ],
    `A SIMULATOR IN THREE STEPS (3 min)
Point at the balance two slides back: step 1 is that sum, solved for the acceleration.

Quick check: what happens if step 1 leaves out friction? The simulated arm swings longer than the real one. A simulator knows only what we put in.

SPEED: a simple loop like this one for a pendulum makes many million steps per second, even in plain Python (more than 10 million on the computer used for these slides). That is why a robot can practise a year in a day. Real simulators with contacts are slower. Lectures C2 and D2 come back to this.

The names of the three steps in books: compute forward dynamics, integrate the acceleration, integrate the speed.`,
  );
  [
    ['1', 'Acceleration', 'Add up all torques. Divide by the inertia.', X.T],
    ['2', 'Speed', 'New speed = old speed + time step × acceleration', X.A],
    ['3', 'Position', 'New angle = old angle + time step × speed', X.S],
  ].forEach((b, i) => {
    const y = 1.45 + i * 1.55;
    D.card(s, 5.7, y, 6.3, 1.2);
    D.dot(s, 5.95, y + 0.28, 0.64, b[3], b[0], { fs: 22 });
    D.txt(s, b[1], { x: 6.85, y: y + 0.12, w: 5.0, h: 0.42, fontSize: 21, bold: true, color: b[3] });
    D.txt(s, b[2], { x: 6.85, y: y + 0.58, w: 5.0, h: 0.5, fontSize: 17 });
    if (i < 2) ar(s, 8.85, y + 1.22, 8.85, y + 1.52);
  });
  D.line(s, 12.0, 5.15, 12.55, 5.15, { w: 2.5, color: X.INK });
  D.line(s, 12.55, 5.15, 12.55, 2.05, { w: 2.5, color: X.INK });
  ar(s, 12.55, 2.05, 12.03, 2.05);
  D.txt(s, '**And again,** 500 times for each second.', { x: 5.7, y: 6.0, w: 7.0, h: 0.4, fontSize: 18, align: 'center' });
  D.deeper(s, 'A2.G13', 'The same as a program');

  // FIGURE A2_part2_topic4_three_steps.png | A2/A2_part2_animations_arm.py steps
  s = D.slide(
    'Text left',
    'Three steps with a pencil',
    [
      'A mass hangs on a light rod of 1 m. We let it go at 50° and calculate with a large time step of 0.1 s.',
      'For this pendulum, step 1 is: acceleration = −9.81 × sin(angle). At 50° this gives −7.51 rad/s².',
      '**New speed:** 0 − 0.1 × 7.51 = −0.75 rad/s.',
      '**New angle:** 0.1 s × 0.75 rad/s = 0.075 rad = 4.3°. From 50° this leads to 45.7°.',
      'Now do the second row yourself.',
    ],
    `WITH A PENCIL (4 min)
Give the class two minutes for row 2. They need a calculator with sine in degrees.

Row 2: −9.81 × sin(45.7°) = −7.02. Speed −0.751 − 0.702 = −1.45. Angle: 0.1 × 1.45 = 0.145 rad = 8.3°, so 45.7° − 8.3° = 37.4°.

One radian is 57.3°, as in part 1.

WHY MINUS: the angle is measured from the hanging position, and gravity pulls the mass back to zero.

Students who can do this have understood what a physics engine does. The rest is speed, contacts and many joints.`,
  );
  await H.fig(s, A + 'A2_part2_topic4_three_steps.png', 'Drawing: a pendulum at 50, 45.7, 37.4 and 25.6 degrees after three time steps of 0.1 s');
  D.table(
    s,
    [
      ['Step', 'Acceleration', 'New speed', 'New angle'],
      ['1', '−7.51 rad/s²', '−0.75 rad/s', '45.7°'],
      ['2', '−7.02 rad/s²', '−1.45 rad/s', '37.4°'],
      ['3', '−5.95 rad/s²', '−2.05 rad/s', '25.6°'],
    ],
    { x: 5.7, y: 4.75, w: 7.03, colW: [0.9, 2.25, 2.05, 1.83], fs: 17, rowH: 0.45 },
  );

  // FIGURE A2_part2_slide11_topic4_euler.gif | A2/A2_part2_animations_2d.py euler
  s = D.slide(
    'Text left',
    'A careless simulator makes energy out of nothing',
    [
      'During one time step the program pretends that the speed stays the same. The small mistakes can add up.',
      'Both programs use steps of 0.03 s. They differ in one point: whether step 3 uses the **old** speed or the **new** one.',
      'With the old speed the pendulum swings higher and higher, until it turns over the top.',
      '**A habit:** halve the time step and run again. If the result changes more than you can accept, the step was too large.',
    ],
    `TIME STEPS (3 min)
"Simple step" uses the old speed for the position. "Swapped step" uses the new one. No line is added, two lines change places.

Numbers for the old speed, step 0.03 s: the energy grows to 166% after 2 s, 259% after 4 s and 499% after 8 s. The pendulum started at 50°. To reach the top it needs 560%. It has this energy after 9.45 s, and it passes the top after 10.29 s. With the new speed the energy stays between 96% and 105%.

With a step of 0.002 s the careless version gains 15% in 8 s. Better, and still wrong.

HOW MUCH CHANGE IS ACCEPTABLE depends on the question. Decide it before the test, for example: "the angle after 5 s must agree within 1°."

THE WARNING FOR LATER: a learning program finds such mistakes and uses them. A simulated robot that jumps to the ceiling is usually a sign of this kind of error.

The names of the two methods and the reason are in Go deeper and in C2.1.`,
  );
  await H.fig(s, G + 'A2_part2_slide11_topic4_euler.gif', 'Animation: two simulated pendulums; the energy of the left one grows until it turns over the top, the right one keeps swinging', {
    key: 'Both programs use the same physics. **The left one is wrong,** and its picture still looks real.',
  });
  D.deeper(s, 'A2.G13', 'Time steps');

  // FIGURE A2_part2_slide12_topic4_comp.gif | A2/A2_part2_animations_3d.py comp
  s = D.slide(
    'Text left',
    'Gravity compensation: an arm that seems to weigh nothing',
    [
      'A program can measure the joint angles and calculate the torque of the weight: weight × horizontal distance.',
      'If the motors give exactly this torque, an arm at rest stays at rest, in every posture. This is called **gravity compensation**.',
      'You can lead it with one finger, and the robot can record the motion. If you let go while it moves, it goes on until friction stops it.',
      'The program must know the masses. If it does not know about a tool in the hand, the arm sinks.',
    ],
    `GRAVITY COMPENSATION (3 min)
Left: motors without torque, the arm falls. Right: at every moment the motors carry the weight that the model predicts for the present posture. The joints of both arms have the same friction. The orange arrow is a finger that pushes with 6 to 11 newtons.

Nothing pulls the arm back to its old place, because there is no target in this program. An arm at rest stays at rest. An arm that moves goes on until friction stops it: after the first push the hand travels 7 cm more in half a second. If the arm should stay where a person lets go, the program needs a small brake as well (B2.5).

Ask: "What does the arm do if the model assumes an empty hand, but the hand holds a 1 kg tool?" It sinks. "And if the model assumes a tool that is not there?" It rises by itself, as far as friction lets it. That is why a robot asks for the payload before it lets you guide it.

SAFETY: who leads an arm by hand touches a machine whose motors work. In this course we do it only in the simulation. On a real arm use only the function that the maker has built in for this, with a trained person and after a risk assessment (E3.1). A program of your own is not such a function. Before anybody mounts a tool or touches a real arm: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).

Inertia and friction remain. A heavy arm still feels heavy when you want to start or stop it quickly.

The arm "floats" only as well as the friction and the model allow. This idea returns in A2.6 as the most useful piece of knowledge a controller can have.`,
  );
  await H.fig(s, G + 'A2_part2_slide12_topic4_comp.gif', 'Animation: without torque a UR5e arm falls; with gravity compensation it stays in place, and after a push it moves on until friction stops it', {
    key: 'Left: motors off. Right: the motors carry **exactly the weight**. The arrow is a finger that pushes.',
    src: `Theory: ${cites('takegaki1981')}. Own simulation, UR5e model from ${cites('menagerie')}.`,
  });
  D.deeper(s, 'A2.G17', 'More than the weight');

  // ════════════════ A2.10
  D.section('A2.10 Trajectories', 'A2.10');

  // FIGURE A2_part2_slide13_topic10_opener.gif | A2/A2_part2_animations_3d.py d2
  s = opener(
    'A2.10',
    'How do we get there without spilling?',
    ['Inverse kinematics gives the angles at the goal. An arm that is sent there at once will jerk.', 'So we also plan **when** to be where.'],
    'About 25 minutes',
    `Transition slide (1 min).
The hand moves over a box and back. The small balls mark the plan at equal times: close together at the ends, wide in the middle.

Ask: "Who has carried a full plate of soup? What did you do at the start and at the end?" Everybody slows down before the table. That is trajectory planning.

This topic comes before feedback, because the controller of A2.5 needs something to follow. Finding a way around obstacles is a different question (C5). Here the way is free.`,
  );
  await D.fit(s, G + 'A2_part2_slide13_topic10_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a UR5e arm moves its hand along a curve; small balls mark the plan at equal times');

  // FIGURE A2_part2_topic10_path_trajectory.gif | A2/A2_part2_animations_arm.py path
  s = D.slide(
    'Text left',
    'A path says where, a trajectory also says when',
    [
      'A **path** is a line in space: the points that the hand passes. It says nothing about speed.',
      'A **trajectory** adds the time: where the hand has to be at every moment.',
      'Both balls follow the same path and arrive together. The second one starts and stops gently.',
      'A motor needs the trajectory, because acceleration costs torque.',
    ],
    `PATH AND TRAJECTORY (2 min)
The dots are placed at equal times. Equal gaps mean even speed. Close dots mean slow, wide gaps mean fast.

Example from daily life: the route on a map is a path. The timetable of a train is a trajectory.

PREDICT FIRST (for the next slide): a weight hangs on a rope below a carriage. The carriage moves one metre in 2.5 seconds, three times, with the speed profiles A, B and C. Let everybody write down the order: smallest swing, middle, largest. Most people get the smallest one right and the other two wrong.`,
  );
  await H.fig(s, G + 'A2_part2_topic10_path_trajectory.gif', 'Animation: two balls follow the same curved path, one at even speed, one with a gentle start and stop; dots mark equal times', {
  });
  // FIGURE A2_part2_topic10_three_profiles.png | A2/A2_part2_animations_arm.py profiles
  D.img(s, A + 'A2_part2_topic10_three_profiles.png', 5.7, 4.92, 7.03, (7.03 * 330) / 1240, 'Three speed curves for the same way in the same time: A starts and stops at once, B has short ramps, C is a smooth bell');
  D.card(s, 0.6, 5.2, 4.75, 1.59);
  D.txt(s, '**Predict:** a weight hangs on a rope below a crane that moves with A, B or C. Which one leaves the smallest swing?', { x: 0.82, y: 5.2, w: 4.35, h: 1.59, fontSize: 17, valign: 'middle' });

  // FIGURE A2_part2_slide14_topic10_swing.gif | A2/A2_part2_animations_2d.py swing
  s = D.slide(
    'Text left',
    'Same way, same time, different swing',
    [
      'A carriage moves 1 m in 2.5 s. A weight hangs below it on a rope of 0.5 m.',
      'Every sudden change of speed makes it swing. The same happens to soup in a plate.',
      'The smooth profile C wins **here**. With other times the order changes, because the load has a rhythm of its own: this one needs 1.4 s for one swing.',
      'So test the motion with the real load.',
    ],
    `SWINGING LOADS (3 min)
Computed with a small damping of the rope. In the picture from top to bottom: A, B, C. Profile B, a trapezoid with short ramps, is worse than the hard start A in this case. That surprises most classes, and it is a good reason to be careful with rules of thumb.

OTHER TIMES for the same metre (hard start, short ramps, minimum jerk):
1.5 s: 6°, 19°, 47°. 2.0 s: 25°, 16°, 20°. 3.0 s: 6°, 5°, 4°. 3.5 s: 14°, 11°, 4°.
At 1.5 s the "gentle" profile is the worst, because it needs a large acceleration: 2.6 m/s² after one fifth of the time, and the same as braking after four fifths. This fits the rhythm of the load.

ENGINEERS USE THE RHYTHM: a ramp that lasts exactly one swing (1.4 s here) leaves no swing in this model, if the move is long enough for two such ramps. In a move of 4 s: 12° with ramps of 0.3 s, 0° with ramps of 1.42 s. The general method is called input shaping (Singer and Seering, 1990).`,
  );
  await H.fig(s, G + 'A2_part2_slide14_topic10_swing.gif', 'Animation: a carriage with a hanging weight moves one metre with three speed profiles; 14, 21 and 2 degrees of swing are left', {
    key: 'Left over after the stop: **A 14°, B 21°, C 2°**.',
    src: `Own calculation. Moves that cancel the swing are called input shaping: ${cites('singer1990')}.`,
  });

  // chart: tt, trv
  s = D.slide(
    'Text left',
    'The trapezoid: speed up, cruise, slow down',
    [
      'The usual profile of machines has three parts. Speed up evenly, keep the top speed, slow down evenly. The speed curve looks like a **trapezoid**.',
      'Two numbers are enough: the top speed and the acceleration that the motors allow.',
      '**Example:** 1 m with 0.5 m/s and 1 m/s². Speeding up takes 0.5 s and covers 0.125 m. Slowing down is the same. The other 0.75 m at 0.5 m/s take 1.5 s.',
      'Together: 0.5 + 1.5 + 0.5 = 2.5 s.',
    ],
    `TRAPEZOID (3 min)
The area under the speed curve is the way. Let the class check it: rectangle 1.5 s × 0.5 m/s = 0.75 m, and two triangles of 0.125 m each. Together 1 m.

For the students: distance while speeding up = ½ × acceleration × time² = ½ × 1 × 0.25 = 0.125 m.

This is the profile behind the command "move to" of many machine controllers. You give a speed and an acceleration, and the controller works out the rest.

Ask: "What happens at 0.1 m?" The hand never reaches 0.5 m/s. Next slide.`,
  );
  chart(s, J.tt, [['Speed', J.trv, 'a']], { title: 'Speed of the hand (m/s), 1 m in 2.5 s', lo: 0, hi: 0.6, unit: 0.1, fmt: '0.0', alt: 'Speed curve: rises for 0.5 s, stays at 0.5 m/s for 1.5 s, falls for 0.5 s' });
  key(s, 'The area under the curve is the way: 0.125 + 0.75 + 0.125 = **1 m**.', 5.65, 0.9);

  s = D.slide(
    'Text left',
    'Short moves never reach the top speed',
    [
      'The same limits, three distances. At 0.25 m the hand reaches 0.5 m/s for one instant. At 0.10 m it has to slow down before that. The curve is a triangle: half of the way up, half of it down.',
      '**Time of a triangle** = 2 × √(way ÷ acceleration). For 0.10 m: 2 × √0.1 = 0.63 s, a quarter of the time for one metre.',
      'Robots that pick and place small things make many short moves. For them a higher top speed changes nothing. More acceleration does.',
    ],
    `SHORT MOVES (2 min)
Where the formula comes from: the move starts and ends at rest, and braking is as strong as speeding up. Half of the way is covered while speeding up: way/2 = ½ × acceleration × time². So this half takes √(way / acceleration), and the whole move twice as long. For 0.1 m: 0.63 s, top speed 0.32 m/s.

At 0.25 m the triangle is just complete: 0.5 s up, 0.5 s down.

READING DATA SHEETS: a data sheet prints the top speed in large letters. For short moves ask for the acceleration, and for the time of a standard cycle.

Ask: "A robot needs 1.0 s for 0.25 m. We double the top speed. How long now?" Still 1.0 s. "And if we double the acceleration?" 0.75 s: 0.25 s up, 0.25 s at top speed, 0.25 s down.`,
  );
  chart(s, J.sm, [['1 m', J.sm100, 'g'], ['0.25 m', J.sm25, 't'], ['0.10 m', J.sm10, 'a']], { title: 'Speed of the hand (m/s) for three distances', lo: 0, hi: 0.6, unit: 0.1, fmt: '0.0', x1: 2.5, alt: 'Speed curves for 1 m, 0.25 m and 0.10 m with the same limits; the short moves are triangles' });
  key(s, '**Four times the way, 2.5 times the time:** 0.25 m takes 1.0 s, 1 m takes 2.5 s.', 5.65, 0.9);
  D.deeper(s, 'A2.G14', 'Formulas for all distances');

  s = D.slide(
    'Text left',
    'Minimum jerk: no sudden change of force',
    [
      'The trapezoid has four corners. At each one the acceleration jumps, and so does the torque. This can make gears and loads shake.',
      '**Jerk** tells how fast the acceleration changes. The profile with the least jerk on the whole way is a smooth bell.',
      'When people move a hand from one point to another on a table, its speed curve is close to this bell.',
      'The cost is a higher speed in the middle: 0.75 m/s instead of 0.5 m/s.',
    ],
    `MINIMUM JERK (3 min)
Everybody moves a finger quickly from one corner of the desk to the other. Slow, fast, slow, without thinking about it.

Flash and Hogan (1985) compared recorded hand movements in a plane with the curve of least jerk and found good agreement for movements between two points. They do not claim that the brain computes a jerk.

NUMBERS: the peak speed is 1.875 times the average speed. 1 m in 2.5 s is 0.4 m/s on average, so 0.75 m/s. The largest acceleration is 0.92 m/s², close to the 1 m/s² of the trapezoid.

Many motion controllers offer a middle way: a trapezoid with rounded corners, called S-curve. It is in Go deeper.`,
  );
  chart(s, J.tt, [['Trapezoid', J.trv, 'a'], ['Minimum jerk', J.mjv, 's']], { title: 'Speed of the hand (m/s), 1 m in 2.5 s', lo: 0, hi: 0.8, unit: 0.2, fmt: '0.0', alt: 'Speed curves of trapezoid and minimum jerk for the same way and time; the second is a smooth bell with a peak of 0.75 m/s' });
  key(s, 'Same way, same time, and **no corners**.', 5.65, 0.75);
  src(s, `Hand movements between two points: ${cites('flash1985')}.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'A2.G14', 'The polynomial');

  // FIGURE A2_part2_slide17_topic10_jc.gif | A2/A2_part2_animations_2d.py jc
  s = D.slide(
    'Text left',
    'Even in the joints, or straight in the room?',
    [
      'Between two points a robot can move in two ways.',
      '**In the joints:** at each moment every joint has done the same share of its way. The hand follows a curve.',
      '**On a line:** the hand goes straight. The program computes the joint angles for every point, and the joints have to turn unevenly, here with up to 125° per second instead of 76°.',
      'A line can also lead through an awkward posture (A2.8) or out of reach, although both ends are fine.',
    ],
    `JOINT MOVE OR LINEAR MOVE (3 min)
Industrial robots have a command for each. On a UR arm they are called MoveJ and MoveL.

Numbers from the animation: both moves take the same time. The hand travels 1.08 m or 0.92 m. The fastest joint turns with 76° or 125° per second.

Both moves use the smooth profile of the last slide, over the angles on the left and over the line on the right.

RULE FOR PRACTICE: in free space take the joint move. It needs no inverse kinematics on the way. So it may pass through a singular posture without harm: a joint move of the elbow from +30° to −30° goes through the stretched arm. Check the joint limits, and check that the curve of the hand and of the elbow is free. Close to things, along an edge, or into a hole, take the line.

Ask: "You want to pull a drawer open. Which one?" The line. "And to put the arm back into its rest position?" The joints.

A line in the room is planned at many small points, one for each cycle of the controller.`,
  );
  await H.fig(s, G + 'A2_part2_slide17_topic10_jc.gif', 'Animation: on the left the joints turn evenly and the hand follows a curve, on the right the hand follows a straight line', {
    key: 'The straight way is **shorter for the hand** and harder for the joints.',
  });

  s = D.slide(
    'Text left',
    'Through several points without stopping',
    [
      'A real task has points on the way: over the edge of the box, past the camera, down to the shelf.',
      'The arm could stop at each of them. Then the motors must slow down and start again every time.',
      'A **spline** is one smooth curve through all points, put together from simple pieces. Here it needs a top speed of 1.1 rad/s instead of 1.5.',
      '**Check the curve, too.** This one goes up to 1.04 rad, although the highest point is 0.90. It hits a wall at 1.0.',
    ],
    `SEVERAL POINTS (3 min)
One joint, four points at 0, 1, 2 and 3 seconds: 0, 0.8, 0.9 and 0.2 rad. The spline is a cubic spline with speed zero at both ends. The other curve is three separate minimum-jerk moves.

In Python it is one line: CubicSpline(times, points, bc_type='clamped') from SciPy.

BLENDING is the other solution: industrial controllers cut the corner within a radius that you choose. The hand passes near the point and does not touch it. For most points on the way this is good enough. Drivers do the same in a bend.

LEARNED CONTROLLERS often output the next points of a motion in one packet, several times per second (D3). Joining one packet smoothly to the next is the same problem again.`,
  );
  chart(s, J.vt, [['Spline', J.vs, 's'], ['Stop at every point', J.vst, 't'], ['Wall', J.vt.map(() => 1.0), 'a']], { h: 4.4, title: 'Angle of one joint (rad) through four points', lo: 0, hi: 1.2, unit: 0.2, fmt: '0.0', alt: 'The spline rises to 1.04 rad between two points and passes a wall at 1.0 rad; the motion with stops stays at 0.9 rad or below' });
  key(s, 'The points are safe. The curve **between** them is not.', 5.85, 0.75);
  D.deeper(s, 'A2.G14', 'Polynomials and splines');

  s = D.slide(
    'Title only',
    'Which motion should I take?',
    null,
    `WHICH ONE (2 min)
A slide to print. Read the first column aloud and let the class answer.

Row 1: this is what "move to" does in many controllers.
Row 2: smooth profiles help for most loads, but the crane has shown that the time matters. Test with the real load.
Row 3: check the whole curve for walls, speed and acceleration.
Row 4: check the whole line for reach and singular postures before the robot starts.

Whatever you choose: if the calculated torque is larger than the motor can give, the arm cannot follow, and no controller in the next topic can repair that. Then take more time. How much time a slower motion saves in torque is in Go deeper (time scaling).`,
  );
  D.table(
    s,
    [
      ['You have', 'Take', 'And check'],
      ['**Free space, one goal**', 'Joint move with a trapezoid', 'Is the time limited by speed or by acceleration?'],
      ['**Liquids, hanging or fragile things**', 'A smooth profile, such as minimum jerk', 'Does the load swing in its own rhythm?'],
      ['**Points on the way**', 'A spline, or rounded corners', 'The curve between the points'],
      ['**An edge, a hole, a drawer**', 'A straight line of the hand', 'Reach and awkward postures along the line'],
      ['**A motion that is too fast**', 'The same path in more time', 'Torque of every motor against its limit'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.7, 4.2, 4.23], fs: 18, rowH: [0.5, 0.86, 0.86, 0.86, 0.86, 0.86] },
  );
  D.deeper(s, 'A2.G14', 'Time scaling');

  // ════════════════ A2.5
  D.section('A2.5 Feedback and PID', 'A2.5');

  // FIGURE A2_part2_slide19_topic5_opener.gif | A2/A2_part2_animations_3d.py d3
  s = opener(
    'A2.5',
    'How does the arm correct its mistakes?',
    ['A plan never fits the world exactly. The load is heavier, the joint has friction, somebody touches the arm.', 'The answer is a loop with three helpers. Their names are P, I and D.'],
    'About 70 minutes',
    `Transition slide (1 min).
This is the most important topic of part 2, and the exercise is about it. Take your time. Each of the three letters gets its own animation with the same arm.

A stick on a finger is a good start: everybody can balance it with open eyes. With closed eyes it falls after a second. Same person, same muscles. What is missing is feedback.

PID controllers are used far beyond robots. In a survey by the company Honeywell around the year 2000, with 11,600 controllers in 18 refineries, chemical plants and paper mills, about 97% of the controllers in a plant were PID (Desborough and Miller, 2002).`,
  );
  await D.fit(s, G + 'A2_part2_slide19_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a controller brings a measured value to its target');

  // FIGURE A2_part2_topic5_open_loop.gif | A2/A2_part2_animations_arm.py loops
  s = D.slide(
    'Text left',
    'Open loop: send the torque and hope',
    [
      'We know the weight of our arm. At the horizontal line it needs 3.53 Nm. So we order 3.53 Nm, all the time, and do not look at the arm.',
      'On the left everything is as calculated. The arm stays.',
      'In the middle the load is **100 g heavier**. The arm falls.',
      'On the right it is **100 g lighter**. The arm turns over the top and keeps turning.',
      'Acting without looking at the result is called **open loop**.',
    ],
    `OPEN LOOP (3 min)
Let the class predict first: 100 g is one twelfth of the mass. Most people expect a small error.

What happens: the heavier arm falls to −41° and swings around −30°, where the smaller lever fits the ordered torque. The lighter arm is pushed over the top, because the torque is constant and the weight cannot stop it any more. After 3 s it has turned more than eight times, far off the scale of the small curve. A small mistake in the model becomes a large mistake in the position.

OPEN LOOP IS NOT ALWAYS WRONG. A toaster runs for two minutes and does not look at the bread. A stepper motor counts steps. It works when nothing unexpected can happen, or when mistakes do not matter.

Joints of mobile robots have the same problem: "drive 2 seconds with half power" ends in a different place each time (A1).`,
  );
  await H.fig(s, G + 'A2_part2_topic5_open_loop.gif', 'Animation: three arms get the same constant torque; the one with the planned load stays, the heavier one falls, the lighter one turns over the top', {
    key: 'A mistake of **100 g** in the plan, and the arm is lost.',
  });

  // FIGURE A2_part2_topic5_closed_loop.gif | A2/A2_part2_animations_arm.py loops
  s = D.slide(
    'Text left',
    'Closed loop: measure, compare, correct',
    [
      'The same three arms and the same 3.53 Nm. Now a program also measures the angle, 500 times per second, and corrects the torque.',
      'It needs one number: **error = target − measured angle**. Too low gives a positive error, too high a negative one.',
      'This is **feedback**: the result comes back and changes the next action. The loop is **closed**.',
      'The program does not know what the load weighs. It only sees the error, and that is enough.',
    ],
    `FEEDBACK (3 min)
Same start and same loads as on the slide before. The heavier and the lighter arm leave the line by 1° at most, and come back.

The correction in this animation is a PID controller with Kp = 20, Ki = 40, Kd = 3. The next slides build it, one letter at a time.

SIGN: target minus measured. If somebody writes measured minus target, the correction pushes away from the target. That is the most frequent accident with a new controller, and it is the first row of the symptom table.

Feedback also has a cost: it needs a sensor, and it can make a system swing. Both will be seen in this topic.`,
  );
  await H.fig(s, G + 'A2_part2_topic5_closed_loop.gif', 'Animation: the same three arms with feedback; all three stay at the line, with at most one degree of error', {
    key: 'Same mistake of 100 g. With feedback the arm is off by **at most 1°**.',
  });

  // FIGURE A2_part2_topic5_p_bars.gif | A2/A2_part2_animations_arm.py pbars
  s = D.slide(
    'Text left',
    'P: a spring between the arm and the target',
    [
      'The simplest rule: the larger the error, the stronger the push. This is a spring. Pull it twice as far, and it pulls twice as hard.',
      '**P torque = Kp × error**',
      'P stands for **proportional**. Kp is a number that we choose, called a **gain**: the stiffness of the spring.',
      'We take Kp = 20 Nm for each radian. At 30° of error (0.52 rad) P pushes with 10.5 Nm, at 15° with half of that.',
      'Watch the orange bar: at the line it is zero, and above the line it pulls down.',
    ],
    `P (4 min)
Real rubber bands are the best prop: tie one between a stick and a fixed point, and let the stick hang.

Read the animation with the class. Left: the arm with a drawn spring. Right, top: who pushes how hard at this moment. Right, bottom: the angle over time. It runs four times slower than real life.

30° = 0.524 rad, times 20 = 10.5 Nm. In degrees: 20 Nm per radian is 0.35 Nm per degree.

Ask while it runs: "When is the P bar zero?" At the line, and only there. "Does the arm stop there?" No, it is fast and flies past. Two problems are visible already: it swings, and in the middle of its swing it is too low. The next slide takes the second problem first.`,
  );
  await H.fig(s, G + 'A2_part2_topic5_p_bars.gif', 'Animation: the arm on a spring swings; bars show the torque of P and of the weight', {
    key: 'P looks only at the **error of this moment**.',
  });

  s = D.slide(
    'Text left',
    'Why P stops below the line',
    [
      'The swing dies out slowly. The arm comes to rest where **P and the weight are equal**. Look at the bars.',
      'At the line the error is zero, so P gives nothing. But the weight still pulls with 3.5 Nm. The arm sinks.',
      'It sinks until the spring is stretched enough to carry the weight. With Kp = 20 this happens 10° below the line.',
      'This is the **final error**, or steady-state error. P alone cannot avoid it: without an error it has no torque.',
    ],
    `THE FINAL ERROR (4 min)
The formula is the only one on this slide. Do it on the board first: Kp × error = weight torque, so error = weight torque / Kp.

3.53 / 20 = 0.177 rad, and 0.177 × 57.3 = 10.1°. The exact value is 9.96°, because the lever is a little shorter when the arm hangs below the line (cos 10° = 0.985). In Webots we measured 10.0°.

A kitchen scale works like this: a spring that goes down until it carries the apples. There the "error" is the measurement.

Ask: "When does P have no final error?" When nothing pulls at the arm: a joint with a vertical axis, a wheel on flat ground, or an arm in space. Friction can also stop it early.`,
  );
  await H.fig(s, G + 'A2_part2_topic5_p_bars.gif', 'The same animation: the arm on a spring, with bars for the torque of P and of the weight');
  H.formula(s, E + 'saglong', 'The pull of the spring equals the torque of the weight. **e** is the error in radians.', 5.7, 5.45, 7.03, 1.15, { fs: 19, split: 4.5, size: 14 });

  // FIGURE A2_part2_slide21_topic5_p.gif | A2/A2_part2_animations_2d.py p
  s = D.slide(
    'Text left',
    'A stiffer spring sags less, and swings faster',
    [
      'Twice the gain, half the error: 10° with Kp = 20, 5° with 40, 2° with 100. It gets small, but never zero.',
      'So why not take 1,000? The motor sets the first limit. At the start the error is 90°. With Kp = 20, P asks for 31 Nm, and the motor gives 12.',
      'The second limit is the swing. A stiffer spring swings faster, and every small error of the sensor is multiplied by the same large number.',
      'We need something that stops the swinging.',
    ],
    `MORE GAIN (3 min)
Dashed violet lines in the curves: where each arm comes to rest. 9.96°, 5.04° and 2.02° below the line, measured in Webots: 10.0°, 5.0° (with a brake) and 2.0°.

90° = 1.57 rad, times 20 = 31.4 Nm. The motor limit is 12 Nm. While the wish is larger than the limit, all three controllers do the same thing: full power. That is why the first swings look almost alike.

All three shoot about 50° past the line, and after 6 seconds they still swing by about 20°. Only the small friction in the joint slows them down.

OVERSHOOT, measured from the resting place, is 60°, 55° and 52° here. It becomes SMALLER with more P, because the motor limit makes the first tops almost equal, while the resting place moves up. With a fixed brake it is the other way round (experiment 3): with Kd = 3 the three springs give 0°, 4° and 20°.

Ask: "What do cars have, besides springs?" Shock absorbers.`,
  );
  await H.fig(s, G + 'A2_part2_slide21_topic5_p.gif', 'Animation: three arms with Kp 20, 40 and 100 swing and come to rest 10, 5 and 2 degrees below the line', {
    key: 'More P: **smaller final error**, and still no rest.',
  });
  D.deeper(s, 'A2.G15', 'Gains from the model');

  // FIGURE A2_part2_topic5_d_bars.gif | A2/A2_part2_animations_arm.py dbars
  s = D.slide(
    'Text left',
    'D: a brake that grows with the speed',
    [
      'A car has springs, and beside each spring a shock absorber. It resists fast motion and lets slow motion pass.',
      '**D torque = −Kd × speed**',
      'D stands for **derivative**: how fast something changes. Here it is the turning speed of the arm. The minus says: always against the motion.',
      'With Kd = 3, an arm that turns with 1 rad/s is braked with 3 Nm.',
      'Watch the violet bar. It is large in the middle of the move, and zero when the arm stands still.',
    ],
    `D (4 min)
Prop: push your hand through water, first slowly, then fast. Slow motion costs nothing, fast motion meets resistance.

The animation starts 30° below the line and runs eight times slower than real life. The largest brake torque is 5.2 Nm, 0.08 s after the start. The arm glides to its resting place without passing it.

And the resting place is still 10° too low. Ask why. At rest the speed is zero, so D is zero. D has no opinion about where the arm is.

D LOOKS AHEAD: when the arm approaches the target quickly, P still pushes, but D already brakes. That is why people say that D predicts. It reacts to the trend.

Many books write D with the change of the error. For a target that stands still this is the same number. Why programs use the speed of the arm is in Go deeper (A2.G16).`,
  );
  await H.fig(s, G + 'A2_part2_topic5_d_bars.gif', 'Animation: spring and shock absorber bring the arm to rest without swinging; bars show P, D and the weight', {
    key: 'The swinging is gone. **The final error of 10° stays.**',
  });

  s = D.slide(
    'Text left',
    'How much brake is right?',
    [
      'Kp stays at 20. Only the brake changes.',
      '**Kd = 0:** the arm shoots 50° above the line and swings on.',
      '**Kd = 1:** it still goes 14° above the line, then settles.',
      '**Kd = 3:** no swing. It comes to rest in 0.4 s.',
      '**Kd = 8:** no swing either, but the arm creeps as if it moved in honey, and needs 1.4 s.',
      'Going past the final resting place is called **overshoot**. Taking energy out of a swing is called **damping**.',
    ],
    `HOW MUCH D (3 min)
Ask the class which curve they would like for a lift, for a surgery robot, and for a printer that must be fast.

"Comes to rest" means here: within 2° of the resting place at −10°. Kd = 3: 0.41 s. Kd = 8: 1.38 s.

TWO NUMBERS THAT ARE EASY TO MIX UP: with Kd = 1 the highest point is 14° above the target line, and 24° above the resting place. The overshoot is 24°. The exercise prints the highest point.

Between "swings a little" and "creeps" there is a border, called critical damping. For this arm it lies at Kd = 3.1. The formula is in Go deeper (A2.G15): two times the square root of inertia times Kp, minus the friction of the joint.

All four curves end at the same height. D cannot change that.`,
  );
  chart(s, J.t2, [['Kd = 3', J.kd3, 't'], ['Kd = 0', J.kd0, 'g'], ['Kd = 1', J.kd1, 'p'], ['Kd = 8', J.kd8, 's']], { h: 4.4, title: 'Angle of the arm (degrees), Kp = 20', lo: -90, hi: 60, unit: 30, alt: 'Angle over time for four values of Kd: without D it swings, with Kd 3 it comes to rest quickly, with Kd 8 slowly; all end at −10 degrees' });
  key(s, 'Too little brake swings. Too much brake creeps.', 5.85, 0.75);
  D.deeper(s, 'A2.G15', 'Critical damping');

  s = D.slide(
    'Text left',
    'D makes the noise of the sensor louder',
    [
      'Why not take a very large Kd? D needs the speed, and many joints measure only the angle.',
      'The program calculates: speed = change of the angle ÷ time step. The step is only 2 ms, so a tiny error of the angle becomes a large error of the speed.',
      'The torque then jumps up and down all the time. The motor hums and gets hot.',
      'It helps to **filter** the speed: use the average of the last few milliseconds.',
    ],
    `NOISE (3 min)
The arm stands still at the line in this example, and the right torque would be a constant 3.53 Nm (dashed). The sensor noise has a standard deviation of 0.05°. With Kd = 3 and a step of 2 ms the torque varies with a standard deviation of 1.9 Nm.

Calculation: 0.05° = 0.00087 rad. The difference of two readings has √2 times this error, 0.00123 rad. Divided by 0.002 s: 0.62 rad/s. Times 3: 1.85 Nm.

With a filter of 5 ms the torque jitter falls to 0.4 Nm. With 10 ms to 0.25 Nm. Too long an average is a late answer, and that brings the swing back.

LISTEN to a robot. A humming joint at rest often has too much D on a noisy signal.

The word noise is explained in A3: random errors that change with each reading.`,
  );
  chart(s, J.nu0.map((_, i) => String(i * 2)), [['With sensor noise', J.nu, 't'], ['Torque that is needed', J.nu0, 'g']], { h: 4.4, title: 'Torque ordered by the controller (Nm), arm at rest', lo: -2, hi: 8, unit: 2, xu: 20, xf: '0', xt: 'Time (ms)', alt: 'The ordered torque jumps between about 0 and 7 Nm around the needed 3.5 Nm because of sensor noise' });
  key(s, 'The angle is wrong by about 0.05°. **The D term turns this into about 2 Nm.**', 5.85, 0.75, { fs: 17 });

  // FIGURE A2_part2_topic5_i_bars.gif | A2/A2_part2_animations_arm.py ibars
  s = D.slide(
    'Text left',
    'I: a memory that keeps pushing',
    [
      'P and D leave the arm 10° too low. What is missing is a part that notices **how long** the arm has been wrong.',
      '**I torque = Ki × sum of the error over time**',
      'I stands for **integral**, another word for this sum. In each step the program adds error × time step to it.',
      'While the arm is too low, the sum grows, and the I torque with it. When the error is zero, it stops growing. The teal bar then carries the whole weight.',
    ],
    `I (4 min)
In the animation P and D hold the arm at −10°. After one second the I term is switched on with Ki = 20. It runs in real time.

Let the class describe the bars. P gets smaller as the arm rises. I grows. Their sum stays close to the weight of 3.5 Nm. At the end P = 0, D = 0, I = 3.53 Nm.

THE STRANGE POINT, and it is worth a minute: at the end the error is zero, and still there is torque. The torque comes from errors of the past.

The controller has found the weight of the arm without a scale. Put a heavier load into the hand and it will find the new value by itself.

Daily life: you hold a tray and somebody puts glasses on it one after the other. After a moment your arm carries more, and the tray is at its old height.`,
  );
  await H.fig(s, G + 'A2_part2_topic5_i_bars.gif', 'Animation: the I bar grows slowly until it carries the weight alone, while the arm rises to the line and the P bar shrinks to zero', {
    key: 'The final error is gone, and the program **never needed to know the weight**.',
  });

  s = D.slide(
    'Text left',
    'What the memory costs',
    [
      'More Ki finds the weight sooner. But then the sum is too large when the arm reaches the line, and goes on pushing. It can only become smaller while the arm is **above** the line.',
      '**Ki = 10:** no overshoot, close to the line after 2.1 s.',
      '**Ki = 40:** 7° overshoot, close after 1.1 s.',
      '**Ki = 120:** 26° overshoot, and still 1.1 s.',
      'From 40 to 120 there is more overshoot, and no time is saved.',
    ],
    `THE COST OF I (3 min)
Kp = 20 and Kd = 3 in all four curves. "Close" means within 2° of the target.

Ki = 10 is still 0.3° away after 6 s and creeps on, always from below. So a little I removes the final error without overshoot. From 10 to 40 it becomes faster and begins to overshoot. From 40 to 120 it only overshoots more. Ki = 40 and 120 reach zero within the 6 s.

A rule that follows from this: take as little I as the task allows. If you know the weight in advance, you need hardly any (A2.6).

Ask: "The arm hits a stone and stands still, far from the target. What does the sum do meanwhile?" It grows. That is the slide after the next two.`,
  );
  chart(s, J.t3, [['Ki = 0', J.ki0, 'g'], ['Ki = 10', J.ki10, 't'], ['Ki = 40', J.ki40, 's'], ['Ki = 120', J.ki120, 'a']], { h: 4.4, title: 'Angle of the arm (degrees), Kp = 20, Kd = 3', lo: -90, hi: 60, unit: 30, alt: 'Angle over time for four values of Ki: without I the arm stays 10 degrees low, with more I it arrives earlier and overshoots more' });
  key(s, 'With I the arm arrives. With too much I it **flies past** first.', 5.8, 0.7);
  src(s, 'Own simulation. The exercise in Webots gives 2.0, 1.1 and 1.1 s.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Now, past and trend: the three together',
    null,
    `PID IN ONE LINE (3 min)
Cover the right column and let the class fill it in.

THE FORMULA: τ (tau) is the torque that goes to the motor. e is the error in radians: target minus angle. S is the sum of the error over time. The q with a dot is the speed of the arm in rad/s. The minus belongs to the brake.

UNITS: Kp in Nm per rad, Ki in Nm per rad and second, Kd in Nm per rad/s.

The names come from mathematics: proportional, integral, derivative. The idea is older than computers. Minorsky described it in 1922 for the steering of ships.

Ask: "Which of the three would you switch off first, if you had to?" Usually I, because the arm still works, 10° too low. Without P nothing pulls the arm to the target at all.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.15);
  D.eq(s, E + 'three', 0.8, 1.35, { fs: 30, w: 6.6, h: 1.15 });
  D.txt(s, '**τ** torque of the motor, **e** error, **S** sum of the error over time, **q̇** speed of the arm. Kp, Ki, Kd: our gains.', { x: 7.6, y: 1.35, w: 4.9, h: 1.15, fontSize: 15, valign: 'middle' });
  [
    ['P', 'the error now', 'like a spring', 'pulls to the target', 'stops too low, swings', X.A],
    ['I', 'the errors of the past', 'like a memory', 'finds the missing torque', 'slow; too much overshoots', X.S],
    ['D', 'the speed, the trend', 'like a shock absorber', 'calms the swing', 'no help at rest; louder noise', X.T],
  ].forEach((b, i) => {
    const x = 0.6 + i * 4.11,
      w = 3.91;
    D.card(s, x, 2.7, w, 3.5);
    D.dot(s, x + 0.25, 2.92, 0.85, b[5], b[0], { fs: 32 });
    D.txt(s, ['looks at', `**${b[1]}**`], { x: x + 1.3, y: 2.88, w: w - 1.45, h: 0.95, fontSize: 16.5, valign: 'middle' });
    D.txt(s, `Acts ${b[2]}`, { x: x + 0.25, y: 4.05, w: w - 0.45, h: 0.4, fontSize: 18, bold: true, color: b[5] });
    D.txt(s, ['**Good:** ' + b[3], '**Weak:** ' + b[4]], { x: x + 0.25, y: 4.6, w: w - 0.45, h: 1.4, fontSize: 18, paraSpaceAfter: 8 });
  });
  src(s, `An early description, for the steering of ships: ${cites('minorsky1922')}.`, 0.6, 6.72, 6.9);
  D.deeper(s, 'A2.G19', 'PID in neural networks');

  // FIGURE A2_part2_topic5_compare.gif | A2/A2_part2_animations_arm.py compare
  s = D.slide(
    'Text left',
    'P, PD and PID on the same arm',
    [
      'Three arms, same start, same target, same motor.',
      '**P** gets close to the line quickly and swings for a long time.',
      '**P and D** come to rest after 0.4 s, 10° too low, and stay there.',
      '**P, I and D** pass the line by 7°, turn back, and stay on it.',
      'Which one is best depends on the task. Many joints that carry no weight work well with P and D only.',
    ],
    `COMPARISON (3 min)
Kp = 20, Ki = 40, Kd = 3. Play it several times and let the class look at one arm at a time.

Ask: "What would you change on the right arm, if overshoot is forbidden?" Less I: with Ki = 10 it does not pass the line. Or no I at all, and tell the controller the weight (A2.6).

TWO ANSWERS THAT SOUND RIGHT, but make it worse here. More D while Ki stays at 40: Kd = 4 gives 11° above the line, Kd = 8 gives 20°, because the arm needs longer and the sum grows longer. The known weight while Ki stays at 40: 14°, because now two parts carry the weight.

The exercise lets students do exactly this. The names of the constants in the program are KP, KI and KD.

Which combination is used where: PD is common for the joints of arms and legs, usually with the weight added from the model. PI is common for the speed of a motor or a wheel, because speed control has less need of a brake and more need of a zero final error (A4, B1).`,
  );
  await H.fig(s, G + 'A2_part2_topic5_compare.gif', 'Animation: with P the arm swings, with P and D it rests 10 degrees low, with P, I and D it reaches the line', {
    key: 'P pulls, D calms, I finishes the job.',
  });

  // FIGURE A2_part2_topic5_windup.gif | A2/A2_part2_animations_arm.py windup
  s = D.slide(
    'Text left',
    'Windup: the memory fills while the arm is held',
    [
      'Somebody holds both arms down for one second, then lets go. The error is large all the time, so the sum grows and grows.',
      'On the left the I torque alone asks for 63 Nm at the release, and for 71 Nm shortly after. The arm shoots 168° past the line. This is called **windup**.',
      'The right program has one line more: **while the motor is at its limit, stop adding up.** It goes 7° past the line.',
      'An obstacle, or a motor that is too weak, has the same effect.',
    ],
    `WINDUP (3 min)
Kp = 20, Ki = 40, Kd = 3, motor limit 12 Nm. Both arms are held at −90° for one second. The bar shows the torque that the I term asks for. Left: 63 Nm at the release. It goes on growing until the arm crosses the line, up to 71 Nm. At the highest point it is still 48 Nm. Above the line it becomes smaller, and at the end 3.5 Nm are left: the weight. So the memory never becomes empty. Only what is too much has to go. Right: at most 6.5 Nm.

THE REASON FOR THE ONE LINE: when the motor already gives 12 Nm, a larger sum cannot help. What is too much has to go away later, and that takes an overshoot.

SAFETY: this is a common reason why a robot jumps when an obstacle is removed. Do not pull a stuck robot free while its controller is running, and stay out of its reach. Before anybody touches the arm or the obstacle: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7). If the arm cannot come down, this is work for trained people with the manual of the maker. Before the controller starts again, the sum gets a new start value (A2.G16).

In the program of the exercise the line is: if abs(wish) < MAX_TORQUE: memory += KI * error * dt. The README, "Going further", suggests to remove this test and see what happens. With KI = 120 the arm goes 44° past the line instead of 26°.`,
  );
  await H.fig(s, G + 'A2_part2_topic5_windup.gif', 'Animation: two arms are held for one second and released; the one that kept adding up shoots 168 degrees past the line, the other 7 degrees', {
    key: 'Every program with an I term needs a rule that **stops the sum**.',
  });
  D.deeper(s, 'A2.G16', 'PID as a program');

  // FIGURE A2_part2_slide26_topic5_vocab.png | A2/A2_part2_animations_3d.py vocab
  s = D.slide(
    'Text left',
    'Four words to judge a controller',
    [
      '“It works” is not enough to compare two controllers. Engineers let the target jump once and measure four numbers.',
      '**Rise time:** how long from 10% to 90% of the way?',
      '**Overshoot:** how far beyond its resting place?',
      '**Settling time:** when does it stay close to the resting place for good?',
      '**Final error:** how far is the resting place from the target?',
      'Improving one of them often makes another one worse. Decide first what the task needs.',
    ],
    `FOUR WORDS (3 min)
The curve belongs to Kp = 20, Kd = 1 on our arm. Rise time 0.13 s, overshoot 24° above the resting place (14° above the target), settling time 0.83 s within a band of ±2.5°, final error 10°.

Let the class judge: a lift needs no overshoot and no final error. A robot that catches balls needs a short rise time. A surgery robot needs a small final error and no overshoot.

Overshoot is measured from the resting place. In data sheets it is often given in percent of the way: here 30%.

A jump of the target is a hard test. In normal operation the target follows a trajectory (A2.10), and the controller has a much easier life.`,
  );
  await H.fig(s, A + 'A2_part2_slide26_topic5_vocab.png', 'Curve of the angle with four marked values: rise time 0.13 s, overshoot 24 degrees, settling time 0.83 s, final error 10 degrees', {
    key: 'One curve, four numbers. The controller has **Kp = 20 and Kd = 1**.',
  });

  s = D.slide(
    'Title only',
    'Tuning by hand, in four steps',
    null,
    `TUNING (4 min)
This is the recipe for experiment 8 of the exercise. There the students move KP, KI, KD and MAX_TORQUE in the control panel while the arm moves.

Work in the simulation. Step 1 only checks the direction. A wrong sign makes the arm run away from the target with full power, and with a small limit it does this slowly. With 2 Nm our arm cannot reach the line, because the weight needs 3.53 Nm: it stops at about −56°. So set MAX_TORQUE back to 12 before step 2.

ON A REAL ARM a torque limit in your program protects nobody. There tuning is work for a trained person, with the limits of the maker switched on and nobody within reach of the arm. One hand is on the emergency stop, but this is an additional measure and replaces no other protection. Before anybody touches the arm: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).

Step 2: "near" means that the final error is acceptable or can be removed by I. Do not worry about the swinging yet.
Step 3: if the motor begins to hum, you have too much D or need a filter.
Step 4: start small and double. If the arm now passes the line too far, take less I. More D makes it worse (slide "P, PD and PID on the same arm").

The tests at the end: other posture, heaviest load, a short push. In Webots you can push the arm with the mouse (Alt and drag).

FORMULAS for this exist as well. Ziegler and Nichols published rules for the gains in 1942, made for plants that react slowly. They give a strongly swinging result and are only a starting point. With a model of the arm the gains can be calculated directly (A2.G15).

Change one number at a time and write down each run: gains, final error, highest point, time.`,
  );
  [
    ['1', 'Be careful', 'Torque limit 2 Nm, a little P. Does it push towards the target? If not, change the sign. Then set the limit back.', 'back to 12 Nm', X.INK],
    ['2', 'Raise P', 'Until the arm comes near the target and reacts firmly. It may swing.', 'KP = 20', X.A],
    ['3', 'Add D', 'Until the swinging stops. If the motor hums, go back a little.', 'KD = 3', X.T],
    ['4', 'Add I, little', 'Until the final error disappears in an acceptable time. Stop the windup, too.', 'KI = 10 to 40', X.S],
  ].forEach((b, i) => {
    const y = 1.35 + i * 1.07;
    D.card(s, 0.6, y, 12.13, 0.95);
    D.dot(s, 0.82, y + 0.18, 0.59, b[4], b[0], { fs: 21 });
    D.txt(s, b[1], { x: 1.65, y, w: 2.2, h: 0.95, fontSize: 20, bold: true, color: b[4], valign: 'middle' });
    D.txt(s, b[2], { x: 3.95, y, w: 6.35, h: 0.95, fontSize: 17, valign: 'middle' });
    D.txt(s, b[3], { x: 10.4, y, w: 2.15, h: 0.95, fontSize: 18, bold: true, color: X.G, valign: 'middle', align: 'right' });
  });
  D.txt(s, '**Then test** in the simulation: other postures, the heaviest load, a short push. On the right: values for our arm.', { x: 0.6, y: 5.8, w: 12.1, h: 0.4, fontSize: 18 });
  src(s, `A classic set of tuning rules: ${cites('ziegler1942')}.`);
  D.deeper(s, 'A2.G15', 'Gains from the model');

  s = D.slide(
    'Title only',
    'What happens when I raise one gain?',
    null,
    `EFFECT TABLE (2 min)
Cover the table and let the class fill in one row at a time. They have seen the evidence for each cell in the last slides.

P: 10°, 5°, 2° of final error. Overshoot over the resting place with Kd = 3: 0°, 4°, 20°. Without any brake this is not true: 60°, 55°, 52°, because the motor limit makes the first tops almost equal.
I: overshoot 0°, 7°, 26°.
D: highest point above the line 50°, 14°, none; and with too much D the arm creeps. This was measured without I. Together with Ki = 40, more D gives MORE overshoot: 7°, 11°, 20° for Kd = 3, 4, 8, because the arm arrives later and the sum has more time to grow.

The table is valid for our arm and for similar joints, as long as the loop is fast enough. With a slow loop, more of ANY gain ends in shaking. That is the next slide.

For the exercise: hang this table next to the screen.`,
  );
  D.table(
    s,
    [
      ['Raise', 'Speed', 'Overshoot', 'Final error'],
      ['[[a|P]]', 'faster', 'more, if the brake stays the same', 'smaller, never zero'],
      ['[[s|I]]', 'finds the weight sooner', 'more', 'goes to zero'],
      ['[[t|D]]', 'slower, if you take a lot', 'less, as long as there is no I', 'no change'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.5, 3.8, 3.4, 3.43], fs: 20, rowH: [0.6, 0.85, 0.85, 0.85] },
  );
  key(s, ['**Watch out:** too much P meets the limit of the motor, too much I brings windup, too much D brings noise.', 'Change **one** gain at a time, and write down what you see.'], 4.85, 1.55, { x: 0.6, w: 12.13, fs: 19 });

  s = D.slide(
    'Text left',
    'A slow loop makes the same arm swing',
    [
      'Same arm, same gains, and the program knows the weight. Only one thing differs: how often it looks.',
      '**Every 2 ms:** the arm glides to the line.',
      '**Every 50 ms:** it still arrives, with a small overshoot.',
      '**Every 80 ms:** it does not come to rest.',
      'Between two looks the controller is blind. It pushes on because of an old picture. When it looks again, the arm is somewhere else.',
      'Delay from a camera, a network or a long calculation acts in the same way.',
    ],
    `LATE ANSWERS (4 min)
Kp = 20, Kd = 3, weight known. The curves come from our own simulation: 2 ms is close to the target after 0.46 s; 50 ms after 0.87 s, 1.4° above the line; 80 ms still swings by 58° after 6 s. The exercise in Webots gives 0.46 s; 0.67 s and 1.0°; 35°. The two programs differ in how finely they calculate the motion (steps of 0.5 ms here, 2 ms in Webots), and near the limit of stability this matters. Tell the class.

WHERE IS THE LIMIT? For this arm with these gains, at about 60 ms. The arm with its spring would swing twice per second by itself. Another arm or other gains have another limit. A6.G2 calculates it: 59.6 ms.

WHAT FOLLOWS: robots do not run their joint controllers over Wi-Fi. Camera images arrive every 33 ms and must be processed, so a camera usually gives the target, and a faster loop with joint sensors follows it (next topic). A large neural network that thinks for half a second cannot balance a robot. It can tell a fast controller where to go.`,
  );
  chart(s, J.t3, [['Every 2 ms', J.e2, 's'], ['Every 50 ms', J.e50, 't'], ['Every 80 ms', J.e80, 'a']], { h: 4.4, title: 'Angle of the arm (degrees), Kp = 20, Kd = 3, weight known', lo: -90, hi: 60, unit: 30, alt: 'Loop times of 2, 50 and 80 milliseconds: the first two come to rest at the line, the third keeps swinging' });
  key(s, 'For a controller, a late answer is a **wrong** answer.', 5.8, 0.7);
  src(s, 'Own simulation. In Webots the numbers near the limit are different.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Title only',
    'Six symptoms, and where to look first',
    null,
    `TROUBLESHOOTING (3 min)
Another slide to print. Read only the left column and let the class guess the cause.

ROW 1: a wrong sign turns the spring into one that pushes away from the target. Test a new controller in the simulation, with a small torque limit, and look only at the direction.

ROW 4: this is called hunting. The joint sticks, the sum grows, the joint jumps past the target, and the same begins on the other side (stick-slip, A2.4). If the error is smaller than, say, 0.1°, stop adding up.

ROW 5: the inertia depends on the posture (A2.4). Use the model (A2.6), or different gains for different postures.

ROW 6: record the length of every step. On a normal operating system it can be 10 ms for minutes, and 80 ms when a backup starts.

"Probably" is meant seriously. Each symptom can have other causes, such as a loose screw or a worn gear.

SAFETY: look for the cause in the simulation and in the recorded data, and not beside an arm that runs. Before anybody touches a real arm: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).`,
  );
  D.table(
    s,
    [
      ['What you see', 'Probably', 'Look here first'],
      ['**It runs away at full power**', 'Wrong sign of motor or sensor', 'Direction of the push'],
      ['**It hums while standing still**', 'Too much D on a noisy sensor', 'Halve Kd, filter the speed'],
      ['**It shoots far past after being held**', 'Windup', 'The rule that stops the sum'],
      ['**It creeps to and fro**', 'I together with sticking friction', 'Stop the sum near the target'],
      ['**Good in one posture, shaky in another**', 'Inertia or weight has changed', 'Tune in the worst posture'],
      ['**Good for minutes, then a jerk**', 'One late step of the loop', 'The time of each step'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.7, 3.7, 3.73], fs: 17, rowH: [0.45, 0.76, 0.76, 0.76, 0.76, 0.76, 0.76] },
  );

  // ════════════════ A2.6
  D.section('A2.6 Feedforward and cascades', 'A2.6');

  // FIGURE A2_part2_slide32_topic6_opener.gif | A2/A2_part2_animations_3d.py d4
  s = opener(
    'A2.6',
    'Why wait for the error?',
    ['Before you lift a heavy box, you already tense your muscles. If the box is empty, your arms fly up.', 'You used your knowledge first, and corrected later. A robot can do the same.'],
    'About 25 minutes',
    `Transition slide (1 min).
Try it: hand a student a closed box that looks heavy and is empty. The hands go up. The body had calculated a force before it felt anything.

The drone in the animation tilts before it moves. Why, and which loops do this, is at the end of the topic.

Two ideas in this topic. First: a controller that knows the weight and the planned motion does not have to wait for an error. Second: position, speed and current are controlled in separate loops, one inside the other.`,
  );
  await D.fit(s, G + 'A2_part2_slide32_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a drone tilts and moves from side to side');

  // FIGURE A2_part2_slide33_topic6_track.gif | A2/A2_part2_animations_2d.py track
  s = D.slide(
    'Text left',
    'Feedback alone arrives late',
    [
      'Until now the target stood still. Now it moves: 40° up and 40° down, once per second. The green bar shows where the arm should be.',
      'D now brakes the difference between planned speed and real speed. Otherwise it would brake the wanted motion.',
      'Look at the left arm. P and D give torque only when there is an **error**. So the arm falls behind first, and it stays behind.',
      'On average it is 10.0° away from the plan. More gain makes this smaller, and the noise louder.',
    ],
    `FEEDBACK ALONE (2 min)
Cover the two panels on the right with a sheet of paper or your hand.

Kp = 20 and Kd = 3, the good values of the last topic. "Average error" is the root of the mean of the squared errors: square the errors, take the mean, take the root. We measured it from second 2 to second 6, so that the start does not count. The arms begin at rest at 0°, and the plan begins with full speed.

D ON A MOVING TARGET: D torque = Kd × (planned speed − real speed). For a target that stands still this is the old rule, −Kd × speed.

The curve at the bottom shows both problems: the arm is late, and it is a little too low.

Ask: "P and D use the planned angle and the planned speed. What else does the computer know?" The planned acceleration, because we planned the motion ourselves. And the model of the arm: its weight, its inertia, its friction. All of this is known before the motion begins.`,
  );
  await H.fig(s, G + 'A2_part2_slide33_topic6_track.gif', 'Animation: three arms follow a moving target; the one with feedback only is 10.0 degrees away on average, the others 5.7 and 0.1 degrees', {
    key: 'Look at the **left** arm only. It is always a little late.',
  });

  s = D.slide(
    'Text left',
    'Use what you know in advance',
    [
      'The program knows the weight and the planned motion. It can calculate the torque **before** an error appears.',
      '**Middle:** it adds the torque that carries the weight. The error falls to 5.7°.',
      '**Right:** it also adds the torque for the planned acceleration, inertia × acceleration, and the small one against friction. The error falls to 0.1°.',
      'Torque that comes from knowledge and not from an error is called **feedforward**.',
    ],
    `FEEDFORWARD (3 min)
Same gains in all three arms. Only the added torque differs.

At a slower motion, one swing in two seconds, the errors are 8.9°, 1.7° and 0.04°. At two swings per second the motor reaches its limit of 12 Nm, and even the right arm is 11° away on average. Feedforward cannot give torque that the motor does not have.

THIS IS WHY A TRAJECTORY IS NEEDED (A2.10): without a planned acceleration there is nothing to calculate in advance.

The torque against friction is 0.1 Nm for each rad/s of the planned speed. Without it the right arm is 0.7° away. The last 0.1° come from the time steps: the speed is an average over the last step, and the torque stays the same until the next look. With steps of 1 ms the error is half as large.`,
  );
  await H.fig(s, G + 'A2_part2_slide33_topic6_track.gif', 'The same animation: with the weight known the error is 5.7 degrees, with the planned acceleration and the friction as well 0.1 degrees', {
    key: 'Same gains, same motor: **10.0° → 5.7° → 0.1°**.',
  });
  D.deeper(s, 'A2.G17', 'The full model in the loop');

  s = D.slide(
    'Text top',
    'Divide the work: the model leads, the feedback corrects',
    ['The model gives most of the torque, early and without noise. Feedback adds the correction for everything that the model did not know.'],
    `DIVIDE THE WORK (3 min)
This is the picture from the beginning of the lecture with one more arrow.

Because the model does most of the work, the gains can stay small. Small gains mean less noise, and a softer arm: if a person pushes it, it gives way a little.

WHAT FEEDBACK DOES HERE: everything that the model does not know. The part of the friction that the model has wrong, a load that is 100 g heavier, a push from outside.

Ask: "Can we leave out the feedback, if the model is good?" Look back at the open loop with 100 g. No.

For our arm the sum in the middle is one line:
tau = 3.53 * cos(q_plan) + 0.128 * ddq_plan + 0.1 * dq_plan + Kp * (q_plan - q) + Kd * (dq_plan - dq)
The first three terms are the model: weight, acceleration, friction. They use only the plan. This is the right arm of the last slide.`,
  );
  H.box(s, 'Trajectory', 'where, when, how fast', 0.6, 3.35, 2.6, 1.15, X.INK, { fs: 19, fs2: 15 });
  H.box(s, 'Model', 'weight, inertia, coupling, friction', 4.35, 2.45, 3.2, 1.15, X.T, { fs: 19, fs2: 15 });
  H.box(s, 'Feedback', 'P and D on the error', 4.35, 4.45, 3.2, 1.15, X.A, { fs: 19, fs2: 15 });
  D.dot(s, 8.55, 3.55, 0.75, X.DK, '+', { fs: 26 });
  H.box(s, 'Motor and arm', null, 10.3, 3.35, 2.43, 1.15, X.P, { fs: 19 });
  D.line(s, 3.23, 3.92, 3.75, 3.92, { w: 2.5, color: X.INK });
  D.line(s, 3.75, 3.02, 3.75, 5.02, { w: 2.5, color: X.INK });
  ar(s, 3.75, 3.02, 4.32, 3.02);
  ar(s, 3.75, 5.02, 4.32, 5.02);
  D.line(s, 7.58, 3.02, 8.92, 3.02, { w: 2.5, color: X.T });
  ar(s, 8.92, 3.02, 8.92, 3.52, X.T);
  D.line(s, 7.58, 5.02, 8.92, 5.02, { w: 2.5, color: X.A });
  ar(s, 8.92, 5.02, 8.92, 4.33, X.A);
  ar(s, 9.33, 3.92, 10.27, 3.92);
  D.line(s, 11.5, 4.53, 11.5, 6.1, { w: 2.5, color: X.S });
  D.line(s, 11.5, 6.1, 5.95, 6.1, { w: 2.5, color: X.S });
  ar(s, 5.95, 6.1, 5.95, 5.63, X.S);
  D.txt(s, 'large part, early', { x: 7.75, y: 2.62, w: 2.6, h: 0.35, fontSize: 16, bold: true, color: X.T });
  D.txt(s, 'correction', { x: 7.75, y: 5.1, w: 1.8, h: 0.35, fontSize: 16, bold: true, color: X.A });
  D.txt(s, 'measured angle and speed', { x: 7.4, y: 6.15, w: 4, h: 0.35, fontSize: 16, bold: true, color: X.S });
  D.txt(s, 'torque', { x: 9.35, y: 3.5, w: 0.95, h: 0.35, fontSize: 15, color: X.G, align: 'center' });
  D.deeper(s, 'A2.G17', 'Computed torque control');

  s = D.slide(
    'Text left',
    'How good must the model be?',
    [
      'The arm stands still at the line, with P and D as before. Its real mass is 1.2 kg. Which mass does the program assume?',
      '**Nothing:** the arm rests 10° too low.',
      '**0.9 kg**, a quarter too little: 2.5° too low.',
      '**1.2 kg**, correct: no error.',
      'A rough model already removes most of the error. A **little** I can remove what remains.',
      'If the load changes, tell the model.',
    ],
    `HOW GOOD (2 min)
These are measurements from experiment 5 of the exercise: GRAVITY = True, and MASS = 0.9 for the wrong model.

Calculation: the model misses 0.3 kg. That is 0.3 × 9.81 × 0.30 = 0.88 Nm, and 0.88 / 20 = 0.044 rad = 2.5°.

Too much mass in the model is just as bad: the arm then rests above the line.

WHERE DO THE NUMBERS COME FROM? From the CAD drawing, from a scale, or from the robot itself: move it, record angles and torques, and find the masses that fit best. This is called identification. On a real arm the motion for this is checked in a simulation first, and nobody stands within reach.

Many arms have a setting for the payload. Now you know what it is for.`,
  );
  [
    ['The program assumes …', 'Final error', null],
    ['no weight at all', '10.0°', X.A, 10],
    ['0.9 kg', '2.5°', AMBER, 2.5],
    ['1.2 kg (correct)', '0.0°', X.OK, 0],
  ].forEach((b, i) => {
    if (!i) {
      D.txt(s, b[0], { x: 5.95, y: 1.35, w: 3.4, h: 0.4, fontSize: 16, color: X.G });
      D.txt(s, b[1], { x: 10.6, y: 1.35, w: 1.9, h: 0.4, fontSize: 16, color: X.G, align: 'right' });
      return;
    }
    const y = 1.85 + (i - 1) * 1.25;
    D.card(s, 5.7, y, 7.03, 1.1);
    D.txt(s, b[0], { x: 5.95, y, w: 2.6, h: 1.1, fontSize: 19, bold: true, valign: 'middle' });
    if (b[3]) s.addShape(S.rect, { x: 8.6, y: y + 0.32, w: b[3] * 0.22, h: 0.46, fill: { color: b[2] === AMBER ? X.P : b[2] }, line: { type: 'none' }, objectName: 'Bar ' + b[1] });
    D.txt(s, b[1], { x: 10.9, y, w: 1.6, h: 1.1, fontSize: 28, bold: true, color: b[2], valign: 'middle', align: 'right' });
  });
  key(s, 'Measured in the exercise world: **experiment 5**, KP = 20, KD = 3.', 5.65, 0.85, { fs: 17 });

  s = D.slide(
    'Text left',
    'Loops inside loops',
    [
      'A motor controller often has **three loops**, one inside the other. This is called a **cascade**.',
      'Each loop gives the target for the next inner one. More current means more torque (A4), so the inner loop is also called torque loop.',
      'If the battery voltage drops, the current loop reacts before the position has changed.',
      'You tune them from the inside to the outside.',
    ],
    `CASCADE (3 min)
Our arm of today got its torque directly. In a real joint, the loop "current" stands between our controller and the motor.

THE NUMBERS on the right belong to one product, the EPOS4 motor controller of maxon: current loop 25,000 times per second, speed and position loops 2,500 times per second. The feature chart is of 2021, and we looked at it in December 2026. Other products have other numbers. Speed and position loops may run at the same rate; what counts is how quickly each loop reaches its order (next slide).

LIKE IN A COMPANY: the manager orders a result, the team decides how. This works if the team is faster than the manager changes the plan. That is the condition on the next slide.`,
  );
  {
    [
      ['Position loop', '2,500 times per second', 'compares angles, orders a speed', X.A],
      ['Speed loop', '2,500 times per second', 'compares speeds, orders a current', X.T],
      ['Current loop', '25,000 times per second', 'compares currents, sets the voltage', X.P],
    ].forEach((l, i) => {
      const x = 5.7 + i * 0.4,
        y = 1.35 + i * 1.32,
        w = 7.03 - i * 0.8;
      s.addShape(S.roundRect, { x, y, w, h: 4.95 - i * 1.32 - i * 0.18, rectRadius: 0.06, fill: { color: [X.LT, X.W, X.LT][i] }, line: { color: l[3], width: 2.5 }, objectName: l[0] });
      D.txt(s, l[0], { x: x + 0.25, y: y + 0.14, w: 2.4, h: 0.4, fontSize: 19, bold: true, color: i === 2 ? AMBER : l[3] });
      D.txt(s, l[1], { x: x + w - 3.15, y: y + 0.14, w: 2.95, h: 0.4, fontSize: 15, color: X.G, align: 'right', valign: 'middle' });
      D.txt(s, l[2], { x: x + 0.25, y: y + 0.6, w: w - 0.5, h: 0.4, fontSize: 17 });
    });
    H.box(s, 'Motor', null, 8.2, 5.1, 2.0, 0.6, X.DK, { fs: 17 });
  }
  src(s, `Rates of one product, the motor controller EPOS4: ${cites('maxon_epos4')}.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'The inner loop must reach its target faster',
    [
      'The outer loop orders a speed. What if the inner loop needs too long to reach it? This is about its reaction, and not about how often it calculates.',
      '**10 or 3 times faster** than the outer loop: the position moves calmly to its target.',
      '**Equally fast:** it overshoots by 16%.',
      '**Slower:** it overshoots by 41% and swings for a long time.',
      '**In practice:** if the position loop swings, look at the inner loops first.',
    ],
    `FASTER INSIDE (3 min)
"Faster" is about how quickly a loop reaches what was ordered, not only about how often the program runs.

The model: the speed follows its order with a delay of first order. Its answer is r times as fast as the outer loop. Overshoot: 0.4% for r = 3, 16% for r = 1, 41% for r = 0.3. From r = 4 on there is none. The formula is in Go deeper (A2.G18).

Textbooks give the same advice in words: design the inner loop first, and make it clearly faster than the outer one (Åström and Murray, cascade control).

FOR LEARNED CONTROLLERS: a network that sends new targets to the joints is an outer loop as well. If the joints answer slowly, it must know that, or it will overshoot.`,
  );
  chart(s, J.ct, [['Inner loop 10 times faster', J.c10, 's'], ['3 times', J.c3, 't'], ['Equal', J.c1, 'p'], ['Slower (0.3)', J.c03, 'a']], { h: 4.5, title: 'Position, target = 1', xt: 'Time, in units of the outer loop', xu: 2, xf: '0', lo: 0, hi: 1.5, unit: 0.5, fmt: '0.0', alt: 'Position over time for inner loops of different speed: overshoot of 16 percent with equal loops and 41 percent with a slower inner loop' });
  src(s, `Own calculation. Cascade control in general: ${cites('astrom2021')}.`, 5.7, 5.95, 7.03);
  D.deeper(s, 'A2.G18', 'The calculation');

  // FIGURE A2_part2_slide37_topic6_drone.png | A2/A2_part2_animations_3d.py drone
  s = D.slide(
    'Text left',
    'A drone must tilt before it can move sideways',
    [
      'The four rotors all pull along the upward axis of the drone. They cannot push it to the side.',
      'To fly to the left, it has to tilt to the left. Then a part of the pull points sideways.',
      'To tilt, it must turn: the rotors on one side run faster than those on the other side.',
      'So the wish “one metre to the left” passes through a chain: **position, speed, tilt, turning, rotors**.',
    ],
    `TILT FIRST (2 min)
Use a flat book as a drone. Your hand below the book is the pull, always at a right angle to the cover. Ask a student to accelerate the book sideways without tilting it.

When the drone tilts, a smaller part of the pull carries the weight. So the total pull must grow, or the drone sinks in every curve. At 20° of tilt it needs 1/cos 20° = 1.06 times the pull.

The chain of orders is a cascade. The next slide shows its loops. Lecture B1 returns to drones.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 3.5);
  await D.fit(s, A + 'A2_part2_slide37_topic6_drone.png', 5.9, 1.45, 6.63, 3.3, 'Quadcopter Skydio X2, seen from the side');
  key(s, 'The wish is at the start of the chain. What the motors **can do** is at its end.', 5.0, 1.1);
  src(s, `Drone model: ${cites('menagerie')}.`, 5.7, 6.2, 7.03);

  s = D.slide(
    'Text left',
    'Four loops keep a drone in the air',
    [
      'The table shows the loops of **PX4**, a free autopilot program for drones.',
      'Each loop orders what the next one has to reach. The innermost one needs only the **gyroscope**, a sensor for the turning speed (A3).',
      'Without a sensor for its place, such as GPS, the drone drifts away. Without the innermost loop it falls.',
    ],
    `DRONE CASCADE (3 min)
Rates from the PX4 documentation, controller diagrams for multicopters: position and velocity control 50 Hz, angle control 250 Hz, turning rate control 1 kHz. These are the values of the diagram in version 1.18 (December 2026). A real drone can be set up differently. In PX4 the speed loop orders an acceleration, and this is converted into a tilt and a total pull. The innermost loop orders three turning forces. A last step, the control allocation, shares them and the total pull out among the rotors. It only calculates and has no feedback, so it does not count as a loop.

WITHOUT GPS: many drones use a camera that looks at the ground (optical flow, C3) or other sensors to hold their place indoors.

WHO FLIES? With a camera drone the stick usually orders a speed, and all loops below it work. In "acro" mode the stick orders a turning rate. Only the innermost loop helps, and the pilot does the rest.

WHERE WOULD YOU CONNECT A NEURAL NETWORK? It has been done at several levels. In 2023 the system Swift won races against champion pilots. Its network ordered the total pull and the turning rates, directly above the innermost loop (Kaufmann et al., 2023).`,
  );
  D.table(
    s,
    [
      ['Loop', 'Orders', 'Per second'],
      ['**Position**', 'a speed', '50'],
      ['**Speed**', 'a tilt and the total pull', '50'],
      ['**Tilt**', 'a turning rate', '250'],
      ['**Turning rate**', 'turning forces for the four rotors', '1,000'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.9, 3.2, 1.93], fs: 18, rowH: [0.5, 0.66, 0.66, 0.66, 0.66], align: ['left', 'left', 'right'] },
  );
  key(s, '**Slow planning at the top, fast reactions at the bottom.** C6 uses this order for a whole robot.', 4.8, 1.5, { fs: 17 });
  src(s, 'Rates from the PX4 documentation, controller diagrams, version 1.18 (December 2026).', 5.7, 6.5, 7.03);

  // ════════════════ A2.9
  D.section('A2.9 State space, LQR, MPC', 'A2.9');

  // FIGURE A2_part2_slide38_topic9_opener.gif | A2/A2_part2_animations_2d.py d5
  s = opener(
    'A2.9',
    'What if one motor has two jobs?',
    ['Up to now every motor had one job, and PID was made for that.', 'A Segway, a drone or a walking robot has more wishes than motors. This topic shows two ideas that help. Two later lectures explain them.'],
    'About 15 minutes',
    `Transition slide (1 min).
This topic is a look ahead. The mathematics is in A6 (feedback and stability) and C7 (optimal motion). Here the students should only learn to recognise the problem and know the names.

Balance a long stick on your palm and walk to a point on the floor. You have one hand and two jobs: keep the stick up, and get to the point. To start walking to the right, the hand first has to move a little to the left. Try it.`,
  );
  await D.fit(s, G + 'A2_part2_slide38_topic9_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a cart balances a pole');

  // FIGURE A2_part2_topic9_four_numbers.png | A2/A2_part2_animations_arm.py four
  s = D.slide(
    'Text left',
    'One motor, four numbers',
    [
      'A cart carries a pole that can tip over. One motor pushes the cart. It has to keep the pole up **and** bring the cart to the middle.',
      'A PID controller has one error. Here we need four numbers: place and speed of the cart, tilt and turning speed of the pole.',
      'Together they are called the **state**: everything about the present moment that decides what happens next.',
      'If the state is known, the past is not needed.',
    ],
    `STATE (3 min)
Ask: "Why is the tilt alone not enough?" A pole that leans by 5° and is on its way up needs a different push from a pole that leans by 5° and is falling.

For our arm the state has two numbers: angle and speed. P uses the first one, D the second one. PD is already a controller that uses the state.

State of a car: place, direction, speed. Of an arm with six joints: 6 angles and 6 speeds. Of a drone: place, tilt, and the speeds of both, 12 numbers.

The Segway and many two-legged robots have this problem. The pole falls if nothing happens, so waiting is not allowed. A6 shows how to calculate how much time is left.`,
  );
  await H.fig(s, A + 'A2_part2_topic9_four_numbers.png', 'Drawing of a cart with a pole and four questions: where is the cart, how fast is it, how far is the pole tilted, how fast does it tip', {
    key: 'If two of these wishes disagree, **which one is more important?**',
  });

  // FIGURE A2_part2_slide41_topic9_lqr.gif | A2/A2_part2_animations_2d.py lqr
  s = D.slide(
    'Text left',
    'Name the prices, and let the computer find the gains',
    [
      'Four numbers need four gains. So we give a **price** to being away from the middle, to tilt and to pushing. The computer finds the gains with the lowest total cost.',
      '**Top:** pushing is expensive. The cart pushes with 6 N at most and moves 0.87 m away.',
      '**Bottom:** being away is expensive. It pushes with 20 N and is back after 1.5 s.',
      'The method is called **LQR**, linear quadratic regulator. It works only near the upright pole (A6).',
    ],
    `PRICE LISTS (3 min)
LQR stands for linear quadratic regulator. Linear: the model is a straight-line approximation near the upright position. Quadratic: twice the error costs four times as much.

THE TWO PRICE LISTS (place, tilt, speed, turning speed; push): top 1, 10, 1, 1; 10. Bottom 100, 10, 1, 1; 0.1. So two prices are different: being away costs 100 times as much at the bottom, and pushing costs a hundredth. The start is a tilt of 12°.

Both controllers have the same form: push = −(gain 1 × place + gain 2 × tilt + gain 3 × speed + gain 4 × turning speed). The largest pushes are 5.8 N and 20.2 N, the largest distances 0.87 m and 0.22 m.

THE LIMITS, in one sentence each: it knows nothing about the largest force of the motor, and it is good only near the upright position, because the model is only good there. From a large tilt it cannot save the pole. A6.G6 has a map of the starts from which it works.

ONE IDEA, THREE METHODS: LQR, MPC (next slide) and reinforcement learning (D2) all look for the behaviour with the lowest total price over the future. LQR calculates it once with a simple model. MPC calculates it again in every step, for a short time ahead. Reinforcement learning finds it from many trials. There the price has the opposite sign and is called reward.`,
  );
  await H.fig(s, G + 'A2_part2_slide41_topic9_lqr.gif', 'Animation: two carts balance a pole; with expensive effort the cart pushes gently and moves far, with expensive distance it pushes hard and returns at once', {
    key: 'Same cart, same method, **two price lists**.',
    src: `Cart and pole in detail: ${cites('tedrake_underactuated')}. Own simulation.`,
  });

  // FIGURE A2_part2_slide43_topic9_mpc.gif | A2/A2_part2_animations_2d.py mpc
  s = D.slide(
    'Text left',
    'Plan ahead, take one step, plan again',
    [
      'A chess player thinks some moves ahead, makes **one**, and thinks again after the answer.',
      'A robot can do this many times per second. It simulates many plans and gives each one a price. Then it mixes their commands, so that cheap plans count most, and drives the first step.',
      'So it can turn away **before** it touches something, and respect its motor limits.',
      'This is **model predictive control**, or MPC. More in C7.',
    ],
    `MPC (3 min)
The robot tries 700 plans for the next 2.8 seconds in a simulation, in each step of 0.1 s. The picture shows every ninth one. A plan is a list of commands: speed and turning for each step. The program averages the 700 LISTS, and a list counts the more, the lower its price is. The violet line is the path that these mixed commands give. It is not the average of the 700 paths: the two end up to 13 cm apart in this example. The orange disc moves, so a plan made at the start would be wrong after a second.

A WEAK POINT: touching an obstacle has a very high price in this program, but it is a price and not a ban. And the mixed commands of a plan that passes on the left and a plan that passes on the right can lead through the middle. So a real robot checks the chosen path once more before it drives.

This version tries random plans (sampling). Others solve an optimisation problem and use its best plan. Both throw away most of the plan and plan again, because the model is never perfect and the world changes.

Examples: a car that drifts on a dirt track at its limit (Williams et al., 2017), and a robot dog that plans the forces of its feet (Di Carlo et al., 2018).

Ask: "Why not drive the whole plan?" Because the disc moves, and because the wheels slip a little.`,
  );
  await H.fig(s, G + 'A2_part2_slide43_topic9_mpc.gif', 'Animation: a small robot simulates many possible paths in each step and drives between obstacles, one of which is moving', {
    key: 'A new plan in every step. **Only its first part is used.**',
    src: `Sampled plans on a real car: ${cites('williams2017')}. Walking robot: ${cites('dicarlo2018')}. Own simulation.`,
  });

  s = D.slide(
    'Text top',
    'When the planner has no answer',
    ['A controller that plans ahead can fail in its own ways. A careful program is prepared for each of them.'],
    `FALLBACKS (2 min)
Students often leave a first lecture with the idea that the more modern method is always the better one. This slide is against that.

NO SOLUTION: imagine a robot that is already closer to a wall than its limit allows. No plan fulfils all rules. Before the program is written, the rules are divided into two groups. Wishes, such as a smooth ride or a distance for comfort, may be given up, the least important one first. Safety rules, such as \"do not touch a person\", stay. If no plan fulfils them, the robot brakes in a way that was tested before.

LATE: the time that a solver needs changes from step to step. The rest of the last plan can bridge one or two steps, but only if it is still free: in 0.1 s the disc on the last slide moves by 3 cm. So check the old plan against the newest measurement. If it fails the check, brake.

WRONG MODEL: planning again in every step corrects small mistakes, because each plan starts from the measured state. Large mistakes stay.

A PID controller has its own problems, as we have seen: windup, noise, delay. But it gives an answer in every step.

Ask: "What is the safe fallback for a drone?" It cannot stop in the air without control. Level out and hover, or land.`,
  );
  D.table(
    s,
    [
      ['What can go wrong', 'Example', 'What a careful program does'],
      ['**No plan fulfils all rules**', 'The robot is already too close to the wall', 'Give up wishes, keep the safety rules, or brake'],
      ['**The answer comes too late**', 'The calculation takes longer than one step', 'Check the last plan again, or brake'],
      ['**The model is wrong**', 'The floor is wet, the load is heavier', 'Measure, plan again, keep a distance'],
      ['**The planner stops working**', 'A crash, an overloaded computer', 'A simple controller stops the robot safely'],
    ],
    { x: 0.6, y: 2.25, w: 12.13, colW: [3.8, 4.2, 4.13], fs: 18, rowH: [0.5, 0.85, 0.85, 0.85, 0.85] },
  );

  s = D.slide(
    'Title only',
    'Take the simplest one that does the job',
    null,
    `WHICH CONTROLLER (3 min)
Read the table from top to bottom. As a rule the rows need more knowledge or more preparation the further you go down. The third column separates the work before the start from the work in every step (2 ms on our arm).

LIMITS: PID and LQR do not know the limit of the motor. Their order is cut off. MPC plans with the limits. A learned controller knows them if they were part of the training.

Row 1 and 2 are enough for the joints of most arms.
Row 3: a few numbers that belong together, near one resting state. Balancing.
Row 4: limits and obstacles count, and the computer has time to plan.
Row 5: contact with the ground, slipping, things that are difficult to describe with a model. The training happens in a simulator before the robot starts. Afterwards the network only has to be evaluated in each step, which is fast.

These are not rivals. One robot often uses several: a learned controller or an MPC gives targets, and PD controllers in the joints follow them.

Ask: "Your robot vacuum cleaner drives along a wall at a distance of 2 cm. Which row?" Row 1.`,
  );
  D.table(
    s,
    [
      ['Controller', 'It has to know', 'Before the start  |  in every step', 'More in'],
      ['**PID**', 'the error', 'tuning  |  a few sums', 'A2.5'],
      ['**PID with the weight known**', 'the masses', 'weigh the arm  |  a few more sums', 'A2.6'],
      ['**Gains from a price list (LQR)**', 'a simple model near one state', 'calculate the gains  |  a few sums', 'A6.G6'],
      ['**Planning ahead (MPC)**', 'a model and the limits', 'build the model  |  a new plan', 'C7'],
      ['**A learned controller**', 'what is good and bad, from many trials', 'long training  |  run the network', 'D2'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.75, 3.7, 3.6, 1.08], fs: 17.5, rowH: [0.5, 0.78, 0.78, 0.78, 0.78, 0.78] },
  );
  key(s, 'Start at the top. Go down when you can say **what** is missing.', 6.0, 0.72, { x: 0.6, w: 12.13, fs: 19 });

  // ════════════════ exercise and wrap-up
  D.section('Exercise and wrap-up', 'A2');

  // FIGURE A2_part2_exercise_first_second.gif | first second of the recording, A2/A2_part2_animations_2d.py first
  s = D.slide(
    'Text left',
    'This week in simulation: hold an arm against gravity',
    [
      'The arm of today, with the same mass and the same motor. You choose the numbers.',
      '**1. Guess first,** because the first run starts by itself. P alone, with KP = 20, lifts the hanging arm. Where will it come to rest: on the green line, above it or below it? By how many degrees?',
      '**2.** Unzip **A2_2_lifting_arm.zip** and open **worlds/lifting_arm.wbt** in Webots. If it is paused, press play. After 6 seconds you get a short report.',
      '**3.** A **control panel** opens in your browser. Put it beside the Webots window.',
    ],
    `THE EXERCISE (2 min)
Open the world once on your own computer before the lecture. Nothing has to be downloaded from inside Webots.

The motor of this world gets a torque. That is unusual for a simulator: many worlds use position motors, and there the simulator has a controller of its own. Here the weight is the students' problem.

THE GUESS: let everybody write it down before the world is opened. The recording stops after one second, so that it does not show the answer. The answer comes from A2.5: 3.53 / 20 = 0.177 rad, 10° below the line.

THE REPORT has five numbers, in this order:
1. Mean error of the last half second, target minus angle. If the arm is at rest, this is the final error.
2. The highest point above the line.
3. How much the arm still swings in the last half second.
4. From when on the angle stays within 2° of the target until the end. The report says "never" if this is not true for at least the last half second.
5. The average error from second 2 on. It is for a target that moves.

An assistant program can write a PID controller in seconds. So the program is given, and the exercise asks for predictions and explanations.`,
  );
  await H.fig(s, G + 'A2_part2_exercise_first_second.gif', 'Recording of the first second in Webots: the arm swings up, past the green line and back, while its angle is plotted', {
    cap: 'The first second in Webots R2027a. The curve shows the angle in degrees.',
    key: 'The report after 6 seconds: **mean error, highest point, swing, and from when on the arm stays close**.',
  });

  // FIGURE A2_part2_exercise_panel_first.png | the control panel of the exercise, A2/A2_part2_panel_picture.py
  s = D.slide(
    'Text left wide',
    'The control panel: six values',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the values for you.',
      'The curves show the angle of the arm, and **who pushes**: P, I, D or the known weight.',
      'Under **Your own values** you can change most of them while the arm moves. They also stand at the top of the program **pid.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press "Run: as delivered", and watch the two charts. The upper one shows the angle and the target. The lower one, "Who pushes?", shows the torque of each part in the colours of this lecture: P orange, I teal, D violet. The known weight is yellow, and the dark line is the torque that the motor really gets, at most 12 Nm. After the run every result is a line in the table, and old curves can be laid in grey behind the new one.

THE PROGRAM: controllers/pid/pid.py. The values at the top have the same names as in the table on this slide. Whoever prefers the program changes them there, saves the file, and loads the world again (File > Reload World). The panel never changes the file.

FOUR MORE VALUES: TARGET (the angle of the line), MAX_TORQUE (12 Nm), LOAD (a load that the program does not know) and SECONDS (time until the report). For tuning by hand take SECONDS = 60, start, and move the sliders while the arm moves.

MASS is the mass in the PROGRAM. The real arm keeps its 1.2 kg.`,
  );
  D.table(
    s,
    [
      ['In pid.py', 'Start value', 'What it is'],
      ['**KP**', '20', 'P: how stiff?'],
      ['**KI**', '0', 'I: how much memory?'],
      ['**KD**', '0', 'D: how much brake?'],
      ['**GRAVITY**', 'False', 'True: add the torque for the weight'],
      ['**MASS**', '1.2 kg', 'Mass of the arm in the program'],
      ['**EVERY**', '1', 'Look in every 1st, 25th … step of 2 ms'],
    ],
    { x: 0.6, y: 3.85, w: 6.1, colW: [1.35, 1.25, 3.5], fs: 14, rowH: 0.4 },
  );
  await D.fit(s, A + 'A2_part2_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1, P alone, is open. It asks whether the arm comes to rest on the line, offers three predictions, and has one button to run it.');

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers 1 to 6 are the numbers in the panel. Let everybody choose or write down the predictions. Experiment 1 can be calculated: the arm rests where Kp × error equals the torque of the weight, so error = 3.53 / 20 = 0.177 rad = 10°.

The results are on the next slide. If students work alone, tell them to stop here first.

Unless something else is written, all other numbers stay as in the first run: KP = 20, KI = 0, KD = 0, GRAVITY = False, MASS = 1.2, EVERY = 1.

EXPERIMENTS 5 AND 6 COMPLETE: KP = 20, KI = 0, KD = 3, GRAVITY = True, with MASS = 1.2 and EVERY = 1. Then MASS = 0.9. For experiment 6 set MASS back to 1.2.

EVERY = 25 means: the controller looks in every 25th time step of 2 ms, so every 50 ms.

TWO MORE IN THE PANEL: experiment 7 hangs a load of 0.5 kg on the arm that the program does not know. Experiment 8 is tuning by hand. For fast students the README has a moving target and windup; both need small changes in the program.`,
  );
  D.table(
    s,
    [
      ['Change in pid.py', 'Write down before you run it'],
      ['**1**  Nothing: KP = 20, KI = 0, KD = 0', 'Does it reach the line? Where does it come to rest?'],
      ['**2**  KD = 1, then KD = 3', 'What does D repair, and what not?'],
      ['**3**  KD = 3 and KP = 40, then 100', 'How does the final error change?'],
      ['**4**  KP = 20, KD = 3 and KI = 10, 40, 120', 'How long does it take, and what is the cost?'],
      ['**5**  KD = 3, KI = 0, GRAVITY = True. Then MASS = 0.9', 'What changes if the program knows the weight?'],
      ['**6**  As 5 with MASS = 1.2, and EVERY = 25, then 40', 'How rarely may the program look at the arm?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.9, 6.23], fs: 18, rowH: [0.48, 0.72, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  D.txt(s, 'Our results are on the next slide. The panel has two more: **7** an unknown load, **8** your own values.', { x: 0.6, y: 6.35, w: 12.1, h: 0.4, fontSize: 18, bold: true });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (4 min)
Measured in Webots R2027a. Differences of some tenths of a degree are normal. Experiment 6 with 80 ms is close to the limit of stability, and there the numbers can differ more.

THE FIRST COLUMN is the mean of the last half second. Where the arm has come to rest, it is the final error. In run 1, in the run with KI = 10 and in the run with 80 ms the arm is still moving.

1. 10.0° below the line, highest point +49°. After 6 s it still swings by 14°.
2. KD = 1: +14°. KD = 3: it does not cross the line. Both rest 10.0° too low.
3. KP = 40: 5.0°, it does not cross the line. KP = 100: 2.0°, and +17°, because KD = 3 is a weak brake for so stiff a spring.
4. KI = 10: it does not pass the line, 0.3° after 6 s and still creeping, within 2° after 2.0 s. KI = 40: +7°, 1.15 s. KI = 120: +26°, 1.14 s.
5. GRAVITY = True: 0.0°, no overshoot, within 2° after 0.5 s. Faster than the three controllers with I from experiment 4. MASS = 0.9: 2.5° too low.
6. 50 ms: +1°, 0.7 s. 80 ms: mean error 10.6°, and in the last half second it still swings by 35°. These are two different numbers. In longer runs we found the limit: with 60 ms the arm comes to rest, with 62 ms it does not.

7. A load of 0.5 kg that the program does not know, KD = 3: P and D 13.9° too low. With the known weight of the arm 4.2° too low. With KI = 40 instead: 0.0°, highest point +5°, 0.9 s. With the known weight and KI = 10: 0.0°, +1°, 0.4 s, the best of the four.

The curves on the slides about I and about the slow loop come from our own simulation. There 50 ms gives 0.9 s, and 80 ms a swing of 58°.

ASK: "Which run would you give to a waiter robot?" Number 5 with the right mass, plus a little KI for the glasses that the model does not know (experiment 7).`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Mean error, last 0.5 s', 'Above the line', 'Within 2° after', 'What it shows'],
      ['**1**  KP = 20', '10.0°, swings by 14°', '49°', 'never', 'P needs an error to push'],
      ['**2**  KD = 1  |  3', '10.0°  |  10.0°', '14°  |  none', 'never', 'D stops only the swing'],
      ['**3**  KP = 40  |  100', '5.0°  |  2.0°', 'none  |  17°', 'never', 'More P needs more D'],
      ['**4**  KI = 10  |  40  |  120', '0.3°  |  0.0°  |  0.0°', 'none  |  7°  |  26°', '2.0  |  1.1  |  1.1 s', 'I arrives. Too much overshoots'],
      ['**5**  weight known  |  MASS = 0.9', '0.0°  |  2.5°', 'none  |  none', '0.5 s  |  never', 'Knowledge is faster'],
      ['**6**  every 50 ms  |  80 ms', '0.0°  |  10.6°, swings by 35°', '1°  |  12°', '0.7 s  |  never', 'A slow loop spoils it'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 2.7, 1.9, 1.83, 2.5], fs: 16, rowH: [0.48, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  src(s, 'Our runs in Webots R2027a, 6 seconds each, start hanging at −90°. KP = 20 where nothing else is written, KD = 3 from experiment 3 on.', 0.6, 6.45);

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the topic numbers and ask five students to complete the sentences.

NEXT: A3 is about sensors. Today we believed every measured angle. That was generous.`,
  );
  H.takeaway(s, [
    ['A2.4', 'A motor works against weight, inertia, coupling and friction. The posture changes the torque that the weight needs.', X.INK],
    ['A2.10', 'A path says where, a trajectory also says when. The motors decide how fast it may be.', X.T],
    ['A2.5', 'P pulls to the target, D calms the motion, I removes the final error. A slow loop spoils all three.', X.A],
    ['A2.6', 'Use what you know in advance, and let feedback correct the rest. Inner loops must react faster.', X.S],
    ['A2.9', 'If one motor has several jobs, use the whole state. Take the simplest controller that works.', AMBER],
  ]);

  H.quiz(
    [
      {
        name: 'torque and motion',
        ask: [
          'An arm of 2.4 kg is horizontal, with its centre of mass 0.25 m from the joint. Which torque holds it?',
          'A small parcel moves twice as far out on a turning arm. How does its inertia change?',
          'How long does a move of 2 cm take, from rest to rest, with 1 m/s² and at most 0.5 m/s?',
          'Our arm has only P, with Kp = 50. How far below the line does it rest?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on the slide after the next one.',
      },
      {
        name: 'control',
        ask: [
          'An arm rests 5° below its target. How large is the D torque?',
          'After being held for some seconds, an arm shoots far past its target. Why?',
          'A controller works with the joint sensor, but swings with a camera. Why?',
          'The position loop orders a speed. Which loop must react faster, and why?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nThese four need no calculation. Let the class explain the reasons aloud. The answers are on the next slide.',
      },
    ],
    [
      '2.4 × 9.81 × 0.25 = **5.9 Nm**.',
      '**Four times** as large. The distance counts squared.',
      '2 × √(0.02 ÷ 1) = **0.28 s**. The way is too short to reach the top speed.',
      '3.53 ÷ 50 = 0.071 rad = **4.0°**.',
      '**Zero.** D sees only the speed, and the arm stands still.',
      '**Windup.** The sum has grown while the arm was held. Stop adding while the motor is at its limit.',
      '**Delay.** The picture arrives late, and pictures come less often than joint angles.',
      'The **speed loop**. If it is slow, the arm overshoots, because the orders are out of date.',
    ],
    `ANSWERS (3 min)
1. 2.4 × 9.81 × 0.25 = 5.9 Nm.
2. Four times as much: the distance counts squared. (This holds for a parcel that is small compared with the distance.)
3. It never reaches the top speed, because the way is shorter than 0.25 m. 2 × √(0.02 / 1) = 0.28 s.
4. 3.53 / 50 = 0.071 rad = 4.0° below the line.
5. Zero. D sees only speed. The 5° are a matter for P, I or a better model.
6. Windup. The sum has grown while the arm was held. Stop adding while the motor is at its limit.
7. Delay. The picture is late, and the loop runs less often. Keep the joint sensor in the fast loop and let the camera give the target. Or reduce the gains.
8. The speed loop. If it reacts slowly, the orders of the position loop are out of date, and the arm overshoots.`,
  );

  D.terms(
    [
      ['Centre of mass', 'The balance point of a body. Gravity pulls there, as if all the mass were in this point.', 'A2.4'],
      ['Torque', 'A turning force: force times the distance from the joint, at a right angle. Unit: newton metre (Nm).', 'A2.4'],
      ['Inertia', 'How strongly a body resists a change of its turning speed. Mass far from the joint counts most.', 'A2.4'],
      ['Coupling', 'When one joint moves, it pushes the others as well.', 'A2.4'],
      ['Friction', 'A force between touching parts that works against their motion. At rest it is usually larger.', 'A2.4'],
      ['Stick-slip', 'A part sticks, is pulled harder, then jumps, again and again.', 'A2.4'],
      ['Dynamics', 'How torques and motion belong together. Forward: torque known. Inverse: motion known.', 'A2.4'],
      ['Time step', 'The short piece of time that a simulator or a controller handles at once, for example 0.002 s.', 'A2.4'],
      ['Gravity compensation', 'The motors carry exactly the weight of the arm. An arm at rest then stays where you leave it.', 'A2.4'],
      ['Path', 'The line that a robot follows in space, without any statement about time.', 'A2.10'],
      ['Trajectory', 'A path with a timetable: where the robot has to be at each moment.', 'A2.10'],
      ['Jerk', 'How fast the acceleration changes. Motions with little jerk are gentle to gears and loads.', 'A2.10'],
      ['Spline', 'One smooth curve through several points, put together from simple pieces.', 'A2.10'],
      ['Open loop', 'The program sends its orders and does not look at the result.', 'A2.5'],
      ['Feedback', 'The result is measured, compared with the target, and changes the next action. The loop is closed.', 'A2.5'],
      ['Error', 'Target minus measured value.', 'A2.5'],
      ['Gain', 'The number that decides how strongly a controller reacts. In a PID controller: Kp, Ki and Kd.', 'A2.5'],
      ['PID', 'A controller with three parts: P for the error now, I for its sum over time, D for the speed.', 'A2.5'],
      ['Filter', 'An average over the last values. It removes noise and adds a little delay.', 'A2.5'],
      ['Rise time', 'The time from 10% to 90% of the way to the final value.', 'A2.5'],
      ['Overshoot', 'How far the motion goes past the value where it finally comes to rest.', 'A2.5'],
      ['Damping', 'Taking energy out of a swing, so that it dies out.', 'A2.5'],
      ['Settling time', 'The time after which a value stays close to its final value.', 'A2.5'],
      ['Final error', 'The distance to the target that is left when everything has come to rest. Also: steady-state error.', 'A2.5'],
      ['Windup', 'The sum of the I part grows although the motor cannot do more. An overshoot follows.', 'A2.5'],
      ['Feedforward', 'Torque that is calculated from a model in advance, before an error appears.', 'A2.6'],
      ['Cascade', 'Control loops inside each other. The outer loop gives the target for the next inner one.', 'A2.6'],
      ['State', 'All numbers about the present moment that decide what happens next, such as angles and speeds.', 'A2.9'],
      ['LQR', 'A method that finds the gains for the whole state from a price list. Good near one state.', 'A2.9'],
      ['MPC', 'Model predictive control: plan ahead with a model, take the first step, plan again.', 'A2.9'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word is explained.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['armstrong1994', 'takegaki1981', 'singer1990', 'flash1985', 'minorsky1922', 'ziegler1942', 'astrom2021', 'desborough2002', 'maxon_epos4', 'px4_controllers', 'kaufmann2023', 'williams2017', 'dicarlo2018'],
      },
      {
        head: 'Go deeper',
        ids: ['luh1980', 'featherstone2008', 'carpentier2019', 'mujoco_doc', 'hollerbach1984', 'berscheid2021', 'siciliano2016', 'polyak1964', 'lessard2016', 'an2018pid'],
      },
      {
        head: 'To read next',
        ids: [['lynch2017', 'Free PDF from the authors. Chapters 8, 9 and 11'], ['corke2023', 'With programs'], ['tedrake_underactuated', 'Free online. For A6 and C7']],
      },
      { head: 'Robot models and programs', ids: [['menagerie', 'UR5e, Skydio X2']], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      { head: 'Made for this course', lines: ['All pictures, animations and charts, computed with these models, with the arm of today or with the two-link arm'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A2.G11', 'The equation of motion from energies', 'Lagrange for one and two joints, M, C and g, three useful properties'],
      ['A2.G12', 'Newton-Euler and the inertia matrix', 'Ten numbers for a body, gears, two passes through the arm'],
      ['A2.G13', 'Time steps and friction in a simulator', 'Two orders of two lines, a program, the friction curve'],
      ['A2.G14', 'Polynomials, splines and time scaling', 'Formulas for profiles, joints together, torque and speed'],
      ['A2.G15', 'Gains from a model of the arm', 'Natural frequency, critical damping, the limit for Ki'],
      ['A2.G16', 'PID as a program, and anti-windup', 'Twenty lines of Python, their details, three ways to stop the sum'],
      ['A2.G17', 'Computed torque control', 'The whole model in the loop, a test, and its limits'],
      ['A2.G18', 'How fast must the inner loop be?', 'Damping of a cascade'],
      ['A2.G19', 'PID and the training of neural networks', 'Two ways to compare them'],
    ],
    `GO DEEPER
Nine items for readers who want the derivations, the limits and the literature. They need derivatives, vectors and matrices (A0).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.`,
  );

  // ──────────────── G11
  s = D.deep(
    'A2.G11',
    'Text left',
    'From energies to the equation of motion',
    [
      'This item derives the sum of A2.4 in symbols, for one joint, two joints and any arm.',
      '**Lagrange’s method** needs two energies, the kinetic energy T and the potential energy V, and no forces between the links.',
      'In our arm the centre of mass is at the height c·sin q. T leads to the term with the acceleration, V to the torque of the weight.',
      'With numbers: 0.128 q̈ + 3.53 cos q = τ − 0.1 q̇.',
    ],
    `LAGRANGE FOR ONE JOINT
Step by step: L = ½ I q̇² − m g c sin q. ∂L/∂q̇ = I q̇, its time derivative I q̈. ∂L/∂q = −m g c cos q. So I q̈ + m g c cos q = τ − b q̇.

T: every point of the link turns with q̇, so T = ½ I q̇² with I about the JOINT.

Friction is not contained in L. It takes energy away and is added on the right side as a torque.

The method works in any coordinates that describe the arm completely. That is why it is popular for pen and paper. Programs use Newton-Euler (A2.G12), because the symbols explode with the number of joints.`,
  );
  H.formula(s, E + 'lagr', null, 5.7, 1.35, 7.03, 1.25, { fs: 22 });
  D.txt(s, '**One joint:** angle q from the horizontal, inertia I, mass m at distance c, friction b.', { x: 5.75, y: 2.8, w: 6.9, h: 0.65, fontSize: 16 });
  H.formula(s, E + 'one', null, 5.7, 3.55, 7.03, 0.95, { fs: 20 });
  D.table(
    s,
    [
      ['Term', 'Meaning', 'Our arm, horizontal'],
      ['[[t|I q̈]]', 'speed up the mass', '2.56 Nm at 20 rad/s²'],
      ['[[k|m g c cos q]]', 'carry the weight', '3.53 Nm'],
      ['[[g|b q̇]]', 'friction in the joint', '0.1 Nm at 1 rad/s'],
    ],
    { x: 5.7, y: 4.75, w: 7.03, colW: [1.9, 2.5, 2.63], fs: 16, rowH: 0.45 },
  );

  s = D.deep(
    'A2.G11',
    'Text top',
    'Two links: the matrices with real numbers',
    ['Write the places of all masses with q₁ and q₂, square their speeds, add up. The mixed terms q̇₁q̇₂ give the coupling. The result for the arm of part 1 with 0.8 kg in the hand:'],
    `TWO LINKS
Links 0.40 and 0.30 m, masses 2.0 and 1.2 kg (uniform rods), 0.8 kg in the hand.

A = I₁ + m₁c₁² + I₂ + m₂(l₁² + c₂²), with the load included = 0.535 kg m²
D = I₂ + m₂c₂² = 0.108 kg m²
h = m₂ l₁ c₂ = 0.168 kg m²
g₁ = 11.77 Nm, g₂ = 4.12 Nm

Check: stretched (q₂ = 0): M₁₁ = 0.535 + 2 × 0.168 = 0.871, the value of the main slide.

THE EXAMPLE: M q̈ = (0.703·3 + 0.192·4, 0.192·3 + 0.108·4) = (2.877, 1.008). C q̇ = (0.291, 0.327). Gravity (10.194, 0), because the second link points straight up. Sum: (13.362, 1.335) Nm. The Newton-Euler program of A2.G12 gives the same numbers.

In C, the terms with q̇₁² or q̇₂² are called centrifugal, those with q̇₁q̇₂ Coriolis. C is not unique; this is the usual choice (Christoffel symbols).`,
  );
  H.formula(s, E + 'M2', null, 0.6, 2.35, 8.1, 1.2, { fs: 18 });
  H.formula(s, E + 'g2', null, 8.9, 2.35, 3.83, 1.2, { fs: 18 });
  D.txt(s, 'A = 0.535, D = 0.108, h = 0.168 (kg m²), g₁ = 11.77, g₂ = 4.12 (Nm)', { x: 0.6, y: 3.68, w: 12.1, h: 0.35, fontSize: 17, bold: true });
  D.table(
    s,
    [
      ['q = (30°, 60°), q̇ = (1.5, −2) rad/s, q̈ = (3, 4) rad/s²', 'Shoulder (Nm)', 'Elbow (Nm)'],
      ['[[t|M q̈]]  speeding up', '2.88', '1.01'],
      ['[[s|C q̇]]  coupling through speed', '0.29', '0.33'],
      ['[[k|g]]  weight', '10.19', '0.00'],
      ['**Torque of the motors**, without friction', '**13.36**', '**1.34**'],
    ],
    { x: 0.6, y: 4.2, w: 12.13, colW: [7.33, 2.4, 2.4], fs: 17, rowH: 0.47, align: ['left', 'right', 'right'] },
  );

  s = D.deep(
    'A2.G11',
    'Text top',
    'The same equation for every arm',
    ['q is now a list of all joint angles, and M is a matrix. The structure stays the same for 2 joints or 30.'],
    `THE MANIPULATOR EQUATION
WHERE Jᵀ F COMES FROM: compare powers. The motors deliver τᵀq̇. Without friction this must be the rate of change of the energy of the arm plus the power that the hand gives to its surroundings, Fᵀv = FᵀJq̇. This holds for every q̇, so the torques contain JᵀF. It is the transposed Jacobian of A2.8.

SIGN: F is the force that the hand exerts on its surroundings, the convention of the whole course. If a force ON the hand is given, for example a hanging bag or a push, then F = −F_ext, and the term becomes −JᵀF_ext.

LEGGED ROBOTS and drones have the same equation with a base that can move freely. For its six coordinates there is no motor, and the right side is zero there (B4).

READING AN UNKNOWN TORQUE: if a robot measures more torque than the model predicts, contact is one explanation. Wrong payload, friction and a sensor offset look the same. A threshold and a second sign are needed. This helps a program, but it protects no people. For that a robot needs a safety function that was made and tested for it (B2.G24).`,
  );
  H.formula(s, E + 'full', null, 0.6, 2.05, 12.13, 1.05, { fs: 28 });
  D.table(
    s,
    [
      ['Symbol', 'Name', 'What it does'],
      ['[[t|M(q)]]', 'inertia matrix', 'Accelerating one joint also needs torque in the others'],
      ['[[s|C(q, q̇) q̇]]', 'Coriolis and centrifugal torques', 'Grow with the square of the speed. Zero at rest'],
      ['[[k|g(q)]]', 'gravity torques', 'Depend only on the posture'],
      ['**J(q)ᵀ F**', 'contact', 'F: force and moment that the **hand exerts on its surroundings**'],
      ['[[a|τ]]', 'motor torques', 'At the joints, after the gears'],
    ],
    { x: 0.6, y: 3.25, w: 12.13, colW: [1.8, 3.4, 6.93], fs: 17, rowH: [0.45, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  src(s, `Derivations: ${cites('lynch2017', 'siciliano2016')}, chapters on dynamics.`, 0.6, 6.66);

  s = D.deep(
    'A2.G11',
    'Text left',
    'Three properties that controllers use',
    [
      '**M is symmetric and positive definite.** So it can be inverted in every posture.',
      '**The coupling torques create no energy.** With the usual choice of C, Ṁ − 2C is skew-symmetric. This helps to prove that PD with gravity compensation reaches its target.',
      '**The equation is linear in the masses.** For each link π holds ten numbers: mass, mass × centre (3), inertia about the joint (6). Without friction and contact the torque is Y times π.',
    ],
    `THREE PROPERTIES
1. In the example M = [[0.703, 0.192], [0.192, 0.108]] with eigenvalues 0.051 and 0.759, both positive. Kinetic energy ½ q̇ᵀMq̇ is positive for every motion, and that is the reason.

2. In the example Ṁ − 2C = [[0, 0.1455], [−0.1455, 0]]. The proof (Takegaki and Arimoto, 1981) uses the energy of arm plus springs as a function that can only decrease. It assumes: exact gravity model, no motor limits, no delay, constant target.

3. Why mass × centre, and the inertia about the joint frame: for one link the torque contains m, m·c and I + m·c². It is linear in these products, but not in c alone.

Y is called the regressor. Move the robot along rich trajectories, record q and τ, compute Y, solve for π. Only some combinations of the masses can be found, because not every parameter influences the torques of a fixed arm. Friction and contact are not in these ten numbers. So take them away from the motor torque first, as on the left side of the formula, or add friction parameters to π. In our arm, forgotten friction is 0.1 Nm at 1 rad/s.

SAFETY: check such a motion in a simulation first, with the limits of the joints. On the real arm nobody stands within reach.

Adaptive controllers do the same while the robot works.`,
  );
  H.formula(s, E + 'skew', null, 5.7, 1.35, 7.03, 1.1, { fs: 20 });
  D.table(
    s,
    [
      ['Property', 'Used for'],
      ['M positive definite', 'Solving for the acceleration'],
      ['Ṁ − 2C skew-symmetric', 'Proofs of stability with energy'],
      ['Linear in π', 'Measuring a real arm'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [2.9, 4.13], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62] },
  );
  key(s, 'The proof assumes an exact gravity model and motors without limits. **A real arm has neither.**', 5.3, 1.15, { fs: 17 });
  src(s, `Stability of PD with gravity compensation: ${cites('takegaki1981')}.`, 5.7, 6.6, 7.03);

  // ──────────────── G12
  s = D.deep(
    'A2.G12',
    'Text left',
    'Ten numbers describe a stiff body',
    [
      'This item shows how a program computes the torques of any arm, and which numbers it needs.',
      'A stiff body needs ten: the mass, three numbers for the centre of mass, and six for the **inertia tensor**, a symmetric matrix.',
      'Its eigenvalues are the inertias about three axes at right angles, the principal axes.',
      '**Check model files:** all three must be positive, and none larger than the sum of the other two.',
    ],
    `INERTIA TENSOR
Box with mass m and edges a, b, c along x, y, z: I_xx = m(b² + c²)/12, and so on.

Example of the slide: 1.2/12 × (0.06² + 0.06²) = 0.00072, and 1.2/12 × (0.60² + 0.06²) = 0.0364 kg m².

THE TRIANGLE RULE: I_xx + I_yy − I_zz = 2∫z² dm, which cannot be negative. Many hand-written URDF files break it. Simulators then refuse the file, or behave strangely.

TYPICAL MISTAKES in model files: tensor in g mm² instead of kg m² (a factor of 10⁹), tensor about the wrong point (URDF expects the centre of mass), a mass of 1 kg for every link as a placeholder.`,
  );
  H.formula(s, E + 'tensor', 'On the diagonal: inertia about x, y and z. Off the diagonal: zero for the principal axes.', 5.7, 1.35, 7.03, 1.6, { fs: 18, split: 3.3, size: 16 });
  D.table(
    s,
    [
      ['Rod 0.60 × 0.06 × 0.06 m, 1.2 kg', 'Inertia (kg m²)'],
      ['about its long axis', '0.0007'],
      ['about a cross axis', '0.0364'],
      ['about a cross axis at its **end**', '0.1444'],
    ],
    { x: 5.7, y: 3.2, w: 7.03, colW: [4.4, 2.63], fs: 17, rowH: 0.52, align: ['left', 'right'] },
  );
  key(s, 'Turning the rod about its end needs **four times** the torque.', 5.55, 1.0, { fs: 17 });

  s = D.deep(
    'A2.G12',
    'Text left',
    'Other axes, and the motor behind a gear',
    [
      '**Steiner’s rule** moves the axis. The inertia about a parallel axis grows by mass × distance². For the rod: 0.0364 + 1.2 × 0.30² = 0.144 kg m².',
      '**Gears.** Behind a gear with ratio N, the rotor of the motor turns N times faster than the joint. The joint feels its inertia multiplied by N².',
      'A small rotor with 3 × 10⁻⁵ kg m² behind a ratio of 100 counts as 0.3 kg m²: more than twice our whole arm.',
    ],
    `ROTOR INERTIA
Why the square: the torque of the rotor's inertia is multiplied by N on its way out, and the rotor also accelerates N times as much.

CONSEQUENCES
1. A large gear ratio hides the changes of the arm's inertia. The motor sees mostly its own rotor, the joints seem uncoupled, and simple controllers with fixed gains work well. This is one reason why PID in each joint is enough for many industrial arms.
2. The arm feels heavy from outside. In a collision the rotor adds to the impact. Arms for work near people and legged robots therefore often use small ratios and large motors (A4).
3. A simulation without rotor inertia is too lively. In MuJoCo the setting is called armature.`,
  );
  H.formula(s, E + 'steiner', 'First term: about the centre of mass. m mass, d distance of the two axes', 5.7, 1.35, 7.03, 1.1, { fs: 24, split: 3.4, size: 16 });
  H.formula(s, E + 'rotor', 'N gear ratio. Inertia that the joint feels', 5.7, 2.6, 7.03, 1.1, { fs: 22, split: 3.9, size: 16 });
  D.table(
    s,
    [
      ['Gear ratio N', 'Rotor felt at the joint', 'Share of our arm'],
      ['1', '0.00003 kg m²', '0.02%'],
      ['10', '0.003 kg m²', '2%'],
      ['50', '0.075 kg m²', '59%'],
      ['100', '0.300 kg m²', '234%'],
    ],
    { x: 5.7, y: 3.95, w: 7.03, colW: [1.7, 2.5, 2.83], fs: 16.5, rowH: 0.5, align: ['left', 'right', 'right'] },
  );

  s = D.deep(
    'A2.G12',
    'Text left',
    'Newton-Euler: motion outwards, forces inwards',
    [
      'Programs do not write out the matrices. They walk through the arm twice.',
      '**Outwards**, from the base to the hand: each link gets its turning speed ω, its angular acceleration and the acceleration of its centre from the link before it.',
      '**Inwards**, from the hand to the base: force and moment that each link needs, plus what it must pass on to the next one.',
      'The motor torque is the part of the moment along the joint axis.',
      '**Gravity costs nothing extra:** let the base accelerate upwards with 9.81 m/s².',
    ],
    `RECURSIVE NEWTON-EULER
Luh, Walker and Paul (1980) published this order of calculation, with speeds and accelerations referred to each link's own frame. The work grows in proportion to the number of joints. Writing out the Lagrange equations naively grows much faster.

SPEED: for a UR5e, MuJoCo needs about 2 microseconds for positions, speeds and this algorithm on the computer used for these slides (called from Python, kinematics and mj_rne).

SYMBOLS: z joint axis, r_i from the joint to the centre of mass, I_i tensor in world directions about the centre of mass. f_i and n_i: force and moment that link i−1 exerts on link i. At the end of the chain, f and n are the force and moment that the hand exerts on its surroundings.

"Levers × forces" stands for r × f terms: the moment of each force about the joint i. A complete program for a planar arm is in A2_part2_numbers.py.`,
  );
  await H.fig(s, A + 'A2_part2_G12_two_passes.png', 'Drawing: speeds and accelerations are computed from the base to the hand, forces and moments from the hand back to the base');
  D.card(s, 5.7, 4.7, 7.03, 0.85);
  D.eq(s, E + 'out', 5.85, 4.7, { fs: 18, w: 6.73, h: 0.85 });
  D.card(s, 5.7, 5.68, 7.03, 0.85);
  D.eq(s, E + 'in', 5.85, 5.68, { fs: 18, w: 6.73, h: 0.85 });
  src(s, `${cites('luh1980')}; ${cites('featherstone2008')}.`, 5.7, 6.62, 7.03);

  s = D.deep(
    'A2.G12',
    'Text left',
    'One function, five uses',
    [
      'Call the two passes **ID(q, q̇, q̈)**, for inverse dynamics. It returns the torques.',
      'With zeros at the right places it gives each part of the equation alone.',
      'For long chains, Featherstone’s **articulated-body algorithm** finds q̈ without M. Its work grows in proportion to the number of joints.',
    ],
    `FROM ID TO EVERYTHING
Check with the two-link arm: the columns from ID are (0.703, 0.192) and (0.192, 0.108), the matrix of A2.G11.

COST: solving with M costs up to n³ operations. For 6 or 7 joints this is small, and the matrix is useful for control anyway. For a humanoid with 30 joints or a rope with 100 links the difference counts.

LIBRARIES: Pinocchio (Carpentier et al., 2019) offers these algorithms and their derivatives for a URDF model. MuJoCo offers mj_rne, mj_fullM and mj_inverse. Write the algorithm once for learning, then use a library.

DERIVATIVES of the dynamics are needed for LQR (A6), MPC and trajectory optimisation (C7).`,
  );
  D.table(
    s,
    [
      ['You want', 'You call'],
      ['Torques for a planned motion', '[[t|ID(q, q̇, q̈)]]'],
      ['Weight only', '[[t|ID(q, z, z)]]'],
      ['Weight and coupling', '[[t|ID(q, q̇, z)]]'],
      ['Column i of M', '[[t|ID(q, z, eᵢ)]] without gravity'],
      ['Acceleration', 'Solve M q̈ = τ − ID(q, q̇, z)'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.5, 3.53], fs: 17, rowH: [0.48, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'z is a list of zeros. eᵢ has a 1 at place i and zeros elsewhere. **Test your own program** in this way.', 5.25, 1.1, { fs: 17 });
  src(s, `Algorithms: ${cites('featherstone2008')}. Library: ${cites('carpentier2019')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G13
  s = D.deep(
    'A2.G13',
    'Text left',
    'The order of two lines decides about the energy',
    [
      'This item explains why one of the two pendulums went over the top, and shows the simulator as a program.',
      '**Explicit Euler** moves with the old speed. For small swings each step multiplies the energy by 1 + h²ω². With h = 0.03 s and ω² = 9.81 s⁻² the energy grows by 34% in each second.',
      '**Semi-implicit Euler** uses the new speed. For a small swing its energy goes up and down, but does not run away, as long as h is smaller than 2/ω, here 0.63 s. This is a limit for **stability**, and only for small swings. For accuracy h must be much smaller.',
      'More accurate methods exist (C2.1). Many physics engines choose this one, because it is cheap.',
    ],
    `EULER METHODS
One step of explicit Euler for q̈ = −ω²q: multiply the state (ωq, q̇) by [[1, hω], [−hω, 1]]. Its length grows by √(1 + h²ω²), so the energy grows by 1 + h²ω².

(1 + 0.00883)^(1/0.03) = 1.34 per second. With h = 0.002: 1.02 per second.

The pendulum of the chart starts at 50°, where the small-swing formula is only approximate. Measured: 166% after 2 s, 259% after 4 s.

SEMI-IMPLICIT (also symplectic) Euler keeps a quantity close to the energy constant. That is why planets stay on their orbits in such a simulation.

STABLE IS NOT ACCURATE: from 50°, over 12 s, the energy stays between 96% and 105% with h = 0.03 s. With h = 0.3 s it moves between 68% and 176%, although 0.3 is below the limit of 0.63 s.

THE LIMIT comes from the linear equation, for a small swing without friction. It does not hold for the pendulum of the chart: from 50° with h = 0.60 s, still below 0.63 s, it turns over the top again and again, and within 12 s its energy reaches 137 times the value of the start.

With damping, contacts and controllers the picture changes: a stiff spring (a large Kp) needs a small step, h < 2/ω with ω = √(Kp/I). MuJoCo's default is semi-implicit, with implicit treatment of joint damping (December 2026).`,
  );
  chart(s, J.et, [['Old speed (explicit)', J.eex, 'a'], ['New speed (semi-implicit)', J.ese, 's']], { h: 3.5, title: 'Energy of the pendulum, % of the start, h = 0.03 s', lo: 0, hi: 600, unit: 100, x1: 9, xu: 1, xf: '0', alt: 'The energy with explicit Euler grows from 100 to more than 500 percent in nine seconds, with semi-implicit Euler it stays near 100 percent' });
  D.card(s, 5.7, 4.95, 7.03, 0.78);
  D.eq(s, E + 'explicit', 5.85, 4.95, { fs: 19, w: 6.7, h: 0.78 });
  D.card(s, 5.7, 5.83, 7.03, 0.78);
  D.eq(s, E + 'semi', 5.85, 5.83, { fs: 19, w: 6.7, h: 0.78 });

  s = D.deep(
    'A2.G13',
    'Text left',
    'The simulator as a program',
    [
      'Ten lines of Python are enough for a pendulum. The three comments are the three steps of the main slide.',
      'Start it, then swap the lines 2 and 3, set h to 0.03 and look at the angles.',
      'To make our arm out of it, change line 1: add the torque of the motor and the friction, and divide by the inertia.',
      'To make a robot simulator out of it, line 1 becomes the solution of M q̈ = τ − C q̇ − g, plus the forces of all contacts.',
    ],
    `THE PROGRAM
File: A2/A2_part2_code_pendulum.py. It prints 0.002: after ten seconds the pendulum happens to be close to its lowest point.

For our arm, line 1 would be: accel = (tau - 0.1 * speed - 3.53 * cos(angle)) / 0.128, with the angle measured from the horizontal.

HOW FAST: this loop makes more than 10 million steps per second on the computer used for these slides. A robot with many joints and contacts needs far more work per step. Programs that run on graphics processors therefore simulate thousands of robots side by side (C2, D2).

WHAT IS MISSING: contacts. They make up most of the code of a physics engine (C2).`,
  );
  D.code(s, rd('A2_part2_code_pendulum.py'), 5.7, 1.35, 7.03, 3.9, 14.5);
  key(s, 'With h = 0.002 s these are 5,000 steps for **10 seconds** of motion.', 5.45, 0.9, { fs: 17 });

  s = D.deep(
    'A2.G13',
    'Text left',
    'A curve for friction',
    [
      '**At rest** friction holds against any torque up to the **static** limit τₛ. The formula is for a joint that **moves**: friction falls to the constant **Coulomb** part, and the **viscous** part of the grease grows with the speed.',
      'The dip is called the Stribeck effect. There moving faster makes friction smaller, and this helps stick-slip to start.',
      '**In a simulator** the jump at zero speed is difficult. Most programs replace it by a steep but smooth curve, or treat sticking as a rule that is solved in each step.',
    ],
    `FRICTION MODEL
Values of the curve: τ_c = 0.6 Nm, τ_s = 1.0 Nm, v_s = 0.12 rad/s, b = 0.25 Nm s/rad. These are invented, typical for no special joint. At 2 rad/s the viscous part makes the sum 1.1 Nm, more than the static limit.

AT REST the formula does not apply. Friction then equals the torque that tries to move the joint, with the opposite sign, until τ_s is reached.

COMPENSATION: a controller can add the friction torque of the planned speed (feedforward). Use the PLANNED speed. The measured one jumps around zero, and the compensation would shake the joint. Compensate a little less than the full amount, because too much makes the joint move by itself.

MORE COMPLETE MODELS describe the surfaces as small brushes that bend before they slide. Armstrong-Hélouvry, Dupont and Canudas de Wit (1994) review models and compensation.

For learning in simulation, friction is one of the first values to vary at random, because it is known so badly (C2).`,
  );
  chart(s, J.fw, [['With Stribeck effect', J.fr, 'a'], ['Coulomb and viscous only', J.frc, 'g']], { h: 3.9, title: 'Friction torque of a moving joint (Nm), example values', xt: 'Speed (rad/s)', x1: 2, lo: 0, hi: 1.2, unit: 0.2, fmt: '0.0', alt: 'Friction torque over speed: high at rest, a dip at low speed, then a slow rise' });
  H.formula(s, E + 'stribeck', null, 5.7, 5.35, 7.03, 1.05, { fs: 20 });
  src(s, `${cites('armstrong1994')}. The numbers of the curve are examples.`, 5.7, 6.55, 7.03);

  // ──────────────── G14
  s = D.deep(
    'A2.G14',
    'Text left',
    'Polynomials for one move',
    [
      'This item gives the formulas behind the speed profiles.',
      'σ = t/T is the share of the time, s the share of the way D.',
      'Place and speed at both ends are four conditions: a **cubic** polynomial. Zero acceleration at both ends makes six: a **quintic**.',
      'Between two points of rest the quintic has the least jerk: the smallest integral of the squared jerk.',
    ],
    `POLYNOMIALS
Derivation of the quintic: s = a₃σ³ + a₄σ⁴ + a₅σ⁵ because s, s', s'' are zero at σ = 0. At σ = 1: s = 1, s' = 0, s'' = 0. Three linear equations give 10, −15, 6.

Least jerk: the Euler-Lagrange equation of ∫(s''')² is s⁽⁶⁾ = 0, so the solution is a polynomial of degree five. Flash and Hogan used this in the plane for hand movements.

Peak values of the quintic: 15/8 = 1.875 at σ = 1/2; 10/√3 = 5.774 at σ = (3 ∓ √3)/6 = 0.211 and 0.789.

For a given limit v and a: T = max(1.875 D/v, √(5.774 D/a)). For 1 m with 0.5 m/s and 1 m/s² this is 3.75 s. The trapezoid needs 2.5 s with the same limits. The table compares the profiles at equal time, and there the quintic breaks the speed limit of 0.5 m/s.

TRAPEZOID: way D = v (T − v/a). If D and T are given, you choose v (between D/T and 2D/T), and a = v / (T − D/v) follows. For 0.5 m/s: 0.5 / (2.5 − 2) = 1 m/s².

Higher speeds at the ends, or a moving goal, only change the conditions. The equations stay linear.`,
  );
  D.card(s, 5.7, 1.35, 3.42, 0.95);
  D.eq(s, E + 'cubic', 5.8, 1.35, { fs: 20, w: 3.2, h: 0.95 });
  D.card(s, 9.31, 1.35, 3.42, 0.95);
  D.eq(s, E + 'quintic', 9.41, 1.35, { fs: 20, w: 3.2, h: 0.95 });
  D.table(
    s,
    [
      ['Way D in time T', 'Trapezoid', 'Cubic', 'Quintic'],
      ['Top speed', 'v (you choose)', '1.5 D/T', '1.875 D/T'],
      ['Top acceleration', 'v / (T − D/v)', '6 D/T²', '5.77 D/T²'],
      ['Acceleration jumps', '4 times', 'at both ends', 'never'],
      ['1 m in 2.5 s: speed', '0.50 m/s', '0.60 m/s', '0.75 m/s'],
      ['… and acceleration', '1.00 m/s²', '0.96 m/s²', '0.92 m/s²'],
    ],
    { x: 5.7, y: 2.55, w: 7.03, colW: [2.2, 1.75, 1.5, 1.58], fs: 15.5, rowH: [0.46, 0.5, 0.5, 0.5, 0.5, 0.5] },
  );
  key(s, 'Smooth ends need a **higher top speed**.', 5.75, 0.85, { fs: 17 });

  s = D.deep(
    'A2.G14',
    'Text left',
    'Time of a trapezoid, and the S-curve',
    [
      'The trapezoid has two cases. Up to a way of v²/a it is a triangle, and the time depends only on a. Beyond it, each metre costs 1/v.',
      'An **S-curve** also limits the jerk j. The corners of the speed curve become round, because the acceleration rises over a time a/j and does not jump.',
      'With j = 4 m/s³ our metre takes 0.25 s longer: 2.75 s.',
      'The added time is a/j, if the way is long enough to reach a and v.',
    ],
    `TRAPEZOID AND S-CURVE
Triangle: half the way D/2 = ½ a t², so t = √(D/a), and T = 2√(D/a). Border: both formulas give 2v/a at D = v²/a. For v = 0.5, a = 1: 0.25 m.

S-curve: T = D/v + v/a + a/j = 2 + 0.5 + 0.25 = 2.75 s. It has seven phases in general. Shorter ways leave some of them out, and the case distinction becomes long. That is a good reason to use a library.

ONLINE GENERATORS: Ruckig (Berscheid and Kröger, 2021) finds the fastest motion within limits for speed, acceleration and jerk, also from a start in full motion, in microseconds, for many joints. So a robot can change its goal in the middle of a move. The start and the goal must be possible: a joint that is at its speed limit and still speeding up cannot stay below the limit, because the acceleration cannot vanish at once. The planning program MoveIt 2 uses it (December 2026).`,
  );
  chart(s, J.at, [['Trapezoid, 2.5 s', J.atr, 'a'], ['S-curve, 2.75 s', J.asc, 's']], { h: 3.7, title: 'Acceleration (m/s²), 1 m with 0.5 m/s and 1 m/s²', x1: 2.8, lo: -1.2, hi: 1.2, unit: 0.4, fmt: '0.0', alt: 'Acceleration over time: the trapezoid jumps to plus and minus 1, the S-curve rises and falls along ramps' });
  H.formula(s, E + 'trapall', null, 5.7, 5.15, 7.03, 1.15, { fs: 20 });
  src(s, `Fast generator with limited jerk: ${cites('berscheid2021')}.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A2.G14',
    'Text left',
    'All joints together, and splines',
    [
      '**Together.** One joint must turn by 90°, another one by 20°. With 120°/s and 400°/s² they need 1.05 s and 0.45 s. Stretch the profile of the faster one to 1.05 s. Then both start and stop together.',
      '**A cubic spline** has one cubic for each interval between two points. Neighbours agree in place, speed and acceleration. The unknown speeds at the points follow from a system of linear equations with three diagonals.',
      'It knows **nothing** about limits. Check it.',
    ],
    `JOINTS AND SPLINES
Times: 90/120 + 120/400 = 1.05 s. 20° is shorter than 120²/400 = 36°, so a triangle: 2√(20/400) = 0.447 s.

OF ALL CURVES through these points with speed zero at both ends, the cubic spline has the smallest integral of the squared acceleration.

SPLINE CONDITIONS for n intervals: 4n unknown numbers; 2n for the places, n−1 each for speed and acceleration, 2 for the ends (speed zero: "clamped").

In the chart: speed of the spline up to 1.07 rad/s, of the motion with stops up to 1.50 rad/s. Highest angle of the spline 1.041 rad at 1.57 s.

WHEN THE CURVE MUST NOT OVERSHOOT: use more points, choose lower speeds at the points (monotone splines, PCHIP), or put bounds on B-spline control points, because a B-spline stays inside the hull of its control points.

TIMES at the points are free as well. Choosing them well is a small optimisation problem (C7).`,
  );
  chart(s, J.vt, [['Spline', J.vsv, 's'], ['Stop at every point', J.vstv, 't']], { h: 4.3, title: 'Speed of one joint (rad/s) through the four points', lo: -1.6, hi: 1.6, unit: 0.4, fmt: '0.0', alt: 'Speed over time: the spline passes the middle points with speed, the other motion stops at each point and needs peaks of 1.5 rad/s' });
  key(s, 'Peak speed **1.07** instead of **1.50 rad/s**, in the same three seconds.', 5.8, 0.8, { fs: 17 });

  s = D.deep(
    'A2.G14',
    'Text left',
    'Time scaling: the same path at another speed',
    [
      'Write the path as q(s), and let s(t) run through it. Then the torque splits into a part for the **motion** and a part for the **weight**.',
      'Play the motion k times as fast: the motion part grows by k², the weight part stays the same.',
      'So one calculation of both parts along the path is enough to find the fastest speed at which every motor stays below its limit.',
      'If the weight alone is above the limit, no slower motion helps.',
    ],
    `TIME SCALING
Hollerbach (1984) described this property. q̇ = q′ṡ and q̈ = q′s̈ + q″ṡ². Put this into the equation of motion, and collect.

Friction is left out. Coulomb friction behaves like the weight (no change with speed), viscous friction grows with k.

EXAMPLE: two-link arm, hand from (0.55, 0.10) to (0.10, 0.55) m with a minimum-jerk profile in the joints. Largest shoulder torques. The largest values of the two parts lie close together, after 21% and 19% of the time. So here the largest sum is almost the sum of the largest values. In general it is smaller.

WITH A SHOULDER LIMIT OF 30 Nm: calculate the sum at every point of the path for a given T, and look for the shortest T. The result is 0.513 s, so take 0.52 s: 29.5 Nm at the shoulder, 6.8 Nm at the elbow. The quick estimate (30 − 13.45)/4.35 = k², k = 1.95 gives 0.51 s, and there the shoulder needs 30.2 Nm. Check every joint, and both directions of the torque.

THE NEXT STEP is to let k change along the path: fast where there is reserve, slow where there is none. This gives the time-optimal motion along a given path. The free path is a topic of C7.`,
  );
  H.formula(s, E + 'scale', null, 5.7, 1.35, 7.03, 1.45, { fs: 20 });
  D.table(
    s,
    [
      ['Shoulder torque (Nm)', 'T = 1.0 s', 'T = 0.5 s', 'Factor'],
      ['Motion', '4.35', '17.40', '**4**'],
      ['Weight', '13.45', '13.45', '**1**'],
      ['Together, largest value', '17.80', '30.85', '1.73'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [2.9, 1.4, 1.4, 1.33], fs: 17, rowH: 0.55, align: ['left', 'right', 'right', 'right'] },
  );
  key(s, '10% slower saves **19%** of the torque for the motion.', 5.5, 0.95, { fs: 17 });
  src(s, `${cites('hollerbach1984')}. Own calculation, two-link arm with 0.8 kg in the hand.`, 5.7, 6.58, 7.03);

  // ──────────────── G15
  s = D.deep(
    'A2.G15',
    'Text left',
    'The arm with P and D is a spring with a shock absorber',
    [
      'This item calculates the gains, so that you do not have to guess them.',
      'Assume that the weight is compensated. Then the error e follows a linear equation of second order.',
      'Two numbers describe it. The **natural frequency** ωₙ tells how fast it is. The **damping ratio** ζ tells how it comes to rest: below 1 it swings, above 1 it creeps, at 1 it is as fast as possible without overshoot.',
      'For Kp = 20 and ζ = 1 the formula gives Kd = 3.1.',
    ],
    `SECOND ORDER
ζ = 1 gives K_d + b = 2√(I K_p): 2 × √(0.128 × 20) = 3.2, minus the friction of the joint 0.1 = 3.1.

WITHOUT compensation of the weight the same formula holds for small motions around the resting place, with a small change: near the horizontal the torque of the weight changes little with the angle.

FOR LARGE JUMPS the motor limit rules. The start from −90° asks for 31 Nm, and the motor gives 12. The formula says nothing about this phase. That is why the overshoots in the table of the exercise do not follow from ζ alone.

OVERSHOOT of the linear system: exp(−πζ/√(1−ζ²)). ζ = 0.7 gives 5%.

ωₙ in rad/s; divide by 2π for swings per second: 12.5 rad/s is 2.0 Hz.`,
  );
  H.formula(s, E + 'second', null, 5.7, 1.35, 7.03, 1.2, { fs: 18 });
  D.table(
    s,
    [
      ['Kp', 'ωₙ (rad/s)', 'Kd for ζ = 1', 'ζ with Kd = 3'],
      ['20', '12.5', '3.1', '0.97'],
      ['40', '17.7', '4.4', '0.69'],
      ['100', '28.0', '7.1', '0.43'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [1.2, 1.8, 2.0, 2.03], fs: 17, rowH: 0.56, align: ['left', 'right', 'right', 'right'] },
  );
  key(s, 'Five times the stiffness needs only **√5 = 2.2 times** the brake (friction included).', 5.3, 0.95, { fs: 17 });

  s = D.deep(
    'A2.G15',
    'Text left',
    'Choose the behaviour, compute the gains',
    [
      'Turn the formula round. Choose how fast the joint should be, and take ζ = 1.',
      '**Kp = I·ωₙ²   and   Kd = 2·ζ·I·ωₙ − b**',
      '**Example:** ωₙ = 20 rad/s. Kp = 0.128 × 400 = 51.2 and Kd = 2 × 0.128 × 20 − 0.1 = 5.0. In a simulation with known weight, an error of 9° falls below 0.18° in 0.30 s.',
      'If the inertia changes with the posture, compute the gains for each posture (A2.G17).',
    ],
    `POLE PLACEMENT
This is the simplest case of a method called pole placement: choose the solutions of the characteristic equation, then compute the gains. More in A6.

ζ = 1 with the critically damped solution e(t) = e₀(1 + ωₙt)exp(−ωₙt): after ωₙt = 5.8 the error is 2%. For ωₙ = 20: 0.29 s. The simulation gives 0.30 s.

UPPER LIMITS FOR ωₙ (table). Rules of this kind depend on the machine. Test them.

MOTOR: P alone reaches 12 Nm at 12 / 51.2 = 0.23 rad = 13°. But the motor also carries the weight. Below the line it reaches its limit at 9.5°: 51.2 × 0.166 + 3.53 × cos 9.5° = 12 Nm. That is why the example uses 9°. Follow a trajectory, and errors stay small.

FLEXIBLE PARTS: gears and links are springs. A controller that is as fast as their own swing excites them.`,
  );
  D.table(
    s,
    [
      ['What limits ωₙ?', 'Sign', 'What helps'],
      ['Loop time and delay', 'Growing swing', 'Faster loop'],
      ['Noise of the sensor', 'Humming, heat', 'Filter, better sensor'],
      ['Motor limit', 'Full power for long', 'Trajectory instead of a jump'],
      ['Elastic gears', 'Rattling', 'Stiffer parts, lower gains'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.35, 2.05, 2.63], fs: 16, rowH: [0.5, 0.7, 0.7, 0.7, 0.7] },
  );
  key(s, 'On our arm the loop time of 2 ms is far from its limit. **Noise and the motor** come first.', 5.15, 1.0, { fs: 17 });

  s = D.deep(
    'A2.G15',
    'Text left',
    'How large may Ki be?',
    [
      'With I the system becomes third order, and too much Ki makes the swing grow.',
      '**Routh’s test** uses the coefficients of I·s³ + (Kd + b)·s² + Kp·s + Ki. All must be positive, and the product of the two middle ones must be larger than that of the outer ones.',
      'In a linear model of our arm, without motor limit, the limit is 484. In the simulation 120 already gives 26° of overshoot.',
      'Let the sum work a few times slower than P and D.',
    ],
    `LIMIT FOR Ki
Condition: (K_d + b) K_p > I K_i.

The table mixes two models on purpose. The rows 10, 40 and 120 are our simulation from −90° with the motor limit and the rule against windup. The last row is the linear calculation. With Ki = 120 and no motor limit the highest point would be 36° and not 26°. With the limit but without the rule it is 44°.

"A FEW TIMES SLOWER": the I term acts with the time constant K_p/K_i. For Ki = 40: 0.5 s. For Ki = 120: 0.17 s, close to the 0.16 s = 2/ωₙ of the PD loop, so the two disturb each other.

TUNING RULES: Ziegler and Nichols (1942) proposed two experiments, one with a jump of the input and one at the limit of stability. Their rules aim at a fast reaction to disturbances and leave a swing in which each peak is about a quarter of the one before. For a joint of a robot, start from the model. Drive systems often offer automatic tuning: they measure the inertia and do this calculation for you.`,
  );
  H.formula(s, E + 'routh', null, 5.7, 1.35, 7.03, 1.15, { fs: 24 });
  D.table(
    s,
    [
      ['Ki', 'Time Kp/Ki', 'Above the line', 'Close after'],
      ['10', '2.0 s', 'none', '2.1 s'],
      ['40', '0.5 s', '7°', '1.1 s'],
      ['120', '0.17 s', '26°', '1.1 s'],
      ['484', '0.04 s', 'limit, linear model', ''],
    ],
    { x: 5.7, y: 2.75, w: 7.03, colW: [1.0, 1.5, 2.93, 1.6], fs: 17, rowH: 0.52, align: ['left', 'left', 'left', 'left'] },
  );
  key(s, 'A good controller keeps a **distance** from the limit of stability (A6).', 5.55, 0.9, { fs: 17 });
  src(s, `Tuning rules from experiments: ${cites('ziegler1942')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G16
  s = D.deep(
    'A2.G16',
    'Text left',
    'PID as a program',
    [
      'This item gives you a controller that you can use, and explains its details.',
      'The class remembers three things between calls: the sum of the error, the last angle and the filtered speed.',
      'Call **step** once in every cycle, with the true time since the last call.',
      'In our arm it does what the exercise does: KP = 20, KI = 40, KD = 3 arrive at the line after 7° of overshoot.',
    ],
    `THE CLASS
File: A2/A2_part2_code_pid_class.py. It was tested with the arm of the lecture.

The filter time tf is 5 ms. With tf = 0 the class uses the raw speed.

Use:
pid = PID(20, 40, 3, limit=12)
torque = pid.step(target, angle, dt=0.002)

One object per joint. Two joints that share one object share their memory, and that is a mistake which is hard to find.

UNITS: radians and seconds inside. Degrees belong into the display.

A LIMIT OF THIS VERSION: while the wished torque is above the limit, the sum is frozen in both directions, also when the error has changed its sign. A finer rule is on the slide about windup.

Read it aloud with the class: which line is P, which I, which D, which prevents windup, which protects the motor?`,
  );
  D.code(s, rd('A2_part2_code_pid_class.py'), 5.7, 1.35, 7.03, 5.25, 14);

  s = D.deep(
    'A2.G16',
    'Title only',
    'Five details of a good PID program',
    null,
    `DETAILS
1. If the target jumps, the derivative of the error is a huge spike ("derivative kick"). The speed of the arm does not jump. For a moving target use Kd × (planned speed − measured speed).

2. A first-order filter: speed += dt / (dt + T_f) * (raw − speed). The filtered speed must be kept between the calls, as self.speed in the class. In our example a filter with 5 ms reduces the torque jitter from 1.9 to 0.43 Nm. The delay of the filter costs damping, so T_f must be short compared with 1/ωₙ = 80 ms.

3. On a normal operating system the steps are not equal. Python's time.sleep is not a clock. Use the time stamps of the measurements.

4. When the controller takes over, for example after a person has moved the arm by hand and has stepped out of its reach, its first torque must equal the present one ("bumpless transfer"). Two steps: first target = present angle, so that P is zero, and sum = present torque / Ki. For our horizontal arm with Ki = 40 the sum starts at 3.53 / 40 = 0.088 rad s. With a sum of zero the arm would get no torque at first and drop with 3.53 / 0.128 = 28 rad/s². Without an I term, add the weight from the model.

5. If the sum contains the error and Ki is multiplied later, a change of Ki makes the torque jump. Store Ki × error × dt instead.`,
  );
  D.table(
    s,
    [
      ['Detail', 'Why', 'In the program'],
      ['**D from the measured angle**', 'A jump of the target would give a very large kick', 'speed = (measured − old) / dt'],
      ['**Filter the speed**', 'Noise divided by a small dt becomes large', 'self.speed, average over a few milliseconds'],
      ['**Measure dt**', 'Computers do not keep a perfect rhythm', 'Difference of time stamps'],
      ['**Start without a jerk**', 'With the sum at zero the arm drops first', 'First target = present angle, sum = present torque / Ki'],
      ['**Change Ki safely**', 'The torque would jump together with Ki', 'Store Ki × error × dt in the sum'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.5, 4.5, 4.13], fs: 17.5, rowH: [0.5, 0.82, 0.82, 0.82, 0.82, 0.82] },
  );

  s = D.deep(
    'A2.G16',
    'Text left',
    'Three ways to stop the windup',
    [
      '**Stop adding** while the wished torque is above the limit. One line, no new number. This is the rule of our exercise.',
      '**Back-calculation.** Feed the torque that the motor could not give back into the sum. This pulls the sum to a value that the motor can follow. Its gain must be chosen.',
      '**Limit the sum.** Here the I torque may be 5 Nm at most. This gives the calmest curve, because we know that the weight needs 3.5 Nm. With a load that needs more than 5 Nm, a final error is left.',
    ],
    `ANTI-WINDUP
Largest overshoot, start from −90°, Kp = 20, Ki = 120, Kd = 3: nothing 44.2°, stop adding 25.9°, back-calculation with k_b = 0.1 rad/Nm 30.1°, limit of 5 Nm 3.2°.

Held for one second, then released: without protection the arm turns over and over. Stop adding 25.9°, back-calculation 27.8°, limit 3.2°.

k_b: smaller values empty the sum more slowly. 0.05 gives 34.8°, 0.02 gives 39.5° (held: 46.5° and 115.3°).

SIGN of the bracket: at the upper limit (sent 12, wished 14 Nm) it is −2 Nm and slows the growth of the sum or empties it. At the lower limit (sent −12, wished −20 Nm) it is +8 Nm and lifts the sum. Between the limits it is zero.

A FINER RULE for "stop adding": block the sum only if it would push the motor further into its limit. If the error has already changed its sign, adding makes the sum smaller, and that is welcome. In our simulations of the arm the difference is small.

Back-calculation and conditional integration are described by Åström and Murray, chapter 11.`,
  );
  chart(s, J.t3, [['No protection', J.wind, 'a'], ['Back-calculation', J.wb, 'p'], ['Stop adding', J.ki120, 's'], ['Limit of 5 Nm', J.wm, 't']], { h: 4.1, title: 'Angle of the arm (degrees), Kp = 20, Ki = 120, Kd = 3', lo: -90, hi: 60, unit: 30, alt: 'Angle over time with four treatments of the integral: overshoot of 44, 30, 26 and 3 degrees' });
  H.formula(s, E + 'back', 'S sum of the error. In brackets: sent minus wished torque', 5.7, 5.55, 7.03, 0.88, { fs: 20, split: 3.9, size: 15 });
  src(s, `${cites('astrom2021')}, chapter 11.`, 5.7, 6.55, 7.03);

  // ──────────────── G17
  s = D.deep(
    'A2.G17',
    'Text left',
    'Computed torque: let the model remove the nonlinearity',
    [
      'This item puts the whole equation of motion into the controller.',
      'P and D order an **acceleration** here. The model translates it into torques.',
      'If the model is exact and the motors can give the torque, M, C and g cancel. Each joint follows the simple equation on the right, in every posture.',
      'The gains are now Kp = ωₙ² and Kd = 2ζωₙ, the same for each joint.',
    ],
    `COMPUTED TORQUE
Also called inverse dynamics control, a case of feedback linearisation. Put τ into M q̈ + C q̇ + g = τ, multiply by M⁻¹: q̈ = q̈_d + K_d ė + K_p e, with e = q_d − q.

ASSUMPTIONS: one motor for each joint, exact M, C and g, no friction, no contact, no motor limit, no delay.

RELATIVES
PD with gravity compensation: only g(q) from the model. Enough for slow motions and for standing still.
Feedforward: M, C and g at the PLANNED state, plus PD torques. Can be computed before the motion, and measured noise does not pass through the model.
Computed torque: M, C and g at the MEASURED state. Example gains: ωₙ = 10 rad/s and ζ = 1 give 100 s⁻² and 20 s⁻¹.

IN THE SPACE OF THE HAND the same idea exists: order an acceleration of the hand and translate it with the Jacobian and the inertia seen by the hand. This is the start of operational space and force control (B3).

SIGN: e = target − measured, ė = planned speed − measured speed.`,
  );
  H.formula(s, E + 'ct', null, 5.7, 1.35, 7.03, 1.1, { fs: 18 });
  D.table(
    s,
    [
      ['Controller', 'From the model', 'Good for'],
      ['PD', 'nothing', 'Joints without weight'],
      ['PD + gravity', 'g', 'Holding, slow motion'],
      ['PD + feedforward', 'all, for the plan', 'Fast planned motions'],
      ['Computed torque', 'all, as measured', 'Fast motions, large errors'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [2.0, 2.2, 2.83], fs: 16, rowH: [0.46, 0.58, 0.58, 0.58, 0.58] },
  );
  key(s, 'More model, less error, and **more that can be wrong**.', 5.75, 0.7, { fs: 17 });
  src(s, `${cites('lynch2017')}, chapter 11; ${cites('siciliano2016')}.`, 5.7, 6.58, 7.03);

  // FIGURE A2_part2_G17_circle.png | A2/A2_part2_animations_arm.py circle
  s = D.deep(
    'A2.G17',
    'Text left',
    'A test: draw a circle once per second',
    [
      'The two-link arm with 0.8 kg in the hand draws a circle with a radius of 12 cm. We changed only the controller.',
      '**PD** alone hangs far below the circle: 128 mm of average error.',
      '**With gravity** known: 38 mm.',
      '**With the whole model:** 0.15 mm with feedforward, 0.14 mm with computed torque.',
      'If the program assumes 0.4 kg and not 0.8 kg in the hand, 26 and 31 mm come back. The perfect result needs a perfect model.',
    ],
    `CIRCLE TEST
Simulation, planar arm in a vertical plane. PD gains: 60 and 20 Nm/rad, 6 and 2 Nm s/rad for shoulder and elbow. Computed torque: 100 s⁻² and 20 s⁻¹. Control every millisecond. No friction, no noise, no motor limits. Largest torque about 16 Nm at the shoulder. The centre of the circle is at (0.45, 0.10) m from the shoulder. The arm starts on the circle with the right speed. The numbers are the mean distance between hand and plan from second 2 to second 4.

At half the speed (2 s per turn): PD 122 mm, PD + gravity 8.8 mm, whole model 0.04 and 0.05 mm. The small rest comes from the steps of the simulation. For slow motion, gravity is almost everything.

WITH THE WRONG LOAD feedforward and computed torque are similar. 26 and 31 mm are averages. During one turn the error changes all the time: from 3 to 53 mm with feedforward, from 7 to 54 mm with computed torque. The PD gains of the feedforward version happen to be stiffer for this arm.

THE CONCLUSION for practice: measure the payload first. Then think about better control.`,
  );
  await H.fig(s, A + 'A2_part2_G17_circle.png', 'Paths of the hand compared with the planned circle for PD, PD with gravity, and the whole model');
  D.table(
    s,
    [
      ['Average error of the hand (mm)', '1 s per turn', '2 s per turn'],
      ['PD', '128', '122'],
      ['PD + gravity', '38', '8.8'],
      ['PD + feedforward', '0.15', '0.04'],
      ['Computed torque', '0.14', '0.05'],
    ],
    { x: 5.7, y: 4.6, w: 7.03, colW: [3.83, 1.6, 1.6], fs: 16, rowH: 0.4, align: ['left', 'right', 'right'] },
  );

  s = D.deep(
    'A2.G17',
    'Title only',
    'What spoils the perfect cancellation',
    null,
    `LIMITS
WRONG MASSES: the difference between real and assumed torques acts like a disturbance. It is constant only while the arm stands still. In motion it changes with posture, speed and acceleration. With an I term or a disturbance observer it is estimated and removed, slowly.

FRICTION is not in M, C and g. In geared joints it can be as large as the other torques. It must be measured for each joint, and it changes with temperature.

NOISE: in computed torque the measured speed enters through K_d and C. With feedforward the model uses the plan, which has no noise. This is why feedforward with small PD gains is often the first choice.

MOTOR LIMITS: the cancellation needs the full torque. If one motor is at its limit, the joints are coupled again, and the path is lost. Slow the plan down (time scaling, A2.G14).

LEARNED PARTS: a network can learn the remaining difference between model and robot ("residual"). The structure around it stays the same. An example is in the chapter.`,
  );
  D.table(
    s,
    [
      ['What goes wrong', 'What you see', 'What helps'],
      ['**Wrong payload**', 'An error that changes with posture and motion', 'Measure or estimate the load, a little I'],
      ['**Friction in the gears**', 'Errors where the motion turns round', 'Friction model with the planned speed'],
      ['**Noise in the measured speed**', 'Humming at high gains', 'Model with the planned state, filter'],
      ['**Late calculation**', 'Swinging at high gains', 'Compute the slow parts in advance'],
      ['**Motor at its limit**', 'The hand leaves its path', 'Same path in more time (A2.G14)'],
      ['**Elastic joints**', 'Slow swinging of the hand after a stop', 'Model with springs, softer trajectory'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 4.4, 4.13], fs: 17, rowH: [0.48, 0.74, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );

  // ──────────────── G18
  s = D.deep(
    'A2.G18',
    'Text left',
    'How fast must the inner loop be?',
    [
      'This item shows where the numbers 16% and 41% come from.',
      'The outer loop orders a speed in proportion to the position error. The inner loop reaches this speed with a delay of first order.',
      'Together they are a system of second order. Its damping depends only on r: how many times faster the inner loop is.',
      'At r = 4 the damping ratio is 1: the smallest ratio without overshoot. With more loops, delay and noise the ratio must be larger.',
      'So a faster outer loop first needs a faster inner loop.',
    ],
    `CASCADE
Inner loop: v̇ = ω_i (v_order − v). Outer loop: v_order = ω_o (x_d − x), and ẋ = v. Insert, and the equation on the right follows. Compare with ẍ + 2ζω ẋ + ω² x: ω² = ω_i ω_o, 2ζω = ω_i, so ζ = ½√(ω_i/ω_o).

Overshoot: exp(−πζ/√(1−ζ²)).

RATE is meant as bandwidth: how quickly the loop reaches its order. The number of calculations per second must be clearly higher than that, but a loop that computes often and has small gains is still slow.

In the EPOS4 example speed and position loops are computed equally often. The speed loop must still answer faster, and that is a matter of its gains.`,
  );
  H.formula(s, E + 'casc', null, 5.7, 1.35, 7.03, 1.2, { fs: 19 });
  D.table(
    s,
    [
      ['Inner loop faster by r =', 'Damping ratio ζ', 'Overshoot'],
      ['10', '1.58', 'none'],
      ['4', '1.00', 'none, the limit'],
      ['3', '0.87', '0.4%'],
      ['1', '0.50', '16%'],
      ['0.3', '0.27', '41%'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [2.9, 2.0, 2.13], fs: 17, rowH: 0.5, align: ['left', 'right', 'right'] },
  );

  // ──────────────── G19
  s = D.deep(
    'A2.G19',
    'Text top',
    'PID and the training of neural networks',
    ['For readers who have trained a network: a controller drives an arm to its target, an optimiser drives weights to a minimum. They can be compared in two ways.'],
    `OPTIMISERS AND CONTROL
AS A BALL (Polyak, 1964): the weights are the place of a heavy ball in a landscape, the loss is its height. The equation is a mass with friction: m ẍ + c ẋ = −∇f. Calculated with a time step h (new speed first, then place) it becomes the update with momentum: Δx_new = β Δx_old − α ∇f, with β = 1 − c h / m and α = h² / m. So β is not the mass. It says which share of the last step is kept, and 1 − β = c h / m is the share that friction takes away. A heavier ball or less friction brings β closer to 1. Then the ball overshoots and swings.

AS A CONTROLLER (An et al., 2018): the gradient is the error, the change of the weights is the output. Plain gradient descent is then P. Momentum adds up past gradients, so it is I, with a memory that fades. The same authors add a D term, the change of the gradient, and report less overshoot.

GRADIENT CLIPPING is a limit like the one of the motor.

In the first view the kept speed of the ball is the memory, in the second one the fading sum of gradients. Both describe the same update.

WHAT IS SHARED: a step size that is too large for the curvature diverges with a zigzag, like a loop that is too slow for its gain.

Lessard, Recht and Packard (2016) use tools from robust control to prove how fast optimisers converge.`,
  );
  D.table(
    s,
    [
      ['In training', 'Seen as a rolling ball', 'Seen as a controller'],
      ['Gradient', 'The slope pulls the ball', '[[a|P]]: the error of this moment'],
      ['Momentum β', 'The share of its speed that the ball keeps', '[[s|I]]: a sum of past gradients that fades'],
      ['1 − β', 'The share that friction takes, like [[t|D]]', 'How quickly the memory fades'],
      ['Learning rate too large', 'It jumps from side to side', 'Gain too high for a slow loop'],
          ],
    { x: 0.6, y: 2.35, w: 12.13, colW: [3.2, 4.4, 4.53], fs: 18, rowH: [0.5, 0.65, 0.65, 0.65, 0.65] },
  );
  H.formula(s, E + 'hb2', 'Heavy ball with mass m and friction c, in time steps h. Slope ∇f', 0.6, 5.75, 12.13, 0.8, { fs: 20, split: 7.2, size: 16 });
  src(s, `${cites('polyak1964', 'an2018pid', 'lessard2016')}.`, 0.6, 6.66);

  const out = path.join(__dirname, '../decks/A2_2_Making_It_Move.pptx');
  await D.save(out);
  await dashes(out);
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
